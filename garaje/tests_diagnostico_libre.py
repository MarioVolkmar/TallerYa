"""«Describe la falla»: buscador local (fase 1), la descripción que llega al taller y el modelo restringido (fase 2)."""
import threading
import time
from unittest import mock
from urllib.parse import parse_qs, unquote, urlparse

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import TestCase, override_settings
from django.urls import reverse

from consola.ajustes import CACHE_CLAVE
from consola.models import Ajuste
from domicilio.models import MecanicoDomicilio
from talleres.models import Barrio, Servicio, Taller

from . import diagnostico as dx
from . import diagnostico_ia as ia
from . import diagnostico_libre as libre
from . import diagnostico_libre_casos as casos

User = get_user_model()
NAV = {"HTTP_USER_AGENT": "Mozilla/5.0 (Linux; Android 14) Chrome/130 Mobile"}

# (transmisión, refrigeración, texto, causas aceptables entre las 3 primeras)
CASOS_JERGA = [
    ("cadena", "aire", "la moto tironea cuando acelero en subida", {"admision_sucia"}),
    ("cadena", "aire", "se me ahoga en los semáforos y se apaga", {"minimo_inestable", "mezcla_rica"}),
    ("cadena", "aire", "en las mañanas se apaga en frío hasta que calienta", {"mezcla_frio"}),
    ("cadena", "aire", "chilla cuando freno adelante", {"frenos_chillan"}),
    ("cadena", "aire", "la manigueta del freno se va hasta el fondo, esponjosa", {"frenos_aire"}),
    ("cadena", "aire", "suena un tic tic en el motor que sube con las revoluciones", {"valvulas"}),
    ("cadena", "aire", "echa humo azul por el exhosto", {"quema_aceite"}),
    ("cadena", "aire", "le doy arranque y solo hace clic", {"bateria", "arranque_electrico"}),
    ("cadena", "aire", "se revoluciona pero no avanza, el clutch patina", {"clutch_patina"}),
    ("cadena", "aire", "se pinchó la llanta de atrás", {"llanta_baja"}),
    ("cvt", "aire", "tiembla al arrancar desde el semáforo", {"cvt_clutch"}),
    ("cvt", "liquido", "se recalienta y bota agua", {"recalienta_liquido", "fuga_refrigerante"}),
    ("cadena", "aire", "huele a gasolina debajo del tanque", {"fuga_gasolina"}),
]


def prender(clave, valor=True):
    Ajuste.objects.update_or_create(clave=clave, defaults={"valor": valor})
    cache.delete(CACHE_CLAVE)


def prender_ia(valor=True):
    prender("diagnostico_ia_activo", valor)


def sin_modelo_servidor(test, indice=None):
    """Sin el modelo real del servidor (privado/): las pruebas no dependen de que esté bajado."""
    for p in (mock.patch.dict(libre._semantica, {"cargada": True, "codificador": None}),
              mock.patch.dict(libre._indice, {"cargado": True, "datos": indice})):
        p.start()
        test.addCleanup(p.stop)


class BuscadorTests(TestCase):
    def setUp(self):
        sin_modelo_servidor(self)  # capa léxica: no depende del modelo bajado en privado/

    def test_cada_hoja_lleva_a_su_resultado(self):
        """Las causas solo salen del árbol: síntoma + respuestas de cada hoja dan exactamente esa causa."""
        for t in ("cadena", "cvt"):
            for r in ("", "aire", "liquido"):
                for h in libre.hojas(t, r):
                    self.assertEqual(dx.resultado(h["sintoma"], {**h["respuestas"], "t": t, "r": r}), h["clave"], h["id"])

    def test_jerga_colombiana(self):
        for t, r, texto, esperadas in CASOS_JERGA:
            claves = [c["clave"] for c in libre.buscar(texto, t, r)]
            self.assertTrue(esperadas & set(claves), f"{texto!r} → {claves}")
            self.assertLessEqual(len(claves), 3)
            self.assertEqual(len(claves), len(set(claves)))  # una tarjeta por causa

    def test_respeta_la_transmision(self):
        cvt = {k for k, s in dx.SINTOMAS.items() if s.get("solo") == {"t": "cvt"}}
        for texto in ("la correa chilla y tiembla al salir", "se quiere ir sola en minimo"):
            for c in libre.buscar(texto, "cadena", "aire"):
                self.assertNotIn(c["sintoma"], cvt)

    def test_texto_corto_o_sin_sentido_no_busca(self):
        self.assertEqual(libre.buscar("ruido", "cadena"), [])
        self.assertEqual(libre.buscar("hola buenas tardes", "cadena"), [])
        self.assertEqual(libre.buscar("", "cvt"), [])
        self.assertEqual(libre.buscar("no prende nada", ""), [])  # sin transmisión no hay árbol

    def test_rapido(self):
        libre.buscar("calentar el índice", "cadena", "aire")
        inicio = time.perf_counter()
        for _ in range(50):
            libre.buscar("tironea y se ahoga en los semáforos, huele a gasolina", "cadena", "aire")
        self.assertLess((time.perf_counter() - inicio) / 50, 0.05)  # meta < 200 ms; la capa léxica va en ~1-2 ms

    def test_limpiar(self):
        self.assertEqual(libre.limpiar("  <b>se   ahoga</b>\n en frío "), "se ahoga en frío")
        self.assertEqual(len(libre.limpiar("a" * 900)), libre.MAX_TEXTO)

    def test_seguridad(self):
        self.assertTrue(libre.es_de_seguridad(dx.RESULTADOS["frenos_chillan"]))
        self.assertTrue(libre.es_de_seguridad(dx.RESULTADOS["direccion"]))
        self.assertTrue(libre.es_de_seguridad(dx.RESULTADOS["biela"]))  # «No la ruedes»
        self.assertFalse(libre.es_de_seguridad(dx.RESULTADOS["bombillo"]))

    def test_capa_semantica_se_mezcla(self):
        """Con índice y codificador (falsos aquí), el puntaje semántico pesa en el orden."""
        import numpy as np
        hojas = libre.hojas("cadena", "aire")
        ids = {h["id"]: n for n, h in enumerate(hojas)}
        vectores = np.zeros((len(hojas), 2), dtype=np.float32)
        vectores[:, 1] = 1
        objetivo = next(n for n, h in enumerate(hojas) if h["clave"] == "frenos_chillan")
        vectores[objetivo] = [1, 0]
        falso = {"cargada": True, "codificador": lambda textos: np.array([[1.0, 0.0]]), "ids": ids, "vectores": vectores}
        with mock.patch.dict(libre._semantica, falso):
            claves = [c["clave"] for c in libre.buscar("suena feo al frenar", "cadena", "aire")]
        self.assertEqual(claves[0], "frenos_chillan")

    def test_set_de_descripciones(self):
        """Set de diagnostico_libre_casos.py (jerga real): metas del informe buscador-falla-v2 y cero causas irrelevantes."""
        res, filas = casos.medir(lambda x, t, r: [c["clave"] for c in libre.buscar(x, t, r)])
        fallas = [f"{f['texto']!r} → {f['claves']} (esperadas {f['esperadas']})" for f in filas if not f["p3"] or f["malas"]]
        self.assertGreaterEqual(res["top3"], 0.85 * res["con_falla"], fallas)
        self.assertGreaterEqual(res["top1"], 0.65 * res["con_falla"], fallas)
        self.assertEqual(res["irrelevantes"], 0, fallas)
        self.assertEqual(res["vacios_ok"], res["vacios"], fallas)

    def test_banco2_sin_semantica(self):
        """Banco 2 (jerga, errores de ortografía y síntomas combinados): el modo sin IA ni e5 debe acertar solo."""
        res, filas = casos.medir(lambda x, t, r: [c["clave"] for c in libre.buscar(x, t, r, semantico=False)],
                                 casos.CASOS_BANCO2)
        fallas = [f"{f['texto']!r} → {f['claves']} (esperadas {f['esperadas']})" for f in filas if not f["p1"]]
        self.assertGreaterEqual(res["top3"], 0.95 * res["con_falla"], fallas)
        self.assertGreaterEqual(res["top1"], 0.90 * res["con_falla"], fallas)
        self.assertLessEqual(res["irrelevantes"], 5, fallas)

    def test_errores_de_ortografia(self):
        self.assertIn("prende", libre.corregir_ortografia("no preende"))
        self.assertIn("ahoga", libre.corregir_ortografia("se aoga"))
        self.assertEqual(libre.corregir_ortografia("moto"), "moto")

    def test_cuesta_prender_en_frio_no_es_el_clutch(self):
        """El caso que reportó el usuario: primero la mezcla en frío y nada de la caja ni del clutch."""
        for t in ("cadena", "cvt"):
            claves = [c["clave"] for c in libre.buscar("la moto le cuesta prender cuando está fría", t)]
            self.assertEqual(claves[0], "mezcla_frio")
            self.assertFalse([c for c in claves if dx.RESULTADOS[c]["sistema"] == dx.RESULTADOS["clutch_ajuste"]["sistema"]])

    def test_la_semantica_solo_reordena(self):
        """e5 no mete causas que las palabras dejaron por fuera; sin palabras en común necesita coseno muy alto."""
        lista = libre.hojas("cadena", "aire")
        lex, dicho = libre.puntajes_lexicos("chilla al frenar", "cadena", "aire")
        sem = [1.0 if h["clave"] == "biela" else 0.5 for h in lista]
        claves = [c["clave"] for c in libre._elegir(lista, lex, dicho, sem, 3)]
        self.assertNotIn("biela", claves)
        cero = [0.0] * len(lista)
        self.assertEqual(libre._elegir(lista, cero, cero, [0.85] * len(lista), 3), [])
        alto = [libre.MIN_SEMANTICO if h["clave"] == "biela" else 0.8 for h in lista]
        self.assertEqual([c["clave"] for c in libre._elegir(lista, cero, cero, alto, 3)], ["biela"])

    def test_sinonimos_y_formas_coloquiales(self):
        self.assertEqual(libre.fichas("arrancar encender prender"), ["prend"] * 3)
        self.assertIn("humo negro", libre.expandir("tira humo negrito"))
        self.assertIn("se apaga en minimo", libre.expandir("se me muere en el semáforo"))

    def test_sin_modelo_queda_lexica(self):
        with override_settings(DIAGNOSTICO_MODELO_DIR="/no/existe"), \
                mock.patch.dict(libre._semantica, {"cargada": False, "codificador": None}):
            self.assertFalse(libre.semantica_disponible())
            self.assertTrue(libre.buscar("chilla cuando freno", "cadena", "aire"))


class VistaTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        barrio = Barrio.objects.get_or_create(nombre="Belén")[0]
        cls.taller = Taller.objects.create(nombre="Taller Uno", responsable="A", whatsapp="573001112233", direccion="X",
                                           barrio=barrio, activo=True)
        for nombre in ("Mantenimiento general", "Frenos"):
            cls.taller.servicios.add(Servicio.objects.get_or_create(nombre=nombre)[0])
        cls.mecanico = MecanicoDomicilio.objects.create(nombre="Don Pedro", whatsapp="573004445566",
                                                        estado=MecanicoDomicilio.Estado.APROBADO)
        cls.base = reverse("garaje:diagnostico")

    def setUp(self):
        sin_modelo_servidor(self)
        prender("diagnostico_semantico_activo")

    def test_cuadro_en_el_paso_del_sintoma(self):
        r = self.client.get(self.base + "?t=cadena", **NAV)
        self.assertContains(r, 'name="q"')
        self.assertContains(r, "Describe la falla")
        self.assertNotContains(r, "diag-libre-resultados")

    def test_busca_y_enlaza_al_arbol(self):
        r = self.client.get(self.base, {"t": "cadena", "q": "chilla cuando freno adelante"}, **NAV)
        self.assertContains(r, "Pastillas cristalizadas")
        self.assertContains(r, "Buscar taller")
        self.assertContains(r, "Es de seguridad")
        enlace = next(c["url"] for c in r.context["libre"] if c["clave"] == "frenos_chillan")
        r2 = self.client.get(enlace, **NAV)
        self.assertEqual(r2.context["clave"], "frenos_chillan")  # la ficha completa es la misma del árbol
        self.assertEqual(self.client.session["diag_descripcion"], "chilla cuando freno adelante")
        self.assertIn("via=libre.servidor_lexico.", enlace)
        self.assertNotContains(r, "data-diag-ia")  # fase 2 apagada por defecto

    def test_sin_resultados(self):
        r = self.client.get(self.base, {"t": "cvt", "q": "hola buenas tardes señor"}, **NAV)
        self.assertContains(r, "No encontramos una causa parecida")
        self.assertContains(r, 'href="#elige-sintoma"')

    def test_leyenda_lleva_a_la_lista_de_sintomas(self):
        r = self.client.get(self.base, {"t": "cadena", "q": "chilla cuando freno adelante"}, **NAV)
        self.assertContains(r, "¿No es esta?" if len(r.context["libre"]) == 1 else "¿No es ninguna de estas?")
        self.assertContains(r, "y te guiamos paso a paso")
        self.assertContains(r, 'href="#elige-sintoma"')
        self.assertContains(r, 'id="elige-sintoma"')

    def test_borrar_la_descripcion(self):
        self.client.get(self.base, {"t": "cadena", "q": "se ahoga en frío"}, **NAV)
        self.client.get(self.base, {"t": "cadena", "q": ""}, **NAV)
        self.assertNotIn("diag_descripcion", self.client.session)

    def test_la_descripcion_llega_al_mensaje(self):
        self.client.get(self.base, {"t": "cvt", "q": "huele a gasolina y gotea debajo"}, **NAV)
        url = reverse("garaje:diagnostico_enviar") + "?t=cvt&s=fuga&que=gasolina"
        r = self.client.get(url, **NAV)
        self.assertContains(r, "huele a gasolina y gotea debajo</textarea>")
        self.assertContains(r, "se comparte con quien elijas")
        nota = r.context["nota"]
        r = self.client.post(url, {"destino": f"t:{self.taller.pk}", "nota": nota}, **NAV)
        texto = unquote(parse_qs(urlparse(r["Location"]).query)["text"][0])
        self.assertIn("Nota del motero: huele a gasolina y gotea debajo", texto)

    def test_prellena_la_cita_del_taller(self):
        self.client.get(self.base, {"t": "cadena", "q": "chilla cuando freno"}, **NAV)
        r = self.client.get(self.taller.get_absolute_url(), **NAV)
        self.assertEqual(r.context["cita_form"]["detalle"].value(), "chilla cuando freno")
        self.assertContains(r, "lo verá el taller")


class CuatroEstadosTests(TestCase):
    """Buscador semántico × IA: los dos interruptores son independientes y apagados por defecto."""
    @classmethod
    def setUpTestData(cls):
        cls.usuario = User.objects.create_user("estados", password="x")
        cls.url = reverse("garaje:diagnostico")

    def setUp(self):
        cache.clear()
        sin_modelo_servidor(self)
        self.client.force_login(self.usuario)

    def pagina(self):
        return self.client.get(self.url, {"t": "cadena", "q": "chilla cuando freno adelante"}, **NAV)

    def test_los_dos_apagados_queda_el_arbol(self):
        r = self.pagina()
        self.assertNotContains(r, "Describe la falla")
        self.assertContains(r, "diag-sintoma")  # los síntomas del árbol guiado
        self.assertNotIn("diag_descripcion", self.client.session)
        self.assertEqual(self.client.get(self.url, {"t": "cadena", "q": "chilla", "parte": "libre"}).content, b"")

    def test_solo_semantico(self):
        prender("diagnostico_semantico_activo")
        r = self.pagina()
        self.assertContains(r, "data-semantico=")
        self.assertContains(r, "Pastillas cristalizadas")
        self.assertNotContains(r, "data-diag-ia")

    def test_solo_ia(self):
        prender_ia()
        r = self.pagina()
        self.assertContains(r, "Describe la falla")
        self.assertNotContains(r, "data-semantico=")  # sin worker ni modelo en el navegador
        self.assertContains(r, "data-diag-ia")
        self.assertEqual(r.context["libre_camino"], "servidor_lexico")

    def test_los_dos_prendidos(self):
        prender("diagnostico_semantico_activo")
        prender_ia()
        r = self.pagina()
        self.assertContains(r, "data-semantico=")
        self.assertContains(r, "data-diag-ia")

    def test_fragmento_sin_recargar(self):
        prender("diagnostico_semantico_activo")
        r = self.client.get(self.url, {"t": "cadena", "q": "chilla cuando freno", "parte": "libre"})
        self.assertContains(r, "diag-libre-resultados")
        self.assertNotContains(r, "<html")


def _qv(valores):
    import base64
    import numpy as np
    return base64.urlsafe_b64encode(np.array(valores, dtype=np.int8).tobytes()).decode().rstrip("=")


class CaminosYMetricasTests(TestCase):
    def setUp(self):
        import numpy as np
        prender("diagnostico_semantico_activo")
        hojas = libre.hojas("cadena", "aire")
        vectores = np.zeros((len(hojas), 4), dtype=np.float32)
        vectores[:, 1] = 1
        vectores[next(n for n, h in enumerate(hojas) if h["clave"] == "bombillo")] = [1, 0, 0, 0]
        sin_modelo_servidor(self, {"vectores": vectores, "ids": {h["id"]: n for n, h in enumerate(hojas)}})
        self.url = reverse("garaje:diagnostico")

    def test_vector_del_navegador(self):
        v = libre.vector_de_navegador(_qv([127, 0, 0, 0]))
        self.assertAlmostEqual(float(v[0]), 1.0)
        self.assertIsNone(libre.vector_de_navegador(_qv([1, 2])))  # otra dimensión
        self.assertIsNone(libre.vector_de_navegador("%%%"))
        lista, camino = libre.buscar_con_camino("no prende el stop trasero", "cadena", "aire", vector=v)
        self.assertEqual((camino, lista[0]["clave"]), ("navegador", "bombillo"))
        _, camino = libre.buscar_con_camino("no prende el stop trasero", "cadena", "aire", semantico=False, vector=v)
        self.assertEqual(camino, "servidor_lexico")

    @override_settings(METRICAS_ACTIVAS=True)
    def test_registra_camino_y_clics(self):
        from datetime import date

        from metricas.models import Evento
        from metricas.panel import describe_falla
        r = self.client.get(self.url, {"t": "cadena", "q": "no prende el stop trasero", "qv": _qv([127, 0, 0, 0])}, **NAV)
        self.assertEqual(r.context["libre_camino"], "navegador")
        self.assertEqual(Evento.objects.get(nombre="diag_libre_busqueda").datos["camino"], "navegador")
        c = r.context["libre"][0]
        self.client.get(c["url"], **NAV)
        self.client.get(c["enviar_url"], **NAV)
        clics = Evento.objects.filter(nombre="diag_libre_clic")
        self.assertEqual(sorted(e.datos["destino"] for e in clics), ["ficha", "taller"])
        self.assertTrue(all(e.datos["camino"] == "navegador" for e in clics))
        fila = describe_falla(date(2000, 1, 1))["filas"][0]
        self.assertEqual((fila["busquedas"], fila["ficha"], fila["taller"]), (1, 1, 1))

    def test_via_no_pasa_al_foro(self):
        self.client.get(self.url, {"t": "cadena", "s": "electrico", "que": "bombillo", "via": "libre.navegador.1"}, **NAV)
        for d in self.client.session.get("diagnosticos", []):
            self.assertNotIn("via", d["consulta"])


class FaseDosTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.usuario = User.objects.create_user("motero", password="x")

    def setUp(self):
        cache.clear()
        sin_modelo_servidor(self)
        self.candidatos = libre.buscar("chilla cuando freno y la manigueta se hunde", "cadena", "aire")
        self.ids = [c["clave"] for c in self.candidatos]

    def test_apagado_por_defecto(self):
        self.assertFalse(ia.activo())
        self.assertIsNone(ia.explicar("x y", self.candidatos, self.usuario, llamar=lambda *a: 1 / 0))

    def test_esquema_solo_admite_los_candidatos(self):
        e = ia.esquema(self.ids)
        self.assertEqual(e["properties"]["elegido"]["enum"], self.ids)
        self.assertIn("elegido", e["required"])

    def test_valida_identificador_y_tope(self):
        self.assertIsNone(ia.validar({"elegido": "inventado", "explicacion": "algo"}, self.candidatos))
        self.assertIsNone(ia.validar("texto suelto", self.candidatos))
        bombillo = [c for c in libre.buscar("no prende el stop", "cadena", "aire") if c["clave"] == "bombillo"]
        largo = ia.validar({"elegido": "bombillo", "explicacion": "palabra " * 400}, bombillo)
        self.assertLessEqual(len(largo["explicacion"].split()), ia.MAX_PALABRAS)

    def test_seguridad_siempre_termina_en_taller(self):
        salida = ia.validar({"elegido": self.ids[0], "explicacion": "Puedes seguir así sin problema. " * 60}, self.candidatos)
        self.assertTrue(salida["seguridad"])
        self.assertTrue(salida["explicacion"].endswith(ia.CIERRE_SEGURIDAD))
        self.assertLessEqual(len(salida["explicacion"].split()), ia.MAX_PALABRAS)

    def test_explica_con_cache_y_tope_diario(self):
        prender_ia()
        llamadas = []

        def falso(texto, candidatos, segundos):
            llamadas.append(segundos)
            return {"elegido": candidatos[0]["clave"], "explicacion": "Se parece porque chilla al frenar."}
        s = ia.explicar("chilla al frenar", self.candidatos, self.usuario, llamar=falso)
        self.assertEqual(s["clave"], self.ids[0])
        ia.explicar("chilla al frenar", self.candidatos, self.usuario, llamar=falso)
        self.assertEqual(len(llamadas), 1)  # la segunda sale de la caché
        with override_settings(DIAGNOSTICO_IA_TOPE_DIA=1):
            self.assertIsNone(ia.explicar("otra cosa distinta", self.candidatos, self.usuario, llamar=falso))
        self.assertEqual(len(llamadas), 1)

    def test_falla_o_tarda_responde_fase_uno(self):
        prender_ia()

        def caido(*a):
            raise TimeoutError("lento")
        self.assertIsNone(ia.explicar("chilla al frenar", self.candidatos, self.usuario, llamar=caido))

    def test_una_a_la_vez_en_cola(self):
        prender_ia()
        ia._turnos["local"].acquire()  # otra consulta ocupando el modelo
        try:
            with override_settings(DIAGNOSTICO_IA_SEGUNDOS=0.3):
                inicio = time.monotonic()
                self.assertIsNone(ia.explicar("chilla al frenar", self.candidatos, self.usuario,
                                              llamar=lambda *a: {"elegido": self.ids[0], "explicacion": "x"}))
                self.assertLess(time.monotonic() - inicio, 1.5)
        finally:
            ia._turnos["local"].release()

    def test_anonimo_no_usa_ia(self):
        prender_ia()
        self.assertFalse(ia.disponible(mock.Mock(is_authenticated=False)))

    def test_ids_solo_del_arbol(self):
        c = libre.candidatos_por_claves(["frenos_aire", "inventado", "cvt_correa"], "cadena")
        self.assertEqual([x["clave"] for x in c], ["frenos_aire"])  # cvt_correa no existe en una de cambios

    def test_endpoint(self):
        url = reverse("garaje:diagnostico_explicar")
        datos = {"q": "chilla cuando freno y la manigueta se hunde", "t": "cadena"}
        self.client.force_login(self.usuario)
        self.assertEqual(self.client.post(url, datos).status_code, 404)  # apagado
        prender_ia()
        respuesta = {"elegido": self.ids[0], "explicacion": "Se parece por el chillido."}
        with mock.patch.object(ia, "_llamar_ollama", return_value=respuesta):
            r = self.client.post(url, datos)
        self.assertContains(r, "Se parece por el chillido.")
        self.assertContains(r, ia.CIERRE_SEGURIDAD)
        self.assertContains(r, "Puede equivocarse")
        cache.clear()
        prender_ia()
        with mock.patch.object(ia, "_llamar_ollama", side_effect=ConnectionError):
            self.assertEqual(self.client.post(url, datos).status_code, 204)
        self.client.logout()
        self.assertEqual(self.client.post(url, datos).status_code, 404)

    def test_pagina_pide_la_explicacion_si_esta_prendida(self):
        prender_ia()
        self.client.force_login(self.usuario)
        r = self.client.get(reverse("garaje:diagnostico"), {"t": "cadena", "q": "chilla cuando freno"}, **NAV)
        self.assertContains(r, "data-diag-ia")


def _respuesta_nube(contenido):
    r = mock.Mock()
    r.json.return_value = {"choices": [{"message": {"content": contenido}}]}
    return r


@override_settings(OLLAMA_API_KEY="llave-de-prueba", METRICAS_ACTIVAS=True)
class NubeTests(TestCase):
    """IA en la nube con la API simulada: nunca se llama a la red."""
    @classmethod
    def setUpTestData(cls):
        cls.usuario = User.objects.create_user("nube", password="x")

    def setUp(self):
        cache.clear()
        sin_modelo_servidor(self)
        self.texto = "chilla cuando freno y la manigueta se hunde"
        self.candidatos = libre.buscar(self.texto, "cadena", "aire")
        self.id = self.candidatos[0]["clave"]
        self.buena = '```json\n{"elegido": "%s", "explicacion": "Se parece por el chillido."}\n```' % self.id
        p = mock.patch("requests.post", return_value=_respuesta_nube(self.buena))
        self.post = p.start()
        self.addCleanup(p.stop)

    def test_apagada_no_llama(self):
        self.assertIsNone(ia.motor())
        self.assertIsNone(ia.explicar(self.texto, self.candidatos, self.usuario))
        self.post.assert_not_called()

    def test_peticion_y_respuesta(self):
        prender("diagnostico_nube_activo")
        texto = self.texto + " placa ABC12D tel 300 123 4567 yo@correo.com"
        s = ia.explicar(texto, self.candidatos, self.usuario)
        self.assertEqual((s["motor"], s["clave"]), ("nube", self.id))
        self.assertTrue(s["explicacion"].endswith(ia.CIERRE_SEGURIDAD))
        args, kw = self.post.call_args
        self.assertEqual(args[0], "https://ollama.com/v1/chat/completions")
        self.assertEqual(kw["headers"]["Authorization"], "Bearer llave-de-prueba")
        enviado = kw["json"]["messages"][0]["content"]
        for dato in ("ABC12D", "300 123", "yo@correo.com"):
            self.assertNotIn(dato, enviado)
        ia.explicar(texto, self.candidatos, self.usuario)
        self.assertEqual(self.post.call_count, 1)  # caché

    def test_sin_llave_o_con_fallas_queda_la_fase_uno(self):
        prender("diagnostico_nube_activo")
        with override_settings(OLLAMA_API_KEY=""):
            self.assertIsNone(ia.motor())
            self.assertIsNone(ia.explicar(self.texto, self.candidatos, self.usuario))
            prender_ia()
            self.assertEqual(ia.motor(), "local")  # sin llave la nube no cuenta
            prender_ia(False)
        self.post.assert_not_called()
        for n, mala in enumerate(("sin json", '{"elegido": "inventado", "explicacion": "x"}', "{roto")):
            self.post.return_value = _respuesta_nube(mala)
            self.assertIsNone(ia.explicar(f"{self.texto} {n}", self.candidatos, self.usuario))
        self.post.side_effect = ConnectionError
        self.assertIsNone(ia.explicar(self.texto + " otra", self.candidatos, self.usuario))

    def test_topes_de_usuario_y_del_sitio(self):
        for tope in ("DIAGNOSTICO_NUBE_TOPE_DIA", "DIAGNOSTICO_NUBE_TOPE_SITIO"):
            cache.clear()
            prender("diagnostico_nube_activo")
            self.post.reset_mock()
            with override_settings(**{tope: 1}):
                self.assertTrue(ia.explicar(self.texto, self.candidatos, self.usuario))
                self.assertIsNone(ia.explicar(self.texto + " otra", self.candidatos, self.usuario))
            self.assertEqual(self.post.call_count, 1)

    def test_pagina_aviso_y_metricas_por_camino(self):
        from datetime import date

        from metricas.panel import describe_falla
        prender("diagnostico_nube_activo")
        self.client.force_login(self.usuario)
        url = reverse("garaje:diagnostico")
        r = self.client.get(url, {"t": "cadena", "q": self.texto}, **NAV)
        self.assertContains(r, "proveedor externo de IA")
        self.assertContains(r, "data-diag-ia")
        tarjeta = r.context["libre"][0]
        r2 = self.client.post(reverse("garaje:diagnostico_explicar"), {"q": self.texto, "t": "cadena"}, **NAV)
        self.assertContains(r2, "IA de un proveedor externo")
        self.client.get(tarjeta["url"], **NAV)
        self.client.get(tarjeta["enviar_url"].split("&via=")[0], **NAV)  # el botón de la ficha no lleva via
        self.client.get(url, {"t": "cadena", "s": "electrico", "que": "una"}, **NAV)
        filas = {f["camino"]: f for f in describe_falla(date(2000, 1, 1))["filas"]}
        self.assertEqual((filas["IA en la nube"]["busquedas"], filas["IA en la nube"]["ficha"]), (1, 1))
        self.assertEqual((filas["Árbol guiado"]["busquedas"], filas["Árbol guiado"]["taller"]), (1, 0))

    def test_politica_de_datos(self):
        self.assertContains(self.client.get(reverse("talleres:legal", args=["privacidad"])), "proveedor externo")
