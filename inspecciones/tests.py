import shutil
import tempfile
from datetime import timedelta
from io import BytesIO

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import RequestFactory, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from PIL import Image

from consola.models import Ajuste
from cupones.models import Motociclista
from garaje.models import LineaMoto, Moto
from talleres.models import Barrio, Marca, SolicitudCita

from . import servicios
from .models import FotoLlegada, Inspeccion, Paquete, Protocolo, Punto, Resultado, RevisionLegal, Seccion

User = get_user_model()
TEMP = tempfile.mkdtemp()


def foto(nombre="f.png"):
    salida = BytesIO()
    Image.new("RGB", (40, 30), "red").save(salida, "PNG")
    return SimpleUploadedFile(nombre, salida.getvalue(), content_type="image/png")


def prender(*claves):
    for clave in claves:
        Ajuste.objects.update_or_create(clave=clave, defaults={"valor": True})
    cache.clear()


@override_settings(MEDIA_ROOT=TEMP, PRIVADO_ROOT=TEMP)
class Base(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.barrio = Barrio.objects.get_or_create(nombre="Belén")[0]
        marca = Marca.objects.get_or_create(nombre="Yamaha")[0]
        cls.nmax = LineaMoto.objects.create(marca=marca, nombre="NMAX Prueba", tipo="scooter", cilindraje=155,
                                            transmision="cvt", suspension_trasera="mono", freno_delantero="disco", freno_trasero="disco")
        cls.fz = LineaMoto.objects.create(marca=marca, nombre="FZ Prueba", cilindraje=150, transmision="cadena",
                                          freno_delantero="disco", freno_trasero="tambor")
        cls.comprador = User.objects.create_user("c@t.co", "c@t.co", "clave-segura-123", first_name="Caro")
        Motociclista.objects.create(nombre="Caro", celular="573001234567", usuario=cls.comprador)
        cls.otro = User.objects.create_user("o@t.co", "o@t.co", "clave-segura-123")
        cls.staff = User.objects.create_user("s@t.co", "s@t.co", "clave-segura-123", is_staff=True)
        cls.completa = Paquete.objects.get(slug="completa")
        cls.remota = Paquete.objects.get(slug="legal-remota")

    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(TEMP, ignore_errors=True)

    def setUp(self):
        cache.clear()
        self.addCleanup(cache.clear)
        prender("inspecciones_activo")

    def nueva(self, paquete=None, linea=None, **extra):
        datos = dict(comprador=self.comprador, paquete=paquete or self.completa, precio=(paquete or self.completa).precio,
                     placa="ABC12D", linea=linea or self.fz, modelo=2020, telefono="3001234567", barrio=self.barrio,
                     direccion="Cra 1", fecha_preferida=timezone.localdate() + timedelta(days=1))
        datos.update(extra)
        return Inspeccion.objects.create(**datos)

    def completar(self, i, estado=Resultado.Estado.BIEN):
        """Llena la lista, la legal y la conclusión para poder cerrar."""
        servicios.preparar(i)
        for r in i.resultados.all():
            r.estado = estado
            if r.foto_obligatoria:
                r.foto = foto()
            r.save()
        for vista in FotoLlegada.Vista.values:
            FotoLlegada.objects.update_or_create(inspeccion=i, vista=vista, defaults={"foto": foto()})
        legal = i.legal
        legal.runt_estado = legal.simit_estado = RevisionLegal.Estado.AL_DIA
        legal.runt_captura, legal.simit_captura = foto("r.png"), foto("s.png")
        legal.save()
        i.km = 12000
        i.conclusion = "Moto en buen estado."
        i.save()


class InterruptorTests(Base):
    def test_apagado_da_404_y_no_hay_enlaces(self):
        Ajuste.objects.update_or_create(clave="inspecciones_activo", defaults={"valor": False})
        cache.clear()
        self.assertEqual(self.client.get("/inspecciones/").status_code, 404)
        i = self.nueva()
        self.assertEqual(self.client.get(f"/verificar/{i.codigo}/").status_code, 404)
        self.assertNotIn('href="/inspecciones/', self.client.get("/").content.decode())

    def test_prendido_enlaza_desde_la_portada(self):
        r = self.client.get("/")
        self.assertContains(r, 'href="/inspecciones/"')
        self.assertContains(self.client.get("/inspecciones/"), "Inspección completa a domicilio")


class PedidoTests(Base):
    def test_pedir_con_placa_y_pagar_simulado_agenda_en_el_taller_interno(self):
        self.client.force_login(self.comprador)
        manana = timezone.localdate() + timedelta(days=2)
        r = self.client.post(reverse("inspecciones:pedir", args=["completa"]), {
            "placa": "abc 12d", "linea": self.fz.pk, "tipo": "calle", "modelo": 2019, "barrio": self.barrio.pk,
            "direccion": "Calle 10", "telefono": "3001234567", "fecha_preferida": manana.isoformat()})
        i = Inspeccion.objects.get()
        self.assertRedirects(r, i.get_absolute_url())
        self.assertEqual((i.placa, i.precio, i.estado), ("ABC12D", 149000, Inspeccion.Estado.PEDIDA))
        self.client.post(reverse("inspecciones:simular_pago", args=[i.pk]))
        i.refresh_from_db()
        self.assertEqual(i.estado, Inspeccion.Estado.AGENDADA)
        self.assertEqual(i.cita.taller.slug, servicios.SLUG_TALLER)
        self.assertFalse(i.cita.taller.activo)  # no sale en el directorio
        self.assertEqual(i.cita.fecha_preferida, manana)

    def test_exige_enlace_o_placa(self):
        self.client.force_login(self.comprador)
        r = self.client.post(reverse("inspecciones:pedir", args=["legal-remota"]),
                             {"moto_texto": "Honda XR", "tipo": "enduro", "telefono": "3001234567"})
        self.assertContains(r, "enlace del anuncio o escribe la placa")
        self.assertFalse(Inspeccion.objects.exists())

    def test_otro_usuario_no_ve_la_inspeccion(self):
        i = self.nueva()
        self.client.force_login(self.otro)
        self.assertEqual(self.client.get(i.get_absolute_url()).status_code, 404)
        self.assertEqual(self.client.get(reverse("inspecciones:panel")).status_code, 404)


class ListaAdaptadaTests(Base):
    def test_cvt_y_disco_vs_cadena_y_tambor(self):
        scooter, calle = self.nueva(linea=self.nmax, estado="agendada"), self.nueva(linea=self.fz)
        servicios.preparar(scooter)
        servicios.preparar(calle)
        t_scooter = set(scooter.resultados.values_list("texto", flat=True))
        t_calle = set(calle.resultados.values_list("texto", flat=True))
        self.assertTrue(any("CVT" in t for t in t_scooter))
        self.assertFalse(any("CVT" in t for t in t_calle))
        self.assertTrue(any("Kit de arrastre" in t for t in t_calle))
        self.assertIn("Tambor trasero", t_calle)
        self.assertNotIn("Tambor trasero", t_scooter)
        self.assertIn("Freno trasero de disco", t_scooter)
        self.assertIn("Monoamortiguador y bieletas", t_scooter)  # scooter: mono; calle: doble
        self.assertIn("Amortiguadores traseros", t_calle)
        self.assertEqual(scooter.estado, Inspeccion.Estado.EN_CURSO)
        self.assertEqual(scooter.protocolo_version, Protocolo.objects.first().version)

    def test_remota_solo_lleva_documentos(self):
        i = self.nueva(paquete=self.remota)
        servicios.preparar(i)
        self.assertEqual(set(i.resultados.values_list("seccion", flat=True)), {"Documentos y legal"})
        self.assertTrue(RevisionLegal.objects.filter(inspeccion=i).exists())


class CierreTests(Base):
    def test_no_cierra_sin_fotos_obligatorias_ni_legal(self):
        i = self.nueva()
        servicios.preparar(i)
        i.resultados.update(estado=Resultado.Estado.BIEN)
        faltan = " ".join(servicios.faltantes(i))
        self.assertIn("obligatoria", faltan)
        self.assertIn("RUNT y SIMIT", faltan)
        with self.assertRaises(ValueError):
            servicios.terminar(i)

    def test_puntajes_por_categoria_vigencia_y_sello(self):
        i = self.nueva()
        self.completar(i)
        mal = i.resultados.filter(seccion="Frenos", critico=False).first()
        mal.estado = Resultado.Estado.MAL
        mal.save()
        servicios.terminar(i)
        i.refresh_from_db()
        frenos = next(p for p in i.puntajes if p["seccion"] == "Frenos")
        self.assertLess(frenos["puntaje"], 100)
        self.assertIn({"seccion": "Documentos y legal", "puntaje": 100}, i.puntajes)
        self.assertTrue(80 <= i.puntaje < 100)
        self.assertEqual(i.vence, timezone.localdate() + timedelta(days=30))
        self.assertTrue(i.vigente and i.certificada)
        self.assertEqual(i.cita, None)  # no se agendó en esta prueba
        Inspeccion.objects.filter(pk=i.pk).update(vence=timezone.localdate() - timedelta(days=1))
        i.refresh_from_db()
        self.assertFalse(i.vigente or i.certificada)

    def test_problema_legal_quita_el_sello(self):
        i = self.nueva()
        self.completar(i)
        RevisionLegal.objects.filter(inspeccion=i).update(simit_estado=RevisionLegal.Estado.PROBLEMA)
        servicios.terminar(i)
        i = Inspeccion.objects.get(pk=i.pk)
        self.assertTrue(i.vigente)
        self.assertFalse(i.certificada)

    def test_panel_del_inspector_guarda_punto_con_foto_y_termina(self):
        i = self.nueva(estado="agendada")
        self.client.force_login(self.staff)
        url = reverse("inspecciones:panel_detalle", args=[i.pk])
        self.client.post(url, {"accion": "empezar"})
        r1 = i.resultados.filter(foto_obligatoria=True).first()
        self.client.post(reverse("inspecciones:punto", args=[i.pk, r1.pk]),
                         {f"r{r1.pk}-estado": "regular", f"r{r1.pk}-nota": "Leve", f"r{r1.pk}-foto": foto()})
        r1.refresh_from_db()
        self.assertEqual(r1.estado, "regular")
        self.assertTrue(r1.foto.name.startswith("inspecciones/"))
        self.completar(Inspeccion.objects.get(pk=i.pk))
        r = self.client.post(url, {"accion": "terminar"}, follow=True)
        self.assertContains(r, "Inspección terminada")
        self.assertEqual(Inspeccion.objects.get(pk=i.pk).estado, Inspeccion.Estado.TERMINADA)

    def test_foto_falsa_rechazada(self):
        i = self.nueva()
        servicios.preparar(i)
        r1 = i.resultados.first()
        self.client.force_login(self.staff)
        falsa = SimpleUploadedFile("x.png", b"<html>no</html>", content_type="image/png")
        self.client.post(reverse("inspecciones:punto", args=[i.pk, r1.pk]), {f"r{r1.pk}-estado": "bien", f"r{r1.pk}-foto": falsa})
        r1.refresh_from_db()
        self.assertFalse(r1.foto)


class InformeTests(Base):
    def terminada(self):
        i = self.nueva()
        self.completar(i)
        servicios.terminar(i)
        return Inspeccion.objects.get(pk=i.pk)

    def test_pdf_solo_para_el_dueno(self):
        i = self.terminada()
        self.client.force_login(self.comprador)
        r = self.client.get(reverse("inspecciones:informe_pdf", args=[i.pk]))
        self.assertEqual(r["Content-Type"], "application/pdf")
        self.assertTrue(r.content.startswith(b"%PDF"))
        self.client.force_login(self.otro)
        self.assertEqual(self.client.get(reverse("inspecciones:informe_pdf", args=[i.pk])).status_code, 404)

    def test_verificacion_publica_sin_datos_privados(self):
        i = self.terminada()
        r = self.client.get(i.url_verificar())
        self.assertContains(r, "auténtico y vigente")
        self.assertContains(r, "ABC•••")
        self.assertNotContains(r, "ABC12D")
        self.assertNotContains(r, "precio justo")
        self.assertEqual(r["X-Robots-Tag"], "noindex")
        Inspeccion.objects.filter(pk=i.pk).update(vence=timezone.localdate() - timedelta(days=1))
        self.assertContains(self.client.get(i.url_verificar()), "vencido")

    def test_verificacion_muestra_fechas_legales(self):
        i = self.terminada()
        hoy = timezone.localdate()
        RevisionLegal.objects.filter(inspeccion=i).update(
            runt_consulta=hoy, simit_consulta=hoy, soat_vence=hoy + timedelta(days=200), tecnicomecanica_vence=hoy - timedelta(days=3),
            prenda=RevisionLegal.Prenda.NO, impuestos=RevisionLegal.Impuestos.EXENTA)
        r = self.client.get(i.url_verificar())
        self.assertContains(r, "RUNT (consultado el")
        self.assertContains(r, "Sin novedades: matrícula activa")
        self.assertContains(r, "Sin multas ni comparendos pendientes")
        self.assertContains(r, "Vigente hasta el")
        self.assertContains(r, "Vencida desde el")
        self.assertContains(r, "Sin prenda registrada")
        self.assertContains(r, "125 cc o menos")
        self.assertNotContains(r, "Al día</strong>")
        self.client.force_login(self.comprador)
        self.assertTrue(self.client.get(reverse("inspecciones:informe_pdf", args=[i.pk])).content.startswith(b"%PDF"))

    def test_fotos_privadas(self):
        i = self.terminada()
        r1 = i.resultados.exclude(foto="").first()
        url = reverse("inspecciones:archivo_punto", args=[i.pk, "punto", r1.pk])
        self.assertEqual(self.client.get(url).status_code, 302)  # sin sesión: al login
        self.client.force_login(self.otro)
        self.assertEqual(self.client.get(url).status_code, 404)
        self.client.force_login(self.comprador)
        self.assertEqual(self.client.get(url).status_code, 200)

    def test_tras_comprar_pasa_al_garaje(self):
        i = self.terminada()
        self.client.force_login(self.comprador)
        r = self.client.post(reverse("inspecciones:al_garaje", args=[i.pk]))
        moto = Moto.objects.get(motociclista__usuario=self.comprador)
        self.assertRedirects(r, reverse("garaje:moto", args=[moto.pk]), fetch_redirect_response=False)
        self.assertEqual((moto.linea, moto.km_actual, moto.placa), (self.fz, 12000, "ABC12D"))
        self.client.post(reverse("inspecciones:al_garaje", args=[i.pk]))
        self.assertEqual(Moto.objects.filter(motociclista__usuario=self.comprador).count(), 1)


class ConsolaTests(Base):
    def test_confirmar_pago_desde_la_consola(self):
        i = self.nueva(fecha_preferida=None)
        admin = User.objects.create_superuser("a@t.co", "a@t.co", "clave-segura-123")
        self.client.force_login(admin)
        self.assertContains(self.client.get("/consola/?seccion=inspecciones"), "Esperando el pago")
        self.client.post(reverse("consola:accion", args=["inspecciones.confirmar_pago", i.pk]), {"motivo": "NEQ123"})
        i.refresh_from_db()
        self.assertEqual((i.estado, i.referencia_pago), (Inspeccion.Estado.PAGADA, "NEQ123"))
        self.assertFalse(SolicitudCita.objects.exists())


class AdminSinSuperusuarioTests(Base):
    """El rol admin (staff sin ser superusuario) usa el panel de peritajes y el protocolo completo."""
    def setUp(self):
        super().setUp()
        self.client.force_login(self.staff)

    def test_panel_y_consola_abren(self):
        self.assertEqual(self.client.get(reverse("inspecciones:panel")).status_code, 200)
        self.assertEqual(self.client.get("/consola/?seccion=inspecciones").status_code, 200)
        self.assertEqual(self.client.get("/consola/?seccion=inspecciones&vista=protocolo").status_code, 200)

    def test_protocolo_pdf_y_enlace_del_perito(self):
        from . import protocolo
        r = self.client.get(reverse("inspecciones:protocolo_pdf"))
        self.assertEqual((r.status_code, r["Content-Type"]), (200, "application/pdf"))
        self.client.logout()
        enlace = protocolo.enlace_compartir(RequestFactory().get("/"), protocolo.vigente())
        self.assertEqual(self.client.get(enlace).status_code, 200)

    def test_editar_y_publicar_protocolo(self):
        from . import protocolo
        self.client.force_login(self.staff)
        punto = Punto.objects.filter(activo=True).first()
        seccion = punto.seccion
        datos = {"nombre": seccion.nombre + " editada", "descripcion": "", "en_remota": "on" if seccion.en_remota else "", "activo": "on"}
        datos = {k: v for k, v in datos.items() if v != ""}
        r = self.client.post(reverse("consola:accion", args=["inspecciones.editar_seccion", seccion.pk]), datos)
        self.assertNotEqual(r.status_code, 403)
        seccion.refresh_from_db()
        self.assertTrue(seccion.nombre.endswith("editada"))
        r = self.client.post(reverse("consola:accion", args=["inspecciones.publicar_protocolo", protocolo.vigente().pk]), {"motivo": "Prueba"})
        self.assertNotEqual(r.status_code, 403)
        self.assertEqual(Protocolo.objects.order_by("-version").first().version, 2)

    def test_pestana_de_precios_solo_con_permiso(self):
        self.assertNotContains(self.client.get("/consola/?seccion=inspecciones"), "Paquetes y precios")
        self.client.force_login(User.objects.create_superuser("su@t.co", "su@t.co", "clave-segura-123"))
        self.assertContains(self.client.get("/consola/?seccion=inspecciones"), "Paquetes y precios")


class ProtocoloTests(Base):
    def test_v1_aprobado_y_borrador_sin_cambios(self):
        from . import protocolo
        v1 = Protocolo.objects.get(version=1)
        self.assertEqual(v1.cuentas, {"secciones": 11, "puntos": 82, "criticos": 13, "fotos": 20})
        self.assertFalse(protocolo.hay_cambios(v1))

    def test_puntaje_ponderado_por_punto(self):
        filas, total = servicios.puntajes(None, [
            Resultado(seccion="A", seccion_orden=1, peso=3, estado="bien"),
            Resultado(seccion="A", seccion_orden=1, peso=1, estado="mal"),
            Resultado(seccion="B", seccion_orden=2, peso=2, estado="regular"),
            Resultado(seccion="B", seccion_orden=2, peso=3, estado="no_aplica")])
        self.assertEqual([f["puntaje"] for f in filas], [75, 50])
        self.assertEqual(total, round((300 + 0 + 100) / 6))

    def test_critico_en_mal_quita_el_sello(self):
        i = self.nueva()
        self.completar(i)
        i.resultados.filter(codigo="7.1").update(estado=Resultado.Estado.MAL)
        servicios.terminar(i)
        i = Inspeccion.objects.get(pk=i.pk)
        self.assertGreaterEqual(i.puntaje, 70)
        self.assertEqual(i.criticos_mal, 1)
        self.assertFalse(i.certificada)

    def test_editar_y_publicar_desde_la_consola_no_cambia_lo_ya_empezado(self):
        vieja = self.nueva()
        servicios.preparar(vieja)
        self.client.force_login(self.staff)
        punto = Punto.objects.get(texto="Chapa y llaves")
        accion = lambda clave, pk, **datos: self.client.post(reverse("consola:accion", args=[clave, pk]), datos, HTTP_X_REQUESTED_WITH="fetch")
        v1 = Protocolo.objects.get(version=1)
        r = accion("inspecciones.publicar_protocolo", v1.pk)
        self.assertEqual(r.status_code, 400)  # sin cambios no publica
        r = accion("inspecciones.editar_punto", punto.pk, texto="Chapa, llaves y control de la alarma", ayuda="Cuántas llaves",
                   peso="3", aplica="todas", critico="on", activo="on")
        self.assertTrue(r.json()["ok"], r.content)
        accion("inspecciones.agregar_punto", punto.seccion_id, texto="Punto nuevo", ayuda="", peso="1", aplica="cvt")
        accion("inspecciones.mover_punto", punto.pk, valor="-1")
        r = accion("inspecciones.publicar_protocolo", v1.pk, motivo="Alarma")
        self.assertTrue(r.json()["ok"], r.content)
        v2 = Protocolo.objects.get(version=2)
        self.assertEqual(v2.cuentas["puntos"], 83)
        self.assertEqual(v2.nota, "Alarma")
        nueva = self.nueva(linea=self.nmax)
        servicios.preparar(nueva)
        self.assertEqual(nueva.protocolo_version, 2)
        r_nueva = nueva.resultados.get(texto__startswith="Chapa")
        self.assertEqual((r_nueva.codigo, r_nueva.peso, r_nueva.critico), ("2.4", 3, True))
        self.assertTrue(nueva.resultados.filter(texto="Punto nuevo").exists())
        self.assertTrue(vieja.resultados.filter(texto="Chapa y llaves").exists())
        self.assertEqual(Inspeccion.objects.get(pk=vieja.pk).protocolo_version, 1)

    def test_pdf_del_protocolo_y_enlace_firmado(self):
        from . import protocolo
        url = reverse("inspecciones:protocolo_pdf")
        self.assertEqual(self.client.get(url).status_code, 302)  # sin sesión: a entrar
        self.client.force_login(self.otro)
        self.assertEqual(self.client.get(url).status_code, 404)
        self.client.force_login(self.staff)
        r = self.client.get(url)
        self.assertEqual(r["Content-Type"], "application/pdf")
        self.assertTrue(r.content.startswith(b"%PDF"))
        self.client.logout()
        firma = protocolo.enlace_compartir(r.wsgi_request, Protocolo.objects.first()).rstrip("/").rsplit("/", 1)[1]
        self.assertEqual(self.client.get(reverse("inspecciones:protocolo_compartido", args=[firma])).status_code, 200)
        self.assertEqual(self.client.get(reverse("inspecciones:protocolo_compartido", args=[firma + "x"])).status_code, 404)

    def test_consola_pestanas_contadores_y_asignar_perito(self):
        i = self.nueva(placa="XYZ98A", estado="agendada")
        self.client.force_login(self.staff)
        r = self.client.get(reverse("consola:inicio") + "?seccion=inspecciones&estado=agendada")
        self.assertContains(r, 'class="cs-solapa"', count=3)
        self.assertContains(r, '<span class="cs-placa">XYZ98A</span>', html=False)
        self.assertContains(r, "Asignar</summary>")
        r = self.client.post(reverse("consola:accion", args=["inspecciones.asignar_perito", i.pk]), {"perito": self.staff.pk},
                             HTTP_X_REQUESTED_WITH="fetch")
        self.assertTrue(r.json()["ok"])
        self.assertEqual(Inspeccion.objects.get(pk=i.pk).inspector, self.staff)
        r = self.client.post(reverse("consola:accion", args=["inspecciones.asignar_perito", i.pk]), {"perito": self.otro.pk},
                             HTTP_X_REQUESTED_WITH="fetch")
        self.assertEqual(r.status_code, 400)  # no es perito
        r = self.client.get(reverse("consola:inicio") + "?seccion=inspecciones&vista=protocolo")
        self.assertContains(r, "versión 1")
        self.assertContains(r, "Copiar enlace para el perito")


class CampoTests(Base):
    def test_autoguardado_json_foto_antes_de_calificar_y_llegada(self):
        i = self.nueva(estado="agendada")
        self.client.force_login(self.staff)
        self.client.post(reverse("inspecciones:panel_detalle", args=[i.pk]), {"accion": "empezar"})
        r1 = i.resultados.filter(foto_obligatoria=True).first()
        url = reverse("inspecciones:punto", args=[i.pk, r1.pk])
        r = self.client.post(url, {f"r{r1.pk}-foto": foto()}, HTTP_X_REQUESTED_WITH="fetch")
        datos = r.json()
        self.assertTrue(datos["ok"] and datos["foto"])
        self.assertEqual(datos["estado"], "pendiente")
        r = self.client.post(url, {f"r{r1.pk}-estado": "mal", f"r{r1.pk}-nota": "Golpe"}, HTTP_X_REQUESTED_WITH="fetch")
        seccion = next(p for p in r.json()["progreso"] if p["orden"] == r1.seccion_orden)
        self.assertEqual(seccion["hechos"], 1)
        r1.refresh_from_db()
        self.assertTrue(r1.foto and r1.estado == "mal")
        self.assertIn("Fotos de llegada", " ".join(servicios.faltantes(i)))
        r = self.client.post(reverse("inspecciones:foto_llegada", args=[i.pk, "tablero"]), {"foto": foto()}, HTTP_X_REQUESTED_WITH="fetch")
        self.assertTrue(r.json()["ok"])
        self.assertEqual(self.client.get(r.json()["foto"]).status_code, 200)
        pagina = self.client.get(reverse("inspecciones:panel_detalle", args=[i.pk]))
        self.assertContains(pagina, "Foto obligatoria")
        self.assertContains(pagina, 'data-chip="s1"')

    def test_agenda_de_hoy_con_contacto(self):
        i = self.nueva(estado="pagada")
        servicios.agendar(i, timezone.localdate())
        self.client.force_login(self.staff)
        r = self.client.get(reverse("inspecciones:panel"))
        self.assertContains(r, "tel:+573001234567")
        self.assertContains(r, "https://wa.me/573001234567")
        self.assertContains(r, "Empezar peritaje")
        self.assertContains(r, "google.com/maps")


class PeritoSoloLoSuyoTests(Base):
    """Un perito (sin staff) ve y trabaja solo los peritajes asignados a él; el staff los ve todos."""

    def test_perito_solo_ve_los_suyos(self):
        from inspecciones.models import Inspector
        User = get_user_model()
        perito = User.objects.create_user("perito-x@t.co", "perito-x@t.co", "clave-segura-123")
        otro = User.objects.create_user("perito-z@t.co", "perito-z@t.co", "clave-segura-123")
        for u in (perito, otro):
            Inspector.objects.create(usuario=u, activo=True)
        suya = self.nueva(placa="SUY11A", inspector=perito, estado=Inspeccion.Estado.EN_CURSO)
        ajena = self.nueva(placa="AJE22B", inspector=otro, estado=Inspeccion.Estado.EN_CURSO)
        self.client.force_login(perito)
        r = self.client.get(reverse("inspecciones:panel"))
        self.assertContains(r, "SUY11A")
        self.assertNotContains(r, "AJE22B")
        self.assertNotContains(r, "Solo las mías")
        self.assertEqual(self.client.get(reverse("inspecciones:panel_detalle", args=[suya.pk])).status_code, 200)
        self.assertEqual(self.client.get(reverse("inspecciones:panel_detalle", args=[ajena.pk])).status_code, 404)
        self.client.force_login(self.staff)
        r = self.client.get(reverse("inspecciones:panel"))
        self.assertContains(r, "SUY11A")
        self.assertContains(r, "AJE22B")
