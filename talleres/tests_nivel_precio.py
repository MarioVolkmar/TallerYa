from django.core.cache import cache
from django.test import TestCase
from django.urls import reverse

from consola.models import Ajuste

from .models import Barrio, PrecioServicio, Servicio, Taller
from .precios import niveles_precio


class NivelPrecioTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.barrio = Barrio.objects.get_or_create(nombre="Laureles")[0]
        cls.servicios = [Servicio.objects.get_or_create(nombre=f"Servicio {i}")[0] for i in range(3)]
        cls.talleres = [cls._taller(c) for c in "ABCDE"]
        # La mediana es 100.000: A barato, B en el borde bajo, C en la mediana, D en el borde alto, E caro
        for t, valor in zip(cls.talleres, (80_000, 85_000, 100_000, 115_000, 120_000)):
            for s in cls.servicios:
                PrecioServicio.objects.create(taller=t, servicio=s, desde=valor, hasta=valor)

    @classmethod
    def _taller(cls, letra):
        return Taller.objects.create(nombre=f"Taller {letra}", responsable="A", whatsapp="573000000000", direccion="X",
                                     barrio=cls.barrio, activo=True, nivel_precio=3)

    def setUp(self):
        cache.clear()
        self.addCleanup(cache.clear)

    def _prender(self):
        Ajuste.objects.create(clave="precio_tipico", valor=True)
        cache.clear()

    def test_apagado_no_calcula_ni_muestra(self):
        self.assertEqual(niveles_precio(), {})
        r = self.client.get(reverse("talleres:directorio"), {"orden": "precio"})
        self.assertNotContains(r, "tc-precio")  # el nivel declarado por el taller tampoco sale
        self.assertNotContains(r, "Menor precio")
        self.assertEqual(r.context["orden"], "recomendados")

    def test_niveles_con_los_bordes_en_la_mitad(self):
        self._prender()
        niveles = niveles_precio()
        self.assertEqual([niveles.get(t.pk) for t in self.talleres], [1, 2, 2, 2, 3])

    def test_orden_por_precio_y_tarjetas(self):
        self._prender()
        sin_datos = self._taller("F")  # un solo precio publicado: sin indicador y al final
        PrecioServicio.objects.create(taller=sin_datos, servicio=self.servicios[0], desde=100_000, hasta=100_000)
        r = self.client.get(reverse("talleres:directorio"), {"orden": "precio"})
        lista = r.context["pagina"].object_list
        self.assertEqual(lista[0], self.talleres[0])
        self.assertEqual(lista[-1], sin_datos)
        self.assertIsNone(lista[-1].nivel_calculado)
        self.assertContains(r, 'class="tc-precio"', count=5)

    def test_menos_de_cinco_talleres_no_se_compara(self):
        self._prender()
        PrecioServicio.objects.filter(taller=self.talleres[4], servicio=self.servicios[0]).delete()
        self.assertEqual(niveles_precio(), {})  # quedan 2 servicios comparables: nadie llega a 3

    def test_pide_tres_servicios_por_taller(self):
        self._prender()
        PrecioServicio.objects.filter(servicio=self.servicios[2]).delete()
        self.assertEqual(niveles_precio(), {})

    def test_cilindrajes_no_cuentan_como_servicios_distintos(self):
        self._prender()
        PrecioServicio.objects.filter(servicio=self.servicios[2]).update(servicio=self.servicios[1], cilindraje="media")
        self.assertEqual(niveles_precio(), {})

    def test_inactivos_no_cuentan(self):
        self._prender()
        Taller.objects.filter(pk=self.talleres[0].pk).update(activo=False)
        self.assertEqual(niveles_precio(), {})
