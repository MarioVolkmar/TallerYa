"""Genera el video demo vertical de TallerYa (1080x1920) grabando el sitio LOCAL con las cuentas @prueba.com.

    venv/Scripts/python.exe herramientas/video_demo/grabar.py              # todo: datos, clips, música, montaje
    venv/Scripts/python.exe herramientas/video_demo/grabar.py --escena 3   # solo regraba esa escena (y monta)
    venv/Scripts/python.exe herramientas/video_demo/grabar.py --montar     # solo montar con los clips que hay

Necesita: el servidor local en :8001, `pip install playwright imageio-ffmpeg` y el Chromium de ms-playwright.
Nunca corre contra producción ni con usuarios reales: solo localhost y cuentas @prueba.com.
"""
import argparse, datetime, math, os, re, shutil, struct, subprocess, sys, time, wave
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SALIDA = RAIZ / "informes_noche" / "video-demo"
CLIPS_BASE = SALIDA / "clips"   # estados de sesión y video crudo
CLIPS = CLIPS_BASE              # carpeta del video en curso (usar_video la cambia)
BASE = "http://localhost:8001"
VW, VH = 540, 960            # viewport CSS; el video sale a 1080x1920 (escala 2)
MOTERO, TALLER = "usuario@prueba.com", "taller@prueba.com"
MOTO_PK = 59                 # Yamaha Aerox 155 del motero de prueba
SLUG = "biela-y-piston-taller"
PY = sys.executable

INIT_JS = r"""
(() => {
  const css = `
  #__sub{inset:auto;width:auto;height:auto;overflow:visible;margin:0;position:fixed;left:18px;right:18px;bottom:96px;z-index:2147483647;pointer-events:none;text-align:center;
    font:800 33px/1.18 system-ui,Segoe UI,Arial,sans-serif;color:#fff;background:rgba(17,21,23,.88);padding:16px 18px;
    border-radius:18px;border:2px solid #f2611d;box-shadow:0 8px 28px rgba(0,0,0,.55);display:none}
  #__sub b{color:#ff9a3c}
  .__aro{inset:auto;padding:0;overflow:visible;position:fixed;z-index:2147483647;pointer-events:none;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%;
    background:rgba(242,97,29,.35);border:4px solid #f2611d;animation:__aro .7s ease-out forwards}
  @keyframes __aro{from{transform:scale(.4);opacity:1}to{transform:scale(1.5);opacity:0}}`;
  const pintar = () => {
    if (!document.getElementById('__st')) { const s = document.createElement('style'); s.id='__st'; s.textContent = css; document.head.appendChild(s); }
    let d = document.getElementById('__sub');
    if (!d) { d = document.createElement('div'); d.id = '__sub'; document.body.appendChild(d); }
    const t = sessionStorage.getItem('__sub') || '';
    d.setAttribute('popover', 'manual'); d.innerHTML = t; d.style.display = t ? 'block' : 'none';
    try { d.hidePopover(); } catch (e) {} if (t) { try { d.showPopover(); } catch (e) {} }
  };
  window.__sub = t => { sessionStorage.setItem('__sub', t); pintar(); };
  window.__aro = (x, y) => { const a = document.createElement('div'); a.className='__aro'; a.setAttribute('popover','manual'); a.style.left=x+'px'; a.style.top=y+'px';
    document.body.appendChild(a); try { a.showPopover(); } catch (e) {} setTimeout(() => a.remove(), 800); };
  let n = 0; setInterval(() => { const k = document.querySelectorAll('dialog[open]').length; if (k !== n) { n = k; pintar(); } }, 200);
  document.addEventListener('DOMContentLoaded', pintar);
})();
"""


# ───────────────────────── utilidades ─────────────────────────
def clave():
    for linea in (RAIZ / "privado" / "cuentas-prueba.txt").read_text(encoding="utf8").splitlines():
        m = re.search(r"Clave de las cuatro:\s*(\S+)", linea)
        if m:
            return m.group(1)
    for linea in (RAIZ / ".env").read_text(encoding="utf8").splitlines():
        if linea.startswith("PASSWORD_DEMO_PRUEBA="):
            return linea.split("=", 1)[1].strip().strip("'\"")
    sys.exit("No encuentro la clave de las cuentas de prueba.")


def chromium():
    return str(Path(os.environ["LOCALAPPDATA"]) / "ms-playwright" / "chromium-1248" / "chrome-win64" / "chrome.exe")


def ffmpeg():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def manage(*args):
    return subprocess.run([PY, str(RAIZ / "manage.py"), *args], cwd=RAIZ, capture_output=True, text=True, encoding="utf8", errors="replace")


def sub(pg, texto):
    pg.evaluate("t => window.__sub(t)", texto)


def pausa(pg, s=1.0):
    pg.wait_for_timeout(int(s * 1000))


def listo(pg):
    pg.wait_for_load_state("networkidle")
    pg.wait_for_timeout(500)


def bajar(pg, y, ms=900):
    pg.evaluate("""([y, ms]) => new Promise(r => { const a = scrollY, t0 = performance.now();
      const f = n => { const k = Math.min(1, (n - t0) / ms), e = k < .5 ? 2*k*k : 1 - Math.pow(-2*k + 2, 2) / 2;
        scrollTo(0, a + (y - a) * e); k < 1 ? requestAnimationFrame(f) : r(); }; requestAnimationFrame(f); })""", [y, ms])


def ver(pg, loc, arriba=140):
    """Lleva el elemento a la vista con scroll suave (sin tapar con el subtítulo)."""
    loc.first.wait_for(state="attached")
    y = loc.first.evaluate("(e, a) => e.getBoundingClientRect().top + scrollY - a", arriba)
    bajar(pg, max(0, y))
    pausa(pg, .3)


def tocar(pg, loc, espera=.35):
    loc = loc.first
    box = loc.bounding_box()
    x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
    pg.mouse.move(x, y, steps=16)
    pg.evaluate("([x, y]) => window.__aro(x, y)", [x, y])
    pg.wait_for_timeout(int(espera * 1000))
    loc.click()


def elegir(pg, boton, patron=None, idx=0):
    """Selector propio de TallerYa (botón + lista): lo abre con toque y elige por texto o posición."""
    tocar(pg, boton, .2)
    lista = pg.locator("#" + boton.first.get_attribute("aria-controls") + " [role=option]")
    pausa(pg, .5)
    op = lista.filter(has_text=re.compile(patron, re.I)).first if patron else lista.nth(idx)
    tocar(pg, op, .25)
    pausa(pg, .4)


def escribir(pg, loc, texto, ms=85):
    loc = loc.first
    tocar(pg, loc, .15)
    loc.fill("")
    loc.press_sequentially(texto, delay=ms)


class Escena:
    """Un clip: contexto de celular con video, sesión ya iniciada y subtítulo/aro inyectados."""
    def __init__(self, pw, nombre, usuario=None, estados=None):
        self.pw, self.nombre = pw, nombre
        self.t0 = time.time()
        self.browser = pw.chromium.launch(executable_path=chromium())
        kw = dict(viewport={"width": VW, "height": VH}, device_scale_factor=2, is_mobile=True, has_touch=False,
                  locale="es-CO", timezone_id="America/Bogota",
                  record_video_dir=str(CLIPS_BASE / "_raw"), record_video_size={"width": 1080, "height": 1920})
        if usuario:
            kw["storage_state"] = estados[usuario]
        self.ctx = self.browser.new_context(**kw)
        self.ctx.add_init_script(INIT_JS)
        self.pg = self.ctx.new_page()
        self.recorte = 0.0

    def ir(self, ruta):
        self.pg.goto(BASE + ruta)
        listo(self.pg)
        if not self.recorte:
            self.recorte = max(0.0, time.time() - self.t0 - 0.15)   # lo blanco antes de la primera página

    def cerrar(self):
        ruta = self.pg.video.path()
        self.ctx.close()
        self.browser.close()
        destino = CLIPS / f"{self.nombre}.webm"
        shutil.move(ruta, destino)
        (CLIPS / f"{self.nombre}.recorte").write_text(f"{self.recorte:.2f}")


def iniciar_sesion(pw, correo, pwd):
    b = pw.chromium.launch(executable_path=chromium())
    c = b.new_context(viewport={"width": VW, "height": VH}, locale="es-CO")
    p = c.new_page()
    p.goto(BASE + "/cuenta/entrar/")
    listo(p)
    p.fill("input[name=username]", correo)
    p.fill("input[name=password]", pwd)
    p.keyboard.press("Enter")
    p.wait_for_url(lambda u: "/entrar" not in u)
    ruta = CLIPS_BASE / f"_estado_{correo.split('@')[0]}.json"
    c.storage_state(path=str(ruta))
    b.close()
    return str(ruta)


# ───────────────────────── tarjetas (portada y cierre) ─────────────────────────
TARJETA = """<!doctype html><meta charset=utf-8><style>
html,body{margin:0;height:100%;background:radial-gradient(circle at 50% 35%,#252e31,#111517 70%);color:#ede3cc;
 font-family:system-ui,Segoe UI,Arial,sans-serif;display:flex;align-items:center;justify-content:center;text-align:center}
.c{padding:0 36px;animation:in .9s ease-out both}
@keyframes in{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}
.logo{font-size:84px;font-weight:900;letter-spacing:-2px;line-height:1}.logo b{color:#f2611d}
.tag{margin-top:22px;font-size:34px;font-weight:700;line-height:1.2}
.pie{margin-top:40px;font-size:30px;font-weight:800;color:#111517;background:#f2611d;border-radius:16px;padding:16px 22px;display:inline-block}
.sm{margin-top:18px;font-size:22px;color:#c9bfa7}</style>
<div class=c><div class=logo>Taller<b>Ya</b></div>@@CUERPO@@</div>"""


def tarjeta(pw, nombre, cuerpo, seg):
    e = Escena(pw, nombre)
    e.pg.set_content(TARJETA.replace('@@CUERPO@@', cuerpo))
    e.recorte = 0.25
    pausa(e.pg, seg + .25)
    e.cerrar()


# ───────────────────────── escenas ─────────────────────────
def esc_portada(pw, st):
    tarjeta(pw, "00-portada", "<div class=tag>Un día en tu taller</div><div class=sm>El directorio de talleres de motos de Medellín</div>", 4.5)


def esc_cita(pw, st):
    e = Escena(pw, "01-cita", MOTERO, st)
    pg = e.pg
    e.ir(f"/taller/{SLUG}/")
    sub(pg, "Un motero te <b>encuentra</b> y te pide cita")
    pausa(pg, 1.6)
    tocar(pg, pg.locator("button[data-abrir=dialogo-cita]:has-text('Pedir cita')"))
    pausa(pg, 1)
    form = pg.locator("#dialogo-cita form")
    botones = form.locator(".selector-boton")
    elegir(pg, botones.nth(0), "aerox")
    elegir(pg, botones.nth(1), idx=1)
    manana = (datetime.date.today() + datetime.timedelta(days=1)).isoformat()
    form.locator("input[name=fecha_preferida]").evaluate("(e, v) => { e.value = v; e.dispatchEvent(new Event('input', {bubbles:true})); e.dispatchEvent(new Event('change', {bubbles:true})); }", manana)
    pausa(pg, .8)
    tocar(pg, form.locator("button:not([type=button])").last)
    listo(pg)
    pausa(pg, 2.2)
    e.cerrar()


def esc_confirmar(pw, st):
    e = Escena(pw, "02-confirmar", TALLER, st)
    pg = e.pg
    e.ir("/mi-taller/citas/?estado=abiertas&q=Usuario+de+prueba")
    sub(pg, "Te llega el aviso. <b>Confirmas en un toque</b>")
    pausa(pg, 2)
    bt = pg.locator("button[name=estado][value=confirmada]")
    ver(pg, bt, 260)
    pausa(pg, .6)
    tocar(pg, bt)
    listo(pg)
    pausa(pg, 2.5)
    e.cerrar()


def esc_codigo(pw, st):
    """Clip 3a: el motero muestra el código de su moto. Devuelve el código para el clip 3b."""
    e = Escena(pw, "03a-codigo", MOTERO, st)
    pg = e.pg
    e.ir(f"/garaje/{MOTO_PK}/hoja-de-vida/")
    sub(pg, "Terminas y el motero te muestra su <b>código</b>")
    pausa(pg, 1.5)
    bt = pg.locator("#codigo button")
    ver(pg, bt, 200)
    pausa(pg, .5)
    tocar(pg, bt)
    listo(pg)
    codigo = pg.locator(".hv-codigo").first.inner_text().strip()
    ver(pg, pg.locator(".hv-codigo"), 260)
    pausa(pg, 3)
    e.cerrar()
    return codigo


def esc_servicio(pw, st, codigo):
    e = Escena(pw, "03b-servicio", TALLER, st)
    pg = e.pg
    e.ir("/mi-taller/registrar-servicio/")
    sub(pg, "Lo escribes y <b>registras el servicio</b>")
    pausa(pg, 1.5)
    escribir(pg, pg.locator("input[name=codigo]"), codigo, 140)
    pausa(pg, .5)
    tocar(pg, pg.locator("form:has(input[name=codigo]) button").first)
    listo(pg)
    sub(pg, "Marcas lo que le hiciste y <b>queda verificado</b>")
    pausa(pg, 1.2)
    tareas = pg.locator(".sv-tareas label")
    ver(pg, tareas.first, 220)
    tocar(pg, tareas.nth(0))
    pausa(pg, .4)
    tocar(pg, tareas.nth(1))
    pausa(pg, .6)
    enviar = pg.locator(".sv-enviar")
    ver(pg, enviar, 520)
    tocar(pg, enviar)
    listo(pg)
    pausa(pg, 2.2)
    e.cerrar()
    return e


def esc_hoja(pw, st):
    e = Escena(pw, "04-hoja", MOTERO, st)
    pg = e.pg
    e.ir(f"/garaje/{MOTO_PK}/hoja-de-vida/")
    sub(pg, "Queda en la <b>hoja de vida</b> de su moto")
    pausa(pg, 1.5)
    ver(pg, pg.get_by_role("heading", name="Servicios", exact=True), 200)
    pausa(pg, .6)
    tocar(pg, pg.get_by_role("button", name="Verificados", exact=True))
    pausa(pg, 3)
    e.cerrar()


def esc_resena(pw, st):
    e = Escena(pw, "05-resena", MOTERO, st)
    pg = e.pg
    e.ir(f"/taller/{SLUG}/")
    sub(pg, "Y el motero te deja su <b>reseña</b>")
    pausa(pg, 1.2)
    resumen = pg.locator("#resenas > summary")
    ver(pg, resumen, 220)
    if not pg.locator("#resenas").evaluate("e => e.open"):
        tocar(pg, resumen)
        pausa(pg, .8)
    boton = pg.locator("button[data-abrir=dialogo-resena]")
    ver(pg, boton, 300)
    tocar(pg, boton)
    pausa(pg, 1)
    form = pg.locator("#dialogo-resena form")
    tocar(pg, form.locator("label[for=resena-estrella-5]"))
    pausa(pg, .4)
    escribir(pg, form.locator("textarea[name=comentario]"), "Me cambiaron el aceite rápido y me explicaron todo. Súper recomendados.", 45)
    pausa(pg, .6)
    tocar(pg, form.locator("button:not([type=button])").last)
    listo(pg)
    pausa(pg, 2.2)
    e.cerrar()


def esc_cifras(pw, st):
    e = Escena(pw, "06-cifras", TALLER, st)
    pg = e.pg
    e.ir("/mi-taller/estadisticas/")
    sub(pg, "Ves tus <b>cifras</b>…")
    pausa(pg, 2)
    bajar(pg, 500, 1400)
    pausa(pg, 2)
    e.ir("/mi-taller/cupones/nuevo/")
    sub(pg, "…y creas un <b>cupón</b> para que vuelvan")
    pausa(pg, 1.2)
    f = pg.locator("form:has(input[name=titulo])")
    escribir(pg, f.locator("input[name=titulo]"), "10 % en tu cambio de aceite", 70)
    pausa(pg, .4)
    bajar(pg, 300, 700)
    escribir(pg, f.locator("textarea[name=condiciones]"), "Muestra este cupón al llegar.", 50)
    pausa(pg, .5)
    tocar(pg, f.locator("button:not([type=button])").last)
    listo(pg)
    pausa(pg, 2.2)
    e.cerrar()


def esc_cierre(pw, st):
    tarjeta(pw, "07-cierre", "<div class=tag>Tu taller, a un toque de sus clientes</div><div class=pie>tallerya.co · Registra tu taller gratis</div>", 6)


# ───────────────────────── música (original, generada: sin derechos de autor) ─────────────────────────
def hacer_musica(seg=90, ruta=None):
    """Pista tranquila y amable (C-G-Am-F, 76 bpm): colchón suave + notas sueltas tipo caja de música.
    Obra original generada por este script (síntesis propia): sin derechos de autor."""
    ruta = ruta or CLIPS / "musica.wav"
    sr, bpm = 44100, 76
    pulso = 60 / bpm
    acordes = [(48, [0, 4, 7, 12]), (43, [0, 4, 7, 12]), (45, [0, 3, 7, 12]), (41, [0, 4, 7, 12])]   # C, G, Am, F
    pentatonica = [0, 2, 4, 7, 9]
    n = int(sr * seg)
    buf = [0.0] * n

    def nota(m, t0, dur, amp, ataque, caida):
        f = 440 * 2 ** ((m - 69) / 12)
        i0 = int(t0 * sr)
        for i in range(int(dur * sr)):
            if i0 + i >= n:
                break
            t = i / sr
            env = min(1, t / ataque) * math.exp(-t * caida) * min(1, (dur - t) / .3)
            buf[i0 + i] += amp * env * (math.sin(2 * math.pi * f * t) + .15 * math.sin(4 * math.pi * f * t))

    comp, t = 0, 0.0
    while t < seg:
        raiz, ints = acordes[comp % 4]
        for iv in ints[:3]:
            nota(raiz + 12 + iv, t, pulso * 4 + .4, .06, .6, .15)       # colchón
        nota(raiz - 12, t, pulso * 4, .10, .3, .3)                       # bajo suave
        for k in range(8):                                               # notas sueltas
            if k in (0, 3, 5, 6):
                g = (comp * 3 + k * 2) % 5
                nota(raiz + 24 + pentatonica[g] + (12 if k == 6 else 0), t + k * pulso / 2, 1.4, .11, .006, 2.6)
        t += pulso * 4
        comp += 1
    pico = max(abs(x) for x in buf) or 1
    with wave.open(str(ruta), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, x / pico)) * 30000 * .8)) for x in buf))
    return ruta


# ───────────────────────── montaje ─────────────────────────
def duracion(f):
    r = subprocess.run([ffmpeg(), "-i", str(f)], capture_output=True, text=True, encoding="utf8", errors="replace")
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r.stderr)
    return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])


# Segundos que debe durar cada clip en el video; si el real es más largo se acelera (máx. ×1.8)
OBJETIVO = {"00-portada": 4.5, "01-cita": 11, "02-confirmar": 9, "03a-codigo": 7, "03b-servicio": 14,
            "04-hoja": 8, "05-resena": 11, "06-cifras": 14, "07-cierre": 6}


NARRACION = {
    "00-portada": "TallerYa: un día en tu taller.",
    "01-cita": "Un motero te encuentra en TallerYa. Elige su moto, el servicio, y te pide cita.",
    "02-confirmar": "Te llega la cita. La confirmas con un toque.",
    "03a-codigo": "Cuando terminas, el motero te muestra su código.",
    "03b-servicio": "Lo escribes, marcas lo que hiciste, y el servicio queda verificado.",
    "04-hoja": "Y queda en la hoja de vida de su moto.",
    "05-resena": "Después te deja una reseña. Así, más gente confía en tu taller.",
    "06-cifras": "Mira tus cifras del mes. Y crea un cupón, para que vuelvan.",
    "07-cierre": "Registra tu taller gratis, en tallerya punto co.",
}
VOZ = RAIZ / "herramientas" / "video_demo" / "voces" / "es_MX-claude-high.onnx"   # Piper (local, sin servicios externos)


def narrar(nombre, num=2):
    """Voz neuronal local (Piper) para el clip; devuelve el wav o None si falta la voz."""
    texto = (PORTADAS.get(num) if nombre == '00-portada' and num != 2 else CIERRES.get(num) if nombre == '99-cierre'
             else NARRACION.get(nombre))
    if not texto:
        return None
    mp3 = CLIPS / f"_voz_{nombre}.mp3"
    try:   # voz colombiana natural (edge-tts envía solo el texto del guion a Microsoft)
        subprocess.run([PY, "-X", "utf8", "-m", "edge_tts", "--voice", "es-CO-SalomeNeural", "--rate=+15%",
                        "--text", texto, "--write-media", str(mp3)],
                       check=True, capture_output=True, timeout=60)
        return mp3
    except Exception:
        pass
    if not VOZ.exists():
        return None
    wav = CLIPS / f"_voz_{nombre}.wav"
    subprocess.run([PY, "-m", "piper", "-m", str(VOZ), "-f", str(wav), "--length-scale", "1.05", "--", texto],
                   check=True, capture_output=True)
    return wav


# ───────────────────────── escenas de la serie (videos 1, 3, 4, 5 y 6) ─────────────────────────
MECANICO = "mecanicodomi@prueba.com"


def tour(pw, st, nombre, usuario, paginas):
    """Recorrido simple: por cada (ruta, subtítulo, scroll, segundos) abre la página, subtitula y baja suave."""
    e = Escena(pw, nombre, usuario, st)
    for ruta, texto, y, seg in paginas:
        e.ir(ruta)
        sub(e.pg, texto)
        pausa(e.pg, 1.6)
        if y:
            bajar(e.pg, y, 1500)
        pausa(e.pg, seg)
    e.cerrar()


def portada(titulo, bajada, seg=3.5):
    return lambda pw, st: tarjeta(pw, "00-portada", f"<div class=tag>{titulo}</div><div class=sm>{bajada}</div>", seg)


def cierre(frase, seg=5):
    return lambda pw, st: tarjeta(pw, "99-cierre", f"<div class=tag>{frase}</div><div class=pie>tallerya.co</div>", seg)


def esc_unete(pw, st):
    e = Escena(pw, "10-unete")
    pg = e.pg
    e.ir("/unete/")
    sub(pg, "Escribe los datos de tu <b>taller</b>")
    pausa(pg, 1.2)
    f = pg.locator("form:has(input[name=nombre])")
    escribir(pg, f.locator("input[name=nombre]"), "Taller Los Pinos", 80)
    escribir(pg, f.locator("input[name=responsable]"), "Carlos Ramírez", 70)
    escribir(pg, f.locator("input[name=whatsapp]"), "3001234567", 90)
    sub(pg, "Elige el <b>barrio</b> y tus servicios")
    botones = f.locator(".selector-boton")
    if botones.count() > 1:
        elegir(pg, botones.nth(1), idx=2)
    escribir(pg, f.locator("input[name=direccion]"), "Calle 50 # 40-20", 60)
    checks = f.locator("label:has(input[name=servicios])")
    ver(pg, checks.first, 240)
    for k in range(3):
        tocar(pg, checks.nth(k), .2)
        pausa(pg, .25)
    ok = f.locator("label:has-text('Autorizo')")
    ver(pg, ok, 300)
    tocar(pg, ok, .2)
    pausa(pg, .4)
    sub(pg, "Y <b>envía</b> tu taller. Es gratis")
    env = f.locator("button:not([type=button])").last
    ver(pg, env, 520)
    pausa(pg, .6)
    tocar(pg, env)
    listo(pg)
    pausa(pg, 3)
    e.cerrar()


def esc_solicitud(pw, st):
    e = Escena(pw, "22-solicitudes", MECANICO, st)
    pg = e.pg
    e.ir("/mecanicos/mi-perfil/solicitudes/")
    sub(pg, "Te llegan <b>solicitudes</b> de moteros")
    pausa(pg, 2.2)
    bajar(pg, 380, 1400)
    pausa(pg, 2.5)
    e.cerrar()


def esc_soat(pw, st):
    e = Escena(pw, "30-soat")
    pg = e.pg
    e.ir("/soat/")
    sub(pg, "Pide tu <b>SOAT</b> sin filas")
    pausa(pg, 1.4)
    escribir(pg, pg.locator("input[name=cc]"), "1017123456", 90)
    pausa(pg, .5)
    tocar(pg, pg.get_by_role("button", name=re.compile("ver precio", re.I)))
    listo(pg)
    pausa(pg, 3)
    e.cerrar()


def T(nombre, usuario, ruta, texto, y, seg):
    return lambda pw, st: tour(pw, st, nombre, usuario, [(ruta, texto, y, seg)])


SERIE = [
    (1, "tallerya-en-30-s", [
        ("0", portada("Tu moto y tu taller, en un solo lugar", "TallerYa · Medellín")),
        ("1", T("11-directorio", None, "/talleres/", "Encuentra <b>talleres</b> con reseñas reales", 650, 2.2)),
        ("2", T("12-ficha", MOTERO, f"/taller/{SLUG}/", "Pide tu <b>cita</b> en un toque", 120, 2.6)),
        ("3", T("13-garaje", MOTERO, f"/garaje/{MOTO_PK}/", "Tu moto y su <b>plan de mantenimiento</b>", 700, 2.2)),
        ("9", cierre("Gratis para moteros y talleres", 4.5))]),
    (2, "un-dia-en-tu-taller", "dia"),
    (3, "registra-tu-taller", [
        ("0", portada("Registra tu taller gratis", "En 2 minutos")),
        ("1", esc_unete),
        ("9", cierre("Lo revisamos y apareces en el directorio"))]),
    (4, "mecanico-a-domicilio", [
        ("0", portada("Mecánico a domicilio", "Consigue clientes sin intermediarios")),
        ("1", T("21-registro", None, "/mecanicos/registro/", "Crea tu perfil <b>gratis</b>", 600, 2.2)),
        ("2", esc_solicitud),
        ("3", T("23-ficha", MECANICO, "/mecanicos/mi-perfil/", "Tu ficha <b>verificada</b>", 500, 2.2)),
        ("9", cierre("Cobra lo justo y gana confianza"))]),
    (5, "tu-moto-al-dia", [
        ("0", portada("Tu moto, al día", "Mantenimiento, diagnóstico y despiece")),
        ("1", T("31-plan", MOTERO, f"/garaje/{MOTO_PK}/", "Tu <b>plan de mantenimiento</b> al día", 900, 2.4)),
        ("2", T("32-diagnostico", MOTERO, "/diagnostico/", "<b>Diagnostica</b> qué le pasa a tu moto", 350, 2.4)),
        ("3", T("33-despiece", MOTERO, "/despiece/", "Conoce tu moto <b>pieza por pieza</b>", 500, 2.4)),
        ("4", T("34-hoja", MOTERO, f"/garaje/{MOTO_PK}/hoja-de-vida/", "Su <b>hoja de vida</b>, verificada", 600, 2.4)),
        ("9", cierre("Tu moto, siempre en orden"))]),
    (6, "papeles-y-emergencias", [
        ("0", portada("Papeles y emergencias", "Nada se te pasa")),
        ("1", esc_soat),
        ("2", T("35-emergencias", None, "/emergencias/", "¿Te varaste? <b>Grúas y talleres</b> abiertos", 500, 2.6)),
        ("9", cierre("Papeles al día, tranquilidad total"))]),
]
OBJETIVO.update({"11-directorio": 6, "12-ficha": 5, "13-garaje": 6, "99-cierre": 4.5, "10-unete": 24, "22-solicitudes": 8,
                 "21-registro": 7, "23-ficha": 6, "31-plan": 8, "32-diagnostico": 8, "33-despiece": 8, "34-hoja": 8,
                 "30-soat": 10, "35-emergencias": 8})
NARRACION.update({
    "11-directorio": "Encuentra talleres cerca de ti, con reseñas reales.",
    "12-ficha": "Elige uno y pide tu cita con un toque.",
    "13-garaje": "Guarda tu moto y no olvides ningún mantenimiento.",
    "10-unete": "Escribe el nombre de tu taller y tu WhatsApp. Elige el barrio y tus servicios. Y envía.",
    "21-registro": "Crea tu perfil de mecánico, con tu zona y tu trabajo.",
    "22-solicitudes": "Te llegan solicitudes de moteros cerca de ti. Tú cotizas.",
    "23-ficha": "Y tu ficha queda verificada, para que confíen en ti.",
    "31-plan": "Tu plan de mantenimiento siempre al día.",
    "32-diagnostico": "Cuéntale a TallerYa qué le pasa, y te guía paso a paso.",
    "33-despiece": "Conoce tu moto pieza por pieza.",
    "34-hoja": "Y guarda su hoja de vida, con cada servicio verificado.",
    "30-soat": "Pide tu SOAT sin filas. Pones tu cédula, y ves el precio.",
    "35-emergencias": "¿Te varaste? Encuentra grúas y talleres abiertos ahora.",
})
PORTADAS = {1: "Tu moto y tu taller, en un solo lugar.", 3: "Registra tu taller gratis, en dos minutos.",
            4: "Mecánico a domicilio. Consigue clientes sin intermediarios.", 5: "Tu moto, al día.",
            6: "Papeles y emergencias. Nada se te pasa."}
CIERRES = {1: "TallerYa. Gratis para moteros y talleres.", 3: "Lo revisamos, y tu taller aparece en el directorio.",
           4: "Cobra lo justo y gana confianza, en tallerya punto co.", 5: "TallerYa. Tu moto, siempre en orden.",
           6: "Papeles al día, tranquilidad total. En tallerya punto co."}


def usar_video(num, slug):
    global CLIPS
    CLIPS = CLIPS_BASE / f"{num:02d}-{slug}"
    CLIPS.mkdir(parents=True, exist_ok=True)


def montar(num=2, slug="un-dia-en-tu-taller"):
    usar_video(num, slug)
    clips = sorted(p for p in CLIPS.glob("*.webm"))
    if not clips:
        sys.exit("No hay clips.")
    ff, filtros, ent, salen = ffmpeg(), [], [], []
    for i, c in enumerate(clips):
        rec = float((c.with_suffix(".recorte")).read_text()) if c.with_suffix(".recorte").exists() else 0
        ent += ["-ss", f"{rec:.2f}", "-i", str(c)]
        real = max(.5, duracion(c) - rec)
        f = min(1.8, max(1.0, real / OBJETIVO.get(c.stem, real)))
        print(f"  {c.stem}: {real:.1f} s -> x{f:.2f}")
        salen.append((c.stem, real / f))
        filtros.append(f"[{i}:v]setpts=PTS/{f:.3f},crop=540:960:0:0,scale=1080:1920:flags=lanczos,fps=30,setsar=1,fade=t=in:d=0.25,format=yuv420p[v{i}]")
    union = "".join(f"[v{i}]" for i in range(len(clips))) + f"concat=n={len(clips)}:v=1:a=0[v]"
    tmp = CLIPS / "_mudo.mp4"
    subprocess.run([ff, "-y", "-loglevel", "error", *ent, "-filter_complex", ";".join(filtros + [union]), "-map", "[v]",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "25", "-pix_fmt", "yuv420p", str(tmp)], check=True)
    total = duracion(tmp)
    musica = hacer_musica(total + 1)
    (SALIDA / "serie").mkdir(exist_ok=True)
    salida = SALIDA / "serie" / f"{num:02d}-{slug}.mp4"
    voces, t0 = [], 0.0
    for nombre, dur in salen:
        wav = narrar(nombre, num)
        if wav:
            largo = duracion(wav)
            voces.append((wav, t0 + .5, max(1.0, largo / max(.5, dur - .8))))   # factor de atempo si no cabe
        t0 += dur
    entradas = ["-i", str(tmp), "-i", str(musica)]
    partes = [f"[1:a]lowpass=f=3000,aecho=0.8:0.6:120|240:0.25|0.15,volume={'.28' if voces else '.6'},afade=t=in:d=1,afade=t=out:st={total-2:.1f}:d=2[m]"]
    mezcla = ["[m]"]
    for i, (wav, ini, at) in enumerate(voces):
        entradas += ["-i", str(wav)]
        partes.append(f"[{i+2}:a]atempo={min(1.4, at):.3f},adelay={int(ini*1000)}|{int(ini*1000)},volume=1.6[v{i}]")
        mezcla.append(f"[v{i}]")
    partes.append("".join(mezcla) + f"amix=inputs={len(mezcla)}:duration=first:normalize=0,alimiter=limit=0.95[a]")
    subprocess.run([ff, "-y", "-loglevel", "error", *entradas, "-filter_complex", ";".join(partes), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", f"{total:.2f}", "-movflags", "+faststart", str(salida)], check=True)
    print(f"Listo: {salida} ({total:.0f} s, {salida.stat().st_size/1e6:.1f} MB)")


# ───────────────────────── principal ─────────────────────────
def video_dia(pw, st, quiero):
    todas = [("0", esc_portada), ("1", esc_cita), ("2", esc_confirmar), ("3", None), ("4", esc_hoja), ("5", esc_resena),
             ("6", esc_cifras), ("7", esc_cierre)]
    for n, fn in todas:
        if quiero and n not in quiero:
            continue
        print("Escena", n, flush=True)
        if n == "3":
            esc_servicio(pw, st, esc_codigo(pw, st))
        else:
            fn(pw, st)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", help="números de video (p. ej. 3,4); sin él, toda la serie")
    ap.add_argument("--escena", help="solo esas escenas del video (p. ej. 1,3)")
    ap.add_argument("--montar", action="store_true")
    ap.add_argument("--sin-datos", action="store_true", help="no reinicia los datos demo")
    ap.add_argument("--sin-montar", action="store_true")
    a = ap.parse_args()
    CLIPS_BASE.mkdir(parents=True, exist_ok=True)
    nums = {int(x) for x in a.video.split(",")} if a.video else {n for n, _, _ in SERIE}
    if a.montar:
        for n, slug, _ in SERIE:
            if n in nums:
                montar(n, slug)
        return
    import urllib.request
    try:
        urllib.request.urlopen(BASE, timeout=5)
    except Exception:
        sys.exit("El servidor local no responde en :8001 (preview «tallerya»).")
    if not a.sin_datos and not a.escena:
        r = manage("preparar_demo_prueba")
        if r.returncode:
            sys.exit(r.stderr[-800:])
    from playwright.sync_api import sync_playwright
    quiero = set(a.escena.split(",")) if a.escena else None
    pwd = clave()
    with sync_playwright() as pw:
        st = {u: iniciar_sesion(pw, u, pwd) for u in (MOTERO, TALLER, MECANICO)}
        for n, slug, escenas in SERIE:
            if n not in nums:
                continue
            usar_video(n, slug)
            print(f"== Video {n}: {slug}", flush=True)
            if escenas == "dia":
                video_dia(pw, st, quiero)
            else:
                for k, fn in escenas:
                    if quiero and k not in quiero:
                        continue
                    print("Escena", k, flush=True)
                    fn(pw, st)
            if not a.sin_montar:
                montar(n, slug)


if __name__ == "__main__":
    main()
