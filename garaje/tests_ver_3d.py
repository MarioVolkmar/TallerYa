from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import LineaMoto, Marca, Moto


class VerModelos3DTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.staff = User.objects.create_user("jefe", password="x", is_staff=True)
        cls.otro = User.objects.create_user("motero", password="x")

        def linea(marca, nombre):
            m, _ = Marca.objects.get_or_create(nombre=marca)
            return LineaMoto.objects.get_or_create(marca=m, nombre=nombre, defaults={"cilindraje": 150, "tipo": "calle"})[0]

        cls.duke = linea("KTM", "Duke 200")
        cls.xtz = linea("Yamaha", "XTZ 150")
        cls.sin_3d = linea("Otra", "Sin modelo")

    def test_solo_staff(self):
        for url in (reverse("garaje:ver_3d_indice"), reverse("garaje:ver_3d", args=[self.duke.pk])):
            self.assertEqual(self.client.get(url).status_code, 302)
            self.client.force_login(self.otro)
            self.assertEqual(self.client.get(url).status_code, 403)
            self.client.logout()

    def test_lista_solo_lineas_con_3d(self):
        self.client.force_login(self.staff)
        r = self.client.get(reverse("garaje:ver_3d_indice"))
        self.assertContains(r, reverse("garaje:ver_3d", args=[self.duke.pk]))
        self.assertContains(r, reverse("garaje:ver_3d", args=[self.xtz.pk]))
        self.assertNotContains(r, reverse("garaje:ver_3d", args=[self.sin_3d.pk]))
        self.assertEqual(self.client.get(reverse("garaje:ver_3d", args=[self.sin_3d.pk])).status_code, 404)

    def test_visor_sin_guardar_y_dos_modelos_solo_si_existen(self):
        self.client.force_login(self.staff)
        motos = Moto.objects.count()
        r = self.client.get(reverse("garaje:ver_3d", args=[self.duke.pk]))
        self.assertContains(r, 'id="visor"')
        self.assertContains(r, 'id="personalizar"')
        self.assertContains(r, "?modelo3d=tripo")
        self.assertEqual(r.context["personalizacion"]["url"], "")
        r = self.client.get(reverse("garaje:ver_3d", args=[self.xtz.pk]))
        self.assertNotContains(r, "?modelo3d=tripo")
        self.assertEqual(Moto.objects.count(), motos)
