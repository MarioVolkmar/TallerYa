"""Arma motor/datos/crypton-suspension-trasera.json (Crypton FI 115, fig. 19: brazo trasero y amortiguadores).
Parte de datos/crypton-suspension-trasera.remap.json (cb125f-suspension-trasera remapeada) y del .esqueleto.json; nunca de su propia salida.
Arte: datos/crypton-suspension-trasera-arte.js (copia de la hermana adaptada; amortiguador como pieza 10)."""
import json, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent
M = R.parent / "piloto-esquema" / "motor"
L = "crypton-suspension-trasera"
PY = sys.executable
d = json.loads((M / "datos" / f"{L}.remap.json").read_text(encoding="utf-8"))
e = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
for k in ("moto", "figura", "catalogo", "intervalos", "refsFigura"):
    d[k] = e[k]
TALLER = "manual de taller Crypton FI 115, «Basculante y conjuntos de amortiguadores traseros» (p. 6-60 a 6-64)"
PROP = "manual del propietario Crypton FI (T115FL-5)"

old = {p["id"]: p for p in d["piezas"]}
def com(i, tipo, p, anc, et, vis="exp", oculto=False):
    q = {"id": i, "n": i, "comun": tipo, "p": p, "anc": anc, "et": et, "vis": vis}
    if oculto:
        q["oculto"] = True
    return q
P1 = old["1"]; P3 = old["3"]; P8 = old["8"]; P9 = old["9"]; P4 = old["4"]; P7 = old["7"]
P1["et"] = [-6, 50]
P7["et"] = [-44, -26]
d["piezas"] = [
    P1, P3,
    com("2", "buje", {"r": 13, "ri": 7, "largo": 30, "x": 210, "y": 390}, [210, 390], [0, -30], oculto=True),
    com("5", "arandela", {"r": 15, "ri": 6.5, "e": 3, "x": 210, "y": 390}, [210, 390], [0, 30], oculto=True),
    P4,
    com("6", "arandela", {"r": 14, "ri": 6.5, "x": 210, "y": 390}, [210, 390], [-50, 16], vis="exp"),
    P7,
    {"id": "10", "n": "10", "arte": "arteAmort", "anc": [566, 236], "et": [-84, -6], "vis": "arm"},
    com("11", "tornillo", {"cabeza": 9, "brida": 12, "largo": 34, "d": 10, "x": 556, "y": 168}, [556, 168], [-44, -22], vis="arm"),
    com("12", "tornillo", {"cabeza": 9, "brida": 12, "largo": 30, "d": 10, "x": 598, "y": 370}, [598, 370], [44, -30], vis="arm"),
    P8, P9,
]
d["contexto"] = [{"arte": "arteRuedaCtx", "alPrincipio": True}]
d["ocultas"] = ["2", "4", "5"]
d.pop("carcasas", None); d.pop("kits", None)
NOM = {"1": "Brazo trasero", "2": "Bujes del brazo", "3": "Protector de la cadena", "4": "Eje del brazo",
       "5": "Arandela de empuje", "6": "Arandela de la tuerca", "7": "Tuerca del eje del brazo", "8": "Caja de la cadena",
       "9": "Tornillos de la caja", "10": "Amortiguadores traseros", "11": "Tornillos de arriba del amortiguador",
       "12": "Tornillos de abajo del amortiguador"}
d["nombres"] = dict(NOM)
d["ordenChips"] = ["8", "9", "10", "11", "12", "1", "4", "7", "6", "5", "2", "3"]

d["pasos"] = [
    {"m": {"9": [0, -150], "8": [0, -130]},
     "t": "<b>Antes y caja de la cadena.</b> Quita las cubiertas laterales, el silenciador y la rueda trasera con su barra de torsión (fig. 26). Saca los dos [[9|tornillos]] y la [[8|caja de la cadena]]. Al armar: 4 N·m, sin forzar el plástico."},
    {"m": {"11": [-96, -70], "12": [110, 40], "10": [0, -175]},
     "t": "<b>Amortiguadores.</b> Moto firme con un soporte bajo el motor y el brazo sostenido: si no, cae al soltarlos. Quita los [[11|tornillos de arriba]], los [[12|de abajo]] y saca los dos [[10|amortiguadores]]. Al armar: 32 N·m arriba y abajo."},
    {"m": {"7": [-90, -64], "6": [-136, -40], "4": [-96, 84], "1": [40, 10], "3": [40, 10]},
     "t": "<b>Brazo trasero.</b> Antes, mueve el [[1|brazo trasero]] de lado: más de 1 mm en la punta es bujes gastados. Quita la [[7|tuerca]] y la [[6|arandela]], saca el [[4|eje]] y baja el brazo librando la cadena. Al armar: grasa de litio y tuerca a 57 N·m."},
    {"m": {"2": [-170, 108], "5": [-120, 30], "3": [0, -50]},
     "t": "<b>Bujes y protector.</b> Lava el [[4|eje]], la [[5|arandela]] y los [[2|bujes]]. Rueda el eje sobre una superficie plana: si cojea, va nuevo. Con juego o rayas, bujes nuevos a prensa. Cambia el [[3|protector]] si la cadena ya lo comió."},
]
d["textoArmado"] = "Armado, desde el lado izquierdo: el brazo trasero con la caja de la cadena encima, el amortiguador izquierdo (el derecho queda detrás) y la rueda de fondo. Toca un grupo para ver sus piezas."
d["sujeta"] = {"9": ["8"], "11": ["10"], "12": ["10"], "10": ["1"], "7": ["4"], "6": ["4"], "4": ["1", "2", "5"], "1": ["2", "3"]}
d["v2"] = {"inicio": "Piezas del brazo trasero y la suspensión", "con3d": ["1"], "toqueExtra": [],
           "grupos": [
               {"id": "caja", "nombre": "Caja de la cadena", "corto": "Caja", "piezas": ["8"],
                "torn": [{"nombre": "Tornillos de la caja", "corto": "Tornillos", "ids": ["9"], "cant": 2}], "pasos": [0], "marca": [520, 300]},
               {"id": "amort", "nombre": "Amortiguadores", "corto": "Amortiguadores", "piezas": ["10"],
                "torn": [{"nombre": "Tornillos de arriba", "corto": "Arriba", "ids": ["11"], "cant": 2},
                         {"nombre": "Tornillos de abajo", "corto": "Abajo", "ids": ["12"], "cant": 2}], "pasos": [1], "marca": [640, 200]},
               {"id": "eje", "nombre": "Eje del brazo", "corto": "Eje", "piezas": ["4", "5"],
                "torn": [{"nombre": "Tuerca y arandela del eje", "corto": "Tuerca", "ids": ["7", "6"], "cant": 2}], "pasos": [2, 3], "marca": [150, 450]},
               {"id": "brazo", "nombre": "Brazo, bujes y protector", "corto": "Brazo", "piezas": ["1", "2", "3"], "torn": [], "pasos": [2, 3], "marca": [440, 470]},
           ]}

OKC = lambda n: [["ok", f"Nombre, código y cantidad: catálogo Yamaha Crypton FI 115 (BF24), fig. 19, ref. {n}."]]
AP = {"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}
def F(n, *v, **cd):
    b = e["fichas"][n]; c = dict(AP); c.update(cd)
    f = {"nombre": NOM[n], "cat": b["cat"], "codigo": b["codigo"], "certeza": OKC(n)}
    f.update(zip(("que", "sirve", "sintomas", "fallas", "decision", "porque", "dif", "cuando", "arrastra", "conecta"), v))
    f["certezaDe"] = c
    return f
fi = {}
fi["1"] = F("1", "El brazo de acero que va del chasis a la rueda trasera: adelante el tubo del [[4|eje]] con sus [[2|bujes]], atrás la ranura del eje de la rueda y la oreja de cada [[10|amortiguador]].",
    "Sostiene la rueda trasera y la deja subir y bajar girando en su eje; los amortiguadores frenan ese movimiento.",
    ["La moto se va de lado en las curvas.", "La rueda se mueve de lado con la moto en el gato.", "La llanta trasera se gasta dispareja."],
    [["desgaste", "Los bujes gastados le dan juego de lado."], ["golpe", "Una caída o un hueco fuerte lo tuerce o lo raja."]],
    "repara", "Bujes y eje se cambian sueltos. Torcido o rajado va nuevo: no se endereza (manual, p. 6-63).", "taller",
    "Revisa el juego en los servicios del cuadro y siempre después de una caída.",
    ["Brazo con juego → la rueda se tuerce → la cadena y la llanta se gastan de un lado."], ["4", "2", "10", "3"], porque="ok")
fi["2"] = F("2", "Los dos bujes metidos a presión en el tubo de adelante del [[1|brazo trasero]], uno a cada lado; el [[4|eje]] pasa por adentro.",
    "Dejan girar el brazo sobre el eje sin juego y sin roce de metal con metal.",
    ["Golpeteo atrás al pasar huecos.", "El brazo se mueve de lado o sube a saltos.", "La moto culebrea en curva."],
    [["desgaste", "Con los km y sin grasa se ovalan."], ["humedad", "El agua del lavado se lleva la grasa y los oxida."]],
    "cambia", "Gastados no se reparan: van nuevos, a prensa y engrasados.", "taller",
    "Engrásalos cada 12.000 km, como pide el manual; revisa el juego en los servicios.",
    ["Bujes secos → se ovalan → el brazo baila en el eje."], ["1", "4", "5"], cuando="ok")
fi["3"] = F("3", "La pieza de caucho que va pegada al [[1|brazo trasero]], cerca del eje, donde roza la cadena por arriba.",
    "Protege el brazo del roce de la cadena cuando sube y baja.",
    ["La cadena suena a roce cerca del eje.", "Se ve el brazo pelado o con canal."],
    [["desgaste", "La cadena lo va cortando con los km."], ["maluso", "Cadena floja de más golpea y lo come rápido."]],
    "cambia", "Es barato: cuando tenga canal profundo, va nuevo.", "facil",
    "Míralo cada vez que ajustes la cadena.",
    ["Protector roto → la cadena roza el brazo → le hace canal al metal."], ["1", "8"])
fi["4"] = F("4", "La barra de acero que atraviesa el chasis y el tubo del [[1|brazo trasero]]; se aprieta con la [[7|tuerca]] del lado izquierdo.",
    "Es el pivote: el brazo gira alrededor de él cuando la rueda sube y baja.",
    ["Golpeteo atrás en los huecos.", "El brazo se siente duro o sube a saltos."],
    [["humedad", "Sin grasa se oxida y se pega a los bujes."], ["golpe", "Una caída fuerte lo dobla."]],
    "cambia", "Doblado no se endereza: va nuevo. Rueda el eje sobre una superficie plana para verlo (manual, p. 6-63).", "taller",
    "Engrásalo cada 12.000 km con grasa de litio.",
    ["Eje oxidado → el brazo no gira libre → la suspensión trasera se pone dura."], ["1", "2", "7"], porque="ok", cuando="ok")
fi["5"] = F("5", "La arandela plana gruesa que va en el [[4|eje]], junto a los [[2|bujes]].",
    "Recibe el roce de lado del brazo y lo mantiene centrado.",
    ["Juego de lado en el brazo.", "Movimiento a saltos al subir y bajar."],
    [["desgaste", "Se adelgaza con el roce."]],
    "cambia", "El manual pide revisarla si el brazo sube a saltos; gastada, va nueva.", "taller",
    "Revísala cada vez que saques el eje.",
    ["Arandela gastada → juego de lado → los bujes trabajan torcidos."], ["4", "2"], porque="ok")
fi["6"] = F("6", "La arandela plana que va bajo la [[7|tuerca]] del eje.",
    "Reparte el apriete de la tuerca sobre el chasis.",
    ["Tuerca que se afloja."],
    [["maluso", "Si se pierde, la tuerca muerde el chasis y pierde apriete."]],
    "cambia", "Si está marcada o doblada, va nueva: cuesta poco.", "facil",
    "Revísala cada vez que saques el eje.",
    ["Sin arandela → la tuerca muerde el chasis → pierde apriete."], ["7", "4"])
fi["7"] = F("7", "La tuerca autoblocante del lado izquierdo del [[4|eje]] del brazo.",
    "Aprieta el eje para que el brazo quede firme en el chasis.",
    ["Golpeteo atrás.", "El brazo se siente flojo."],
    [["maluso", "Reusarla muchas veces o apretarla a ojo la deja floja."]],
    "cambia", "Pierde el agarre con los usos: si ya gira fácil con la mano, va nueva.", "taller",
    "Al armar, a 57 N·m; revisa el apriete en los servicios.",
    ["Tuerca floja → el eje se mueve → los bujes se ovalan."], ["4", "6"], cuando="ok")
fi["8"] = F("8", "La tapa de plástico que cubre la cadena por arriba, atornillada al [[1|brazo trasero]].",
    "Protege la cadena del agua y el barro y evita que la ropa se enrede en ella.",
    ["Ruido de roce de la cadena.", "La tapa vibra o suena."],
    [["golpe", "Los latigazos de la cadena floja la rajan."], ["maluso", "Apretar de más sus tornillos parte las orejas."]],
    "cambia", "Rajada en una oreja se puede pegar un tiempo; partida, va nueva.", "facil",
    "Míralo cada vez que lubriques la cadena.",
    ["Caja rajada → entra barro → la cadena se gasta más rápido."], ["9", "1", "3"])
fi["9"] = F("9", "Los dos tornillos con arandela que sujetan la [[8|caja de la cadena]] al brazo.",
    "Mantienen la caja quieta sin que toque la cadena.",
    ["La caja vibra o suena."],
    [["maluso", "Apretados de más parten el plástico; flojos se pierden."]],
    "cambia", "Si se pierde uno, ponlo nuevo: la caja suelta termina rajada.", "facil",
    "Al armar, a 4 N·m.",
    ["Tornillo perdido → la caja vibra → se raja."], ["8"], cuando="ok")
fi["10"] = F("10", "Los dos amortiguadores, uno a cada lado, entre el chasis y el [[1|brazo trasero]]: un resorte por fuera y un cilindro con aceite y pistón por dentro.",
    "El resorte sostiene el peso de la moto y el aceite frena el rebote para que la rueda no salte.",
    ["La moto rebota después de un hueco.", "Golpea seco atrás al pasar policías acostados.", "Aceite en el cuerpo del amortiguador."],
    [["desgaste", "El retén se gasta y bota el aceite."], ["maluso", "Andar siempre con mucho peso vence el resorte."]],
    "cambia", "Vienen sellados: si botan aceite o rebotan, se cambian los dos juntos.", "taller",
    "Revisa si funcionan y si botan aceite en los servicios del cuadro de mantenimiento.",
    ["Amortiguador sin aceite → la rueda rebota → se pierde agarre y se gasta la llanta."], ["1", "11", "12"], porque="ap", cuando="ok")
fi["11"] = F("11", "Los dos tornillos con brida que sujetan la parte de arriba de cada [[10|amortiguador]] al chasis.",
    "Fijan el amortiguador arriba y lo dejan girar en su ojo.",
    ["Golpeteo atrás en los huecos."],
    [["maluso", "Flojos, el ojo del amortiguador se ovala."]],
    "cambia", "Si la rosca está dañada, van nuevos.", "facil",
    "Al armar, a 32 N·m.",
    ["Tornillo flojo → el ojo golpea → el caucho del amortiguador se daña."], ["10"], porque="ok", cuando="ok")
fi["12"] = F("12", "Los dos tornillos con brida que sujetan la parte de abajo de cada [[10|amortiguador]] a la oreja del [[1|brazo trasero]].",
    "Fijan el amortiguador abajo y lo dejan girar en su ojo.",
    ["Golpeteo atrás en los huecos."],
    [["maluso", "Flojos, el ojo del amortiguador se ovala."]],
    "cambia", "Doblados, gastados o con la rosca dañada, van nuevos (manual, p. 6-63).", "facil",
    "Al armar, a 32 N·m.",
    ["Tornillo flojo → la oreja del brazo se gasta."], ["10", "1"], porque="ok", cuando="ok")
fi["1"]["forma3d"] = d["fichas"]["1"].get("forma3d")
if not fi["1"]["forma3d"]:
    fi["1"].pop("forma3d")
d["fichas"] = fi

for i, s in enumerate(d["funciona"]["pasos"]):
    s["s"]["cadena"] = s["s"]["cadena"].replace("25-35", "30-40")
    s["s"].pop("prec", None)
FUN = [
    "<b>1 · Reposo.</b> El resorte de cada [[10|amortiguador]] sostiene el peso de la moto y del piloto. El [[1|brazo trasero]] queda quieto, apoyado en su [[4|eje]].",
    "<b>2 · Bache.</b> La rueda sube y el [[1|brazo trasero]] gira en su [[4|eje]] sobre los [[2|bujes]]. El amortiguador se acorta y su resorte se comprime; atrás hay unos 78 mm de recorrido.",
    "<b>3 · Amortigua.</b> Dentro del [[10|amortiguador]] el pistón empuja el aceite por sus orificios: eso frena el golpe para que la rueda no rebote.",
    "<b>4 · Rebote.</b> El resorte vuelve a estirar el amortiguador y baja el brazo; el aceite frena el regreso para que la moto no salte.",
    "<b>5 · La cadena cambia con el brazo.</b> Al subir el brazo, la cadena se tensa. Por eso se le deja holgura: 30-40 mm, medida en el gato central. Si va tensa, al pasar un hueco jala el motor y la rueda.",
    "<b>6 · Bujes gastados o amortiguador vencido.</b> El [[1|brazo trasero]] baila en su eje: la rueda se tuerce en las curvas. Si el amortiguador bota aceite, la moto rebota y se siente suelta.",
]
for s, t in zip(d["funciona"]["pasos"], FUN):
    s["t"] = t
d["cadenas"] = [
    {"t": "Bujes sin grasa", "p": [["2", "Sin grasa, los bujes se secan y se ovalan."], ["4", "El eje se oxida y se pega."], ["1", "El brazo toma juego de lado: la moto culebrea en las curvas."]]},
    {"t": "Amortiguador vencido", "p": [["10", "El retén se gasta y el amortiguador bota el aceite."], ["1", "El brazo rebota después de cada hueco."], ["12", "Los golpes aflojan los tornillos y ovalan los ojos."]]},
    {"t": "Cadena floja y protector roto", "p": [["8", "Con la caja rajada entra barro a la cadena."], ["3", "La cadena floja golpea el protector y lo corta."], ["1", "Sin protector, la cadena le hace canal al brazo."]]},
]
d["cuando"] = list(e["cuando"])
d["cuando"][0]["que"] = "Lubricar la cadena"
d["cuando"] += [
    {"que": "Holgura de la cadena", "cuando": "En cada lubricación: <b>30-40 mm</b>, en el gato central.",
     "fuente": f"{PROP}, «Juego de la cadena de transmisión» (p. 7-22) <span class=\"esq-s-ok\">Seguro</span>"},
    {"que": "Brazo trasero (juego y funcionamiento)", "cuando": "Comprobar en los servicios del cuadro; <b>engrasar cada 12.000 km</b> con grasa de litio.",
     "fuente": f"{PROP}, cuadro de mantenimiento, fila 11 «Basculante» (p. 7-5) y p. 7-26 <span class=\"esq-s-ok\">Seguro</span>"},
    {"que": "Amortiguadores", "cuando": "Comprobar si funcionan y si botan aceite en los servicios del cuadro.",
     "fuente": f"{PROP}, cuadro de mantenimiento, fila 19 «Conjuntos amortiguadores» (p. 7-6) <span class=\"esq-s-ok\">Seguro</span>"},
]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · Crypton FI 115 · fig. 19",
               "titulo": "Suspensión trasera: brazo y amortiguadores",
               "aviso": "La figura trae el brazo trasero, su eje y bujes, la caja de la cadena y los dos amortiguadores; la rueda (fig. 26) va de fondo."}
d["visor"] = {"titulo": "Brazo trasero y amortiguadores", "sub": "Fig. 19 · 12 piezas · dibujo TallerYa"}
d["textos"].update(pestanasAria="Qué ver del brazo trasero y la suspensión",
    laminaAria="Dibujo del brazo trasero de la Crypton FI 115 visto desde la izquierda, con la caja de la cadena, el amortiguador y el eje del brazo. Cada grupo abre sus piezas.",
    introFunciona="El brazo gira en su eje cuando la rueda sube; el resorte sostiene y el aceite frena el rebote.",
    introCadenas="Bujes secos, un amortiguador vencido o una cadena floja terminan en una moto que culebrea o rebota.",
    introCuando="Lo que pide el manual para la cadena, el brazo y los amortiguadores.")
d["pie"] = "TallerYa · piloto de esquema v2 · 29-nov-2026 · solo local"
d["fuentes"] = {
    "seguro": ["Números, nombres, cantidades y códigos: catálogo de partes Yamaha Crypton FI 115 (BF24, Colombia), fig. 19 «Brazo trasero & suspensión».",
               f"Orden de desarme, juego lateral del brazo 1 mm, eje que no debe cojear, grasa de litio, tuerca del eje 57 N·m, amortiguadores 32 N·m arriba y abajo, caja de la cadena 4 N·m: {TALLER}.",
               f"Holgura de la cadena 30-40 mm, engrase del basculante cada 12.000 km, revisión de basculante y amortiguadores, recorrido trasero 78 mm: {PROP} (p. 7-5, 7-6, 7-22, 7-26 y especificaciones)."],
    "aproximado": ["Dibujo: proporciones del plano, vista desde la izquierda en caballera; el amortiguador derecho queda detrás.",
                   "Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller."],
    "lista": ["Catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 19.", TALLER + ".", PROP + "."]}
d["pendientes"] = ["El amortiguador derecho no se dibuja (queda detrás del izquierdo).", "Sin 3D del amortiguador (solo el brazo)."]
d.pop("radioToqueMin", None) if False else None
(M / "datos" / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
hal = M / "datos" / f"{L}.hallazgos.json"
if hal.exists():
    subprocess.run([PY, str(M / "aplicar_hallazgos.py"), "--reaplicar", L], cwd=M)
subprocess.run([PY, str(M / "separar_numeros.py"), f"datos/{L}.json", "--escribir"], cwd=M)
print("escrito", L)
