"""Arma motor/datos/crypton-cambio.json (Crypton FI 115, fig. 14: leva de cambio y horquillas). Sin hermana.
Parte de datos/crypton-cambio.esqueleto.json; nunca de su propia salida. Arte propio: datos/crypton-cambio-arte.js."""
import json, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent
M = R.parent / "piloto-esquema" / "motor"
L = "crypton-cambio"
PY = sys.executable
d = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
e = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
tr = json.loads((M / "datos" / "crypton-transmision.json").read_text(encoding="utf-8"))
T_EC = "manual de taller Crypton FI 115, «Eje de cambio» (p. 4-57 a 4-60)"
T_TR = "manual de taller Crypton FI 115, «Transmisión» (p. 4-67 a 4-69)"
CAT_P = "catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 14"
YT, YB = 450, 330

def com(i, tipo, p, anc, lab, vis="arm", **kw):
    p = dict(p); p.setdefault("eje", "horizontal")
    r = {"id": i, "n": i, "comun": tipo, "p": p, "anc": anc, "et": [lab[0] - anc[0], lab[1] - anc[1]], "vis": vis}; r.update(kw); return r
def art(i, fn, anc, lab, vis="arm"):
    return {"id": i, "n": i, "arte": fn, "anc": anc, "et": [lab[0] - anc[0], lab[1] - anc[1]], "vis": vis}

d["arte"] = L
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["piezas"] = [
    art("1", "arteTambor", [250, 478], [250, 530]),
    art("9", "arteBarra", [540, YB], [606, YB]),
    art("11", "arteHorq11", [300, 250], [346, 292]),
    art("12", "arteHorq12", [420, 296], [470, 290]),
    art("2", "arteSegmento", [104, 400], [78, 362]),
    art("7", "arteTope", [88, 560], [136, 594]),
    art("5", "arteNeutro", [536, YT], [594, YT]),
    com("3", "tornillo", {"cabeza": 9, "d": 7, "largo": 22, "x": 92, "y": YT}, [86, YT], [44, YT], vis="exp"),
    com("4", "pasador", {"r": 4, "largo": 14, "x": 124, "y": YT - 24, "copias": [[0, 0], [-48, 0]]}, [126, YT - 24], [166, 402], vis="exp"),
    com("6", "resorte", {"r": 6, "largo": 20, "vueltas": 5, "alambre": 2, "x": 512, "y": YT}, [508, YT], [594, 506], vis="exp", oculto=True),
    com("8", "resorte", {"r": 7, "largo": 14, "vueltas": 4, "alambre": 2.4, "eje": "vertical", "x": 50, "y": 600}, [50, 594], [44, 616]),
    com("10", "resorte", {"r": 10, "largo": 26, "vueltas": 6, "alambre": 2.4, "x": 262, "y": YB, "copias": [[0, 0], [0, -210]]}, [252, YB], [200, 298]),
]
d["carcasas"] = []
d["ocultas"] = []
d["encuadreArmado"] = [14, 96, 700, 544]
d["comun"] = {"atras": [-0.4, -0.3]}
NOM = {"1": "Tambor del cambio", "2": "Segmento del tambor", "3": "Tornillo del segmento", "4": "Pasadores guía del segmento",
       "5": "Contacto de neutro", "6": "Resorte del contacto de neutro", "7": "Palanca de tope", "8": "Resorte de la palanca de tope",
       "9": "Barra guía de las horquillas", "10": "Resortes de la barra guía", "11": "Horquilla del secundario", "12": "Horquilla del primario"}
d["nombres"] = dict(NOM)
d["ordenChips"] = ["7", "8", "3", "2", "4", "9", "10", "11", "12", "1", "5", "6"]
d["pasos"] = [
    {"m": {"7": [-40, 40], "8": [-40, 40]},
     "t": "<b>Palanca de tope.</b> Con la tapa derecha, el embrague (fig. 12) y el eje de cambio (fig. 15) fuera, saca el seguro, la arandela y la [[7|palanca de tope]] con su [[8|resorte]]. Al armar: el rodillo asentado en un hueco del segmento."},
    {"m": {"3": [-70, 0], "2": [-50, 0], "4": [-30, 0]},
     "t": "<b>Segmento.</b> Saca el [[3|tornillo]], el [[2|segmento]] y los dos [[4|pasadores]] de la punta del tambor. Al armar: pasadores en sus agujeros y traba roscas en el tornillo (p. 4-60)."},
    {"m": {"9": [0, -60], "10": [0, -60], "11": [0, -90], "12": [60, -90]},
     "t": "<b>Horquillas (taller).</b> Con el cárter separado (fig. 8), saca la [[9|barra guía]] con sus [[10|resortes]] y luego las horquillas del [[11|secundario]] y del [[12|primario]]; márcalas. Al armar: cada seguidor en su ranura."},
    {"m": {"1": [0, 90], "5": [70, 90], "6": [50, 90]},
     "t": "<b>Tambor (taller).</b> Saca el [[1|tambor]]; del extremo salen el [[5|contacto de neutro]] y su [[6|resorte]]. Al armar: caja en neutro y, antes de cerrar, gira el tambor y revisa que entren todas las marchas."},
]
d["textoArmado"] = "Armado, visto de lado con el cárter abierto: abajo el tambor con sus dos ranuras; encima la barra guía con las dos horquillas, que suben hasta los engranajes que se deslizan en la caja. A la izquierda, el segmento con la palanca de tope; a la derecha, el contacto de neutro."
d["sujeta"] = {"7": ["2"], "8": ["7"], "3": ["2"], "2": ["4", "1"], "9": ["11", "12"], "10": ["11", "12"], "11": ["1"], "12": ["1"], "1": ["5"], "5": ["6"]}
d["v2"] = {"inicio": "Piezas del cambio", "con3d": [], "toqueExtra": [],
           "grupos": [
               {"id": "tope", "nombre": "Palanca de tope", "corto": "Tope", "piezas": ["7", "8"], "torn": [], "pasos": [0], "marca": [40, 520]},
               {"id": "segmento", "nombre": "Segmento del tambor", "corto": "Segmento", "piezas": ["2"],
                "torn": [{"nombre": "Tornillo del segmento", "corto": "Tornillo", "ids": ["3"], "cant": 1},
                         {"nombre": "Pasadores guía", "corto": "Pasadores", "ids": ["4"], "cant": 2}], "pasos": [1], "marca": [130, 370]},
               {"id": "horquillas", "nombre": "Horquillas y barra guía", "corto": "Horquillas", "piezas": ["11", "12", "9", "10"], "torn": [], "pasos": [2], "marca": [640, 300]},
               {"id": "tambor", "nombre": "Tambor y contacto de neutro", "corto": "Tambor", "piezas": ["1", "5", "6"], "torn": [], "pasos": [3], "marca": [560, 520]},
           ]}

OKC = lambda n: [["ok", f"Nombre, código y cantidad: {CAT_P}, ref. {n}."]]
AP = {"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}
def F(n, *v, cert=None, **cd):
    b = e["fichas"][n]; c = dict(AP); c.update(cd)
    f = {"nombre": NOM[n], "cat": b["cat"], "codigo": b["codigo"], "certeza": OKC(n) + (cert or [])}
    f.update(zip(("que", "sirve", "sintomas", "fallas", "decision", "porque", "dif", "cuando", "arrastra", "conecta"), v))
    f["certezaDe"] = c
    return f
CHOR = ["ok", f"Seguidor de leva y dedos de la horquilla: dobleces, daños, rayaduras o desgaste → horquilla nueva; si las horquillas no corren suave en la barra, horquillas y barra se cambian juntas: {T_TR}."]
CBAR = ["ok", f"Barra guía: hacerla rodar sobre una superficie plana; curva → nueva, sin enderezarla: {T_TR}."]
CTAM = ["ok", f"Ranuras, segmento o cojinete del tambor con daños o desgaste → conjunto del tambor nuevo: {T_TR}, p. 4-69."]
CTOP = ["ok", f"Palanca de tope doblada o dañada, o rodillo que gira áspero → nueva; resorte de la palanca dañado o gastado → nuevo: {T_EC}, p. 4-60."]
CSEG = ["ok", f"Orden de desarme (seguro, arandela, palanca de tope, segmento y pasadores) y tornillo del segmento a 12 N·m con traba roscas: {T_EC}, p. 4-57, 4-59 y 4-60."]
CORD = ["ok", f"Orden: barra guía con sus resortes, horquillas y tambor, con el cárter separado: {T_TR}, p. 4-67."]
G_C = "Revísalo cuando se abra el cárter."
fi = {}
fi["1"] = F("1", "El cilindro de acero con dos ranuras que serpentean por su superficie; va abajo de la caja, entre las dos mitades del cárter.",
    "Cada vez que pisas el pedal gira un paso, y sus ranuras corren las horquillas a un lado o al otro para trabar la marcha que toca.",
    ["Cambios duros o que no entran.", "La moto se sale de cambio.", "Se salta marchas."],
    [["desgaste", "Con aceite viejo se gastan las ranuras."], ["maluso", "Cambiar a la brava, sin soltar el embrague, castiga las ranuras."]],
    "cambia", "Si las ranuras tienen daños, arañazos o desgaste, va el conjunto del tambor nuevo (manual de taller).", "taller", G_C,
    ["Ranura gastada → la horquilla no llega al fondo → la marcha se sale."], ["11", "12", "2", "5"], cert=[CTAM, CORD], porque="ok")
fi["2"] = F("2", "La estrella de acero atornillada en la punta del [[1|tambor]], del lado del embrague, con un hueco por cada marcha.",
    "Recibe el empujón del eje de cambio y gira el tambor un paso; en sus huecos se asienta la [[7|palanca de tope]].",
    ["Cambios que no quedan en su sitio.", "Pedal que no devuelve o se traba."],
    [["desgaste", "Con los años se redondean los huecos."], ["maluso", "Tornillo sin traba roscas se afloja."]],
    "reutiliza", "Si los huecos y los dientes están sanos se vuelve a poner; dañado o gastado, va nuevo.", "taller",
    "Revísalo cuando saques el embrague.", ["Hueco redondeado → el tope no sostiene el paso → la marcha queda a medias."], ["1", "3", "4", "7"], cert=[CSEG, CTAM], porque="ok")
fi["3"] = F("3", "El tornillo que sujeta el [[2|segmento]] a la punta del [[1|tambor]].", "Mantiene firme el segmento contra el tambor.",
    ["Cambios que se descuadran."], [["maluso", "Sin traba roscas se afloja con la vibración."]],
    "reutiliza", "Con la rosca sana se vuelve a poner, con traba roscas (manual, p. 4-60).", "taller", "Cada vez que se saque el segmento.",
    ["Tornillo flojo → el segmento baila → los cambios se descuadran."], ["2", "1"], cert=[CSEG], porque="ok")
fi["4"] = F("4", "Los dos pasadores cortos que unen el [[2|segmento]] con el [[1|tambor]].", "Hacen que el segmento y el tambor giren juntos, en la posición justa.",
    ["Cambios descuadrados."], [["maluso", "Se pierden al desarmar."]],
    "reutiliza", "Sanos se vuelven a poner en sus agujeros; si se pierden, nuevos.", "taller", "Cada vez que se saque el segmento.",
    ["Pasador perdido → el segmento queda corrido → la marcha no entra completa."], ["2", "1"], cert=[CSEG])
fi["5"] = F("5", "El pasador de bronce con punta redonda que sale del extremo del [[1|tambor]], del lado de la cadena.",
    "En neutro toca el interruptor del cárter y enciende la luz N del tablero.",
    ["Luz N que no prende o prende en otra marcha."], [["desgaste", "Se gasta la punta."], ["maluso", "Se traba con mugre del aceite viejo."]],
    "cambia", "Gastado o trabado, va nuevo junto con su [[6|resorte]]; antes, revisa el interruptor y su cable.", "taller", G_C,
    ["Contacto gastado → la luz N no prende → el arranque puede no dejar prender en neutro."], ["1", "6"])
fi["6"] = F("6", "El resorte pequeño que empuja el [[5|contacto de neutro]] contra el interruptor.", "Mantiene el contacto apoyado para que la luz N prenda.",
    ["Luz N que titila o no prende."], [["desgaste", "Pierde fuerza con los años."]],
    "cambia", "Vencido o roto, va nuevo junto con el contacto.", "taller", G_C, ["Resorte débil → el contacto no toca → la luz N falla."], ["5", "1"])
fi["7"] = F("7", "La palanca con un rodillo en la punta que se apoya en el [[2|segmento]]; gira sobre su perno empujada por un [[8|resorte]].",
    "Cae en el hueco de cada marcha y sostiene el tambor quieto: así el cambio no se mueve solo.",
    ["La moto se sale de cambio.", "Cambios sin el «clic» de siempre.", "Se salta marchas."],
    [["desgaste", "El rodillo se pone áspero."], ["maluso", "Golpes de cambio la doblan."]],
    "cambia", "Doblada, dañada o con el rodillo áspero, va nueva (manual, p. 4-60).", "taller", "Revísala cuando saques el embrague.",
    ["Tope sin fuerza → el tambor queda entre dos marchas → se sale el cambio."], ["2", "8"], cert=[CTOP], porque="ok")
fi["8"] = F("8", "El resorte de torsión que aprieta la [[7|palanca de tope]] contra el segmento.", "Le da la fuerza para que el tope sostenga cada marcha.",
    ["Cambios flojos, sin «clic».", "Se sale de cambio."], [["desgaste", "Pierde fuerza con los años."]],
    "cambia", "Dañado o gastado, va nuevo (manual, p. 4-60).", "taller", "Revísalo cuando saques el embrague.",
    ["Resorte vencido → el tope no sostiene → la marcha se suelta."], ["7"], cert=[CTOP], porque="ok")
fi["9"] = F("9", "La barra de acero sobre la que se deslizan las dos horquillas.", "Guía las horquillas en línea recta para que corran los engranajes sin trabarse.",
    ["Cambios duros.", "Horquillas que se traban."], [["maluso", "Un golpe de cambio fuerte la puede curvar."]],
    "cambia", "Ruédala sobre una superficie plana: si está curva va nueva, sin enderezarla; si las horquillas no corren suave, cambia barra y horquillas juntas (manual de taller).",
    "taller", G_C, ["Barra curva → las horquillas se traban → cambios duros."], ["11", "12", "10"], cert=[CBAR, CHOR, CORD], porque="ok")
fi["10"] = F("10", "Los dos resortes que van en la [[9|barra guía]], junto a las horquillas.", "Empujan las horquillas para que asienten en su sitio sin juego.",
    ["Ruido de horquillas.", "Cambios imprecisos."], [["desgaste", "Pierden fuerza con los años."]],
    "cambia", "Vencidos o rotos, van nuevos.", "taller", G_C, ["Resorte vencido → la horquilla baila → la marcha queda a medias."], ["9", "11", "12"], cert=[CORD])
def horq(n, otra):
    return F(n, "La horquilla de bronce que abraza el cuello de un engranaje que se desliza; abajo lleva el seguidor que corre por la ranura del [[1|tambor]].",
        "Cuando el tambor gira, su ranura la corre a un lado y ella desliza el engranaje para que sus dientes laterales traben la marcha.",
        ["La moto se sale de cambio.", "Cambios duros o que no entran.", "Chillido de la horquilla al rozar."],
        [["desgaste", "Con aceite viejo se gastan los dedos y el seguidor."], ["maluso", "Cambiar sin soltar el embrague la dobla."]],
        "cambia", "Con dobleces, rayaduras o desgaste en los dedos o el seguidor, va nueva (manual de taller).", "taller", G_C,
        ["Horquilla gastada → el engranaje no llega al fondo → se redondean los dientes laterales → se sale el cambio."], ["1", "9", otra], cert=[CHOR, CORD], porque="ok")
fi["11"] = horq("11", "12")
fi["12"] = horq("12", "11")
d["fichas"] = fi

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Neutro.</b> Las dos horquillas están al centro: ningún engranaje queda trabado. El [[5|contacto de neutro]] toca el interruptor y se prende la luz N.",
     "s": {"k": 0, "m": "neutro", "n1": "El tambor está en neutro:", "n2": "ningún engranaje trabado."}},
    {"t": "<b>2 · Primera.</b> Pisas el pedal: el eje de cambio gira el [[2|segmento]] y el [[1|tambor]] da un paso. Su ranura corre una horquilla y el engranaje traba la 1.ª. La luz N se apaga.",
     "s": {"k": 1, "m": "1.ª", "n1": "La ranura corre la horquilla", "n2": "del secundario: 1.ª trabada."}},
    {"t": "<b>3 · Segunda.</b> Otro paso del tambor: la primera horquilla vuelve al centro y la otra corre el engranaje del primario. Cada marcha mueve solo una horquilla.",
     "s": {"k": 2, "m": "2.ª", "n1": "Ahora trabaja la horquilla", "n2": "del primario: 2.ª trabada."}},
    {"t": "<b>4 · El tope sostiene.</b> En cada paso la [[7|palanca de tope]] cae en el hueco siguiente del segmento y deja quieto el tambor: por eso el cambio no se mueve solo.",
     "s": {"k": 3, "m": "3.ª", "tope": "firme", "n1": "El tope cae en su hueco", "n2": "y sostiene la 3.ª."}},
    {"t": "<b>5 · Se sale el cambio.</b> Con una [[11|horquilla]] doblada o el [[8|resorte del tope]] vencido, el engranaje queda a medias y la marcha se suelta con la carga. Toca abrir el cárter (taller).",
     "s": {"k": 3, "fs": 0.5, "m": "3.ª (a medias)", "tope": "flojo", "n1": "El engranaje no llega al fondo:", "n2": "la marcha se suelta."}},
]}
d["cadenas"] = [
    {"t": "Cambiar sin soltar el embrague", "p": [["11", "Los dedos de la horquilla se doblan."], ["1", "El seguidor gasta la ranura del tambor."], ["7", "El engranaje queda a medias y la moto se sale de cambio."]]},
    {"t": "Aceite vencido", "p": [["9", "Las horquillas ya no corren suave en la barra."], ["12", "Se gastan los dedos de las horquillas."], ["1", "Los cambios entran duros."]]},
    {"t": "Resorte del tope vencido", "p": [["8", "La palanca empuja con menos fuerza."], ["7", "El rodillo no se asienta en el hueco del segmento."], ["1", "El tambor queda entre dos marchas: se salta o se sale el cambio."]]},
]
c0 = dict(tr["cuando"][0])
c0["que"] = "Aceite del motor (también lubrica el cambio)"
d["cuando"] = [c0]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · Crypton FI 115 · fig. 14",
               "titulo": "Leva de cambio y horquillas",
               "aviso": "La figura trae el tambor del cambio con su segmento, la palanca de tope, el contacto de neutro, la barra guía y las dos horquillas. Los engranajes que mueven van en la fig. 13 y el pedal y el eje de cambio en la fig. 15."}
d["visor"] = {"titulo": "Leva de cambio y horquillas", "sub": "Fig. 14 · 12 piezas · dibujo TallerYa"}
d["textos"] = {"pestanasAria": "Qué ver del cambio",
    "laminaAria": "Dibujo del tambor del cambio de la Crypton FI 115 visto de lado, con las dos horquillas en su barra guía subiendo hasta los engranajes de la caja, el segmento con la palanca de tope a la izquierda y el contacto de neutro a la derecha. Cada grupo abre sus piezas.",
    "introFunciona": "Cómo el pedal cambia de marcha: el tambor gira un paso, una ranura corre una horquilla y esa horquilla traba el engranaje.",
    "introCadenas": "Un cambio a la brava o un resorte vencido no fallan solos: terminan en marchas que se salen.",
    "introCuando": "El cambio no tiene revisión por km: se cuida con el aceite del motor a tiempo."}
d["pie"] = "TallerYa · piloto de esquema v2 · 29-nov-2026 · solo local"
d["sistema"] = "Cambio"
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades y códigos: {CAT_P}.",
               f"Desarme de la palanca de tope y del segmento, tornillo del segmento a 12 N·m con traba roscas, revisión de la palanca, del rodillo y de su resorte: {T_EC}, p. 4-59 y 4-60.",
               f"Orden con el cárter separado (barra guía y resortes, horquillas, tambor); revisión de horquillas, barra y ranuras del tambor: {T_TR}, p. 4-67 a 4-69.",
               "Aceite a los 1.000 km y cada 2.000: manual del propietario Crypton FI (T115FL-5), cuadro, fila 20."],
    "aproximado": ["Dibujo: vista de lado con el cárter abierto, como la fig. 13; forma de las ranuras, de las horquillas y del segmento de un cambio Yamaha de 4 marchas, sin escala.",
                   "Qué horquilla va en cada eje (catálogo: horquilla 1 = ref. 11, horquilla 2 = ref. 12): en el dibujo la 1 en el secundario y la 2 en el primario; confirmar en el motor.",
                   "Dónde van los resortes de la barra guía: deducido del plano.",
                   "Función del contacto de neutro y de su resorte: práctica de taller.",
                   "Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller."],
    "lista": [CAT_P + ".", T_EC + ".", T_TR + ".", "Manual del propietario Crypton FI (T115FL-5)."]}
d["pendientes"] = [
                   "Confirmar en el motor qué horquilla (ref. 11 o 12) mueve cada engranaje.",
                   "Sin 3D: las piezas se entienden en el dibujo."]
(M / "datos" / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
if (M / "datos" / f"{L}.hallazgos.json").exists():
    subprocess.run([PY, str(M / "aplicar_hallazgos.py"), "--reaplicar", L], cwd=M)
subprocess.run([PY, str(M / "separar_numeros.py"), f"datos/{L}.json", "--escribir"], cwd=M)
print("escrito", L)
