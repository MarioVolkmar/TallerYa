"""Arma motor/datos/nmax-fig23.json (rueda trasera NMAX 155) desde la copia remapeada de nmax-fig21.
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig23.py"""
import json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig23"
d = json.loads((D / f"{L}.remap.json").read_text(encoding="utf-8"))
esq = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
for k in ("moto", "figura", "catalogo", "intervalos", "refsFigura"):
    d[k] = esq[k]
d.get("v2", {}).pop("deriva", None)
d["hermana"] = "nmax-fig21"

# ---------- piezas ----------
P = {p["id"]: p for p in d["piezas"] if not p["id"].startswith("x")}
P["6"] = {"id": "6", "n": "6", "comun": "tuerca", "p": {"r": 14, "alto": 10, "x": 560, "y": 250}, "anc": [560, 250], "et": [44, 34], "vis": "arm"}
orden = ["1", "2", "3", "3b", "3c", "4", "5", "6"]
d["piezas"] = [P[i] for i in orden]

# ---------- fichas ----------
F = {n: f for n, f in d["fichas"].items() if not n.startswith("x")}
d["fichas"] = F
for n, f in F.items():
    e = esq["fichas"][n]
    f["cat"], f["codigo"], f["certeza"] = e["cat"], e["codigo"], e["certeza"]

def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision,
                porque=porque, dif=dif, cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}, **cd))

ficha("1", "Rin trasero",
      "La rueda de aluminio fundido de 13 pulgadas, para llanta sin cámara. Su cubo tiene estrías que encajan en el eje de la transmisión (fig. 13): no lleva rodamientos propios. En el cubo van el disco (fig. 24) y el [[2|rotor del sensor]].",
      "Recibe la fuerza del motor por las estrías y la lleva a la [[4|llanta]].",
      ["Golpe o juego al acelerar y soltar.", "Vibra a cierta velocidad.", "La llanta pierde aire sin hueco visible."],
      [["desgaste", "Con la tuerca floja o las estrías secas, las estrías se gastan y toman juego."], ["golpe", "Un hueco a velocidad le tuerce o le raja el borde."]],
      "cambia", "Se mide el descentramiento con un comparador (límite en el manual de servicio). Torcido, rajado o con las estrías gastadas va nuevo; si las del eje también están gastadas, el eje se cambia (fig. 13).",
      "taller", "Revisa que no esté torcido ni golpeado cada 6.000 km o 6 meses y después de un hueco fuerte.",
      ["Tuerca floja → estrías con juego → golpe al acelerar y rin que se gasta por dentro."], ["4", "6", "2"], {"cuando": "ok"})
ficha("2", "Rotor del sensor del ABS",
      "El anillo de acero con ventanas que va atornillado al cubo de la rueda trasera con tres [[3|tornillos]].",
      "El sensor del ABS, fijo junto a la rueda, cuenta sus ventanas al pasar: así la unidad del ABS sabe a qué velocidad gira la rueda trasera.",
      ["Se enciende la luz del ABS.", "El ABS actúa sin necesidad o no actúa."],
      [["golpe", "Un golpe o una rueda mal montada lo tuerce y roza el sensor."], ["suciedad", "Barro o limalla pegada en las ventanas falsea la lectura."]],
      "repara", "Se limpia; si está torcido, rajado o le falta una ventana, va nuevo: no se endereza. La luz del ABS también puede ser el sensor o su cable (otra lámina).",
      "media", "Míralo cada vez que laves la moto o saques la rueda; si se prende la luz del ABS, revísalo primero.",
      ["Rotor torcido → el sensor lee mal → luz del ABS encendida y frenada sin ABS."], ["3", "1"], {})
ficha("3", "Tornillos del rotor",
      "Los tres tornillos pequeños que sujetan el [[2|rotor del sensor]] al cubo.",
      "Lo mantienen plano y centrado frente al sensor.",
      ["El rotor se mueve o suena.", "Luz del ABS encendida."],
      [["vibracion", "Se aflojan si se arman sin el apriete."], ["maluso", "Se barren con una punta que no es la del tornillo."]],
      "cambia", "Si la cabeza está barrida, van nuevos; se aprietan en cruz al torque del manual de servicio.",
      "media", "Revísalos cuando saques la rueda.",
      ["Tornillo flojo → rotor torcido → el ABS lee mal."], ["2"], {})
ficha("4", "Llanta trasera",
      "La llanta 130/70-13 M/C 63P, sin cámara (en el manual de la versión 2022: IRC SS-560R).",
      "Lleva la fuerza del motor al piso, agarra al frenar y sella el aire contra el [[1|rin]].",
      ["Pierde aire de a poco.", "Dibujo gastado en el centro o cuarteado.", "La cola se siente floja en las curvas."],
      [["desgaste", "Es la que más se gasta: empuja y frena; con el sol se cuartea."], ["maluso", "Rodar con poca presión la calienta y la gasta de lado."]],
      "cambia", "Un pinchazo pequeño en la banda se repara por dentro; en el costado no. Con el dibujo a 1,0 mm va nueva, y adelante y atrás deben ser de la misma marca y diseño.",
      "taller", "Presión y dibujo antes de salir: 36 psi (250 kPa) en frío.",
      ["Poca presión → la llanta se calienta y se gasta de lado → agarra menos al frenar."], ["1", "5"], {"cuando": "ok"})
ficha("5", "Válvula de la llanta",
      "La válvula de caucho que va en el [[1|rin]], por donde se infla la [[4|llanta]] sin cámara.",
      "Deja entrar el aire y lo retiene; la tapa la protege del polvo.",
      ["La llanta pierde aire sin hueco a la vista.", "Burbujas en la válvula con agua y jabón."],
      [["desgaste", "El caucho se raja con el sol y los años."], ["suciedad", "Sin tapa, el polvo deja el gusanillo abierto."]],
      "cambia", "Si fuga el gusanillo (el núcleo de adentro), se cambia solo el gusanillo; si el caucho está rajado, va nueva y hay que bajar la llanta del rin.",
      "taller", "Cámbiala cada vez que cambies la llanta.",
      ["Válvula rajada → la llanta pierde aire → rueda con poca presión."], ["4", "1"], {})
ficha("6", "Tuerca de la rueda",
      "La tuerca autoblocante grande (con un anillo que la frena) que sujeta el [[1|rin]] en la punta del eje de la transmisión.",
      "Aprieta el cubo contra el tope del eje para que las estrías no tengan juego.",
      ["Golpe al acelerar y soltar.", "La tuerca gira sin esfuerzo al aflojarla."],
      [["maluso", "Reusada pierde el freno y se puede aflojar."], ["vibracion", "Sin el apriete se afloja y las estrías se golpean."]],
      "cambia", "Va nueva cada vez que se quita y se aprieta al torque del manual de servicio, con la rueda frenada.",
      "media", "Nueva cada vez que saques la rueda.",
      ["Tuerca floja → estrías con juego → el cubo y el eje se gastan."], ["1"], {})

# ---------- grupos y pasos ----------
d["v2"]["grupos"] = [
    {"id": "rueda", "nombre": "Rin y tuerca", "corto": "Rin", "piezas": ["1"],
     "torn": [{"nombre": "Tuerca de la rueda", "corto": "Tuerca", "ids": ["6"], "cant": 1}], "pasos": [0, 1]},
    {"id": "rotor", "nombre": "Rotor del sensor del ABS", "corto": "Rotor", "piezas": ["2"],
     "torn": [{"nombre": "Tornillos del rotor", "corto": "Tornillos", "ids": ["3", "3b", "3c"], "cant": 3}], "pasos": [2], "marca": [500, 300]},
    {"id": "llanta", "nombre": "Llanta y válvula", "corto": "Llanta", "piezas": ["4", "5"], "torn": [], "pasos": [3], "marca": [672, 352]},
]
d["pasos"] = [
    {"m": {"6": [200, 110]},
     "t": "<b>Brazo fuera y tuerca.</b> Moto en el gato central y un bloque firme bajo el motor. Quita el escape (fig. 9) y el brazo trasero (fig. 17). Sujeta la rueda con un bloqueador y quita la [[6|tuerca]]."},
    {"m": {"1": [-2, -1]},
     "t": "<b>Rueda.</b> Saca el [[1|rin]] derecho de las estrías del eje, sin golpear el disco ni el rotor. Al armar: estrías limpias con grasa, tuerca nueva al torque del manual, brazo y cáliper puestos y bombea el freno."},
    {"m": {"2": [60, 170], "3": [60, 188], "3b": [44, 161], "3c": [76, 161]},
     "t": "<b>Rotor del sensor.</b> Solo si está torcido o lo cambias: quita los tres [[3|tornillos]] y el [[2|rotor]]. Al armar: limpio, plano y con los tornillos en cruz al torque del manual; torcido, el ABS marca falla."},
    {"m": {"4": [260, 170], "5": [-40, -26]},
     "t": "<b>Llanta y válvula.</b> En la desmontadora, saca la [[4|llanta]] sin rayar el borde del [[1|rin]]; cambia la [[5|válvula]] si está rajada. Al armar: flecha de giro hacia adelante, balanceo y 36 psi en frío."},
]
d["sujeta"] = {"6": ["1"], "3": ["2"], "1": ["4"], "4": ["5"]}
d["nombres"] = {n: F[n]["nombre"] for n in F}
d["ordenChips"] = ["6", "1", "2", "3", "4", "5"]
d["ocultas"] = ["3"]

# ---------- cómo funciona y cadenas ----------
d["funciona"]["pasos"] = [
    {"t": "<b>1 · El eje sale de la caja.</b> La correa y los engranajes de la transmisión (fig. 12 y 13) hacen girar el eje que sale por el centro de la rueda. Ese eje es el que mueve todo: la rueda no tiene motor propio.", "s": {"eje": True, "vel": 15}},
    {"t": "<b>2 · Las estrías arrastran la rueda.</b> El cubo del [[1|rin]] tiene estrías que encajan en las del eje: los dos giran juntos. La [[6|tuerca]] aprieta el cubo contra el tope para que no haya juego.", "s": {"eje": True, "cubo": True, "estr": True, "vel": 30}},
    {"t": "<b>3 · El brazo sostiene la punta.</b> Por fuera de la tuerca, el rodamiento del brazo trasero (fig. 17) sostiene la punta del eje: así el eje no trabaja solo desde la caja.", "s": {"eje": True, "cubo": True, "brazo": True, "vel": 30}},
    {"t": "<b>4 · El sensor del ABS.</b> El [[2|rotor]] va atornillado al cubo y gira con la rueda; el sensor, fijo, cuenta sus ventanas. Así el ABS sabe a qué velocidad gira la rueda trasera y afloja el freno si se va a bloquear.", "s": {"eje": True, "cubo": True, "vel": 60}},
    {"t": "<b>5 · La llanta lleva la carga.</b> Atrás va casi todo el peso y toda la fuerza: por eso la [[4|llanta]] trasera pide 36 psi en frío, más que la de adelante, y es la que más se gasta.", "s": {"eje": True, "cubo": True, "llanta": True, "vel": 40}},
]
d["cadenas"] = [
    {"t": "Tuerca floja", "p": [["6", "La tuerca queda sin su apriete o se reusa sin el freno."], ["1", "Las estrías del cubo golpean contra las del eje en cada acelerada y se gastan."], ["4", "La rueda toma juego: suena al acelerar y la llanta se gasta dispareja."]]},
    {"t": "Rotor del sensor golpeado", "p": [["2", "Un golpe tuerce el rotor o se le pega barro."], ["3", "El golpe también afloja sus tornillos y el rotor bambolea frente al sensor."], ["1", "El ABS lee mal la velocidad de la rueda: se prende su luz y frenas sin ABS."]]},
    {"t": "Llanta con poca presión", "p": [["5", "La válvula se raja con el sol y pierde aire de a poco."], ["4", "La llanta trabaja aplastada: se calienta, se gasta de lado y agarra menos."], ["1", "En un hueco, el borde del rin pega contra el piso y se tuerce."]]},
]

# ---------- página ----------
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · NMAX 155 · fig. 23",
               "titulo": "Rueda trasera · Yamaha NMAX 155",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la fig. 23 del catálogo Yamaha (BBE4). El disco y el cáliper van en la fig. 24; el eje, en la fig. 13."}
d["visor"] = {"titulo": "Rueda trasera", "sub": "Fig. 23 · 6 piezas · dibujo TallerYa"}
d["textos"].update(
    pestanasAria="Qué ver de la rueda trasera",
    laminaAria="Dibujo de la rueda trasera de la NMAX 155, con el rin, la llanta, el rotor del sensor del ABS y la tuerca. Cada grupo abre sus piezas.",
    introFunciona="El eje de la transmisión arrastra la rueda por las estrías; el brazo sostiene la punta y el rotor le cuenta al ABS la velocidad.",
    introCadenas="Una tuerca floja, un rotor golpeado o poca presión terminan en estrías gastadas, un ABS ciego o un rin torcido.",
    introCuando="Lo que pide el manual para la llanta y el rin.")
d["textoArmado"] = "Armado, desde el lado de la tuerca: el rin de aleación con su llanta, el rotor del sensor del ABS en el cubo y la tuerca en la punta del eje. Detrás, la caja de la transmisión. Toca un grupo para ver sus piezas."
OK = '<span class="esq-s-ok">Seguro</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"
d["cuando"] = [
    {"que": "Llanta trasera", "cuando": "Presión y dibujo <b>antes de salir</b>: 36 psi (250 kPa) en frío, con una o dos personas; nueva con el dibujo a 1,0 mm.", "fuente": f"{PROP}, «Neumáticos» (p. 9-20 y 9-21) {OK}"},
    {"que": "Rin trasero", "cuando": "Que no esté descentrado ni dañado: cada 6.000 km o 6 meses.", "fuente": f"{PROP}, cuadro de mantenimiento (p. 9-5, fila 9 «Ruedas») {OK}"},
]
d["fuentes"] = {
    "seguro": ["Números, nombres, cantidades y códigos: catálogo de partes Yamaha NMAX 155 2024 (BBE4, Colombia), fig. 23 «Rear wheel».",
               f"Llanta 130/70-13 M/C 63P sin cámara, 36 psi (250 kPa) en frío con una o dos personas y dibujo mínimo 1,0 mm (p. 9-20 y 9-21); ruedas cada 6.000 km o 6 meses (p. 9-5); rotor del sensor de la rueda trasera (p. 6-12): {PROP}."],
    "aproximado": ["Dibujo simplificado desde el lado de la tuerca (el derecho, porque el eje sale de la caja de la izquierda); las piezas comunes se ven de frente.",
                   "Orden del desarme (escape y brazo antes de la tuerca) y cómo se frena la rueda para aflojarla: práctica de taller y el plano de la fig. 17 (no hay manual de servicio de la NMAX en la carpeta).",
                   "Torques de la tuerca y de los tornillos del rotor y límite del rin: sin dato (manual de servicio).",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": ["Catálogo de partes Yamaha NMAX 155 2024 (BBE4, Colombia), fig. 23 (y fig. 13 y 17 de contexto).", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torques de la tuerca de la rueda y de los tornillos del rotor y límite de descentramiento del rin: no hay manual de servicio de la NMAX.",
                   "Orden del desarme sin manual de servicio (escape, cáliper, sensor y brazo antes de la tuerca). Defecto en otra lámina: el cáliper trasero va del lado derecho, en el brazo (fig. 17), y nmax-fig24 dice lado izquierdo: corregir nmax-fig24.",
                   "La llanta no tiene tarea en garaje/intervalos/yamaha_nmax_155.json (se usa el manual del propietario).",
                   "Catálogo: la fase pasó del doble (8 min) por buscar datos en el manual del propietario, que sirvió también para la fig. 21."]
d["v2"]["con3d"] = []
d["v2"]["inicio"] = "Piezas de la rueda trasera"
for k in ("kits",):
    d.pop(k, None)

(D / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------- arte ----------
A = D / f"{L}-arte.js"
base = D / f"{L}-arte.base.js"
if not base.exists():
    base.write_text(A.read_text(encoding="utf-8"), encoding="utf-8")
a = base.read_text(encoding="utf-8")
a = re.sub(r"/\* Arte de la figura 21.*?\*/", "/* Arte de la figura 23 de la Yamaha NMAX 155 (rueda trasera): dibujos propios de TallerYa, desde la rueda delantera (fig. 21).\n   Vista desde el lado de la tuerca (derecho), en «caballera»: la profundidad va hacia arriba a la derecha (vector B); la caja de la transmisión queda detrás. */", a, flags=re.S)
caja = '''function arteHorquilla(){
  return `<g opacity=".8"><path d="M340 196 Q340 168 372 166 L560 176 Q600 182 600 226 L600 290 Q598 318 566 320 L372 316 Q340 314 340 286 Z" fill="#20272b" stroke="#4b555a" stroke-width="1.5"/>
    <path d="M360 186 L560 194" stroke="#4b555a" stroke-width="2" fill="none"/>
    <text x="338" y="158" fill="#7c878c" font-size="15" font-family="Barlow, sans-serif">Caja (fig. 13)</text></g>`;
}'''
a = re.sub(r"function arteHorquilla\(\)\{.*?\n\}", lambda _: caja, a, count=1, flags=re.S)
fn = r'''const FN_SVG=`<svg id="fn" viewBox="0 0 900 440" role="img" aria-labelledby="fnTit">
  <title id="fnTit">Corte de la rueda trasera por el eje: el eje sale de la caja de la transmisión y arrastra el cubo por las estrías; la tuerca aprieta el cubo y el rodamiento del brazo trasero sostiene la punta. A la derecha, el rotor del sensor gira con el cubo y el sensor le manda al ABS la velocidad de la rueda.</title>
  <style>
    @keyframes esqrdgira{to{transform:rotate(360deg)}}
    @keyframes esqrdflujo{to{stroke-dashoffset:-24}}
    .esq-rd-gira{transform-box:fill-box;transform-origin:center;animation:esqrdgira 2.4s linear infinite}
    .esq-rd-flujo{stroke-dasharray:10 14;animation:esqrdflujo .7s linear infinite}
    .esq-rd-quieto .esq-rd-gira,.esq-rd-quieto .esq-rd-flujo{animation-play-state:paused}
    #fn .esq-rd-gc{transition:fill .4s,opacity .4s}
    @media(max-width:700px){#rd-der{transform:translate(-470px,440px)}}
    @media(prefers-reduced-motion:reduce){.esq-rd-gira,.esq-rd-flujo{animation:none!important}}
  </style>
  <text class="esq-fn-et esq-claro" x="14" y="28">Corte por el eje</text>
  <!-- caja de la transmisión (contexto, izquierda) -->
  <rect id="rd-caja" class="esq-rd-gc" x="20" y="120" width="64" height="200" rx="8" fill="#2a3135" stroke="#4b555a"/>
  <text class="esq-fn-et" x="14" y="346">Caja</text>
  <!-- rueda: brazos, rin y llanta en corte -->
  <g id="rd-gira-rueda" class="esq-rd-gc" opacity=".85">
    <rect x="228" y="70" width="34" height="84" fill="#7d868b"/><rect x="228" y="286" width="34" height="84" fill="#7d868b"/>
    <path d="M196 70 L294 70 L302 52 L188 52 Z M196 370 L294 370 L302 388 L188 388 Z" fill="#9aa3a8" stroke="#3a4246"/>
    <path id="rd-llanta" class="esq-rd-gc" d="M188 52 Q245 -2 302 52 Z M188 388 Q245 442 302 388 Z" fill="#1d2123" stroke="#4a4f52"/>
  </g>
  <!-- cubo con estrías (gira con el eje) -->
  <path id="rd-cubo" class="esq-rd-gc" d="M110 152 L370 152 L370 205 L110 205 Z M110 235 L370 235 L370 288 L110 288 Z" fill="#8a9398" stroke="#2e3538" stroke-width="1.5"/>
  <g id="rd-estr">${Array.from({length:16},(_,k)=>`<rect class="esq-rd-gc esq-rd-e" x="${120+k*15}" y="205" width="8" height="5" fill="#5d666b"/><rect class="esq-rd-gc esq-rd-e" x="${120+k*15}" y="230" width="8" height="5" fill="#5d666b"/>`).join("")}</g>
  <path id="rd-flujo" class="esq-rd-flujo" d="M118 160 L362 160 M118 280 L362 280" stroke="${RD}" stroke-width="4" fill="none" opacity="0"/>
  <!-- eje de la transmisión (gira) -->
  <rect id="rd-eje" class="esq-rd-gc" x="60" y="210" width="400" height="20" rx="4" fill="#c9cfd2" stroke="#3a4246"/>
  <rect id="rd-pest" class="esq-rd-gc" x="102" y="150" width="8" height="40" fill="#7d868b"/>
  <!-- tuerca -->
  <path id="rd-tuerca" class="esq-rd-gc" d="M372 198 L392 198 L392 242 L372 242 Z" fill="#b9c0c4" stroke="#3a4246"/>
  <!-- brazo trasero con su rodamiento (quieto) -->
  <rect id="rd-brazo" class="esq-rd-gc" x="404" y="70" width="52" height="200" rx="6" fill="#2a3135" stroke="#4b555a"/>
  <g id="rd-rod"><rect class="esq-rd-gc esq-rd-pext" x="412" y="194" width="36" height="9" fill="#6c7479"/><rect class="esq-rd-gc esq-rd-pext" x="412" y="237" width="36" height="9" fill="#6c7479"/>
    <circle cx="430" cy="206" r="4" fill="#e3e7e9"/><circle cx="430" cy="234" r="4" fill="#e3e7e9"/></g>
  <text class="esq-fn-et" x="404" y="300">Brazo</text>
  <text class="esq-fn-et" x="300" y="350">Eje</text>
  <text class="esq-fn-et" x="150" y="140">Estrías</text>
  <text id="rd-psi" class="esq-fn-et esq-claro" x="320" y="34" opacity="0">36 psi</text>
  <text class="esq-fn-et" x="94" y="410">Gira</text><rect x="64" y="396" width="22" height="16" fill="${RD}"/>
  <text class="esq-fn-et" x="190" y="410">Quieto</text><rect x="160" y="396" width="22" height="16" fill="${QU}"/>
  <g id="rd-der">
    <rect x="490" y="12" width="400" height="420" rx="10" fill="#161b1e" stroke="#2b3135"/>
    <text class="esq-fn-et esq-claro" x="504" y="40">Sensor del ABS</text>
    <g class="esq-rd-gira" id="rd-anillo"><circle cx="590" cy="150" r="58" fill="none" stroke="#7d868b" stroke-width="14"/>
      ${Array.from({length:24},(_,k)=>{const t=rad(k*15);return `<rect x="${f(590+58*Math.cos(t)-3)}" y="${f(150+58*Math.sin(t)-5)}" width="6" height="10" fill="#1b2023" transform="rotate(${k*15+90} ${f(590+58*Math.cos(t))} ${f(150+58*Math.sin(t))})"/>`}).join("")}</g>
    <g id="rd-pinon"><rect x="652" y="128" width="40" height="44" rx="6" fill="#2c3236" stroke="#9aa3a8"/><circle cx="660" cy="150" r="5" fill="#f08a24"/></g>
    <path id="rd-cable" class="esq-rd-flujo" d="M672 172 C672 260 720 300 760 318" stroke="#c9cfd2" stroke-width="5" fill="none"/>
    <circle cx="800" cy="330" r="72" fill="#0f1315" stroke="#5a6266" stroke-width="3"/>
    ${[0,1,2,3,4,5,6].map(i=>{const a=(210-i*40)*Math.PI/180;return `<line x1="${f(800+58*Math.cos(a))}" y1="${f(330-58*Math.sin(a))}" x2="${f(800+66*Math.cos(a))}" y2="${f(330-66*Math.sin(a))}" stroke="#c9cfd2" stroke-width="2"/>`}).join("")}
    <line id="rd-aguja" x1="800" y1="330" x2="800" y2="272" stroke="${RD}" stroke-width="4" stroke-linecap="round" transform="rotate(-120 800 330)"/>
    <circle cx="800" cy="330" r="6" fill="#c9cfd2"/>
    <text class="esq-fn-et esq-claro" id="rd-kmh" x="504" y="300">0 km/h</text>
    <text class="esq-fn-et" x="504" y="338">Señal al ABS</text>
    <text class="esq-fn-et" x="504" y="410">Las ventanas giran con el cubo</text>
  </g>
</svg>`;
function fnAplicar(s,$){
  const svg=$("rd-aguja")&&$("rd-aguja").ownerSVGElement; if(!svg)return;
  svg.classList.toggle("esq-rd-quieto",!s.vel);
  const pinta=(e,c,on)=>{if(!e)return;if(!e.dataset.f)e.dataset.f=e.getAttribute("fill");e.setAttribute("fill",on?c:e.dataset.f)};
  pinta($("rd-eje"),RD,s.eje); pinta($("rd-cubo"),"#c98a4a",s.cubo); pinta($("rd-pest"),RD,s.cubo); pinta($("rd-tuerca"),RD,s.cubo);
  svg.querySelectorAll(".esq-rd-e").forEach(e=>pinta(e,"#f3d27a",s.estr));
  pinta($("rd-brazo"),QU,s.brazo); svg.querySelectorAll(".esq-rd-pext").forEach(e=>pinta(e,QU,s.brazo));
  pinta($("rd-llanta"),RD,s.llanta); $("rd-psi").style.opacity=s.llanta?1:0;
  $("rd-flujo").style.opacity=s.cubo?1:0;
  const v=s.vel||0; $("rd-aguja").setAttribute("transform",`rotate(${f(-120+v*2)} 800 330)`); $("rd-kmh").textContent=v+" km/h";
}
'''
i, j = a.index("const FN_SVG=`"), a.index("return {defs")
a = a[:i] + fn + a[j:]
A.write_text(a, encoding="utf-8")

for c in ([sys.executable, str(M / "separar_numeros.py"), str(D / f"{L}.json"), "--escribir"],
          [sys.executable, str(M / "aplicar_hallazgos.py"), "--reaplicar", L]):
    if c[-1] == L and not (D / f"{L}.hallazgos.json").exists():
        continue
    r = subprocess.run(c, capture_output=True, text=True, encoding="utf-8")
    print((r.stdout + r.stderr).strip()[-300:])
for p in d["pasos"] + d["funciona"]["pasos"]:
    t = re.sub(r"\[\[[^|]+\|([^\]]+)\]\]", r"\1", re.sub("<[^>]+>", "", p["t"]))
    if len(t) > 250: print("paso largo", len(t), t[:40])
