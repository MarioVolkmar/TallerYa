import sys, copy; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "sport100-freno"; d = cargar(L); e = esq(L)
CAT = "catálogo de partes TVS Sport 100 ELS/KLS 2026 (Auteco), fig. 28 «Rueda delantera (versión aspas)» (págs. 49-50 del PDF)"
MAN = "manual del propietario TVS Sport 100 ELS (Auteco)"
S = '<span class="esq-s-ok">Seguro</span>'

d.update(moto="tvs-sport100", catalogo="tvs-sport100", figura=28, intervalos="tvs_sport_100", hermana="crypton-rueda-trasera")
d["contexto"] = []
d["kits"] = {}
REFS = ["1", "2", "3", "4", "5", "6", "8", "10", "11", "12", "13", "14", "15A", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25", "26", "27", "28", "29"]
d["refsFigura"] = REFS
d["ocultas"] = []
d["cabeza"].update(cinta="TallerYa · esquema piloto · fig. 28", titulo="Rueda y freno delantero · TVS Sport 100",
  aviso="Prototipo local. Dibujos propios de TallerYa; números de la fig. 28 del catálogo (versión aspas, freno SBT): rin de aleación, freno de tambor y piñón del velocímetro. La llanta Everroll (ref. 30) es la otra llanta que trae el catálogo; los cables del freno y del SBT van en otras figuras.")
d["visor"].update(titulo="Rueda delantera", sub="Fig. 28 · 27 números")
d["textos"].update(pestanasAria="Qué ver de la rueda delantera",
  laminaAria="Dibujo de la rueda delantera de la TVS Sport 100 desde el lado derecho: tuerca y buje del eje adelante y, detrás de la rueda, el plato del freno de tambor con sus levas y el piñón del velocímetro. Cada número abre la ficha de su pieza.",
  introFunciona="Cómo frena el tambor delantero, en seis pasos. A la izquierda, el tambor en corte con las bandas, la leva interna y los resortes; a la derecha, la manigueta, el giro de la leva y el cable del SBT.",
  introCadenas="En el freno de tambor una pieza mala gasta a las demás: así se encadenan las fallas.",
  introCuando="Lo que pide el manual de la TVS Sport 100 y lo que conviene revisar en el taller.")
d["pie"] = "TallerYa · piloto del esquema · rueda delantera TVS Sport 100 · 30-nov-2026 · solo local"
d["textoArmado"] = "La rueda delantera vista desde el lado derecho. El plato del freno, con las levas y el piñón del velocímetro, va del otro lado, detrás de la rueda. Toca un grupo para ver sus piezas."

# ---------------- piezas ----------------
def C(id, comun, x, y, et=(0, -26), vis="exp", oc=True, n=None, **p):
    q = {"id": id, "n": n or id, "comun": comun, "p": dict(p, x=x, y=y), "anc": [x, y], "et": list(et), "vis": vis}
    if oc: q["oculto"] = True
    return q
def A(id, arte, x, y, et=(0, -26), vis="exp", oc=False, anc=None):
    q = {"id": id, "n": id, "arte": arte, "args": [x, y], "anc": list(anc or [x, y]), "et": list(et), "vis": vis}
    if oc: q["oculto"] = True
    return q
d["piezas"] = [
  A("21", "arteEje", 540, 262.8, et=(-26, 18)),
  A("15A", "artePortaBandas", 585, 234, et=(110, -40), vis="arm"),
  A("11", "arteBandas", 582, 236, et=(52, 0), oc=True),
  C("29", "pasador", 585, 204, r=5, largo=18),
  C("27", "oring", 580, 208, r=7, g=2),
  C("26", "arandela", 588, 203, r=9, ri=5, e=2),
  A("25", "arteLeva", 591, 200, et=(-24, -22)),
  C("28", "tornillo", 598, 193, oc=False, cabeza=6, largo=18, d=7),
  C("24", "arandela", 604, 198, r=6, ri=3.5, e=2),
  C("23", "tuerca", 600, 195, oc=False, r=8),
  C("12", "reten", 584, 235, r=14, ri=8),
  C("13", "pinon", 588, 232, r=12, dientes=12),
  C("14", "arandela", 591, 230, r=10, ri=6, e=2),
  C("17", "pasador", 600, 262, r=3, largo=22),
  C("16", "arandela", 596, 259, r=5, ri=2.5, e=1),
  C("18", "arandela", 600, 270, r=6, ri=3, e=1),
  C("19", "buje", 604, 266, r=7, ri=4, largo=12),
  C("20", "reten", 606, 268, r=6, ri=3),
  C("22", "tornillo", 612, 258, cabeza=5, largo=14, d=5),
  C("10", "arandela", 606, 222, r=10, ri=6, e=2),
  C("2b", "arandela", 612, 218, n="2", r=12, ri=7, e=2),
  C("4b", "rodamiento", 574, 241, n="4", r=14, ri=7),
  C("5", "buje", 560, 249, r=10, ri=6, largo=30),
  C("4a", "rodamiento", 552, 254, n="4", r=14, ri=7),
  {"id": "8", "n": "8", "comun": "rin", "p": {"x": 560, "y": 250, "r": 106, "tipo": "aleacion", "brazos": 5, "radios": 0, "pestana": 9}, "anc": [611, 161], "et": [30, -42], "vis": "arm"},
  A("6", "arteLlanta", 560, 250, et=(42, 40), vis="arm", anc=[643, 333]),
  C("3", "buje", 546, 259, et=(-30, -34), vis="arm", oc=False, r=11, ri=7, largo=14),
  C("2a", "arandela", 540, 263, n="2", r=12, ri=7, e=2),
  C("1", "tuerca", 537, 265, et=(-76, -6), vis="arm", oc=False, r=12),
]
d["sujeta"] = {"1": ["2a", "21"], "21": ["3", "2b", "15A", "10", "4a", "4b", "5"], "15A": ["11"], "23": ["28", "24"], "28": ["25"], "25": ["26", "27", "29"],
  "22": ["19"], "19": ["17", "16", "18", "20"], "12": ["13", "14"]}

# ---------------- pasos (corrimientos calculados hacia la posición final) ----------------
POS = {p["id"]: list(p["anc"]) for p in d["piezas"]}
def mov(dest):
    m = {}
    for i, v in dest.items():
        if isinstance(v, tuple) and v[0] == "d": dx, dy = v[1], v[2]
        else: dx, dy = v[0] - POS[i][0], v[1] - POS[i][1]
        POS[i][0] += dx; POS[i][1] += dy; m[i] = [round(dx, 1), round(dy, 1)]
    return m
PLATO = ["15A", "11", "29", "27", "26", "25", "28", "24", "23", "12", "13", "14", "17", "16", "18", "19", "20", "22"]
def paso(t, m): return {"t": t, "m": m}
d["pasos"] = [
  paso("<b>Cables.</b> Moto en el gato central y un soporte bajo el motor: la rueda en el aire. Desenrosca la tuerca «I» y saca el cable del freno de la [[25|leva]]; suelta también el del SBT (tuerca «S») y el del velocímetro del [[19|buje]].", {}),
  paso("<b>Eje.</b> Quita la [[1|tuerca]] y su [[2|arandela]], saca el [[21|eje]] con la otra arandela y baja la rueda. El [[3|buje]] del lado derecho sale suelto. Al armar: el plato encajado en su tope de la barra y prueba el freno antes de rodar.",
       mov({"1": (70, 560), "2a": (122, 566), "21": (180, 630), "2b": (330, 612), "3": (160, 520)})),
  paso("<b>Plato.</b> Saca el [[15A|portabandas]] del tambor del [[8|rin]] con todo lo que lleva y la [[10|arandela]]. Limpia el polvo con un trapo húmedo, sin soplarlo. Mira el tambor: rayado u ovalado, frena a saltos.",
       mov(dict({i: ("d", 200, -40) for i in PLATO}, **{"10": (712, 236)}))),
  paso("<b>Bandas.</b> Ábrelas en V desde la [[29|leva interna]] y sácalas con sus resortes. Forro gastado, roto o con grasa: van nuevas y en juego. Al armar: un toque de grasa en la leva y el pivote, nada en el forro.",
       mov({"11": (790, 330)})),
  paso("<b>Levas.</b> Marca la [[25|leva]] y la [[29|leva interna]]. Quita [[23|tuerca]], [[24|arandela]] y [[28|tornillo]]; saca la leva, la [[26|arandela]], el [[27|o-ring]] y la leva interna por dentro. Al armar: marcas alineadas, o-ring nuevo.",
       mov({"25": (700, 62), "28": (790, 50), "24": (838, 58), "23": (868, 62), "26": (866, 128), "27": (866, 170), "29": (868, 250)})),
  paso("<b>Velocímetro.</b> Saca el [[12|retén]], el [[13|piñón]] y su [[14|arandela]]. Quita el [[22|tornillo]] y saca el [[19|buje]] con el [[17|pin]], sus arandelas ([[16|de 5]] y [[18|de 6 mm]]) y el [[20|retén]]. Al armar: grasa en los dientes, retenes nuevos.",
       mov({"12": (640, 440), "13": (700, 440), "14": (752, 440), "22": (860, 440), "17": (640, 530), "16": (688, 530), "18": (728, 530), "19": (774, 530), "20": (826, 530)})),
  paso("<b>Rodamientos.</b> Saca uno de los [[4|rodamientos]] con extractor, el [[5|buje]] separador y el otro. Cambiar la [[6|llanta]] es trabajo de desmontadora. Al armar: rodamientos nuevos, empujados por la pista de afuera.",
       mov({"4a": (400, 520), "5": (460, 520), "4b": (520, 520), "6": ("d", -382, 99), "8": ("d", 0, 0)})),
]
d["v2"]["grupos"] = [
  {"id": "eje", "nombre": "Eje, tuerca y buje", "corto": "Eje", "piezas": ["21", "3"], "torn": [{"nombre": "Tuerca y arandelas del eje", "corto": "Tuerca", "ids": ["1", "2a", "2b"], "cant": 3}], "pasos": [0, 1]},
  {"id": "freno", "nombre": "Plato del freno, bandas, levas y velocímetro", "corto": "Freno", "piezas": ["15A", "11", "29", "25", "10", "26", "27", "12", "13", "14", "17", "16", "18", "19", "20"],
   "torn": [{"nombre": "Tornillo, arandela y tuerca de la leva", "corto": "Tornillo", "ids": ["28", "24", "23"], "cant": 3}, {"nombre": "Tornillo del buje del velocímetro", "corto": "Tornillo", "ids": ["22"], "cant": 1}], "pasos": [2, 3, 4, 5]},
  {"id": "rueda", "nombre": "Rin, llanta y rodamientos", "corto": "Rueda", "piezas": ["8", "6", "4a", "4b", "5"], "torn": [], "pasos": [6]},
]
d["v2"].pop("deriva", None)
d["v2"]["con3d"] = []
d["ordenChips"] = ["8", "6", "15A", "11", "25", "29", "21", "1", "3", "4", "5", "13", "19", "17", "12", "20", "2", "10", "14", "16", "18", "22", "23", "24", "26", "27", "28"]
d["encuadreArmado"] = [360, 92, 390, 303]
d = reemplazar(d, [("Piezas de la rueda trasera", "Piezas de la rueda delantera")])

# ---------------- fichas ----------------
viejas = d["fichas"]; d["fichas"] = {}; d["nombres"] = {}
def F(ref, nombre, que, corto, sirve, sint, fallas, dec, porque, dif, cuando, arr, con, cert=(), cdef=None):
    ef = e["fichas"].get(ref, {})
    d["fichas"][ref] = {"nombre": nombre, "cat": ef.get("cat", ""), "codigo": ef.get("codigo", ""), "que": que, "corto": corto, "sirve": sirve,
      "sintomas": sint, "fallas": fallas, "decision": dec, "porque": porque, "dif": dif, "cuando": cuando, "arrastra": arr, "conecta": con,
      "certeza": [["ok", "Nombre, cantidad y código: " + CAT + "."]] + list(cert) + [["ap", "Función, fallas y decisión: práctica de taller."]],
      "certezaDe": cdef or {}}
    d["nombres"][ref] = nombre
CABLE = f"juego libre de la manigueta 15-20 mm, ajuste con la tuerca «I» y la «S» del SBT: {MAN}, p. 45"
F("1", "Tuerca del eje", "La tuerca que cierra el [[21|eje]] del lado derecho, contra su [[2|arandela]].",
  "Aprieta el eje y mantiene la rueda firme en la barra. Es la tuerca grande del lado derecho del centro de la rueda.",
  "Aprieta el eje y deja la rueda firme en la barra.", ["La rueda se siente suelta o golpea al frenar."], [["floja", "Sin el torque, el eje se mueve y gasta los rodamientos."]],
  "reutiliza", "Se reutiliza si la rosca está sana; rosca barrida, va nueva.", "basico", "Revísala cuando bajes la rueda; torque: manual de servicio.",
  ["Tuerca floja → el [[21|eje]] juega → los [[4|rodamientos]] se gastan."], ["2", "21"], [["ok", "Rosca M12 × 1,25: " + CAT + "."]])
F("2", "Arandelas del eje", "Las dos arandelas planas del [[21|eje]]: una bajo la [[1|tuerca]] y otra bajo la cabeza del eje.",
  "Reparten el apriete del eje para no marcar la barra ni el buje. Son dos arandelas planas, una en cada punta del eje.",
  "Reparten el apriete del eje.", ["Marcas en la barra o en el buje."], [["deformada", "Apretada de más se dobla y deja de asentar."]],
  "reutiliza", "Se reutilizan si están planas.", "basico", "Míralas cada vez que saques el eje.", [], ["1", "21"], [["ok", "Medida 12 × 22 × 2 mm, dos piezas: " + CAT + "."]])
F("3", "Buje derecho de la rueda", "El buje que va entre la barra derecha y el rodamiento del rin.",
  "Mantiene la rueda centrada entre las barras. Es el tubo corto del lado derecho, entre la barra y el centro de la rueda.",
  "Mantiene la rueda centrada y no deja que la barra apriete el rodamiento.", ["La rueda roza a un lado o el freno queda corrido."], [["olvidado", "Si no se pone al armar, la rueda queda descentrada."]],
  "reutiliza", "Se reutiliza; solo cambia si está rayado o doblado.", "basico", "Revísalo cuando bajes la rueda.", ["Sin el buje → la rueda se corre → el plato del freno roza."], ["4", "21"])
F("4", "Rodamientos de la rueda", "Los dos rodamientos del centro del [[8|rin]], uno a cada lado del [[5|buje separador]].",
  "Dejan que la rueda gire suave sobre el eje. Son dos balineras, una a cada lado del centro del rin.",
  "Dejan girar la rueda suave sobre el [[21|eje]].", ["Zumbido que sube con la velocidad.", "La rueda juega de lado con la moto en el aire."], [["desgaste", "Agua y barro secan la grasa."], ["golpe", "Huecos fuertes los marcan."]],
  "cambia", "No se reparan: si suenan o juegan, van nuevos, los dos.", "taller", "Revisa el juego de la rueda en cada mantenimiento.",
  ["Rodamiento gastado → la rueda juega → el [[11|freno]] trabaja torcido y se gasta disparejo."], ["5", "8", "21"], [["ok", "Medida 12 × 37 × 12 mm, dos piezas: " + CAT + "."]])
F("5", "Buje separador", "El tubo que va dentro del centro del [[8|rin]], entre los dos [[4|rodamientos]].",
  "Mantiene la distancia entre los rodamientos para que el apriete no los aplaste. Va escondido dentro del centro de la rueda.",
  "Aguanta el apriete del eje entre los dos rodamientos.", ["Rodamientos nuevos que suenan pronto."], [["olvidado", "Sin él, el apriete carga los rodamientos de lado."]],
  "reutiliza", "Se reutiliza si no está doblado.", "taller", "Revísalo cuando cambies rodamientos.", ["Sin el buje → la tuerca aprieta los rodamientos → se dañan en pocos km."], ["4", "21"])
F("6", "Llanta delantera", "La llanta 2.75-17 con su neumático (el tubo), montada en el [[8|rin]].",
  "Agarra el piso y amortigua los golpes pequeños. Es la llanta de la rueda de adelante, con el neumático por dentro.",
  "Agarra el piso y amortigua los golpes pequeños.", ["La moto se va de lado o vibra.", "Se desinfla seguido."], [["presion", "Baja de aire se gasta por los bordes y se calienta."], ["pinchazo", "Un clavo pincha el neumático."]],
  "cambia", "Cuando el labrado llega al indicador o tiene cortes, va nueva; el neumático se parcha o se cambia.", "taller", "Calibra a 25 psi en frío cada semana.",
  ["Llanta baja → la rueda se calienta → el neumático se pincha con un golpe."], ["8"],
  [["ok", "Medida 2.75-17 41P 4PR y presión de 25 psi: " + MAN + ", p. 15."], ["ok", "La ref. 30 es la otra llanta del catálogo (Everroll 2.75/17 TT): " + CAT + "."]], {"cuando": "ok"})
F("8", "Rin delantero", "El rin de aleación de 1.85 × 17 con aspas; por dentro del centro está el tambor del freno.",
  "Sostiene la llanta y lleva por dentro el tambor donde frenan las bandas. Es la rueda de aluminio con aspas.",
  "Sostiene la llanta y lleva el tambor del freno.", ["Vibración que no se quita al balancear.", "Freno que pulsa: tambor ovalado."], [["golpe", "Un hueco fuerte dobla la pestaña."], ["tambor", "Bandas gastadas hasta el metal rayan el tambor."]],
  "cambia", "Un rin doblado o rajado no se endereza: va nuevo.", "taller", "Míralo cuando bajes la rueda.", ["Tambor rayado → las bandas nuevas se gastan rápido → el freno pierde fuerza."], ["4", "6", "11"],
  [["ok", "Rin de aleación 1.85 × 17: " + CAT + "."]])
F("10", "Arandela del plato", "Una arandela plana en el centro del [[15A|portabandas]], donde pasa el [[21|eje]].",
  "Deja un apoyo plano entre el plato del freno y la barra. Es una arandela delgada en el centro del plato.",
  "Deja un apoyo plano entre el plato y la barra.", ["El plato queda con juego en el eje."], [["perdida", "Se cae al bajar la rueda y se olvida."]],
  "reutiliza", "Se reutiliza si está plana.", "basico", "Ponla cada vez que armes el plato.", [], ["15A", "21"], [["ap", "Lugar en el centro del plato: por el plano de la fig. 28."]])
F("11", "Bandas del freno", "El juego de dos bandas con forro y sus dos resortes, montado en el [[15A|portabandas]].",
  "Rozan el tambor y frenan la rueda cuando aprietas la manigueta. Son las dos piezas curvas con forro, dentro del centro de la rueda.",
  "Rozan el tambor del [[8|rin]] y frenan la rueda.", ["El freno delantero no agarra o hay que apretar mucho.", "Chirrido o rayado metálico."], [["desgaste", "El forro se gasta con el uso."], ["grasa", "Con grasa o mojadas, resbalan."]],
  "cambia", "Se cambian en juego cuando el forro está gastado, roto o con grasa.", "media", "Revisa las bandas cada 5.000 km.",
  ["Bandas gastadas → la [[29|leva interna]] gira de más → el freno pierde fuerza."], ["15A", "29", "8"],
  [["ok", "Revisión de bandas cada 5.000 km: " + MAN + ", cronograma (p. 36)."]], {"cuando": "ok"})
F("12", "Retén del portabandas", "El retén del centro del [[15A|portabandas]], delante del [[13|piñón del velocímetro]].",
  "No deja entrar agua ni polvo al freno y al piñón del velocímetro. Es el anillo de caucho del centro del plato.",
  "No deja entrar agua ni polvo al freno.", ["Óxido o barro dentro del tambor."], [["reseco", "Se endurece y deja pasar agua."]],
  "cambia", "Al abrir el plato, va nuevo.", "media", "Cámbialo cuando desarmes el plato.", ["Retén vencido → entra agua → las [[11|bandas]] resbalan."], ["13", "15A"])
F("13", "Piñón del velocímetro", "El engranaje del centro del [[15A|portabandas]] que gira con la rueda y mueve el [[17|pin]].",
  "Toma el giro de la rueda para mover el velocímetro. Es el engranaje pequeño que va en el centro del plato del freno.",
  "Toma el giro de la rueda y lo pasa al [[17|pin del velocímetro]].", ["El velocímetro no marca o la aguja salta."], [["dientes", "Sin grasa, los dientes se comen."]],
  "cambia", "Con dientes comidos, va nuevo.", "media", "Engrásalo cada vez que abras el plato.", ["Piñón gastado → el velocímetro no marca → no ves la velocidad."], ["14", "17"])
F("14", "Arandela del piñón", "La arandela que va detrás del [[13|piñón del velocímetro]].",
  "Deja girar el piñón sin rozar el plato. Es una arandela delgada detrás del engranaje del velocímetro.",
  "Deja girar el piñón sin rozar.", ["Chillido del velocímetro al rodar."], [["gastada", "Se gasta con el giro."]],
  "reutiliza", "Se reutiliza si no está gastada.", "media", "Revísala cuando saques el piñón.", [], ["13"])
F("15A", "Portabandas (plato del freno)", "El plato del freno delantero, del lado izquierdo; lleva las [[11|bandas]], las levas y el piñón del velocímetro.",
  "Sostiene las bandas y las levas del freno y no deja que giren con la rueda. Es la tapa redonda del lado izquierdo del centro de la rueda.",
  "Sostiene el freno; su ranura encaja en el tope de la barra para que no gire.", ["Ruido metálico al frenar.", "El plato gira o se corre."], [["tope", "Si no encaja en su tope, gira al frenar y tuerce el cable."], ["polvo", "El polvo del forro se acumula adentro."]],
  "reutiliza", "Se reutiliza; si está rajado, va nuevo.", "media", "Límpialo cada vez que cambies bandas.", ["Plato fuera del tope → gira al frenar → revienta el cable del freno."], ["11", "25", "29", "13", "19"],
  [["ok", "Versión con freno SBT: " + CAT + "."]])
F("16", "Arandela del pin (5 mm)", "Una arandela delgada de 5 mm en el [[17|pin del velocímetro]].",
  "Ajusta el juego del pin del velocímetro. Es una arandela muy pequeña en el eje del pin.",
  "Ajusta el juego del pin.", ["Ruido del velocímetro."], [["perdida", "Es tan pequeña que se pierde."]],
  "reutiliza", "Se reutiliza si no está gastada.", "media", "Revísala cuando saques el pin.", [], ["17"])
F("17", "Pin del velocímetro", "El eje con engranaje que gira con el [[13|piñón]] y mueve el cable del velocímetro, dentro del [[19|buje]].",
  "Pasa el giro del piñón al cable del velocímetro. Es el eje pequeño con dientes que sale por abajo del plato.",
  "Pasa el giro al cable del velocímetro.", ["El velocímetro no marca."], [["dientes", "Sin grasa, se comen sus dientes."]],
  "cambia", "Con dientes comidos, va nuevo con el piñón.", "media", "Engrásalo cuando abras el plato.", ["Pin gastado → el cable no gira → el velocímetro no marca."], ["13", "19"])
F("18", "Arandela del pin (6 mm)", "La otra arandela del [[17|pin del velocímetro]], de 6 mm.",
  "Ajusta el juego del pin del velocímetro. Es una arandela pequeña junto al buje.",
  "Ajusta el juego del pin.", ["Ruido del velocímetro."], [["perdida", "Se pierde al desarmar."]],
  "reutiliza", "Se reutiliza si no está gastada.", "media", "Revísala cuando saques el pin.", [], ["17", "19"])
F("19", "Buje del velocímetro", "El buje del [[15A|portabandas]] donde gira el [[17|pin]] y entra el cable del velocímetro.",
  "Guía el pin del velocímetro y recibe el cable. Es la boquilla de abajo del plato donde se enrosca el cable.",
  "Guía el pin y recibe el cable del velocímetro.", ["El cable se sale o el velocímetro marca a saltos."], [["desgaste", "Se ovala y el pin cabecea."]],
  "cambia", "Ovalado, va nuevo.", "media", "Revísalo cuando cambies el cable del velocímetro.", [], ["17", "20", "22"])
F("20", "Retén del velocímetro", "El retén pequeño del [[19|buje del velocímetro]].",
  "No deja salir la grasa ni entrar agua por el buje del velocímetro. Es un anillo de caucho pequeño.",
  "Sella el buje del velocímetro.", ["Agua dentro del buje: el velocímetro marca a saltos."], [["reseco", "Se endurece con el tiempo."]],
  "cambia", "Al sacarlo, va nuevo.", "media", "Cámbialo cuando desarmes el buje.", [], ["19"], [["ok", "Medida 4,8 × 14,5 × 4 mm: " + CAT + "."]])
F("21", "Eje de la rueda", "El eje de 12 mm que atraviesa la barra, el [[15A|plato]], el [[8|rin]] y el [[3|buje]].",
  "Sostiene la rueda en la barra y sobre él gira. Es la barra de acero que atraviesa el centro de la rueda.",
  "Sostiene la rueda en la barra.", ["La rueda juega o la tuerca no aprieta."], [["torcido", "Un golpe fuerte lo dobla."], ["oxido", "Sin grasa se pega dentro del buje."]],
  "cambia", "Torcido, va nuevo; no se endereza.", "basico", "Engrásalo cuando bajes la rueda.", ["Eje torcido → los [[4|rodamientos]] trabajan torcidos → se dañan."], ["1", "2", "3", "15A"],
  [["ok", "Eje de 12 × 221 mm: " + CAT + "."]])
F("22", "Tornillo del buje del velocímetro", "El tornillo M5 que asegura el [[19|buje del velocímetro]] al [[15A|plato]].",
  "Sujeta el buje del velocímetro en el plato. Es un tornillo pequeño junto a la boquilla del cable.",
  "Sujeta el buje del velocímetro.", ["El buje se sale con el cable."], [["flojo", "La vibración lo afloja."]],
  "reutiliza", "Se reutiliza si la rosca está sana.", "media", "Revísalo cuando cambies el cable del velocímetro.", [], ["19"],
  [["ap", "Que asegura el buje del velocímetro: por el plano de la fig. 28."]])
F("23", "Tuerca de la leva", "La tuerca M6 del [[28|tornillo]] que aprieta la [[25|leva]] sobre la [[29|leva interna]].",
  "Cierra la leva sobre las estrías de la leva interna. Es la tuerca pequeña de la leva del freno.",
  "Aprieta la leva sobre la leva interna.", ["La leva se corre y el freno se pone largo."], [["floja", "Floja, la leva patina en las estrías."]],
  "reutiliza", "Se reutiliza con su arandela de presión.", "media", "Revisa el apriete al ajustar el freno.", [], ["24", "28"])
F("24", "Arandela de presión de la leva", "La arandela de presión bajo la [[23|tuerca de la leva]].",
  "No deja que la tuerca de la leva se afloje con la vibración. Es la arandela partida bajo la tuerca.",
  "Evita que la tuerca se afloje.", ["La tuerca de la leva se afloja sola."], [["vencida", "Aplastada, ya no frena la tuerca."]],
  "cambia", "Aplastada, va nueva.", "media", "Revísala al soltar la leva.", [], ["23"])
F("25", "Leva del freno (SBT)", "El brazo de afuera del [[15A|plato]] donde llegan el cable del freno y el del SBT; gira la [[29|leva interna]].",
  "Recibe el tirón del cable y gira la leva interna para abrir las bandas. Es el brazo de metal del plato del freno, donde llega el cable.",
  "Gira la [[29|leva interna]] cuando tiran los cables.", ["Freno largo aunque ajustes la tuerca.", "La leva no vuelve sola."], [["marca", "Mal puesta en las estrías, queda corrida."], ["seca", "Sin grasa, se pega."]],
  "reutiliza", "Se reutiliza; si las estrías están comidas, va nueva.", "media", "Revisa el juego libre en cada mantenimiento.",
  ["Leva corrida en las estrías → la leva interna no abre del todo → el freno no agarra."], ["29", "28", "26", "15A"],
  [["ok", "Leva para freno SBT, distinta de la versión sin SBT: " + CAT + "."], ["ok", CABLE + "."]])
F("26", "Arandela de la leva interna", "La arandela de 14 mm entre la [[25|leva]] y el [[15A|plato]].",
  "Deja girar la leva sin rozar el plato. Es la arandela plana bajo la leva de afuera.",
  "Deja girar la leva sin rozar el plato.", ["La leva roza o chilla."], [["gastada", "Se gasta con el giro."]],
  "reutiliza", "Se reutiliza si está plana.", "media", "Revísala al soltar la leva.", [], ["25", "29"], [["ok", "Medida 14 × 22 × 1,6 mm: " + CAT + "."]])
F("27", "O-ring de la leva interna", "El o-ring que sella la [[29|leva interna]] en el [[15A|plato]].",
  "No deja entrar agua al freno por la leva. Es el anillo de caucho alrededor de la leva interna.",
  "Sella la leva interna en el plato.", ["La leva se pega por óxido."], [["reseco", "Se endurece y deja pasar agua."]],
  "cambia", "Al sacar la leva, va nuevo.", "media", "Cámbialo cuando saques la leva interna.", ["O-ring vencido → entra agua → la leva se oxida y no vuelve."], ["29"])
F("28", "Tornillo de la leva", "El tornillo M6 que cierra la [[25|leva]] sobre la [[29|leva interna]].",
  "Aprieta la leva sobre las estrías. Es el tornillo que atraviesa la leva del freno.",
  "Aprieta la leva sobre la leva interna.", ["La leva se corre."], [["flojo", "Flojo, la leva patina."]],
  "reutiliza", "Se reutiliza si la rosca está sana.", "media", "Revisa el apriete al ajustar el freno.", [], ["23", "25"], [["ok", "Medida M6 × 33: " + CAT + "."]])
F("29", "Leva interna", "La leva que va adentro del [[15A|plato]], entre las puntas de las [[11|bandas]]; afuera la gira la [[25|leva]].",
  "Abre las bandas contra el tambor al girar. Es el eje con una punta plana que va entre las bandas.",
  "Abre las [[11|bandas]] contra el tambor.", ["Freno duro o que no vuelve.", "Freno que no agarra con bandas nuevas."], [["gastada", "Su punta se gasta y abre menos."], ["seca", "Sin grasa se pega."]],
  "reutiliza", "Se reutiliza con grasa; gastada, va nueva.", "media", "Engrásala cuando cambies bandas.", ["Leva interna seca → las bandas no cierran → el freno queda pegado y se calienta."], ["11", "25", "27"])
for r in REFS: assert r in d["fichas"], r

# ---------------- «Cómo funciona» ----------------
def s(man, ang, ab, band, estado, calor=False, sbt=False, gast=False): return {"man": man, "ang": ang, "ab": ab, "band": band, "estado": estado, "calor": calor, "sbt": sbt, "gast": gast}
d["funciona"]["pasos"] = [
  {"t": "<b>1 · En reposo.</b> Los resortes tienen las [[11|bandas]] cerradas contra la [[29|leva interna]] y el pivote: la rueda gira libre dentro del tambor del [[8|rin]].", "s": s(0, 0, 0, "cerradas", "Rueda libre")},
  {"t": "<b>2 · Juego libre.</b> Los primeros 15 a 20 mm de la manigueta solo templan el cable: la [[25|leva]] casi no gira. Ese juego evita que el freno quede pegado.", "s": s(15, 2, 0, "cerradas", "Cable templado")},
  {"t": "<b>3 · Frenas.</b> El cable tira de la [[25|leva]], que gira la [[29|leva interna]]: su punta abre las [[11|bandas]] contra el tambor y el roce frena la rueda (y la calienta).", "s": s(70, 25, 1, "contra el tambor", "Frena", calor=True)},
  {"t": "<b>4 · Pisas el pedal.</b> Con el SBT, el pedal de atrás también tira de la [[25|leva]] delantera por su propio cable: frenan las dos ruedas aunque no toques la manigueta.", "s": s(0, 18, .8, "contra el tambor", "El pedal frena también la delantera", calor=True, sbt=True)},
  {"t": "<b>5 · Sueltas.</b> Los resortes cierran las [[11|bandas]] y devuelven la [[29|leva interna]]: la rueda queda libre otra vez.", "s": s(0, 0, 0, "cerradas", "Rueda libre otra vez")},
  {"t": "<b>6 · Bandas gastadas.</b> Con el forro delgado, la leva gira más para tocar el tambor y la manigueta llega más lejos: ajusta la tuerca «I»; si no alcanza, bandas nuevas.", "s": s(90, 40, 1, "gastadas: la leva gira más", "Ajusta la tuerca «I» o cambia bandas", gast=True)},
]

# ---------------- «Si falla» ----------------
d["cadenas"] = [
  {"t": "Bandas sin revisar", "p": [["11", "El forro se gasta hasta el metal de las bandas."], ["8", "El metal raya el tambor del rin."], ["29", "La leva interna gira de más para tocar el tambor."], ["25", "La manigueta llega al puño y el freno ya no agarra."]]},
  {"t": "Agua en el plato", "p": [["12", "El retén del plato se reseca y deja pasar agua."], ["11", "Las bandas mojadas resbalan: frenas menos."], ["29", "La leva interna se oxida y no vuelve sola."], ["15A", "El freno queda pegado y la rueda se calienta."]]},
  {"t": "Plato fuera del tope", "p": [["15A", "Al armar, la ranura del plato no queda en su tope de la barra."], ["25", "Al frenar, el plato gira y la leva tira del cable."], ["19", "El cable del velocímetro se tuerce en su buje."], ["17", "El pin se daña y el velocímetro deja de marcar."]]},
]

# ---------------- «Cuándo» ----------------
c0 = e["cuando"][0]; c0["que"] = "Bandas del freno delantero"; c0["cuando"] = "Revísalas cada <b>5.000 km</b> y cámbialas si están gastadas."
d["cuando"] = [c0,
  {"que": "Juego libre de la manigueta", "cuando": "Entre <b>15 y 20 mm</b>; ajústalo con la tuerca «I» de la rueda y revisa el tope del SBT (tuerca «S»).", "fuente": MAN + ", «Frenos», p. 45 " + S},
  {"que": "Presión de la llanta", "cuando": "<b>25 psi</b> en frío.", "fuente": MAN + ", especificaciones, p. 15 " + S},
  {"que": "Rodamientos de la rueda", "cuando": "Revisa el juego con la rueda en el aire en cada mantenimiento.", "fuente": "Práctica de taller <span class=\"esq-s-ap\">Aproximado</span>"}]

# ---------------- fuentes y pendientes ----------------
d["fuentes"] = {
  "seguro": ["Números, nombres, cantidades y códigos de las 27 referencias: " + CAT + "; versión con freno SBT (portabandas 15A y leva 25 K6111330).",
             "Juego libre de la manigueta 15-20 mm y ajuste de las tuercas «I» y «S»: " + MAN + ", p. 45; bandas cada 5.000 km: p. 36; llanta 2.75-17 a 25 psi: p. 15; freno combinado SBT: p. 2."],
  "aproximado": ["Vista desde el lado derecho, en caballera: el plato del freno queda detrás de la rueda; el arte parte de otra rueda trasera del piloto, adaptada a esta figura.",
                 "Lado del freno (izquierdo) por el catálogo, que llama «derecho» al buje 3 del otro lado.",
                 "Orden del desarme, fallas y síntomas: práctica de taller (el manual del propietario no trae el desmontaje).",
                 "Lugar de la arandela 10 y función del tornillo 22: por el plano de la fig. 28."],
  "lista": ["Catálogo de partes TVS Sport 100 ELS/KLS 2026 (Auteco), fig. 28.", "Manual del propietario TVS Sport 100 ELS (Auteco)."]}
d["pendientes"] = ["Torques del eje y de la leva: no están en el manual del propietario (manual de servicio).",
  "Espesor mínimo del forro de las bandas: sin dato.",
  "Confirmar en una moto el lado del freno y la función del tornillo 22 y la arandela 10.",
  "El tubo (7 en el plano) no tiene fila propia: viene con la llanta 6 «con neumático»."]


guardar(L, d); final(L)

# 1.ª revisión (4,0/4,5 sin graves): textos en datos/sport100-freno.hallazgos.json (los reaplica final); a mano lo que no es texto
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
P = {p["id"]: p for p in d["piezas"]}
P["28"]["p"].update(x=595, y=191); P["28"]["anc"] = [595, 191]
P["23"]["p"].update(x=604, y=196); P["23"]["anc"] = [604, 196]
P["24"]["p"].update(x=610, y=202); P["24"]["anc"] = [610, 202]
d["fichas"]["14"]["corto"] = "Deja girar el piñón sin rozar. Es una arandela delgada entre el retén del centro del plato y el engranaje del velocímetro."
d["fichas"]["8"]["certeza"].insert(1, ["ok", "Tambor delantero de 130 mm: " + MAN + ", p. 15."])
d["fichas"]["8"]["certezaDe"]["que"] = "ok"
d["pendientes"].append("Con la página a 1024 y 1280 px, al entrar a un grupo «Desarmar» queda fuera de la pantalla: es del motor (avisado, no se toca).")
guardar(L, d); final(L)

# 2.ª revisión (4,5/4,6 sin graves): textos en .hallazgos.json; el «porque» del eje cuadra con «reutiliza»
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
d["fichas"]["21"]["porque"] = "Se reutiliza engrasado; torcido, va nuevo: no se endereza."
guardar(L, d); final(L)
