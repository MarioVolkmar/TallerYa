"""Páginas públicas por moto (para Google): sin sesión, con título y datos estructurados propios, en el sitemap y sin
nada de los usuarios."""
import json
import re
from datetime import timedelta
from io import StringIO
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.cache import cache, caches
from django.core.management import call_command
from django.db import connection
from django.test import TestCase
from django.test.utils import CaptureQueriesContext
from django.urls import reverse
from django.utils import timezone

from cupones.models import Motociclista
from garaje import guias_publico as guias
from garaje import motos_publico as mp
from garaje.models import Despiece, Lamina, LineaMoto, Moto, ParteDespiece
from talleres.models import Barrio, PrecioServicio, Servicio, Taller


class MotosPublicasTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.nmax = LineaMoto.objects.get(nombre="NMAX 155")
        despiece = Despiece.objects.create(linea=cls.nmax, version="BBE4", anio=2024)
        lamina = Lamina.objects.create(despiece=despiece, figura=22, titulo="FRONT BRAKE CALIPER",
                                       titulo_es="Freno delantero", pieza="freno_del", diagrama="freno_disco")
        ParteDespiece.objects.create(lamina=lamina, ref=9, codigo="2DP-F5805-00", descripcion="BRAKE PAD KIT",
                                     nombre_es="Pastillas de freno")
        dueno = get_user_model().objects.create_user("dueno@x.com", "dueno@x.com", "x")
        Moto.objects.create(motociclista=Motociclista.objects.create(nombre="Dueño", celular="573001112233", usuario=dueno), linea=cls.nmax, modelo=2023, placa="ZZZ99Z", km_actual=43210, km_inicial=40000)

    def setUp(self):
        cache.clear()
        caches["despiece"].clear()
        self.moto = reverse("garaje:moto_publica", args=["yamaha-nmax-155"])
        self.falla = reverse("garaje:moto_falla", args=["yamaha-nmax-155", "cvt-tiembla"])
        self.correa = reverse("garaje:moto_mantenimiento", args=["yamaha-nmax-155", "correa-cvt"])
        self.pieza = reverse("garaje:despiece_pieza", args=["yamaha-nmax-155", "pastillas-de-freno"])

    def _ld(self, html):
        return [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]

    def test_paginas_sin_sesion_con_titulo_h1_y_datos_propios(self):
        titulos = set()
        for url in (reverse("garaje:motos_publicas"), self.moto, self.falla, self.correa, self.pieza):
            r = self.client.get(url)
            self.assertEqual(r.status_code, 200, url)
            html = r.content.decode()
            self.assertContains(r, 'content="index,follow')
            self.assertContains(r, f'<link rel="canonical" href="http://testserver{url}">')
            self.assertEqual(html.count("<h1"), 1, url)
            self.assertTrue(self._ld(html), url)
            titulos.add(re.search(r"<title>(.*?)</title>", html, re.S)[1])
            for privado in ("ZZZ99Z", "43.210", "43210", "dueno@x.com", "2DP-F5805-00", "entregada por el usuario"):
                self.assertNotIn(privado, html, url)
        self.assertEqual(len(titulos), 5)

    def test_respuesta_de_la_correa_y_enlaces(self):
        r = self.client.get(self.correa)
        self.assertContains(r, "¿Cada cuánto cambiar la correa CVT de la Yamaha NMAX 155?")
        self.assertContains(r, "Cada 18.000 km")
        self.assertContains(r, self.falla)
        self.assertIn("FAQPage", [x["@type"] for x in self._ld(r.content.decode())])
        moto = self.client.get(self.moto)
        self.assertContains(moto, self.falla)
        self.assertContains(moto, self.correa)
        self.assertContains(moto, reverse("garaje:despiece_moto", args=["yamaha-nmax-155"]))
        sistema = self.client.get(reverse("garaje:despiece_sistema", args=["yamaha-nmax-155", "freno-delantero"]))
        self.assertContains(sistema, self.pieza)

    def test_indice_con_tarjetas_filtros_y_marcas_de_contenido(self):
        r = self.client.get(reverse("garaje:motos_publicas"))
        lista = [linea for _, ls in r.context["marcas"] for linea in ls]
        tiene = {x["slug"]: x["tiene"] for x in lista}
        self.assertEqual(tiene["yamaha-nmax-155"], ["Fallas", "Despiece", "3D"])
        self.assertNotIn("Despiece", tiene["akt-nkd-125"])
        html = r.content.decode()
        for linea in lista:  # todas siguen siendo enlaces rastreables en el HTML
            self.assertIn(f'href="{linea["url_publica"]}" class="mi-moto"', html)
        self.assertEqual([c for c, _ in r.context["tipos"]], [c for c in mp.TIPOS_INDICE if c in {x["tipo"] for x in lista}])
        self.assertIn('data-tipo="scooter" aria-pressed="false">Scooter', html)

    def test_indice_guardado_con_una_consulta_y_sin_rearmar(self):
        url = reverse("garaje:motos_publicas")
        self.client.get(url)  # arma y guarda las tarjetas
        with mock.patch.object(mp, "_armar_indice", side_effect=AssertionError("se volvió a armar")):
            with CaptureQueriesContext(connection) as consultas:
                self.assertEqual(self.client.get(url).status_code, 200)
        self.assertLessEqual(len(consultas), 1)

    def test_indice_se_renueva_con_la_base_y_los_archivos(self):
        url = reverse("garaje:motos_publicas")
        enlace = 'href="/motos/yamaha-nmax-155/"'
        self.assertContains(self.client.get(url), enlace)
        self.nmax.activo = False
        self.nmax.save()
        self.assertNotContains(self.client.get(url), enlace)
        self.nmax.activo = True
        self.nmax.save()
        self.assertContains(self.client.get(url), enlace)
        Despiece.objects.get(linea=self.nmax).delete()
        tarjetas = {x["slug"]: x for _, ls in self.client.get(url).context["marcas"] for x in ls}
        self.assertNotIn("Despiece", tarjetas["yamaha-nmax-155"]["tiene"])
        with mock.patch.object(mp, "_firma_archivos", return_value="otra"):
            with mock.patch.object(mp, "_armar_indice", wraps=mp._armar_indice) as armar:
                self.client.get(url)
        armar.assert_called_once()

    def test_desconocidos_dan_404(self):
        for nombre, args in (("moto_publica", ["no-existe"]), ("moto_falla", ["yamaha-nmax-155", "no-existe"]),
                             ("moto_mantenimiento", ["yamaha-nmax-155", "kit-arrastre"]),
                             ("despiece_pieza", ["yamaha-nmax-155", "no-existe"])):
            self.assertEqual(self.client.get(reverse(f"garaje:{nombre}", args=args)).status_code, 404, nombre)

    def test_sitemap_no_arma_despieces_y_acota_consultas(self):
        with mock.patch("garaje.views._laminas_base", side_effect=AssertionError("el sitemap armó un despiece")):
            self.client.get("/sitemap.xml")              # calienta las cachés de ajustes
            with CaptureQueriesContext(connection) as consultas:
                xml = self.client.get("/sitemap.xml").content.decode()
            self.assertIn(reverse("garaje:despiece_moto", args=["yamaha-nmax-155"]), xml)
            self.assertNotIn(self.pieza, xml)             # sin índice: solo la moto
            self.assertLessEqual(len(consultas), 20)
            # Un despiece más no suma consultas
            otro = Despiece.objects.create(linea=LineaMoto.objects.get(nombre="Aerox 155"), version="X", anio=2024)
            Lamina.objects.create(despiece=otro, figura=1, titulo="T", pieza="freno_del", diagrama="freno_disco")
            with CaptureQueriesContext(connection) as despues:
                self.client.get("/sitemap.xml")
            self.assertEqual(len(despues), len(consultas))

    def test_sitemap_y_robots(self):
        call_command("precalentar_despiece", "--max-segundos", "0", verbosity=0, stdout=StringIO())
        r = self.client.get("/sitemap.xml")
        self.assertEqual(r["Content-Type"], "application/xml")
        xml = r.content.decode()
        for url in (reverse("garaje:motos_publicas"), self.moto, self.falla, self.correa, self.pieza):
            self.assertIn(f"<loc>http://testserver{url}</loc>", xml)
        for privada in ("/garaje/", "/cuenta/", "/hoja-de-vida/", "ZZZ99Z"):
            self.assertNotIn(privada, xml)
        robots = self.client.get("/robots.txt").content.decode()
        self.assertNotIn("Disallow: /motos/", robots)
        self.assertNotIn("Disallow: /despiece/", robots)
        self.assertIn("Sitemap: http://testserver/sitemap.xml", robots)

    def test_todas_las_paginas_de_todas_las_motos_abren(self):
        xml = self.client.get("/sitemap.xml").content.decode()
        rutas = re.findall(r"<loc>http://testserver(/motos/[^<]+)</loc>", xml)
        self.assertGreater(len(rutas), 200)
        for ruta in rutas:
            self.assertEqual(self.client.get(ruta).status_code, 200, ruta)

    def test_talleres_de_la_marca_y_agregar_moto(self):
        barrio = Barrio.objects.first() or Barrio.objects.create(nombre="Laureles")
        Taller.objects.all().update(activo=False)
        otro = Taller.objects.create(nombre="Taller General", activo=True, barrio=barrio, direccion="Cl 1", whatsapp="573000000001")
        r = self.client.get(self.moto)
        self.assertContains(r, "Estos son otros talleres")
        self.assertContains(r, "Taller General")
        for n in range(7):
            t = Taller.objects.create(nombre=f"Taller Marca {n}", activo=True, barrio=barrio, direccion="Cl 2", whatsapp="573000000002")
            t.marcas.add(self.nmax.marca)
        r = self.client.get(self.moto)
        self.assertNotContains(r, "Estos son otros talleres")
        self.assertNotContains(r, otro.nombre)
        self.assertEqual(r.content.decode().count('<article class="tc'), 6)
        self.assertContains(r, "Agregar mi moto")
        self.assertNotContains(r, "Ver talleres Yamaha")
        self.client.force_login(get_user_model().objects.get(username="dueno@x.com"))
        self.assertNotContains(self.client.get(self.moto), "¿Tienes una NMAX 155?")

    def test_consultas_de_talleres_no_crecen_con_las_tarjetas(self):
        barrio = Barrio.objects.first() or Barrio.objects.create(nombre="Laureles")
        Taller.objects.all().update(activo=False)

        def contar(n):
            Taller.objects.create(nombre=f"Taller {n}", activo=True, barrio=barrio, direccion="Cl 3", multimarca=True)
            with CaptureQueriesContext(connection) as c:
                mp._talleres_moto(self.nmax, None)
            return len(c)

        contar(0)  # la primera vez también lee los ajustes de la consola
        una = contar(1)
        for n in range(2, 6):
            contar(n)
        self.assertEqual(contar(6), una)

    def test_fallas_con_su_nivel(self):
        def ver(*args, nombre="moto_publica"):
            return self.client.get(reverse(f"garaje:{nombre}", args=list(args)))

        nmax = ver("yamaha-nmax-155")
        self.assertContains(nmax, "Fallas comunes de la Yamaha NMAX 155")
        self.assertContains(nmax, "Además, comunes en motos de este tipo")
        self.assertContains(nmax, "fp-grav-")
        boxer = ver("auteco-bajaj-boxer-ct-125")
        self.assertContains(boxer, "Típicas de motos con este motor (Bajaj Discover 125)")
        self.assertContains(boxer, "fallas típicas de su motor")
        self.assertNotContains(boxer, "reportan sus dueños")
        heredada = ver("auteco-bajaj-boxer-ct-125", "vibra-velocidad", nombre="moto_falla")
        self.assertContains(heredada, "de motor emparentado")
        self.assertContains(heredada, "xbhp.com")
        self.assertContains(heredada, "JH531007")
        nkd = ver("akt-nkd-125")
        self.assertContains(nkd, "Comunes en motos de este tipo")
        for frase in ("reportan sus dueños", "más reportadas", "Fallas comunes de la"):
            self.assertNotContains(nkd, frase)
        tipo = ver("akt-nkd-125", "freno-tras", nombre="moto_falla")
        self.assertContains(tipo, "no es un reporte propio")
        self.assertNotContains(tipo, "Reportado por dueños")

    def test_falla_ventana_diagnostico(self):
        r = self.client.get(self.falla)
        self.assertContains(r, 'id="dx-falla"')
        self.assertContains(r, 'data-abre-dialogo="dx-falla"')
        for texto in ("Qué revisar", "Diagnóstico completo", "Talleres que trabajan"):
            self.assertContains(r, texto)
        self.assertNotContains(r, "data-diag-libre")  # con los interruptores apagados no hay cuadro
        self.assertTrue(any(t in r.content.decode() for t in ("Puedes seguir rodando", "Rueda con cuidado", "Mejor no la ruedes")))

    def test_describe_la_falla_dentro_de_la_ventana(self):
        from unittest import mock
        with mock.patch("garaje.vista_diagnostico_libre.cuadro_activo", return_value=True):
            html = self.client.get(self.falla).content.decode()
            ventana = html[html.index('id="dx-falla"'):html.index("</dialog>")]
            for texto in ('data-dx-ir="describe"', "data-diag-libre", "data-en-ventana", 'name="compacto"'):
                self.assertIn(texto, ventana)
            r = self.client.get(reverse("garaje:diagnostico"),
                                {"t": "cvt", "q": "la moto tiembla al arrancar", "parte": "libre", "compacto": "1"})
        self.assertContains(r, "diag-libre-mas")
        self.assertNotContains(r, "#elige-sintoma")

    def test_diagnostico_completo_en_la_misma_ventana(self):
        html = self.client.get(self.falla).content.decode()
        ventana = html[html.index('id="dx-falla"'):html.index("</dialog>")]
        self.assertIn('data-dx-ir="completo"', ventana)
        self.assertIn("Lo más probable", ventana)
        self.assertNotIn(f'href="{reverse("garaje:diagnostico")}"', ventana)

    def test_talleres_de_la_ventana_con_contacto_y_mensaje_de_la_falla(self):
        from urllib.parse import unquote
        from talleres.models import Barrio, Taller
        marca = LineaMoto.objects.get(nombre="NMAX 155").marca
        taller = Taller.objects.create(nombre="Taller Prueba", responsable="Ana", whatsapp="573001234567",
                                       direccion="Cra 1", barrio=Barrio.objects.first() or Barrio.objects.create(nombre="Centro"),
                                       activo=True)
        taller.marcas.add(marca)
        r = self.client.get(self.falla)
        ref = "yamaha-nmax-155/" + self.falla.rstrip("/").rsplit("/", 1)[1]
        for texto in ("Taller Prueba", "Trabaja Yamaha", reverse("talleres:ir_llamar", args=[taller.slug]), "?falla=yamaha-nmax-155/"):
            self.assertContains(r, texto)
        wa = self.client.get(reverse("talleres:ir_whatsapp", args=[taller.slug]), {"falla": ref})
        for texto in ("Moto: Yamaha NMAX 155", "Síntoma:", "Posible causa:"):
            self.assertIn(texto, unquote(wa["Location"]))
        mala = self.client.get(reverse("talleres:ir_whatsapp", args=[taller.slug]), {"falla": "x/y"})
        self.assertIn("te encontré en TallerYa.", unquote(mala["Location"]))

    def test_volver_respeta_el_origen(self):
        from .despiece_publico import volver
        from django.test import RequestFactory
        rf = RequestFactory()
        pedido = rf.get("/despiece/x/", HTTP_REFERER="http://testserver/garaje/3/?t=1")
        self.assertEqual(volver(pedido, "/motos/x/", "X"), {"url": "/garaje/3/?t=1", "texto": "Mi garaje"})
        for ref in ("https://otro.com/garaje/3/", "http://testserver/despiece/x/freno/",
                    "http://testserver/despiece/x/esquema/freno/"):
            pedido = rf.get("/despiece/x/", HTTP_REFERER=ref)
            self.assertEqual(volver(pedido, "/motos/x/", "X"), {"url": "/motos/x/", "texto": "X"})

    def test_volver_no_entra_en_bucle_entre_portada_y_conjunto(self):
        slug = "yamaha-nmax-155"
        portada = reverse("garaje:despiece_moto", args=[slug])
        conjunto = self.client.get(portada).context["dibujos"][0]["slug"]
        conjunto = reverse("garaje:despiece_sistema", args=[slug, conjunto])
        r = self.client.get(portada, HTTP_REFERER="http://testserver" + conjunto)
        self.assertEqual(r.context["volver"], {"url": self.moto, "texto": "Yamaha NMAX 155"})
        r = self.client.get(conjunto, HTTP_REFERER="http://testserver" + portada)
        self.assertContains(r, f'<a href="{portada}" class="volver mt-8">')

    def test_fallas_y_mantenimientos_se_abren_en_ventana(self):
        moto = self.client.get(self.moto)
        self.assertContains(moto, "dx-falla.js")
        self.assertContains(moto, f'href="{self.falla}" data-ventana')
        self.assertContains(moto, f'href="{self.correa}" data-ventana')
        for url in (self.falla, self.correa):
            r = self.client.get(url, {"ventana": "1"})
            self.assertContains(r, '<dialog id="dx-falla"')
            self.assertNotContains(r, "<html")
            self.assertEqual(r["X-Robots-Tag"], "noindex")
            self.assertContains(self.client.get(url), "<html")

    def test_la_guia_por_kilometraje_redirige_a_la_moto(self):
        url = reverse("garaje:moto_kilometraje", args=["yamaha-nmax-155"])
        self.assertRedirects(self.client.get(url), self.moto + "#mantenimiento", status_code=301,
                             fetch_redirect_response=False)
        for origen in (self.moto, self.correa, self.falla):
            self.assertNotContains(self.client.get(origen), url)
        self.assertNotIn("/kilometraje/", self.client.get("/sitemap.xml").content.decode())
        self.assertEqual(self.client.get(reverse("garaje:moto_kilometraje", args=["no-existe"])).status_code, 404)


class EnlacesGuiasTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.usuario = get_user_model().objects.create_user("motero@x.com", "motero@x.com", "x")
        motero = Motociclista.objects.create(nombre="Ana", celular="573001112244", usuario=cls.usuario)
        nmax = LineaMoto.objects.get(nombre="NMAX 155")
        cls.moto = Moto.objects.create(motociclista=motero, linea=nmax, modelo=2023, placa="ABC12D", km_actual=100,
                                       km_inicial=0)

    def test_la_moto_del_garaje_no_enlaza_la_guia(self):
        self.client.force_login(self.usuario)
        r = self.client.get(reverse("garaje:moto", args=[self.moto.pk]))
        self.assertNotContains(r, reverse("garaje:moto_kilometraje", args=["yamaha-nmax-155"]))

    def test_el_indice_esta_en_talleres_y_en_la_portada(self):
        r = self.client.get(reverse("talleres:inicio"))
        self.assertContains(r, "<strong>Guías de mantenimiento</strong>")
        self.assertContains(r, "tp-guias")
        self.assertContains(self.client.get(reverse("talleres:directorio")), "Guías de mantenimiento por moto")


class CostosPublicosTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.nmax = LineaMoto.objects.get(nombre="NMAX 155")
        cls.barrio = Barrio.objects.get_or_create(nombre="Belén", ciudad="Medellín")[0]
        cls.aceite = Servicio.objects.get_or_create(nombre="Cambio de aceite")[0]

    def setUp(self):
        cache.clear()

    def _taller(self, n, desde, cilindraje="media", correo=None, **kw):
        usuario = get_user_model().objects.create_user(correo, correo, "x") if correo else None
        t = Taller.objects.create(nombre=f"T{n}", responsable="R", whatsapp="573000000000", direccion="C 1",
                                  barrio=self.barrio, usuario=usuario, **{"activo": True, "mostrar_precios": True, **kw})
        return PrecioServicio.objects.create(taller=t, servicio=self.aceite, cilindraje=cilindraje, desde=desde,
                                             hasta=desde + 20000)

    def _costos(self):
        with mock.patch("garaje.guias_publico.ajuste", return_value=True):
            return guias.costos(self.nmax, ["aceite"])

    def test_mediana_con_tres_y_sin_ocultos_demo_ni_viejos(self):
        self._taller(1, 30000)
        self._taller(2, 40000)
        self._taller(3, 90000, mostrar_precios=False)
        self._taller(4, 90000, activo=False)
        self._taller(5, 90000, correo="a.demo@tallerya.local")
        self._taller(6, 90000, cilindraje="baja")
        viejo = self._taller(7, 90000)
        PrecioServicio.objects.filter(pk=viejo.pk).update(actualizado=timezone.now() - timedelta(days=100))
        self.assertEqual(self._costos(), [])  # solo 2 valen
        self._taller(8, 50000, cilindraje="")
        c, = self._costos()
        self.assertEqual((c["desde"], c["hasta"], c["publican"]), (40000, 60000, 3))

    def test_apagado_no_muestra_y_encendido_sale_en_la_pagina(self):
        for i in range(3):
            self._taller(i, 30000)
        url = reverse("garaje:moto_mantenimiento", args=["yamaha-nmax-155", "aceite"])
        with mock.patch("garaje.guias_publico.ajuste", return_value=False):
            self.assertNotContains(self.client.get(url), "Cuánto cobran en Medellín")
        with mock.patch("garaje.guias_publico.ajuste", return_value=True):
            r = self.client.get(url)
        self.assertContains(r, "Cuánto cobran en Medellín")
        self.assertContains(r, "$30.000 a $50.000")
