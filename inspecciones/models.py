"""Inspecciones de motos usadas antes de la compra (peritaje técnico y revisión legal manual).

Es una inspección técnica en la fecha indicada, no una garantía (DESCARGO). No se calcula ni se muestra precio de la moto:
el informe se limita al peritaje (decisión de Mario, 5-dic).
"""
import secrets
from datetime import timedelta
from pathlib import Path
from uuid import uuid4

from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils import timezone

from garaje.models import SPECS_POR_TIPO, LineaMoto, TareaMantenimiento, Tipo, almacen_privado

DIAS_VIGENCIA = 30
DESCARGO = ("Muestra el estado de la moto el día de la inspección, según la lista de puntos de TallerYa. No es una "
            "garantía: no cubre lo que solo se ve desarmando ni lo que falle después. Los papeles se consultaron a mano "
            "en RUNT y SIMIT en las fechas indicadas; antes de pagar, vuelve a consultarlos.")
Aplica = TareaMantenimiento.Aplica
PESOS = [(1, "1 · detalle"), (2, "2 · importante"), (3, "3 · decisivo")]


class AplicaPunto(models.TextChoices):
    """Cuándo sale un punto: las reglas del plan de mantenimiento más suspensión y cilindraje (ficha de la línea)."""
    TODAS = "todas", "Todas las motos"
    CADENA = "cadena", "Con cadena"
    CVT = "cvt", "Con correa CVT"
    LIQUIDO = "liquido", "Con refrigeración líquida"
    DISCO_DEL = "disco_del", "Freno delantero de disco"
    TAMBOR_DEL = "tambor_del", "Freno delantero de tambor"
    DISCO_TRAS = "disco_tras", "Freno trasero de disco"
    TAMBOR_TRAS = "tambor_tras", "Freno trasero de tambor"
    MONO = "mono", "Con monoamortiguador"
    DOBLE = "doble", "Con doble amortiguador"
    MAS_125 = "mas_125", "De más de 125 cc"


def aplica_a(aplica, specs):
    if aplica == AplicaPunto.MONO:
        return specs.get("suspension_trasera") == "mono"
    if aplica == AplicaPunto.DOBLE:
        return specs.get("suspension_trasera") == "doble"
    if aplica == AplicaPunto.MAS_125:
        return (specs.get("cilindraje") or 0) > 125
    return TareaMantenimiento(aplica=aplica).aplica_a(specs)


def ruta_evidencia(instancia, nombre):
    # Nombre aleatorio: no revela la placa ni el nombre del archivo original
    return f"inspecciones/{uuid4().hex}{Path(nombre).suffix.lower()}"


class Paquete(models.Model):
    class Modalidad(models.TextChoices):
        REMOTA = "remota", "Remota (sin ir a la moto)"
        DOMICILIO = "domicilio", "A domicilio (vamos a donde está la moto)"

    nombre = models.CharField(max_length=80)
    slug = models.SlugField(unique=True)
    resumen = models.CharField(max_length=200)
    incluye = models.TextField(help_text="Un punto por línea")
    precio = models.PositiveIntegerField()
    modalidad = models.CharField(max_length=10, choices=Modalidad.choices, default=Modalidad.DOMICILIO)
    incluye_tecnica = models.BooleanField("incluye la revisión técnica (lista de puntos)", default=True)
    incluye_legal = models.BooleanField("incluye la revisión legal (RUNT y SIMIT)", default=True)
    acompanamiento = models.BooleanField("acompaña la compra y el traspaso", default=False)
    activo = models.BooleanField(default=True)
    orden = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["orden", "precio"]

    def __str__(self):
        return self.nombre

    @property
    def lista_incluye(self):
        return [l.strip() for l in self.incluye.splitlines() if l.strip()]

    @property
    def a_domicilio(self):
        return self.modalidad == self.Modalidad.DOMICILIO


class Protocolo(models.Model):
    """Versión publicada del protocolo de peritaje (copia congelada de secciones y puntos). Las secciones y puntos
    vivos son el borrador que se edita en la consola; cada inspección se prepara con la última versión y guarda su número."""
    version = models.PositiveSmallIntegerField(unique=True)
    contenido = models.JSONField(default=list, help_text="[{nombre, descripcion, en_remota, puntos: [{id, codigo, texto, ayuda, peso, critico, foto_obligatoria, aplica}]}]")
    nota = models.CharField("qué cambió", max_length=200, blank=True)
    publicado = models.DateTimeField(default=timezone.now)
    publicado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="+")

    class Meta:
        ordering = ["-version"]
        verbose_name = "versión del protocolo"
        verbose_name_plural = "versiones del protocolo"

    def __str__(self):
        return f"Protocolo v{self.version}"

    def puntos(self):
        return [p for s in self.contenido for p in s["puntos"]]

    @property
    def cuentas(self):
        puntos = self.puntos()
        return {"secciones": len(self.contenido), "puntos": len(puntos), "criticos": sum(p["critico"] for p in puntos),
                "fotos": sum(p["foto_obligatoria"] for p in puntos)}


class Seccion(models.Model):
    """Sección del protocolo (documentos, motor, frenos…): agrupa puntos y muestra su subtotal 0-100."""
    nombre = models.CharField(max_length=80)
    descripcion = models.CharField("descripción", max_length=200, blank=True, help_text="Aviso para el perito (sale arriba de la sección)")
    en_remota = models.BooleanField("va en la revisión remota", default=False)
    orden = models.PositiveSmallIntegerField(default=0)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ["orden", "nombre"]
        verbose_name = "sección de la lista"
        verbose_name_plural = "secciones de la lista"

    def __str__(self):
        return self.nombre


class Punto(models.Model):
    """Punto de la lista. `aplica` usa la misma regla que el plan de mantenimiento (ficha de la línea)."""
    seccion = models.ForeignKey(Seccion, on_delete=models.CASCADE, related_name="puntos")
    texto = models.CharField(max_length=160)
    ayuda = models.CharField("qué se mira", max_length=300, blank=True, help_text="Lo ve el perito debajo del punto")
    aplica = models.CharField(max_length=12, choices=AplicaPunto.choices, default=AplicaPunto.TODAS)
    peso = models.PositiveSmallIntegerField(choices=PESOS, default=2)
    critico = models.BooleanField("crítico", default=False, help_text="Si sale «Mal», el informe no lleva sello")
    foto_obligatoria = models.BooleanField(default=False)
    orden = models.PositiveSmallIntegerField(default=0)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ["seccion__orden", "orden", "id"]
        verbose_name = "punto de la lista"
        verbose_name_plural = "puntos de la lista"

    def __str__(self):
        return self.texto

    def aplica_a(self, specs):
        return aplica_a(self.aplica, specs)


class Inspector(models.Model):
    """Quién puede hacer inspecciones. Hoy el equipo de TallerYa (staff); `taller` queda listo para talleres aliados
    (fase 2: sin pantallas aún)."""
    usuario = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="inspector")
    taller = models.ForeignKey("talleres.Taller", on_delete=models.SET_NULL, null=True, blank=True,
                               related_name="inspectores", help_text="Taller aliado (fase 2)")
    activo = models.BooleanField(default=True)
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "inspectores"

    def __str__(self):
        return self.usuario.get_full_name() or self.usuario.username


def puede_inspeccionar(usuario):
    if not usuario.is_authenticated:
        return False
    if usuario.is_staff:
        return True
    inspector = getattr(usuario, "inspector", None)
    return bool(inspector and inspector.activo and inspector.taller_id is None)  # aliados: fase 2


def _codigo():
    return secrets.token_hex(5).upper()


class Inspeccion(models.Model):
    class Estado(models.TextChoices):
        PEDIDA = "pedida", "Esperando el pago"
        PAGADA = "pagada", "Pagada, por agendar"
        AGENDADA = "agendada", "Agendada"
        EN_CURSO = "en_curso", "En revisión"
        TERMINADA = "terminada", "Terminada"
        CANCELADA = "cancelada", "Cancelada"

    comprador = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="inspecciones")
    paquete = models.ForeignKey(Paquete, on_delete=models.PROTECT, related_name="inspecciones")
    precio = models.PositiveIntegerField(help_text="Precio del paquete al pedirla")
    estado = models.CharField(max_length=10, choices=Estado.choices, default=Estado.PEDIDA)
    # La moto: enlace del anuncio o placa (al menos uno)
    enlace_anuncio = models.URLField("enlace del anuncio", max_length=400, blank=True)
    placa = models.CharField(max_length=8, blank=True)
    linea = models.ForeignKey(LineaMoto, on_delete=models.SET_NULL, null=True, blank=True, related_name="inspecciones")
    moto_texto = models.CharField("marca y línea (si no está en la lista)", max_length=80, blank=True)
    tipo = models.CharField(max_length=10, choices=Tipo.choices, default=Tipo.CALLE,
                            help_text="Para adaptar la lista si la línea no está en el catálogo")
    modelo = models.PositiveSmallIntegerField("modelo (año)", null=True, blank=True)
    # Dónde y cuándo (a domicilio)
    barrio = models.ForeignKey("talleres.Barrio", on_delete=models.SET_NULL, null=True, blank=True)
    direccion = models.CharField("dirección o punto de encuentro", max_length=200, blank=True)
    telefono = models.CharField("celular", max_length=20)
    fecha_preferida = models.DateField(null=True, blank=True)
    notas = models.TextField(blank=True, max_length=600)
    publicacion_id = models.PositiveIntegerField(null=True, blank=True, editable=False,
                                                 help_text="Publicación de usadas que se certifica (sin FK: evita el ciclo)")
    # Pago (Nequi, se confirma a mano como Plus) y agenda (cita del taller interno «TallerYa Inspecciones»)
    referencia_pago = models.CharField(max_length=120, blank=True)
    cita = models.OneToOneField("talleres.SolicitudCita", on_delete=models.SET_NULL, null=True, blank=True,
                                related_name="inspeccion")
    inspector = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
                                  related_name="inspecciones_hechas")
    # Resultado
    km = models.PositiveIntegerField("kilometraje en el tablero", null=True, blank=True)
    vin = models.CharField("número de chasis (VIN)", max_length=30, blank=True)
    numero_motor = models.CharField("número de motor", max_length=30, blank=True)
    conclusion = models.TextField("conclusión del inspector", blank=True, max_length=1500)
    puntajes = models.JSONField(default=list, blank=True, editable=False, help_text="[{seccion, puntaje}]")
    puntaje = models.PositiveSmallIntegerField(null=True, blank=True, editable=False)
    criticos_mal = models.PositiveSmallIntegerField("puntos críticos en «Mal»", default=0, editable=False)
    protocolo_version = models.PositiveSmallIntegerField("versión del protocolo", null=True, blank=True, editable=False)
    codigo = models.CharField(max_length=12, unique=True, default=_codigo, editable=False)
    terminada = models.DateTimeField(null=True, blank=True, editable=False)
    vence = models.DateField(null=True, blank=True, editable=False)
    moto_garaje = models.ForeignKey("garaje.Moto", on_delete=models.SET_NULL, null=True, blank=True,
                                    related_name="inspecciones", editable=False)
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-creado"]
        verbose_name = "inspección"
        verbose_name_plural = "inspecciones"

    def __str__(self):
        return f"Inspección #{self.pk} · {self.nombre_moto}"

    @property
    def nombre_moto(self):
        base = str(self.linea) if self.linea else (self.moto_texto or "Moto")
        return f"{base} {self.modelo}" if self.modelo else base

    def specs(self):
        if self.linea:
            return self.linea.specs()
        return {"tipo": self.tipo, **SPECS_POR_TIPO[self.tipo]}

    @property
    def vigente(self):
        return bool(self.estado == self.Estado.TERMINADA and self.vence and self.vence >= timezone.localdate())

    @property
    def certificada(self):
        """Sello «Moto certificada TallerYa»: inspección completa vigente con 70 o más y ningún punto crítico en «Mal»."""
        if not (self.vigente and self.paquete.incluye_tecnica and (self.puntaje or 0) >= PUNTAJE_SELLO and not self.criticos_mal):
            return False
        legal = getattr(self, "legal", None)
        problema = RevisionLegal.Estado.PROBLEMA
        return not (legal and problema in (legal.runt_estado, legal.simit_estado))

    def get_absolute_url(self):
        return reverse("inspecciones:detalle", args=[self.pk])

    def url_verificar(self):
        return reverse("inspecciones:verificar", args=[self.codigo])

    def cerrar(self, ahora=None):
        ahora = ahora or timezone.now()
        self.estado = self.Estado.TERMINADA
        self.terminada = ahora
        self.vence = timezone.localdate(ahora) + timedelta(days=DIAS_VIGENCIA)


PUNTAJE_SELLO = 70


class Resultado(models.Model):
    """Un punto revisado (copia del texto: la lista puede cambiar después sin tocar informes viejos)."""

    class Estado(models.TextChoices):
        PENDIENTE = "pendiente", "Sin revisar"
        BIEN = "bien", "Bien"
        REGULAR = "regular", "Para atender pronto"
        MAL = "mal", "Mal / urgente"
        NO_APLICA = "no_aplica", "No aplica"

    inspeccion = models.ForeignKey(Inspeccion, on_delete=models.CASCADE, related_name="resultados")
    punto = models.ForeignKey(Punto, on_delete=models.SET_NULL, null=True, blank=True)
    seccion = models.CharField(max_length=80)
    seccion_orden = models.PositiveSmallIntegerField(default=0)
    seccion_descripcion = models.CharField(max_length=200, blank=True)
    codigo = models.CharField(max_length=8, blank=True, help_text="Número del punto en el protocolo (3.2)")
    peso = models.PositiveSmallIntegerField(default=1)
    critico = models.BooleanField(default=False)
    texto = models.CharField(max_length=160)
    ayuda = models.CharField(max_length=300, blank=True)
    foto_obligatoria = models.BooleanField(default=False)
    estado = models.CharField(max_length=10, choices=Estado.choices, default=Estado.PENDIENTE)
    nota = models.CharField(max_length=300, blank=True)
    foto = models.ImageField(storage=almacen_privado, upload_to=ruta_evidencia, blank=True)
    orden = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["seccion_orden", "orden", "id"]

    def __str__(self):
        return self.texto

    @property
    def falta_foto(self):
        return self.foto_obligatoria and self.estado != self.Estado.NO_APLICA and not self.foto


class FotoLlegada(models.Model):
    """Fotos generales al llegar (sin calificar): los 4 costados, el tablero con el kilometraje y la moto con la placa."""

    class Vista(models.TextChoices):
        FRENTE = "frente", "Frente"
        ATRAS = "atras", "Atrás"
        IZQUIERDA = "izquierda", "Lado izquierdo"
        DERECHA = "derecha", "Lado derecho"
        TABLERO = "tablero", "Tablero con el kilometraje"
        PLACA = "placa", "Moto completa con la placa"

    inspeccion = models.ForeignKey(Inspeccion, on_delete=models.CASCADE, related_name="fotos_llegada")
    vista = models.CharField(max_length=10, choices=Vista.choices)
    foto = models.ImageField(storage=almacen_privado, upload_to=ruta_evidencia)
    subida = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["inspeccion", "vista"], name="una_foto_por_vista")]
        verbose_name_plural = "fotos de llegada"


class RevisionLegal(models.Model):
    """Consulta manual en RUNT y SIMIT con captura de pantalla. No se automatiza (decisión del encargo)."""

    class Estado(models.TextChoices):
        SIN_REVISAR = "sin_revisar", "Sin revisar"
        AL_DIA = "al_dia", "Al día"
        OBSERVACION = "observacion", "Con observaciones"
        PROBLEMA = "problema", "Con problemas (no comprar sin resolver)"

    class Impuestos(models.TextChoices):
        SIN_REVISAR = "sin_revisar", "Sin revisar"
        AL_DIA = "al_dia", "Al día"
        DEBE = "debe", "Con deuda"
        EXENTA = "exenta", "Exenta (125 cc o menos)"

    class Prenda(models.TextChoices):
        SIN_REVISAR = "sin_revisar", "Sin revisar"
        NO = "no", "Sin prenda"
        VIGENTE = "vigente", "Con prenda vigente"
        LEVANTADA = "levantada", "Prenda levantada (con carta de la entidad)"

    inspeccion = models.OneToOneField(Inspeccion, on_delete=models.CASCADE, related_name="legal")
    runt_estado = models.CharField("RUNT", max_length=12, choices=Estado.choices, default=Estado.SIN_REVISAR)
    runt_notas = models.CharField("RUNT: qué se encontró", max_length=400, blank=True,
                                  help_text="Propietario, prenda o limitaciones, SOAT, técnico-mecánica, coincidencia de VIN y motor")
    runt_captura = models.ImageField("captura del RUNT", storage=almacen_privado, upload_to=ruta_evidencia, blank=True)
    simit_estado = models.CharField("SIMIT", max_length=12, choices=Estado.choices, default=Estado.SIN_REVISAR)
    simit_notas = models.CharField("SIMIT: qué se encontró", max_length=400, blank=True,
                                   help_text="Multas y comparendos del propietario")
    simit_captura = models.ImageField("captura del SIMIT", storage=almacen_privado, upload_to=ruta_evidencia, blank=True)
    runt_consulta = models.DateField("fecha de la consulta en RUNT", null=True, blank=True)
    simit_consulta = models.DateField("fecha de la consulta en SIMIT", null=True, blank=True)
    soat_vence = models.DateField("SOAT: vence el", null=True, blank=True)
    tecnicomecanica_vence = models.DateField("técnico-mecánica: vence el", null=True, blank=True)
    tecnicomecanica_no_exige = models.BooleanField("aún no exige técnico-mecánica (moto con menos de 2 años)", default=False)
    impuestos = models.CharField(max_length=12, choices=Impuestos.choices, default=Impuestos.SIN_REVISAR)
    prenda = models.CharField(max_length=12, choices=Prenda.choices, default=Prenda.SIN_REVISAR)
    revisado = models.DateTimeField(null=True, blank=True, editable=False)

    def __str__(self):
        return f"Revisión legal de {self.inspeccion}"

    def resumen(self, hoy=None):
        """Filas públicas de la revisión legal: (dato, texto, tono) con tono 'ok', 'aviso' o 'mal' (o '' si no hay dato).
        Lo usan la página de verificación y el informe PDF; las notas y capturas no salen de aquí."""
        from django.utils import timezone
        from django.utils.formats import date_format
        hoy = hoy or timezone.localdate()

        def f(d):
            return date_format(d, "j M Y").lower()

        def consulta(fecha):
            return f" (consultado el {f(fecha)})" if fecha else ""

        E = self.Estado
        runt = {E.AL_DIA: ("Sin novedades: matrícula activa, sin reporte de hurto ni limitaciones a la propiedad", "ok"),
                E.OBSERVACION: ("Con observaciones: el detalle está en el informe", "aviso"),
                E.PROBLEMA: ("Con problemas: no compres sin resolverlos", "mal")}
        simit = {E.AL_DIA: ("Sin multas ni comparendos pendientes", "ok"),
                 E.OBSERVACION: ("Con multas o comparendos: el detalle está en el informe", "aviso"),
                 E.PROBLEMA: ("Con multas que impiden el traspaso hasta pagarlas", "mal")}
        filas = []
        texto, tono = runt.get(self.runt_estado, ("No se consultó", ""))
        filas.append(("RUNT" + consulta(self.runt_consulta), texto, tono))
        texto, tono = simit.get(self.simit_estado, ("No se consultó", ""))
        filas.append(("SIMIT" + consulta(self.simit_consulta), texto, tono))
        prenda = {self.Prenda.NO: ("Sin prenda registrada", "ok"),
                  self.Prenda.VIGENTE: ("Con prenda vigente: exige carta de levantamiento antes del traspaso", "mal"),
                  self.Prenda.LEVANTADA: ("Tuvo prenda; ya está levantada (con carta de la entidad)", "ok")}
        filas.append(("Prenda",) + prenda.get(self.prenda, ("Sin dato", "")))

        def vence(fecha, vencido="Vencido"):
            if not fecha:
                return "Sin dato", ""
            if fecha < hoy:
                return f"{vencido} desde el {f(fecha)}", "mal"
            return f"Vigente hasta el {f(fecha)}", "aviso" if (fecha - hoy).days <= 30 else "ok"

        filas.append(("SOAT",) + vence(self.soat_vence))
        if self.tecnicomecanica_no_exige and not self.tecnicomecanica_vence:
            filas.append(("Técnico-mecánica", "Aún no la exige (moto con menos de 2 años de matriculada)", "ok"))
        else:
            filas.append(("Técnico-mecánica",) + vence(self.tecnicomecanica_vence, "Vencida"))
        impuestos = {self.Impuestos.AL_DIA: ("Al día", "ok"), self.Impuestos.DEBE: ("Con deuda: se paga antes del traspaso", "mal"),
                     self.Impuestos.EXENTA: ("No paga: motos de 125 cc o menos", "ok")}
        filas.append(("Impuesto vehicular",) + impuestos.get(self.impuestos, ("Sin dato", "")))
        return filas

    @property
    def completa(self):
        return (self.runt_estado != self.Estado.SIN_REVISAR and self.simit_estado != self.Estado.SIN_REVISAR
                and bool(self.runt_captura) and bool(self.simit_captura))
