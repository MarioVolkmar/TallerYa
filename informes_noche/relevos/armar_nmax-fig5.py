"""Arma motor/datos/nmax-fig5.json (bomba de agua NMAX 155) desde el esqueleto (sin hermana).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig5.py"""
import json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig5"
d = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
F = d["fichas"]
OK = '<span class="esq-s-ok">Seguro</span>'
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"

def com(i, tipo, x, y, p=None, vis="exp", oculto=True, et=(0, -26), anc=None):
    q = {"id": i, "n": i, "comun": tipo, "p": dict(p or {}, x=x, y=y), "anc": list(anc or [x, y]), "et": list(et), "vis": vis}
    if oculto: q["oculto"] = True
    return q
def arte(i, fn, anc, et, vis="arm", oculto=False):
    q = {"id": i, "n": i, "arte": fn, "anc": anc, "et": et, "vis": vis}
    if oculto: q["oculto"] = True
    return q

C = (470, 360)
d["piezas"] = [
    arte("4", "arteCaja", [600, 300], [56, 0]),
    com("11", "oring", C[0], C[1], {"r": 40, "g": 3}),
    com("14", "oring", 382, 190, {"r": 13, "g": 2.5}),
    com("10", "pasador", 340, 492, {"r": 5, "largo": 14, "copias": [[0, 0], [260, 0]]}),
    com("7", "rodamiento", C[0], C[1], {"r": 22, "ri": 8, "ancho": 8, "copias": [[0, 0], [34, -22]]}),
    com("6", "seguro", C[0], C[1], {"r": 10}),
    com("2", "reten", C[0], C[1], {"r": 24, "ri": 8, "ancho": 7}),
    arte("5", "arteRotor", [470, 360], [0, -66], vis="exp", oculto=True),
    com("3", "oring", C[0], C[1], {"r": 96, "g": 3.5}),
    arte("1", "arteTapa", [430, 330], [-70, 40]),
    com("9", "arandela", 470, 242, {"r": 11, "ri": 6, "e": 2}),
    com("8", "tornillo", 470, 242, {"cabeza": 8, "brida": 11, "largo": 20, "d": 6, "copias": [[0, 0], [-98, 52], [98, 52]]}, vis="arm", oculto=False, et=(0, -40)),
    com("12", "tornillo", 574, 206, {"cabeza": 8, "brida": 11, "largo": 25, "d": 6}, vis="arm", oculto=False, et=(44, -18)),
    com("13", "tornillo", 340, 492, {"cabeza": 8, "brida": 11, "largo": 45, "d": 6, "copias": [[0, 0], [260, 0]]}, vis="arm", oculto=False, et=(-40, 22)),
]
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["arte"] = L
d["comun"] = {"atras": [0.5, -0.32], "sombra": "url(#r5Sombra)", "colores": {"acero": "url(#r5Acero)", "cromo": "url(#r5Acero)", "rosca": "url(#r5AlumOsc)", "plast": "url(#r5Plast)"}}
d["encuadreArmado"] = [200, 80, 600, 466.7]

d["v2"]["grupos"] = [
    {"id": "tapa", "nombre": "Tapa y drenaje", "corto": "Tapa", "piezas": ["1", "3", "9"],
     "torn": [{"nombre": "Tornillos de la tapa", "corto": "Tornillos", "ids": ["8"], "cant": 3},
              {"nombre": "Tornillos largos de la tapa y la caja", "corto": "Tornillos largos", "ids": ["13"], "cant": 2}], "pasos": [0], "marca": [470, 420]},
    {"id": "caja", "nombre": "Caja, eje y sello", "corto": "Caja", "piezas": ["4", "10", "11", "14", "5", "2", "7", "6"],
     "torn": [{"nombre": "Tornillo corto de la caja", "corto": "Tornillo", "ids": ["12"], "cant": 1}], "pasos": [1, 2], "marca": [600, 300]},
]
d["pasos"] = [
    {"m": {"8": [-300, 190], "9": [-250, 110], "1": [-280, 170], "3": [-40, 250], "13": [0, 120]},
     "t": "<b>Drenaje y tapa.</b> <b>Motor frío.</b> Recipiente abajo: quita el [[8|tornillo]] de drenaje con su [[9|arandela]]. Suelta la manguera del radiador (fig. 6), los otros dos tornillos y la [[1|tapa]] con su [[3|o-ring]]. Al armar: arandela y o-ring nuevos."},
    {"m": {"4": [60, -40], "12": [60, -150], "10": [0, 170], "11": [-250, -200], "14": [-230, -130]},
     "t": "<b>Caja (taller).</b> Quita el [[12|tornillo corto]] y los dos [[13|largos]] y saca la [[4|caja]] derecho, sin palanca: el eje se suelta del árbol de levas (fig. 4). Salen los [[10|pasadores]] y los o-rings [[11|grande]] y [[14|chico]]: van nuevos."},
    {"m": {"5": [260, 190], "2": [270, 60], "7": [290, -140], "6": [340, -230]},
     "t": "<b>Eje y sello (taller, prensa).</b> Quita el [[6|seguro]] de la punta del eje y saca el [[5|eje con rotor]] por el lado del rotor; luego a prensa los [[7|rodamientos]] y el [[2|sello]]. Al armar: sello nuevo, rodamientos derechos, el eje y al final el seguro en su ranura."},
]
d["textoArmado"] = "Armado: la bomba va pegada al costado de la culata; la punta del árbol de levas mueve su eje y el rotor empuja el refrigerante que llega del radiador hacia el cilindro."
d["sujeta"] = {"8": ["1", "9"], "1": ["3"], "12": ["4"], "13": ["1", "4"], "4": ["10", "11", "14", "5"], "6": ["5"], "5": ["2", "7"]}
d["ordenChips"] = ["1", "3", "8", "9", "4", "10", "11", "12", "13", "14", "5", "2", "7", "6"]
d["ocultas"] = ["2", "3", "5", "6", "7", "9", "10", "11", "14"]

def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None, cert=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision,
                porque=porque, dif=dif, cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}, **(cd or {})))
    for c in cert or []:
        F[n]["certeza"].append(c)

REF = "Cambio del refrigerante cada 24.000 km o 24 meses; nivel del depósito antes de rodar, en frío."
RCERT = [["ok", f"Refrigerante cada 24.000 km o 24 meses y nivel antes de cada uso: {PROP}, págs. 9-15 a 9-17 y cuadro de mantenimiento."]]
MOV = [["ap", "Bomba movida por la punta del árbol de levas, en el costado de la culata: disposición del plano (caja «cylinder head side cover 3») y de la fig. 4; sin manual de servicio."]]
ficha("1", "Tapa de la bomba", "El plato de aluminio que cierra la bomba por fuera, con la boca donde entra la manguera que viene del radiador y el tornillo de drenaje abajo.",
      "Forma la cámara donde gira el [[5|rotor]] y lleva el refrigerante frío a su centro.",
      ["Gotea por el borde de la tapa.", "Gotea por el tornillo de drenaje."], [["edad", "El o-ring se endurece y deja de sellar."], ["humedad", "Agua de la llave la corroe por dentro."]],
      "reutiliza", "Sana se vuelve a usar con [[3|o-ring]] nuevo; corroída o rajada, nueva. Al armar: tornillos parejos al torque del manual de servicio.", "facil", REF,
      ["Tapa que rezuma → baja el nivel → el motor se recalienta."], ["3", "8", "9", "13", "5"], {"cuando": "ok"}, RCERT)
ficha("2", "Sello de la bomba", "El sello mecánico que va metido a presión en la [[4|caja]], alrededor del eje del [[5|rotor]].",
      "Separa el refrigerante de la cámara del lado del aceite y de los [[7|rodamientos]].",
      ["Gota de refrigerante debajo de la caja.", "Aceite lechoso o color café con leche.", "Baja el nivel del depósito sin fuga a la vista."],
      [["edad", "Las caras del sello se gastan con los kilómetros."], ["humedad", "Refrigerante viejo o agua de la llave deja sarro que raya el sello."]],
      "cambia", "Si gotea va nuevo, y siempre que saques el eje: no se repara. Se monta a prensa y derecho.", "taller", "Míralo con cada cambio de refrigerante (24.000 km o 2 años), si gotea o cuando saques el eje.",
      ["Sello que pasa → refrigerante al lado del aceite → aceite lechoso → desgaste del motor."], ["5", "4", "7"], {}, [["ap", "Si el sello pasa, el refrigerante puede llegar al aceite o gotear por la caja: práctica de taller."]])
ficha("3", "O-ring de la tapa", "El anillo de caucho grande que sella la unión de la [[1|tapa]] con la [[4|caja]].", "No deja salir refrigerante por el borde de la tapa.",
      ["Gotea por el borde de la tapa."], [["edad", "Se endurece con el calor."], ["maluso", "Se pellizca si se monta seco o torcido."]],
      "cambia", "Cada vez que abras la tapa va nuevo.", "facil", "Cuando abras la tapa.", ["O-ring duro → gotea → baja el nivel."], ["1", "4"], {"cuando": "ap"})
ficha("4", "Caja de la bomba", "La tapa de aluminio que va pegada al costado de la culata y aloja el eje, el sello y los rodamientos; por arriba manda el refrigerante al cilindro.",
      "Sostiene el eje alineado con el árbol de levas y guía el refrigerante del [[5|rotor]] al motor.",
      ["Fuga entre la caja y la culata.", "Gota bajo la bomba."], [["edad", "Los o-rings de su unión se endurecen."], ["maluso", "Sacarla con palanca rompe el borde o las orejas."]],
      "reutiliza", "Sana se vuelve a usar con o-rings nuevos; rajada o con el asiento del sello gastado, nueva.", "taller", "Cuando cambies el sello o los rodamientos.",
      ["Caja rajada → fuga → el motor se recalienta."], ["11", "14", "10", "12", "13", "2"], {"que": "ap"}, MOV)
ficha("5", "Eje con rotor", "El eje de acero con el rotor de aspas curvas en la punta; la otra punta encaja en el árbol de levas (fig. 4).",
      "Gira con el árbol de levas, a la mitad de las rpm del motor, y empuja el refrigerante del centro hacia el borde y al cilindro.",
      ["El motor se recalienta aunque el nivel esté bien.", "Ruido o zumbido en la bomba."], [["humedad", "Agua de la llave corroe las aspas y deja sarro."], ["desgaste", "El eje se gasta donde trabaja el sello."]],
      "reutiliza", "Con aspas comidas o el eje rayado va nuevo, con sello nuevo.", "taller", "Cuando cambies el sello o los rodamientos.",
      ["Aspas comidas → mueve poco refrigerante → el motor se recalienta."], ["2", "7", "6", "4"], {"que": "ap"}, MOV)
ficha("6", "Seguro del eje", "El anillo de acero abierto que va en la ranura de la punta del [[5|eje]], del lado de la culata, detrás de los [[7|rodamientos]].", "Traba el [[5|eje]] contra los [[7|rodamientos]] para que no se corra hacia el rotor.",
      ["Ruido o juego del eje."], [["maluso", "Se deforma si se saca o se pone sin la pinza adecuada."]],
      "cambia", "Deformado o flojo en su ranura va nuevo; se pone con pinza de seguros y bien metido en toda la ranura del eje.", "taller", "Cuando saques el eje.", ["Seguro fuera de su ranura → el eje se corre → daña el sello."], ["5", "7"], {"cuando": "ap"})
ficha("7", "Rodamientos del eje", "Los dos rodamientos de bolas que sostienen el eje del [[5|rotor]] dentro de la [[4|caja]].", "Dejan girar el eje suave y centrado.",
      ["Zumbido que sube con las rpm.", "Juego del rotor al moverlo con la mano."], [["desgaste", "Las bolas y las pistas se gastan con los kilómetros."], ["humedad", "Si el sello pasa, el refrigerante los oxida."]],
      "cambia", "Ásperos o con juego van nuevos, los dos, a prensa y derechos, con sello nuevo.", "taller", "Gíralos con la mano cuando saques la caja.",
      ["Rodamiento con juego → el eje se descentra → daña el sello → gotea."], ["5", "6", "2"], {"cuando": "ap"})
ficha("8", "Tornillos de la tapa", "Los tres tornillos con brida que sujetan la [[1|tapa]] a la caja; el de abajo es el de drenaje.", "Aprietan la tapa contra su o-ring; el de abajo deja vaciar el refrigerante.",
      ["Gotea por la tapa o por el drenaje."], [["maluso", "Apretados de más se barre la rosca del aluminio."]],
      "reutiliza", "Sanos se vuelven a usar. Al armar: parejos, en cruz y al torque del manual de servicio.", "facil", "Cuando cambies el refrigerante.",
      ["Rosca barrida → la tapa no aprieta → gotea."], ["1", "9", "3"], {"cuando": "ap"}, [["ap", "Cuál de los tres es el de drenaje: plano (el de la oreja de abajo, con su arandela); práctica de taller."]])
ficha("9", "Arandela del drenaje", "La arandela de sello que va bajo el [[8|tornillo]] de drenaje.", "Sella el tornillo de drenaje para que no gotee.",
      ["Gota en el tornillo de drenaje."], [["edad", "Se aplasta al apretar y ya no vuelve a sellar igual."]],
      "cambia", "Va nueva cada vez que abras el drenaje.", "facil", "Cuando cambies el refrigerante.", ["Arandela vieja → gotea → baja el nivel."], ["8", "1"], {"cuando": "ap"})
ficha("10", "Pasadores guía", "Los dos pasadores huecos que centran la [[4|caja]] sobre la culata.", "Alinean la caja para que el eje entre derecho en el árbol de levas.",
      ["Fuga en la unión de la caja.", "La caja no asienta pareja."], [["maluso", "Se pierden o se caen al motor al desarmar."]],
      "reutiliza", "Sanos se vuelven a usar; si salen golpeados, nuevos. Que no falte ninguno al armar.", "taller", "Cuando saques la caja.", ["Pasador olvidado → caja torcida → el eje roza → daña el sello."], ["4", "11"], {"cuando": "ap"})
ficha("11", "O-ring grande de la caja", "El anillo de caucho grande que sella la unión de la [[4|caja]] con la culata, alrededor del eje.", "No deja salir aceite por esa unión.",
      ["Rezuma aceite entre la caja y la culata."], [["edad", "Se endurece con el calor del motor."], ["maluso", "Se pellizca si se monta seco o torcido."]],
      "cambia", "Cada vez que saques la caja va nuevo, untado con aceite.", "taller", "Cuando saques la caja.", ["O-ring duro → rezuma aceite → baja el nivel del aceite."], ["4", "14"], {"cuando": "ap", "sirve": "ap"})
ficha("12", "Tornillo corto de la caja", "El tornillo con brida de la oreja de arriba de la [[4|caja]].", "Aprieta la caja contra la culata.",
      ["Fuga en la unión de la caja."], [["maluso", "Apretado de más se barre la rosca de la culata."]],
      "reutiliza", "Sano se vuelve a usar. Al armar: al torque del manual de servicio y no lo cambies de hueco con los largos de la tapa.", "taller", "Cuando saques la caja.",
      ["Tornillo largo en el hueco corto → toca fondo → la caja queda floja."], ["4", "13"], {"cuando": "ap"})
ficha("13", "Tornillos largos de la tapa y la caja", "Los dos tornillos con brida de las orejas de abajo de la [[4|caja]].", "Aprietan la caja contra la culata.",
      ["Fuga en la unión de la caja."], [["maluso", "Apretados de más se barre la rosca de la culata."]],
      "reutiliza", "Sanos se vuelven a usar. Al armar: parejos y al torque del manual de servicio.", "taller", "Cuando saques la caja.",
      ["Tornillo flojo → la caja no asienta → fuga."], ["4", "1", "12"], {"cuando": "ap"})
ficha("14", "O-ring chico de la caja", "El anillo de caucho chico de la salida de la [[4|caja]] hacia el cilindro.", "Sella el paso del refrigerante de la bomba al motor.",
      ["Gota de refrigerante entre la caja y el motor."], [["edad", "Se endurece con el calor."], ["maluso", "Se pellizca si se monta seco o torcido."]],
      "cambia", "Cada vez que saques la caja va nuevo.", "taller", "Cuando saques la caja.", ["O-ring duro → gotea → baja el nivel."], ["4", "11"], {"cuando": "ap", "que": "ap", "sirve": "ap"},
      [["ap", "Ubicación del o-ring chico (salida de la caja al cilindro): plano; sin manual de servicio."]])
d["nombres"] = {n: F[n]["nombre"] for n in F}

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Motor apagado.</b> La bomba no tiene motor propio: su [[5|eje]] encaja en la punta del árbol de levas (fig. 4). Con el motor quieto, nada se mueve.", "s": {"rpm": 0}},
    {"t": "<b>2 · Ralentí.</b> El árbol de levas gira a la mitad que el cigüeñal, y la bomba igual: el [[5|rotor]] mueve poco refrigerante, lo justo para el motor en reposo.", "s": {"rpm": 1700}},
    {"t": "<b>3 · Acelerando.</b> Más rpm, más caudal: el refrigerante frío del radiador entra al centro del [[5|rotor]], las aspas lo tiran hacia el borde y la [[4|caja]] lo manda al cilindro.", "s": {"rpm": 7000}},
    {"t": "<b>4 · El sello y los rodamientos.</b> Los dos [[7|rodamientos]] sostienen el eje y el [[2|sello]] separa el refrigerante del lado del aceite. Sello sano = caja seca por fuera.", "s": {"rpm": 4000}},
    {"t": "<b>5 · Cuando el sello pasa.</b> El refrigerante gotea por la caja o se mezcla con el aceite (lechoso). Va [[2|sello]] nuevo y se revisan los [[7|rodamientos]]; usa siempre refrigerante, no agua.", "s": {"rpm": 4000, "fuga": 1}},
]}
d["textos"] = {"pestanasAria": "Qué ver de la bomba de agua", "laminaAria": "Dibujo simplificado de la caja de la bomba pegada a la culata, su tapa con la boca del radiador y, desarmados, el eje con rotor, el sello, los rodamientos y el seguro de la NMAX 155.",
               "introFunciona": "El árbol de levas mueve la bomba; el rotor empuja el refrigerante del radiador hacia el cilindro.",
               "introCadenas": "Casi siempre empieza con refrigerante viejo o agua de la llave, y termina en el sello.",
               "introCuando": "Lo que pide el manual para el refrigerante, y qué mirar en la bomba."}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 5", "titulo": "Bomba de agua · Yamaha NMAX 155", "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la lámina 5 del catálogo de partes (NMAX BBE4)."}
d["visor"] = {"titulo": "Bomba de agua", "sub": "Lámina 5 · 14 piezas"}
d["pie"] = "Esquema pedagógico de TallerYa. Torques y medidas: manual de servicio Yamaha."
d["cadenas"] = [
    {"t": "Agua de la llave", "p": [["5", "Sin refrigerante, el agua corroe las aspas del rotor y deja sarro."], ["2", "El sarro raya las caras del sello."], ["4", "Gotea por la caja y baja el nivel: el motor se recalienta."]]},
    {"t": "Sello que pasa", "p": [["2", "El sello gastado deja pasar refrigerante."], ["7", "El agua llega a los rodamientos y los oxida."], ["5", "El eje juega, zumba y la fuga crece."]]},
    {"t": "Caja sacada a palanca", "p": [["4", "La palanca marca el borde de la caja."], ["11", "El o-ring no asienta y rezuma."], ["10", "Si se cae un pasador al motor, hay que buscarlo antes de arrancar."]]},
]
q0 = d["cuando"][0]
d["cuando"] = [
    dict(q0, que="Refrigerante: cambiar", cuando="Cada <b>24.000 km</b> o <b>24 meses</b> (en el taller), con arandela de drenaje nueva."),
    {"que": "Nivel del depósito", "cuando": "Antes de cada uso, con el <b>motor frío</b>.", "fuente": f"{PROP}, págs. 9-15 y 9-16 {OK}"},
    {"que": "Fugas en la bomba", "cuando": "Con cada cambio de aceite, mira si hay gotas bajo la bomba y si el aceite sale lechoso.", "fuente": f"Práctica de taller; no hay manual de servicio de la NMAX en la carpeta {AP}"},
]
d["fuentes"] = {
    "seguro": ["Números, nombres, cantidades y códigos: catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 5 «Water pump».",
               f"Refrigerante cada 24.000 km o 24 meses y nivel antes de cada uso: {PROP}, págs. 9-15 a 9-17 y cuadro de mantenimiento."],
    "aproximado": ["Dibujo simplificado de lado (lado de la moto sin comprobar), con el eje hacia el lector: el eje, el sello, los rodamientos y el seguro solo se ven desarmados.",
                   "Bomba movida por la punta del árbol de levas, orden del desarme, cuál tornillo es el de drenaje y dónde va el o-ring chico: plano y práctica de taller (no hay manual de servicio de la NMAX en la carpeta).",
                   "Rpm de ralentí y de aceleración en «Cómo funciona»: aprox. Torques: sin dato (manual de servicio).",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": ["Catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 5.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torques de los tornillos de la tapa, de la caja y del drenaje: no hay manual de servicio de la NMAX.",
                   "Cómo encaja el eje en el árbol de levas, hacia dónde sale el eje a prensa y si la caja tiene agujero testigo: confirmar con el manual de servicio.",
                   "3D: ninguno por ahora (el rotor sería candidato a `torno`)."]
d["v2"]["con3d"] = []
d["v2"]["inicio"] = "Piezas de la bomba"
d["radioToqueMin"] = 9

(D / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
for c in ([sys.executable, str(M / "separar_numeros.py"), str(D / f"{L}.json"), "--escribir"],
          [sys.executable, str(M / "aplicar_hallazgos.py"), "--reaplicar", L]):
    if c[-1] == L and not (D / f"{L}.hallazgos.json").exists():
        continue
    r = subprocess.run(c, capture_output=True, text=True, encoding="utf-8")
    print((r.stdout + r.stderr).strip()[-300:])
for p in d["pasos"] + d["funciona"]["pasos"]:
    t = re.sub(r"\[\[[^|]+\|([^\]]+)\]\]", r"\1", re.sub("<[^>]+>", "", p["t"]))
    if len(t) > 250: print("paso largo", len(t), t[:40])
