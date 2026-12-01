"""Piloto «Tips y fallas frecuentes» (garaje/fallas.py)."""
import json

from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.urls import reverse

from cupones.models import Motociclista

from . import fallas
from .intervalos import slug_linea
from .models import LineaMoto, Moto

User = get_user_model()


class DatosFallasTests(TestCase):
    def test_todos_los_archivos_cargan_y_son_validos(self):
        archivos = [r for r in fallas.CARPETA.glob("*.json") if not r.name.startswith("_") and r.name != "generales.json"]
        self.assertGreaterEqual(len(archivos), 33)
        for ruta in archivos:
            datos = json.loads(ruta.read_text(encoding="utf-8"))
            fallas.validar(datos, ruta.name)
            self.assertTrue(3 <= len(datos["fallas"]) <= 6, ruta.name)
            self.assertTrue(3 <= len(datos["tips"]) <= 5, ruta.name)
        fallas.limpiar_cache()
        self.assertEqual(set(fallas._generales()), {"scooter", "calle", "enduro", "sport"})

    def test_slug_igual_que_intervalos(self):
        nmax = LineaMoto.objects.get(nombre="NMAX 155")
        self.assertEqual(slug_linea(nmax), "yamaha_nmax_155")
        self.assertEqual(fallas.de_linea(nmax)["linea"], "Yamaha NMAX 155")

    def test_validar_rechaza_gravedad_y_fuente_desconocidas(self):
        base = {"clave": "x", "titulo": "t", "sintoma": "s", "causa": "c", "que_hacer": "q", "alcance": "modelo",
                "fuentes": ["manual"]}
        with self.assertRaises(fallas.FallasInvalidas):
            fallas.validar({"fuentes": {"manual": {}}, "fallas": [{**base, "gravedad": "grave"}], "tips": []})
        with self.assertRaises(fallas.FallasInvalidas):
            fallas.validar({"fuentes": {}, "fallas": [{**base, "gravedad": "cuidado"}], "tips": []})


    def test_familias_apuntan_a_fallas_propias_del_hermano(self):
        fallas.limpiar_cache()
        slugs = {slug_linea(l) for l in LineaMoto.objects.select_related("marca")}
        for slug, fam in fallas._familias().items():
            self.assertTrue({slug, fam["hermano"]} <= slugs, slug)
            self.assertTrue(fam["comparte"] and fam["fuentes"] and fam["claves"], slug)
            propias = {f["clave"] for f in fallas._cargar(fam["hermano"])["fallas"] if f["alcance"] == "modelo"}
            self.assertTrue(set(fam["claves"]) <= propias, slug)

    def test_toda_linea_tiene_algo_que_mostrar_con_su_nivel(self):
        for linea in LineaMoto.objects.select_related("marca"):
            r = fallas.por_niveles(linea)
            self.assertTrue(r["fallas"], linea)
            self.assertEqual(r["fallas"][0]["nivel"], r["nivel"], linea)
            self.assertEqual(len({f["clave"] for f in r["fallas"]}), len(r["fallas"]), linea)
            self.assertTrue(all(f["nivel"] in ("modelo", "motor", "tipo") for f in r["fallas"]), linea)
            self.assertEqual(fallas.de_talleres(linea), [])

    def test_linea_sin_archivo_usa_nivel_de_motor_o_de_tipo(self):
        for linea in LineaMoto.objects.select_related("marca"):
            if not fallas.de_linea(linea):  # no se exige archivo: las fallas no se inventan
                self.assertIn(fallas.por_niveles(linea)["nivel"], ("motor", "tipo"), linea)


class SeccionFallasTests(TestCase):
    def setUp(self):
        usuario = User.objects.create_user("ana@x.com", "ana@x.com", "Clave-segura-2026")
        self.motero = Motociclista.objects.create(nombre="Ana", celular="573001112222", usuario=usuario)
        self.client.force_login(usuario)

    def _moto(self, nombre_linea):
        linea = LineaMoto.objects.get(nombre=nombre_linea)
        return Moto.objects.create(motociclista=self.motero, linea=linea, modelo=2021, km_inicial=0, km_actual=20000)

    @override_settings(FALLAS_FRECUENTES_ACTIVO=True)
    def test_aparece_con_la_bandera(self):
        moto = self._moto("NMAX 155")
        r = self.client.get(reverse("garaje:moto", args=[moto.pk]))
        self.assertContains(r, 'id="fallas-frecuentes"')
        self.assertContains(r, "Lo que más les pasa a las Yamaha NMAX 155")
        self.assertContains(r, "¿Te está pasando?")
        self.assertContains(r, f"moto={moto.pk}&amp;s=cvt&amp;que=tiembla")
        self.assertContains(r, "garaje/css/fallas.css")

    @override_settings(FALLAS_FRECUENTES_ACTIVO=True)
    def test_resalta_la_tarea_vencida_del_plan(self):
        moto = self._moto("NMAX 155")  # 20.000 km sin registros: la correa (18.000 km) ya pasó
        r = self.client.get(reverse("garaje:moto", args=[moto.pk]))
        self.assertContains(r, "falla--toca")
        self.assertContains(r, "En tu agenda:")
        self.assertContains(r, "(requiere atención)")

    @override_settings(FALLAS_FRECUENTES_ACTIVO=False)
    def test_desaparece_sin_la_bandera(self):
        moto = self._moto("NMAX 155")
        r = self.client.get(reverse("garaje:moto", args=[moto.pk]))
        self.assertEqual(r.status_code, 200)
        self.assertNotContains(r, "fallas-frecuentes")
        self.assertNotContains(r, "fallas.css")

    @override_settings(FALLAS_FRECUENTES_ACTIVO=True)
    def test_modelo_sin_datos_muestra_tips_generales(self):
        base = LineaMoto.objects.get(nombre="Duke 200")
        linea = LineaMoto.objects.create(marca=base.marca, nombre="Prueba Sin Datos 999", tipo="calle", cilindraje=125)
        moto = Moto.objects.create(motociclista=self.motero, linea=linea, modelo=2021, km_inicial=0, km_actual=1000)
        self.assertIsNone(fallas.de_linea(moto.linea))
        r = self.client.get(reverse("garaje:moto", args=[moto.pk]))
        self.assertContains(r, 'id="fallas-frecuentes"')
        self.assertContains(r, "Cadena después de la lluvia")
        self.assertContains(r, "Comunes en motos de este tipo")
        self.assertContains(r, "Traqueteo de la cadena")
        self.assertContains(r, "De este tipo de moto")
        self.assertNotContains(r, "De este modelo")
        self.assertNotContains(r, "Lo que más les pasa")

    @override_settings(FALLAS_FRECUENTES_ACTIVO=True)
    def test_nivel_modelo_marca_cada_falla(self):
        r = self.client.get(reverse("garaje:moto", args=[self._moto("NMAX 155").pk]))
        self.assertContains(r, "De este modelo")
        self.assertContains(r, "De este tipo de moto")
        self.assertNotContains(r, "De motor emparentado")

    @override_settings(FALLAS_FRECUENTES_ACTIVO=True)
    def test_nivel_motor_hereda_del_hermano(self):
        r = self.client.get(reverse("garaje:moto", args=[self._moto("Boxer CT 125").pk]))
        self.assertContains(r, "Típicas de motos con este motor (Bajaj Discover 125)")
        self.assertContains(r, "Vibra al subir de velocidad")
        self.assertContains(r, "De motor emparentado")
        self.assertContains(r, "Además, comunes en motos de este tipo")
        self.assertNotContains(r, "Reportes de dueños de cadena ruidosa")  # no es del motor: no se hereda
        self.assertNotContains(r, "Lo que más les pasa")
        self.assertNotContains(r, "De talleres de TallerYa")

    @override_settings(FALLAS_FRECUENTES_ACTIVO=True)
    def test_nivel_tipo_sin_hermano(self):
        r = self.client.get(reverse("garaje:moto", args=[self._moto("NKD 125").pk]))
        self.assertContains(r, "Comunes en motos de este tipo")
        self.assertContains(r, "De este tipo de moto")
        self.assertNotContains(r, "De motor emparentado")
        self.assertNotContains(r, "Lo que más les pasa")
