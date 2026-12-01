"""Arma motor/datos/nmax-fig21.json (rueda delantera NMAX 155) desde la copia remapeada de crypton-rueda-delantera.
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig21.py"""
import json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig21"
d = json.loads((D / f"{L}.remap.json").read_text(encoding="utf-8"))
esq = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
for k in ("moto", "figura", "catalogo", "intervalos", "refsFigura"):
    d[k] = esq[k]
d.get("v2", {}).pop("deriva", None)
d["hermana"] = "crypton-rueda-delantera"

# ---------- piezas ----------
P = {p["id"]: p for p in d["piezas"]}
for x in ("x6", "x11"):
    P.pop(x, None)
P["3b"] = {"id": "3b", "n": "3", "comun": "reten", "p": {"r": 14, "ri": 8, "x": 592.0, "y": 229.5}, "anc": [592.0, 229.5], "et": [0, -26], "vis": "exp", "oculto": True}
P["9b"] = {"id": "9b", "n": "9", "comun": "buje", "p": {"r": 11, "ri": 7, "largo": 14, "x": 596.0, "y": 227.0}, "anc": [596.0, 227.0], "et": [0, -26], "vis": "exp", "oculto": True}
P["5"] = {"id": "5", "n": "5", "arte": "arteRotor", "args": [560, 250], "anc": [527, 231], "et": [-52, -40], "vis": "arm"}
tor = [("6", 560, 280), ("6b", 534, 235), ("6c", 586, 235)]
for i, x, y in tor:
    P[i] = {"id": i, "n": "6", "comun": "tornillo", "p": {"cabeza": 6, "largo": 10, "d": 5, "x": x, "y": y}, "anc": [x, y], "et": [0, -22], "vis": "exp", "oculto": True}
P["8"] = {"id": "8", "n": "8", "arte": "arteValvula", "args": [477, 202], "anc": [477, 202], "et": [-40, -30], "vis": "arm"}
P["2"]["anc"] = [578.0, 238.5]
orden = ["4b", "3b", "9b", "12", "11", "2", "4", "3", "1", "5", "6", "6b", "6c", "7", "8", "9", "10"]
d["piezas"] = [P[i] for i in orden]

# ---------- fichas ----------
F = d["fichas"]
for x in ("x6", "x11"):
    F.pop(x, None)
for n in ("5", "6", "8"):
    F[n] = dict(esq["fichas"][n])
for n, f in F.items():
    e = esq["fichas"][n]
    f["cat"], f["codigo"], f["certeza"] = e["cat"], e["codigo"], e["certeza"]

def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision,
                porque=porque, dif=dif, cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}, **cd))

ficha("1", "Rin delantero",
      "La rueda de aluminio fundido de 13 pulgadas, para llanta sin cámara: en el centro lleva el cubo con los [[4|rodamientos]]; a un lado va el disco del freno (fig. 22) y en el cubo, el [[5|rotor del sensor]].",
      "Sostiene la [[7|llanta]] y sella el aire con ella. Gira sobre los rodamientos alrededor del [[10|eje]].",
      ["Vibra el manubrio a cierta velocidad.", "La llanta pierde aire sin hueco visible.", "Con la rueda en el aire, la llanta cabecea al girarla."],
      [["golpe", "Un hueco a velocidad le tuerce o le raja el borde."], ["maluso", "Desmontar la llanta con palancas raya el borde y deja fuga."]],
      "cambia", "Se mide el descentramiento radial y de lado con un comparador; el límite está en el manual de servicio. Si pasa, o si está rajado, va nuevo: un rin de aluminio no se endereza a martillo.",
      "taller", "Revisa que no esté torcido ni golpeado cada 6.000 km o 6 meses y después de un hueco fuerte.",
      ["Hueco a velocidad → rin torcido → vibra y la llanta pierde aire."], ["7", "4", "5"], {"cuando": "ok"})
ficha("2", "Separador de los rodamientos",
      "El tubo de acero que va por dentro del cubo, entre los [[4|rodamientos]].",
      "Recibe el apriete de la [[11|tuerca]] para que las pistas de adentro no se junten y los rodamientos no se frenen.",
      ["Rodamientos que se dañan seguido.", "Rueda que gira dura con la tuerca apretada."],
      [["maluso", "Si se arma corrido o se olvida, la tuerca aprieta los rodamientos de lado."], ["humedad", "Se oxida si entra agua al cubo."]],
      "repara", "Se limpia y vuelve a su sitio; va nuevo solo si está torcido o picado.",
      "taller", "Míralo cuando cambies los rodamientos.",
      ["Separador olvidado → rodamientos apretados → se calientan y se dañan."], ["4", "11"], {})
ficha("3", "Retenes de la rueda",
      "Los dos retenes de caucho, uno a cada lado del cubo, por fuera de los [[4|rodamientos]].",
      "Atajan el agua y el barro; su labio roza el [[9|collar]] de su lado.",
      ["Óxido o grasa café saliendo por el centro de la rueda.", "Rodamientos que suenan pronto."],
      [["desgaste", "El labio se endurece y se raja con los años."], ["maluso", "El chorro a presión en el centro de la rueda le pasa agua."]],
      "cambia", "No se reparan: van nuevos cada vez que se sacan, porque al sacarlos se doblan.",
      "taller", "Cámbialos junto con los rodamientos.",
      ["Retén rajado → entra agua → rodamiento oxidado."], ["4", "9"], {})
ficha("4", "Rodamientos de la rueda",
      "Los dos rodamientos de bolas del cubo, uno a cada lado del [[2|separador]].",
      "Dejan girar la rueda suave alrededor del [[10|eje]], que no gira.",
      ["Zumbido que sube con la velocidad.", "Juego al mover la rueda de lado con la moto en el aire.", "Rueda que gira dura."],
      [["desgaste", "Con los km se gastan las bolas y las pistas."], ["humedad", "Agua que pasa el [[3|retén]] los oxida."]],
      "cambia", "No se reparan: van los dos nuevos y con retenes nuevos. Se instalan empujando solo por la pista de afuera, con el cubo limpio.",
      "taller", "Revisa que giren suave cada 6.000 km o 6 meses; cámbialos si suenan o tienen juego.",
      ["Rodamiento gastado → juego en la rueda → la moto se siente floja al frenar."], ["2", "3", "1"], {"cuando": "ok"})
ficha("5", "Rotor del sensor del ABS",
      "El anillo de acero con ventanas que va atornillado al cubo de la rueda con tres [[6|tornillos]].",
      "El sensor del ABS, fijo junto a la rueda, cuenta sus ventanas al pasar: así la unidad del ABS sabe a qué velocidad gira la rueda delantera.",
      ["Se enciende la luz del ABS.", "El ABS actúa sin necesidad o no actúa."],
      [["golpe", "Un golpe o una rueda mal montada lo tuerce y roza el sensor."], ["suciedad", "Barro o limalla pegada en las ventanas falsea la lectura."]],
      "repara", "Se limpia; si está torcido, rajado o le falta una ventana, va nuevo: no se endereza. La luz del ABS también puede ser el sensor o su cable (otra lámina).",
      "media", "Míralo cada vez que laves la moto o saques la rueda; si se prende la luz del ABS, revísalo primero.",
      ["Rotor torcido → el sensor lee mal → luz del ABS encendida y frenada sin ABS."], ["6", "1"], {})
ficha("6", "Tornillos del rotor",
      "Los tres tornillos pequeños que sujetan el [[5|rotor del sensor]] al cubo.",
      "Lo mantienen plano y centrado frente al sensor.",
      ["El rotor se mueve o suena.", "Luz del ABS encendida."],
      [["vibracion", "Se aflojan si se arman sin el apriete."], ["maluso", "Se barren con una punta que no es la del tornillo."]],
      "cambia", "Si la cabeza está barrida, van nuevos; se aprietan en cruz al torque del manual de servicio.",
      "media", "Revísalos cuando saques la rueda.",
      ["Tornillo flojo → rotor torcido → el ABS lee mal."], ["5"], {})
ficha("7", "Llanta delantera",
      "La llanta 110/70-13 M/C 48P, sin cámara (de fábrica, IRC SS-570F).",
      "Agarra el piso, amortigua los huecos y sella el aire contra el [[1|rin]].",
      ["Pierde aire de a poco.", "Dibujo gastado o cuarteado.", "Vibra o jala a un lado."],
      [["desgaste", "Con los km se gasta el dibujo; con el sol se cuartea."], ["maluso", "Rodar con poca presión la calienta y la gasta de lado."]],
      "cambia", "Un pinchazo pequeño en la banda se repara por dentro; en el costado no. Con el dibujo a 1,0 mm va nueva, y adelante y atrás deben ser de la misma marca y diseño.",
      "taller", "Presión y dibujo antes de salir: 22 psi (150 kPa) en frío.",
      ["Poca presión → la llanta se calienta y se gasta de lado → agarra menos al frenar."], ["1", "8"], {"cuando": "ok"})
ficha("8", "Válvula de la llanta",
      "La válvula de caucho que va en el [[1|rin]], por donde se infla la [[7|llanta]] sin cámara.",
      "Deja entrar el aire y lo retiene; la tapa la protege del polvo.",
      ["La llanta pierde aire sin hueco a la vista.", "Burbujas en la válvula con agua y jabón."],
      [["desgaste", "El caucho se raja con el sol y los años."], ["suciedad", "Sin tapa, el polvo deja el pistón abierto."]],
      "cambia", "Si fuga el pistón, se cambia solo el pistón; si el caucho está rajado, va nueva y hay que bajar la llanta del rin.",
      "taller", "Cámbiala cada vez que cambies la llanta.",
      ["Válvula rajada → la llanta pierde aire → rueda con poca presión."], ["7", "1"], {})
ficha("9", "Collares del eje",
      "Los dos bujes de acero que van entre el cubo y cada barra de la horquilla, por donde pasa el [[10|eje]].",
      "Centran la rueda entre las barras y dan la superficie lisa donde roza el labio de cada [[3|retén]].",
      ["El disco roza las pastillas de un lado.", "El retén se gasta rápido."],
      [["humedad", "Se oxidan y rayan el labio del retén."], ["maluso", "Si se cambian de lado, la rueda queda corrida."]],
      "repara", "Se limpian y se engrasan; si están rayados o picados, van nuevos. Cada uno va en su lado: márcalos al sacarlos.",
      "media", "Límpialos cada vez que saques la rueda.",
      ["Collar oxidado → raya el retén → entra agua al rodamiento."], ["10", "3"], {})
ficha("10", "Eje de la rueda",
      "La barra de acero que atraviesa las barras de la horquilla y la rueda.",
      "Sostiene la rueda y une las dos barras de la horquilla: no gira, la rueda gira a su alrededor.",
      ["Rueda que se mueve de lado.", "La horquilla no baja pareja."],
      [["golpe", "Un golpe de frente lo tuerce."], ["humedad", "Sin grasa se oxida y se pega."]],
      "cambia", "Se mide la flexión sobre bloques en V; el límite está en el manual de servicio. Si pasa, va nuevo: no se endereza. Al armar, con grasa.",
      "media", "Se revisa y se engrasa cada vez que sacas la rueda.",
      ["Eje torcido → la rueda se tuerce → la moto se va de lado."], ["9", "11", "12"], {})
ficha("11", "Tuerca del eje",
      "La tuerca autoblocante (con un anillo que la frena) del extremo del [[10|eje]].",
      "Aprieta todo el paquete del eje entre las barras de la horquilla.",
      ["Rueda con juego de lado.", "La tuerca gira sin esfuerzo al aflojarla."],
      [["maluso", "Reusada pierde el freno y se puede aflojar."], ["vibracion", "Sin el apriete se afloja con los huecos."]],
      "cambia", "Va nueva cada vez que se quita. Se aprieta al torque del manual de servicio después de hundir la horquilla varias veces, para que el eje quede centrado.",
      "media", "Nueva cada vez que saques la rueda.",
      ["Tuerca floja → el eje se mueve → la rueda baila al frenar."], ["10", "12"], {})
ficha("12", "Arandela del eje",
      "La arandela plana entre la [[11|tuerca]] y la barra de la horquilla.",
      "Reparte el apriete y protege la barra.",
      ["Marcas en la barra.", "Tuerca que se afloja."],
      [["desgaste", "Se marca y se deforma con los aprietes."]],
      "cambia", "Se vuelve a usar si está plana; si está marcada o doblada, va nueva.",
      "media", "Revísala cuando saques la rueda.",
      ["Arandela doblada → apriete disparejo → la tuerca se afloja."], ["11"], {})

# ---------- grupos y pasos ----------
d["v2"]["grupos"] = [
    {"id": "eje", "nombre": "Eje y collares", "corto": "Eje", "piezas": ["10", "9", "9b"],
     "torn": [{"nombre": "Tuerca del eje", "corto": "Tuerca", "ids": ["11"], "cant": 1}, {"nombre": "Arandela del eje", "corto": "Arandela", "ids": ["12"], "cant": 1}], "pasos": [0, 1]},
    {"id": "rotor", "nombre": "Rotor del sensor del ABS", "corto": "Rotor", "piezas": ["5"],
     "torn": [{"nombre": "Tornillos del rotor", "corto": "Tornillos", "ids": ["6", "6b", "6c"], "cant": 3}], "pasos": [2], "marca": [500, 300]},
    {"id": "rodamientos", "nombre": "Rodamientos y retenes", "corto": "Rodamientos", "piezas": ["3", "3b", "4", "4b", "2"], "torn": [], "pasos": [3], "marca": [606, 206]},
    {"id": "rueda", "nombre": "Rin, llanta y válvula", "corto": "Rueda", "piezas": ["1", "7", "8"], "torn": [], "pasos": [4], "marca": [672, 352]},
]
d["pasos"] = [
    {"m": {"11": [220, -136], "12": [168, -124]},
     "t": "<b>Rueda en el aire y tuerca.</b> Moto en el gato central y un bloque firme bajo el chasis. Suelta el sensor del ABS y el cáliper (fig. 22) sin colgarlo de la manguera. Quita la [[11|tuerca]] y la [[12|arandela]]."},
    {"m": {"10": [-330, 211], "9": [-200, 128], "9b": [150, -60]},
     "t": "<b>Eje y rueda.</b> Sostén la rueda y saca el [[10|eje]]; salen los dos [[9|collares]]. No aprietes la manigueta sin el disco. Al armar: eje con grasa, hunde la horquilla varias veces y tuerca nueva al torque del manual."},
    {"m": {"5": [60, 170], "6": [60, 188], "6b": [44, 161], "6c": [76, 161]},
     "t": "<b>Rotor del sensor.</b> Solo si está torcido o lo cambias: quita los tres [[6|tornillos]] y el [[5|rotor]]. Al armar: limpio, plano y con los tornillos en cruz al torque del manual; torcido, el ABS marca falla."},
    {"m": {"3": [-167, 105], "4": [-118, 77], "2": [-40, 150], "4b": [102, -63], "3b": [125, -95]},
     "t": "<b>Rodamientos.</b> Solo si suenan o tienen juego: saca los [[3|retenes]], bota uno de los [[4|rodamientos]] desde el otro lado, saca el [[2|separador]] y luego el otro. Al armar: nuevos, empujados por la pista de afuera."},
    {"m": {"7": [260, 170], "8": [-40, -26], "1": [-2, -1]},
     "t": "<b>Llanta y válvula.</b> En la desmontadora, saca la [[7|llanta]] sin rayar el borde del [[1|rin]]; cambia la [[8|válvula]] si está rajada. Al armar: flecha de giro hacia adelante, balanceo y 22 psi en frío."},
]
d["sujeta"] = {"11": ["10"], "12": ["10"], "10": ["9", "9b", "1"], "6": ["5"], "3": ["4"], "3b": ["4b"], "4": ["2"], "2": ["4b"], "1": ["7"], "7": ["8"]}
d["nombres"] = {n: F[n]["nombre"] for n in F}
d["ordenChips"] = ["10", "11", "12", "9", "5", "6", "1", "7", "8", "3", "4", "2"]
d["ocultas"] = ["2", "3", "4", "6", "9", "11", "12"]

# ---------- cómo funciona y cadenas ----------
fp = d["funciona"]["pasos"]
fp[0]["t"] = "<b>1 · El eje no gira.</b> La [[11|tuerca]] aprieta, entre las dos barras de la horquilla, el [[10|eje]], los [[9|collares]], la pista de adentro de cada [[4|rodamiento]] y el [[2|separador]]: todo eso queda quieto."
fp[3] = {"t": "<b>4 · El sensor del ABS.</b> El [[5|rotor]] va atornillado al cubo y gira con la rueda; el sensor, fijo, cuenta sus ventanas. Así el ABS sabe a qué velocidad gira la rueda y afloja el freno si se va a bloquear.", "s": {"gira": True, "vel": 60}}
fp[4]["t"] = "<b>5 · Los retenes atajan el agua.</b> El [[3|retén]] de cada lado gira con el cubo y su labio roza el [[9|collar]]: no deja entrar agua ni barro al rodamiento. El chorro a presión en el centro de la rueda le mete agua."
d["cadenas"] = [
    {"t": "Rodamiento gastado", "p": [["3", "El retén se raja y entra agua con barro."], ["4", "El rodamiento se oxida, suena y toma juego."], ["1", "La rueda se mueve de lado: la moto se siente floja al frenar y en las curvas."]]},
    {"t": "Rotor del sensor golpeado", "p": [["5", "Un golpe tuerce el rotor o se le pega barro."], ["6", "Si además un tornillo se afloja, el rotor bambolea frente al sensor."], ["1", "El ABS lee mal la velocidad de la rueda: se prende su luz y frenas sin ABS."]]},
    {"t": "Llanta con poca presión", "p": [["8", "La válvula se raja con el sol y pierde aire de a poco."], ["7", "La llanta trabaja aplastada: se calienta, se gasta de lado y agarra menos."], ["1", "En un hueco, el borde del rin pega contra el piso y se tuerce."]]},
]

# ---------- página ----------
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · NMAX 155 · fig. 21",
               "titulo": "Rueda delantera · Yamaha NMAX 155",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la fig. 21 del catálogo Yamaha (BBE4). El disco y el cáliper van en la fig. 22."}
d["visor"] = {"titulo": "Rueda delantera", "sub": "Fig. 21 · 12 piezas · dibujo TallerYa"}
d["textos"].update(
    laminaAria="Dibujo de la rueda delantera de la NMAX 155, con el eje, los collares, los rodamientos y el rotor del sensor del ABS. Cada grupo abre sus piezas.",
    introFunciona="El eje queda quieto y apretado; la rueda gira sobre dos rodamientos y el rotor le cuenta al ABS qué tan rápido gira.",
    introCadenas="Un retén roto, un rotor golpeado o poca presión terminan en una rueda floja, un ABS ciego o un rin torcido.",
    introCuando="Lo que pide el manual para la llanta, el rin y los rodamientos.")
d["textoArmado"] = "Armado: el rin de aleación con su llanta, el rotor del sensor del ABS en el cubo, la cabeza del eje y un collar adelante y la barra de la horquilla detrás. Toca un grupo para ver sus piezas."
OK = '<span class="esq-s-ok">Seguro</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"
d["cuando"] = [
    {"que": "Llanta delantera", "cuando": "Presión y dibujo <b>antes de salir</b>: 22 psi (150 kPa) en frío, con una o dos personas; nueva con el dibujo a 1,0 mm.", "fuente": f"{PROP}, «Neumáticos» (p. 9-20 y 9-21) {OK}"},
    {"que": "Rin delantero", "cuando": "Que no esté descentrado ni dañado: cada 6.000 km o 6 meses.", "fuente": f"{PROP}, cuadro de mantenimiento (p. 9-5, fila 9 «Ruedas») {OK}"},
    {"que": "Rodamientos de la rueda", "cuando": "Que giren suave: cada 6.000 km o 6 meses (no en el de 1.000).", "fuente": f"{PROP}, cuadro de mantenimiento (p. 9-5, fila 11 «Cojinetes de rueda») {OK}"},
]
d["fuentes"] = {
    "seguro": ["Números, nombres, cantidades y códigos: catálogo de partes Yamaha NMAX 155 2024 (BBE4, Colombia), fig. 21 «Front wheel».",
               f"Llanta 110/70-13 M/C 48P sin cámara (IRC SS-570F), 22 psi (150 kPa) en frío con una o dos personas y dibujo mínimo 1,0 mm (p. 9-20 y 9-21); ruedas y cojinetes cada 6.000 km o 6 meses (p. 9-5); rotor del sensor de la rueda (p. 6-12): {PROP}."],
    "aproximado": ["Dibujo simplificado; las piezas comunes se ven de frente. El segundo collar, el retén y el rodamiento de ese lado, la arandela y la tuerca van detrás.",
                   "Orden del desarme y si el cáliper sale antes: práctica de taller (no hay manual de servicio de la NMAX en la carpeta).",
                   "Torques del eje y de los tornillos del rotor y límites del rin y del eje: sin dato (manual de servicio).",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": ["Catálogo de partes Yamaha NMAX 155 2024 (BBE4, Colombia), fig. 21.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torques de la tuerca del eje y de los tornillos del rotor; límites de descentramiento del rin y de flexión del eje: no hay manual de servicio de la NMAX.",
                   "Confirmar en el manual de servicio si la rueda sale con el cáliper puesto (aquí se suelta por precaución) y de qué lado van el rotor y la cabeza del eje.",
                   "La llanta no tiene tarea en garaje/intervalos/yamaha_nmax_155.json (se usa el manual del propietario)."]
d["v2"]["con3d"] = ["4"]
d["v2"]["inicio"] = "Piezas de la rueda delantera"

(D / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------- arte: parte de la copia de la hermana ----------
A = D / f"{L}-arte.js"
base = D / f"{L}-arte.base.js"
if not base.exists():
    base.write_text(A.read_text(encoding="utf-8"), encoding="utf-8")
a = base.read_text(encoding="utf-8")
a = re.sub(r"/\* Arte de la figura 24.*?\*/", "/* Arte de la figura 21 de la Yamaha NMAX 155 (rueda delantera): dibujos propios de TallerYa, desde la rueda delantera de la Crypton.\n   Vista en «caballera»: la profundidad del eje va hacia arriba a la derecha (vector B); la cabeza del eje queda adelante y la tuerca, atrás. */", a, flags=re.S)
a = a.replace("Horquilla (fig. 21)", "Horquilla (fig. 18)").replace(", del lado de la caja del velocímetro", "")
nuevo = r'''/* ---------- rotor del sensor del ABS (5): anillo de acero con ventanas, atornillado al cubo ---------- */
function arteRotor(x,y){
  let s=`<g filter="url(#ntSombra)">${extruir(aro(x,y,30,42),2,"#3a4246")}<path d="${aro(x,y,30,42)}" fill-rule="evenodd" fill="url(#ntAcero)" stroke="#2b3135" stroke-width=".8"/>`;
  for(let k=0;k<36;k++){const a=rad(k*10);s+=`<rect x="${f(x+36*Math.cos(a)-1.6)}" y="${f(y+36*Math.sin(a)-3)}" width="3.2" height="6" fill="#1b2023" transform="rotate(${k*10+90} ${f(x+36*Math.cos(a))} ${f(y+36*Math.sin(a))})"/>`}
  [90,210,330].forEach(g=>{const a=rad(g);s+=`<circle cx="${f(x+30*Math.cos(a))}" cy="${f(y+30*Math.sin(a))}" r="4" fill="#9aa3a8" stroke="#2b3135" stroke-width=".8"/>`});
  return s+`</g>`;
}
/* ---------- válvula de la llanta sin cámara (8) ---------- */
function arteValvula(x,y){
  return `<g filter="url(#ntSombra)"><path d="M${x-4} ${y} L${x-3} ${y-16} L${x+3} ${y-16} L${x+4} ${y} Z" fill="#2c3236" stroke="#5a6266" stroke-width=".8"/>
    <rect x="${x-3.5}" y="${y-24}" width="7" height="9" rx="1.5" fill="#9aa3a8" stroke="#2b3135" stroke-width=".8"/></g>`;
}
'''
a = re.sub(r"/\* ---------- caja del velocímetro.*?\n}\n", nuevo, a, flags=re.S)
a = re.sub(r"/\* ---------- neumático \(26\).*?\n}\n", "", a, flags=re.S)
a = a.replace("el separador y la caja del velocímetro quedan quietos", "el separador y los collares quedan quietos")
a = a.replace("A la derecha, la caja del velocímetro mueve el cable y la aguja marca los km/h.", "A la derecha, el rotor del sensor gira con el cubo y el sensor le manda al ABS la velocidad de la rueda.")
a = a.replace('<rect id="rd-caja" class="esq-rd-gc" x="370" y="186" width="40" height="68" rx="4" fill="#3a4246" stroke="#7d868b"/>',
              '<rect id="rd-caja" class="esq-rd-gc" x="370" y="204" width="40" height="32" fill="#a7aeb2" stroke="#3a4246"/>\n  <path class="esq-rd-gc" d="M370 190 L356 190 L356 204 L364 210 L370 204 Z M370 250 L356 250 L356 236 L364 230 L370 236 Z" fill="#2c3236" stroke="#5a6266"/>')
a = a.replace('<rect id="rd-pest" class="esq-rd-gc" x="356" y="196" width="14" height="10" fill="#7d868b"/>',
              '<rect id="rd-pest" class="esq-rd-gc" x="102" y="150" width="8" height="40" fill="#7d868b"/>')
a = a.replace('<text class="esq-fn-et esq-claro" x="504" y="40">Caja del velocímetro</text>', '<text class="esq-fn-et esq-claro" x="504" y="40">Sensor del ABS</text>')
a = a.replace('''<g class="esq-rd-gira2" id="rd-pinon"><path d="${dentado(668,150,10,15,21)}" fill="#c9cfd2" stroke="#3a4246" stroke-width=".8"/><circle cx="668" cy="150" r="5" fill="#2a3034"/></g>''',
              '''<g id="rd-pinon"><rect x="652" y="128" width="40" height="44" rx="6" fill="#2c3236" stroke="#9aa3a8"/><circle cx="660" cy="150" r="5" fill="#f08a24"/></g>''')
a = a.replace('<text class="esq-fn-et" x="504" y="338">Cable</text>', '<text class="esq-fn-et" x="504" y="338">Señal al ABS</text>')
a = a.replace("Las pestañas giran con el cubo", "Las ventanas giran con el cubo")
a = a.replace("anillo con dos pestañas que gira con el cubo", "rotor con ventanas que gira con el cubo")
a = a.replace('<rect x="583" y="80" width="14" height="18" fill="${RD}"/><rect x="583" y="202" width="14" height="18" fill="${RD}"/>\n      <path d="${dentado(590,150,24,40,47)}" fill="#9aa3a8" stroke="#3a4246" stroke-width=".8"/>',
              '${Array.from({length:24},(_,k)=>{const t=rad(k*15);return `<rect x="${f(590+58*Math.cos(t)-3)}" y="${f(150+58*Math.sin(t)-5)}" width="6" height="10" fill="#1b2023" transform="rotate(${k*15+90} ${f(590+58*Math.cos(t))} ${f(150+58*Math.sin(t))})"/>`}).join("")}')
a = a.replace("return {defs:DEFS,arteHorquilla,arteEje,arteVelocimetro,arteNeumatico,arteLlanta,", "return {defs:DEFS,arteHorquilla,arteEje,arteRotor,arteValvula,arteLlanta,")
A.write_text(a, encoding="utf-8")

for c in ([sys.executable, str(M / "separar_numeros.py"), str(D / f"{L}.json"), "--escribir"],
          [sys.executable, str(M / "aplicar_hallazgos.py"), "--reaplicar", L]):
    if c[-1] == L and not (D / f"{L}.hallazgos.json").exists():
        continue
    r = subprocess.run(c, capture_output=True, text=True, encoding="utf-8")
    print((r.stdout + r.stderr).strip()[-400:])
for p in d["pasos"]:
    t = re.sub(r"\[\[[^|]+\|([^\]]+)\]\]", r"\1", re.sub("<[^>]+>", "", p["t"]))
    if len(t) > 250: print("paso largo", len(t), t[:40])
