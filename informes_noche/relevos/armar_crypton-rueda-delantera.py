"""Arma motor/datos/crypton-rueda-delantera.json (Crypton FI 115, fig. 24: rueda delantera).
Parte de datos/crypton-rueda-delantera.remap.json (crypton-rueda-trasera remapeada) y del .esqueleto.json; nunca de su propia salida.
El arte se arma aparte: relevos/arte_crypton-rueda-delantera/ (ayudas + llanta de la trasera + propio.js)."""
import json, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent
M = R.parent / "piloto-esquema" / "motor"
L = "crypton-rueda-delantera"
PY = sys.executable
d = json.loads((M / "datos" / f"{L}.remap.json").read_text(encoding="utf-8"))
e = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
for k in ("moto", "figura", "catalogo", "intervalos", "refsFigura"):
    d[k] = e[k]
TALLER = "manual de taller Crypton FI 115, «Rueda delantera» (p. 6-3 a 6-8)"
PROP = "manual del propietario Crypton FI (T115FL-5)"

C = (560, 250)
def ax(t):  # punto del eje a la profundidad t (vector B = [0.5, -0.32])
    return [round(C[0] + 0.5 * t, 1), round(C[1] - 0.32 * t, 1)]
def com(i, tipo, p, anc, et, vis="exp", oculto=False, n=None):
    q = {"id": i, "n": n or i, "comun": tipo, "p": p, "anc": anc, "et": et, "vis": vis}
    if oculto:
        q["oculto"] = True
    return q
x4, y4 = ax(56)
d["piezas"] = [
    com("4b", "rodamiento", {"r": 14, "ri": 7, "x": x4, "y": y4}, [x4, y4], [0, -26], oculto=True, n="4"),
    {"id": "11", "n": "11", "arte": "arteVelocimetro", "args": ax(64), "anc": ax(64), "et": [30, -26], "vis": "exp", "oculto": True},
    com("10", "arandela", {"r": 12, "ri": 7, "x": ax(80)[0], "y": ax(80)[1]}, ax(80), [0, -24], oculto=True),
    com("9", "tuerca", {"r": 11, "x": ax(86)[0], "y": ax(86)[1]}, ax(86), [0, -24], oculto=True),
    com("2", "buje", {"r": 9, "ri": 6, "largo": 60, "x": C[0], "y": C[1]}, list(C), [0, -24], oculto=True),
    com("4", "rodamiento", {"r": 14, "ri": 7, "x": ax(-4)[0], "y": ax(-4)[1]}, ax(-4), [0, -24], oculto=True),
    com("3", "reten", {"r": 14, "ri": 8, "x": ax(-8)[0], "y": ax(-8)[1]}, ax(-8), [0, -28], vis="arm"),
    {"id": "1", "n": "1", "comun": "rin", "p": {"x": 560, "y": 250, "r": 106, "tipo": "aleacion", "brazos": 5, "radios": 0, "pestana": 9}, "anc": [611, 161], "et": [30, -42], "vis": "arm"},
    {"id": "6", "n": "6", "arte": "arteNeumatico", "args": [560, 250], "anc": [560, 361], "et": [0, 0], "vis": "exp", "oculto": True},
    {"id": "5", "n": "5", "arte": "arteLlanta", "args": [560, 250], "anc": [643, 333], "et": [42, 40], "vis": "arm"},
    com("7", "buje", {"r": 11, "ri": 7, "largo": 14, "x": ax(-18)[0], "y": ax(-18)[1]}, ax(-18), [-46, 30], vis="arm"),
    {"id": "8", "n": "8", "arte": "arteEje", "args": ax(-30), "anc": ax(-30), "et": [-62, -14], "vis": "arm"},
]
d["contexto"] = [{"arte": "arteHorquilla", "alPrincipio": True}]
d["encuadreArmado"] = [330, 70, 480, 373.3]
d["ocultas"] = ["2", "4", "6", "9", "10", "11"]
d.pop("carcasas", None); d.pop("kits", None)
NOM = {"1": "Rin delantero", "2": "Separador de los rodamientos", "3": "Retén de la rueda", "4": "Rodamientos de la rueda",
       "5": "Llanta delantera", "6": "Neumático", "7": "Collar del eje", "8": "Eje de la rueda", "9": "Tuerca del eje",
       "10": "Arandela del eje", "11": "Caja del velocímetro"}
d["nombres"] = dict(NOM)
d["ordenChips"] = ["8", "9", "10", "7", "11", "1", "5", "6", "3", "4", "2"]

d["pasos"] = [
    {"m": {"9": [205, -131], "10": [175, -112]},
     "t": "<b>Rueda en el aire y tuerca.</b> Suelta el cable del velocímetro. Moto en el gato central con un bloque bajo el motor; saca el cáliper (fig. 25) sin colgarlo de la manguera ni apretar la manigueta. Quita la [[9|tuerca]] y la [[10|arandela]]."},
    {"m": {"8": [-330, 211], "7": [-200, 128], "11": [140, -90]},
     "t": "<b>Eje y rueda.</b> Saca el [[8|eje]] sosteniendo la rueda y bájala; salen el [[7|collar]] y la [[11|caja del velocímetro]]. Al armar: caja con su tope contra la barra, bombea la horquilla y tuerca a 39 N·m."},
    {"m": {"3": [-160, 102], "4": [-125, 80], "2": [-40, 150], "4b": [100, -64]},
     "t": "<b>Rodamientos.</b> Solo si suenan o tienen juego: quita el disco (fig. 25) y el [[3|retén]], bota uno de los [[4|rodamientos]] desde el otro lado, saca el [[2|separador]] y el otro. Al armar: nuevos, empujados por la pista de afuera, y retén nuevo."},
    {"m": {"5": [260, 170], "6": [140, 80], "1": [0, 0]},
     "t": "<b>Llanta y neumático.</b> En la desmontadora, saca la [[5|llanta]] y el [[6|neumático]] sin pellizcarlo. Al armar: flecha de giro hacia adelante, balanceo de la rueda y 29 psi en frío."},
]
d["textoArmado"] = "Armado, desde el lado derecho (el del disco, que va en la fig. 25): el rin de aleación con su llanta, la cabeza del eje y el collar adelante y la barra de la horquilla detrás. Toca un grupo para ver sus piezas."
d["sujeta"] = {"9": ["8"], "10": ["8"], "8": ["7", "11", "1"], "3": ["4"], "4": ["2"], "2": ["4b"], "1": ["5"], "5": ["6"]}
d["v2"] = {"inicio": "Piezas de la rueda delantera", "con3d": ["4"], "toqueExtra": [],
           "grupos": [
               {"id": "eje", "nombre": "Eje y caja del velocímetro", "corto": "Eje", "piezas": ["8", "7", "11"],
                "torn": [{"nombre": "Tuerca del eje", "corto": "Tuerca", "ids": ["9"], "cant": 1},
                         {"nombre": "Arandela del eje", "corto": "Arandela", "ids": ["10"], "cant": 1}], "pasos": [0, 1]},
               {"id": "rodamientos", "nombre": "Rodamientos y retén", "corto": "Rodamientos", "piezas": ["3", "4", "4b", "2"], "torn": [], "pasos": [2], "marca": [606, 206]},
               {"id": "rueda", "nombre": "Rin, llanta y neumático", "corto": "Rueda", "piezas": ["1", "5", "6"], "torn": [], "pasos": [3], "marca": [672, 352]},
           ]}

OKC = lambda n: [["ok", f"Nombre, código y cantidad: catálogo Yamaha Crypton FI 115 (BF24), fig. 24, ref. {n}."]]
AP = {"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}
def F(n, *v, **cd):
    b = e["fichas"][n]; c = dict(AP); c.update(cd)
    f = {"nombre": NOM[n], "cat": b["cat"], "codigo": b["codigo"], "certeza": OKC(n)}
    f.update(zip(("que", "sirve", "sintomas", "fallas", "decision", "porque", "dif", "cuando", "arrastra", "conecta"), v))
    f["certezaDe"] = c
    return f
fi = {}
fi["1"] = F("1", "La rueda de aluminio fundido, de cinco brazos: en el centro lleva el cubo con los [[4|rodamientos]] y a un lado el disco del freno (fig. 25).",
    "Sostiene la [[5|llanta]] y gira sobre los rodamientos alrededor del [[8|eje]].",
    ["Vibra el manubrio a cierta velocidad.", "La llanta pierde aire sin hueco visible.", "La moto se va de lado al frenar."],
    [["golpe", "Un hueco a velocidad le tuerce o le raja el borde."], ["maluso", "Desmontar la llanta con palancas raya el borde y deja fuga."]],
    "cambia", "Se mide el descentramiento: límite 1,0 mm en rin fundido. Si pasa, o si está rajado, va nuevo: un rin de aluminio no se endereza a martillo.",
    "taller", "Revísalo al cambiar la llanta o después de un golpe fuerte.", ["Hueco a velocidad → rin torcido → vibra y la llanta pierde aire."], ["5", "4", "8"], porque="ok")
fi["2"] = F("2", "El tubo que va dentro del cubo, entre los dos [[4|rodamientos]], alrededor del [[8|eje]].",
    "Aguanta el apriete de la tuerca: sin él, las pistas de adentro se juntan y los rodamientos se frenan.",
    ["Rueda dura o que se calienta en el centro.", "Rodamientos que se dañan seguido."],
    [["maluso", "Si se arma sin él o torcido, los rodamientos se aprietan y se dañan."]],
    "reutiliza", "Dura mucho: se reutiliza si no está torcido ni gastado en las puntas. No armes la rueda sin él.",
    "taller", "Se revisa cuando cambias los rodamientos.", ["Separador mal puesto → rodamientos apretados → se calientan y suenan."], ["4", "8"])
fi["3"] = F("3", "El retén de caucho que tapa el cubo por el lado derecho (el del disco), por fuera del [[4|rodamiento]].",
    "No deja entrar agua ni barro al rodamiento y guarda su grasa.", ["Óxido o grasa sucia en el rodamiento.", "Rodamiento que suena pronto."],
    [["edad", "El labio se endurece y se raja."], ["humedad", "Lavar la moto a presión en el centro de la rueda le mete agua."]],
    "cambia", "Va nuevo cada vez que lo sacas: al sacarlo se dobla. Al armar, con grasa en el labio.",
    "taller", "Cuando cambias los rodamientos.", ["Retén roto → entra agua → el rodamiento se oxida y suena."], ["4", "7"])
fi["4"] = F("4", "Los dos rodamientos de bolas del cubo, uno a cada lado del [[2|separador]].",
    "Dejan girar la rueda suave alrededor del [[8|eje]], que no gira.",
    ["Zumbido que sube con la velocidad.", "Juego al mover la rueda de lado con la moto en el aire.", "Rueda que gira dura."],
    [["desgaste", "Con los km se gastan las bolas y las pistas."], ["humedad", "Agua que pasa el [[3|retén]] los oxida."]],
    "cambia", "No se reparan: van los dos nuevos y con retén nuevo. Se instalan empujando solo por la pista de afuera, con el cubo limpio.",
    "taller", "Revisa el juego en los servicios; cámbialos si suenan o tienen juego.", ["Rodamiento gastado → juego en la rueda → la moto se siente floja al frenar."], ["2", "3", "1"], porque="ok")
fi["5"] = F("5", "La llanta 70/90-17 que va sobre el [[1|rin]], con el [[6|neumático]] adentro.",
    "Agarra el piso para frenar y doblar y amortigua los golpes pequeños.",
    ["Se va de lado en curva o con lluvia.", "Desgaste disparejo.", "Vibra a cierta velocidad."],
    [["desgaste", "El dibujo se gasta y en mojado resbala."], ["maluso", "Andar con poca presión la calienta y gasta los lados."]],
    "cambia", "Va nueva cuando el dibujo llega al límite o tiene cortes o bombas. Presión en frío: 29 psi. Después de cambiarla, la rueda se balancea.",
    "taller", "Revisa la presión y el dibujo antes de salir.", ["Presión baja → la llanta se calienta → se gasta de lado y agarra menos."], ["1", "6"], porque="ok", cuando="ok")
fi["6"] = F("6", "El tubo de caucho (2.25/2.50-17) que va adentro de la [[5|llanta]] y guarda el aire.",
    "Guarda el aire que sostiene el peso de la moto.", ["Pierde aire de a poco.", "Se desinfla de golpe con un clavo."],
    [["maluso", "Se pellizca al montar la llanta con palancas."], ["edad", "Con los años se cuartea en la válvula."]],
    "cambia", "Un hueco pequeño se parcha; si está cuarteado, pellizcado en varias partes o la válvula está rota, va nuevo.",
    "media", "Cuando pierde aire o al cambiar la llanta.", [], ["5", "1"])
fi["7"] = F("7", "El buje corto que va en el [[8|eje]], entre la barra derecha de la horquilla y el [[3|retén]].",
    "Llena el espacio y centra la rueda entre las barras; sobre él trabaja el labio del retén.",
    ["Rueda corrida hacia un lado.", "Retén que gotea grasa."],
    [["desgaste", "El labio del retén lo marca con los años."], ["maluso", "Si se pierde o se arma al revés, la rueda queda corrida."]],
    "reutiliza", "Se reutiliza si está liso; si tiene surco donde toca el retén, va nuevo.",
    "media", "Se revisa cada vez que sacas la rueda.", [], ["8", "3"])
fi["8"] = F("8", "La barra de acero que entra por el lado derecho y atraviesa la horquilla y la rueda.",
    "Sostiene la rueda y une las dos barras de la horquilla: no gira, la rueda gira a su alrededor.",
    ["Rueda que se mueve de lado.", "La horquilla no baja parejo."],
    [["golpe", "Un golpe de frente lo tuerce."], ["humedad", "Sin grasa se oxida y se pega."]],
    "cambia", "Se mide la flexión: límite 0,25 mm. Si pasa, va nuevo; no se endereza. Al armar, con grasa.",
    "media", "Se revisa y se engrasa cada vez que sacas la rueda.", ["Eje torcido → la rueda se tuerce → la moto se va de lado."], ["7", "11", "9"], porque="ok")
fi["9"] = F("9", "La tuerca autoblocante del lado izquierdo del [[8|eje]].",
    "Aprieta el eje con la horquilla, el collar, los rodamientos y la caja del velocímetro.",
    ["Rueda que suena o se mueve al frenar."], [["maluso", "Reusarla muchas veces o apretarla poco la deja floja."]],
    "cambia", "Es autoblocante: si el anillo de nailon ya no frena, va nueva. Aprieta a 39 N·m después de bombear la horquilla.",
    "media", "Cada vez que sacas la rueda.", ["Tuerca floja → el eje se mueve → la rueda baila al frenar."], ["8", "10"], porque="ok")
fi["10"] = F("10", "La arandela plana que va debajo de la [[9|tuerca]] del eje.",
    "Reparte el apriete de la tuerca sobre la horquilla.", ["No da síntomas propios."],
    [["maluso", "Si se pierde, la tuerca muerde la barra."]],
    "reutiliza", "Se reutiliza si no está doblada.", "facil", "Cada vez que sacas la rueda.", [], ["9", "8"])
fi["11"] = F("11", "La caja con engranajes del lado izquierdo del cubo, donde se conecta el cable del velocímetro.",
    "Dos pestañas del cubo la mueven al girar la rueda y ella gira el cable que mueve la aguja del velocímetro.",
    ["El velocímetro no marca o la aguja tiembla.", "Ruido en el centro de la rueda."],
    [["desgaste", "Los dientes o las pestañas se gastan."], ["maluso", "Si se arma con las pestañas fuera de sus ranuras, se rompe al girar."]],
    "cambia", "Si los dientes están gastados o rotos, va nueva. Al armar: con grasa, pestañas en sus ranuras y su tope contra el de la barra de la horquilla.",
    "media", "Se revisa si el velocímetro deja de marcar.", ["Caja mal puesta → se rompen las pestañas → el velocímetro deja de marcar."], ["1", "8"], porque="ok")
fi["6"]["arrastra"] = ["Tubo pellizcado → pierde aire → la llanta trabaja baja y se daña."]
fi["7"]["arrastra"] = ["Collar con surco → el retén no sella → entra agua al rodamiento."]
fi["10"]["arrastra"] = ["Sin arandela → la tuerca muerde la barra → pierde apriete."]
d["fichas"] = fi

d["funciona"] = {"vbCelular": "0 0 430 880", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · El eje no gira.</b> La [[9|tuerca]] aprieta, entre las dos barras de la horquilla, el [[8|eje]], el [[7|collar]], la pista de adentro de cada [[4|rodamiento]], el [[2|separador]] y la [[11|caja del velocímetro]]: todo eso queda quieto.", "s": {"quieto": True, "vel": 0}},
    {"t": "<b>2 · La rueda gira sobre los rodamientos.</b> El cubo del [[1|rin]] y la pista de afuera de los rodamientos giran; las bolas ruedan entre las dos pistas. Por eso la rueda gira suave aunque el eje esté apretado.", "s": {"gira": True, "vel": 30}},
    {"t": "<b>3 · El separador aguanta el apriete.</b> El [[2|separador]] es el que recibe la fuerza de la tuerca. Sin él, las pistas de adentro se juntan, el rodamiento se frena, se calienta y se daña.", "s": {"quieto": True, "sep": True, "gira": True, "vel": 30}},
    {"t": "<b>4 · El velocímetro.</b> Dos pestañas del cubo mueven el anillo de la [[11|caja del velocímetro]]; su piñón gira el cable y la aguja sube con la velocidad.", "s": {"gira": True, "vel": 60}},
    {"t": "<b>5 · El retén ataja el agua.</b> El [[3|retén]] gira con el cubo y su labio roza el [[7|collar]]: no deja entrar agua ni barro al rodamiento. Lavar con chorro a presión en el centro de la rueda le mete agua.", "s": {"gira": True, "reten": True, "vel": 40}}]}
d["cadenas"] = [
    {"t": "Rodamiento gastado", "p": [["3", "El retén se raja y entra agua con barro."], ["4", "El rodamiento se oxida, suena y toma juego."], ["1", "La rueda se mueve de lado: la moto se siente floja al frenar y en las curvas."]]},
    {"t": "Tuerca del eje floja", "p": [["9", "La tuerca queda floja o sin el apriete de 39 N·m."], ["8", "El eje se mueve dentro de la horquilla."], ["4", "Los rodamientos trabajan de lado y se dañan; la rueda baila al frenar."]]},
    {"t": "Llanta con poca presión", "p": [["6", "El neumático pierde aire de a poco."], ["5", "La llanta trabaja aplastada: se calienta, se gasta de lado y agarra menos."], ["1", "En un hueco, el borde del rin pega contra el piso y se tuerce."]]},
]
d["cuando"] = [
    {"que": "Llanta delantera", "cuando": "Presión y dibujo <b>antes de salir</b>; 29 psi en frío.",
     "fuente": f"{PROP}, sección «Neumáticos» y cuadro de mantenimiento (p. 42, fila 9) <span class=\"esq-s-ok\">Seguro</span>", "tarea": "llanta-del"},
    {"que": "Rodamientos de la rueda", "cuando": "Comprobar en los servicios del cuadro de mantenimiento.",
     "fuente": f"{PROP}, cuadro de mantenimiento (p. 42, fila 10 «Cojinetes de rueda») <span class=\"esq-s-ok\">Seguro</span>"},
]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · Crypton FI 115 · fig. 24",
               "titulo": "Rueda delantera · Yamaha Crypton FI 115",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la fig. 24 del catálogo Yamaha (BF24). El disco y el cáliper van en la fig. 25."}
d["visor"] = {"titulo": "Rueda delantera", "sub": "Fig. 24 · 11 piezas · dibujo TallerYa"}
d["textos"].update(pestanasAria="Qué ver de la rueda delantera",
    laminaAria="Dibujo de la rueda delantera de la Crypton FI 115 vista desde la derecha, con el eje, los rodamientos y la caja del velocímetro. Cada grupo abre sus piezas.",
    introFunciona="El eje queda quieto y apretado; la rueda gira sobre dos rodamientos y mueve el velocímetro.",
    introCadenas="Un retén roto, una tuerca floja o poca presión terminan en una rueda floja o torcida.",
    introCuando="Lo que pide el manual para la llanta y los rodamientos.")
d["pie"] = "TallerYa · piloto de esquema v2 · 29-nov-2026 · solo local"
d["fuentes"] = {"seguro": ["Números, nombres, cantidades y códigos: catálogo de partes Yamaha Crypton FI 115 (BF24, Colombia), fig. 24 «Rueda delantera».",
        f"Tuerca del eje 39 N·m tras bombear la horquilla, tope de la caja del velocímetro contra la barra, rodamientos por la pista de afuera, balanceo tras cambiar la llanta, descentramiento del rin 1,0 mm y flexión del eje 0,25 mm: {TALLER}.",
        f"Llanta 70/90-17 y 29 psi en frío; revisar llantas y cojinetes: {PROP} (cuadro de mantenimiento, p. 42)."],
    "aproximado": ["Dibujo simplificado desde el lado derecho, sin el disco (fig. 25); las piezas comunes se ven de frente. Lados según la foto del fabricante y el plano: cabeza del eje, collar, retén y disco a la derecha; caja del velocímetro, arandela y tuerca a la izquierda, detrás.",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": ["Catálogo de partes Yamaha Crypton FI 115 2019 (BF24, Colombia), fig. 24.", "Manual de taller Yamaha Crypton FI 115 (traducción, cap. 6).", "Manual del propietario Yamaha Crypton FI (T115FL-5)."]}
d["pendientes"] = ["Cada cuántos km se revisan los rodamientos: el cuadro solo dice «comprobar»."]
d["sistema"] = "rueda"
d.pop("perfiles", None)
for k in [k for k in d if k.startswith("x")]:
    d.pop(k)

out = M / "datos" / f"{L}.json"
out.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("escrito", out.name)
for c in ([PY, str(M / "separar_numeros.py"), str(out), "--escribir"],
          [PY, str(M / "aplicar_hallazgos.py"), "--reaplicar", L] if (M / "datos" / f"{L}.hallazgos.json").exists() else None,
          [PY, str(M / "autocontrol.py"), L, "--rapido"]):
    if c:
        r = subprocess.run(c, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(M))
        print("\n".join((r.stdout + r.stderr).strip().splitlines()[-12:]))
