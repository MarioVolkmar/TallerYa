"""Video subido directamente a una publicación: se valida en el servidor (tipo real, peso y duración) sin ffmpeg.

La duración sale de la cabecera del archivo: en MP4 y MOV, la caja `mvhd` dentro de `moov`; en WebM, el campo
`Duration` de `Segment > Info`. Si no se puede leer, el video se rechaza (no se guarda lo que no se pudo medir).
El archivo no se transcodifica: se guarda tal cual con nombre aleatorio y se sirve desde /media/ con <video>.
"""
import struct

from django import forms

from talleres.subidas import VIDEOS, renombrar, tipo_real

MAX_MB = 50
MAX_BYTES = MAX_MB * 1024 * 1024
MAX_SEGUNDOS = 60
TOLERANCIA = 1.5  # «60 s» del celular suele medir 60,4 s
ACEPTA = "video/mp4,video/quicktime,video/webm"


def _duracion_mp4(f, tamano):
    """Recorre las cajas de primer nivel hasta `moov` y lee `mvhd` (v0 o v1)."""
    pos = 0
    while pos + 8 <= tamano:
        f.seek(pos)
        cab = f.read(8)
        if len(cab) < 8:
            return None
        largo, tipo = struct.unpack(">I4s", cab)
        cabecera = 8
        if largo == 1:
            largo = struct.unpack(">Q", f.read(8))[0]
            cabecera = 16
        elif largo == 0:
            largo = tamano - pos
        if largo < cabecera:
            return None
        if tipo == b"moov":
            fin = pos + largo
            sub = pos + cabecera
            while sub + 8 <= fin:
                f.seek(sub)
                l2, t2 = struct.unpack(">I4s", f.read(8))
                if l2 < 8:
                    return None
                if t2 == b"mvhd":
                    version = f.read(4)[0]
                    if version == 1:
                        datos = f.read(28)
                        escala, dur = struct.unpack(">IQ", datos[16:28])
                    else:
                        datos = f.read(16)
                        escala, dur = struct.unpack(">II", datos[8:16])
                    return dur / escala if escala else None
                sub += l2
            return None
        pos += largo
    return None


def _vint(f, marcador):
    """Entero de largo variable de EBML. `marcador`: True para IDs (se deja el bit de largo)."""
    b = f.read(1)
    if not b:
        return None, 0
    primero = b[0]
    largo = 1
    mascara = 0x80
    while largo <= 8 and not primero & mascara:
        mascara >>= 1
        largo += 1
    if largo > 8:
        return None, 0
    valor = primero if marcador else primero & (mascara - 1)
    for c in f.read(largo - 1):
        valor = (valor << 8) | c
    return valor, largo


def _duracion_webm(f, tamano):
    escala = 1_000_000  # TimecodeScale por defecto (ns)
    duracion = None
    f.seek(0)

    def elementos(fin):
        while f.tell() < fin:
            ident, _ = _vint(f, True)
            largo, n = _vint(f, False)
            if ident is None or largo is None:
                return
            desconocido = largo == (1 << (7 * n)) - 1
            yield ident, (fin - f.tell()) if desconocido else largo

    for ident, largo in elementos(tamano):
        inicio = f.tell()
        if ident == 0x18538067:  # Segment
            for id2, l2 in elementos(min(tamano, inicio + largo)):
                i2 = f.tell()
                if id2 == 0x1549A966:  # Info
                    for id3, l3 in elementos(i2 + l2):
                        i3 = f.tell()
                        datos = f.read(l3)
                        if id3 == 0x2AD7B1:  # TimecodeScale
                            escala = int.from_bytes(datos, "big")
                        elif id3 == 0x4489:  # Duration (float de 4 u 8 bytes)
                            duracion = struct.unpack(">f" if l3 == 4 else ">d", datos)[0]
                        f.seek(i3 + l3)
                    return duracion * escala / 1e9 if duracion else None
                if id2 == 0x1F43B675:  # Cluster: ya pasó Info
                    return None
                f.seek(i2 + l2)
            return None
        f.seek(inicio + largo)
    return None


def duracion(archivo, tipo):
    """Segundos del video, o None si la cabecera no se pudo leer."""
    try:
        archivo.seek(0)
        lector = _duracion_mp4 if tipo == "mp4" else _duracion_webm
        return lector(archivo, archivo.size)
    except (struct.error, IndexError, ValueError, OverflowError):
        return None
    finally:
        archivo.seek(0)


def limpiar_video(archivo):
    """Valida peso, tipo y duración; devuelve el archivo con nombre aleatorio o lanza ValidationError."""
    if not archivo or not hasattr(archivo, "content_type"):
        return archivo
    if archivo.size > MAX_BYTES:
        raise forms.ValidationError(f"El video pesa más de {MAX_MB} MB. Grábalo más corto o en menor calidad (720p o 1080p).")
    tipo = tipo_real(archivo, VIDEOS)
    if not tipo:
        raise forms.ValidationError("Sube un video MP4, MOV o WEBM.")
    segundos = duracion(archivo, tipo)
    if segundos is None:
        raise forms.ValidationError("No pudimos leer ese video. Prueba con otro archivo MP4 o MOV.")
    if segundos > MAX_SEGUNDOS + TOLERANCIA:
        raise forms.ValidationError(f"El video dura {round(segundos)} s; el máximo es {MAX_SEGUNDOS} s.")
    return renombrar(archivo, tipo)
