"""Secciones de la consola, declaradas en una lista: agregar una es agregar una línea.

vista: ruta "modulo.funcion" que recibe (request) y devuelve (plantilla, contexto), o None si aún no existe (fase 2).
badge: funcion() -> int con los pendientes de esa sección (o None).
"""
from dataclasses import dataclass
from importlib import import_module
from typing import Callable, Optional


def _talleres_pendientes():
    from talleres.models import Taller
    return Taller.objects.filter(activo=False, motivo_rechazo="").count()


def _reportes_foro():
    from foro.models import Reporte
    return Reporte.objects.filter(revisado=False).count()


def _citas_pendientes():
    from talleres.models import SolicitudCita
    return SolicitudCita.objects.filter(estado=SolicitudCita.Estado.PENDIENTE).count()


def _domiciliarios_pendientes():
    from domiciliarios.consola import pendientes
    return pendientes()


def _proveedores_pendientes():
    from proveedores.consola import pendientes
    return pendientes()


def _usadas_pendientes():
    from usadas.consola import pendientes
    return pendientes()


def _inspecciones_pendientes():
    from inspecciones.consola import pendientes
    return pendientes()


def _mecanicos_pendientes():
    from domicilio.consola import pendientes
    return pendientes()


# Secciones cuyos pendientes ya cuenta «Por aprobar»: no se suman dos veces al total
AGRUPADAS = {"usuarios", "talleres", "mecanicos", "proveedores"}


@dataclass
class Seccion:
    key: str
    label: str
    icon: str
    vista: Optional[str] = None
    badge: Optional[Callable] = None
    descripcion: str = ""
    superusuario: bool = False  # solo se ve y se abre con cuenta de superusuario
    en_menu: bool = True  # False: se abre por enlace (p. ej. «Ver reporte» de cada taller), sin entrada en la barra lateral

    @property
    def lista(self):
        return self.vista is not None

    def resolver(self):
        modulo, funcion = self.vista.rsplit(".", 1)
        return getattr(import_module(modulo), funcion)


SECCIONES = [
    Seccion("resumen", "Resumen", "tablero", descripcion="KPI, actividad reciente y lo que requiere atención."),
    Seccion("aprobaciones", "Por aprobar", "check", "consola.vistas.aprobaciones.seccion", 
            descripcion="Mecánicos, talleres, proveedores y domiciliarios que esperan una decisión, la más antigua primero."),
    Seccion("usuarios", "Usuarios", "personas", "consola.vistas.usuarios.seccion", badge=_domiciliarios_pendientes,
            descripcion="Cuentas y domiciliarios (TallerYa Ruta): las verificaciones por revisar se aprueban desde la ficha."),
    Seccion("talleres", "Talleres", "taller", "consola.vistas.talleres.seccion", badge=_talleres_pendientes,
            descripcion="Aprobar o rechazar registros de talleres. Mientras tanto: Administración › Talleres por aprobar."),
    Seccion("mecanicos", "Mecánicos a domicilio", "personas", "domicilio.consola.seccion", badge=_mecanicos_pendientes,
            descripcion="Aprobar, pausar y verificar perfiles de mecánicos a domicilio."),
    Seccion("proveedores", "Proveedores", "camion", "proveedores.consola.seccion", badge=_proveedores_pendientes,
            descripcion="Grúas, CDA, SOAT y demás proveedores de servicios: alta asistida, inscripciones y verificación."),
    Seccion("citas", "Citas y servicios", "calendario", "consola.vistas.citas.seccion", badge=_citas_pendientes,
            descripcion="Citas pedidas a los talleres y servicios registrados en la hoja de vida."),
    Seccion("inspecciones", "Inspecciones", "check", "inspecciones.consola.seccion", badge=_inspecciones_pendientes,
            descripcion="Inspecciones de motos usadas: confirmar pagos Nequi y seguir cada una. El trabajo del inspector va en su panel."),
    Seccion("usadas", "Motos usadas", "bandera", "usadas.consola.seccion", badge=_usadas_pendientes,
            descripcion="Publicaciones del marketplace de usadas: se aprueban antes de mostrarse."),
    Seccion("plus", "Pagos y Plus", "estrella",  # sin vista ni insignia: las solicitudes Plus se resuelven en el admin técnico
            descripcion="Solicitudes de TallerYa Plus por Nequi/transferencia: activar, renovar, cancelar."),
    Seccion("cupones", "Cupones", "cupon", "consola.vistas.cupones.seccion", descripcion="Cupones de los talleres, códigos entregados y canjes."),
    Seccion("moderacion", "Moderación", "bandera", "consola.vistas.moderacion.seccion", badge=_reportes_foro,
            descripcion="Reportes del foro y reseñas de talleres."),
    Seccion("metricas", "Métricas", "grafica", "metricas.panel.seccion"),
    Seccion("reportes", "Reportes", "grafica", "consola.vistas.reportes.seccion", en_menu=False,
            descripcion="Vistas del perfil y clics en WhatsApp y llamar por taller, mes a mes."),
    Seccion("faltantes", "Qué le falta a cada moto", "llave", "consola.vistas.faltantes.seccion",
            descripcion="Intervalos, fallas, despiece, láminas, 3D, fotos y fuentes de cada línea del catálogo, con su infográfico en PDF."),
    Seccion("fichas", "Datos de taller", "sello", "consola.vistas.fichas.seccion",
            descripcion="Revisar lo resumido de los manuales de servicio de cada moto y marcarlo como verificado o por corregir."),
    Seccion("catalogos", "Catálogos", "lista", descripcion="Barrios, servicios, marcas y líneas de moto."),
    Seccion("notificaciones", "Notificaciones", "campana", descripcion="Notificaciones y correos enviados con su estado."),
    Seccion("configuracion", "Configuración", "ajustes", "consola.vistas.configuracion.seccion", superusuario=True,
            descripcion="Prender y apagar módulos del sitio sin tocar archivos."),
    Seccion("bitacora", "Bitácora", "libro", "consola.vistas.bitacora.seccion"),
]
POR_CLAVE = {s.key: s for s in SECCIONES}
PREDETERMINADA = "usuarios"


def con_pendientes():
    """[(seccion, pendientes)] y el total. Cada badge cuesta una consulta COUNT."""
    filas = [(s, (s.badge() if s.badge else 0)) for s in SECCIONES]
    por_aprobar = sum(n for s, n in filas if s.key in AGRUPADAS)  # la bandeja suma las cuatro, sin consultas nuevas
    filas = [(s, por_aprobar if s.key == "aprobaciones" else n) for s, n in filas]
    return filas, sum(n for s, n in filas if s.key not in AGRUPADAS)


# Menú lateral: lo más usado suelto arriba y el resto en desplegables (el de la sección actual va abierto)
SUELTAS = ("resumen", "aprobaciones")
GRUPOS = [
    ("Personas", ("usuarios", "mecanicos", "talleres", "proveedores")),
    ("Negocio", ("citas", "inspecciones", "usadas", "plus", "cupones")),
    ("Contenido", ("moderacion", "faltantes", "fichas", "catalogos", "notificaciones")),
    ("Sitio", ("metricas", "configuracion", "bitacora")),
]


def menu_agrupado(filas, clave_actual):
    """filas [(seccion, pendientes)] visibles → [{"suelta": (s, n)}, {"grupo": nombre, "items": [...], "total": n, "abierto": bool}].
    Una sección que no esté en ningún grupo sale suelta al final, para que no se pierda."""
    por_clave = {s.key: (s, n) for s, n in filas}
    usadas = {k for _, claves in GRUPOS for k in claves} | set(SUELTAS)
    salida = [{"suelta": por_clave[k]} for k in SUELTAS if k in por_clave]
    for nombre, claves in GRUPOS:
        items = [por_clave[k] for k in claves if k in por_clave]
        if items:
            # los pendientes de «Por aprobar» ya suman usuarios/talleres/mecánicos/proveedores: no se repiten en el grupo
            total = sum(n for s, n in items if s.key not in AGRUPADAS)
            salida.append({"grupo": nombre, "items": items, "total": total, "abierto": any(s.key == clave_actual for s, n in items)})
    salida += [{"suelta": v} for k, v in por_clave.items() if k not in usadas]
    return salida
