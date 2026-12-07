from django import forms

from inspecciones.forms import limpiar_foto
from talleres.forms import EstiloMixin
from talleres.models import Barrio
from talleres.utils import normalizar_celular

from .models import MAX_FOTOS, Publicacion
from .video import VideoInvalido
from .video import normalizar as normalizar_video
from .video_archivo import ACEPTA, MAX_MB, MAX_SEGUNDOS, limpiar_video


class VariasFotos(forms.ClearableFileInput):
    allow_multiple_selected = True


class CampoFotos(forms.FileField):
    widget = VariasFotos

    def clean(self, data, initial=None):
        unica = super().clean
        if isinstance(data, (list, tuple)):
            return [unica(d, initial) for d in data if d]
        return [unica(data, initial)] if data else []


class CampoEntero(forms.IntegerField):
    """Entero que acepta separadores de miles («8.500.000», «15 000 km»)."""

    def to_python(self, value):
        if isinstance(value, str):
            value = "".join(c for c in value if c.isdigit())
        return super().to_python(value)


def _miles(attrs):
    return forms.TextInput(attrs={"inputmode": "numeric", "autocomplete": "off", "data-miles": "", **attrs})


def _agrupar(inicio, filas):
    """Opciones [(valor, texto)] agrupadas por el primer dato de cada fila (marca o municipio), en orden de llegada."""
    grupos = {}
    for grupo, pk, texto in filas:
        grupos.setdefault(grupo, []).append((pk, texto))
    return inicio + list(grupos.items())


class PublicacionForm(EstiloMixin, forms.ModelForm):
    fotos = CampoFotos(label="Fotos", required=False,
                       widget=VariasFotos(attrs={"accept": "image/jpeg,image/png,image/webp", "data-fotos": MAX_FOTOS}),
                       help_text=f"Hasta {MAX_FOTOS}. La primera es la portada.")
    quitar_video = forms.BooleanField(label="Quitar el video", required=False)

    class Meta:
        model = Publicacion
        fields = ["linea", "marca_texto", "moto_texto", "modelo", "km", "precio", "barrio", "lat", "lng", "punto_exacto", "whatsapp", "descripcion", "video_archivo", "video"]
        field_classes = {"precio": CampoEntero, "km": CampoEntero, "video": forms.CharField}
        widgets = {"descripcion": forms.Textarea(attrs={"rows": 5, "maxlength": 1500,
                                                        "placeholder": "Ej: única dueña, mantenimientos en concesionario, SOAT y técnico-mecánica al día, llantas nuevas."}),
                   "precio": _miles({"placeholder": "8.500.000"}),
                   "km": _miles({"placeholder": "15.000"}),
                   "modelo": forms.NumberInput(attrs={"placeholder": "2021", "inputmode": "numeric"}),
                   "marca_texto": forms.TextInput(attrs={"placeholder": "Ej: Kymco"}),
                   "moto_texto": forms.TextInput(attrs={"placeholder": "Ej: Agility 125"}),
                   "video": forms.TextInput(attrs={"placeholder": "youtube.com/… o tiktok.com/…", "inputmode": "url",
                                                   "autocomplete": "off"}),
                   "video_archivo": forms.FileInput(attrs={"accept": ACEPTA, "data-video-archivo": MAX_MB,
                                                           "data-video-segundos": MAX_SEGUNDOS}),
                   "punto_exacto": forms.CheckboxInput(attrs={"class": "vt-casilla"}),
                   "lat": forms.HiddenInput(), "lng": forms.HiddenInput(),
                   "linea": forms.Select(attrs={"data-combobox": "", "data-nativo": "", "data-buscar": "Busca tu moto: marca o línea"}),
                   "barrio": forms.Select(attrs={"data-combobox": "", "data-nativo": "", "data-buscar": "Busca tu barrio o municipio"}),
                   "whatsapp": forms.TextInput(attrs={"placeholder": "300 123 4567", "inputmode": "tel", "autocomplete": "tel"})}
        labels = {"linea": "Marca y línea", "marca_texto": "Marca", "moto_texto": "Línea", "modelo": "Modelo (año)",
                  "km": "Kilometraje", "precio": "Precio", "barrio": "Barrio", "punto_exacto": "Mostrar el punto exacto en el mapa", "whatsapp": "WhatsApp", "descripcion": "Descripción",
                  "video": "Enlace de YouTube o TikTok", "video_archivo": "Video"}
        help_texts = {"whatsapp": "Los interesados te escriben aquí. No mostramos tu correo.",
                      "barrio": "Mostramos solo la zona, nunca tu dirección.",
                      "descripcion": "Estado, mantenimientos, papeles al día y por qué la vendes."}

    def __init__(self, *args, fotos_actuales=0, **kwargs):
        super().__init__(*args, **kwargs)
        self.fotos_actuales = fotos_actuales
        self.fields["linea"].queryset = self.fields["linea"].queryset.filter(activo=True).select_related("marca")
        self.fields["linea"].choices = _agrupar(
            [("", "Elige tu moto")], ((l.marca.nombre, l.pk, l.nombre) for l in self.fields["linea"].queryset.order_by("marca__nombre", "nombre")))
        self.fields["linea"].required = False
        self.fields["linea"].empty_label = "Elige tu moto"
        self.fields["barrio"].queryset = Barrio.objects.all()
        self.fields["barrio"].choices = _agrupar(
            [("", "Elige el barrio")], ((b.ciudad, b.pk, b.nombre) for b in Barrio.objects.order_by("ciudad", "nombre")))

    def clean_video(self):
        url = (self.cleaned_data.get("video") or "").strip()
        if not url:
            return ""
        try:
            return normalizar_video(url)
        except VideoInvalido as e:
            raise forms.ValidationError(str(e))

    def clean_video_archivo(self):
        return limpiar_video(self.cleaned_data.get("video_archivo"))

    def clean_whatsapp(self):
        return normalizar_celular(self.cleaned_data["whatsapp"])

    def clean_fotos(self):
        fotos = self.cleaned_data.get("fotos") or []
        if self.fotos_actuales + len(fotos) > MAX_FOTOS:
            raise forms.ValidationError(f"Máximo {MAX_FOTOS} fotos en total.")
        return [limpiar_foto(f) for f in fotos]

    def clean(self):
        datos = super().clean()
        if not datos.get("linea") and not ((datos.get("marca_texto") or "").strip() and (datos.get("moto_texto") or "").strip()):
            self.add_error("moto_texto", "Elige la línea de la lista o escribe la marca y la línea.")
        if not datos.get("punto_exacto"):
            datos["lat"] = datos["lng"] = None  # sin permiso de mostrarlo, no guardamos el punto
        elif datos.get("lat") is None or datos.get("lng") is None:
            self.add_error("punto_exacto", "Toca el mapa para marcar el punto o quita esta casilla.")
        elif not (5.9 <= datos["lat"] <= 6.5 and -75.8 <= datos["lng"] <= -75.2):
            self.add_error("punto_exacto", "El punto debe estar en el Valle de Aburrá.")
        if self.fotos_actuales == 0 and not datos.get("fotos") and not self.errors.get("fotos"):
            self.add_error("fotos", "Sube al menos una foto de la moto.")
        return datos


class FiltrosForm(forms.Form):
    marca = forms.CharField(required=False)
    linea = forms.IntegerField(required=False)
    precio_min = CampoEntero(required=False, min_value=0)
    precio_max = CampoEntero(required=False, min_value=0)
    anio_min = forms.IntegerField(required=False, min_value=1980, max_value=2100)
    anio_max = forms.IntegerField(required=False, min_value=1980, max_value=2100)
    barrio = forms.IntegerField(required=False)
    zona = forms.CharField(required=False, max_length=40)  # id de barrio o «m:Municipio»
    certificadas = forms.BooleanField(required=False)
