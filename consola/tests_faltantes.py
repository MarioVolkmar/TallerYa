"""Informe «Qué le falta a cada moto»: acceso solo para staff y cálculo de cada columna."""
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.shortcuts import resolve_url
from django.test import SimpleTestCase, TestCase

from garaje import auditoria_lineas as aud
from garaje.models import Despiece, Lamina, LineaMoto, ParteDespiece, TareaMantenimiento
from talleres.models import Marca

from .vistas.faltantes import filtrar

User = get_user_model()
URL = "/consola/?seccion=faltantes"
URL_PDF = "/consola/que-falta.pdf"


class AccesoFaltantesTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.staff = User.objects.create_user("a@t.co", "a@t.co", "clave-segura-123", is_staff=True)
        cls.motero = User.objects.create_user("m@t.co", "m@t.co", "clave-segura-123")

    def setUp(self):
        cache.clear()
        self.addCleanup(cache.clear)

    def test_anonimo_va_al_login(self):
        for url in (URL, URL_PDF):
            r = self.client.get(url)
            self.assertEqual(r.status_code, 302, url)
            self.assertTrue(r["Location"].startswith(resolve_url(settings.LOGIN_URL)), r["Location"])

    def test_no_staff_rechazado(self):
        self.client.force_login(self.motero)
        for url in (URL, URL_PDF):
            self.assertEqual(self.client.get(url).status_code, 403, url)

    def test_staff_ve_la_pagina_y_el_menu(self):
        self.client.force_login(self.staff)
        r = self.client.get(URL)
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Qué le falta a cada moto")
        self.assertContains(r, URL_PDF)
        self.assertContains(r, 'href="?seccion=faltantes"')  # entrada en el menú de grupos

    def test_staff_descarga_el_pdf(self):
        self.client.force_login(self.staff)
        r = self.client.get(URL_PDF)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r["Content-Type"], "application/pdf")
        self.assertIn("attachment", r["Content-Disposition"])
        self.assertTrue(r.content.startswith(b"%PDF"))

    def test_filtros_no_rompen(self):
        self.client.force_login(self.staff)
        r = self.client.get(URL + "&columna=laminas&estado=falta&prioridad=alta&q=zzz")
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Ninguna moto con esos filtros.")


class ColumnasTest(SimpleTestCase):
    def test_intervalos(self):
        self.assertEqual(aud.col_intervalos(None).estado, aud.FALTA)
        exactas = {"tareas": {"aceite": {"km": 3000}, "bujia": {"km": 6000}}}
        self.assertEqual(aud.col_intervalos(exactas).estado, aud.COMPLETO)
        aprox = {"tareas": {"aceite": {"km": 3000}, "bujia": {"km": 6000, "aproximado": True}}}
        col = aud.col_intervalos(aprox)
        self.assertEqual((col.estado, col.cifras["aprox"]), (aud.PARCIAL, 1))
        self.assertIn("aproximada", col.falta)
        # «sin_dato» = el manual no lo trae: se informa, pero no baja el estado
        sin = {"tareas": {"aceite": {"km": 3000}}, "sin_dato": {"valvulas": "No está en el manual"}}
        col = aud.col_intervalos(sin)
        self.assertEqual((col.estado, col.cifras["sin_dato"]), (aud.COMPLETO, 1))
        self.assertIn("sin dato", col.detalle)
        # versiones por año (Gixxer) también cuentan
        versiones = {"tareas": {}, "versiones": [{"tareas": {"aceite": {"km": 3000, "aproximado": True}}}]}
        self.assertEqual(aud.col_intervalos(versiones).estado, aud.PARCIAL)

    def test_fallas(self):
        self.assertEqual(aud.col_fallas(None).estado, aud.FALTA)
        self.assertEqual(aud.col_fallas({"fallas": [{"alcance": "familia"}]}).estado, aud.PARCIAL)
        self.assertEqual(aud.col_fallas({"fallas": [{"alcance": "modelo"}, {"alcance": "familia"}]}).estado, aud.COMPLETO)

    def test_laminas_mapa_y_3d(self):
        self.assertEqual([aud.col_laminas(n).estado for n in (0, 2, 3)], [aud.FALTA, aud.PARCIAL, aud.COMPLETO])
        self.assertEqual(aud.col_mapa(False).estado, aud.FALTA)
        import re
        modelos = {"textura": [re.compile("nmax", re.I)], "glb": [], "tripo": [re.compile("nkd", re.I)],
                   "rasgos": [re.compile("boxer", re.I)]}
        self.assertEqual(aud.col_tres_d("Yamaha NMAX 155", modelos).estado, aud.COMPLETO)
        self.assertEqual(aud.col_tres_d("AKT NKD 125", modelos).estado, aud.PARCIAL)
        self.assertEqual(aud.col_tres_d("Bajaj Boxer", modelos).estado, aud.PARCIAL)
        self.assertEqual(aud.col_tres_d("Otra 100", modelos).estado, aud.FALTA)

    def test_fuentes(self):
        self.assertEqual(aud.col_fuentes(["manual-usuario.pdf", "catalogo-partes.pdf"], 3).estado, aud.COMPLETO)
        col = aud.col_fuentes(["manual-usuario.pdf"], 0)
        self.assertEqual(col.estado, aud.PARCIAL)
        self.assertIn("catálogo", col.falta)
        self.assertEqual(aud.col_fuentes([], 0).estado, aud.FALTA)
        self.assertEqual(aud.col_fuentes(None, 2).estado, aud.PARCIAL)  # producción: sin carpeta local

    def test_pdfs_de_empareja_carpetas(self):
        carpetas = {"bajajboxerct125": ["a.pdf"], "heroecodeluxe": ["b.pdf"], "hondacb110": ["c.pdf"]}
        self.assertEqual(aud.pdfs_de("auteco_bajaj_boxer_ct_125", carpetas), ["a.pdf"])
        self.assertEqual(aud.pdfs_de("hero_eco_deluxe_100", carpetas), ["b.pdf"])
        self.assertEqual(aud.pdfs_de("honda_cb_125f", carpetas), [])
        self.assertIsNone(aud.pdfs_de("x", None))

    def test_porcentaje_prioridad_y_pendientes(self):
        cols = [aud.Columna(c, aud.COMPLETO, "") for c, _, _ in aud.COLUMNAS]
        f = aud.Ficha("Marca X", "Marca", "marca_x", cols)
        self.assertEqual((f.porcentaje, f.prioridad, f.pendientes), (100, "baja", []))
        cols[0] = aud.Columna("intervalos", aud.FALTA, "")
        cols[5] = aud.Columna("laminas", aud.PARCIAL, "")
        cols[7] = aud.Columna("fotos", aud.NA, "")  # sin datos: no cuenta
        f = aud.Ficha("Marca X", "Marca", "marca_x", cols)
        medible = sum(p for c, _, p in aud.COLUMNAS if c != "fotos")
        self.assertEqual(f.porcentaje, round(100 * (medible - 2 - 0.5) / medible))
        self.assertEqual([(c.clave, p) for c, p in f.pendientes], [("intervalos", "alta"), ("laminas", "baja")])
        r = aud.resumen([f])
        intervalos = next(c for c in r["columnas"] if c["clave"] == "intervalos")
        self.assertEqual((intervalos["falta"], intervalos["medibles"]), (1, 1))

    def test_filtrar(self):
        def ficha(nombre, est_laminas):
            cols = [aud.Columna(c, aud.COMPLETO, "") for c, _, _ in aud.COLUMNAS]
            cols[5] = aud.Columna("laminas", est_laminas, "")
            return aud.Ficha(nombre, "", "", cols)
        fichas = [ficha("Yamaha NMAX", aud.COMPLETO), ficha("AKT NKD", aud.FALTA)]
        self.assertEqual([f.nombre for f in filtrar(fichas, {"columna": "laminas", "estado": "falta"})], ["AKT NKD"])
        self.assertEqual([f.nombre for f in filtrar(fichas, {"columna": "laminas"})], ["AKT NKD"])
        self.assertEqual([f.nombre for f in filtrar(fichas, {"q": "nmax"})], ["Yamaha NMAX"])
        self.assertEqual(len(filtrar(fichas, {})), 2)


class DespieceTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        marca = Marca.objects.create(nombre="Marca de prueba")
        cls.linea = LineaMoto.objects.create(marca=marca, nombre="Prueba 125", cilindraje=125)
        desp = Despiece.objects.create(linea=cls.linea, version="X1", anio=2024)
        lam = Lamina.objects.create(despiece=desp, figura=1, titulo="ENGINE")
        cls.tarea = TareaMantenimiento.objects.first()
        ParteDespiece.objects.create(lamina=lam, ref=1, codigo="A", descripcion="BOLT, FLANGE", tarea=cls.tarea)
        ParteDespiece.objects.create(lamina=lam, ref=2, codigo="B", descripcion="COVER ASSY", nombre_es="Tapa")
        ParteDespiece.objects.create(lamina=lam, ref=3, codigo="C", descripcion="Empaque culata")

    def test_cuenta_partes_traduccion_y_tareas(self):
        datos = aud.datos_despiece()[self.linea.pk]
        self.assertEqual((datos["laminas"], datos["partes"], datos["sin_traducir"]), (1, 3, 1))
        desp, trad = aud.col_despiece(datos, {self.tarea.clave} if self.tarea else set())
        self.assertEqual(trad.estado, aud.PARCIAL)  # 66 %: una parte sigue en inglés
        self.assertIn("1 láminas", desp.detalle)

    def test_sin_despiece(self):
        desp, trad = aud.col_despiece(None, set())
        self.assertEqual((desp.estado, trad.estado), (aud.FALTA, aud.FALTA))

    def test_auditar_incluye_la_linea(self):
        fichas = aud.auditar("Prueba 125")
        self.assertEqual([f.nombre for f in fichas], ["Marca de prueba Prueba 125"])
        self.assertEqual(len(fichas[0].columnas), len(aud.COLUMNAS))
