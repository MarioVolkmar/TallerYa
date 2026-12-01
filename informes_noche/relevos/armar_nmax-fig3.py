"""Arma motor/datos/nmax-fig3.json (válvulas y balancines NMAX 155) desde el esqueleto (sin hermana).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig3.py"""
import json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig3"
d = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
F = d["fichas"]
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"
DX = 360  # de la válvula de admisión a la de escape

def com(i, tipo, x, y, p=None, vis="exp", oculto=False, et=(0, -26), eje="vertical"):
    q = {"id": i, "n": i, "comun": tipo, "p": dict(p or {}, x=x, y=y), "anc": [x, y], "et": list(et), "vis": vis}
    if eje: q["p"]["eje"] = eje
    if oculto: q["oculto"] = True
    return q
def arte(i, fn, anc, et, vis="arm", oculto=False):
    q = {"id": i, "n": i, "arte": fn, "anc": anc, "et": et, "vis": vis}
    if oculto: q["oculto"] = True
    return q
C2 = {"copias": [[0, 0], [DX, 0]]}
d["piezas"] = [
    arte("1", "arteValvulaAdm", [220, 380], [-46, 0]),
    arte("2", "arteValvulaEsc", [580, 380], [46, 0]),
    com("3", "reten", 220, 306, dict(C2, r=7, ri=3.5, ancho=8), oculto=True, et=(-40, 6)),
    com("7", "arandela", 220, 298, dict(C2, r=17, ri=6, e=3), oculto=True, et=(40, 8)),
    com("4", "resorte", 220, 250, dict(C2, r=15, largo=90, vueltas=7), vis="arm", et=(-42, 0)),
    com("6", "arandela", 220, 198, dict(C2, r=16, ri=5, e=6), vis="arm", et=(42, -4)),
    com("5", "seguro", 220, 202, dict(C2, r=6), oculto=True, et=(-40, 4)),
    arte("13", "arteBalEsc", [480, 140], [30, -36]),
    arte("8", "arteBalAdm", [320, 140], [-62, 12]),
    com("11", "resorte", 330, 178, {"r": 6, "largo": 18, "vueltas": 4, "alambre": 2.4}, oculto=True, et=(30, 14)),
    com("9", "tornillo", 220, 160, {"cabeza": 5, "d": 5, "largo": 16, "copias": [[0, 0]]}, oculto=True, et=(34, -16)),
    com("10", "tuerca", 220, 170, {"r": 7, "alto": 5}, vis="arm", et=(-36, -4)),
    com("14", "tornillo", 580, 160, {"cabeza": 5, "d": 5, "largo": 16}, oculto=True, et=(-34, -16)),
    com("15", "tuerca", 580, 170, {"r": 7, "alto": 5}, vis="arm", et=(36, -4)),
    arte("16", "arteEjes", [510, 128], [0, 30], vis="exp", oculto=True),
    arte("12", "artePlaquita", [290, 128], [-34, 8], vis="exp"),
    com("18", "placa", 400, 110, {"contorno": [[-128, -10], [128, -10], [128, 10], [-128, 10]], "huecos": [[-70, 0, 4], [70, 0, 4], [0, 0, 4]], "e": 3, "material": "acero"}, vis="arm", et=(0, 26), eje=None),
    com("17", "tornillo", 330, 110, {"cabeza": 7, "tipo": "allen", "copias": [[0, 0], [140, 0]]}, vis="arm", et=(-30, -24), eje=None),
    com("19", "tornillo", 400, 110, {"cabeza": 7, "brida": 10}, vis="arm", et=(28, -24), eje=None),
]
del d["piezas"][10]["p"]["copias"]
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["arte"] = L
d["comun"] = {"atras": [0.5, -0.32], "sombra": "url(#v3Sombra)", "colores": {"acero": "url(#v3Acero)", "cromo": "url(#v3Acero)", "rosca": "url(#v3AceroOsc)", "plast": "url(#v3Plast)"}}
d["encuadreArmado"] = [80, 60, 640, 497.8]

d["v2"]["grupos"] = [
    {"id": "placa", "nombre": "Placa y ejes de los balancines", "corto": "Placa y ejes", "piezas": ["18", "16", "12"],
     "torn": [{"nombre": "Tornillos allen de la placa", "corto": "Allen", "ids": ["17"], "cant": 2}, {"nombre": "Tornillo de la placa", "corto": "Tornillo", "ids": ["19"], "cant": 1}], "pasos": [0, 1], "marca": [400, 88]},
    {"id": "bal-adm", "nombre": "Balancín de admisión (VVA)", "corto": "Bal. admisión", "piezas": ["8", "9", "10", "11"], "torn": [], "pasos": [2], "marca": [262, 112]},
    {"id": "bal-esc", "nombre": "Balancín de escape", "corto": "Bal. escape", "piezas": ["13", "14", "15"], "torn": [], "pasos": [2], "marca": [538, 112]},
    {"id": "valvulas", "nombre": "Válvulas y resortes", "corto": "Válvulas", "piezas": ["1", "2", "3", "4", "5", "6", "7"], "torn": [], "pasos": [3], "marca": [400, 300]},
]
d["pasos"] = [
    {"m": {"17": [0, -120], "19": [0, -150], "18": [0, -80]},
     "t": "<b>Placa (taller).</b> <b>Motor frío</b>, tapa de la culata fuera (fig. 1) y PMS de compresión (fig. 4). Quita los dos [[17|tornillos allen]] y el [[19|tornillo]] y saca la [[18|placa]]. Al armar: tornillos al torque del manual de servicio."},
    {"m": {"16": [150, -110], "12": [-150, -110]},
     "t": "<b>Ejes (taller).</b> Saca la [[12|plaquita]] y tira de los [[16|ejes]] de los balancines con un tornillo enroscado en su punta. Marca cuál es de admisión y cuál de escape. Al armar: aceite de motor en los ejes."},
    {"m": {"8": [-150, -40], "9": [-170, -100], "10": [-160, -60], "11": [-110, 40], "13": [150, -40], "14": [170, -100], "15": [160, -60]},
     "t": "<b>Balancines (taller).</b> Saca el [[8|balancín de admisión]] con su [[11|resorte]] y el [[13|de escape]], cada uno con su [[9|tornillo de ajuste]] y [[10|tuerca]]. Al armar: aceite en el rodillo y holgura en frío con galga."},
    {"m": {"5": [-70, -150], "6": [0, -120], "4": [0, -40], "7": [60, 30], "3": [-60, 40], "1": [0, 120], "2": [0, 120]},
     "t": "<b>Válvulas (taller).</b> Con la culata fuera (fig. 2) comprime el [[4|resorte]] con prensa de válvulas y saca los [[5|seguros]], el [[6|platillo]], el resorte y el [[7|asiento]]; saca la [[1|válvula]] y el [[3|retén]]. Al armar: retén nuevo."},
]
d["textoArmado"] = "Armado (de lado, culata en corte): la leva empuja el rodillo de cada balancín, el balancín gira en su eje y su tornillo de ajuste abre la válvula; el resorte la cierra."
d["sujeta"] = {"17": ["18"], "19": ["18"], "18": ["16", "12"], "12": ["16"], "16": ["8", "13"], "8": ["9", "10", "11"], "13": ["14", "15"], "5": ["6", "4", "7", "1", "2", "3"]}
d["ordenChips"] = ["17", "19", "18", "12", "16", "8", "11", "9", "10", "13", "14", "15", "5", "6", "4", "7", "3", "1", "2"]
d["ocultas"] = ["3", "5", "7", "9", "11", "14", "16"]

def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None, cert=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision,
                porque=porque, dif=dif, cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}, **(cd or {})))
    for c in cert or []:
        F[n]["certeza"].append(c)

HOL = "Holgura de válvulas: a los 1.000 km y luego cada 6.000 km o 6 meses, en frío y en el taller."
HCERT = [["ok", f"Holgura de válvulas a los 1.000 km y luego cada 6.000 km o 6 meses: {PROP}, cuadro de mantenimiento (pág. 9-2, fila «Holgura de la válvula»)."]]
TIC = "Tic-tac metálico en la culata, más claro en mínimo."
FALTA = "Mínimo inestable, cuesta prender en frío y falta fuerza."
ficha("1", "Válvula de admisión", "Las dos válvulas de acero de cabeza ancha, del lado del cuerpo de aceleración.", "Abren para dejar entrar la mezcla de aire y gasolina al cilindro y cierran para la compresión.",
      [FALTA, "Contra explosión en la admisión."], [["maluso", "Sin holgura no cierran del todo y el asiento se quema."], ["desgaste", "Carbón en la cabeza por aceite que pasa por el retén."]],
      "cambia", "Torcida, quemada o con el vástago gastado va nueva y se asienta. Las dos de admisión se revisan juntas.", "taller", HOL,
      ["Holgura cerrada → la válvula no asienta → pierde compresión → no prende en frío."], ["4", "8", "3"], {"cuando": "ok"}, HCERT)
ficha("2", "Válvula de escape", "Las dos válvulas del lado del escape, de cabeza un poco más chica que las de admisión.", "Abren para dejar salir los gases quemados y cierran para la compresión.",
      [FALTA, "Explosiones en el escape al soltar el acelerador."], [["maluso", "Sin holgura no cierran y se queman con el calor de los gases."], ["desgaste", "El asiento se gasta y la holgura se cierra con los kilómetros."]],
      "cambia", "Quemada o torcida va nueva y se asienta; es la que más calor aguanta.", "taller", HOL,
      ["Holgura cerrada → la válvula no asienta → los gases la queman → pierde compresión."], ["4", "13", "3"], {"cuando": "ok", "que": "ap"}, HCERT)
ficha("3", "Retén de válvula", "Los cuatro retenes de caucho que abrazan el vástago de cada válvula encima de su guía.", "No dejan que el aceite de la culata baje por el vástago al cilindro.",
      ["Humo azul al prender en frío o al soltar el acelerador en bajada.", "Baja el aceite sin goteras."], [["edad", "El caucho se endurece con el calor."]],
      "cambia", "Se cambian siempre que saques las válvulas: no se reutilizan.", "taller", "Cada vez que saques las válvulas.",
      ["Retén duro → aceite al cilindro → humo azul → carbón en la válvula."], ["1", "2"], {"cuando": "ap"})
ficha("4", "Resorte de válvula", "Los cuatro resortes de acero, uno por válvula, entre el [[7|asiento]] y el [[6|platillo]].", "Cierran la válvula con fuerza después de que la leva la abre.",
      ["Pierde fuerza arriba de rpm.", TIC], [["desgaste", "Pierden fuerza con el calor y los kilómetros."]],
      "cambia", "Más corto que el nuevo o torcido va nuevo; se cambian los cuatro juntos. La medida está en el manual de servicio.", "taller", "Cuando saques las válvulas.",
      ["Resorte cansado → la válvula rebota a altas rpm → pierde fuerza → puede tocar el pistón."], ["5", "6", "7", "1", "2"], {"cuando": "ap"})
ficha("5", "Seguros de válvula", "Las ocho medias cuñas de acero, dos por válvula, que entran en la ranura del vástago.", "Sostienen el [[6|platillo]] en el vástago para que el [[4|resorte]] quede montado.",
      ["Tic-tac fuerte de repente; si se salen, golpe y el motor se para."], [["maluso", "Mal puestos al armar se saltan."]],
      "cambia", "Gastados o con filo van nuevos. Al armar, mira que queden parejos en la ranura.", "taller", "Cuando saques las válvulas.",
      ["Seguro mal puesto → se suelta la válvula → cae al cilindro → daño grave del motor."], ["6", "4", "1", "2"], {"cuando": "ap"})
ficha("6", "Platillo del resorte", "Los cuatro platillos de acero de arriba del [[4|resorte]], con el hueco cónico de los [[5|seguros]].", "Reciben la fuerza del resorte y la pasan a la válvula por los seguros.",
      [TIC], [["desgaste", "El cono se gasta y los seguros quedan flojos."]],
      "cambia", "Con el cono gastado va nuevo, con seguros nuevos.", "taller", "Cuando saques las válvulas.",
      ["Cono gastado → seguros flojos → la válvula se suelta."], ["5", "4"], {"cuando": "ap"})
ficha("7", "Asiento del resorte", "Las cuatro arandelas de acero de abajo del [[4|resorte]], apoyadas en la culata.", "Protegen la culata de aluminio del roce del resorte.",
      ["No da síntomas solo."], [["desgaste", "Se marca con el roce del resorte."]],
      "cambia", "Marcada o partida va nueva.", "taller", "Cuando saques las válvulas.",
      ["Sin asiento → el resorte se come la culata → pierde fuerza."], ["4"], {"cuando": "ap"})
ficha("8", "Balancín de admisión (VVA)", "El balancín doble de las válvulas de admisión, con dos rodillos y un pasador que los une: es la pieza del VVA.", "Pasa el empuje de la leva a las dos válvulas de admisión; con el VVA cambia de la leva baja a la alta.",
      [TIC, "La luz del VVA no prende o el motor no tira arriba."], [["desgaste", "El rodillo y su eje se gastan si el aceite está viejo."], ["maluso", "El pasador del VVA se pega con aceite sucio."]],
      "cambia", "Con el rodillo picado o el pasador pegado va nuevo: viene armado con sus tornillos de ajuste.", "taller", HOL,
      ["Aceite viejo → el pasador del VVA se pega → la moto no tira arriba."], ["9", "10", "11", "16", "1"], {"cuando": "ok", "que": "ap"}, HCERT + [["ok", f"El indicador del VVA se enciende cuando el sistema pasa a alta velocidad: {PROP}, pág. 6-5."]])
ficha("9", "Tornillo de ajuste", "Los tornillos con ranura en la punta de cada balancín, que tocan la punta de la válvula.", "Con ellos se ajusta la holgura de las válvulas.",
      [TIC], [["desgaste", "La punta se gasta y la holgura se abre."]],
      "cambia", "Con la punta gastada va nuevo, con su tuerca.", "taller", HOL,
      ["Punta gastada → holgura grande → tic-tac."], ["10", "8", "1"], {"cuando": "ok"}, HCERT)
ficha("10", "Tuerca del tornillo de ajuste", "Las tuercas que frenan cada [[9|tornillo de ajuste]] en su balancín.", "Dejan fija la holgura después de ajustarla.",
      [TIC], [["maluso", "Floja, el tornillo se corre y la holgura cambia."]],
      "reutiliza", "Se reutiliza si la rosca está sana; apriétala sosteniendo el tornillo para que no se mueva la holgura.", "taller", HOL,
      ["Tuerca floja → la holgura cambia → tic-tac o válvula sin cerrar."], ["9"], {"cuando": "ok"}, HCERT)
ficha("11", "Resorte del balancín", "El resorte chico del [[8|balancín de admisión]].", "Mantiene el rodillo de la leva alta contra su leva cuando el VVA no la usa.",
      ["Ruido en la culata en mínimo."], [["desgaste", "Pierde fuerza o se parte."]],
      "cambia", "Partido o flojo va nuevo.", "taller", "Cuando saques el balancín.",
      ["Resorte partido → el rodillo golpea la leva → ruido."], ["8"], {"cuando": "ap", "que": "ap", "sirve": "ap"})
ficha("12", "Plaquita del eje", "La plaquita de acero de la punta del eje del balancín de admisión.", "Frena el [[16|eje]] para que no gire ni se salga.",
      ["No da síntomas sola."], [["maluso", "Se pierde al desarmar."]],
      "reutiliza", "Se reutiliza si no está doblada.", "taller", "Cuando saques los ejes.",
      ["Plaquita fuera → el eje se corre → el balancín roza."], ["16"], {"cuando": "ap", "que": "ap", "sirve": "ap"})
ficha("13", "Balancín de escape", "El balancín de las dos válvulas de escape, con un rodillo.", "Pasa el empuje de la leva de escape a las dos válvulas de escape.",
      [TIC], [["desgaste", "El rodillo se gasta con aceite viejo."]],
      "cambia", "Con el rodillo picado o juego en el eje va nuevo, con sus tornillos de ajuste.", "taller", HOL,
      ["Rodillo gastado → ruido → la holgura cambia."], ["14", "15", "16", "2"], {"cuando": "ok"}, HCERT)
ficha("14", "Tornillo de ajuste (escape)", "Los tornillos con ranura del [[13|balancín de escape]], que tocan la punta de las válvulas de escape.", "Con ellos se ajusta la holgura de las válvulas de escape.",
      [TIC], [["desgaste", "La punta se gasta."]],
      "cambia", "Con la punta gastada va nuevo, con su tuerca.", "taller", HOL,
      ["Holgura cerrada → la válvula de escape no asienta → se quema."], ["15", "13"], {"cuando": "ok"}, HCERT)
ficha("15", "Tuerca (escape)", "Las tuercas que frenan los [[14|tornillos de ajuste]] del balancín de escape.", "Dejan fija la holgura.",
      [TIC], [["maluso", "Floja, la holgura cambia."]],
      "reutiliza", "Se reutiliza con la rosca sana; apriétala sosteniendo el tornillo.", "taller", HOL,
      ["Tuerca floja → holgura que cambia → ruido."], ["14"], {"cuando": "ok"}, HCERT)
ficha("16", "Eje del balancín", "Los dos ejes de acero en los que giran los balancines, uno de admisión y otro de escape.", "Sostienen cada balancín para que gire alineado con su leva.",
      [TIC], [["desgaste", "Se gastan donde gira el balancín si el aceite está viejo."]],
      "cambia", "Con marcas o juego con el balancín va nuevo.", "taller", "Cuando saques los balancines.",
      ["Eje gastado → balancín con juego → tic-tac."], ["8", "13", "12", "18"], {"cuando": "ap"})
ficha("17", "Tornillos allen de la placa", "Los dos tornillos de cabeza allen de la [[18|placa]].", "Sujetan la placa a la culata.",
      ["No da síntomas solos."], [["maluso", "La cabeza allen se barre con una llave gastada."]],
      "reutiliza", "Se reutilizan; al torque del manual de servicio.", "taller", "Cuando saques la placa.",
      ["Tornillo flojo → la placa se mueve → los ejes se corren."], ["18"], {"cuando": "ap"})
ficha("18", "Placa de los ejes", "La placa de acero que va sobre las puntas de los ejes de los balancines.", "Sostiene los [[16|ejes]] en su sitio.",
      ["No da síntomas sola."], [["maluso", "Se dobla si se aprieta disparejo."]],
      "reutiliza", "Se reutiliza si está derecha.", "taller", "Cuando saques los balancines.",
      ["Placa floja → ejes que se corren → el balancín roza."], ["17", "19", "16"], {"cuando": "ap", "que": "ap", "sirve": "ap"})
ficha("19", "Tornillo de la placa", "El tornillo con brida del centro de la [[18|placa]].", "Sujeta la placa a la culata junto con los allen.",
      ["No da síntomas solo."], [["maluso", "Pasado de torque barre la rosca de la culata."]],
      "reutiliza", "Se reutiliza; al torque del manual de servicio.", "taller", "Cuando saques la placa.",
      ["Rosca barrida → la placa no aprieta → los ejes se corren."], ["18"], {"cuando": "ap"})
d["nombres"] = {n: F[n]["nombre"] for n in F}

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Cerrada.</b> En la compresión la leva no empuja: el [[4|resorte]] tiene la [[1|válvula]] contra su asiento. Entre el [[9|tornillo de ajuste]] y la válvula queda la holgura, un espacio mínimo.", "s": {"leva": 0, "lev": 0, "ang": 0}},
    {"t": "<b>2 · Abre.</b> El árbol de levas gira a la mitad del cigüeñal. La leva levanta el rodillo del [[8|balancín]], que gira en su [[16|eje]] y empuja la válvula: entra la mezcla y el resorte se comprime.", "s": {"leva": 60, "lev": 3, "levTxt": "3 mm", "ang": 120}},
    {"t": "<b>3 · Máximo.</b> En la punta de la leva la válvula está del todo abierta. Luego la leva baja y el [[4|resorte]] cierra la válvula; los [[5|seguros]] y el [[6|platillo]] la sostienen.", "s": {"leva": 90, "lev": 6, "levTxt": "6 mm", "ang": 180}},
    {"t": "<b>4 · VVA.</b> A altas rpm la computadora une el rodillo de la leva alta al [[8|balancín de admisión]]: la válvula abre más y más tiempo. Prende la luz del VVA en el tablero.", "s": {"leva": 90, "lev": 9, "levTxt": "más", "ang": 180, "vva": 1}},
    {"t": "<b>5 · La holgura.</b> Sin holgura la válvula no cierra y se quema; con mucha, suena tic-tac. Se revisa en frío a los 1.000 km y luego cada 6.000 km, en el taller.", "s": {"leva": 0, "lev": 0, "ang": 0, "hol": "se revisa en frío con galga."}},
]}
d["textos"] = {"pestanasAria": "Qué ver de las válvulas", "laminaAria": "Dibujo simplificado, de lado, de la culata de la NMAX 155 en corte: árbol de levas arriba, balancines en sus ejes y válvulas de admisión y escape con sus resortes.",
               "introFunciona": "Cómo la leva, el balancín y el resorte abren y cierran cada válvula, y qué hace el VVA.",
               "introCadenas": "Casi todo empieza con la holgura o con aceite viejo.",
               "introCuando": "Lo que pide el manual para la holgura, y qué mirar."}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 3", "titulo": "Válvulas y balancines · Yamaha NMAX 155", "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la lámina 3 del catálogo de partes (NMAX BBE4)."}
d["visor"] = {"titulo": "Válvulas y balancines", "sub": "Lámina 3 · 19 piezas"}
d["pie"] = "Esquema pedagógico de TallerYa. Holgura, torques y medidas: manual de servicio Yamaha."
d["cadenas"] = [
    {"t": "Holgura sin revisar", "p": [["9", "La holgura se cierra con los kilómetros."], ["2", "La válvula de escape no asienta y se quema."], ["1", "Se pierde compresión: cuesta prender en frío."]]},
    {"t": "Aceite viejo", "p": [["16", "Los ejes de los balancines se gastan."], ["8", "El pasador del VVA se pega y el rodillo se pica."], ["9", "La holgura cambia y suena tic-tac."]]},
    {"t": "Retén de válvula duro", "p": [["3", "El retén deja bajar aceite por el vástago."], ["1", "Se hace carbón en la cabeza de la válvula."], ["4", "La válvula no asienta bien: humo azul y menos fuerza."]]},
]
q0 = d["cuando"][0]
d["cuando"] = [
    dict(q0, que="Holgura de válvulas", cuando="Revisar y ajustar en frío a los <b>1.000 km</b> y luego cada <b>6.000 km</b> o <b>6 meses</b> (en el taller)."),
    {"que": "Retenes de válvula", "cuando": "Cada vez que saques las válvulas, nuevos.", "fuente": f"Práctica de taller; no hay manual de servicio de la NMAX en la carpeta {AP}"},
]
d["fuentes"] = {
    "seguro": ["Números, nombres, cantidades y códigos: catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 3 «Valve».",
               f"Holgura de válvulas a los 1.000 km y luego cada 6.000 km o 6 meses: {PROP}, pág. 9-2.",
               f"Indicador del VVA (se enciende al pasar a alta velocidad): {PROP}, pág. 6-5."],
    "aproximado": ["Dibujo simplificado de lado con las válvulas de pie; forma de los balancines, lugar del rodillo y del eje: proporciones del plano.",
                   "Para qué sirven el resorte del balancín y las placas: plano y práctica de taller (no hay manual de servicio de la NMAX en la carpeta).",
                   "Levantes y ángulos de «Cómo funciona»: aprox., para ilustrar.",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": ["Catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 3.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Holgura en mm, torques de la placa y de las tuercas de ajuste, largo libre del resorte y límites de vástago y guía: manual de servicio.",
                   "Cómo salen los ejes (tornillo extractor) y a qué rpm cambia el VVA: confirmar con el manual de servicio.",
                   "3D: ninguno por ahora (la válvula sería candidata a `torno`)."]
d["pendientes"].append("Resorte 11: en el plano es de torsión, junto al eje del balancín; el dibujo lo pinta como espiral (la ficha ya lo dice). Redibujarlo de torsión si se retoca el arte.")
d["v2"]["con3d"] = []
d["v2"]["inicio"] = "Piezas de las válvulas"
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
