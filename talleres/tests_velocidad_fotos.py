"""Fotos que suben los talleres: se reducen al guardar (talleres/subidas.reducir_foto) y los .glb quedan en caché."""
import tempfile
from io import BytesIO

from django.conf import settings
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from PIL import Image

from .models import Barrio, FotoTaller, Taller


def foto(ancho, alto, modo="RGB", formato="JPEG", nombre="foto.jpg", exif=None):
    salida = BytesIO()
    Image.new(modo, (ancho, alto), "red").save(salida, formato, **({"exif": exif} if exif else {}))
    return SimpleUploadedFile(nombre, salida.getvalue())


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class FotosReducidasTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        barrio = Barrio.objects.first() or Barrio.objects.create(nombre="Centro", ciudad="Medellín")
        cls.taller = Taller.objects.create(nombre="Taller fotos", barrio=barrio, whatsapp="3000000000")

    def test_foto_grande_se_reduce_se_endereza_y_pierde_el_exif(self):
        exif = Image.Exif()
        exif[0x0112] = 6  # girada 90°, como llega del celular
        f = FotoTaller.objects.create(taller=self.taller, imagen=foto(4000, 3000, exif=exif.tobytes()))
        with Image.open(f.imagen.path) as img:
            self.assertEqual(img.size, (960, 1280))
            self.assertFalse(dict(img.getexif()))

    def test_portada_con_transparencia_queda_en_webp(self):
        self.taller.foto = foto(2000, 1000, "RGBA", "PNG", "logo.png")
        self.taller.save()
        self.assertTrue(self.taller.foto.name.endswith(".webp"))
        self.assertEqual((self.taller.foto.width, self.taller.foto.height), (1280, 640))

    def test_foto_liviana_queda_como_llego(self):
        original = foto(600, 400)
        f = FotoTaller.objects.create(taller=self.taller, imagen=original)
        with f.imagen.open("rb") as guardada:
            original.seek(0)
            self.assertEqual(guardada.read(), original.read())

    def test_guardar_de_nuevo_no_reescribe(self):
        self.taller.foto = foto(3000, 2000)
        self.taller.save()
        nombre = self.taller.foto.name
        self.taller.save()
        self.assertEqual(self.taller.foto.name, nombre)


class CacheModelos3DTests(TestCase):
    def test_solo_los_glb_del_visor_duran_un_mes(self):
        h = {"Cache-Control": "max-age=60"}
        settings.WHITENOISE_ADD_HEADERS_FUNCTION(h, "", "/static/garaje/modelos/raider125_tripo1.glb")
        self.assertIn("max-age=2592000", h["Cache-Control"])
        h = {"Cache-Control": "max-age=60"}
        settings.WHITENOISE_ADD_HEADERS_FUNCTION(h, "", "/static/garaje/js/moto3d.js")
        self.assertEqual(h["Cache-Control"], "max-age=60")
