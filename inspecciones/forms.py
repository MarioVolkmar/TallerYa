import re

from django import forms
from django.utils import timezone

from talleres.forms import EstiloMixin
from talleres.subidas import IMAGENES, reducir_foto, renombrar, tipo_real

from .models import Inspeccion, Punto, Resultado, RevisionLegal, Seccion

MAX_FOTO = 8 * 1024 * 1024
PLACA = re.compile(r"^[A-Z]{3}\d{2}[A-Z]?$")


def limpiar_foto(archivo):
    """Comprueba que sea una imagen de verdad, la reduce (sin EXIF ni ubicación) y le pone nombre aleatorio."""
    if not archivo or not hasattr(archivo, "content_type"):
        return archivo  # sin archivo nuevo (se conserva el guardado)
    if archivo.size > MAX_FOTO:
        raise forms.ValidationError("La foto pesa más de 8 MB.")
    tipo = tipo_real(archivo, IMAGENES)
    if not tipo:
        raise forms.ValidationError("Sube una foto JPG, PNG o WEBP.")
    reducida = reducir_foto(archivo)
    return renombrar(reducida, reducida.name.rsplit(".", 1)[-1]) if reducida else renombrar(archivo, tipo)


class PedidoForm(EstiloMixin, forms.ModelForm):
    class Meta:
        model = Inspeccion
        fields = ["enlace_anuncio", "placa", "linea", "moto_texto", "tipo", "modelo", "barrio", "direccion",
                  "telefono", "fecha_preferida", "notas"]
        widgets = {
            "fecha_preferida": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "notas": forms.Textarea(attrs={"rows": 3, "placeholder": "Lo que te preocupa de la moto, quién la vende…"}),
            "enlace_anuncio": forms.URLInput(attrs={"placeholder": "https://… (Marketplace, OLX, TuCarro…)"}),
            "placa": forms.TextInput(attrs={"placeholder": "ABC12D", "autocapitalize": "characters"}),
        }
        labels = {"linea": "Línea", "tipo": "Tipo de moto"}

    def __init__(self, *args, paquete=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.paquete = paquete
        self.fields["linea"].queryset = self.fields["linea"].queryset.filter(activo=True).select_related("marca")
        self.fields["linea"].required = False
        self.fields["linea"].empty_label = "No está en la lista"
        if paquete and not paquete.a_domicilio:
            for nombre in ("barrio", "direccion", "fecha_preferida"):
                del self.fields[nombre]
        else:
            self.fields["barrio"].required = True
            self.fields["direccion"].required = True
            self.fields["fecha_preferida"].required = True

    def clean_placa(self):
        placa = re.sub(r"[\s-]", "", self.cleaned_data.get("placa", "")).upper()
        if placa and not PLACA.match(placa):
            raise forms.ValidationError("Escribe la placa como ABC12D o ABC123.")
        return placa

    def clean_fecha_preferida(self):
        fecha = self.cleaned_data.get("fecha_preferida")
        if fecha and fecha < timezone.localdate():
            raise forms.ValidationError("Elige una fecha de hoy en adelante.")
        return fecha

    def clean(self):
        datos = super().clean()
        if not datos.get("enlace_anuncio") and not datos.get("placa"):
            raise forms.ValidationError("Pega el enlace del anuncio o escribe la placa de la moto.")
        if not datos.get("linea") and not (datos.get("moto_texto") or "").strip():
            self.add_error("moto_texto", "Escribe la marca y la línea, o elígela de la lista.")
        return datos


class AgendarForm(forms.Form):
    fecha = forms.DateField(widget=forms.DateInput(attrs={"type": "date"}))
    hora = forms.TimeField(required=False, widget=forms.TimeInput(attrs={"type": "time"}))


class DatosMotoForm(EstiloMixin, forms.ModelForm):
    class Meta:
        model = Inspeccion
        fields = ["km", "vin", "numero_motor"]
        widgets = {"km": forms.NumberInput(attrs={"inputmode": "numeric"}),
                   "vin": forms.TextInput(attrs={"autocapitalize": "characters"}),
                   "numero_motor": forms.TextInput(attrs={"autocapitalize": "characters"})}


class ConclusionForm(EstiloMixin, forms.ModelForm):
    class Meta:
        model = Inspeccion
        fields = ["conclusion"]
        widgets = {"conclusion": forms.Textarea(attrs={"rows": 5, "placeholder": "Lo más importante para el comprador, en dos o tres frases"})}


class FotoLlegadaForm(forms.Form):
    foto = forms.ImageField()

    def clean_foto(self):
        return limpiar_foto(self.cleaned_data.get("foto"))


class ResultadoForm(forms.ModelForm):
    class Meta:
        model = Resultado
        fields = ["estado", "nota", "foto"]
        widgets = {"estado": forms.RadioSelect, "foto": forms.FileInput(attrs={"accept": "image/*", "capture": "environment"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["estado"].required = False  # la foto puede llegar antes que la calificación

    def clean_estado(self):
        return self.cleaned_data.get("estado") or self.instance.estado

    def clean_foto(self):
        return limpiar_foto(self.cleaned_data.get("foto"))


class LegalForm(EstiloMixin, forms.ModelForm):
    class Meta:
        model = RevisionLegal
        fields = ["runt_estado", "runt_consulta", "runt_notas", "runt_captura", "simit_estado", "simit_consulta", "simit_notas",
                  "simit_captura", "prenda", "impuestos", "soat_vence", "tecnicomecanica_vence", "tecnicomecanica_no_exige"]
        labels = {"impuestos": "Impuesto vehicular", "prenda": "Prenda (registro de garantías mobiliarias)"}
        fecha = forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")
        widgets = {"runt_consulta": fecha, "simit_consulta": fecha, "soat_vence": fecha, "tecnicomecanica_vence": fecha,"runt_captura": forms.FileInput(attrs={"accept": "image/*"}),
                   "simit_captura": forms.FileInput(attrs={"accept": "image/*"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        hoy = timezone.localdate()
        for campo in ("runt_consulta", "simit_consulta"):  # la consulta casi siempre es del mismo día
            if not getattr(self.instance, campo):
                self.initial.setdefault(campo, hoy)

    def clean_runt_captura(self):
        return limpiar_foto(self.cleaned_data.get("runt_captura"))

    def clean_simit_captura(self):
        return limpiar_foto(self.cleaned_data.get("simit_captura"))


class SeccionForm(forms.ModelForm):
    class Meta:
        model = Seccion
        fields = ["nombre", "descripcion", "en_remota", "activo"]
        labels = {"descripcion": "Aviso para el perito", "activo": "Activa"}


class PuntoForm(forms.ModelForm):
    class Meta:
        model = Punto
        fields = ["texto", "ayuda", "peso", "aplica", "critico", "foto_obligatoria", "activo"]
        labels = {"texto": "Punto", "activo": "Activo"}
        widgets = {"ayuda": forms.Textarea(attrs={"rows": 2})}
