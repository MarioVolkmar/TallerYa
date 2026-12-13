"""Sección «Qué le falta a cada moto»: estado del contenido de cada línea del catálogo y su infográfico en PDF."""
from django import forms
from django.core.cache import cache
from django.http import HttpResponse
from django.utils import timezone

from garaje import auditoria_lineas as aud

from ..permisos import solo_admin

ESTADOS = ((aud.FALTA, "Falta"), (aud.PARCIAL, "Parcial"), (aud.COMPLETO, "Completo"))


class FiltroFaltantes(forms.Form):
    q = forms.CharField(required=False, max_length=80)
    columna = forms.ChoiceField(required=False, choices=[("", "Cualquiera")] + [(c, e) for c, e, _ in aud.COLUMNAS],
                                widget=forms.Select(attrs={"class": "cs-campo campo"}))
    estado = forms.ChoiceField(required=False, choices=(("", "Todos"),) + ESTADOS,
                               widget=forms.Select(attrs={"class": "cs-campo campo"}))
    prioridad = forms.ChoiceField(required=False, choices=(("", "Todas"), ("alta", "Alta"), ("media", "Media"), ("baja", "Baja")),
                                  widget=forms.Select(attrs={"class": "cs-campo campo"}))


def fichas_en_cache():
    """La auditoría lee ~400 archivos y tarda ~1,5 s: se guarda 2 minutos para que filtrar y bajar el PDF sea rápido."""
    return cache.get_or_set("consola:faltantes", aud.auditar, 120)


def filtrar(fichas, datos):
    q = (datos.get("q") or "").strip().lower()
    columna, estado, prioridad = datos.get("columna"), datos.get("estado"), datos.get("prioridad")
    salida = []
    for f in fichas:
        if q and q not in f.nombre.lower():
            continue
        if prioridad and f.prioridad != prioridad:
            continue
        cols = [f.por_clave[columna]] if columna else f.columnas
        if estado and not any(c.estado == estado for c in cols):
            continue
        if columna and not estado and cols[0].estado == aud.COMPLETO:  # «Mapa» sin estado = a las que les falta el mapa
            continue
        salida.append(f)
    return salida


def seccion(request):
    form = FiltroFaltantes(request.GET)
    datos = form.cleaned_data if form.is_valid() else {}
    fichas = fichas_en_cache()
    filas = filtrar(fichas, datos)
    return "consola/faltantes.html", {
        "form": form, "fichas": filas, "total": len(fichas), "resumen": aud.resumen(fichas),
        "columnas": [(c, e, aud.CORTA[c]) for c, e, _ in aud.COLUMNAS], "filtrado": any(datos.values()) if datos else False,
    }


@solo_admin
def pdf(request):
    from ..faltantes_pdf import generar
    fichas = fichas_en_cache()
    contenido = generar(fichas, aud.resumen(fichas), timezone.localtime())
    respuesta = HttpResponse(contenido, content_type="application/pdf")
    respuesta["Content-Disposition"] = f'attachment; filename="tallerya-que-falta-{timezone.localdate():%Y-%m-%d}.pdf"'
    return respuesta
