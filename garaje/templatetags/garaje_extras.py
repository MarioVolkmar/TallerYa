"""Filtros de plantilla del garaje (por ahora, leer un diccionario por clave)."""
from django import template

register = template.Library()


@register.filter
def get_item(diccionario, clave):
    """Acceso a un diccionario con clave variable en plantillas: {{ d|get_item:clave }}."""
    return diccionario.get(clave) if hasattr(diccionario, "get") else None


@register.simple_tag(takes_context=True)
def descripcion_falla(context, maximo=300):
    """Lo que la persona escribió en «Describe la falla» del diagnóstico (su sesión), para prellenar el detalle."""
    request = context.get("request")
    if request is None:
        return ""
    from garaje.vista_diagnostico_libre import descripcion_guardada
    return descripcion_guardada(request, int(maximo))
