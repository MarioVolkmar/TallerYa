"""Esquema pedagógico en el sitio (garaje/esquemas.py, despiece_publico.esquema)."""
import json
import shutil
import tempfile
from pathlib import Path
from unittest import mock

from django.core.cache import cache
from django.test import TestCase
from django.urls import reverse

from garaje import esquemas
from garaje.models import LineaMoto
from consola.models import Ajuste
from talleres.models import Marca

SLUG = "pruebamarca_esq_150"


def _lamina(figura, arte="lam-a", **extra):
    return {"lamina": arte, "moto": "x", "figura": figura, "intervalos": SLUG, "arte": arte,
            "cabeza": {"cinta": "c", "titulo": "Freno delantero · Pruebamarca Esq 150",
                       "aviso": "Prototipo local. Dibujos propios. Solo el freno."},
            "visor": {"titulo": "Freno", "sub": "Lámina 3 · 2 piezas"}, "pie": "Dibujo propio. Prototipo local.",
            "textos": {"laminaAria": "Dibujo del freno."},
            "piezas": [{"n": 1}, {"n": 2}, {"n": 2}, {"n": 9, "oculto": True}], **extra}


def _fuente(raiz):
    """Una carpeta `motor/` mínima: motor común, capa v3 y láminas buenas, copias y descartadas."""
    raiz = Path(raiz)
    (raiz / "datos").mkdir(parents=True)
    (raiz / "prototipo-v3").mkdir()
    for n in esquemas.MOTOR:
        (raiz / n).write_text("// motor", encoding="utf-8")
    (raiz / "esquema.css").write_text(":root{--a:1}\nbody{margin:0}\nh1,.esq-x{color:red}\n"
                                      "@media(min-width:9px){button{a:b}}\n@keyframes k{from{opacity:0}}", encoding="utf-8")
    (raiz / "prototipo-v3" / "prototipo.js").write_text("// v3", encoding="utf-8")
    (raiz / "prototipo-v3" / "prototipo.css").write_text(".p3{a:b}", encoding="utf-8")
    datos = raiz / "datos"
    escribir = lambda nombre, d: (datos / nombre).write_text(json.dumps(d), encoding="utf-8")
    escribir("lam-a.json", _lamina(3))
    escribir("lam-a.antes.json", _lamina(3))                      # copia de respaldo: no va
    escribir("lam-a-estilo.json", _lamina(3, arte="lam-a"))        # misma figura, nombre más largo: no va
    escribir("x.remap.json", _lamina(3, arte="lam-a"))            # tabla de renumeración: no va aunque su nombre sea más corto
    escribir("lam-b.json", _lamina(4, arte="lam-b", publicar=False))  # apagada a mano
    escribir("lam-c.json", _lamina(5, arte="lam-c"))               # sin arte: no va
    escribir("lam-d.json", _lamina(6, arte="lam-d", sistema="Suspensión trasera"))
    for arte in ("lam-a", "lam-b", "lam-d"):
        (datos / f"{arte}-arte.js").write_text("window.ESQ_ARTE={}", encoding="utf-8")
    return raiz


class AcotarCssTest(TestCase):
    def test_prefija_selectores_y_respeta_keyframes(self):
        css = esquemas.acotar_css(":root{--a:1}\nhtml{x:y}\nbody .z{m:0}\nh1,.esq-x{c:r}\n"
                                  "@media(min-width:9px){button{a:b}}\n@keyframes k{from{opacity:0}}")
        self.assertIn(".esq-sitio{--a:1}", css)
        self.assertIn(".esq-sitio{x:y}", css)
        self.assertIn(".esq-sitio .z{m:0}", css)
        self.assertIn(".esq-sitio h1,.esq-sitio .esq-x{c:r}", css)
        self.assertIn("@media(min-width:9px){.esq-sitio button{a:b}}", css)
        self.assertIn("@keyframes k{from{opacity:0}}", css)
        self.assertNotIn("body", css)


class PublicarTest(TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.fuente, self.destino = _fuente(self.tmp / "motor"), self.tmp / "publicado"

    def test_publica_solo_las_terminadas(self):
        (self.destino / "datos").mkdir(parents=True)
        (self.destino / "datos" / "vieja.json").write_text("{}", encoding="utf-8")
        lista = esquemas.publicar(self.fuente, self.destino)
        self.assertEqual([e["archivo"] for e in lista], ["lam-a", "lam-d"])
        a, d = lista
        self.assertEqual((a["slug"], a["figura"], a["piezas"], a["servicio"]), ("freno-delantero", "3", 3, "frenos"))
        self.assertEqual((d["slug"], d["servicio"]), ("freno-delantero-6", "frenos"))  # mismo título: lleva la figura
        self.assertFalse((self.destino / "datos" / "vieja.json").exists())
        self.assertTrue((self.destino / "datos" / "lam-a-arte.js").is_file())
        publicado = json.loads((self.destino / "datos" / "lam-a.json").read_text(encoding="utf-8"))
        self.assertEqual(publicado["cabeza"]["aviso"], "Dibujos propios. Solo el freno.")
        self.assertEqual(publicado["pie"], "Dibujo propio.")
        self.assertIn(".esq-sitio h1", (self.destino / "esquema.css").read_text(encoding="utf-8"))
        self.assertTrue((self.destino / "esquema-v3.js").is_file())
        indice = json.loads((self.destino / "indice.json").read_text(encoding="utf-8"))
        self.assertEqual(len(indice), 2)

    def test_sin_motor_falla_claro(self):
        with self.assertRaises(FileNotFoundError):
            esquemas.publicar(self.tmp / "no-existe", self.destino)


class CruceConjuntoLaminaTest(TestCase):
    def test_codigo_de_catalogo(self):
        casos = {"F-5 FRENO DELANTERO": "F5", "F-13-1 REAR WHEEL(GLH125SH)": "F13-1", "E-6-1 CLUTCH": "E6-1",
                 "F-3A FRENO": "F3A", "FRONT BRAKE CALIPER": "", "CALIPER DELANTERO": "", "": ""}
        for titulo, codigo in casos.items():
            self.assertEqual(esquemas.codigo_figura(titulo), codigo, titulo)

    def test_coincide_por_numero_o_codigo_exacto(self):
        self.assertTrue(esquemas.coincide({"figura": "22"}, 22))
        self.assertTrue(esquemas.coincide({"figura": "F13-1"}, 213, "F13-1"))
        self.assertFalse(esquemas.coincide({"figura": "F1"}, 213, "F13-1"))
        self.assertFalse(esquemas.coincide({"figura": "F13"}, 213, "F13-1"))
        self.assertFalse(esquemas.coincide({"figura": "8"}, 208, "F8"))


class PaginaEsquemaTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        marca = Marca.objects.create(nombre="Pruebamarca")
        cls.linea = LineaMoto.objects.create(marca=marca, nombre="Esq 150", cilindraje=150)
        Ajuste.objects.create(clave="esquemas_activo", valor=True)  # interruptor de la consola prendido

    def setUp(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        destino = tmp / "publicado"
        esquemas.publicar(_fuente(tmp / "motor"), destino)
        p = mock.patch.object(esquemas, "DESTINO", destino)  # las pruebas corren con DEBUG=False: no publica sola
        p.start()
        self.addCleanup(p.stop)
        esquemas._cache.clear()
        cache.clear()
        self.addCleanup(cache.clear)

    def test_pagina_de_la_lamina(self):
        r = self.client.get(reverse("garaje:despiece_esquema", args=["pruebamarca-esq-150", "freno-delantero"]))
        self.assertEqual(r.status_code, 200)
        html = r.content.decode()
        self.assertIn('<div class="esq-sitio">', html)
        self.assertIn("garaje/esquemas/datos/lam-a.json?v=", html)
        self.assertIn("garaje/esquemas/datos/lam-a-arte.js", html)
        self.assertIn("garaje/esquemas/esquema-v3.js", html)
        self.assertIn(reverse("talleres:emergencias"), html)
        self.assertIn('id="dp-mas-esq"', html)  # la otra lámina de la moto
        # «Talleres» de la ficha: la lista de la ventana de diagnóstico (talleres de la marca)
        self.assertIn('<dialog id="esq-talleres"', html)
        self.assertIn("Talleres que trabajan Pruebamarca", html)
        self.assertIn(f"?marca={self.linea.marca_id}", html)
        # «Pedir repuestos» apagado por defecto: el motor no pinta el botón
        self.assertIn("pedir: false,", html)
        Ajuste.objects.create(clave="pedir_repuestos_activo", valor=True)
        cache.clear()
        for url in (r.request["PATH_INFO"], r.request["PATH_INFO"] + "?ventana=1"):
            self.assertContains(self.client.get(url), "pedir: true,")

    def test_lamina_o_moto_desconocida(self):
        self.assertEqual(self.client.get(reverse("garaje:despiece_esquema", args=["pruebamarca-esq-150", "nada"])).status_code, 404)
        self.assertEqual(self.client.get(reverse("garaje:despiece_esquema", args=["otra-moto", "freno-delantero"])).status_code, 404)

    def test_moto_sin_despiece_muestra_sus_esquemas(self):
        r = self.client.get(reverse("garaje:despiece_moto", args=["pruebamarca-esq-150"]))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Esquemas para armar y desarmar")
        self.assertContains(r, reverse("garaje:despiece_esquema", args=["pruebamarca-esq-150", "freno-delantero-6"]))

    def test_seccion_destacada_y_enlaces(self):
        html = self.client.get(reverse("garaje:despiece_moto", args=["pruebamarca-esq-150"])).content.decode()
        self.assertIn('id="como-funciona"', html)
        self.assertIn('id="dp-esq">Cómo funciona<', html)
        self.assertEqual([g["nombre"] for g in esquemas.por_sistema(esquemas.de_linea(self.linea))], ["Frenos"])
        self.assertTrue(esquemas.url_moto(self.linea).endswith("/despiece/pruebamarca-esq-150/#como-funciona"))
        with mock.patch.dict(esquemas.LAMINAS_DE_TAREA, {"pastillas": ("freno",)}):
            self.assertIn("/esquema/freno-delantero", esquemas.url_falla(self.linea, {"tareas": ["pastillas"]}))
            self.assertEqual(esquemas.url_falla(self.linea, {"tareas": ["bateria"]}), "")

    def test_sin_sesion_en_paginas_de_la_moto_y_sitemap(self):
        from garaje import motos_publico
        self.linea.slug, self.linea.url_publica = "pruebamarca-esq-150", "/motos/pruebamarca-esq-150/"
        prendido = esquemas.activo()
        with mock.patch.object(motos_publico, "lineas", return_value=[self.linea]):
            r = self.client.get(reverse("garaje:moto_publica", args=[self.linea.slug]))
        self.assertEqual(r.status_code, 200)
        self.assertEqual("/despiece/pruebamarca-esq-150/#como-funciona" in r.content.decode(), prendido)

    def test_de_figura(self):
        self.assertEqual(esquemas.de_figura(self.linea, 3)["archivo"], "lam-a")
        self.assertIsNone(esquemas.de_figura(self.linea, 99))

    def test_en_ventana(self):
        url = reverse("garaje:despiece_esquema", args=["pruebamarca-esq-150", "freno-delantero"])
        self.assertEqual(self.client.get(url)["X-Frame-Options"], "DENY")
        r = self.client.get(url + "?ventana=1")
        self.assertEqual(r["X-Frame-Options"], "SAMEORIGIN")
        self.assertIn("frame-ancestors 'self'", r["Content-Security-Policy"])
        self.assertContains(r, "garaje/esquemas/datos/lam-a.json?v=")
        self.assertContains(r, "garaje/js/esquema_ventana.js")
        self.assertNotContains(r, 'id="cabecera"')
        self.assertNotContains(r, 'id="dp-mas-esq"')


class InterruptorApagadoTest(PaginaEsquemaTest):
    """Con el interruptor apagado (el valor por defecto) el sitio queda como sin esquemas."""

    @classmethod
    def setUpTestData(cls):
        super().setUpTestData()
        Ajuste.objects.filter(clave="esquemas_activo").update(valor=False)

    def test_pagina_de_la_lamina(self):
        r = self.client.get(reverse("garaje:despiece_esquema", args=["pruebamarca-esq-150", "freno-delantero"]))
        self.assertEqual(r.status_code, 404)

    def test_en_ventana(self):
        url = reverse("garaje:despiece_esquema", args=["pruebamarca-esq-150", "freno-delantero"])
        self.assertEqual(self.client.get(url + "?ventana=1").status_code, 404)

    def test_lamina_o_moto_desconocida(self):
        self.assertEqual(self.client.get(reverse("garaje:despiece_esquema", args=["otra-moto", "x"])).status_code, 404)

    def test_moto_sin_despiece_muestra_sus_esquemas(self):
        # sin despiece dibujado y sin esquemas, la moto no tiene página (como antes)
        self.assertEqual(self.client.get(reverse("garaje:despiece_moto", args=["pruebamarca-esq-150"])).status_code, 404)

    def test_de_figura(self):
        self.assertIsNone(esquemas.de_figura(self.linea, 3))
        self.assertEqual(esquemas.de_linea(self.linea), [])
        self.assertEqual(esquemas.lineas(), {})

    def test_seccion_destacada_y_enlaces(self):
        self.assertEqual(esquemas.url_moto(self.linea), "")
        with mock.patch.dict(esquemas.LAMINAS_DE_TAREA, {"pastillas": ("freno",)}):
            self.assertEqual(esquemas.url_falla(self.linea, {"tareas": ["pastillas"]}), "")

    def test_apagado_por_defecto(self):
        Ajuste.objects.filter(clave="esquemas_activo").delete()
        cache.clear()
        self.assertFalse(esquemas.activo())
