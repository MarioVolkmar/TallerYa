from django.contrib import admin

from .models import FotoPublicacion, Publicacion


class FotoInline(admin.TabularInline):
    model = FotoPublicacion
    extra = 0


@admin.register(Publicacion)
class PublicacionAdmin(admin.ModelAdmin):
    list_display = ["pk", "titulo", "precio", "barrio", "estado", "vence", "vendedor"]
    list_filter = ["estado"]
    search_fields = ["moto_texto", "marca_texto", "linea__nombre", "vendedor__email"]
    raw_id_fields = ["vendedor", "inspeccion", "linea"]
    readonly_fields = ["publicada", "vence"]
    inlines = [FotoInline]
