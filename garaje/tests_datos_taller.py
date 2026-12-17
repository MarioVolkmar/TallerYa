import json
import re
import shutil
import tempfile
from itertools import product
from pathlib import Path
from unittest import mock

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from consola import ajustes
from consola.models import Ajuste, Bitacora, RevisionFicha
from cupones.models import Motociclista
from domicilio.models import MecanicoDomicilio
from inspecciones.models import Inspector
from talleres.models import Barrio, Taller

from . import fichas_manual as fm
from .models import Despiece, Lamina, LineaMoto, ParteDespiece

NMAX = "yamaha_nmax_155"
AUDIENCIAS = ("datos_taller_ve_taller", "datos_taller_ve_mecanico", "datos_taller_ve_dueno")
TALLER, MECANICO, DUENO = AUDIENCIAS
FRENO = {"s": "frena_mal", "cual": "del", "como": "poco"}
# Un par de apriete («17 N·m») o un código de falla («P0122», «código 67»)
PAR_O_CODIGO = re.compile(r"\d\s*N[·.]?m\b|\b[PC]\d{4}\b|[Cc]ódigo \d")


class Base(TestCase):
    @classmethod
    def setUpTestData(cls):
        def usuario(nombre, **kw):
            return User.objects.create_user(nombre, password="x", **kw)

        barrio, _ = Barrio.objects.get_or_create(nombre="Laureles")

        def taller(nombre, activo=True, **kw):
            return Taller.objects.create(nombre=nombre, responsable="R", whatsapp="573001234567", direccion="Cl 1",
                                         barrio=barrio, activo=activo, **kw)

        cls.admin = usuario("jefe", is_staff=True)
        cls.dueno = usuario("dueno")
        Motociclista.objects.create(nombre="Ana", celular="573001112244", usuario=cls.dueno)
        cls.del_taller = usuario("taller")
        publicado = taller("Frenos Don Jairo", usuario=cls.del_taller)
        cls.del_equipo = usuario("equipo")
        Inspector.objects.create(usuario=cls.del_equipo, taller=publicado)
        cls.sin_publicar = usuario("sin_publicar")
        taller("En revisión", activo=False, usuario=cls.sin_publicar)
        cls.mecanico = usuario("mecanico")
        MecanicoDomicilio.objects.create(usuario=cls.mecanico, nombre="Mec", whatsapp="573009998877",
                                         estado=MecanicoDomicilio.Estado.APROBADO)
        cls.pendiente = usuario("pendiente")
        MecanicoDomicilio.objects.create(usuario=cls.pendiente, nombre="Pen", whatsapp="573009998866")
        cls.despiece = Despiece.objects.create(linea=LineaMoto.objects.get(nombre="NMAX 155"), version="BBE4", anio=2024)
        lamina = Lamina.objects.create(despiece=cls.despiece, figura=22, titulo="FRONT BRAKE CALIPER",
                                       titulo_es="Freno delantero", pieza="freno_del", diagrama="freno_disco")
        cls.pastilla = ParteDespiece.objects.create(lamina=lamina, ref=9, codigo="2DP-F5805-00",
                                                    descripcion="BRAKE PAD KIT", nombre_es="Pastillas de freno")

    def setUp(self):
        ajustes.invalidar()
        self.addCleanup(ajustes.invalidar)

    def poner(self, **valores):
        for clave, valor in valores.items():
            Ajuste.objects.update_or_create(clave=clave, defaults={"valor": valor})
        ajustes.invalidar()

    def audiencia(self, taller=True, mecanico=False, dueno=False):
        self.poner(**dict(zip(AUDIENCIAS, (taller, mecanico, dueno))))

    def entrar(self, usuario):
        self.client.logout()
        if usuario:
            self.client.force_login(usuario)


class FichasManualTests(Base):
    def test_todas_las_fichas_cumplen_el_formato(self):
        fichas = list(fm.CARPETA.glob("*.json"))
        self.assertTrue(fichas)
        for ruta in fichas:
            fm._cargar.cache_clear()
            self.assertTrue(fm._cargar(ruta.stem), ruta.name)

    def test_el_origen_no_lleva_parentesis_anidados(self):
        for _slug, ficha in fm.disponibles():
            self.assertNotRegex(fm.origen(ficha), r"\([^)]*\(", ficha["linea"])
        self.assertIn("(Varios, incluye Colombia, XR150LEK)", fm.origen(fm.de_slug("honda_xr_150l")))

    def test_la_pieza_solo_lleva_pares_si_tiene_permiso(self):
        ficha = fm.de_slug(NMAX)
        publico = fm.para_pieza(ficha, "DISK, BRAKE", "Disco de freno", "freno_del")
        taller = fm.para_pieza(ficha, "DISK, BRAKE", "Disco de freno", "freno_del", pares=True)
        self.assertTrue(publico["filas"])
        self.assertFalse([f for f in publico["filas"] if f[0].startswith("Par:")])
        self.assertTrue([f for f in taller["filas"] if f[0].startswith("Par:")])
        self.assertIsNone(fm.para_pieza(ficha, "BOLT, FLANGE", "Tornillo", "freno_del", pares=True))
        self.assertEqual(publico["nota"], ficha["nota_aproximado"])


class PermisosTests(Base):
    def personas(self):
        return {"anonimo": None, "dueno": self.dueno, "taller": self.del_taller, "equipo": self.del_equipo,
                "sin_publicar": self.sin_publicar, "mecanico": self.mecanico, "pendiente": self.pendiente,
                "staff": self.admin}

    def esperado(self, quien, taller, mecanico, dueno):
        """(ve, pares) con los interruptores generales prendidos."""
        if quien == "anonimo":
            return False, False
        profesional = (quien == "staff" or (taller and quien in ("taller", "equipo"))
                       or (mecanico and quien == "mecanico"))
        return bool(profesional or dueno), bool(profesional)

    def test_de_fabrica_solo_talleres_y_administracion(self):
        ven = {quien for quien, u in self.personas().items() if u and fm.puede_ver_datos(u)}
        self.assertEqual(ven, {"taller", "equipo", "staff"})

    def test_cada_combinacion_del_ajuste(self):
        for combinacion in product((True, False), repeat=3):
            self.audiencia(*combinacion)
            for quien, u in self.personas().items():
                with self.subTest(quien=quien, combinacion=combinacion):
                    real = fm.permisos(u) if u else (fm.puede_ver_datos(u), fm.puede_ver_pares(u))
                    self.assertEqual(real, self.esperado(quien, *combinacion))

    def test_interruptor_de_pares_apagado(self):
        self.audiencia(True, True, True)
        self.poner(pares_taller_activo=False)
        for quien, u in self.personas().items():
            self.assertEqual(fm.permisos(u), (quien != "anonimo", False), quien)

    def test_interruptor_general_apagado(self):
        self.audiencia(True, True, True)
        self.poner(datos_taller_activo=False)
        for quien, u in self.personas().items():
            self.assertEqual(fm.permisos(u), (False, False), quien)
        self.assertIsNone(fm.de_slug(NMAX))
        self.entrar(self.admin)
        for url in (reverse("garaje:datos_taller_indice"), reverse("garaje:datos_taller", args=[NMAX])):
            self.assertEqual(self.client.get(url).status_code, 404)

    def test_cuenta_inactiva_no_ve(self):
        self.del_taller.is_active = False
        self.assertEqual(fm.permisos(self.del_taller), (False, False))


class DondeSeVeTests(Base):
    """La ficha de pieza, el diagnóstico y /datos-taller/, decididos en el servidor."""

    def pieza(self):
        r = self.client.get(reverse("garaje:diagnostico_despiece", args=[self.despiece.pk]))
        guia = next(p["guia"] for l in r.json()["laminas"] for p in l["partes"] if p["id"] == self.pastilla.pk)
        return guia.get("taller")

    def diagnostico(self):
        return self.client.get(reverse("garaje:diagnostico"), {"despiece": self.despiece.pk, **FRENO})

    def test_quien_no_puede_no_recibe_nada(self):
        for u in (None, self.dueno, self.mecanico, self.sin_publicar):
            self.entrar(u)
            self.assertIsNone(self.pieza())
            r = self.diagnostico()
            self.assertIsNone(r.context["datos_taller"])
            self.assertNotContains(r, "Qué debe medir el taller")
            r = self.client.get(reverse("garaje:datos_taller", args=[NMAX]))
            self.assertEqual(r.status_code, 403 if u else 302)
            if u:
                self.assertContains(r, "talleres publicados", status_code=403)
                self.assertNotContains(r, "N·m", status_code=403)

    def test_taller_ve_pares_codigos_y_la_nota(self):
        nota = fm.de_slug(NMAX)["nota_aproximado"]
        for u in (self.del_taller, self.del_equipo, self.admin):
            self.entrar(u)
            bloque = self.pieza()
            self.assertEqual(bloque["nota"], nota)
            self.assertTrue([f for f in bloque["filas"] if f[0].startswith("Par:")])
            r = self.diagnostico()
            self.assertContains(r, "Qué debe medir el taller")
            self.assertContains(r, "Pares de apriete (")
            self.assertEqual(r.context["datos_taller"]["nota"], nota)
            self.assertContains(r, nota[:40])
            r = self.client.get(reverse("garaje:datos_taller", args=[NMAX]))
            self.assertContains(r, "N·m")
            self.assertContains(r, "Códigos de falla")
            self.assertContains(r, "(código 67)")
            self.assertEqual(r["Cache-Control"], "private, no-store")

    def test_dueno_activado_nunca_ve_pares_ni_codigos(self):
        self.audiencia(taller=True, mecanico=True, dueno=True)
        self.entrar(self.dueno)
        bloque = self.pieza()
        self.assertTrue(bloque["filas"])
        self.assertNotRegex(json.dumps(bloque["filas"], ensure_ascii=False), PAR_O_CODIGO)
        r = self.diagnostico()
        self.assertContains(r, "Qué debe medir el taller")
        self.assertNotContains(r, "Pares de apriete")
        self.assertEqual(r.context["datos_taller"]["pares"], [])
        self.assertContains(self.client.get(reverse("garaje:datos_taller_indice")), "Límites, fluidos y fallas")
        for slug, _ficha in fm.disponibles():
            r = self.client.get(reverse("garaje:datos_taller", args=[slug]))
            self.assertEqual(r.status_code, 200)
            principal = r.content.decode().split("Todas las fichas", 1)[1].split("<footer", 1)[0]
            self.assertNotRegex(principal, PAR_O_CODIGO, slug)
            self.assertNotIn("Códigos de falla (", principal, slug)

    def test_mecanico_activado_ve_pares(self):
        self.audiencia(taller=False, mecanico=True)
        self.entrar(self.mecanico)
        self.assertTrue([f for f in self.pieza()["filas"] if f[0].startswith("Par:")])
        self.assertContains(self.client.get(reverse("garaje:datos_taller", args=[NMAX])), "N·m")
        self.entrar(self.del_taller)
        self.assertIsNone(self.pieza())

    def test_el_json_con_sesion_no_se_guarda_en_caches_compartidas(self):
        self.entrar(self.del_taller)
        r = self.client.get(reverse("garaje:diagnostico_despiece", args=[self.despiece.pk]))
        self.assertEqual(r["Cache-Control"], "private, no-store")

    def test_el_enlace_del_panel_sigue_al_ajuste(self):
        self.entrar(self.del_taller)
        url = reverse("garaje:datos_taller_indice")
        self.assertContains(self.client.get(reverse("talleres:panel")), f'href="{url}"')
        self.audiencia(taller=False)
        self.assertNotContains(self.client.get(reverse("talleres:panel")), f'href="{url}"')


class RevisionEnConsolaTests(Base):
    LISTA = reverse("consola:inicio") + "?seccion=fichas"

    def detalle(self, slug=NMAX):
        return self.client.get(f"{self.LISTA}&ficha={slug}")

    def marcar(self, estado, nota="", huella=None, slug=NMAX):
        if huella is None:
            huella = self.detalle(slug).context["huella"]
        return self.client.post(reverse("consola:revisar_ficha", args=[slug]),
                                {"estado": estado, "nota": nota, "huella": huella}, headers={"X-Requested-With": "fetch"})

    def test_solo_la_administracion(self):
        url = reverse("consola:revisar_ficha", args=[NMAX])
        for u in (None, self.dueno, self.del_taller, self.del_equipo, self.mecanico):
            self.entrar(u)
            esperado = 403 if u else 302
            self.assertEqual(self.client.get(self.LISTA).status_code, esperado)
            self.assertEqual(self.detalle().status_code, esperado)
            self.assertEqual(self.client.post(url, {"estado": "verificada"}).status_code, esperado)
        self.assertFalse(RevisionFicha.objects.exists())

    def test_lista_y_detalle_con_los_interruptores_apagados(self):
        self.poner(datos_taller_activo=False, pares_taller_activo=False)
        self.entrar(self.admin)
        r = self.client.get(self.LISTA)
        self.assertContains(r, "Yamaha NMAX 155")
        self.assertEqual(len(r.context["filas"]), len(list(fm.CARPETA.glob("*.json"))))
        ficha = json.loads((fm.CARPETA / f"{NMAX}.json").read_text(encoding="utf-8"))
        r = self.detalle()
        for texto in (ficha["nota_aproximado"], ficha["fuentes"]["servicio"]["nombre"], ficha["diferencias"][0],
                      ficha["torques"][0]["union"], ficha["codigos"][0]["codigo"], ficha["revisiones"][0]["que"],
                      ficha["limites"][0]["pag"], "Página"):
            self.assertContains(r, texto)
        for tabla, clave in zip(r.context["tablas"], ("torques", "limites", "holguras", "fluidos", "fallas",
                                                      "codigos", "revisiones")):
            self.assertEqual(len(tabla["filas"]), len(ficha[clave]), clave)
        self.assertEqual(self.detalle("no_existe").status_code, 404)

    def test_marcar_guarda_quien_cuando_y_bitacora(self):
        self.entrar(self.admin)
        r = self.marcar("por_corregir")
        self.assertEqual(r.status_code, 400)          # falta decir qué corregir
        r = self.marcar("por_corregir", "El par de la culata no cuadra")
        self.assertTrue(r.json()["ok"], r.content)
        revision = RevisionFicha.objects.get()
        self.assertEqual((revision.estado, revision.nota, revision.revisado_por, revision.revisado_por_nombre),
                         ("por_corregir", "El par de la culata no cuadra", self.admin, "jefe"))
        self.assertIsNotNone(revision.revisado_en)
        self.assertEqual(Bitacora.objects.get().frase, "Marcó la ficha de taller de Yamaha NMAX 155 como «Por corregir»")
        self.assertContains(self.client.get(self.LISTA), "El par de la culata no cuadra")
        r = self.client.get(self.LISTA + "&estado=por_corregir")
        self.assertEqual([f["slug"] for f in r.context["filas"]], [NMAX])

    def test_si_la_ficha_cambia_vuelve_a_quedar_pendiente(self):
        carpeta = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, carpeta, ignore_errors=True)
        ruta = carpeta / f"{NMAX}.json"
        shutil.copy(fm.CARPETA / ruta.name, ruta)
        self.entrar(self.admin)
        with mock.patch.object(fm, "CARPETA", carpeta):
            huella = self.detalle().context["huella"]
            self.assertTrue(self.marcar("verificada").json()["ok"])
            self.assertEqual(self.detalle().context["f"]["estado"], "verificada")
            # Cambiar solo el formato del archivo no cuenta
            datos = json.loads(ruta.read_text(encoding="utf-8"))
            ruta.write_text(json.dumps(datos, ensure_ascii=False), encoding="utf-8")
            self.assertEqual(self.detalle().context["f"]["estado"], "verificada")
            datos["limites"][0]["limite"] = "9 mm"
            ruta.write_text(json.dumps(datos, ensure_ascii=False), encoding="utf-8")
            f = self.detalle().context["f"]
            self.assertEqual((f["estado"], f["cambio"]), ("sin_revisar", True))
            self.assertContains(self.client.get(self.LISTA), "Cambió desde que se revisó")
            # Una pantalla vieja no puede dar por buena la versión nueva
            self.assertEqual(self.marcar("verificada", huella=huella).status_code, 400)
            self.assertTrue(self.marcar("verificada").json()["ok"])
            self.assertEqual(self.detalle().context["f"]["estado"], "verificada")


class AjusteDeAudienciaTests(Base):
    def test_se_cambia_desde_configuracion(self):
        self.admin.is_superuser = True
        self.admin.save(update_fields=["is_superuser"])
        self.entrar(self.admin)
        r = self.client.get(reverse("consola:inicio") + "?seccion=configuracion")
        self.assertContains(r, "Quién ve los datos de taller")
        for clave in AUDIENCIAS:
            self.assertContains(r, reverse("consola:ajuste", args=[clave]))
        self.client.post(reverse("consola:ajuste", args=[DUENO]), {"valor": "1"})
        self.assertTrue(ajustes.ajuste(DUENO))
        self.assertTrue(fm.puede_ver_datos(self.dueno))
        self.assertFalse(fm.puede_ver_pares(self.dueno))
