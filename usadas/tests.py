import shutil
import tempfile
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from consola.models import Ajuste
from garaje.models import LineaMoto
from inspecciones.models import Inspeccion, Paquete
from inspecciones.tests import foto, prender
from talleres.models import Barrio, Marca

from .models import Publicacion

User = get_user_model()
TEMP = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=TEMP, PRIVADO_ROOT=TEMP)
class Base(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.belen = Barrio.objects.get_or_create(nombre="Belén")[0]
        cls.laureles = Barrio.objects.get_or_create(nombre="Laureles")[0]
        cls.yamaha = Marca.objects.get_or_create(nombre="Yamaha")[0]
        cls.honda = Marca.objects.get_or_create(nombre="Honda")[0]
        cls.fz = LineaMoto.objects.create(marca=cls.yamaha, nombre="FZ Prueba", cilindraje=150)
        cls.cb = LineaMoto.objects.create(marca=cls.honda, nombre="CB Prueba", cilindraje=125)
        cls.vendedor = User.objects.create_user("v@t.co", "v@t.co", "clave-segura-123")
        cls.otro = User.objects.create_user("o@t.co", "o@t.co", "clave-segura-123")

    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(TEMP, ignore_errors=True)

    def setUp(self):
        cache.clear()
        self.addCleanup(cache.clear)
        prender("usadas_activo")

    def pub(self, publicada=True, **extra):
        datos = dict(vendedor=self.vendedor, linea=self.fz, modelo=2020, km=15000, precio=9_000_000, barrio=self.belen,
                     descripcion="Al día", whatsapp="573001234567")
        datos.update(extra)
        p = Publicacion(**datos)
        if publicada:
            p.aprobar()
        p.save()
        return p


class InterruptorTests(Base):
    def test_apagado_404_y_sin_enlaces(self):
        Ajuste.objects.update_or_create(clave="usadas_activo", defaults={"valor": False})
        cache.clear()
        self.assertEqual(self.client.get("/usadas/").status_code, 404)
        self.client.force_login(self.vendedor)
        self.assertNotIn('href="/usadas/', self.client.get("/").content.decode())

    def test_prendido_sale_en_el_menu(self):
        self.assertContains(self.client.get("/"), 'href="/usadas/"')


class PublicarTests(Base):
    def test_publicar_queda_por_revisar_y_no_se_ve(self):
        self.client.force_login(self.vendedor)
        r = self.client.post(reverse("usadas:publicar"), {
            "linea": self.fz.pk, "modelo": 2021, "km": "8.000", "precio": "10.500.000", "barrio": self.belen.pk,
            "whatsapp": "300 123 4567", "descripcion": "Única dueña", "fotos": [foto("a.png"), foto("b.png")]})
        self.assertRedirects(r, reverse("usadas:mis"))
        p = Publicacion.objects.get()
        self.assertEqual((p.estado, p.whatsapp, p.fotos.count()), ("por_revisar", "573001234567", 2))
        self.assertEqual((p.precio, p.km), (10_500_000, 8000))  # acepta separador de miles
        self.client.logout()
        self.assertEqual(self.client.get(p.get_absolute_url()).status_code, 404)
        self.assertNotContains(self.client.get("/usadas/"), "FZ Prueba 2021")

    def test_sin_foto_no_se_publica(self):
        self.client.force_login(self.vendedor)
        self.client.post(reverse("usadas:publicar"), {
            "linea": self.fz.pk, "modelo": 2021, "km": 8000, "precio": 10_500_000, "barrio": self.belen.pk,
            "whatsapp": "3001234567", "descripcion": "x"})
        self.assertFalse(Publicacion.objects.exists())

    def test_editar_vuelve_a_revision_y_solo_el_dueno(self):
        p = self.pub()
        self.client.force_login(self.otro)
        self.assertEqual(self.client.get(reverse("usadas:editar", args=[p.pk])).status_code, 404)
        self.client.force_login(self.vendedor)
        p.fotos.create(imagen="usadas/x.jpg")
        self.client.post(reverse("usadas:editar", args=[p.pk]), {
            "linea": self.fz.pk, "modelo": 2020, "km": 16000, "precio": 8_800_000, "barrio": self.belen.pk,
            "whatsapp": "3001234567", "descripcion": "Rebajada"})
        p.refresh_from_db()
        self.assertEqual((p.estado, p.precio), ("por_revisar", 8_800_000))

    def test_marcar_vendida(self):
        p = self.pub()
        self.client.force_login(self.vendedor)
        self.client.post(reverse("usadas:cerrar", args=[p.pk]), {"estado": "vendida"})
        p.refresh_from_db()
        self.assertEqual(p.estado, "vendida")
        self.assertFalse(p.visible)


class ModeracionTests(Base):
    def test_aprobar_y_rechazar_desde_la_consola(self):
        a, b = self.pub(publicada=False), self.pub(publicada=False)
        admin = User.objects.create_superuser("a@t.co", "a@t.co", "clave-segura-123")
        self.client.force_login(admin)
        self.assertContains(self.client.get("/consola/?seccion=usadas"), "Por revisar")
        self.client.post(reverse("consola:accion", args=["usadas.aprobar", a.pk]))
        self.client.post(reverse("consola:accion", args=["usadas.rechazar", b.pk]), {"motivo": "Fotos borrosas"})
        a.refresh_from_db()
        b.refresh_from_db()
        self.assertEqual(a.estado, "publicada")
        self.assertEqual(a.vence, timezone.localdate() + timedelta(days=30))
        self.assertEqual((b.estado, b.motivo_rechazo), ("rechazada", "Fotos borrosas"))

    def test_vencida_no_se_ve(self):
        p = self.pub()
        Publicacion.objects.filter(pk=p.pk).update(vence=timezone.localdate() - timedelta(days=1))
        self.assertEqual(self.client.get(p.get_absolute_url()).status_code, 404)


class FiltrosTests(Base):
    def test_filtros_marca_linea_precio_anio_barrio(self):
        self.pub(linea=self.fz, precio=9_000_000, modelo=2020, barrio=self.belen)
        self.pub(linea=self.cb, precio=5_000_000, modelo=2016, barrio=self.laureles)
        casos = {"marca=Honda": "CB Prueba", f"linea={self.fz.pk}": "FZ Prueba", "precio_max=6.000.000": "CB Prueba",
                 "anio_min=2019": "FZ Prueba", f"barrio={self.laureles.pk}": "CB Prueba"}
        for consulta, esperado in casos.items():
            r = self.client.get(f"/usadas/?{consulta}")
            otro = "FZ Prueba 2020" if esperado == "CB Prueba" else "CB Prueba 2016"
            self.assertContains(r, esperado, msg_prefix=consulta)
            self.assertNotContains(r, otro, msg_prefix=consulta)


class SelloTests(Base):
    def certificar(self, p, puntaje=88):
        i = Inspeccion.objects.create(comprador=self.vendedor, paquete=Paquete.objects.get(slug="completa"),
                                      precio=149000, placa="ABC12D", telefono="3001234567", estado="terminada",
                                      puntaje=puntaje, puntajes=[{"seccion": "Motor", "puntaje": puntaje}],
                                      terminada=timezone.now(), vence=timezone.localdate() + timedelta(days=30))
        p.inspeccion = i
        p.save()
        return i

    def test_certificada_va_primero_con_sello_solo_si_inspecciones_prendido(self):
        normal = self.pub(linea=self.cb)
        cert = self.pub(linea=self.fz)
        self.certificar(cert)
        Publicacion.objects.filter(pk=normal.pk).update(publicada=timezone.now() + timedelta(hours=1))  # más reciente
        html = self.client.get("/usadas/").content.decode()
        self.assertNotIn("Moto certificada TallerYa", html)  # inspecciones apagado
        prender("inspecciones_activo")
        html = self.client.get("/usadas/").content.decode()
        self.assertIn("Moto certificada TallerYa", html)
        self.assertLess(html.index("FZ Prueba 2020"), html.index("CB Prueba 2020"))
        self.assertContains(self.client.get(cert.get_absolute_url()), "88")
        r = self.client.get("/usadas/?certificadas=1")
        self.assertNotContains(r, "CB Prueba 2020")

    def test_vencida_pierde_sello(self):
        p = self.pub()
        i = self.certificar(p)
        Inspeccion.objects.filter(pk=i.pk).update(vence=timezone.localdate() - timedelta(days=1))
        prender("inspecciones_activo")
        self.assertNotContains(self.client.get(p.get_absolute_url()), "Moto certificada TallerYa")

    def test_llamados_a_inspeccion(self):
        p = self.pub()
        prender("inspecciones_activo")
        self.client.force_login(self.otro)
        self.assertContains(self.client.get(p.get_absolute_url()), "Pedir inspección de esta moto")
        self.client.force_login(self.vendedor)
        r = self.client.get(reverse("usadas:mis"))
        self.assertContains(r, "Certifica tu moto")
        self.assertContains(r, f"?publicacion={p.pk}")
        # El vendedor pide la certificación: al terminarla, la publicación queda enlazada
        self.client.post(reverse("inspecciones:pedir", args=["completa"]) + f"?publicacion={p.pk}", {
            "placa": "ABC12D", "linea": self.fz.pk, "tipo": "calle", "barrio": self.belen.pk, "direccion": "x",
            "telefono": "3001234567", "fecha_preferida": timezone.localdate().isoformat(), "publicacion": p.pk})
        self.assertEqual(Inspeccion.objects.get().publicacion_id, p.pk)


class VideoTests(Base):
    def test_analizar_enlaces(self):
        from usadas.video import VideoInvalido, analizar, normalizar
        bien = {
            "https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=10s": ("youtube", "dQw4w9WgXcQ"),
            "youtu.be/dQw4w9WgXcQ?si=abc": ("youtube", "dQw4w9WgXcQ"),
            "https://m.youtube.com/shorts/dQw4w9WgXcQ": ("youtube", "dQw4w9WgXcQ"),
            "https://www.tiktok.com/@moto.medellin/video/7301234567890123456?lang=es": ("tiktok", "7301234567890123456"),
        }
        for url, esperado in bien.items():
            self.assertEqual(analizar(url), esperado, url)
        self.assertEqual(normalizar("youtu.be/dQw4w9WgXcQ?si=x"), "https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        for url in ["https://vimeo.com/123", "javascript:alert(1)", "https://www.youtube.com/watch?v=corto",
                    "https://evil.com/youtube.com/watch?v=dQw4w9WgXcQ", "https://youtube.com.evil.com/watch?v=dQw4w9WgXcQ",
                    "https://vm.tiktok.com/ZMabc/"]:
            with self.assertRaises(VideoInvalido, msg=url):
                analizar(url)

    def datos(self, **extra):
        d = {"linea": self.fz.pk, "modelo": 2021, "km": "8.000", "precio": "10.500.000", "barrio": self.belen.pk,
             "whatsapp": "3001234567", "descripcion": "x", "fotos": [foto("a.png")]}
        d.update(extra)
        return d

    def test_publicar_con_video_y_rechazar_enlace_invalido(self):
        self.client.force_login(self.vendedor)
        r = self.client.post(reverse("usadas:publicar"), self.datos(video="https://vimeo.com/1234"))
        self.assertContains(r, "Pega un enlace de YouTube o de TikTok")
        self.assertFalse(Publicacion.objects.exists())
        r = self.client.post(reverse("usadas:publicar"), self.datos(video="youtu.be/dQw4w9WgXcQ?si=rastreo", fotos=[foto("b.png")]))
        self.assertRedirects(r, reverse("usadas:mis"))
        self.assertEqual(Publicacion.objects.get().video, "https://www.youtube.com/watch?v=dQw4w9WgXcQ")

    def test_galeria_muestra_el_video_y_la_csp_lo_permite(self):
        p = self.pub(video="https://www.tiktok.com/@-/video/7301234567890123456")
        p.fotos.create(imagen="usadas/x.jpg")
        r = self.client.get(p.get_absolute_url())
        self.assertContains(r, 'data-video="https://www.tiktok.com/player/v1/7301234567890123456')
        self.assertContains(r, "1/2")
        self.assertIn("https://www.tiktok.com", r["Content-Security-Policy"])
        self.assertIn("https://www.youtube-nocookie.com", r["Content-Security-Policy"])
        sin = self.pub()
        sin.fotos.create(imagen="usadas/y.jpg")
        r = self.client.get(sin.get_absolute_url())
        self.assertNotContains(r, "data-video=")
        self.assertNotContains(r, "data-ant")  # una sola foto: sin flechas


def mp4(segundos, escala=1000, version=0):
    """MP4 mínimo: ftyp + moov con mvhd (lo justo para leer la duración)."""
    import struct
    ftyp = struct.pack(">I4s4sI", 16, b"ftyp", b"isom", 0)
    if version == 1:
        mvhd = bytes([1, 0, 0, 0]) + struct.pack(">QQIQ", 0, 0, escala, int(segundos * escala)) + bytes(80)
    else:
        mvhd = bytes(4) + struct.pack(">IIII", 0, 0, escala, int(segundos * escala)) + bytes(80)
    mvhd = struct.pack(">I4s", 8 + len(mvhd), b"mvhd") + mvhd
    mdat = struct.pack(">I4s", 16, b"mdat") + bytes(8)
    return ftyp + mdat + struct.pack(">I4s", 8 + len(mvhd), b"moov") + mvhd  # moov al final, como graban los celulares


def webm(segundos):
    import struct
    def el(ident, datos):
        return ident + bytes([0x80 | len(datos)]) + datos
    info = el(b"\x2a\xd7\xb1", (1_000_000).to_bytes(3, "big")) + el(b"\x44\x89", struct.pack(">d", segundos * 1000))
    return (el(b"\x1a\x45\xdf\xa3", el(b"\x42\x82", b"webm")) + b"\x18\x53\x80\x67" + b"\x01" + b"\xff" * 7
            + el(b"\x15\x49\xa9\x66", info))


def archivo_video(nombre, contenido, tipo="video/mp4"):
    from django.core.files.uploadedfile import SimpleUploadedFile
    return SimpleUploadedFile(nombre, contenido, content_type=tipo)


class VideoArchivoTests(Base):
    def datos(self, **extra):
        d = {"linea": self.fz.pk, "modelo": "2020", "km": "15.000", "precio": "9.000.000", "barrio": self.belen.pk,
             "whatsapp": "300 123 4567", "descripcion": "Al día", "fotos": [foto("a.png")]}
        d.update(extra)
        return d

    def test_lee_la_duracion(self):
        from usadas.video_archivo import duracion
        self.assertAlmostEqual(duracion(archivo_video("a.mp4", mp4(42)), "mp4"), 42)
        self.assertAlmostEqual(duracion(archivo_video("a.mov", mp4(30.5, escala=600, version=1)), "mp4"), 30.5)
        self.assertAlmostEqual(duracion(archivo_video("a.webm", webm(12.5), "video/webm"), "webm"), 12.5)
        self.assertIsNone(duracion(archivo_video("a.mp4", mp4(1)[:24]), "mp4"))

    def test_subir_video_valido_y_reemplazarlo(self):
        self.client.force_login(self.vendedor)
        r = self.client.post(reverse("usadas:publicar"), self.datos(video_archivo=archivo_video("moto.MOV", mp4(45))))
        self.assertRedirects(r, reverse("usadas:mis"))
        p = Publicacion.objects.get()
        self.assertTrue(p.video_archivo.name.endswith(".mp4"))
        self.assertNotIn("moto", p.video_archivo.name)
        viejo = p.video_archivo.path
        p.aprobar()
        p.save()
        r = self.client.get(p.get_absolute_url())
        self.assertContains(r, f'data-video-archivo="{p.video_archivo.url}"')
        self.assertContains(r, "Con video")
        datos = self.datos(video_archivo=archivo_video("otro.webm", webm(20), "video/webm"))
        datos.pop("fotos")
        self.client.post(reverse("usadas:editar", args=[p.pk]), datos)
        p.refresh_from_db()
        self.assertTrue(p.video_archivo.name.endswith(".webm"))
        import os
        self.assertFalse(os.path.exists(viejo))
        datos = self.datos(quitar_video="on")
        datos.pop("fotos")
        self.client.post(reverse("usadas:editar", args=[p.pk]), datos)
        p.refresh_from_db()
        self.assertFalse(p.video_archivo)

    def test_rechaza_largo_pesado_o_falso(self):
        self.client.force_login(self.vendedor)
        url = reverse("usadas:publicar")
        self.assertContains(self.client.post(url, self.datos(video_archivo=archivo_video("a.mp4", mp4(75)))), "el máximo es 60 s")
        self.assertContains(self.client.post(url, self.datos(video_archivo=archivo_video("a.mp4", b"<html>" * 10))),
                            "Sube un video MP4, MOV o WEBM")
        from unittest import mock
        with mock.patch("usadas.video_archivo.MAX_BYTES", 100):
            self.assertContains(self.client.post(url, self.datos(video_archivo=archivo_video("a.mp4", mp4(10)))), "pesa más de 50 MB")
        self.assertFalse(Publicacion.objects.exists())

    def test_formulario_trae_sugerencias(self):
        self.client.force_login(self.vendedor)
        r = self.client.get(reverse("usadas:publicar"))
        self.assertContains(r, 'data-linea="SOAT vence: "')
        self.assertContains(r, 'data-linea="Motivo de venta: "')
        self.assertContains(r, 'accept="video/mp4,video/quicktime,video/webm"')


class VolverDesdeVerificacionTests(Base):
    certificar = SelloTests.certificar

    def test_volver_lleva_a_la_publicacion_ligada(self):
        prender("inspecciones_activo")
        p = self.pub()
        i = self.certificar(p)
        r = self.client.get(f"{i.url_verificar()}?pub={p.pk}")
        self.assertContains(r, f'href="{p.get_absolute_url()}" class="volver')
        ajena = self.pub()
        r = self.client.get(f"{i.url_verificar()}?pub={ajena.pk}")  # no ligada: vuelve a la propia, nunca a la ajena
        self.assertContains(r, f'href="{p.get_absolute_url()}" class="volver')
        p.estado = Publicacion.Estado.VENDIDA
        p.save()
        r = self.client.get(i.url_verificar())
        self.assertContains(r, f'href="{reverse("inspecciones:informacion")}" class="volver')


class ZonaTests(Base):
    def test_mapa_de_la_zona_sin_direccion(self):
        from usadas.zonas import mapa
        m = mapa(self.belen)
        self.assertTrue(4 <= len(m["teselas"]) <= 8)
        self.assertTrue(all(t["url"].startswith("https://tile.openstreetmap.org/13/") for t in m["teselas"]))
        self.assertTrue(100 < m["diametro"] < 160)  # 1,2 km de radio a zoom 13
        nuevo = Barrio.objects.create(nombre="Barrio Nuevo", ciudad="Bello")
        self.assertGreater(mapa(nuevo)["diametro"], m["diametro"])  # sin centro propio: el del municipio, más grande
        p = self.pub()
        p.fotos.create(imagen="usadas/x.jpg")
        r = self.client.get(p.get_absolute_url())
        self.assertContains(r, "Zona aproximada (Belén, Medellín)")
        self.assertContains(r, "us-mapa-zona")

    def test_filtro_por_zona_y_municipio(self):
        bello = Barrio.objects.get_or_create(nombre="Niquía", ciudad="Bello")[0]
        a, b = self.pub(barrio=self.belen), self.pub(barrio=bello)
        r = self.client.get(reverse("usadas:lista"), {"zona": "m:Bello"})
        self.assertEqual([x.pk for x in r.context["publicaciones"]], [b.pk])
        r = self.client.get(reverse("usadas:lista"), {"zona": str(self.belen.pk)})
        self.assertEqual([x.pk for x in r.context["publicaciones"]], [a.pk])
        self.assertContains(r, "Todo Bello")

    def test_formulario_avisa_que_solo_se_muestra_la_zona(self):
        self.client.force_login(self.vendedor)
        self.assertContains(self.client.get(reverse("usadas:publicar")), "Mostramos solo la zona, nunca tu dirección.")


class SelectoresYMapaTests(Base):
    def datos(self, **extra):
        d = {"linea": self.fz.pk, "modelo": 2021, "km": "8.000", "precio": "10.500.000", "barrio": self.belen.pk,
             "whatsapp": "3001234567", "descripcion": "x", "fotos": [foto("a.png")]}
        d.update(extra)
        return d

    def test_selectores_agrupados_por_marca_y_municipio(self):
        self.client.force_login(self.vendedor)
        r = self.client.get(reverse("usadas:publicar"))
        self.assertContains(r, '<optgroup label="Yamaha">')
        self.assertContains(r, '<optgroup label="Medellín">')
        self.assertContains(r, "data-combobox")
        self.assertContains(r, "usadas/js/combobox.js")
        self.assertNotContains(r, "leaflet.js")  # Leaflet no va en el HTML: se carga al abrir el mapa

    def test_filtro_del_listado_usa_el_combobox_agrupado(self):
        self.pub()
        r = self.client.get(reverse("usadas:lista"))
        self.assertContains(r, '<optgroup label="Yamaha">')
        self.assertContains(r, "usadas/js/combobox.js")

    def test_pin_solo_si_el_vendedor_lo_pide(self):
        self.client.force_login(self.vendedor)
        r = self.client.post(reverse("usadas:publicar"), self.datos(lat="6.20100", lng="-75.58000"))
        self.assertRedirects(r, reverse("usadas:mis"))
        p = Publicacion.objects.get()
        self.assertIsNone(p.lat)
        self.assertIsNone(p.pin)  # sin la casilla, el punto no se guarda

    def test_pin_con_casilla_se_guarda_y_se_muestra(self):
        self.client.force_login(self.vendedor)
        r = self.client.post(reverse("usadas:publicar"), self.datos(lat="6.20100", lng="-75.58000", punto_exacto="on"))
        self.assertRedirects(r, reverse("usadas:mis"))
        p = Publicacion.objects.get()
        self.assertEqual(p.pin, (6.201, -75.58))
        p.aprobar()
        p.save()
        p.fotos.create(imagen="usadas/x.jpg")
        r = self.client.get(p.get_absolute_url())
        self.assertContains(r, 'data-lat="6.20100"')
        self.assertContains(r, "mapa_detalle.js")

    def test_detalle_sin_pin_muestra_solo_la_zona(self):
        p = self.pub(lat="6.20100", lng="-75.58000", punto_exacto=False)
        p.fotos.create(imagen="usadas/x.jpg")
        r = self.client.get(p.get_absolute_url())
        self.assertNotContains(r, "data-lat")
        self.assertContains(r, "us-mapa-zona")

    def test_casilla_sin_punto_o_fuera_del_valle_se_rechaza(self):
        self.client.force_login(self.vendedor)
        r = self.client.post(reverse("usadas:publicar"), self.datos(punto_exacto="on"))
        self.assertContains(r, "Toca el mapa para marcar el punto")
        r = self.client.post(reverse("usadas:publicar"), self.datos(punto_exacto="on", lat="4.60000", lng="-74.08000", fotos=[foto("b.png")]))
        self.assertContains(r, "Valle de Aburrá")
        self.assertFalse(Publicacion.objects.exists())

    def test_bloque_certificala_con_precio_minimo_del_paquete_tecnico(self):
        prender("inspecciones_activo")
        Paquete.objects.all().delete()
        Paquete.objects.create(nombre="Solo legal", slug="legal", resumen="x", incluye="x", precio=50_000, incluye_tecnica=False)
        Paquete.objects.create(nombre="Completa", slug="completa", resumen="x", incluye="x", precio=149_000)
        self.client.force_login(self.vendedor)
        r = self.client.get(reverse("usadas:publicar"))
        self.assertContains(r, "Certifícala y véndela más rápido")
        self.assertContains(r, "$149.000")
        p = self.pub()
        r = self.client.get(reverse("usadas:editar", args=[p.pk]))
        self.assertContains(r, f"/inspecciones/pedir/completa/?publicacion={p.pk}")

    def test_sin_inspecciones_no_hay_bloque(self):
        self.client.force_login(self.vendedor)
        self.assertNotContains(self.client.get(reverse("usadas:publicar")), "Certifícala")
