"""Plan que aprende (garaje/intervalo_real.py): intervalo real con datos sintéticos (menos de 5 casos, 5 o más, raros)."""
from datetime import date, timedelta
from io import StringIO

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.core.management import call_command
from django.test import TestCase

from consola.models import Ajuste
from cupones.models import Motociclista
from notificaciones.models import Notificacion
from notificaciones.servicios import generar_para

from . import intervalo_real
from .models import IntervaloReal, LineaMoto, Mantenimiento, Moto, RegistroServicio, TareaMantenimiento
from .plan import calcular_plan

INICIO = date(2026, 1, 10)


class IntervaloRealTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.linea = LineaMoto.objects.select_related("marca").get(nombre="NMAX 155")
        cls.otra = LineaMoto.objects.exclude(pk=cls.linea.pk).first()
        cls.aceite = TareaMantenimiento.objects.get(clave="aceite")
        cls.n = 0

    def setUp(self):
        cache.clear()
        Ajuste.objects.create(clave="plan_aprende", valor=True)

    def moto(self, uso="ciudad", linea=None, perfil=None, km_actual=20_000):
        IntervaloRealTests.n += 1
        if perfil is None:
            usuario = get_user_model().objects.create_user(f"m{self.n}@x.com", f"m{self.n}@x.com", "x")
            perfil = Motociclista.objects.create(nombre="Ana", celular=f"57300{self.n:07d}", usuario=usuario)
        return Moto.objects.create(motociclista=perfil, linea=linea or self.linea, modelo=2022, km_inicial=500,
                                   km_actual=km_actual, perfil_uso=uso)

    def servicios(self, moto, kms, verificado=True, dias=60, tarea=None):
        for i, km in enumerate(kms):
            m = Mantenimiento.objects.create(moto=moto, tarea=tarea or self.aceite, km=km, fecha=INICIO + timedelta(days=dias * i))
            RegistroServicio.objects.filter(mantenimiento=m).update(verificado=verificado)

    def flota(self, intervalos, tarea=None, **campos):
        """Una moto por intervalo, cada una con tres servicios verificados separados por ese intervalo."""
        motos = [self.moto(**campos) for _ in intervalos]
        for moto, iv in zip(motos, intervalos):
            self.servicios(moto, [1000, 1000 + iv, 1000 + 2 * iv], tarea=tarea)
        return motos

    def recalcular(self):
        n = intervalo_real.recalcular()
        cache.clear()
        return n

    # ---- cálculo ----
    def test_menos_de_cinco_motos_no_da_dato(self):
        self.flota([3200, 3300, 3100, 3400])
        self.assertEqual(self.recalcular(), 0)
        plan = calcular_plan(self.moto())
        self.assertTrue(all(t.prediccion is None for t in plan.tareas))

    def test_cinco_motos_dan_la_mediana_redondeada(self):
        self.flota([3150, 3320, 3080, 3410, 3260])
        self.recalcular()
        fila = IntervaloReal.objects.get(linea=self.linea, perfil_uso="ciudad", tarea=self.aceite)
        self.assertEqual((fila.intervalo_km, fila.casos), (3300, 5))  # mediana 3260 → 3.300
        self.assertTrue(IntervaloReal.objects.filter(perfil_uso=intervalo_real.TODOS, casos=5).exists())

    def test_valor_raro_se_descarta(self):
        self.flota([3150, 3320, 3080, 3410, 3260, 19_000])
        self.recalcular()
        fila = IntervaloReal.objects.get(linea=self.linea, perfil_uso="ciudad", tarea=self.aceite)
        self.assertEqual((fila.intervalo_km, fila.casos), (3300, 5))

    def test_raro_que_deja_menos_de_cinco_no_da_dato(self):
        self.flota([3150, 3320, 3080, 3410, 40_000])
        self.assertEqual(self.recalcular(), 0)

    def test_servicios_sin_verificar_no_cuentan(self):
        motos = [self.moto() for _ in range(5)]
        for moto in motos:
            self.servicios(moto, [1000, 4200, 7400], verificado=False)
        self.assertEqual(self.recalcular(), 0)

    def test_mismo_dueno_con_cinco_motos_no_basta(self):
        perfil = self.moto().motociclista
        self.flota([3100, 3200, 3300, 3400, 3500], perfil=perfil)
        self.assertEqual(self.recalcular(), 0)

    def test_saltos_imposibles_y_mismo_dia_fuera(self):
        motos = [self.moto() for _ in range(5)]
        for moto in motos:
            self.servicios(moto, [1000, 30_000], dias=10)  # 2.900 km/día: odómetro mal escrito
            self.servicios(moto, [40_000, 40_050], dias=0)  # el mismo día y < 100 km
        self.assertEqual(self.recalcular(), 0)

    def test_uso_se_guarda_al_registrar_y_no_cambia_despues(self):
        moto = self.moto(uso="trabajo")
        self.servicios(moto, [1000])
        moto.perfil_uso = "fines_semana"
        moto.save()
        self.assertEqual(RegistroServicio.objects.get(moto=moto).perfil_uso, "trabajo")

    def test_por_uso_y_respaldo_de_la_linea(self):
        self.flota([3000, 3100, 3200], uso="ciudad")
        self.flota([2000, 2100], uso="trabajo")
        self.recalcular()
        self.assertFalse(IntervaloReal.objects.filter(perfil_uso="ciudad").exists())  # 3 motos: no alcanza
        todos = IntervaloReal.objects.get(perfil_uso=intervalo_real.TODOS)
        self.assertEqual((todos.intervalo_km, todos.casos), (3000, 5))
        pred = next(t.prediccion for t in calcular_plan(self.moto(uso="carretera")).tareas if t.tarea.pk == self.aceite.pk)
        self.assertFalse(pred.mismo_uso)
        self.assertIn("5 motos de tu misma línea", pred.texto)

    def test_otra_linea_no_recibe_datos(self):
        self.flota([3150, 3320, 3080, 3410, 3260])
        self.recalcular()
        plan = calcular_plan(self.moto(linea=self.otra))
        self.assertTrue(all(t.prediccion is None for t in plan.tareas))

    # ---- predicción en el plan y recordatorios ----
    def tarea_del_plan(self, moto, tarea=None):
        return next(t for t in calcular_plan(moto).tareas if t.tarea.pk == (tarea or self.aceite).pk)

    def test_prediccion_en_el_plan_mas_corta_que_el_manual(self):
        self.flota([3150, 3320, 3080, 3410, 3260])
        self.recalcular()
        moto = self.moto(km_actual=12_500)
        self.servicios(moto, [10_000])
        t = self.tarea_del_plan(moto)
        self.assertLess(3300, t.tarea.intervalo_km)  # la NMAX: aceite cada 6.000 km en el manual
        self.assertEqual((t.prediccion.proximo_km, t.prediccion.casos), (13_300, 5))
        self.assertEqual(t.prediccion.texto, "5 motos como la tuya suelen hacerlo antes, hacia los 13.300 km.")
        self.assertTrue(t.prediccion.comparacion.startswith("El plan del fabricante manda: cada "))
        self.assertEqual(t.prediccion.intervalo_manual, t.tarea.intervalo_km)

    def test_dato_real_mas_largo_o_igual_que_el_manual_nunca_se_muestra(self):
        moto = self.moto(km_actual=12_500)
        manual = self.tarea_del_plan(moto).tarea.intervalo_km
        for intervalos in ([manual + 400] * 5, [manual] * 5):
            with self.subTest(intervalos=intervalos[0]):
                IntervaloReal.objects.all().delete()
                Mantenimiento.objects.exclude(moto=moto).delete()
                self.flota([iv + 20 * k for k, iv in enumerate(intervalos)])
                self.recalcular()
                self.assertTrue(IntervaloReal.objects.exists())  # el dato existe…
                self.assertIsNone(self.tarea_del_plan(moto).prediccion)  # …pero no se recomienda

    def test_pagina_y_recordatorio_sin_dato_mas_largo_que_el_manual(self):
        moto = self.moto(km_actual=12_600)
        manual = self.tarea_del_plan(moto).tarea.intervalo_km
        self.flota([manual + 500 + 30 * k for k in range(5)])
        self.recalcular()
        self.servicios(moto, [12_600 - round(manual * .85)])
        self.client.force_login(moto.motociclista.usuario)
        self.assertNotContains(self.client.get(moto.get_absolute_url()), "suelen hacerlo")
        generar_para(moto.motociclista.usuario)
        self.assertFalse(Notificacion.objects.filter(texto__contains="suelen hacerlo").exists())

    def test_seguridad_nunca_sugiere_esperar_mas(self):
        """Frenos, llantas, suspensión/dirección y arrastre: un dato real más largo que el manual no aparece."""
        moto = self.moto(km_actual=30_000)
        seguras = [t for t in calcular_plan(moto).tareas if t.tarea.intervalo_km and t.tarea.pieza in
                   ("freno_del", "freno_tras", "llanta_del", "llanta_tras", "suspension_del", "suspension_tras",
                    "cadena", "correa")]
        self.assertTrue(seguras)
        for t in seguras:
            self.flota([t.tarea.intervalo_km + 1000 + 50 * k for k in range(5)], tarea=t.tarea)
        self.recalcular()
        for t in calcular_plan(moto).tareas:
            if t.tarea.pk in {s.tarea.pk for s in seguras}:
                self.assertIsNone(t.prediccion, t.tarea.nombre)

    def test_pagina_de_la_moto_muestra_la_prediccion(self):
        self.flota([3150, 3320, 3080, 3410, 3260])
        self.recalcular()
        moto = self.moto(km_actual=12_500)
        self.servicios(moto, [10_000])
        self.client.force_login(moto.motociclista.usuario)
        r = self.client.get(moto.get_absolute_url())
        self.assertContains(r, "5 motos como la tuya suelen hacerlo antes")
        self.assertContains(r, "El plan del fabricante manda")

    def test_interruptor_apagado_no_muestra_ni_calcula(self):
        self.flota([3150, 3320, 3080, 3410, 3260])
        self.recalcular()
        Ajuste.objects.filter(clave="plan_aprende").update(valor=False)
        cache.clear()
        self.assertTrue(all(t.prediccion is None for t in calcular_plan(self.moto()).tareas))
        salida = StringIO()
        call_command("calcular_intervalos_reales", stdout=salida)
        self.assertIn("apagado", salida.getvalue())

    def test_comando_recalcula(self):
        self.flota([3150, 3320, 3080, 3410, 3260])
        salida = StringIO()
        call_command("calcular_intervalos_reales", stdout=salida)
        self.assertIn("Grupos con intervalo real: 2", salida.getvalue())

    def test_recordatorio_lleva_la_prediccion(self):
        self.flota([3150, 3320, 3080, 3410, 3260])
        self.recalcular()
        moto = self.moto(km_actual=12_600)
        self.servicios(moto, [10_000])
        generar_para(moto.motociclista.usuario)
        textos = " ".join(Notificacion.objects.filter(usuario=moto.motociclista.usuario).values_list("texto", flat=True))
        self.assertIn("5 motos como la tuya suelen hacerlo hacia los 13.300 km", textos)
