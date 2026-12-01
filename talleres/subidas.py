"""Archivos públicos que suben los talleres (galería y video): se comprueba el contenido real, no el nombre ni el
Content-Type que manda el navegador (los dos los inventa quien sube), y se guardan con nombre aleatorio y la extensión
que corresponde al contenido. Así nunca queda en /media/ un .html o .svg que el navegador ejecute como página."""
import uuid
from io import BytesIO
from pathlib import PurePosixPath

from django.core.files.base import ContentFile

# Firma (bytes iniciales) → extensión
IMAGENES = {"jpg": lambda b: b.startswith(b"\xff\xd8\xff"), "png": lambda b: b.startswith(b"\x89PNG\r\n\x1a\n"),
            "webp": lambda b: b[:4] == b"RIFF" and b[8:12] == b"WEBP"}
VIDEOS = {"mp4": lambda b: b[4:8] == b"ftyp", "webm": lambda b: b.startswith(b"\x1a\x45\xdf\xa3")}
# Lo único que /media/ entrega (config/urls.py); cualquier otra extensión responde 404
EXTENSIONES_PUBLICAS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".mp4", ".webm"}


def tipo_real(archivo, permitidos):
    """Extensión según el contenido ('jpg', 'png', 'webp', 'mp4', 'webm') o None si no es de los permitidos."""
    archivo.seek(0)
    inicio = archivo.read(16)
    archivo.seek(0)
    tipo = next((ext for ext, es in permitidos.items() if es(inicio)), None)
    if tipo and permitidos is IMAGENES:
        try:  # además de la firma, que Pillow la pueda abrir (descarta archivos con cabecera falsa)
            from PIL import Image
            with Image.open(archivo) as img:
                img.verify()
        except Exception:
            return None
        finally:
            archivo.seek(0)
    return tipo


def renombrar(archivo, tipo):
    archivo.name = f"{uuid.uuid4().hex}.{tipo}"
    return archivo


# Las fotos de portada y galería llegan del celular (hasta 5 MB) y se ven con datos móviles: se reducen al guardar
LADO_MAXIMO = 1280
PESO_SIN_TOCAR = 150 * 1024  # una foto de este peso o menos, y que quepa en LADO_MAXIMO, queda como llegó


def reducir_foto(archivo):
    """JPEG (o WEBP si tiene transparencia) de máximo LADO_MAXIMO px, enderezado y sin EXIF (ubicación del celular).
    Devuelve None si hay que dejar el original: ya es liviana, es animada, no se puede leer o no mejora."""
    from PIL import Image, ImageOps

    try:
        archivo.seek(0)
        with Image.open(archivo) as original:
            if getattr(original, "is_animated", False):
                return None
            grande = max(original.size) > LADO_MAXIMO
            if not grande and archivo.size <= PESO_SIN_TOCAR:
                return None
            imagen = ImageOps.exif_transpose(original)
            alfa = imagen.mode in ("RGBA", "LA") or "transparency" in imagen.info
            imagen = imagen.convert("RGBA" if alfa else "RGB")
            imagen.thumbnail((LADO_MAXIMO, LADO_MAXIMO), Image.LANCZOS)
            salida = BytesIO()
            if alfa:
                imagen.save(salida, "WEBP", quality=80)
            else:
                imagen.save(salida, "JPEG", quality=80, optimize=True, progressive=True)
    except Exception:
        return None
    finally:
        archivo.seek(0)
    if not grande and salida.tell() >= archivo.size:
        return None
    nombre = PurePosixPath(archivo.name).stem + (".webp" if alfa else ".jpg")
    return ContentFile(salida.getvalue(), name=nombre)


def reducir_al_guardar(sender, instance, raw=False, **_):
    """pre_save de Taller y FotoTaller: solo toca archivos recién subidos (los ya guardados no se reescriben)."""
    for campo in ("foto", "imagen"):
        archivo = getattr(instance, campo, None)
        if not raw and archivo and not archivo._committed:
            reducida = reducir_foto(archivo.file)
            if reducida:
                setattr(instance, campo, reducida)
