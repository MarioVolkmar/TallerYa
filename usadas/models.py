"""Marketplace de motos usadas: publicaciones gratis de cuentas registradas, con moderación previa del admin, 30 días
de vigencia y sello, puntaje y destacado cuando la moto tiene una inspección TallerYa vigente."""
from datetime import timedelta

from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.urls import reverse
from django.utils import timezone

from garaje.models import LineaMoto

DIAS_VIGENCIA = 30
MAX_FOTOS = 8


class PublicacionQuerySet(models.QuerySet):
    def visibles(self):
        return self.filter(estado=Publicacion.Estado.PUBLICADA, vence__gte=timezone.localdate())


class Publicacion(models.Model):
    class Estado(models.TextChoices):
        POR_REVISAR = "por_revisar", "Por revisar"
        PUBLICADA = "publicada", "Publicada"
        RECHAZADA = "rechazada", "Rechazada"
        VENDIDA = "vendida", "Vendida"
        RETIRADA = "retirada", "Retirada"

    vendedor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="publicaciones")
    linea = models.ForeignKey(LineaMoto, on_delete=models.SET_NULL, null=True, blank=True, related_name="publicaciones")
    marca_texto = models.CharField("marca (si no está en la lista)", max_length=60, blank=True)
    moto_texto = models.CharField("línea (si no está en la lista)", max_length=80, blank=True)
    modelo = models.PositiveSmallIntegerField("modelo (año)", validators=[MinValueValidator(1980), MaxValueValidator(2100)])
    km = models.PositiveIntegerField("kilometraje")
    precio = models.PositiveIntegerField(validators=[MinValueValidator(500_000), MaxValueValidator(500_000_000)])
    barrio = models.ForeignKey("talleres.Barrio", on_delete=models.PROTECT, related_name="publicaciones_usadas")
    lat = models.DecimalField("latitud del pin", max_digits=8, decimal_places=5, null=True, blank=True)
    lng = models.DecimalField("longitud del pin", max_digits=8, decimal_places=5, null=True, blank=True)
    punto_exacto = models.BooleanField("mostrar el punto exacto", default=False,
                                       help_text="Si el vendedor lo marca, el detalle muestra el pin; si no, solo la zona aproximada.")
    descripcion = models.TextField("descripción", max_length=1500,
                                   help_text="Estado, mantenimientos, papeles al día, por qué la vendes")
    whatsapp = models.CharField("WhatsApp de contacto", max_length=12, help_text="Formato 57XXXXXXXXXX")
    video_archivo = models.FileField("video (archivo)", upload_to="usadas/videos/", blank=True,
                                     help_text="MP4, MOV o WEBM de hasta 60 s y 50 MB (usadas/video_archivo.py)")
    video = models.URLField("video (enlace)", max_length=200, blank=True,
                            help_text="Alternativa al archivo: enlace de YouTube o TikTok.")
    estado = models.CharField(max_length=12, choices=Estado.choices, default=Estado.POR_REVISAR)
    motivo_rechazo = models.CharField(max_length=200, blank=True)
    inspeccion = models.ForeignKey("inspecciones.Inspeccion", on_delete=models.SET_NULL, null=True, blank=True,
                                   related_name="publicaciones")
    publicada = models.DateTimeField(null=True, blank=True, editable=False)
    vence = models.DateField(null=True, blank=True, editable=False)
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    objects = PublicacionQuerySet.as_manager()

    class Meta:
        ordering = ["-publicada", "-creado"]
        verbose_name = "publicación de moto usada"
        verbose_name_plural = "publicaciones de motos usadas"
        indexes = [models.Index(fields=["estado", "vence"], name="usada_visible_idx")]

    def __str__(self):
        return f"{self.titulo} · ${self.precio:,}".replace(",", ".")

    @property
    def marca(self):
        return self.linea.marca.nombre if self.linea else self.marca_texto

    @property
    def titulo(self):
        nombre = str(self.linea) if self.linea else f"{self.marca_texto} {self.moto_texto}".strip()
        return f"{nombre} {self.modelo}"

    def get_absolute_url(self):
        return reverse("usadas:detalle", args=[self.pk])

    def aprobar(self, ahora=None):
        ahora = ahora or timezone.now()
        self.estado = self.Estado.PUBLICADA
        self.motivo_rechazo = ""
        self.publicada = ahora
        self.vence = timezone.localdate(ahora) + timedelta(days=DIAS_VIGENCIA)

    @property
    def pin(self):
        """(lat, lng) si el vendedor eligió mostrar el punto exacto y lo marcó; si no, None (solo se ve la zona)."""
        return (float(self.lat), float(self.lng)) if self.punto_exacto and self.lat is not None and self.lng is not None else None

    @property
    def visible(self):
        return self.estado == self.Estado.PUBLICADA and bool(self.vence) and self.vence >= timezone.localdate()

    @property
    def tiene_video(self):
        return bool(self.video_archivo) or bool(self.video_reproductor)

    @property
    def video_reproductor(self):
        """URL del iframe del enlace (YouTube o TikTok); None si hay archivo subido, que tiene prioridad."""
        if self.video_archivo or not self.video:
            return None
        from .video import reproductor
        return reproductor(self.video)

    @property
    def video_miniatura(self):
        if self.video_archivo or not self.video:
            return None
        from .video import miniatura
        return miniatura(self.video)

    @property
    def inspeccion_vigente(self):
        """La inspección enlazada, si sigue vigente (30 días); si no, None."""
        i = self.inspeccion
        return i if i and i.vigente else None

    @property
    def certificada(self):
        i = self.inspeccion_vigente
        return bool(i and i.certificada)


def ruta_foto(instancia, nombre):
    return f"usadas/{nombre}"


class FotoPublicacion(models.Model):
    publicacion = models.ForeignKey(Publicacion, on_delete=models.CASCADE, related_name="fotos")
    imagen = models.ImageField(upload_to=ruta_foto)
    orden = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["orden", "id"]

    def __str__(self):
        return f"Foto de {self.publicacion_id}"
