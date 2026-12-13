"""Mantenimiento en la página pública: lista completa del plan, «≈ aprox.» por fila y el manual manda."""
from django.test import TestCase
from django.urls import reverse
from django.utils.text import slugify

from . import motos_publico as mp
from .models import LineaMoto


class FichasMantenimientoTests(TestCase):
    def tareas(self, nombre):
        linea = LineaMoto.objects.select_related("marca").get(nombre=nombre)
        return linea, {t["clave"]: t for t in mp.tareas_de(linea, plan_general=True)}

    def test_lista_todo_el_plan_y_marca_lo_aproximado(self):
        linea, tareas = self.tareas("NKD 125")
        _, otras = self.tareas("TT 125 DS")
        self.assertEqual(set(tareas), set(otras))
        self.assertEqual(tareas["kit-arrastre"]["texto"], "Cada 18.000 km")  # el manual no lo da: el general, sin inventar
        self.assertFalse(tareas["bujia"]["fila_aprox"])  # manual de garantías AKT
        self.assertTrue(tareas["cadena-lubricar"]["fila_aprox"])
        self.assertEqual(tareas["cadena-lubricar"]["km"], 500)  # el manual manda
        r = self.client.get(reverse("garaje:moto_publica", args=[slugify(str(linea))]))
        self.assertEqual(r.content.decode().count('class="km-aprox"'), sum(t["fila_aprox"] for t in tareas.values()))
        self.assertNotContains(r, "Plazos aproximados")
        self.assertEqual(self.client.get(tareas["bujia"]["url"]).status_code, 200)

    def test_lo_del_manual_va_sin_insignia(self):
        _, tareas = self.tareas("NMAX 155")
        self.assertFalse(tareas["aceite"]["fila_aprox"])
        self.assertTrue(tareas["llanta-del"]["fila_aprox"])
