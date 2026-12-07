from django.contrib import admin

from .models import FotoLlegada, Inspeccion, Inspector, Paquete, Protocolo, Punto, Resultado, RevisionLegal, Seccion


@admin.register(Paquete)
class PaqueteAdmin(admin.ModelAdmin):
    list_display = ["nombre", "precio", "modalidad", "incluye_tecnica", "incluye_legal", "acompanamiento", "activo", "orden"]
    list_editable = ["precio", "activo", "orden"]
    prepopulated_fields = {"slug": ["nombre"]}


class PuntoInline(admin.TabularInline):
    model = Punto
    extra = 1
    fields = ["texto", "ayuda", "aplica", "peso", "critico", "foto_obligatoria", "orden", "activo"]


@admin.register(Seccion)
class SeccionAdmin(admin.ModelAdmin):
    list_display = ["nombre", "en_remota", "orden", "activo"]
    list_editable = ["en_remota", "orden", "activo"]
    inlines = [PuntoInline]


@admin.register(Protocolo)
class ProtocoloAdmin(admin.ModelAdmin):
    list_display = ["version", "publicado", "publicado_por", "nota"]
    readonly_fields = ["version", "contenido", "publicado", "publicado_por"]


@admin.register(Inspector)
class InspectorAdmin(admin.ModelAdmin):
    list_display = ["usuario", "taller", "activo", "creado"]
    raw_id_fields = ["usuario", "taller"]


class ResultadoInline(admin.TabularInline):
    model = Resultado
    extra = 0
    fields = ["codigo", "seccion", "texto", "estado", "nota"]
    readonly_fields = ["codigo", "seccion", "texto"]
    can_delete = False


class LegalInline(admin.StackedInline):
    model = RevisionLegal
    extra = 0
    fields = ["runt_estado", "runt_notas", "simit_estado", "simit_notas"]


class FotoLlegadaInline(admin.TabularInline):
    model = FotoLlegada
    extra = 0


@admin.register(Inspeccion)
class InspeccionAdmin(admin.ModelAdmin):
    list_display = ["pk", "nombre_moto", "paquete", "estado", "puntaje", "vence", "comprador", "creado"]
    list_filter = ["estado", "paquete"]
    search_fields = ["placa", "codigo", "comprador__email", "moto_texto"]
    raw_id_fields = ["comprador", "inspector", "cita", "linea"]
    readonly_fields = ["codigo", "protocolo_version", "criticos_mal", "puntaje", "puntajes", "terminada", "vence", "moto_garaje", "publicacion_id"]
    inlines = [LegalInline, FotoLlegadaInline, ResultadoInline]
