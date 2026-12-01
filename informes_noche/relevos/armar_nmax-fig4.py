"""Arma motor/datos/nmax-fig4.json (árbol de levas y cadena de distribución NMAX 155) desde el esqueleto (sin hermana).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig4.py"""
import json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig4"
d = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
F = d["fichas"]
OK = '<span class="esq-s-ok">Seguro</span>'
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"

def com(i, n, tipo, x, y, p=None, vis="exp", oculto=True, et=(0, -26)):
    q = {"id": i, "n": n, "comun": tipo, "p": dict(p or {}, x=x, y=y), "anc": [x, y], "et": list(et), "vis": vis}
    if oculto: q["oculto"] = True
    return q
def arte(i, n, fn, anc, et, vis="arm"):
    return {"id": i, "n": n, "arte": fn, "anc": anc, "et": et, "vis": vis}

d["piezas"] = [
    com("3", "3", "rodamiento", 348, 224, {"r": 19, "ri": 9, "ancho": 8}),
    com("2", "2", "oring", 330, 236, {"r": 9, "g": 2.5}),
    arte("1", "1", "arteArbol", [300, 255], [-20, -80]),
    com("7", "7", "cadena", 230, 300, {"c1": [0, 0], "r1": 66, "c2": [480, 40], "r2": 28, "g": 8, "paso": 9}, vis="arm", oculto=False, et=(250, -40)),
    arte("8", "8", "arteGuiaFija", [470, 396], [0, 44]),
    arte("9", "9", "arteGuiaMovil", [520, 266], [10, -50]),
    com("10", "10", "tornillo", 656, 296, {"cabeza": 9, "brida": 12, "largo": 30, "d": 8}, vis="arm", oculto=False, et=(44, -30)),
    com("12", "12", "placa", 402, 226, {"contorno": [[-44, -3], [44, -3], [44, 3], [-44, 3]], "huecos": [], "e": 2, "material": "fibra"}),
    arte("11", "11", "arteTensor", [402, 180], [0, -80]),
    com("13", "13", "tornillo", 372, 214, {"cabeza": 7, "brida": 9, "largo": 22, "d": 6, "eje": "vertical", "copias": [[0, 0], [60, 0]]}, vis="arm", oculto=False, et=(-42, 0)),
    arte("4", "4", "artePinon", [240, 360], [-70, 30]),
    arte("5", "5", "arteLevaDesc", [202, 330], [-50, 10]),
    com("6", "6", "tornillo", 230, 300, {"cabeza": 11, "brida": 15, "largo": 30, "d": 8}, vis="arm", oculto=False, et=(-40, -50)),
]
d["contexto"] = [{"arte": "arteMotor", "alPrincipio": True}]
d["arte"] = L
d["comun"] = {"atras": [0.5, -0.32], "sombra": "url(#c4Sombra)", "colores": {"acero": "url(#c4Acero)", "cromo": "url(#c4Acero)", "rosca": "url(#c4AlumOsc)", "plast": "url(#c4Negro)"}}
d["encuadreArmado"] = [90, 64, 720, 560]

d["v2"]["grupos"] = [
    {"id": "tensor", "nombre": "Tensor y su empaque", "corto": "Tensor", "piezas": ["11", "12"],
     "torn": [{"nombre": "Tornillos del tensor", "corto": "Tornillos", "ids": ["13"], "cant": 2}], "pasos": [1]},
    {"id": "pinon", "nombre": "Piñón y descompresor", "corto": "Piñón", "piezas": ["4"],
     "torn": [{"nombre": "Tornillo del piñón", "corto": "Tornillo", "ids": ["6"], "cant": 1}], "pasos": [0, 2]},
    {"id": "arbol", "nombre": "Árbol de levas", "corto": "Árbol", "piezas": ["1", "5", "2", "3"], "torn": [], "pasos": [3], "marca": [320, 200]},
    {"id": "cadena", "nombre": "Cadena y guías", "corto": "Cadena", "piezas": ["7", "8", "9"],
     "torn": [{"nombre": "Perno de la guía móvil", "corto": "Perno", "ids": ["10"], "cant": 1}], "pasos": [4]},
]
d["pasos"] = [
    {"m": {"6": [-30, 30]},
     "t": "<b>PMS y tornillo del piñón.</b> <b>Motor frío.</b> Quita la tapa de la culata (fig. 1) y gira el cigüeñal al PMS de compresión: marca del [[4|piñón]] con la de la culata. Sostén el rotor y afloja, sin sacar, el [[6|tornillo]]."},
    {"m": {"13": [60, -70], "11": [60, -90], "12": [60, -45]},
     "t": "<b>Tensor.</b> Suelta el tapón y los dos [[13|tornillos]] y saca el [[11|tensor]] con su [[12|empaque]]. Al armar: empaque nuevo y émbolo recogido; suéltalo ya montado para que empuje la [[9|guía]]."},
    {"m": {"6": [-140, 110], "4": [-150, 130]},
     "t": "<b>Piñón.</b> Saca el [[6|tornillo]], el [[4|piñón]] con el descompresor y su [[5|leva]]; amarra la [[7|cadena]] con un alambre para que no caiga al cárter. Al armar: marcas alineadas, PMS de compresión."},
    {"m": {"1": [-180, -60], "5": [-150, 40], "2": [-60, -130], "3": [-30, -140]},
     "t": "<b>Árbol de levas.</b> Con los balancines y su placa fuera (fig. 3), saca el [[1|árbol]] con su [[3|rodamiento]] y [[2|o-ring]]. Al armar: aceite de motor en levas y apoyos, y holgura de válvulas en frío."},
    {"m": {"10": [90, -110], "9": [40, -150], "8": [-20, 230], "7": [40, 120]},
     "t": "<b>Guías y cadena (taller).</b> La [[8|guía fija]] sale con la culata fuera (fig. 1); la [[9|móvil]], por su [[10|perno]] abajo. La [[7|cadena]] sale abriendo el lado del cigüeñal. Al armar: cadena, guías y tensor juntos."},
]
d["textoArmado"] = "Armado: el cigüeñal arrastra la cadena, el piñón del árbol de levas gira a la mitad y el tensor la mantiene tensa contra la guía móvil."
d["sujeta"] = {"6": ["4"], "13": ["11", "12"], "11": ["9"], "4": ["1", "7"], "10": ["9"], "1": ["2", "3"]}
d["nombres"] = {}
d["ordenChips"] = ["11", "12", "13", "4", "6", "1", "5", "2", "3", "7", "8", "9", "10"]
d["ocultas"] = ["2", "3", "12"]

def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None, cert=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision,
                porque=porque, dif=dif, cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}, **(cd or {})))
    for c in cert or []:
        F[n]["certeza"].append(c)

VALV = "Holgura de válvulas: cada 6.000 km o 6 meses, en frío y en el taller."
ficha("1", "Árbol de levas",
      "El eje de acero con tres levas que abren las válvulas: una de escape y dos de admisión (baja y alta) para el VVA de esta NMAX. Va en la culata y lo mueve el [[4|piñón]].",
      "Abre y cierra las válvulas en el momento justo: da una vuelta por cada dos del cigüeñal.",
      ["Tic-tac metálico arriba del motor que sube con las revoluciones.", "Pierde fuerza y prende mal aunque la bujía esté bien.", "Rayas o picaduras en el árbol al destapar."],
      [["desgaste", "Aceite viejo o bajo gasta las puntas de leva y los apoyos."], ["maluso", "Holgura de válvulas sin revisar golpea el árbol y lo pica."], ["calor", "Un recalentamiento sin aceite lo raya y lo pega a la culata."]],
      "cambia", "Una leva gastada o picada no se rellena: el árbol va nuevo y se revisan los balancines (fig. 3) que trabajan contra él. Al armar: aceite de motor en levas y apoyos.",
      "taller", VALV + " Aceite cada 6.000 km.",
      ["Leva gastada → la válvula abre menos → el motor respira mal y pierde fuerza."], ["4", "3", "7"],
      {"que": "ap", "cuando": "ok"}, [["ap", "Tres levas (escape y dos de admisión del VVA): lectura del plano y de la NMAX 155 con VVA; sin manual de servicio."], ["ok", f"Holgura de válvulas cada 6.000 km y aceite cada 6.000 km: {PROP}, cuadro de mantenimiento."]])
ficha("2", "O-ring del árbol de levas",
      "El anillo de caucho que viene con el [[1|árbol de levas]], en la punta del lado del [[3|rodamiento]].",
      "Sella esa punta para que el aceite no se salga por ahí.",
      ["Aceite alrededor de la punta del árbol, en la culata."],
      [["edad", "El caucho se endurece con el calor y deja de sellar."], ["maluso", "Se pellizca si se monta seco."]],
      "cambia", "Cada vez que saques el árbol va nuevo y untado de aceite: es barato y uno viejo bota aceite.",
      "taller", "Cuando saques el árbol de levas.",
      ["O-ring duro → bota aceite → baja el nivel del motor."], ["1", "3"], {"cuando": "ap"})
ficha("3", "Rodamiento del árbol de levas",
      "El rodamiento de bolas que sostiene la punta del [[1|árbol de levas]] en la culata, del lado contrario al [[4|piñón]].",
      "Deja girar el árbol suave y sin juego.",
      ["Zumbido o ruido de rodamiento arriba del motor.", "Juego al mover el árbol con la mano."],
      [["desgaste", "Con los km se le gastan las pistas."], ["edad", "Aceite viejo o sucio lo raya."]],
      "cambia", "Con ruido o juego va nuevo: un rodamiento no se repara.",
      "taller", "Revísalo cuando saques el árbol de levas.",
      ["Rodamiento con juego → el árbol baila → la cadena y el árbol se gastan antes."], ["1", "2"], {"cuando": "ap"})
ficha("4", "Piñón del árbol con descompresor",
      "La rueda dentada que recibe la [[7|cadena]] y mueve el [[1|árbol de levas]]. Trae el descompresor: un contrapeso con resorte y su [[5|leva]]. Tiene una marca para el PMS.",
      "Pasa el giro de la cadena al árbol. Al dar arranque, el descompresor afloja la compresión para que el motor gire suave.",
      ["Arranque pesado o que golpea al dar arranque (descompresor pegado).", "Dientes en punta o brillantes."],
      [["desgaste", "Una cadena estirada le gasta los dientes."], ["edad", "El resorte del descompresor se cansa o el contrapeso se pega con aceite sucio."]],
      "cambia", "Con dientes en punta o el descompresor dañado va nuevo, y con la cadena y las guías. Al armar: marca alineada en el PMS de compresión y el tornillo al torque del manual de servicio.",
      "taller", "Revísalo cuando cambies la cadena de distribución.",
      ["Descompresor pegado → no afloja la compresión → arranque pesado y se esfuerza el motor de arranque."], ["7", "5", "6", "1"],
      {"que": "ap"}, [["ap", "El catálogo no trae el piñón aparte: en el plano va con el conjunto del descompresor (ref. 4). Lectura del plano."]])
ficha("5", "Leva del descompresor",
      "La pieza chica del [[4|descompresor]] que, al dar arranque, levanta apenas la válvula de escape durante la compresión.",
      "Hace que el motor gire suave al arrancar. Con el motor andando, el contrapeso la retira y deja de actuar.",
      ["Arranque pesado o golpe al dar arranque.", "Pierde compresión en marcha si se queda trabada afuera."],
      [["desgaste", "El roce la gasta en la punta."], ["edad", "Se traba con aceite sucio."]],
      "cambia", "Gastada o trabada va nueva; el catálogo trae dos códigos que sirven igual.",
      "taller", "Revísala con el piñón y el descompresor.",
      ["Leva trabada afuera → la válvula no cierra del todo → baja la compresión y pierde fuerza."], ["4", "1"],
      {"que": "ap"}, [["ok", "Dos códigos que sirven igual (B6H-E2288-01 y 2DP-E2288-01): catálogo nmax-bbe4, fig. 4."]])
ficha("6", "Tornillo del piñón",
      "El tornillo con brida que sujeta el [[4|piñón]] al [[1|árbol de levas]].",
      "Aprieta el piñón contra el árbol para que giren como uno.",
      ["Tic metálico arriba si se afloja."],
      [["maluso", "Sin el apriete del manual se afloja y el piñón juega."], ["desgaste", "La rosca se daña si se aprieta de más."]],
      "reutiliza", "Sano se vuelve a usar; con la rosca dañada va nuevo. Aflójalo antes de sacar el tensor, con el rotor sostenido. Al armar: torque del manual de servicio.",
      "taller", "Cuando saques el piñón.",
      ["Tornillo flojo → el piñón juega → la distribución se corre."], ["4", "1"], {"cuando": "ap"},
      [["ok", "Dos códigos que sirven igual (5YP-E2157-01 y B63-E2157-00): catálogo nmax-bbe4, fig. 4."]])
ficha("7", "Cadena de distribución",
      "La cadena que une el piñón del cigüeñal con el [[4|piñón del árbol de levas]]. Corre entre la [[8|guía fija]] y la [[9|guía móvil]], que el [[11|tensor]] empuja.",
      "Mueve el árbol de levas al ritmo del cigüeñal para que las válvulas abran a tiempo.",
      ["Ruido de cadena (traqueteo) en mínimo y al soltar el acelerador.", "Ruido que baja cuando el motor calienta y vuelve en frío.", "Motor que pierde fuerza o no prende si saltó un diente."],
      [["desgaste", "Con los km se estira: los pasadores se gastan."], ["edad", "Aceite viejo o bajo la gasta más rápido."], ["maluso", "Pasar de los cambios de aceite acelera el estiramiento."]],
      "cambia", "Estirada va nueva, junto con las guías y el tensor si están gastados. Si salta un diente, las válvulas pueden tocar el pistón: no la uses con ruido fuerte.",
      "taller", "Aceite cada 6.000 km (10W-40, 0,90 L). Revísala si suena.",
      ["Cadena estirada → el tensor llega al final → la cadena golpea las guías y puede saltar un diente."], ["4", "8", "9", "11"],
      {"cuando": "ok"}, [["ok", f"Aceite SAE 10W-40, 0,90 L en el cambio, cada 6.000 km: {PROP}."]])
ficha("8", "Guía fija de la cadena",
      "El patín recto de la culata que guía el tramo de la [[7|cadena]] que no lleva el tensor.",
      "Mantiene la cadena en su carril y le quita el golpeteo.",
      ["Traqueteo de cadena.", "Pedacitos de plástico en el filtro o el colador de aceite."],
      [["desgaste", "La cadena le come el patín."], ["edad", "El plástico se endurece y se raja con el calor."]],
      "cambia", "Con surcos hondos o rajada va nueva, junto con la cadena.",
      "taller", "Revísala cuando cambies la cadena.",
      ["Guía rota → pedazos en el aceite → tapan el colador y la cadena golpea."], ["7", "9"], {"cuando": "ap"})
ficha("9", "Guía móvil de la cadena",
      "El patín curvo que gira sobre su [[10|perno]] y sobre el que empuja el [[11|tensor]] para tensar la [[7|cadena]].",
      "Pasa el empuje del tensor a la cadena para que no quede floja.",
      ["Traqueteo de cadena.", "Surcos hondos en el patín."],
      [["desgaste", "La cadena le gasta el patín."], ["edad", "El plástico se raja con el calor."]],
      "cambia", "Con surcos o rajada va nueva, con la cadena y la guía fija.",
      "taller", "Revísala cuando cambies la cadena.",
      ["Guía gastada → el tensor sale más → la cadena queda floja antes."], ["7", "10", "11"], {"cuando": "ap"})
ficha("10", "Perno de la guía móvil",
      "El perno con brida en el que pivota la [[9|guía móvil]], abajo, al lado del cigüeñal.",
      "Sostiene la guía y la deja girar.",
      ["Traqueteo si se afloja."],
      [["maluso", "Sin el apriete del manual se afloja."]],
      "reutiliza", "Sano se vuelve a usar. Al armar: torque del manual de servicio.",
      "taller", "Cuando saques la guía móvil.",
      ["Perno flojo → la guía baila → la cadena golpea."], ["9"], {"cuando": "ap"})
ficha("11", "Tensor de la cadena",
      "El tensor automático que va atornillado al cilindro: un émbolo con resorte que empuja la [[9|guía móvil]] y solo avanza.",
      "Recoge solo la holgura que gana la [[7|cadena]] con los km, para que no suene ni salte.",
      ["Traqueteo de cadena aunque la cadena esté bien.", "El émbolo ya no avanza o se devuelve al empujarlo."],
      [["desgaste", "El trinquete se gasta y deja que el émbolo se devuelva."], ["edad", "Se pega con aceite sucio."]],
      "cambia", "Si no sostiene el émbolo va nuevo; si está al final de su recorrido, la cadena está estirada. Al armar: empaque nuevo y émbolo recogido; suéltalo ya montado.",
      "taller", "Revísalo si la cadena suena.",
      ["Tensor pegado → la cadena queda floja → golpea las guías y puede saltar un diente."], ["9", "7", "12", "13"], {"que": "ap"})
ficha("12", "Empaque del tensor",
      "El empaque delgado entre el [[11|tensor]] y el cilindro.",
      "Sella para que el aceite del motor no se salga por el tensor.",
      ["Aceite alrededor del tensor."],
      [["edad", "Se aplasta y deja de sellar."]],
      "cambia", "Cada vez que saques el tensor va nuevo.",
      "taller", "Cuando saques el tensor.",
      ["Empaque viejo → bota aceite → baja el nivel."], ["11", "13"], {"cuando": "ap"})
ficha("13", "Tornillos del tensor",
      "Los dos tornillos con brida que sujetan el [[11|tensor]] al cilindro.",
      "Aprietan el tensor y su [[12|empaque]].",
      ["Aceite alrededor del tensor si se aflojan."],
      [["maluso", "Apretados de más dañan la rosca del cilindro."]],
      "reutiliza", "Sanos se vuelven a usar. Al armar: parejos y al torque del manual de servicio.",
      "taller", "Cuando saques el tensor.",
      ["Tornillo flojo → el empaque no sella → bota aceite."], ["11", "12"], {"cuando": "ap"})
d["nombres"] = {n: F[n]["nombre"] for n in F}

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · El cigüeñal tira.</b> El piñón chico del cigüeñal arrastra la [[7|cadena]] y la cadena hace girar el [[4|piñón del árbol]]. Mira los dos puntos naranja: el del árbol va más despacio.", "s": {"ang": 180}},
    {"t": "<b>2 · Media vuelta.</b> El [[4|piñón del árbol]] tiene el doble de dientes: por cada dos vueltas del cigüeñal (720°), el [[1|árbol de levas]] da una (360°). Así cada válvula abre una vez por ciclo.", "s": {"ang": 720}},
    {"t": "<b>3 · La leva abre.</b> Cuando la leva de escape pasa por la válvula, la empuja hacia abajo y la abre; al seguir girando, el resorte la cierra. La holgura de válvulas se revisa en frío cada 6.000 km.", "s": {"ang": 1310}},
    {"t": "<b>4 · El tensor recoge.</b> Con los km la [[7|cadena]] se estira. El [[11|tensor]] empuja la [[9|guía móvil]] y recoge esa holgura solo. Si su émbolo llega al final, cambia cadena, guías y tensor (taller).", "s": {"ang": 1440, "tens": 1}},
    {"t": "<b>5 · Arranque suave.</b> Al dar arranque, el [[5|descompresor]] deja la válvula de escape apenas abierta en la compresión: el motor gira fácil. Ya prendido, el contrapeso sale y deja de actuar.", "s": {"ang": 1700, "desc": True}},
]}
d["textos"] = {"pestanasAria": "Qué ver de la distribución", "laminaAria": "Dibujo simplificado, de lado, del árbol de levas, su piñón con el descompresor, la cadena de distribución, las guías y el tensor de la NMAX 155. Cada grupo abre sus piezas.",
               "introFunciona": "La distribución sincroniza las válvulas con el pistón: la cadena lleva el giro del cigüeñal al árbol de levas.",
               "introCadenas": "Una cadena estirada o un tensor pegado se oyen primero: un traqueteo arriba del motor.",
               "introCuando": "Lo que pide el manual para el aceite y la holgura de válvulas, y cada cuánto."}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 4", "titulo": "Árbol de levas y cadena · Yamaha NMAX 155", "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la lámina 4 del catálogo de partes (NMAX BBE4)."}
d["visor"] = {"titulo": "Árbol de levas y cadena", "sub": "Lámina 4 · 13 piezas"}
d["pie"] = "Esquema pedagógico de TallerYa. Torques y medidas: manual de servicio Yamaha."
d["cadenas"] = [
    {"t": "Aceite viejo", "p": [["7", "Sin aceite limpio, los pasadores se gastan y la cadena se estira."], ["11", "El tensor avanza hasta el final de su recorrido."], ["9", "La cadena floja golpea la guía y le come el patín: traqueteo arriba del motor."]]},
    {"t": "Tensor pegado", "p": [["11", "El émbolo se pega y ya no empuja."], ["7", "La cadena queda floja y salta en la bajada."], ["4", "Si salta un diente, la distribución se corre: pierde fuerza o no prende."]]},
    {"t": "Descompresor trabado", "p": [["5", "La leva del descompresor se traba con aceite sucio."], ["4", "No afloja la compresión al dar arranque."], ["1", "El motor gira pesado: el arranque se esfuerza y le cuesta prender."]]},
]
d["cuando"] = [
    {"que": "Holgura de válvulas", "cuando": "Revisar y ajustar en frío cada <b>6.000 km</b> o <b>6 meses</b> (en el taller).", "fuente": f"Plan de la NMAX en TallerYa = {PROP}, cuadro de mantenimiento (págs. 9-2 a 9-6, fila «Holgura de las válvulas») {OK}", "tarea": "valvulas"},
    {"que": "Aceite del motor", "cuando": "Cada <b>6.000 km</b>: SAE 10W-40, API SG o más, JASO MA o MB; 0,90 L en el cambio.", "fuente": f"Plan de la NMAX en TallerYa = {PROP}, secciones «Aceite del motor» y «Especificaciones» {OK}", "tarea": "aceite"},
    {"que": "Cadena, guías y tensor", "cuando": "Sin intervalo en el manual del propietario: revisar si suena la cadena.", "fuente": f"Práctica de taller; no hay manual de servicio de la NMAX en la carpeta {AP}"},
]
d["fuentes"] = {
    "seguro": ["Números, nombres, cantidades y códigos: catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 4 «Camshaft & chain».",
               f"Holgura de válvulas en frío cada 6.000 km y aceite 10W-40 (0,90 L) cada 6.000 km: {PROP}, cuadro de mantenimiento y especificaciones."],
    "aproximado": ["Dibujo simplificado de lado, con el cilindro acostado como en el plano y el árbol de levas hacia atrás desde el piñón para que se vean sus levas.",
                   "Tres levas (VVA), piñón incluido en el conjunto del descompresor, procedimiento del tensor y orden del desarme: plano y práctica de taller (no hay manual de servicio de la NMAX en la carpeta).",
                   "Torques del tornillo del piñón, del perno de la guía y de los tornillos del tensor: sin dato (manual de servicio).",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": ["Catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 4.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torques del tornillo del piñón, del perno de la guía y del tensor, y límites de la cadena y de las levas: no hay manual de servicio de la NMAX.",
                   "Procedimiento exacto del tensor (cómo se recoge el émbolo) y por dónde sale la cadena (lado del cigüeñal): confirmar con el manual de servicio.",
                   "Catálogo: 5 min (pasó del doble) porque se hizo junto con la 2.ª revisión de nmax-fig17.",
                   "3D: solo el árbol de levas; la cadena no tiene 3D."]
d["v2"]["con3d"] = ["1"]
d["v2"]["inicio"] = "Piezas de la distribución"
d["perfiles"] = {"arbol4": [[0, -118], [11, -118], [11, -60], [16, -54], [16, -40], [11, -34], [11, 34], [17, 40], [17, 52], [11, 58], [11, 104], [0, 104]]}
F["1"]["forma3d"] = {"partes": [{"tipo": "torno", "perfil": "@arbol4", "color": "acero"},
                               {"tipo": "prisma", "contorno": [[-15, -12], [15, -12], [7, 26], [-7, 26]], "z": [-22, -8], "color": "acero"},
                               {"tipo": "prisma", "contorno": [[-15, -12], [15, -12], [7, 26], [-7, 26]], "z": [-4, 10], "color": "acero"},
                               {"tipo": "prisma", "contorno": [[-15, -12], [15, -12], [7, 26], [-7, 26]], "z": [14, 28], "color": "acero"}]}
d["radioToqueMin"] = 9

if "5" not in d["fichas"]["1"]["conecta"]: d["fichas"]["1"]["conecta"].append("5")
d["fuentes"].setdefault("seguro", []).append("Aviso de aceite (OIL): a los 1.000 km, a los 5.000 km siguientes y luego cada 6.000 km (manual del propietario B6Y4, pág. 6-7).")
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
