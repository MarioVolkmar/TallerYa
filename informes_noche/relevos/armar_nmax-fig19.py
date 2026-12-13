"""Arma motor/datos/nmax-fig19.json (tanque de gasolina y bomba NMAX 155) desde el esqueleto (sin hermana).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig19.py"""
import json, math, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig19"
d = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
F = d["fichas"]
OK = '<span class="esq-s-ok">Seguro</span>'
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"
CAT = "catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 19 «Fuel tank»"


def c(t, x, y, p, vis="arm", oculto=False):
    q = {"id": t, "n": t, "comun": p.pop("comun"), "p": dict({"x": x, "y": y}, **p), "anc": [x, y], "et": [0, -40], "vis": vis}
    if oculto:
        q["oculto"] = True
    return q


def a(n, arte, anc, vis="arm"):
    return {"id": n, "n": n, "arte": arte, "anc": list(anc), "et": [0, -40], "vis": vis}


d["piezas"] = [
    c("14", 240, 240, {"comun": "manguera", "g": 7, "puntos": [[0, 0], [-40, 60], [-50, 180], [-40, 290]]}),
    c("15", 238, 244, {"comun": "abrazadera", "r": 7}),
    a("1", "arteTanque", (460, 410)),
    a("20", "arteAmort20", (630, 404)),
    a("3", "arteCaucho3", (600, 478)),
    c("2", 244, 336, {"comun": "tornillo", "cabeza": 6, "brida": 8, "largo": 16, "d": 6, "eje": "vertical", "copias": [[0, 0], [430, 0]]}),
    c("18", 410, 326, {"comun": "abrazadera", "r": 6, "copias": [[0, 0], [60, 0]]}),
    a("8", "arteSello8", (500, 465), vis="exp"),
    a("6", "arteFiltro", (500, 452), vis="exp"),
    a("7", "arteFlotador", (600, 390), vis="exp"),
    a("5", "arteBomba", (500, 472)),
    a("9", "arteSoporte9", (470, 487)),
    c("10", 452, 500, {"comun": "tornillo", "cabeza": 5, "brida": 6, "largo": 12, "d": 5, "eje": "vertical", "copias": [[0, 0], [32, 0], [64, 0], [96, 0]]}),
    c("4", 510, 490, {"comun": "manguera", "g": 8, "puntos": [[0, 0], [60, 30], [190, 10], [200, -150], [250, -260]]}),
    a("16", "arteSoporte16", (708, 320)),
    c("17", 716, 304, {"comun": "tornillo", "cabeza": 5, "brida": 7, "largo": 12, "d": 6}),
    a("12", "arteBandeja", (260, 236)),
    a("19", "arteSello19", (330, 246), vis="exp"),
    a("13", "arteTapa13", (408, 205)),
    a("11", "arteTapon", (330, 204)),
]
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["arte"] = L
d["comun"] = {"atras": [0.5, -0.32], "sombra": "url(#m19Sombra)",
              "colores": {"acero": "url(#m19Acero)", "cromo": "url(#m19Acero)", "rosca": "url(#m19AceroOsc)", "plast": "#2a3034", "caucho": "url(#m19Caucho)"}}
d["encuadreArmado"] = [40, 60, 840, 653.3]
d["kits"] = {}

G = d["v2"]
G["grupos"] = [
    {"id": "tapon", "nombre": "Tapón de la gasolina", "corto": "Tapón", "piezas": ["11"], "torn": [], "pasos": [0], "marca": [330, 150]},
    {"id": "llenado", "nombre": "Bandeja de llenado", "corto": "Bandeja", "piezas": ["12", "13", "14", "15", "19"], "torn": [], "pasos": [1], "marca": [150, 230]},
    {"id": "manguera", "nombre": "Manguera de la gasolina", "corto": "Manguera", "piezas": ["4", "16"],
     "torn": [{"nombre": "Tornillo del soporte de la manguera", "corto": "Tornillo", "ids": ["17"], "cant": 1}], "pasos": [2], "marca": [780, 330]},
    {"id": "tanque", "nombre": "Tanque", "corto": "Tanque", "piezas": ["1", "3", "20", "18"],
     "torn": [{"nombre": "Tornillos del tanque", "corto": "Tornillos", "ids": ["2"], "cant": 4}], "pasos": [3], "marca": [340, 420]},
    {"id": "bomba", "nombre": "Bomba de gasolina", "corto": "Bomba", "piezas": ["5", "6", "7", "8", "9"],
     "torn": [{"nombre": "Tornillos del soporte de la bomba", "corto": "Tornillos", "ids": ["10"], "cant": 4}], "pasos": [4], "marca": [560, 540]},
]

d["pasos"] = [
    {"m": {"11": [0, -90]},
     "t": "<b>Tapón.</b> Motor apagado, sin chispas cerca. Contacto en «OPEN» y el botón de la gasolina: se abre la tapa. Gira el [[11|tapón]] contra el reloj. Al armar: con el reloj hasta la marca adelante y que no gotee (pág. 6-14)."},
    {"m": {"12": [-40, -110], "13": [-20, -150], "14": [-110, -60], "15": [-90, -110], "19": [0, -60]},
     "t": "<b>Bandeja de llenado (taller).</b> Sin la tapa central del piso (fig. 28), suelta la [[15|abrazadera]] de la [[14|manguera de rebose]] y saca la [[12|bandeja]] con su [[13|tapa]]. Al armar: [[19|sello]] sano y la manguera sin dobleces."},
    {"m": {"4": [120, 30], "16": [80, -40], "17": [110, -70]},
     "t": "<b>Manguera de la gasolina (taller).</b> Sin pisaderas ni tapas bajas (figs. 16 y 27), motor frío, contacto apagado, sin chispas y un trapo bajo la unión: aprieta el seguro, saca la [[4|manguera]] y quita el [[17|tornillo]] del [[16|soporte]]. Al armar: que no gotee."},
    {"m": {"1": [0, -40], "2": [0, -120], "3": [80, 60], "18": [0, -100], "20": [60, -40], "5": [0, -40], "6": [0, -40], "7": [0, -40], "8": [0, -40], "9": [0, -40], "10": [0, -40]},
     "t": "<b>Tanque (taller).</b> Vacíalo antes con una bomba de trasvase por la boca, nunca chupando. Sin la cubierta baja (fig. 27), desconecta el cable de la bomba, suelta las [[18|grapas]], quita los cuatro [[2|tornillos]] y saca el [[1|tanque]] con sus cauchos."},
    {"m": {"5": [-150, 130], "6": [-280, 150], "7": [200, 40], "8": [100, 60], "9": [0, 110], "10": [0, 150]},
     "t": "<b>Bomba (taller).</b> Tanque vacío, con el tapón puesto otra vez y boca abajo sobre un trapo: quita los cuatro [[10|tornillos]] en cruz y el [[9|soporte]], y saca la [[5|bomba]] con su [[6|filtro]] y el [[7|flotador]] sin doblar el brazo. Al armar: [[8|anillo]] nuevo."},
]
d["textoArmado"] = ("Armado, de lado izquierdo (el frente a la izquierda): el tanque bajo el piso, entre tus pies, con su pestaña atornillada; arriba, "
                    "el cuello con la bandeja de llenado, su tapa y el tapón, y la manguera de rebose que baja; abajo, la brida de la bomba con su soporte y "
                    "sus tornillos; a la derecha, la manguera de la gasolina que sube hacia el inyector con su soporte. La bomba, su filtro y el flotador van por dentro.")
d["sujeta"] = {"15": ["14"], "12": ["1"], "17": ["16"], "16": ["4"], "4": ["1"], "2": ["1"], "18": ["1"], "10": ["9", "5"], "9": ["5"]}
d["ordenChips"] = ["11", "12", "13", "14", "15", "19", "4", "16", "17", "1", "3", "20", "18", "2", "5", "6", "7", "8", "9", "10"]
d["ocultas"] = ["6", "7", "8", "19"]


def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None, cert=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision, porque=porque, dif=dif,
                cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ap"}, **(cd or {})))
    F[n]["certeza"] = [["ok", f"Nombre, código y cantidad: {CAT}, ref. {n}."]] + (cert or [])


FIJ = "Cada 6.000 km o 6 meses: que el taller compruebe las fijaciones del chasis (fila 13, pág. 9-5)."
C_FIJ = [["ok", f"Comprobar todos los herrajes y fijaciones del chasis cada 6.000 km o 6 meses, en el concesionario (tabla de mantenimiento, fila 13, pág. 9-5): {PROP}."]]
C_LUGAR = [["ap", "Lugar y forma: deducidos del plano; sin manual de servicio de la NMAX."]]
C_GAS = [["ok", f"Tanque de 7,1 L con reserva de 1,7 L; gasolina sin plomo de 90 octanos (RON, pág. 11-1; la 6-15 dice 91) o más, E10 aceptable; llenar solo hasta el borde de abajo del tubo de llenado (pág. 6-15): {PROP}."]]
C_TAPON = [["ok", f"La tapa se abre con el contacto en «OPEN» y el botón «FUEL»; el tapón se saca contra el reloj y se pone con el reloj hasta que la marca quede adelante; mal puesto hay riesgo de incendio (pág. 6-14): {PROP}."]]
TORQ = "Al armar: torque del manual de servicio, no a ojo."
SEG = "Gasolina: motor frío, contacto apagado, sin fuego ni chispas cerca y con un trapo para lo que gotee."

ficha("11", "Tapón de la gasolina", "El tapón de rosca del cuello del [[1|tanque]], bajo la tapa que abre el botón de la gasolina.",
      "Cierra el tanque para que la gasolina no se riegue ni se evapore.", ["Olor a gasolina en el piso.", "Gasolina alrededor del cuello.", "Tapón que no cierra con la marca adelante."],
      [["maluso", "Mal cerrado o pasado de rosca deja salir gasolina."], ["edad", "El empaque del tapón se reseca."]],
      "cambia", "Empaque reseco o rosca dañada: tapón nuevo. Una fuga de gasolina es riesgo de incendio.", "facil",
      "Cada vez que tanquees: ciérralo hasta que la marca quede adelante (pág. 6-14).",
      ["Tapón mal cerrado → se riega gasolina → olor y riesgo de incendio."], ["12", "1"], {"que": "ok", "cuando": "ok"}, C_TAPON)
ficha("12", "Bandeja de llenado", "La bandeja negra alrededor del cuello del [[1|tanque]], con su [[13|tapa]] y la [[14|manguera de rebose]] (las dos vienen con ella).",
      "Recoge la gasolina que se riega al tanquear y la saca por la manguera de rebose, lejos del piso.",
      ["Gasolina en el piso después de tanquear.", "Bandeja rajada."], [["golpe", "La boquilla del surtidor la golpea."], ["edad", "El plástico se cristaliza."]],
      "cambia", "Rajada, nueva: con ella vienen la tapa y la manguera de rebose.", "taller", "Mírala al tanquear: no debe quedar gasolina en ella.",
      ["Bandeja rajada → la gasolina regada cae dentro → olor y riesgo de incendio."], ["13", "14", "19", "11"], None, C_LUGAR + [["ok", f"Ref. 12 trae las refs. 13 y 14: {CAT}."]])
ficha("13", "Tapa de la bandeja", "La tapa pequeña de la [[12|bandeja de llenado]] (el catálogo solo dice «cover»).",
      "Cubre un lado de la bandeja, aprox.", ["Tapa suelta."], [["maluso", "Forzada al abrir, se parte."]],
      "cambia", "Partida, nueva o con la bandeja.", "taller", "Cuando saques la bandeja.", ["Tapa partida → entra polvo a la bandeja → tapa la manguera de rebose."], ["12"], None, C_LUGAR)
ficha("14", "Manguera de rebose", "La manguera que baja de la [[12|bandeja de llenado]] hasta debajo de la moto.",
      "Saca la gasolina regada al tanquear y el agua de lluvia que caiga en la bandeja.",
      ["Gasolina o agua estancada en la bandeja.", "Goteo bajo la moto después de tanquear (normal si se regó)."],
      [["suciedad", "Barro o insectos la tapan."], ["maluso", "Doblada al armar no deja pasar nada."]],
      "cambia", "Tapada, se sopla; rajada, nueva. Nunca la tapes.", "taller", "Cuando saques la bandeja: sóplala.",
      ["Manguera tapada → la gasolina regada se queda en la bandeja → olor y riesgo de incendio."], ["12", "15"], None, C_LUGAR)
ficha("15", "Abrazadera de la manguera de rebose", "La abrazadera de resorte que aprieta la [[14|manguera de rebose]] en su unión de abajo.", "La aprieta para que no se zafe.",
      ["Manguera zafada."], [["edad", "El resorte pierde fuerza."]], "cambia", "Floja, nueva.", "taller", "Cuando saques la bandeja.",
      ["Abrazadera floja → la manguera se zafa → la gasolina regada cae dentro."], ["14"], None, C_LUGAR)
ficha("19", "Sello del cuello", "El sello de caucho entre el cuello del [[1|tanque]] y la [[12|bandeja de llenado]].",
      "Cierra la unión para que lo regado no pase de la bandeja al tanque por fuera.", ["Gasolina sobre el tanque.", "Sello cortado."],
      [["edad", "La gasolina y el calor lo resecan."]], "cambia", "Reseco o cortado, nuevo.", "taller", "Cuando saques la bandeja.",
      ["Sello cortado → lo regado baja por fuera del tanque → olor."], ["12", "1"], None, C_LUGAR)

ficha("4", "Manguera de la gasolina", "La manguera con acoples rápidos que va de la [[5|bomba]] al inyector (fig. 8).",
      "Lleva la gasolina con presión de la bomba al inyector; aun con el motor apagado queda con presión: suéltala con un trapo encima.",
      ["Olor a gasolina con el motor andando.", "Goteo en un acople.", "La moto prende mal o se apaga."],
      [["edad", "El calor la reseca y los acoples pierden el seguro."], ["maluso", "Sacar el acople sin apretar el seguro lo parte."]],
      "cambia", "Rajada o con un acople roto, nueva: no se repara con cinta. " + SEG, "taller", "Mírala cuando quites las tapas bajas: sin grietas ni olor.",
      ["Acople flojo → gotea gasolina con presión → riesgo de incendio."], ["5", "16", "17"], None, C_LUGAR)
ficha("16", "Soporte de la manguera", "La platina que sujeta la [[4|manguera de la gasolina]] al chasis.", "La guía sin que roce ni se doble.",
      ["Manguera que vibra o roza."], [["maluso", "Doblado al desarmar."]], "reutiliza", "Sano se vuelve a poner; doblado, nuevo.", "taller",
      "Cuando quites la manguera.", ["Soporte flojo → la manguera roza → se pela y gotea."], ["4", "17"], None, C_LUGAR)
ficha("17", "Tornillo del soporte de la manguera", "El tornillo con brida que une el [[16|soporte]] al chasis.", "Mantiene firme el soporte.",
      ["Soporte flojo."], [["maluso", "Apretado de más barre la rosca."]], "reutiliza", "Sano se vuelve a poner. " + TORQ, "taller", FIJ,
      ["Tornillo flojo → la manguera vibra → roza."], ["16"], {"cuando": "ok"}, C_FIJ)

ficha("1", "Tanque de gasolina", "El tanque de 7,1 litros bajo el piso, entre tus pies, con el cuello de llenado arriba y la bomba metida por debajo.",
      "Guarda la gasolina; la [[5|bomba]] la toma desde adentro.",
      ["Olor a gasolina en el piso.", "Mancha húmeda bajo la moto.", "El indicador marca raro después de un golpe."],
      [["golpe", "Un golpe por debajo lo abolla o lo fisura."], ["edad", "El óxido o el sucio del fondo tapan el filtro."]],
      "cambia", "Fisurado, nuevo: no se suelda en casa. Abollado sin fuga se deja. " + SEG, "taller",
      "Usa gasolina sin plomo de 90 octanos o más y llena solo hasta el borde de abajo del tubo de llenado (RON 90: pág. 11-1).",
      ["Golpe por debajo → fisura → gotea gasolina → riesgo de incendio."], ["11", "12", "5", "2", "3", "20"], {"que": "ok", "cuando": "ok"}, C_GAS + C_LUGAR)
ficha("2", "Tornillos del tanque", "Los cuatro tornillos con arandela de la pestaña del [[1|tanque]].", "Lo sujetan al chasis.",
      ["Tanque que suena en los huecos."], [["maluso", "Flojos, el tanque vibra; apretados de más, dañan la rosca."]],
      "reutiliza", "Sanos se vuelven a poner, en cruz. " + TORQ, "taller", FIJ, ["Tornillo flojo → el tanque vibra → roza y se fisura."], ["1"], {"cuando": "ok"}, C_FIJ)
ficha("3", "Caucho de abajo del tanque", "La almohadilla de caucho bajo el [[1|tanque]], entre él y el chasis.", "Apoya el tanque en el chasis sin ruido, aprox.",
      ["Zumbido bajo el piso."], [["edad", "Se despega o se aplasta."]], "cambia", "Perdido, nuevo: es barato.", "taller", "Cuando saques el tanque.",
      ["Caucho perdido → el tanque toca el chasis → zumba y lo raspa."], ["1"], None, C_LUGAR)
ficha("20", "Amortiguador del tanque", "La lámina de caucho al lado del [[1|tanque]].", "Lo aísla del chasis y quita el ruido, aprox.",
      ["Zumbido bajo el piso."], [["edad", "Se despega."]], "cambia", "Perdido, nuevo.", "taller", "Cuando saques el tanque.",
      ["Amortiguador perdido → el tanque roza → se pela la pintura y se oxida."], ["1"], None, C_LUGAR)
ficha("18", "Grapas del tanque", "Las dos grapas sobre el [[1|tanque]] que sujetan cables y mangueras.", "Los guían sin que rocen, aprox.",
      ["Cable suelto sobre el tanque."], [["edad", "El plástico se quiebra."]], "cambia", "Partida, nueva.", "taller", "Cuando saques el tanque.",
      ["Grapa partida → el cable roza → se pela."], ["1"], None, C_LUGAR)

ficha("5", "Bomba de gasolina", "La bomba eléctrica metida por debajo del [[1|tanque]], con su [[6|filtro]] y el [[7|flotador]] del medidor (vienen con ella).",
      "Chupa la gasolina por el filtro y la empuja con presión por la [[4|manguera]] al inyector.",
      ["La moto da arranque y no prende.", "Se apaga o pierde fuerza al acelerar en subida.", "No oyes la bomba unos segundos al dar contacto."],
      [["suciedad", "Sucio o agua en el tanque la tapan y la recalientan."], ["maluso", "Andar siempre en reserva la calienta: la gasolina la enfría."]],
      "cambia", "Si no da presión, nueva o el filtro nuevo; la mide el taller con manómetro. " + SEG, "taller",
      "No andes siempre en reserva: la gasolina enfría la bomba.",
      ["Filtro tapado → la bomba no alcanza → la moto se ahoga al acelerar."], ["6", "7", "8", "9", "10", "4"], None, C_LUGAR + [["ok", f"Ref. 5 trae las refs. 6 y 7: {CAT}."]])
ficha("6", "Filtro de la bomba", "La malla en la entrada de la [[5|bomba]], en el fondo del tanque.", "Ataja el sucio antes de que entre a la bomba.",
      ["Pierde fuerza al acelerar.", "Se apaga con poca gasolina."], [["suciedad", "Sucio u óxido del tanque la tapan."]],
      "cambia", "Tapado, nuevo: no se lava bien.", "taller", "Cuando saques la bomba.", ["Filtro tapado → poca gasolina → la moto se ahoga."], ["5"], None, C_LUGAR)
ficha("7", "Flotador del medidor", "El brazo con flotador de la [[5|bomba]] que mide cuánta gasolina queda.",
      "Sube y baja con la gasolina y le dice al tablero el nivel.", ["El indicador no se mueve o marca mal."],
      [["maluso", "Doblado al sacar la bomba."], ["edad", "La pista se gasta."]],
      "cambia", "Doblado o sin señal, nuevo.", "taller", "Cuando saques la bomba: no lo dobles.", ["Brazo doblado → el indicador marca mal → te quedas sin gasolina."], ["5"], None, C_LUGAR)
ficha("8", "Anillo de la brida", "El anillo de caucho entre la brida de la [[5|bomba]] y el [[1|tanque]].", "Cierra la boca del tanque por debajo.",
      ["Olor a gasolina bajo el piso.", "Goteo alrededor de la bomba."], [["edad", "La gasolina lo reseca."], ["maluso", "Reusado, no sella."]],
      "cambia", "Siempre nuevo al sacar la bomba: es barato.", "taller", "Cada vez que saques la bomba.",
      ["Anillo reusado → gotea gasolina por debajo → riesgo de incendio."], ["5", "9"], None, C_LUGAR)
ficha("9", "Soporte de la bomba", "El anillo de acero que aprieta la brida de la [[5|bomba]] contra el tanque.", "Reparte el apriete de los tornillos sobre el [[8|anillo]].",
      ["Goteo alrededor de la bomba."], [["maluso", "Tornillos sin cruz lo tuercen."]], "reutiliza", "Sano se vuelve a poner; torcido, nuevo.", "taller",
      "Cuando saques la bomba.", ["Soporte torcido → el anillo aprieta disparejo → gotea."], ["5", "10", "8"], None, C_LUGAR)
ficha("10", "Tornillos del soporte de la bomba", "Los cuatro tornillos Allen del [[9|soporte de la bomba]].", "Aprietan la bomba contra el tanque.",
      ["Goteo alrededor de la bomba."], [["maluso", "Apretados de una vez y sin cruz dejan el anillo disparejo."]],
      "reutiliza", "Sanos se vuelven a poner, en cruz y parejos. " + TORQ, "taller", "Cuando saques la bomba. " + TORQ,
      ["Tornillos disparejos → el anillo no cierra → gotea gasolina."], ["9"])

d["nombres"] = {n: F[n]["nombre"] for n in F}

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Contacto.</b> Al dar contacto, la [[5|bomba]] gira unos segundos y llena de presión la [[4|manguera]] hasta el inyector: así el motor prende al primer intento.", "s": {"p": 3, "l": 4, "flujo": 1, "t": "la bomba llena la manguera"}},
    {"t": "<b>2 · Motor andando.</b> La bomba chupa por el [[6|filtro]] y mantiene la presión mientras el inyector rocía (unos 3 bar, aprox.). Lo que no usa el motor se queda en el tanque.", "s": {"p": 3, "l": 3.5, "flujo": 1, "t": "gasolina al inyector"}},
    {"t": "<b>3 · Medidor.</b> El [[7|flotador]] baja con la gasolina y el tablero lo muestra. Con 1,7 L estás en reserva (pág. 6-15): tanquea pronto, la gasolina también enfría la bomba.", "s": {"p": 3, "l": 1.7, "flujo": 1, "t": "reserva: tanquea pronto"}},
    {"t": "<b>4 · Filtro tapado.</b> Con sucio en el fondo, el [[6|filtro]] se tapa: la bomba no alcanza y la moto se ahoga al acelerar o en subida.", "s": {"p": 1, "l": 3, "flujo": 1, "tapado": 1, "t": "poca presión: se ahoga"}},
    {"t": "<b>5 · Tanquear.</b> Llena solo hasta el borde de abajo del tubo de llenado (7,1 L). Lo que se riega cae en la [[12|bandeja]] y sale por la [[14|manguera de rebose]]. Cierra bien el [[11|tapón]].", "s": {"p": 0, "l": 7.1, "rebose": 1, "t": "lleno: 7,1 L"}},
]}
d["textos"] = {"pestanasAria": "Qué ver del tanque de gasolina",
               "laminaAria": "Dibujo simplificado, de lado izquierdo, del tanque de gasolina de la NMAX 155 bajo el piso: el cuello con la bandeja de llenado y el tapón, la bomba metida por debajo y la manguera de la gasolina hacia el inyector. Cada grupo abre sus piezas.",
               "introFunciona": "Cómo la bomba lleva la gasolina al inyector, cómo se mide lo que queda y qué pasa al tanquear.",
               "introCadenas": "Casi todo empieza en un tapón mal cerrado, un filtro sucio o un anillo de la bomba reusado.",
               "introCuando": "La gasolina, sin plomo de 90 octanos o más; el tapón, bien cerrado en cada tanqueo; las fijaciones, cada 6.000 km o 6 meses."}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 19", "titulo": "Tanque de gasolina · Yamaha NMAX 155",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la lámina 19 del catálogo de partes (NMAX BBE4). La gasolina es inflamable: trabaja con el motor frío y sin fuego cerca."}
d["visor"] = {"titulo": "Tanque de gasolina", "sub": "Lámina 19 · 20 piezas"}
d["pie"] = "Esquema pedagógico de TallerYa. Torques: manual de servicio Yamaha."
d["cadenas"] = [
    {"t": "Tapón mal cerrado", "p": [["11", "El tapón queda sin la marca adelante."], ["12", "La gasolina se riega en la bandeja en cada curva."], ["14", "Sale por la manguera de rebose: olor y riesgo de incendio."]]},
    {"t": "Siempre en reserva", "p": [["1", "Se anda con menos de 1,7 L y el sucio del fondo se mueve."], ["6", "El filtro se tapa y la bomba se calienta sin gasolina que la enfríe."], ["5", "La bomba no da presión: la moto se ahoga y deja de prender."]]},
    {"t": "Anillo reusado", "p": [["8", "Al cambiar la bomba se vuelve a poner el anillo viejo."], ["10", "Aunque se aprieten en cruz, el anillo viejo ya aplastado no cierra."], ["5", "Gotea gasolina por debajo del tanque: riesgo de incendio."]]},
]
d["cuando"] = [
    {"que": "Gasolina", "cuando": "Sin plomo de <b>90 octanos</b> o más (E10 sirve). Llena solo hasta el borde de abajo del tubo de llenado; reserva: 1,7 L.",
     "fuente": f"{PROP}, pág. 11-1 (RON 90; la 6-15 dice 91) y pág. 6-15 {OK}"},
    {"que": "Tapón", "cuando": "En cada tanqueo: ciérralo con el reloj hasta que la marca quede adelante.", "fuente": f"{PROP}, pág. 6-14 {OK}"},
    {"que": "Fijaciones del chasis: comprobar", "cuando": "Cada <b>6.000 km o 6 meses</b>, en el concesionario: tornillos del tanque incluidos.",
     "fuente": f"{PROP}, fila 13 (pág. 9-5) {OK}"},
    {"que": "Anillo de la bomba", "cuando": "<b>Nuevo</b> cada vez que se saque la bomba.", "fuente": f"Práctica de taller {AP}"},
]
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades y códigos: {CAT}.",
               f"Tanque de 7,1 L, reserva 1,7 L, gasolina sin plomo de 90 octanos (E10 aceptable), nivel máximo en el borde del tubo de llenado (págs. 6-15 y 11-1); apertura con «OPEN» y «FUEL» y cierre del tapón con la marca adelante (pág. 6-14); fijaciones cada 6.000 km o 6 meses (fila 13, pág. 9-5): {PROP}."],
    "aproximado": ["Dibujo simplificado, de lado izquierdo (el plano lo muestra de tres cuartos).",
                   "Acceso al tanque y a la bandeja (piso, tapas bajas, cubierta baja, tapa central) y orden del desarme: práctica de taller; no hay manual de servicio de la NMAX en la carpeta.",
                   "Presión de la bomba (unos 3 bar) y cifras de «Cómo funciona»: aproximadas, para mostrar la idea.",
                   "Función del caucho 3, el amortiguador 20, las grapas 18 y la tapa 13: deducida del plano.",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": [f"{CAT}.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torques del tanque y del soporte de la bomba, y presión de la gasolina: no hay manual de servicio de la NMAX.",
                   "Qué hay que quitar para sacar el tanque y llegar a la bandeja de llenado (figs. 16, 27 y 28): confirmar con el manual de servicio.",
                   "3D: ninguno (las piezas se entienden en el dibujo)."]
G["con3d"] = []
G["inicio"] = "Piezas del tanque de gasolina"
d["radioToqueMin"] = 9

# ---------- números del armado: colocación automática ----------
X0, Y0, X1, Y1 = 60, 80, 860, 690
puestos = []
for p in d["piezas"]:
    if p.get("vis") != "arm":
        continue
    ax, ay = p["anc"]
    mejor = None
    for r in (38, 52, 66, 82, 100, 120, 140):
        for k in range(24):
            ang = math.pi * 2 * k / 24
            x, y = ax + r * math.cos(ang), ay + r * math.sin(ang)
            if not (X0 <= x <= X1 and Y0 <= y <= Y1):
                continue
            dmin = min([math.hypot(x - u, y - v) for u, v in puestos] + [999])
            if mejor is None or dmin > mejor[0] + 0.01:
                mejor = (dmin, x, y)
        if mejor and mejor[0] >= 58:
            break
    _, x, y = mejor
    p["et"] = [round(x - ax), round(y - ay)]
    puestos.append((x, y))

(D / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
for cmd in ([sys.executable, str(M / "separar_numeros.py"), str(D / f"{L}.json"), "--escribir"],
            [sys.executable, str(M / "aplicar_hallazgos.py"), "--reaplicar", L]):
    if cmd[-1] == L and not (D / f"{L}.hallazgos.json").exists():
        continue
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print((r.stdout + r.stderr).strip()[-300:])
for p in d["pasos"] + d["funciona"]["pasos"]:
    t = re.sub(r"\[\[[^|]+\|([^\]]+)\]\]", r"\1", re.sub("<[^>]+>", "", p["t"]))
    if len(t) > 250: print("paso largo", len(t), t[:40])
