"""Serie 2 de videos verticales de TallerYa: dinámicos (cortes cada 2-3 s, cámara con zoom y paneo, toques visibles).

    venv/Scripts/python.exe herramientas/video_demo/serie2.py                 # los 4: captura + montaje
    venv/Scripts/python.exe herramientas/video_demo/serie2.py --video 2,4
    venv/Scripts/python.exe herramientas/video_demo/serie2.py --montar        # solo montar con lo ya capturado

Captura el sitio LOCAL cuadro a cuadro (430x764 a escala 3) con las cuentas @prueba.com y monta con Pillow + ffmpeg.
Voz: edge-tts es-CO-SalomeNeural (solo se envía el texto del guion). Música y efectos: síntesis propia.
Salida: informes_noche/video-demo/serie2/ (máx. 7 MB cada uno). Guion: informes_noche/video-demo/serie2.md
"""
import argparse, asyncio, io, json, math, pickle, random, re, subprocess, sys, wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import grabar as g  # clave(), chromium(), ffmpeg(), iniciar_sesion()

SALIDA = g.SALIDA / "serie2"
TRABAJO = g.CLIPS_BASE / "serie2"
FPS, W, H = 30, 1080, 1920
CW, CH, ESC = 430, 764, 3
SW, SH = CW * ESC, CH * ESC
BEAT = 0.5                      # 120 bpm
NARANJA, CREMA, OSCURO = (242, 97, 29), (237, 227, 204), (17, 21, 23)
MOTO, SLUG = g.MOTO_PK, g.SLUG

# Solo cambia lo que se ve en la grabación (no toca la base ni el código): nombres de prueba y flotantes que estorban.
INIT_JS = r"""
(() => {
  const R = [[/Usuario de prueba( de Prueba)?/g,'Andrés Mejía'],[/USUARIO DE PRUEBA/g,'ANDRÉS MEJÍA'],
    [/Mecánico de prueba/g,'Jhon Fredy'],[/MOTO 59/g,'MI AEROX'],[/Moto 59/g,'Mi Aerox'],
    [/Prueba del ciclo a domicilio/g,'Revisión antes de un viaje']];
  const cambiar = n => { if (n.nodeType === 3) { let t = n.nodeValue; for (const [a,b] of R) t = t.replace(a,b); if (t !== n.nodeValue) n.nodeValue = t; return; }
    if (n.nodeType !== 1) return; if ((n.tagName==='INPUT') && n.value) { let t=n.value; for (const [a,b] of R) t=t.replace(a,b); if (t!==n.value) n.value=t; }
    n.childNodes.forEach(cambiar); };
  const ocultar = () => {
    document.querySelectorAll('body *').forEach(e => { const t = (e.textContent||'').trim();
      if (t.startsWith('¿Te ayudo?') && t.length < 40) { let x = e; while (x.parentElement && x.parentElement !== document.body && getComputedStyle(x).position !== 'fixed') x = x.parentElement;
        if (getComputedStyle(x).position === 'fixed') x.style.setProperty('display','none','important'); }
      if (t === 'Ahora no') { let x = e; for (let i=0;i<4 && x.parentElement;i++){ x = x.parentElement; if (/Act[ií]va/.test(x.textContent)) { x.style.display='none'; break; } } } });
  };
  document.addEventListener('DOMContentLoaded', () => {
    const s = document.createElement('style');
    s.textContent = 'html{scroll-behavior:auto!important}::-webkit-scrollbar{display:none}';
    document.head.appendChild(s); cambiar(document.body); ocultar();
    new MutationObserver(m => m.forEach(x => { x.addedNodes.forEach(cambiar); if (x.type==='characterData') cambiar(x.target); }))
      .observe(document.body, {childList:true, subtree:true, characterData:true});
    setTimeout(ocultar, 300); setTimeout(ocultar, 1200);
  });
})();
"""


# ───────────────────────── captura ─────────────────────────
class Rec:
    """Graba planos: cada cuadro = (imagen jpg, cámara objetivo, dedo). El montaje anima entre ellos."""
    def __init__(self, pw, carpeta, estados):
        self.dir = carpeta
        self.b = pw.chromium.launch(executable_path=g.chromium(), args=["--use-angle=d3d11", "--enable-gpu", "--ignore-gpu-blocklist"])
        self.estados, self.ctxs, self.pg = estados, {}, None
        self.n = 0
        self.cuadros, self.cam, self.dedo = [], (SW / 2, SH / 2, 1.0), None
        self.dedo_pos = (SW * .75, SH * .85)
        self.ultima = None

    def como(self, usuario=None):
        if usuario not in self.ctxs:
            kw = dict(viewport={"width": CW, "height": CH}, device_scale_factor=ESC, is_mobile=True, has_touch=False,
                      locale="es-CO", timezone_id="America/Bogota", reduced_motion="reduce")
            if usuario:
                kw["storage_state"] = self.estados[usuario]
            c = self.b.new_context(**kw)
            c.add_init_script(INIT_JS)
            self.ctxs[usuario] = c.new_page()
        self.pg = self.ctxs[usuario]

    def ir(self, ruta, usuario="=", espera=.9):
        if usuario != "=":
            self.como(usuario)
        self.pg.goto(g.BASE + ruta)
        self.pg.wait_for_load_state("networkidle")
        self.pg.wait_for_timeout(int(espera * 1000))
        self.ultima = None

    def foto(self):
        self.n += 1
        f = self.dir / f"{self.n:05d}.jpg"
        self.pg.screenshot(path=str(f), type="jpeg", quality=90)
        self.ultima = f.name
        return f.name

    def cuadro(self, n=1, nueva=True):
        img = self.foto() if (nueva or not self.ultima) else self.ultima
        for _ in range(n):
            self.cuadros.append((img, self.cam, self.dedo))

    def quieto(self, seg=1.0, cada=0):
        """cada>0: refresca la foto cada tantos cuadros (para 3D u otras cosas que se mueven)."""
        total = int(seg * FPS)
        if cada:
            for i in range(0, total, cada):
                self.pg.wait_for_timeout(40)
                self.cuadro(cada)
        else:
            self.cuadro(total)

    def caja(self, loc):
        b = loc.bounding_box()
        return (b["x"] * ESC, b["y"] * ESC, b["width"] * ESC, b["height"] * ESC)

    def foco(self, loc=None, z=1.25, dy=0):
        if loc is None:
            self.cam = (SW / 2, SH / 2, z)
            return
        x, y, w, h = self.caja(self.loc(loc))
        self.cam = (x + w / 2, y + h / 2 + dy * ESC, z)

    def loc(self, l):
        return (self.pg.locator(l) if isinstance(l, str) else l).first

    def poner(self, loc, arriba=170):
        """Salta (sin animar) hasta dejar el elemento a `arriba` px CSS del borde."""
        e = self.loc(loc)
        e.wait_for(state="attached")
        e.evaluate("(e, a) => scrollTo({top: Math.max(0, e.getBoundingClientRect().top + scrollY - a), behavior: 'instant'})", arriba)
        self.pg.wait_for_timeout(350)
        self.ultima = None

    def scroll(self, loc_o_px, seg=1.2, arriba=170):
        """Scroll real, cuadro a cuadro. Recibe píxeles (relativos) o un elemento."""
        a = self.pg.evaluate("scrollY")
        if isinstance(loc_o_px, (int, float)):
            fin = a + loc_o_px
        else:
            fin = self.loc(loc_o_px).evaluate("(e, a) => e.getBoundingClientRect().top + scrollY - a", arriba)
        fin = max(0, min(fin, self.pg.evaluate("document.documentElement.scrollHeight - innerHeight")))
        n = max(2, int(seg * FPS))
        for i in range(1, n + 1):
            k = i / n
            e = 4 * k ** 3 if k < .5 else 1 - (-2 * k + 2) ** 3 / 2
            self.pg.evaluate("y => scrollTo({top: y, behavior: 'instant'})", a + (fin - a) * e)
            self.cuadro()

    def mover_dedo(self, destino, n=9):
        ox, oy = self.dedo_pos
        img = self.ultima or self.foto()
        for i in range(1, n + 1):
            k = 1 - (1 - i / n) ** 3
            self.dedo = (ox + (destino[0] - ox) * k, oy + (destino[1] - oy) * k, 0)
            self.cuadros.append((img, self.cam, self.dedo))
        self.dedo_pos = destino

    def tocar(self, loc, despues=.5, clic=True):
        e = self.loc(loc)
        e.wait_for(state="visible", timeout=8000)
        e.scroll_into_view_if_needed()
        x, y, w, h = self.caja(e)
        p = (x + w / 2, y + h / 2)
        self.mover_dedo(p)
        img = self.ultima
        for i in range(1, 6):
            self.cuadros.append((img, self.cam, (p[0], p[1], i)))
        if clic:
            e.click()
            self.pg.wait_for_timeout(450)
            try:
                self.pg.wait_for_load_state("networkidle", timeout=5000)
            except Exception:
                pass
        img = self.foto()
        for i in range(6, 15):
            self.cuadros.append((img, self.cam, (p[0], p[1], i)))
        self.dedo = None
        if despues:
            self.quieto(despues)

    def escribir(self, loc, texto, paso=2):
        e = self.loc(loc)
        self.tocar(e, 0)
        e.fill("")
        for i in range(0, len(texto), paso):
            e.press_sequentially(texto[i:i + paso])
            self.cuadro(2)

    def cerrar(self):
        self.b.close()


def P(voz, titular, accion=None, tr="zoom", z=1.0, carta=None, minimo=2.0, fondo=None):
    return dict(voz=voz, titular=titular, accion=accion, tr=tr, z=z, carta=carta, minimo=minimo, fondo=fondo)


def seq(*pasos):
    def f(r):
        for p in pasos:
            p(r)
    return f


def A(metodo, *a, **k):
    return lambda r: getattr(r, metodo)(*a, **k)


def txt(t, sel="button, a, summary, label"):
    return lambda r: r.pg.locator(sel).filter(has_text=re.compile(t, re.I)).locator("visible=true").first


def toca(t, sel="button, a, summary, label", **k):
    return lambda r: r.tocar(txt(t, sel)(r), **k)


def mira(sel, arriba=170):
    return A("poner", sel, arriba)


def titulo_h(t):
    return lambda r: r.pg.locator("h1,h2,h3,summary").filter(has_text=re.compile(t, re.I)).first


def a_titulo(t, seg=1.1, arriba=110):
    return lambda r: r.scroll(titulo_h(t)(r), seg, arriba)


def en_titulo(t, arriba=110):
    return lambda r: r.poner(titulo_h(t)(r), arriba)


def toque_visible(sel, **k):
    return lambda r: r.tocar(r.pg.locator(sel).locator("visible=true").first, **k)


def foco_txt(t, z=1.3, sel="button, a, h1, h2, h3, p, span"):
    return lambda r: r.foco(txt(t, sel)(r), z)


# ───────────────────────── guiones ─────────────────────────
def video_moteros():
    m = g.MOTERO
    return [
        P("¿Tu moto, al día?", "¿TU MOTO *AL DÍA?*", carta="gancho", fondo=seq(A("ir", "/garaje/", m), A("quieto", .1)), minimo=2.0, tr="flash"),
        P("En tu garaje ves todas tus motos.", "TU *GARAJE*",
          seq(A("ir", "/garaje/", m), A("quieto", .3), A("scroll", 330, 1.3)), "zoom"),
        P("Cada una avisa qué le falta.", "QUÉ LE *FALTA*",
          seq(mira("text=Mi Aerox", 260), A("foco", "text=Mi Aerox", 1.35), A("quieto", .6), A("tocar", "text=Mi Aerox", despues=.3)), "latigo"),
        P("Mira tu moto en tres de.", "TU MOTO EN *3D*",
          seq(A("ir", f"/garaje/{MOTO}/", m, 4.5), mira("canvas", 150), A("foco", "canvas", 1.2), ver_moto_3d), "zoom"),
        P("El plan te dice qué toca ya.", "PLAN DE *MANTENIMIENTO*",
          seq(A("foco", None, 1.0), en_titulo("agenda de mantenimiento", 320), a_titulo("agenda de mantenimiento", 1.0, 90),
              A("scroll", 260, 1.0)), "subir"),
        P("Y cuánto falta para el aceite.", "SIN *SORPRESAS*",
          seq(mira("text=Aceite de motor", 330), A("foco", None, 1.12), A("quieto", 1.6)), "latigo"),
        P("Todo queda en la hoja de vida.", "*HOJA* DE VIDA",
          seq(A("ir", f"/garaje/{MOTO}/hoja-de-vida/", m), A("quieto", .3), en_titulo("^servicios$", 420), a_titulo("^servicios$", 1.1)), "zoom"),
        P("Con servicios verificados por el taller.", "*VERIFICADO*",
          seq(toca("^verificados", "button", despues=.3), A("scroll", 230, 1.0)), "latigo"),
        P("¿Necesitas taller? Búscalo por barrio.", "BUSCA *TALLER*",
          seq(A("ir", "/talleres/", m), A("escribir", "input[type=search], input[name=q]", "frenos"), toca("^buscar$", "button")), "flash"),
        P("Compara reseñas y precios.", "RESEÑAS *REALES*",
          seq(A("scroll", 420, 1.2), A("scroll", 260, .9)), "subir"),
        P("Y pide tu cita en un toque.", "PIDE TU *CITA*",
          seq(A("ir", f"/taller/{SLUG}/", m), A("foco", "button[data-abrir=dialogo-cita]", 1.3),
              toque_visible("button[data-abrir=dialogo-cita]", despues=.1), A("foco", None, 1.0), A("quieto", 1.0)), "zoom"),
        P("Los trámites también: pide tu SOAT.", "*SOAT* SIN FILAS",
          seq(A("foco", None, 1.0), A("ir", "/soat/", m), A("quieto", .4), A("scroll", 380, 1.2)), "latigo"),
        P("Gratis, en tallerya punto co.", "", carta="cierre:Gratis para moteros", minimo=3.0, tr="flash"),
    ]


def video_talleres():
    t = g.TALLER
    return [
        P("¿Tu taller todavía en cuaderno?", "¿TODAVÍA EN *CUADERNO?*", carta="gancho", fondo=seq(A("ir", "/mi-negocio/", t), A("quieto", .1)), tr="flash"),
        P("Abre Mi día y ves todo.", "*MI DÍA*",
          seq(A("ir", "/mi-negocio/", t), A("quieto", .5), A("foco", ".md-semana", 1.2), A("quieto", .9)), "zoom"),
        P("Tu agenda, hora por hora.", "TU *AGENDA*",
          seq(A("foco", None, 1.05), A("scroll", 420, 1.5)), "subir"),
        P("¿Te llamaron? Anota la cita.", "ANOTA LA *CITA*",
          seq(A("ir", "/mi-negocio/", t), toque_visible("[data-md-abrir=md-dialogo-cita]", despues=.2),
              A("escribir", "#md-dialogo-cita input[name=nombre]", "Laura Gómez"),
              A("escribir", "#md-dialogo-cita input[name=moto]", "Honda CB 125F")), "latigo"),
        P("Los pedidos en línea llegan solos.", "*CITAS* EN LÍNEA",
          seq(A("ir", "/mi-taller/citas/?estado=abiertas", t), A("quieto", .4), A("scroll", 200, .9)), "zoom"),
        P("Confirmas con un solo toque.", "UN *TOQUE*",
          seq(mira("button[name=estado][value=confirmada]", 380), A("foco", "button[name=estado][value=confirmada]", 1.35),
              toque_visible("button[name=estado][value=confirmada]", despues=.8)), "latigo"),
        P("Ves cada moto dentro del taller.", "MOTOS EN EL *TALLER*",
          seq(A("foco", None, 1.0), A("ir", "/mi-negocio/", t), en_titulo("motos en el taller", 330), a_titulo("motos en el taller", 1.1, 80),
              A("scroll", 220, .8)), "subir"),
        P("Marcas lista y el dueño se entera.", "*LISTA* Y AVISADO",
          seq(mira("details.md-nota-lista summary", 330), A("foco", "details.md-nota-lista summary", 1.3),
              toque_visible("details.md-nota-lista summary", despues=.2),
              lambda r: r.escribir("details.md-nota-lista[open] input[name=nota]", "Quedó como nueva", 2),
              toque_visible("details.md-nota-lista[open] button", despues=.5)), "latigo"),
        P("Y te recuerda a quién llamar.", "*RECORDATORIOS*",
          seq(A("foco", None, 1.0), A("ir", "/mi-negocio/", t), en_titulo("recordatorios", 400), a_titulo("recordatorios", 1.0, 80)), "zoom"),
        P("Un toque, y tu cliente vuelve.", "QUE *VUELVAN*",
          seq(A("scroll", 190, .7), A("foco", ".md-cliente", 1.25), A("quieto", 1.4)), "latigo"),
        P("Registrar tu taller es gratis.", "REGISTRO *GRATIS*",
          seq(A("foco", None, 1.0), A("ir", "/unete/", None), A("escribir", "input[name=nombre]", "Taller Los Pinos"),
              A("escribir", "input[name=responsable]", "Carlos Ruiz")), "flash"),
        P("Marcas tus servicios y envías.", "EN *MINUTOS*",
          seq(mira("label:has(input[name=servicios])", 230), toque_visible("label:has(input[name=servicios]) >> nth=0", despues=0),
              lambda r: r.tocar(r.pg.locator("label:has(input[name=servicios])").nth(1), 0),
              a_titulo_boton("enviar mi taller")), "subir"),
        P("Súmate en tallerya punto co.", "", carta="cierre:Registra tu taller gratis", minimo=3.0, tr="flash"),
    ]


def a_reparacion(r):
    """Una moto recién recibida pasa primero a «En reparación»; solo entonces aparece «Marcar lista»."""
    if not r.pg.locator("details.md-nota-lista").count():
        b = r.pg.locator(".md-trabajo button").filter(has_text=re.compile("empezar reparaci", re.I)).first
        r.poner(b, 360)
        r.foco(b, 1.25)
        r.tocar(b, .3)


def ver_moto_3d(r):
    """Toca «Moto» en el visor y la gira con el dedo, cuadro a cuadro."""
    r.quieto(.3)
    r.tocar(r.pg.locator("button, label").filter(has_text=re.compile(r"^\s*moto\s*$", re.I)).locator("visible=true").first, 0)
    r.pg.wait_for_timeout(3500)
    x, y, w, h = r.caja(r.loc("canvas"))
    x0, y0 = x + w * .8, y + h * .6
    r.pg.mouse.move(x0 / ESC, y0 / ESC)
    r.pg.mouse.down()
    n = 45
    for i in range(1, n + 1):
        px = x0 - w * .6 * i / n
        r.pg.mouse.move(px / ESC, y0 / ESC)
        r.pg.wait_for_timeout(30)
        r.dedo = (px, y0, 0)
        r.cuadro()
    r.pg.mouse.up()
    r.dedo, r.dedo_pos = None, (px, y0)


def a_titulo_boton(t):
    return lambda r: (r.scroll(txt(t, "button")(r), .9, 480), r.foco(txt(t, "button")(r), 1.25), r.quieto(.8))


def video_domicilio():
    d = g.MECANICO
    dlg = "#md-dialogo-cita"
    return [
        P("¿Eres mecánico a domicilio?", "¿MECÁNICO A *DOMICILIO?*", carta="gancho",
          fondo=seq(A("ir", "/mi-negocio/", d), A("quieto", .1)), tr="flash"),
        P("Te llegan solicitudes de moteros.", "*SOLICITUDES*",
          seq(A("ir", "/mecanicos/mi-perfil/solicitudes/", d), A("quieto", .4), A("scroll", 260, 1.2)), "zoom"),
        P("Cotizas o confirmas en un toque.", "COTIZA O *CONFIRMA*",
          seq(lambda r: r.poner(txt("^confirmar$", "button")(r), 390), lambda r: r.foco(txt("^confirmar$", "button")(r), 1.3),
              toca("^confirmar$", "button", despues=.8)), "latigo"),
        P("En Mi día está tu semana.", "*MI DÍA*",
          seq(A("foco", None, 1.0), A("ir", "/mi-negocio/", d), A("quieto", .4), A("foco", ".md-semana", 1.2), A("quieto", .9)), "zoom"),
        P("¿Te llamaron? Anota la visita.", "ANOTA LA *VISITA*",
          seq(A("foco", None, 1.0), toque_visible("[data-md-abrir=md-dialogo-cita]", despues=.2),
              A("escribir", f"{dlg} input[name=nombre]", "Laura Gómez"),
              A("escribir", f"{dlg} input[name=telefono]", "3000000000", 2)), "latigo"),
        P("Con moto, fecha y hora.", "EN *SEGUNDOS*",
          seq(A("escribir", f"{dlg} input[name=moto]", "Honda CB 125F"),
              lambda r: r.pg.locator(f"{dlg} input[name=hora]").fill("15:00"), A("cuadro", 8),
              toque_visible(f"{dlg} form > button.btn", despues=.6)), "subir"),
        P("Queda en tu agenda.", "TU *AGENDA*",
          seq(A("ir", "/mi-negocio/", d), mira(".md-semana", 150), A("scroll", 230, 1.0), A("foco", ".pt-cita", 1.25), A("quieto", .8)), "zoom"),
        P("Al llegar, empiezas el trabajo.", "*EMPIEZA* EL TRABAJO",
          seq(lambda r: r.poner(txt("^empezar trabajo", "button")(r), 400),
              lambda r: r.foco(txt("^empezar trabajo", "button")(r), 1.3),
              toca("^empezar trabajo", "button", despues=.6)), "latigo"),
        P("Y avisas cuando la moto queda lista.", "*LISTA* Y AVISADO",
          seq(A("foco", None, 1.0), a_reparacion, mira("details.md-nota-lista summary", 330), A("foco", "details.md-nota-lista summary", 1.3),
              toque_visible("details.md-nota-lista summary", despues=.2),
              toque_visible("details.md-nota-lista[open] button", despues=.7)), "subir"),
        P("Tu ficha te consigue más visitas.", "TU *FICHA*",
          seq(A("foco", None, 1.0), A("ir", "/mecanicos/mecanico-de-prueba/", None), A("quieto", .4), A("scroll", 520, 1.5)), "latigo"),
        P("Crea tu perfil gratis.", "REGISTRO *GRATIS*",
          seq(A("ir", "/mecanicos/registro/", None), en_titulo("tu trabajo", 100),
              A("escribir", "input[placeholder*='Jhon']", "Jhon Fredy · Motos")), "flash"),
        P("Elige tus zonas y trabajos.", "TUS *ZONAS*",
          seq(toca("toda medell", "label", despues=.2), A("scroll", 280, .8), toca("^frenos$", "label, button", despues=.5)), "subir"),
        P("Empieza en tallerya punto co.", "", carta="cierre:Más visitas, menos desorden", minimo=3.0, tr="flash"),
    ]


def video_publicidad():
    m, t = g.MOTERO, g.TALLER
    return [
        P("¿Te varaste?", "¿TE *VARASTE?*", carta="gancho", fondo=seq(A("ir", "/emergencias/", None), A("quieto", .1)), minimo=2.0, tr="flash"),
        P("Grúas y talleres, ya.", "*GRÚAS* YA",
          seq(A("ir", "/emergencias/", None), A("scroll", 330, .9), A("foco", "text=Grúas para motos", 1.2, 90), A("quieto", .5)), "zoom", minimo=2.5),
        P("Talleres con reseñas reales.", "*TALLERES* DE CONFIANZA",
          seq(A("ir", "/talleres/", m), A("scroll", 520, 1.4)), "latigo", minimo=2.5),
        P("Pide cita en un toque.", "*CITA* EN UN TOQUE",
          seq(A("ir", f"/taller/{SLUG}/", m), A("foco", "button[data-abrir=dialogo-cita]", 1.35),
              toque_visible("button[data-abrir=dialogo-cita]", despues=.1), A("foco", None, 1.0), A("quieto", .7)), "zoom", minimo=2.5),
        P("Tu moto en tres de.", "TU MOTO EN *3D*",
          seq(A("foco", None, 1.0), A("ir", f"/garaje/{MOTO}/", m, 4.5), mira("canvas", 150), A("foco", "canvas", 1.25), ver_moto_3d), "flash", minimo=2.5),
        P("Y su mantenimiento al día.", "*SIN* SORPRESAS",
          seq(mira("text=Aceite de motor", 450), A("foco", None, 1.15), A("scroll", 230, 1.0)), "subir", minimo=2.5),
        P("¿Tienes taller? Organiza tu día.", "¿TIENES *TALLER?*",
          seq(A("foco", None, 1.0), A("ir", "/mi-negocio/", t), A("scroll", 330, 1.2)), "latigo", minimo=2.5),
        P("O atiende a domicilio.", "O A *DOMICILIO*",
          seq(A("ir", "/mecanicos/", None), A("scroll", 360, 1.1)), "zoom", minimo=2.5),
        P("TallerYa. Entra a tallerya punto co.", "", carta="cierre:Tu moto y tu taller, en un solo lugar", minimo=4.0, tr="flash"),
    ]


VIDEOS = {1: ("moteros", video_moteros, g.MOTERO), 2: ("talleres", video_talleres, g.TALLER),
          3: ("mecanicos-domicilio", video_domicilio, g.MECANICO), 4: ("publicidad", video_publicidad, None)}


def capturar(pw, num, estados, desde=0):
    slug, guion, _ = VIDEOS[num]
    d = TRABAJO / f"{num}-{slug}"
    d.mkdir(parents=True, exist_ok=True)
    r = Rec(pw, d, estados)
    planos = []
    for i, p in enumerate(guion()):
        meta = d / f"plano{i:02d}.pkl"
        r.n = i * 1000
        r.cuadros, r.dedo = [], None
        r.cam = (SW / 2, SH / 2, p["z"])
        if i < desde:
            planos.append(pickle.loads(meta.read_bytes()))
            continue
        if i == desde and i and not p["carta"]:   # al retomar, las acciones parten de «Mi día»
            r.ir("/mi-negocio/", VIDEOS[num][2])
            r.cuadros = []
        print(f"  plano {i}: {p['titular'] or p['carta']}", flush=True)
        if p["carta"]:
            if p["fondo"]:
                p["fondo"](r)
                fondo = r.ultima
            else:
                fondo = planos[-1]["cuadros"][-1][0]
            cuadros = [(fondo, r.cam, None)]
        else:
            p["accion"](r)
            cuadros = r.cuadros
        datos = {k: p[k] for k in ("voz", "titular", "tr", "carta", "minimo")} | {"cuadros": cuadros}
        planos.append(datos)
        meta.write_bytes(pickle.dumps(datos))
    r.cerrar()
    (d / "total.txt").write_text(str(len(planos)))


# ───────────────────────── voz ─────────────────────────
async def _tts(texto, mp3):
    import edge_tts
    com = edge_tts.Communicate(texto, "es-CO-SalomeNeural", rate="+18%", boundary="WordBoundary")
    palabras = []
    with open(mp3, "wb") as f:
        async for c in com.stream():
            if c["type"] == "audio":
                f.write(c["data"])
            elif c["type"] == "WordBoundary":
                palabras.append((c["offset"] / 1e7, c["duration"] / 1e7))
    return palabras


SR = 44100


def pcm(ruta):
    r = subprocess.run([g.ffmpeg(), "-loglevel", "error", "-i", str(ruta), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def voz(d, i, texto):
    mp3, js = d / f"voz{i:02d}.mp3", d / f"voz{i:02d}.json"
    if not (js.exists() and json.loads(js.read_text(encoding="utf8"))["texto"] == texto):
        marcas = asyncio.run(_tts(texto, mp3))
        js.write_text(json.dumps({"texto": texto, "marcas": marcas}), encoding="utf8")
    marcas = json.loads(js.read_text(encoding="utf8"))["marcas"]
    x = pcm(mp3)
    fuerte = np.nonzero(np.abs(x) > .01)[0]
    fin = (fuerte[-1] / SR + .06) if len(fuerte) else len(x) / SR
    return x[:int(fin * SR)], marcas


# ───────────────────────── gráficos ─────────────────────────
def fuente(tam, estilo="Bold Condensed"):
    f = ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", tam)
    f.set_variation_by_name(estilo)
    return f


def rotulo(texto, tam=104, ancho=960, caja=True):
    """Titular grande; *así* va en naranja. Devuelve RGBA."""
    partes, color = [], False
    for trozo in re.split(r"(\*)", texto):
        if trozo == "*":
            color = not color
            continue
        partes += [(w, color) for w in trozo.split()]
    f = fuente(tam)
    esp = f.getlength(" ")
    lineas, linea, x = [], [], 0
    for w, c in partes:
        a = f.getlength(w)
        if linea and x + esp + a > ancho - 60:
            lineas.append((linea, x))
            linea, x = [], 0
        x += (esp if linea else 0) + a
        linea.append((w, c, a))
    lineas.append((linea, x))
    alto = int(tam * 1.08)
    an = int(max(x for _, x in lineas)) + 72
    im = Image.new("RGBA", (an, alto * len(lineas) + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if caja:
        d.rounded_rectangle((0, 0, an - 1, im.height - 1), 28, fill=OSCURO + (232,))
        d.rounded_rectangle((28, im.height - 12, an - 28, im.height - 4), 4, fill=NARANJA + (255,))
    for k, (ln, x) in enumerate(lineas):
        cx = (an - x) / 2
        for w, c, a in ln:
            d.text((cx, 14 + k * alto), w, font=f, fill=(NARANJA if c else (255, 255, 255)) + (255,),
                   stroke_width=0 if caja else 3, stroke_fill=(0, 0, 0, 255))
            cx += a + esp
    return im


class Subtitulo:
    """Subtítulo con la palabra que suena resaltada."""
    def __init__(self, texto, marcas):
        self.palabras = texto.replace("tres de.", "3D.").replace("tallerya punto co", "tallerya.co").split()
        self.marcas, self.cache = marcas, {}

    def en(self, t):
        n = len(self.palabras)
        hechas = sum(1 for ini, _ in self.marcas if ini <= t + .05)
        act = max(0, min(n - 1, round((hechas - 1) * n / max(1, len(self.marcas)))))
        if act not in self.cache:
            f = fuente(60, "Bold SemiCondensed")
            esp = f.getlength(" ")
            lineas, ln, x = [], [], 0
            for i, w in enumerate(self.palabras):
                a = f.getlength(w)
                if ln and x + esp + a > 880:
                    lineas.append((ln, x))
                    ln, x = [], 0
                x += (esp if ln else 0) + a
                ln.append((i, w, a))
            lineas.append((ln, x))
            an = int(max(x for _, x in lineas)) + 56
            im = Image.new("RGBA", (an, 72 * len(lineas) + 28), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            d.rounded_rectangle((0, 0, an - 1, im.height - 1), 22, fill=(0, 0, 0, 205))
            for k, (ln, x) in enumerate(lineas):
                cx = (an - x) / 2
                for i, w, a in ln:
                    if i == act:
                        d.rounded_rectangle((cx - 9, 14 + k * 72, cx + a + 9, 14 + k * 72 + 68), 12, fill=NARANJA + (255,))
                    d.text((cx, 17 + k * 72), w, font=f, fill=(255, 255, 255, 255))
                    cx += a + esp
            self.cache[act] = im
        return self.cache[act]


def pop(k):
    """Entrada con rebote: 0→1."""
    k = min(1, max(0, k))
    return 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2


def pegar(base, im, cx, cy, esc=1.0, alfa=1.0):
    if esc <= .02 or alfa <= .02:
        return
    if abs(esc - 1) > .004:
        im = im.resize((max(1, int(im.width * esc)), max(1, int(im.height * esc))), Image.BILINEAR)
    m = im.getchannel("A")
    if alfa < .995:
        m = m.point(lambda v: int(v * alfa))
    base.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), m)


def dedo_im():
    s = 4
    im = Image.new("RGBA", (160 * s, 160 * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((34 * s, 34 * s, 126 * s, 126 * s), fill=(255, 255, 255, 105), outline=NARANJA + (255,), width=7 * s)
    d.ellipse((66 * s, 66 * s, 94 * s, 94 * s), fill=(255, 255, 255, 230))
    return im.resize((160, 160), Image.LANCZOS)


class Lienzo:
    def __init__(self, d):
        self.d, self.cache = d, {}
        self.dedo = dedo_im()

    def img(self, nombre):
        if nombre not in self.cache:
            if len(self.cache) > 12:
                self.cache.clear()
            self.cache[nombre] = Image.open(self.d / nombre).convert("RGB")
        return self.cache[nombre]

    def camara(self, nombre, cx, cy, z):
        an, al = SW / z, SH / z
        al = min(al, an * H / W)
        x = min(max(0, cx - an / 2), SW - an)
        y = min(max(0, cy - al / 2), SH - al)
        return self.img(nombre).resize((W, H), Image.BICUBIC, box=(x, y, x + an, y + al)), (x, y, W / an)


def degradado():
    a = np.zeros((H, W, 4), np.uint8)
    a[..., 3][:430] = np.linspace(175, 0, 430)[:, None]
    a[..., 3][-520:] = np.linspace(0, 170, 520)[:, None]
    return Image.fromarray(a, "RGBA")


def carta(lz, p, t, dur, fondo_nombre):
    tipo = p["carta"]
    z = 1.08 + .16 * t / dur
    fondo, _ = lz.camara(fondo_nombre, SW / 2, SH * .45, z)
    clave = ("blur", fondo_nombre, tipo)
    fondo = Image.blend(fondo.resize((270, 480)).filter(ImageFilter.GaussianBlur(3 if tipo == "gancho" else 6)).resize((W, H), Image.BILINEAR),
                        Image.new("RGB", (W, H), OSCURO), .62 if tipo == "gancho" else .82)
    d = ImageDraw.Draw(fondo)
    if tipo == "gancho":
        palabras = p["titular"].replace("¿", "¿").split()
        n = len(palabras)
        tam = 215 if n <= 3 else 180
        ims = [rotulo(w, tam, 1060, caja=False) for w in palabras]
        total = sum(int(i.height * .92) for i in ims)
        y = H * .46 - total / 2
        for k, im in enumerate(ims):
            q = (t - k * .17) / .22
            if q > 0:
                sac = 14 * math.sin(t * 90) * max(0, 1 - q / 1.6)
                pegar(fondo, im, W / 2 + sac, y + im.height / 2, 1.9 - .9 * pop(q) if q < 1 else 1 + .035 * (t / dur), min(1, q * 2))
            y += int(im.height * .92)
        d.rounded_rectangle((W / 2 - 260 * min(1, t / .8), y + 40, W / 2 + 260 * min(1, t / .8), y + 56), 8, fill=NARANJA)
    else:
        lema = tipo.split(":", 1)[1]
        logo = rotulo("TALLER*YA*", 230, 1060, caja=False)
        # «TALLER YA» en una sola palabra con dos colores
        f = fuente(240)
        a1, a2 = f.getlength("TALLER"), f.getlength("YA")
        logo = Image.new("RGBA", (int(a1 + a2) + 20, 290), (0, 0, 0, 0))
        dl = ImageDraw.Draw(logo)
        dl.text((10, 10), "TALLER", font=f, fill=CREMA + (255,))
        dl.text((10 + a1, 10), "YA", font=f, fill=NARANJA + (255,))
        pegar(fondo, logo, W / 2, 660, pop(t / .45) * min(1, 940 / logo.width), min(1, t / .2))
        if t > .35:
            q = (t - .35) / .4
            pegar(fondo, rotulo(lema, 80, 900, caja=False), W / 2, 940 + 60 * (1 - min(1, pop(q))), 1, min(1, q * 1.5))
        if t > .8:
            q = (t - .8) / .4
            f2 = fuente(112)
            an = int(f2.getlength("tallerya.co")) + 130
            pil = Image.new("RGBA", (an, 200), (0, 0, 0, 0))
            dp = ImageDraw.Draw(pil)
            dp.rounded_rectangle((0, 0, an - 1, 199), 46, fill=NARANJA + (255,))
            dp.text((65, 34), "tallerya.co", font=f2, fill=OSCURO + (255,))
            latido = 1 + .035 * max(0, math.sin((t - 1.3) * math.tau / (BEAT * 2))) if t > 1.3 else 1
            pegar(fondo, pil, W / 2, 1200, pop(q) * latido, min(1, q * 2))
    return fondo


def transicion(tipo, antes, ahora, i, n=8):
    if antes is None or i >= n:
        return ahora
    k = (i + 1) / (n + 1)
    e = 1 - (1 - k) ** 3
    if tipo in ("latigo", "subir"):
        out = Image.new("RGB", (W, H), OSCURO)
        if tipo == "latigo":
            dx = int(W * e)
            out.paste(antes, (-dx, 0))
            out.paste(ahora, (W - dx, 0))
        else:
            dy = int(H * e)
            out.paste(antes, (0, -dy))
            out.paste(ahora, (0, H - dy))
        v = math.sin(math.pi * k)
        if v > .25:   # desenfoque de movimiento
            chico = (int(W / (1 + 11 * v)), H // 2) if tipo == "latigo" else (W // 2, int(H / (1 + 11 * v)))
            out = out.resize(chico, Image.BILINEAR).resize((W, H), Image.BILINEAR)
        return out
    z = 1 + .35 * (1 - e)
    acercado = ahora.resize((W, H), Image.BILINEAR, box=(W * (1 - 1 / z) / 2, H * (1 - 1 / z) / 2, W * (1 + 1 / z) / 2, H * (1 + 1 / z) / 2))
    if tipo == "flash":
        base = acercado
        return Image.blend(base, Image.new("RGB", (W, H), (255, 236, 220)), max(0, .85 * (1 - i / 5)))
    return Image.blend(antes, acercado, min(1, k * 1.8))


# ───────────────────────── música y efectos (síntesis propia) ─────────────────────────
def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def musica(seg, cierre_en):
    rng = np.random.default_rng(7)
    n = int(seg * SR)
    bateria, tono = np.zeros(n + SR), np.zeros(n + SR)

    def poner(buf, t, x):
        i = int(t * SR)
        if i < n:
            buf[i:i + len(x)] += x[:len(buf) - i]

    def tt(d):
        return np.arange(int(d * SR)) / SR

    t = tt(.32)
    bombo = np.sin(2 * np.pi * np.cumsum(48 + 110 * np.exp(-t * 32)) / SR) * np.exp(-t * 11)
    t = tt(.18)
    ruido = rng.standard_normal(len(t))
    palma = np.diff(ruido, prepend=0) * np.exp(-t * 26) * .35
    t = tt(.06)
    hat = np.diff(np.diff(rng.standard_normal(len(t)), prepend=0), prepend=0) * np.exp(-t * 75) * .12

    def synth(m, d, amp, caida, armonicos):
        t = tt(d)
        x = sum(np.sin(2 * np.pi * hz(m) * k * t) / k for k in range(1, armonicos + 1))
        return amp * x * np.exp(-t * caida) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .02)

    acordes = [(45, [0, 3, 7]), (41, [0, 4, 7]), (48, [0, 4, 7]), (43, [0, 4, 7])]   # Am F C G
    compas, b = 4 * BEAT, 0
    while b * BEAT < seg:
        tb = b * BEAT
        raiz, ints = acordes[(b // 4) % 4]
        fin = tb >= cierre_en
        if not fin or b % 4 == 0:
            poner(bateria, tb, bombo * .9)
        if b % 2 == 1 and not fin:
            poner(bateria, tb, palma)
        if b >= 4 and not fin:
            for s in (.25, .5, .75):
                poner(bateria, tb + s * BEAT, hat * (1.0 if s == .5 else .5))
        for s in (0, .5):
            poner(tono, tb + s * BEAT, synth(raiz - 12 + (12 if s else 0), BEAT * .48, .22, 5, 4))
        patron = [0, 2, 1, 2]
        for k in range(2):
            idx = patron[(b * 2 + k) % 4]
            poner(tono, tb + k * BEAT / 2, synth(raiz + 24 + ints[idx], .3, .09 if b >= 4 else .05, 11, 3))
        if b % 4 == 0:
            for iv in ints:
                poner(tono, tb, synth(raiz + 12 + iv, compas, .035, .5, 3))
        b += 1
    # bombeo tipo sidechain
    fase = (np.arange(len(tono)) / SR % BEAT) / BEAT
    tono *= .45 + .55 * np.minimum(1, fase * 2.2)
    # subida antes del cierre
    t = tt(1.2)
    sube = np.diff(rng.standard_normal(len(t)), prepend=0) * (t / 1.2) ** 3 * .22
    poner(bateria, max(0, cierre_en - 1.2), sube)
    t = tt(1.4)
    poner(bateria, cierre_en, np.diff(rng.standard_normal(len(t)), prepend=0) * np.exp(-t * 3.5) * .18)
    return (bateria + tono)[:n]


def silbido():
    rng = np.random.default_rng(3)
    t = np.arange(int(.28 * SR)) / SR
    x = np.convolve(rng.standard_normal(len(t)), np.ones(6) / 6, "same")
    return x * np.sin(np.pi * t / .28) ** 3 * .28


def clic():
    t = np.arange(int(.07 * SR)) / SR
    return np.sin(2 * np.pi * 1250 * t) * np.exp(-t * 70) * .35


# ───────────────────────── montaje ─────────────────────────
def montar(num):
    slug = VIDEOS[num][0]
    d = TRABAJO / f"{num}-{slug}"
    total_p = int((d / "total.txt").read_text())
    planos = [pickle.loads((d / f"plano{i:02d}.pkl").read_bytes()) for i in range(total_p)]
    # la voz manda la duración; todo cae en el pulso de la música
    voces, durs = [], []
    for i, p in enumerate(planos):
        x, marcas = voz(d, i, p["voz"])
        voces.append((x, marcas))
        base = max(p["minimo"], len(x) / SR + .22)
        durs.append(math.ceil(base / BEAT - .15) * BEAT)
    inicios = np.cumsum([0] + durs[:-1]).tolist()
    total = sum(durs)
    lz, grad = Lienzo(d), degradado()
    tmp = d / "_alto.mp4"
    proc = subprocess.Popen([g.ffmpeg(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                             "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-pix_fmt", "yuv420p", str(tmp)],
                            stdin=subprocess.PIPE)
    antes, toques, muestras = None, [], []
    for i, p in enumerate(planos):
        nf = int(round(durs[i] * FPS))
        x, marcas = voces[i]
        subt = Subtitulo(p["voz"], marcas)
        cab = rotulo(p["titular"]) if p["titular"] and not p["carta"] else None
        cu = p["cuadros"]
        m = len(cu)
        inicio_accion = 3
        disponible = max(1, nf - inicio_accion - 6)
        cam = None
        toque_prev = False
        for f in range(nf):
            t = f / FPS
            if p["carta"]:
                im = carta(lz, p, t, durs[i], cu[0][0])
            else:
                # si la acción no cabe se acelera; si sobra tiempo se sostiene el último cuadro
                j = f - inicio_accion
                j = int(j * m / disponible) if m > disponible else j
                nombre, obj, dedo = cu[min(m - 1, max(0, j))]
                if cam is None:
                    cam = [obj[0], obj[1], max(1.0, obj[2] - .1)]
                cam = [c + (o - c) * .2 for c, o in zip(cam, obj)]
                z = cam[2] * (1 + .06 * t / durs[i])
                if durs[i] >= 3.0 and t >= durs[i] * .56:       # segundo plano dentro de la toma: corte con acercamiento
                    z *= 1.12
                z = min(z, 1.17)       # más cerca se cortan los textos de los lados
                cy = cam[1]
                im, (ox, oy, k) = lz.camara(nombre, cam[0], cy, z)
                im.paste(grad, (0, 0), grad)
                if dedo:
                    px, py, fase = (dedo[0] - ox) * k, (dedo[1] - oy) * k, dedo[2]
                    if fase:
                        r = 40 + fase * 11
                        capa = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
                        ImageDraw.Draw(capa).ellipse((200 - r, 200 - r, 200 + r, 200 + r), outline=NARANJA + (max(0, 255 - fase * 17),), width=9)
                        pegar(im, capa, px, py)
                    pegar(im, lz.dedo, px, py, .82 if 0 < fase < 6 else 1)
                    if fase == 1 and not toque_prev:
                        toques.append(inicios[i] + t)
                    toque_prev = fase == 1
                else:
                    toque_prev = False
                if cab is not None:
                    q = (t - .08) / .28
                    if q > 0:
                        pegar(im, cab, W / 2, 285, .55 + .45 * pop(q), min(1, q * 2))
            if t < len(x) / SR + .3:
                s = subt.en(t)
                pegar(im, s, W / 2, 1585, 1, min(1, t / .1))
            im = transicion(p["tr"], antes, im, f) if i else im
            proc.stdin.write(im.tobytes())
            if f == nf - 1:
                antes = im.copy()
            if f == int(nf * .75):
                muestras.append(im.resize((216, 384)))
    proc.stdin.close()
    if proc.wait():
        sys.exit("ffmpeg falló")
    # hoja de contacto para revisar sin abrir el video
    cols = 7
    hoja = Image.new("RGB", (216 * cols, 384 * math.ceil(len(muestras) / cols)), "white")
    for i, im in enumerate(muestras):
        hoja.paste(im, ((i % cols) * 216, (i // cols) * 384))
    hoja.save(d / "contacto.jpg", quality=85)
    # audio
    n = int(total * SR)
    pista = musica(total, inicios[-1]) * .42
    habla, activo, fx = np.zeros(n), np.zeros(n), np.zeros(n + SR)
    for i, (x, _) in enumerate(voces):
        a = int((inicios[i] + .06) * SR)
        x = x[:n - a]
        habla[a:a + len(x)] += x * 1.25
        activo[max(0, a - 2000):a + len(x) + 2000] = 1
    activo = np.convolve(activo, np.ones(4410) / 4410, "same")
    pista *= 1 - .55 * activo
    for tb in inicios[1:]:
        a = int(max(0, tb - .1) * SR)
        s = silbido()
        fx[a:a + len(s)] += s
    for tb in toques:
        a = int(tb * SR)
        c = clic()
        fx[a:a + len(c)] += c
    mezcla = pista + habla + fx[:n]
    mezcla[-int(.8 * SR):] *= np.linspace(1, 0, int(.8 * SR))
    mezcla = np.tanh(mezcla * .95)
    wav = d / "_audio.wav"
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mezcla * 31000).astype(np.int16).tobytes())
    SALIDA.mkdir(parents=True, exist_ok=True)
    final = SALIDA / f"{num:02d}-{slug}.mp4"
    kbps = int(min(2600, 6.5e6 * 8 / total / 1000 - 140))
    comun = [g.ffmpeg(), "-y", "-loglevel", "error", "-i", str(tmp)]
    v = ["-c:v", "libx264", "-preset", "slow", "-b:v", f"{kbps}k", "-maxrate", f"{int(kbps * 1.8)}k", "-bufsize", f"{kbps * 3}k",
         "-pix_fmt", "yuv420p", "-passlogfile", str(d / "_2pass")]
    subprocess.run(comun + v + ["-pass", "1", "-an", "-f", "null", "-"], check=True)
    subprocess.run(comun + ["-i", str(wav)] + v + ["-pass", "2", "-map", "0:v", "-map", "1:a", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                   "-ar", "44100", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-t", f"{total:.3f}", str(final)], check=True)
    cortes = [round(x, 1) for x in durs]
    tmp.unlink()
    print(f"Listo: {final.name} {total:.1f} s, {final.stat().st_size / 1e6:.2f} MB, planos {cortes}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", default="1,2,3,4")
    ap.add_argument("--montar", action="store_true")
    ap.add_argument("--sin-montar", action="store_true")
    ap.add_argument("--desde", type=int, default=0, help="retoma la captura en ese plano (un solo video)")
    a = ap.parse_args()
    nums = [int(x) for x in a.video.split(",")]
    TRABAJO.mkdir(parents=True, exist_ok=True)
    if not a.montar:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            g.CLIPS_BASE.mkdir(parents=True, exist_ok=True)
            pwd = g.clave()
            estados = {u: g.iniciar_sesion(pw, u, pwd) for u in (g.MOTERO, g.TALLER, g.MECANICO)}
            for n in nums:
                print(f"== captura {n}: {VIDEOS[n][0]}", flush=True)
                capturar(pw, n, estados, a.desde)
    if a.montar or not a.sin_montar:   # fuera de Playwright: la voz usa asyncio
        for n in nums:
            montar(n)


if __name__ == "__main__":
    main()
