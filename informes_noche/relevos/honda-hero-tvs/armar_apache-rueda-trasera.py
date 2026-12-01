"""TVS Apache RTR 160 4V · rueda trasera y arrastre (fig. 28). Parte de datos/apache-rueda-trasera.remap.json (remapeo de cb125f-rueda-trasera)."""
import sys, json, os, re
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import M, quitar, reemplazar, ficha, guardar, final
L = "apache-rueda-trasera"
d = json.load(open(os.path.join(M, "datos", L + ".remap.json"), encoding="utf8"))
e = json.load(open(os.path.join(M, "datos", L + ".esqueleto.json"), encoding="utf8"))
CITA = "Catálogo de partes TVS Apache RTR 160 4V (Colombia, 2026), fig. 28 «Rueda trasera», pp. 37-38 del catálogo (pp. 53-54 del PDF)"
MP = "Manual de usuario TVS Apache RTR 160 4V TFT (India, en inglés)"
MPR = f"{MP}, «Rear wheel removal and reassembly» (p. 114 del PDF)"

# ---------------- arte ----------------
a = open(os.path.join(M, "datos", L + "-arte.remap.js"), encoding="utf8").read()
a = a.replace("Arte de la figura 26 de la Yamaha Crypton FI 115 (rueda trasera)", "Arte de la figura 28 de la TVS Apache RTR 160 4V (rueda trasera)")
a = a.replace("el freno de tambor queda detrás de la rueda.", "el disco del freno queda detrás de la rueda.")
a = a.replace("Basculante (fig. F-22-1)", "Basculante (otra figura)")
a = a.replace("/* ---------- corona (20): 41 dientes ---------- */", "/* ---------- sprocket (10): 44 dientes (kit 13/44) ---------- */").replace("dentado(x,y,41,54,61)", "dentado(x,y,44,54,61)")
a = a.replace('    <rect x="${x-52}" y="${y-4}" width="40" height="8" fill="url(#ntRosca)" stroke="#2b3135" stroke-width=".6"/>\n'
              '    <rect x="${x-34}" y="${y-7}" width="8" height="14" fill="#9aa3a8" stroke="#2b3135"/>\n', "")
a = a.replace("tensor (32): bloque cuadrado en la punta de la tijera, con su tornillo de ajuste hacia adelante", "bloque tensor (4): en la punta del basculante; el tornillo de ajuste (3) va aparte")
a = re.sub(r"/\* ---------- cauchos del cubo \(6\).*?\nfunction arteCauchos\(x,y\)\{.*?\n\}\n",
           """/* ---------- caucho del porta sprocket (17): una sola pieza con seis tacos ---------- */
function arteCauchos(x,y){
  let s=`<g><path d="${aro(x,y,14,20)}" fill-rule="evenodd" fill="url(#ntCaucho)" stroke="#5a6064"/>`;
  for(let k=0;k<6;k++){const a=k*60+30, cx=x+26*Math.cos(rad(a)), cy=y+26*Math.sin(rad(a));
    s+=`<rect x="${f(cx-6)}" y="${f(cy-8)}" width="12" height="16" rx="4" fill="url(#ntCaucho)" stroke="#5a6064" transform="rotate(${a} ${f(cx)} ${f(cy)})"/>`}
  return s+`</g>`;
}
""", a, flags=re.S)
NUEVAS = r"""
/* ---------- disco del freno trasero (8): margarita con agujeros, tres tornillos al cubo ---------- */
function arteDisco(x,y){
  let d="";const n=48;
  for(let i=0;i<n;i++){const t=rad(i*360/n), r=(i%4<2)?64:59;d+=(i?"L":"M")+f(x+r*Math.cos(t))+" "+f(y+r*Math.sin(t))+" ";}
  d+=`Z M${f(x-22)} ${y} A22 22 0 1 0 ${f(x+22)} ${y} A22 22 0 1 0 ${f(x-22)} ${y} Z`;
  let s=`<g filter="url(#ntSombra)">${extruir(d,4,"#3d454a")}<path d="${d}" fill-rule="evenodd" fill="url(#ntAcero)" stroke="#262c30" stroke-width=".8"/>
    <circle cx="${x}" cy="${y}" r="36" fill="none" stroke="#6c7479" stroke-width="1"/>`;
  for(let k=0;k<18;k++){const t=rad(k*20+10);s+=`<circle cx="${f(x+48*Math.cos(t))}" cy="${f(y+48*Math.sin(t))}" r="3" fill="#14181a"/>`}
  for(let k=0;k<3;k++){const t=rad(k*120-90);s+=`<circle cx="${f(x+29*Math.cos(t))}" cy="${f(y+29*Math.sin(t))}" r="4" fill="#0d1012" stroke="#59646a"/>`}
  return s+`</g>`;
}
/* ---------- protector del rin (21): la franja roja del borde del rin ---------- */
function arteProtector(x,y){
  return `<g><path d="${aro(x,y,98.5,102.5)}" fill-rule="evenodd" fill="#c0392b" stroke="#7a1f16" stroke-width=".6"/></g>`;
}
/* ---------- válvula de la llanta (1): vástago metido en el rin, apunta al cubo ---------- */
function arteValvula(x,y){
  return `<g filter="url(#ntSombra)"><rect x="${x-3}" y="${y-14}" width="6" height="16" rx="1.5" fill="url(#ntDorado)" stroke="#5a4512" stroke-width=".6"/>
    <rect x="${x-4}" y="${y-19}" width="8" height="6" rx="1.5" fill="#2a2f33" stroke="#59646a" stroke-width=".6"/></g>`;
}
"""
if "function arteDisco" not in a:
    a = a.replace("\n/* ---------- «Cómo funciona» ---------- */", NUEVAS + "\n/* ---------- «Cómo funciona» ---------- */")
    a = a.replace("return {defs:DEFS,", "return {defs:DEFS,arteDisco,arteProtector,arteValvula,", 1)
a = a.replace("Transmisión final de la CB 125F", "Transmisión final de la Apache RTR 160 4V").replace("los cauchos del cubo", "el caucho del cubo")
a = a.replace('text-anchor="middle">Cauchos</text>', 'text-anchor="middle">Caucho</text>').replace(">Corona (rueda)</text>", ">Sprocket (rueda)</text>")
assert "Crypton" not in a and "CB 125F" not in a
open(os.path.join(M, "datos", L + "-arte.js"), "w", encoding="utf8").write(a)

# ---------------- piezas ----------------
quitar(d, "x15")
P = {p["id"]: p for p in d["piezas"]}
P["18b"].update({"id": "20", "n": "20"})
P["21"].update({"arte": "arteProtector", "args": [560, 250], "anc": [489, 321], "et": [-30, 20]}); P["21"].pop("oculto", None)
P["26"].update({"comun": "arandela", "p": {"r": 7, "ri": 3.5, "x": 504, "y": 261}, "anc": [504, 261], "et": [0, -24]})
P["3"].update({"comun": "tornillo", "p": {"cabeza": 7, "largo": 30, "d": 6, "eje": "horizontal", "x": 470, "y": 261}, "anc": [470, 261], "et": [0, -24]})
nuevas_atras = [
    {"id": "8", "n": "8", "arte": "arteDisco", "args": [607.5, 219.6], "anc": [607.5, 219.6], "et": [0, -80], "vis": "exp"},
    {"id": "9", "n": "9", "comun": "tornillo", "p": {"cabeza": 7, "largo": 16, "d": 6, "copias": [[0, 30], [0, 60]], "x": 607.5, "y": 190.6}, "anc": [607.5, 190.6], "et": [30, 0], "vis": "exp", "oculto": True},
    {"id": "6", "n": "6", "comun": "buje", "p": {"r": 10, "ri": 6, "largo": 16, "x": 619, "y": 212.2}, "anc": [619, 212.2], "et": [0, 30], "vis": "exp", "oculto": True},
    {"id": "27", "n": "27", "comun": "arandela", "p": {"r": 12, "ri": 7, "x": 624, "y": 209}, "anc": [624, 209], "et": [0, 30], "vis": "exp", "oculto": True},
    {"id": "2", "n": "2", "comun": "tuerca", "p": {"r": 11, "x": 628, "y": 206}, "anc": [628, 206], "et": [0, 30], "vis": "exp", "oculto": True},
]
nuevas_frente = [
    {"id": "1", "n": "1", "arte": "arteValvula", "args": [560, 346], "anc": [560, 338], "et": [-28, 0], "vis": "exp"},
    {"id": "25", "n": "25", "comun": "placa", "p": {"contorno": [[-12, -6], [12, -6], [12, 6], [-12, 6]], "huecos": [[0, 0, 3]], "x": 543, "y": 282}, "anc": [543, 282], "et": [0, 26], "vis": "exp", "oculto": True},
    {"id": "28", "n": "28", "comun": "tensor", "p": {"w": 12, "h": 24, "x": 514, "y": 261}, "anc": [514, 261], "et": [0, 30], "vis": "exp"},
]
orden = []
for p in d["piezas"]:
    if p["id"] == "5": orden += nuevas_atras            # disco y lado derecho, detrás de todo lo demás
    orden.append(p)
    if p["id"] == "24": orden.append(nuevas_frente[0])
orden += nuevas_frente[1:]
d["piezas"] = orden
d["contexto"] = [{"arte": "arteTijera", "alPrincipio": True}, {"arte": "ctxCadena", "alPrincipio": True, "clase": "esq-ctx-cadena"}]
REFS = [str(i) for i in range(1, 29) if i != 7]
d["refsFigura"] = REFS
d["ordenChips"] = ["5", "2", "27", "6", "22", "4", "25", "28", "3", "26", "14", "17", "16", "13", "12", "10", "15", "11", "23", "24", "1", "21", "8", "9", "18", "19", "20"]
d["kits"] = {"29": ["10"], "30": ["10"], "24A": ["24"]}
d["ocultas"] = []

# ---------------- grupos, sujeta, pasos ----------------
d["v2"]["grupos"] = [
    {"id": "eje", "nombre": "Eje, bujes y tensores", "piezas": ["5", "22", "6", "4a", "4b", "25", "28"],
     "torn": [{"nombre": "Tuerca y arandela del eje", "corto": "Tuerca", "ids": ["2", "27"], "cant": 2},
              {"nombre": "Tornillos de ajuste y arandelas", "corto": "Ajuste", "ids": ["3", "26"], "cant": 4}], "pasos": [1, 2, 7]},
    {"id": "arrastre", "nombre": "Porta sprocket y sprocket", "piezas": ["14", "17", "16", "13", "12", "10"],
     "torn": [{"nombre": "Tornillos y tuercas del sprocket", "corto": "Tornillería", "ids": ["15", "11"], "cant": 8}], "pasos": [3, 4]},
    {"id": "rueda", "nombre": "Rueda, disco y rodamientos", "piezas": ["23", "24", "1", "21", "8", "18", "19", "20"],
     "torn": [{"nombre": "Tornillos del disco", "corto": "Tornillos", "ids": ["9"], "cant": 3}], "pasos": [5, 6]},
]
d["sujeta"] = {"2": ["27", "5"], "27": ["5"], "5": ["6", "22", "14", "4a", "4b"], "11": ["15", "10"], "14": ["12", "16", "13"], "12": ["13"], "9": ["8"], "3": ["28", "25", "4a", "4b"]}
d["v2"]["con3d"] = ["14", "17"]
d["pasos"] = [
    {"t": "<b>Moto firme y fría.</b> Motor apagado, en neutro y la rueda trasera en el aire sobre un caballete de taller: la Apache no trae gato central. Quita el guardabarro interior trasero (hugger), como pide el manual.", "m": {}},
    {"t": "<b>Eje y cáliper.</b> Afloja los [[3|tornillos de ajuste]]. Quita la [[2|tuerca]] y la [[27|arandela]] y saca el [[5|eje]] hasta la mitad. Saca el cáliper del disco y de la oreja del basculante y cuélgalo del basculante, nunca de la manguera.",
     "m": {"2": [-558, -136], "27": [-506, -139]}},
    {"t": "<b>Rueda afuera.</b> Saca el [[6|buje derecho]] y el eje del todo; sostén el [[14|porta sprocket]], que queda suelto. Empuja la rueda adelante, saca la cadena del [[10|sprocket]] y baja la rueda con el [[8|disco]], con golpes suaves.",
     "m": {"6": [-449, -138], "5": [-380, 337], "22": [284, 216]}},
    {"t": "<b>Porta sprocket y sprocket.</b> Saca el [[14|porta sprocket]] del cubo y revisa el [[17|caucho]]. Para cambiar el [[10|sprocket]], quita en cruz las [[11|tuercas]] y saca los [[15|tornillos]]. Cadena, piñón y sprocket se cambian juntos.",
     "m": {"14": [-56, 357], "17": [-110, 202], "10": [-190, 304], "15": [124, 307], "11": [132, 416]}},
    {"t": "<b>Rodamiento del porta sprocket.</b> Saca el [[12|retén]] y el [[16|buje]]; bota el [[13|rodamiento]] desde adentro con botador. Al armar: rodamiento y retén nuevos, empujados por la pista de afuera y grasa en el labio.",
     "m": {"12": [-41, 252], "16": [27, 251], "13": [82, 222]}},
    {"t": "<b>Disco.</b> Con la rueda sobre tacos, para no apoyarla en el disco, quita en cruz los [[9|tornillos]] del [[8|disco]]. Al armar: disco limpio y sin grasa, tornillos apretados en cruz al torque del manual de servicio.",
     "m": {"8": [-307.5, -107.6], "9": [-209.5, -138.6]}},
    {"t": "<b>Rueda.</b> Cambiar la [[24|llanta]] sin neumático, la [[1|válvula]] o el [[21|protector]] es trabajo de desmontadora. Saca un [[18|rodamiento]], el [[19|buje separador]] y el otro [[20|rodamiento]] con extractor. Al armar: rodamientos nuevos.",
     "m": {"20": [92, 156], "18": [166, 161], "19": [222, 191], "24": [-382, 80], "21": [-241, 49], "1": [-130, 39], "23": [0, 0]}},
    {"t": "<b>Tensores.</b> Solo si los cambias: saca de cada lado el [[3|tornillo de ajuste]] con su [[26|arandela]], el [[28|tope]], la [[25|platina]] y el [[4|bloque tensor]]. Limpia el basculante y revisa que el bloque corra libre.",
     "m": {"4a": [-405, 225], "4b": [196, 303], "25": [-318, 208], "28": [-444, 359], "3": [-446, 284], "26": [-464, 219]}},
    {"t": "<b>Al armar.</b> Cadena en el sprocket con el porta en el cubo; ranura del cáliper en la oreja del basculante y buje derecho puesto. Juego 25–30 mm, marcas iguales, tuerca del eje al torque del manual de servicio. Prueba el freno.", "m": {}},
]
for p in d["pasos"]:
    assert len(p["t"]) <= 250, (len(p["t"]), p["t"][:40])

# ---------------- fichas ----------------
porref = {k: f for k, f in e["fichas"].items()}
def F(ref, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, ok=("que",), extra=None, cat=None):
    ef = porref[ref]
    certeza = [["ok", CITA]] + ([extra] if extra else []) + [["ap", "Función, fallas y decisión: práctica de taller."]]
    cd = {k: ("ok" if k in ok else "ap") for k in ("que", "sirve", "sintomas", "fallas", "porque", "cuando")}
    d["fichas"][ref] = {}
    ficha(d, ref, nombre=nombre, cat=cat or ef["cat"], codigo=ef.get("codigo", ""), que=que, sirve=sirve, sintomas=sintomas, fallas=fallas,
          decision=decision, porque=porque, dif=dif, cuando=cuando, arrastra=arrastra, conecta=conecta, certeza=certeza, certezaDe=cd)

MPRx = ["ok", MPR]
F("1", "Válvula de la llanta", "La válvula de aire de la [[24|llanta]] sin neumático, metida en un hueco del [[23|rin]].",
  "Por ella inflas la llanta y no deja salir el aire.", ["La llanta pierde aire sin estar pinchada", "Burbujas en la válvula con agua y jabón", "Caucho de la válvula rajado"],
  [["edad", "El caucho se reseca y se raja con el sol y los años."], ["perdida", "El gusanillo se afloja y deja salir aire."]], "cambia",
  "Es barata: cuando cambies la llanta, cámbiala también.", "taller", "Revísala cuando midas la presión; déjale siempre la tapa.",
  ["Válvula que pierde → llanta baja → se calienta y se gasta de lado."], ["24", "23"])
F("2", "Tuerca del eje", "Tuerca M14 × 1,5 que cierra el [[5|eje]] del lado del disco, con su [[27|arandela]].",
  "Aprieta el eje para que la rueda, los bujes y los tensores queden firmes contra el basculante.", ["Rueda con juego de lado", "Tensores que se corren solos", "Cadena que se afloja rápido"],
  [["maluso", "Se aprieta sin torquímetro: floja, la rueda se corre; pasada, se daña la rosca."]], "cambia",
  "Con la rosca dañada o las caras redondeadas, va nueva.", "media",
  "Apriétala al torque del manual de servicio cada vez que saques la rueda o muevas los tensores.",
  ["Tuerca floja → el eje se corre → la cadena se afloja y puede salirse."], ["5", "27", "6"], ok=("que", "cuando"), extra=MPRx)
F("3", "Tornillos de ajuste de los tensores", "Dos tornillos M8 × 45, uno por lado, que corren los [[4|bloques tensores]] en la punta del basculante.",
  "Al girarlos corres la rueda hacia atrás y tensas la cadena; girados igual, la rueda queda derecha.",
  ["La cadena no se deja tensar", "Tornillo trabado o con la rosca dañada", "Marcas de un lado distintas a las del otro"],
  [["oxido", "Se pegan con óxido y barro y se parten al forzarlos."], ["maluso", "Girar uno más que el otro cruza la rueda."]], "cambia",
  "Doblados o con la rosca dañada, nuevos; limpios y con un poco de grasa duran.", "facil",
  "Úsalos cada vez que ajustes la cadena: cuenta las vueltas y deja las marcas iguales.",
  ["Tornillos desiguales → rueda cruzada → la cadena y el sprocket se gastan de un lado."], ["4", "26", "28", "5"])
F("4", "Bloques tensores de la cadena", "Dos bloques, uno en cada punta del basculante; el [[5|eje]] pasa por ellos.",
  "Corren el eje hacia atrás cuando giras los [[3|tornillos de ajuste]]; con las marcas de los dos lados iguales, la rueda va derecha.",
  ["El bloque no corre en el basculante", "Eje cruzado aunque los tornillos estén iguales", "Bloque rajado"],
  [["oxido", "Se pega en el basculante con óxido y barro."], ["desgaste", "El hueco del eje se ovala."]], "cambia",
  "Rajado o con el hueco ovalado, va nuevo.", "media", "Límpialos cada vez que saques la rueda: que corran libres.",
  ["Bloque pegado → no tensas parejo → cadena floja de un lado."], ["3", "5", "25", "28"])
F("5", "Eje de la rueda trasera", "Barra de acero que atraviesa bujes, rueda y tensores y cierra con la [[2|tuerca]] M14 del lado del disco. También sostiene el soporte del cáliper trasero.",
  "Es el centro de giro de la rueda y la amarra al basculante.", ["Rueda con juego", "Eje que no sale o sale a golpes", "Rueda que tambalea (eje doblado)"],
  [["oxido", "Se pega en los bujes si nunca se engrasa."], ["golpe", "Se dobla en una caída."]], "cambia",
  "Doblado no se endereza: va nuevo. Si está sano, límpialo y engrásalo antes de meterlo.", "media",
  "Revísalo y engrásalo cada vez que saques la rueda.", ["Eje seco → se pega → al sacarlo a golpes dañas rodamientos y rosca."],
  ["2", "6", "22", "4", "14"], extra=["ok", f"{MP}, «Disc brake» (p. 113 del PDF): el cáliper trasero va montado en el eje"])
F("6", "Buje derecho del eje", "Separador de acero que va en el [[5|eje]] entre la rueda y el basculante, del lado del [[8|disco]].",
  "Centra la rueda para que el disco quede en medio del cáliper. El manual pide no olvidarlo al armar.",
  ["Disco que roza el cáliper", "Rueda corrida hacia un lado", "Buje rayado o con escalón"],
  [["maluso", "Se olvida al armar y el disco queda torcido en el cáliper."], ["desgaste", "Se raya contra el retén."]], "cambia",
  "Gastado o rayado, va nuevo.", "facil", "Revísalo cada vez que saques la rueda.",
  ["Sin buje → disco torcido → las pastillas rozan y se gastan."], ["5", "20", "8"], ok=("que", "sirve"), extra=MPRx)
F("8", "Disco del freno trasero", "Disco de acero atornillado al cubo del lado derecho con tres [[9|tornillos]] M8; gira con la rueda dentro del cáliper.",
  "Las pastillas del cáliper lo aprietan y frenan la rueda; con el roce se calienta y se gasta poco a poco.",
  ["Pedal que vibra o late al frenar", "Rayas hondas o borde con escalón", "Chillido o freno que no agarra (disco con grasa)"],
  [["desgaste", "Se adelgaza con el uso; bajo el espesor mínimo pierde fuerza."], ["calor", "Se tuerce si se calienta mucho y luego se moja."],
   ["golpe", "Se dobla si la rueda se mete forzándolo en el cáliper."]], "cambia",
  "Torcido o por debajo del espesor mínimo (manual de servicio), va nuevo.", "media",
  "Revísalo con las pastillas cada 6.000 km o 6 meses: mide el espesor y busca rayas.",
  ["Disco torcido → las pastillas se gastan disparejas → el freno trasero pierde fuerza."], ["9", "23", "6"])
F("9", "Tornillos del disco", "Tres tornillos M8 que sujetan el [[8|disco]] al cubo de la rueda.",
  "Mantienen el disco firme y centrado: toda la fuerza del freno pasa por ellos.", ["Golpe al frenar", "Disco que se mueve en el cubo", "Cabeza redondeada"],
  [["maluso", "Se aprietan sin torquímetro o sin cruzarlos."]], "cambia", "Con la cabeza o la rosca dañada, nuevos.", "media",
  "Cada vez que quites el disco, apriétalos en cruz al torque del manual de servicio.",
  ["Tornillo flojo → el disco golpea → se ovalan sus huecos."], ["8", "23"])
F("10", "Sprocket", "La rueda dentada de 44 dientes atornillada al [[14|porta sprocket]]; en el taller también le dicen corona.",
  "Recibe la cadena y mueve la rueda: con el piñón de 13 dientes, la rueda gira unas 3,4 veces más despacio que el piñón.",
  ["Dientes en punta o en gancho", "Cadena que salta o suena", "«Clac» al soltar el acelerador"],
  [["desgaste", "Los dientes se afilan con la cadena estirada o seca."], ["maluso", "Cambiado solo, sin cadena ni piñón, se gasta rápido."]], "cambia",
  "Gastado va nuevo, y siempre con cadena y piñón: el kit de arrastre 13/44 × 136 eslabones.", "media",
  "Revisa sus dientes cada vez que ajustes la cadena.", ["Sprocket gastado → la cadena nueva se estira rápido → salta."], ["14", "15", "11"],
  ok=("que", "sirve"), cat=porref["10"]["cat"] + " · también en el kit de arrastre ref. 29 (13/44 × 136 eslabones, N9326260) y en el ref. 30 (NF321280)")
F("11", "Tuercas del sprocket", "Cuatro tuercas M10 × 1,25 que aprietan el [[10|sprocket]] contra el [[14|porta sprocket]], en la punta de los [[15|tornillos]].",
  "Mantienen el sprocket firme y centrado.", ["Sprocket flojo: «clac» al soltar el acelerador", "Tuercas redondeadas"],
  [["maluso", "Se aprietan de corrido y no en cruz: el sprocket queda torcido."]], "cambia", "Redondeadas o con la rosca dañada, nuevas.", "media",
  "Cada vez que cambies el sprocket, apriétalas en cruz al torque del manual de servicio.",
  ["Tuercas flojas → el sprocket se mueve → se ovalan los huecos del porta sprocket."], ["10", "15", "14"])
F("12", "Retén del porta sprocket", "Retén de caucho a presión en la salida del [[14|porta sprocket]], delante del [[13|rodamiento]]. El catálogo pide dos; el plano dibuja solo este.",
  "No deja entrar agua ni barro al rodamiento ni salir su grasa.", ["Grasa por fuera del porta sprocket", "Rodamiento oxidado", "Labio rajado"],
  [["edad", "El labio se endurece."], ["humedad", "Con agua a presión, el agua pasa el labio."]], "cambia",
  "Al sacarlo se daña: va nuevo cada vez.", "taller", "Cámbialo cuando cambies el rodamiento del porta sprocket.",
  ["Retén roto → entra agua → el rodamiento se oxida y toma juego."], ["13", "16", "14"])
F("13", "Rodamiento del porta sprocket", "Rodamiento de bolas de 25 × 52 × 15 mm metido a presión en el [[14|porta sprocket]]; por dentro lleva el [[16|buje]].",
  "Deja girar el porta sprocket sobre el eje y aguanta el tirón de la cadena.", ["Porta sprocket con juego", "Sprocket que bambolea", "Ruido seco al girar la rueda con la cadena suelta"],
  [["desgaste", "Toma juego con la cadena muy tensa."], ["humedad", "Se oxida si el retén falla."]], "cambia",
  "No se repara: va nuevo, con retén nuevo.", "taller", "Revisa su juego cada vez que saques la rueda.",
  ["Rodamiento con juego → sprocket torcido → la cadena se gasta de un lado."], ["14", "16", "12"])
F("14", "Porta sprocket", "La pieza que lleva el [[10|sprocket]] atornillado y entra en el cubo del [[23|rin]] sobre el [[17|caucho]].",
  "Pasa el giro de la cadena a la rueda. Al sacar el eje queda suelto: el manual pide sostenerlo con la mano para que no caiga.",
  ["El sprocket bambolea", "Golpe al acelerar", "Huecos de los tornillos ovalados"],
  [["desgaste", "Se comen los asientos del caucho."], ["golpe", "Se raja si los tornillos del sprocket se aprietan chuecos."]], "repara",
  "Se le cambian rodamiento, retén y caucho; rajado, va nuevo.", "taller", "Revisa su juego cada vez que cambies el kit de arrastre.",
  ["Porta sprocket con juego → el sprocket se tuerce y la cadena se sale."], ["10", "17", "13", "15", "16"], ok=("que", "sirve"), extra=MPRx)
F("15", "Tornillos del sprocket", "Cuatro tornillos M10 × 1,25 × 35 que pasan por el [[14|porta sprocket]] y el [[10|sprocket]]; del otro lado cierran las [[11|tuercas]].",
  "Sostienen el sprocket junto con las tuercas: por ellos pasa todo el tirón de la cadena.", ["Tornillo flojo o doblado", "Sprocket que se mueve"],
  [["maluso", "Se doblan al apretar sin cruzar o con el sprocket torcido."]], "cambia", "Doblados o con la rosca dañada, nuevos.", "media",
  "Revísalos cada vez que cambies el sprocket.", ["Tornillo doblado → sprocket torcido → la cadena salta."], ["10", "11", "14"])
F("16", "Buje del porta sprocket", "Collar de acero que va dentro del [[13|rodamiento]] del [[14|porta sprocket]]; por él pasa el [[5|eje]].",
  "Hace que el apriete de la tuerca del eje caiga sobre el buje y no aplaste el rodamiento.", ["Porta sprocket con juego", "Rodamiento que se daña seguido"],
  [["desgaste", "Se raya o hace escalón si el rodamiento gira con juego."]], "cambia", "Gastado o con escalón, nuevo; si está bien, se vuelve a usar.", "taller",
  "Revísalo cuando cambies el rodamiento del porta sprocket.", ["Buje gastado → el rodamiento queda flojo → toma juego rápido."], ["13", "14", "5"])
F("17", "Caucho del porta sprocket", "Una sola pieza de caucho con tacos, metida en el cubo del [[23|rin]]; en ella encaja el [[14|porta sprocket]].",
  "Amortigua los tirones de la cadena al acelerar y al soltar, para que no lleguen secos a la transmisión.",
  ["«Tac» al acelerar y al soltar", "Porta sprocket que gira con juego dentro del cubo", "Caucho rajado o desmoronado"],
  [["edad", "Se endurece y se encoge con los años."], ["desgaste", "Los tirones lo van comiendo."]], "cambia",
  "Rajado, o si el porta sprocket gira con juego, va nuevo.", "facil", "Revísalo cada vez que saques la rueda o cambies el kit.",
  ["Caucho gastado → golpes secos → se gastan cadena, sprocket y piñón."], ["14", "23"])
F("18", "Rodamiento de la rueda (lado de la cadena)", "Rodamiento de bolas de 15 × 42 × 13 mm, con tapa, metido a presión en el cubo del lado de la cadena.",
  "Deja girar la rueda sobre el [[5|eje]] sin juego ni roce, junto con el [[20|otro rodamiento]].",
  ["Juego de lado a lado en la rueda", "Zumbido que sube con la velocidad", "Rueda que no gira libre con la cadena suelta"],
  [["desgaste", "Toma juego con los años y el barro."], ["humedad", "Se oxida con agua a presión."]], "cambia",
  "No se engrasa ni se repara. Si uno tiene juego, cambia los dos.", "taller", "Revísalos cada vez que saques la rueda.",
  ["Rodamiento con juego → la rueda se mueve → el sprocket y la cadena se desalinean."], ["19", "20", "23"])
F("19", "Buje separador de la rueda", "Tubo de acero dentro del cubo, entre los dos rodamientos de la rueda.",
  "Mantiene la distancia entre los [[18|rodamientos]]: al apretar el eje, la fuerza pasa por el tubo y no por las bolas.",
  ["Rodamientos que se dañan seguido", "Rueda dura después de apretar el eje"],
  [["maluso", "Se olvida o se arma corrido al cambiar los rodamientos."]], "cambia", "Casi nunca falla; doblado o corto, va nuevo.", "taller",
  "Revísalo cuando cambies los rodamientos.", ["Sin buje → el eje aprieta las bolas → los rodamientos se dañan."], ["18", "20", "5"])
F("20", "Rodamiento de la rueda (lado del disco)", "Rodamiento de bolas de 15 × 35 × 11 mm metido a presión en el cubo del lado del [[8|disco]].",
  "Deja girar la rueda sobre el [[5|eje]] sin juego, junto con el [[18|otro rodamiento]].",
  ["Juego de lado a lado en la rueda", "Disco que roza el cáliper", "Zumbido que sube con la velocidad"],
  [["desgaste", "Toma juego con los años y el barro."], ["humedad", "Se oxida con agua a presión."]], "cambia",
  "No se engrasa ni se repara. Si uno tiene juego, cambia los dos.", "taller", "Revísalos cada vez que saques la rueda.",
  ["Rodamiento con juego → el disco bambolea en el cáliper → pedal que vibra."], ["19", "18", "8"])
F("21", "Protector del rin", "Dos franjas que van en el borde del [[23|rin]], una por lado; en el plano es la línea roja del borde.",
  "Cuidan el borde del rin de rayones y le dan el filo de color.", ["Franja despegada o rota", "Borde del rin rayado"],
  [["sol", "El sol la reseca y se despega."], ["maluso", "Se rompe al cambiar la llanta con palancas."]], "cambia",
  "Es estética: despegada, va nueva; no afecta la marcha.", "facil", "Revísala cuando cambies la llanta.",
  ["Franja rota → el borde queda sin protección → se raya al desmontar la llanta."], ["23", "24"])
F("22", "Buje izquierdo del eje", "Collar de acero que va en el [[5|eje]], entre el [[12|retén]] del porta sprocket y el basculante, del lado de la cadena.",
  "Centra la rueda en el basculante para que el [[10|sprocket]] quede en línea con el piñón del motor.",
  ["Sprocket desalineado con el piñón", "Retén del porta sprocket rayado", "Buje gastado o con escalón"],
  [["desgaste", "Se raya contra el retén."], ["maluso", "Se olvida al armar."]], "cambia",
  "Gastado o rayado, va nuevo: si no, el retén pierde y el sprocket se ladea.", "facil", "Revísalo cada vez que saques la rueda.",
  ["Buje gastado → retén que pierde → rodamiento oxidado."], ["5", "12", "14"])
F("23", "Rin trasero", "Rin de aleación de 17 pulgadas con el cubo en una sola pieza; adentro van los [[18|rodamientos]] y el [[17|caucho]], y a la derecha el [[8|disco]].",
  "Sostiene la llanta sin neumático: el aire queda entre la llanta y el rin, por eso su borde debe estar sano.",
  ["Rueda que tambalea", "Llanta que pierde aire por el borde", "Golpe o rajadura en el borde"],
  [["golpe", "Se dobla o se raja con un hueco fuerte."], ["oxido", "El borde corroído deja escapar el aire."]], "cambia",
  "Rajado o doblado va nuevo: un rin de aleación soldado no es seguro.", "taller", "Revísalo cada vez que cambies la llanta.",
  ["Rin doblado → la llanta pierde aire y la rueda tambalea."], ["24", "1", "8", "17"])
F("24", "Llanta trasera", "Llanta 130/70 R17 sin neumático (tubeless). La ref. 24A es otra llanta de fábrica de la misma medida, con otro labrado.",
  "Agarra el piso y guarda el aire; sin neumático, un pinchazo pequeño pierde aire despacio.",
  ["Pierde aire", "Labrado gastado hasta el indicador", "Grietas a los lados o chichón"],
  [["desgaste", "Se gasta en el centro con la presión alta."], ["maluso", "Rodar con poca presión la calienta y la daña por dentro."]], "cambia",
  "Gastada al indicador o con chichón, va nueva; un pinchazo pequeño en la banda se repara por dentro en el taller.", "taller",
  "Mide la presión cada semana, en frío: 28 psi solo y 32 psi con pasajero.", ["Poca presión → la llanta se calienta → se gasta de lado y se daña."],
  ["23", "1", "21"], ok=("que", "cuando"), extra=["ok", f"{MP}, «Tyres» (p. 107 del PDF)"],
  cat=porref["24"]["cat"] + " · otra opción de fábrica: ref. 24A, 130X70 R17 62P ATT 455R TUBELESS (3MCY5037713R11)")
F("25", "Platinas de los tensores", "Dos platinas, una por lado, que van con los [[4|bloques tensores]] en la punta del basculante; su forma sale del plano.",
  "Hacen parte del tensor: dan apoyo al bloque y al [[3|tornillo de ajuste]] (detalle en el manual de servicio).", ["Platina doblada", "Tensor que se corre"],
  [["golpe", "Se dobla al forzar el tornillo con la tuerca del eje apretada."]], "cambia", "Doblada, va nueva.", "facil",
  "Revísalas cuando saques los tensores.", ["Platina doblada → el tensor no asienta → la rueda se corre."], ["4", "3", "28"])
F("26", "Arandelas de los tornillos de ajuste", "Dos arandelas M8, una en cada [[3|tornillo de ajuste]].",
  "Reparten el apoyo de la cabeza del tornillo para que no marque el [[28|tope]].", ["Arandela perdida", "Tope marcado por la cabeza del tornillo"],
  [["perdida", "Se pierde al sacar el tornillo."]], "cambia", "Perdida o deformada, va nueva.", "facil",
  "Revísalas cuando saques los tornillos de ajuste.", ["Sin arandela → la cabeza muerde el tope → el ajuste se corre."], ["3", "28"])
F("27", "Arandela del eje", "Arandela de 21,6 × 32 × 3 mm entre la [[2|tuerca]] del eje y el tensor del lado del disco.",
  "Reparte el apriete de la tuerca para que no marque el bloque tensor.", ["Arandela marcada o deformada", "Tuerca que se afloja"],
  [["perdida", "Se pierde al sacar la tuerca."]], "cambia", "Deformada o perdida, va nueva.", "facil",
  "Revísala cada vez que saques la rueda.", ["Sin arandela → la tuerca marca el tensor → el apriete se pierde."], ["2", "5", "4"], extra=MPRx)
F("28", "Topes de los tensores", "Dos piezas, una por lado, en la punta del basculante (el catálogo las llama también tensor de cadena); en ellas apoya el [[3|tornillo de ajuste]].",
  "Dan el punto fijo contra el que trabaja el tornillo para correr el bloque y el eje.", ["Tope doblado o rajado", "Tornillo de ajuste que no agarra"],
  [["golpe", "Se dobla al forzar el tornillo con la tuerca del eje apretada."]], "cambia", "Doblado o rajado, va nuevo.", "facil",
  "Revísalos cuando saques los tensores.", ["Tope doblado → el tornillo no empuja derecho → la rueda se cruza."], ["3", "4", "26"])

# ---------------- 1.ª revisora (30-nov, 3,0/3,5): el porta sprocket sale aparte, colgado con la cadena (manual p. 114) ----------------
d["pasos"][0]["t"] = "<b>Moto firme y fría.</b> Motor apagado, en neutro y con la rueda trasera en el aire: en el gato central o, si tu Apache no lo trae, en un caballete de taller. Quita el guardabarro interior trasero (hugger), como pide el manual."
d["pasos"][1]["t"] = "<b>Eje y cáliper.</b> Deja quietos los [[3|tornillos de ajuste]]. Quita la [[2|tuerca]] y la [[27|arandela]] y saca el [[5|eje]] hasta la mitad. Saca el cáliper del disco y la oreja; cuélgalo del basculante, nunca de la manguera."
d["pasos"][2]["t"] = "<b>Rueda afuera.</b> Saca el [[6|buje derecho]] y el eje del todo, y recoge el [[22|buje izquierdo]]. Sostén el [[14|porta sprocket]], que queda suelto, y cuélgalo con la cadena en el basculante. Baja la rueda con el [[8|disco]], con golpes suaves."
d["pasos"][3]["t"] = "<b>Porta sprocket y sprocket.</b> Saca la cadena del [[14|porta sprocket]] y saca el [[17|caucho]] para revisarlo. Para cambiar el [[10|sprocket]], quita en cruz las [[11|tuercas]] y saca los [[15|tornillos]]. Cadena, piñón y sprocket: juntos."
d["pasos"][8]["t"] = "<b>Al armar.</b> Porta sprocket con la cadena al cubo, luego la rueda al basculante; ranura del cáliper en la oreja, los dos bujes puestos. Juego 25–30 mm, marcas iguales, tuerca del eje al torque del manual de servicio. Prueba el freno."
for p in d["pasos"]:
    assert len(p["t"]) <= 250, (len(p["t"]), p["t"][:40])
FI = d["fichas"]
FI["14"]["sirve"] = FI["14"]["sirve"].replace("el manual pide sostenerlo con la mano para que no caiga.", "el manual pide sostenerlo con la mano y colgarlo con la cadena en el basculante.")
FI["6"]["fallas"] = [["maluso", "Se olvida al armar y el disco queda torcido en el cáliper."], ["desgaste", "Se raya o hace escalón con el uso."]]
FI["10"]["cat"] = FI["10"]["cat"].replace("y en el ref. 30 (NF321280)", "y quizá en el ref. 30 (NF321280, «pernos sprocket 8 mm»: contenido sin confirmar)")
FI["12"]["que"] = "Retén de caucho a presión en la salida del [[14|porta sprocket]], por fuera del [[13|rodamiento]]."
FI["25"]["que"] = FI["25"]["que"].replace("; su forma sale del plano.", ".")
FI["25"]["sirve"] = FI["25"]["sirve"].replace(" (detalle en el manual de servicio)", "")
FI["21"]["que"] = FI["21"]["que"].replace("; en el plano es la línea roja del borde", "")

# ---------------- «Cómo funciona», cadenas, «Cuándo» ----------------
FT = [
    "<b>1 · Motor en neutro.</b> El piñón del motor está quieto aunque el motor esté prendido: la cadena y la rueda no se mueven. La cadena cuelga un poco por abajo: ese es su juego.",
    "<b>2 · Arrancas en primera.</b> El piñón de 13 dientes jala la cadena por el tramo de arriba, que se tensa; el sprocket de 44 dientes gira más despacio y con más fuerza. El caucho se aprieta y suaviza el tirón.",
    "<b>3 · Andando con buen juego.</b> Con 25–30 mm de juego y las marcas de los dos tensores iguales, la cadena entra derecha en el sprocket y se gasta poco.",
    "<b>4 · Cadena floja y caucho gastado.</b> Al soltar y acelerar, la cadena da latigazos y golpea el basculante; con el caucho gastado se siente un «tac». Si sigue así, la cadena salta del sprocket.",
    "<b>5 · Ajustas con los tensores.</b> Moto apagada y en neutro: aflojas la tuerca del eje y giras igual los tornillos de ajuste hasta 25–30 mm de juego, con las marcas iguales. Aprietas la tuerca al torque del manual de servicio.",
]
for p, t in zip(d["funciona"]["pasos"], FT):
    assert len(t) <= 250, t[:30]
    p["t"] = t
    if p.get("s", {}).get("estado"): p["s"]["estado"] = p["s"]["estado"].replace("los cauchos amortiguan", "el caucho amortigua")
d["cadenas"] = [
    {"t": "Cadena sin lubricar", "p": [["4", "Corres los tensores hasta que ya no alcanzan."], ["10", "Con la cadena estirada, los dientes del sprocket se afilan y la cadena salta."], ["17", "Los tirones de la cadena floja rompen el caucho."]]},
    {"t": "Tensores desiguales", "p": [["4", "Corres un tensor más que el otro."], ["5", "El eje queda cruzado y la rueda no va en línea con el piñón."], ["13", "El rodamiento del porta sprocket recibe carga de lado y toma juego."]]},
    {"t": "Rodamiento de la rueda gastado", "p": [["20", "El rodamiento del lado del disco toma juego."], ["8", "El disco bambolea dentro del cáliper: el pedal vibra y las pastillas se gastan disparejas."], ["24", "La rueda baila y la llanta se gasta de lado."]]},
]
S_OK, S_AP = '<span class="esq-s-ok">Seguro</span>', '<span class="esq-s-ap">Aproximado</span>'
d["cuando"] = [
    {"que": "Cadena: limpiar y lubricar", "cuando": "Cada <b>500 km</b>; si llueve o la lavas, ese mismo día.", "tarea": "cadena-lubricar",
     "fuente": f"{MP}, cuadro de mantenimiento (pp. 91-94 del PDF) y «Drive chain» (pp. 112-113 del PDF). {S_OK}"},
    {"que": "Revisar el juego de la cadena", "cuando": "Cada vez que la lubricas: <b>25–30 mm</b> en el centro del tramo de abajo, con la moto quieta y en neutro.",
     "fuente": f"{MP}, «Drive chain» (pp. 112-113 del PDF). {S_OK}"},
    {"que": "Presión de la llanta trasera", "cuando": "Cada semana, en frío: <b>28 psi (2,00 kg/cm²)</b> solo el piloto y <b>32 psi (2,25 kg/cm²)</b> con pasajero.",
     "fuente": f"{MP}, «Tyres» (p. 107 del PDF). {S_OK}"},
    {"que": "Revisar pastillas y disco trasero", "cuando": "Cada <b>6.000 km o 6 meses</b>; cambia las pastillas en juego si el indicador pasa del límite.", "tarea": "pastillas-tras",
     "fuente": f"{MP}, cuadro de mantenimiento, fila «Brake shoe / pad wear» (pp. 92-93 del PDF) y p. 107 del PDF. {S_AP}"},
]

# ---------------- página ----------------
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · fig. 28", "titulo": "Rueda trasera y arrastre · TVS Apache RTR 160 4V",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la figura 28 del catálogo de partes TVS Apache RTR 160 4V (Colombia, 2026). El cáliper trasero va en otra figura."}
d["visor"] = {"titulo": "Rueda trasera", "sub": "Fig. 28 · 27 piezas · dibujo TallerYa"}
d["textos"]["laminaAria"] = "Dibujo de la rueda trasera y el kit de arrastre de la Apache RTR 160 4V. Cada número abre la ficha de su pieza."
d["textos"]["introFunciona"] = "Cómo llega la fuerza del motor a la rueda, en cinco pasos. A la izquierda, piñón, cadena y sprocket; a la derecha, el caucho del cubo y las marcas de los tensores."
d["textoArmado"] = "La rueda trasera vista desde el lado de la cadena. El disco y el cáliper van del otro lado, detrás de la rueda. Toca un grupo para ver sus piezas."
d["pie"] = "TallerYa · piloto del esquema · rueda trasera Apache RTR 160 4V · 30-nov-2026 · solo local"
d["moto"] = "tvs-apache160-4v"; d["catalogo"] = "tvs-apache160-4v"; d["figura"] = 28; d["intervalos"] = "tvs_apache_rtr_160_4v"; d["lamina"] = L
d["fuentes"] = {
    "aproximado": ["Dibujo propio de TallerYa, adaptado de la rueda trasera de otra lámina del esquema: vista desde el lado de la cadena, proporciones aproximadas.",
                   "La cadena, el piñón y el basculante son contexto, sin número; el cáliper trasero va en otra figura.",
                   "Función exacta de las platinas (25) y los topes (28) del tensor: forma según el plano.",
                   "Torques (eje, disco, sprocket) y espesor mínimo del disco: el manual de usuario no los trae («manual de servicio»)."],
    "seguro": ["Medidas de los rodamientos (25 × 52 × 15, 15 × 42 × 13 y 15 × 35 × 11 mm), de la arandela del eje (21,6 × 32 × 3 mm) y roscas (M14 × 1,5, M10 × 1,25 × 35, M8 × 45): descripciones del catálogo, fig. 28.", "Números, nombres, medidas y cantidades: catálogo de partes TVS Apache RTR 160 4V (Colombia, 2026), fig. 28 (pp. 37-38 del catálogo; 53-54 del PDF).",
               "Juego de la cadena 25–30 mm, presión 28/32 psi y orden del desmontaje (cáliper en el eje, buje derecho, porta sprocket suelto): manual de usuario (pp. 107, 112-114 del PDF)."],
    "lista": [CITA, f"{MP}, copia entregada por el usuario."],
}
d["pendientes"] = ["Torques de la tuerca del eje, los tornillos del disco y las tuercas del sprocket: el manual de usuario dice «torque especificado» sin cifra; falta el manual de servicio.",
                   "Dónde va el segundo retén (12): el catálogo pide dos y el plano dibuja uno.",
                   "Función exacta de las platinas (25) y los topes (28) del tensor.",
                   "Contenido del kit de arrastre ref. 30 (NF321280).",
                   "Espesor mínimo del disco trasero: manual de servicio."]
# 2.ª revisora (30-nov, 4,5/4,5 sin graves): menores
R2 = [("pasos", 1, "cuélgalo del basculante, nunca de la manguera.", "cuélgalo del basculante, nunca de la manguera. No pises el pedal."),
      ("pasos", 8, "Prueba el freno.", "Bombea y prueba el freno."),
      ("pasos", 3, "saca el [[17|caucho]] para revisarlo", "saca del cubo el [[17|caucho]] y revísalo"),
      ("pasos", 4, "rodamiento y retén nuevos, empujados por la pista de afuera y grasa en el labio.", "rodamiento nuevo empujado por la pista de afuera; retén nuevo con grasa en el labio.")]
for _, i, a_, b_ in R2:
    assert a_ in d["pasos"][i]["t"], a_
    d["pasos"][i]["t"] = d["pasos"][i]["t"].replace(a_, b_)
    assert len(d["pasos"][i]["t"]) <= 250, (i, len(d["pasos"][i]["t"]))
d["cadenas"][0]["p"][0][1] = "La cadena seca se estira y corres los tensores hasta que ya no alcanzan."
FI["6"]["sirve"] = FI["6"]["sirve"].replace("El manual pide no olvidarlo al armar.", "El manual lo nombra al sacar la rueda: no lo olvides al armar.")
FI["10"]["cat"] = FI["10"]["cat"].replace("contenido sin confirmar)", "contenido sin confirmar; los tornillos de esta figura son M10)")
for k in ("18", "20"): FI[k]["cuando"] = "Revísalo cada vez que saques la rueda."
d["v2"].pop("deriva", None)
d = reemplazar(d, [(r"re:\[\[x15?\|([^\]]+)\]\]", r"\1")])
_s = json.dumps(d, ensure_ascii=False)
for malo in ("\\u0001", "Yamaha", "Honda", "CB 125F", "Crypton", "tambor", "F-13", "F-22", "88 N·m", "41 dientes", "45 dientes", "25–35", "contratuerca", "esparrago", "espárrago", " cauchos", "Cauchos del"):
    assert malo not in _s, (malo, [m.start() for m in re.finditer(re.escape(malo), _s)][:3], _s[max(0,_s.find(malo)-120):_s.find(malo)+40])
guardar(L, d)
final(L)
