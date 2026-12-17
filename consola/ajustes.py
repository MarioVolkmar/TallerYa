"""Ajustes de la consola: interruptores de módulos que el superadmin prende y apaga sin tocar el .env.

`ajuste("foro_activo")` lee la fila de `Ajuste` si existe; si no, usa el valor inicial de código (que sale del .env /
settings). Las lecturas van a una caché corta; guardar un ajuste la invalida en el acto.
"""
from dataclasses import dataclass
from typing import Callable

from django.conf import settings
from django.core.cache import cache

CACHE_CLAVE = "consola:ajustes"
CACHE_SEGUNDOS = 10


def _social():
    return not getattr(settings, "PILOTO_OCULTAR_SOCIAL", False)


def _bandera(nombre):
    return lambda: bool(getattr(settings, nombre, False))


@dataclass(frozen=True)
class Modulo:
    clave: str
    etiqueta: str
    descripcion: str
    inicial: Callable
    prefijos: tuple = ()  # rutas que dan 404 con el módulo apagado


MODULOS = [
    Modulo("foro_activo", "Foro y rodadas", "Preguntas, respuestas y rodadas de la comunidad. Apagado: /foro/ da 404 y desaparece del menú y la portada.",
           _social, ("/foro/",)),
    Modulo("plus_activo", "TallerYa Plus", "Suscripción Plus y su página. Apagado: /plus/ da 404 y no se ofrece en ningún lado.",
           _social, ("/plus/",)),
    Modulo("referidos_activo", "Referidos", "«Invita y gana» y regalos entre cuentas. Apagado: /r/ y los regalos dan 404.",
           _social, ("/r/", "/cuenta/regalo/")),
    Modulo("mecanicos_activo", "Mecánicos a domicilio", "Directorio, registro y solicitudes de mecánicos que van a donde está la moto.",
           lambda: True, ("/mecanicos/",)),
    Modulo("proveedores_registro", "Inscripción de proveedores («Soy proveedor»)",
           "Formulario público para que grúas, CDA y demás proveedores se inscriban; llegan «Por revisar» a Consola › Proveedores. Apagado: /proveedores/unete/ da 404 (el alta asistida sigue).",
           lambda: True, ("/proveedores/unete/",)),
    Modulo("herramientas_activo", "Herramientas del negocio (agenda, motos en el taller, recordatorios)",
           "Para talleres y mecánicos a domicilio: agenda de citas del día, motos en curso con aviso al cliente cuando está lista y recordatorios de mantenimiento a sus clientes. Apagado: /mi-negocio/ da 404, sale del menú y no se envían los recordatorios.",
           lambda: True, ("/mi-negocio/",)),
    Modulo("inspecciones_activo", "Inspecciones de motos usadas",
           "Paquetes de inspección antes de comprar, pedido con pago Nequi, panel del inspector, informe PDF y verificación pública con QR. Apagado: /inspecciones/ y /verificar/ dan 404 y no se enlazan en ningún lado (el marketplace no muestra sellos).",
           lambda: False, ("/inspecciones/", "/verificar/")),
    Modulo("usadas_activo", "Motos usadas (marketplace)",
           "Publicaciones gratis de cuentas registradas, con moderación previa en Consola › Motos usadas, 30 días de vigencia y filtros. Apagado: /usadas/ da 404 y sale del menú y la portada.",
           lambda: False, ("/usadas/",)),
    Modulo("domiciliarios_activo", "TallerYa Ruta (domiciliarios)", "Plan para domiciliarios: panel, verificaciones, cupones y avisos de ruta.",
           _bandera("DOMICILIARIOS_ACTIVO")),
    Modulo("cotizador_activo", "Cotizador de repuestos", "Piloto del cotizador de repuestos.", _bandera("COTIZADOR_ACTIVO")),
    Modulo("fallas_activo", "Fallas frecuentes", "Sección «Lo que más les pasa a las…» en la página de cada moto.",
           _bandera("FALLAS_FRECUENTES_ACTIVO")),
    Modulo("esquemas_activo", "Esquemas interactivos del despiece",
           "Láminas del esquema pedagógico (armado, cómo funciona, si falla). Prendido: salen en el despiece público de cada moto (por ejemplo /despiece/yamaha-nmax-155/) y en el visor del garaje. Apagado: no se ven ni se enlazan.",
           _bandera("ESQUEMAS_ACTIVO")),
    Modulo("datos_taller_activo", "Manuales de taller (fichas y guías resumidas)",
           "Todo lo que sale de los manuales de taller, redactado por TallerYa: límites, fluidos, fallas y pares, en las fichas de piezas, el diagnóstico y /datos-taller/. Lo ven solo los de «Quién ve los datos de taller» y la administración. Apagado: no se muestra nada de esto y /datos-taller/ da 404.",
           lambda: True, ("/datos-taller/",)),
    Modulo("pares_taller_activo", "Pares de apriete y códigos de falla",
           "Para quien vea los datos como taller o mecánico, y la administración; nunca para dueños de moto. Apagado: nadie los ve. Pensado para ofrecerlo luego como función de pago.",
           lambda: True),
    Modulo("pedir_repuestos_activo", "Pedir repuestos",
           "Botón «Pedir repuesto» en las láminas y el despiece. Prender solo cuando haya un proveedor que reciba los pedidos. Apagado: el botón no aparece.",
           lambda: False),
    Modulo("diagnostico_semantico_activo", "Buscador semántico de «Describe la falla»",
           "Cuadro de texto libre del diagnóstico con embeddings (multilingual-e5-small): en el navegador con Transformers.js si el equipo puede (descarga única ~120 MB, solo sin datos móviles) y, si no, en el servidor. Apagado: sin búsqueda semántica (si la IA también está apagada, no hay cuadro y queda el árbol guiado).",
           lambda: False),
    Modulo("diagnostico_ia_activo", "Diagnóstico con IA local (fase 2 de «Describe la falla»)",
           "Para usuarios registrados: un modelo local (Ollama) elige y explica entre las causas que ya encontró el buscador. Necesita Ollama prendido en el servidor; si tarda más de ~8 s queda el buscador solo. Apagado: no se llama al modelo.",
           lambda: False),
    Modulo("diagnostico_nube_activo", "Diagnóstico con IA en la nube (Ollama Cloud, proveedor externo)",
           "Para usuarios registrados: un modelo en la nube elige y explica entre las causas que ya encontró el buscador. El texto de la falla se envía a un proveedor externo (Ollama). Necesita OLLAMA_API_KEY en el .env; con llave va antes que la IA local. Sin llave o si falla queda el buscador solo. Apagado: no se envía nada.",
           lambda: False),
]
# Ajustes de presentación (no son módulos: no tienen rutas que apagar). Aparecen aparte en Configuración.
PRESENTACION = [
    Modulo("cifras_directorio", "Mostrar cifras en el directorio",
           "Caja con el total de talleres, verificados y con cupón en el encabezado «Talleres de confianza».", lambda: False),
    Modulo("precio_tipico", "Mostrar precio típico por servicio",
           "Nota en el directorio con el precio típico de un servicio en Medellín (con 3 talleres o más) y la referencia en «Mis precios». También muestra el $ a $$$ en las tarjetas y el orden «Menor precio». Apagado: no se muestra ni se calcula.",
           lambda: False),
    Modulo("plan_aprende", "Plan de mantenimiento que aprende de los servicios reales",
           "En el plan y los recordatorios: «según N motos como la tuya, te toca en ~800 km», con el intervalo del manual al lado. Sale de servicios verificados con PIN (anónimos, grupos de 5 motos o más); lo calcula a diario el comando calcular_intervalos_reales. Apagado: no se muestra.",
           lambda: False),
]
# Quién ve los datos de los manuales de taller (se combinan). La administración siempre ve; lo aplica garaje/fichas_manual.py
AUDIENCIA = [
    Modulo("datos_taller_ve_taller", "Talleres",
           "Cuentas de talleres publicados (la del taller y las de sus inspectores). Ven también pares de apriete y códigos.",
           lambda: True),
    Modulo("datos_taller_ve_mecanico", "Mecánicos a domicilio",
           "Mecánicos a domicilio con el perfil aprobado. Ven también pares de apriete y códigos.", lambda: False),
    Modulo("datos_taller_ve_dueno", "Dueños de moto",
           "Cualquier cuenta registrada. Nunca ven pares de apriete ni códigos de falla.", lambda: False),
]
POR_CLAVE = {m.clave: m for m in MODULOS + PRESENTACION + AUDIENCIA}


def _guardados():
    datos = cache.get(CACHE_CLAVE)
    if datos is None:
        from .models import Ajuste
        datos = dict(Ajuste.objects.values_list("clave", "valor"))
        cache.set(CACHE_CLAVE, datos, CACHE_SEGUNDOS)
    return datos


def ajuste(clave):
    """Valor efectivo del ajuste: el guardado, o el inicial de código."""
    guardado = _guardados().get(clave)
    if guardado is not None:
        return bool(guardado)
    return bool(POR_CLAVE[clave].inicial())


def invalidar():
    cache.delete(CACHE_CLAVE)


def modulos_prefijos():
    return [(m, m.prefijos) for m in MODULOS if m.prefijos]


def prefijos_apagados():
    """Rutas de los módulos apagados (para filtrar avisos y enlaces guardados)."""
    return tuple(p for m, ps in modulos_prefijos() if not ajuste(m.clave) for p in ps)


def sin_modulos_apagados(consulta):
    """Quita de un queryset de Notificacion las que llevan a un módulo apagado."""
    for p in prefijos_apagados():
        consulta = consulta.exclude(url__startswith=p)
    return consulta
