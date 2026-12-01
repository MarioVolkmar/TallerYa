import sys, copy; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "sport100-rueda-trasera"; d = cargar(L); e = esq(L)
CAT = "catálogo de partes TVS Sport 100 ELS/KLS 2026 (Auteco), fig. 30 «Rueda trasera (versión aspas)» (págs. 53-54 del PDF)"
MAN = "manual del propietario TVS Sport 100 ELS (Auteco)"
S = '<span class="esq-s-ok">Seguro</span>'; AP = '<span class="esq-s-ap">Aproximado</span>'

# ---------- arte: rótulos y bandas con resortes ----------
AF = os.path.join(M, "datos", L + "-arte.js"); A = open(AF, encoding="utf8").read()
A = A.replace("Arte de la figura 26 de la Yamaha Crypton FI 115 (rueda trasera): dibujos propios de TallerYa, adaptados de otra rueda trasera del piloto.",
              "Arte de la figura 30 de la TVS Sport 100 (rueda trasera, versión aspas): dibujos propios de TallerYa, adaptados de la rueda trasera de la Crypton del piloto.")
A = A.replace("Basculante (fig. 19)", "Basculante").replace("Transmisión final de la Crypton FI 115 de lado", "Transmisión final de la TVS Sport 100 de lado")
A = A.replace("/* ---------- bandas (8): las dos zapatas con su forro ---------- */", "/* ---------- bandas (12): el juego de dos bandas con forro y sus dos resortes ---------- */")
A = A.replace("return `<g filter=\"url(#ntSombra)\">${z(-1)}${z(1)}</g>`;",
  "const res=(cx)=>`<path d=\"M${cx} ${y-7} l4 2 l-8 2 l8 2 l-8 2 l8 2 l-4 2\" fill=\"none\" stroke=\"#c9a33a\" stroke-width=\"1.6\"/>`;\n  return `<g filter=\"url(#ntSombra)\">${z(-1)}${z(1)}${res(x-31)}${res(x+31)}</g>`;")
A = A.replace("portabandas (7): el plato del freno, del lado derecho", "portabandas (9): el plato del freno, del lado derecho").replace("leva (11): brazo que gira el eje abrebandas cuando tiras de la varilla del freno", "leva (4): brazo que gira la leva interna cuando la varilla del pedal tira de su punta")
open(AF, "w", encoding="utf8").write(A)

d.update(moto="tvs-sport100", catalogo="tvs-sport100", figura=30, intervalos="tvs_sport_100", hermana="crypton-rueda-trasera")
REFS = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "17", "19", "20", "21", "23", "24", "25", "26", "27", "28", "29", "30", "31"]
d["refsFigura"] = REFS; d["kits"] = {}; d["ocultas"] = []
d["cabeza"].update(cinta="TallerYa · esquema piloto · fig. 30", titulo="Rueda trasera y corona · TVS Sport 100",
  aviso="Prototipo local. Dibujos propios de TallerYa; números de la fig. 30 del catálogo (versión aspas): rin de aleación, freno de tambor, porta sprocket, cauchos y corona de 39 dientes. La cadena y el piñón van en la fig. 11 y los tensores en el basculante; la llanta Everroll (ref. 32) es la otra marca de llanta del catálogo.")
d["visor"].update(titulo="Rueda trasera", sub="Fig. 30 · 28 números")
d["textos"].update(pestanasAria="Qué ver de la rueda trasera",
  laminaAria="Dibujo de la rueda trasera de la TVS Sport 100 desde el lado de la cadena: corona, porta sprocket, cauchos, eje y, detrás, el freno de tambor. Cada número abre la ficha de su pieza.",
  introFunciona="Cómo llega la fuerza del motor a la rueda, en cinco pasos. A la izquierda, piñón, cadena y corona; a la derecha, los cauchos del cubo y las marcas de los tensores.",
  introCadenas="En la rueda trasera una pieza mala gasta a las demás: así se encadenan las fallas.",
  introCuando="Lo que pide el manual de la TVS Sport 100 y lo que conviene revisar en el taller.")
d["pie"] = "TallerYa · piloto del esquema · rueda trasera TVS Sport 100 · 30-nov-2026 · solo local"
d["textoArmado"] = "La rueda trasera vista desde el lado de la cadena. El freno de tambor va del otro lado, detrás de la rueda. Toca un grupo para ver sus piezas."

# ---------- piezas ----------
FUERA = {"32a", "32b", "33", "34", "35", "36", "37", "38a", "39a", "40a", "41", "38b", "39b", "40b", "x9", "x10", "x12", "x18", "x22", "x24", "x26"}
P0 = {p["id"]: p for p in d["piezas"]}
tot = {}
for p in d["pasos"]:
    for i, (dx, dy) in p["m"].items(): t = tot.setdefault(i, [0, 0]); t[0] += dx; t[1] += dy
x4 = copy.deepcopy(P0["x4"]); x4.update(id="13b", n="13"); tot["13b"] = tot.get("x4", [0, 0])
d["piezas"] = [p for p in d["piezas"] if p["id"] not in FUERA and p["id"] != "x4"]
i = [p["id"] for p in d["piezas"]].index("14"); d["piezas"].insert(i, x4)
def C(id, comun, x, y, et=(0, -26), n=None, **p):
    return {"id": id, "n": n or id, "comun": comun, "p": dict(p, x=x, y=y), "anc": [x, y], "et": list(et), "vis": "exp", "oculto": True}
a10 = P0["10"]["anc"]; a11 = P0["11"]["anc"]; a28 = P0["28"]["anc"]
d["piezas"] += [C("5", "arandela", a10[0] + 4, a10[1] + 3, r=6, ri=3.5, e=1), C("6", "arandela", a11[0] + 3, a11[1] - 2, r=9, ri=5, e=2), C("7", "oring", a11[0] - 4, a11[1] + 3, r=7, g=2),
  C("29", "arandela", a28[0] - 6, a28[1] + 4, r=14, ri=9, e=3), C("30", "tuerca", a28[0] - 12, a28[1] + 8, r=14)]
tot.update({"5": [tot["10"][0] + 34, tot["10"][1] + 4], "6": [tot["11"][0] - 4, tot["11"][1] + 50], "7": [tot["11"][0] + 6, tot["11"][1] + 92],
            "29": [tot["28"][0] - 6, tot["28"][1] + 60], "30": [tot["28"][0] - 6, tot["28"][1] + 112]})
P = {p["id"]: p for p in d["piezas"]}
d["sujeta"] = {"1": ["2", "31"], "31": ["8", "28", "9", "13", "13b", "14"], "9": ["12"], "10": ["3", "5"], "3": ["4"], "4": ["6", "7", "11"],
  "30": ["29", "23"], "23": ["24", "20", "27", "28"], "26": ["25", "24"], "28": ["27"]}

# ---------- pasos (cada pieza a la posición final de la hermana, en su paso) ----------
def mv(ids): return {i: [round(tot.get(i, [0, 0])[0], 1), round(tot.get(i, [0, 0])[1], 1)] for i in ids}
def paso(t, ids): return {"t": t, "m": mv(ids)}
d["pasos"] = [
  {"t": "<b>Varilla.</b> Motor apagado, en neutro y en el gato central. Quita la tuerca de ajuste de la varilla del freno y pisa el pedal para sacar la varilla de la [[4|leva]].", "m": {}},
  paso("<b>Eje.</b> Quita la [[1|tuerca]] y la [[2|arandela]] del lado del freno y saca el [[31|eje]] por el lado de la cadena con su [[8|buje del eje]]. Saca la rueda hacia el freno: el cubo se separa de los [[21|cauchos]]. Al armar: el plato en su tope.",
       ["1", "2", "31", "8"]),
  paso("<b>Freno de tambor.</b> Saca el [[9|plato]]; limpia el polvo con trapo húmedo, sin soplarlo. Quita las [[12|bandas]]. Marca [[4|leva]] y [[11|leva interna]]; quita [[10|tuerca]], [[5|arandela]] y [[3|tornillo]]. Al armar: marcas alineadas y [[7|o-ring]] nuevo.",
       ["9", "12", "4", "11", "10", "5", "3", "6", "7"]),
  paso("<b>Porta sprocket.</b> Afloja los tensores (en el basculante) y saca la cadena de la [[24|corona]]. Quita la [[30|tuerca]] grande y su [[29|arandela]] y saca el [[23|porta sprocket]] con la corona, el [[28|buje corto]] y el [[20|buje largo]].",
       ["30", "29", "23", "24", "25", "26", "28", "20", "27"]),
  paso("<b>Corona y rodamiento.</b> Endereza las [[25|arandelas]] y quita en cruz las [[26|tuercas]]: sale la corona. Bota el [[27|rodamiento]] con botador. Revisa el [[15|retenedor]] y los [[21|cauchos]]. Al armar: rodamiento nuevo y tuercas en cruz.",
       ["15", "21"]),
  paso("<b>Rodamientos.</b> Saca uno de los [[13|rodamientos]] con extractor, el [[14|separador]] y el otro. Cambiar la [[17|llanta]] es trabajo de desmontadora. Al armar: rodamientos nuevos, empujados por la pista de afuera.",
       ["13", "14", "13b", "17", "19"]),
]
# la corona, las arandelas y las tuercas salen juntas con el porta sprocket en el paso 3 y se separan en el 4
base = {i: [tot["23"][0], tot["23"][1]] for i in ("24", "25", "26", "27")}
d["pasos"][3]["m"].update({i: base[i] for i in base})
d["pasos"][4]["m"].update({i: [round(tot[i][0] - base[i][0], 1), round(tot[i][1] - base[i][1], 1)] for i in base})
d["v2"]["grupos"] = [
  {"id": "eje", "nombre": "Eje, tuerca y buje", "corto": "Eje", "piezas": ["31", "8"], "torn": [{"nombre": "Tuerca y arandela del eje", "corto": "Tuerca", "ids": ["1", "2"], "cant": 2}], "pasos": [0, 1], "marca": [430, 330]},
  {"id": "arrastre", "nombre": "Porta sprocket, corona y cauchos", "corto": "Corona", "piezas": ["23", "24", "21", "15", "20", "28", "27"],
   "torn": [{"nombre": "Tuercas y arandelas de la corona", "corto": "Tuercas", "ids": ["26", "25"], "cant": 6}, {"nombre": "Tuerca grande y arandela del porta sprocket", "corto": "Tuerca", "ids": ["30", "29"], "cant": 2}], "pasos": [3, 4], "marca": [330, 170]},
  {"id": "freno", "nombre": "Freno de tambor", "corto": "Freno", "piezas": ["9", "12", "4", "11", "6", "7"], "torn": [{"nombre": "Tornillo, arandela y tuerca de la leva", "corto": "Tornillo", "ids": ["3", "5", "10"], "cant": 3}], "pasos": [2], "marca": [690, 150]},
  {"id": "rueda", "nombre": "Rin, llanta y rodamientos", "corto": "Rueda", "piezas": ["19", "17", "13", "13b", "14"], "torn": [], "pasos": [5], "marca": [680, 380]},
]
d["v2"].pop("deriva", None); d["v2"]["con3d"] = []
d["contexto"] = [{"arte": "arteTijera", "alPrincipio": True}]
d["ordenChips"] = ["19", "17", "24", "23", "21", "9", "12", "4", "11", "31", "1", "8", "13", "14", "15", "20", "27", "28", "2", "3", "5", "6", "7", "10", "25", "26", "29", "30"]

# ---------- fichas ----------
d["fichas"] = {}; d["nombres"] = {}
def F(ref, nombre, que, corto, sirve, sint, fallas, dec, porque, dif, cuando, arr, con, cert=(), cdef=None):
    ef = e["fichas"].get(ref, {})
    d["fichas"][ref] = {"nombre": nombre, "cat": ef.get("cat", ""), "codigo": ef.get("codigo", ""), "que": que, "corto": corto, "sirve": sirve,
      "sintomas": sint, "fallas": fallas, "decision": dec, "porque": porque, "dif": dif, "cuando": cuando, "arrastra": arr, "conecta": con,
      "certeza": [["ok", "Nombre, cantidad y código: " + CAT + "."]] + list(cert) + [["ap", "Función, fallas y decisión: práctica de taller."]], "certezaDe": cdef or {}}
    d["nombres"][ref] = nombre
PED = "juego libre del pedal 15-20 mm con la tuerca de la varilla e indicador de desgaste dentro de su rango: " + MAN + ", p. 46"
F("1", "Tuerca del eje", "La tuerca que cierra el [[31|eje]] del lado del freno, contra su [[2|arandela]].",
  "Aprieta el eje y deja la rueda firme en el basculante. Es la tuerca grande del lado del freno, en el centro de la rueda.",
  "Aprieta el eje y deja la rueda firme.", ["La rueda se siente suelta o la cadena se destiempla sola."], [["floja", "Sin el torque, el eje se corre y la cadena se afloja."]],
  "reutiliza", "Se reutiliza si la rosca está sana.", "basico", "Apriétala cada vez que ajustes la cadena; torque: manual de servicio.",
  ["Tuerca floja → el [[31|eje]] se corre → la cadena se destiempla y salta."], ["2", "31"], [["ok", "Tuerca M12: " + CAT + "."]])
F("2", "Arandela del eje", "La arandela plana bajo la [[1|tuerca del eje]].", "Reparte el apriete de la tuerca del eje. Es la arandela gruesa bajo la tuerca del lado del freno.",
  "Reparte el apriete de la tuerca.", ["Marcas en el basculante."], [["deformada", "Apretada de más se dobla."]], "reutiliza", "Se reutiliza si está plana.", "basico",
  "Mírala cada vez que saques el eje.", [], ["1", "31"], [["ok", "Medida 12,5 × 30 × 3,2 mm: " + CAT + "."]])
F("3", "Tornillo de la leva", "El tornillo M6 que cierra la [[4|leva]] sobre la [[11|leva interna]].", "Aprieta la leva sobre las estrías. Es el tornillo que atraviesa la leva del freno.",
  "Aprieta la leva sobre la leva interna.", ["La leva se corre y el pedal se pone largo."], [["flojo", "Flojo, la leva patina."]], "reutiliza", "Se reutiliza si la rosca está sana.", "media",
  "Revisa el apriete al ajustar el freno.", [], ["4", "10"], [["ok", "Medida M6 × 33: " + CAT + "."]])
F("4", "Leva del freno", "El brazo de afuera del [[9|plato]] donde llega la varilla del pedal; gira la [[11|leva interna]].",
  "Recibe el empuje de la varilla del pedal y gira la leva interna para abrir las bandas. Es el brazo de metal del plato, donde llega la varilla.",
  "Gira la [[11|leva interna]] cuando pisas el pedal.", ["Pedal largo aunque ajustes la tuerca.", "La leva no vuelve sola."], [["marca", "Mal puesta en las estrías, queda corrida."], ["seca", "Sin grasa, se pega."]],
  "reutiliza", "Se reutiliza; con las estrías comidas, va nueva.", "media", "Revisa el juego libre del pedal en cada mantenimiento.",
  ["Leva corrida → la leva interna no abre del todo → el freno no agarra."], ["11", "3", "6", "9"], [["ok", PED + "."]])
F("5", "Arandela de la tuerca de la leva", "La arandela de 6,5 mm bajo la [[10|tuerca de la leva]].", "Reparte el apriete de la tuerca de la leva. Es una arandela pequeña bajo la tuerca.",
  "Reparte el apriete de la tuerca.", ["La tuerca se afloja."], [["perdida", "Se pierde al desarmar."]], "reutiliza", "Se reutiliza si está plana.", "media", "Revísala al soltar la leva.", [], ["10", "3"],
  [["ok", "Medida 6,5 × 13 × 1 mm: " + CAT + "."]])
F("6", "Arandela de la leva interna", "La arandela de 14,5 mm entre la [[4|leva]] y el [[9|plato]].", "Deja girar la leva sin rozar el plato. Es la arandela plana bajo la leva de afuera.",
  "Deja girar la leva sin rozar.", ["La leva roza o chilla."], [["gastada", "Se gasta con el giro."]], "reutiliza", "Se reutiliza si está plana.", "media", "Revísala al soltar la leva.", [], ["4", "11"],
  [["ok", "Medida 14,5 × 22 × 1,6 mm: " + CAT + "."]])
F("7", "O-ring de la leva interna", "El o-ring que sella la [[11|leva interna]] en el [[9|plato]].", "No deja entrar agua al freno por la leva. Es el anillo de caucho alrededor de la leva interna.",
  "Sella la leva interna.", ["La leva se pega por óxido."], [["reseco", "Se endurece y deja pasar agua."]], "cambia", "Al sacar la leva, va nuevo.", "media", "Cámbialo cuando saques la leva interna.",
  ["O-ring vencido → entra agua → la leva se oxida y no vuelve."], ["11"])
F("8", "Buje del eje (lado de la cadena)", "El buje que va en el [[31|eje]] del lado de la cadena, entre el basculante y la rueda.",
  "Mantiene la rueda centrada en el basculante. Es el tubo corto que entra con el eje del lado de la cadena.",
  "Mantiene la rueda centrada.", ["La rueda queda corrida y la cadena entra torcida."], [["olvidado", "Sin él, la rueda queda descentrada."]], "reutiliza", "Se reutiliza si no está rayado.", "basico",
  "Revísalo cuando saques el eje.", ["Sin el buje → la rueda se corre → la cadena entra torcida a la corona."], ["31", "13"], [["ap", "Lado por el plano de la fig. 30."]])
F("9", "Portabandas (plato del freno)", "El plato del freno trasero, del lado derecho; lleva las [[12|bandas]] y las levas.",
  "Sostiene las bandas y las levas del freno y no deja que giren con la rueda. Es la tapa redonda del lado derecho del centro de la rueda.",
  "Sostiene el freno; encaja en su tope del basculante para no girar.", ["Ruido metálico al frenar.", "El plato gira y la varilla se tuerce."], [["tope", "Fuera de su tope, gira al frenar."], ["polvo", "El polvo del forro se acumula adentro."]],
  "reutiliza", "Se reutiliza; si está rajado, va nuevo.", "media", "Límpialo cada vez que cambies bandas.", ["Plato fuera del tope → gira al frenar → dobla la varilla del pedal."], ["12", "4", "11"],
  [["ap", "Tope en el basculante: práctica de taller (el plano no muestra barra)."]])
F("10", "Tuerca de la leva", "La tuerca M6 del [[3|tornillo]] que aprieta la [[4|leva]].", "Cierra la leva sobre las estrías de la leva interna. Es la tuerca pequeña de la leva del freno.",
  "Aprieta la leva.", ["La leva se corre."], [["floja", "Floja, la leva patina."]], "reutiliza", "Se reutiliza si la rosca está sana.", "media", "Revisa el apriete al ajustar el freno.", [], ["3", "5"])
F("11", "Leva interna", "La leva que va adentro del [[9|plato]], entre las puntas de las [[12|bandas]]; afuera la gira la [[4|leva]].",
  "Abre las bandas contra el tambor al girar. Es el eje con una punta plana que va entre las bandas.",
  "Abre las [[12|bandas]] contra el tambor.", ["Freno duro o que no vuelve.", "Freno que no agarra con bandas nuevas."], [["gastada", "Su punta se gasta y abre menos."], ["seca", "Sin grasa se pega."]],
  "reutiliza", "Se reutiliza con grasa; gastada, va nueva.", "media", "Engrásala cuando cambies bandas.", ["Leva interna seca → las bandas no cierran → el freno queda pegado y se calienta."], ["12", "4", "7"])
F("12", "Bandas del freno", "El juego de dos bandas con forro y sus dos resortes, montado en el [[9|portabandas]].",
  "Rozan el tambor y frenan la rueda cuando pisas el pedal. Son las dos piezas curvas con forro, dentro del centro de la rueda.",
  "Rozan el tambor del [[19|rin]] y frenan la rueda.", ["El freno trasero no agarra o el pedal baja mucho.", "Chirrido o rayado metálico."], [["desgaste", "El forro se gasta con el uso."], ["grasa", "Con grasa o mojadas, resbalan."]],
  "cambia", "Se cambian en juego cuando el indicador de desgaste sale de su rango.", "media", "Revísalas cada 5.000 km: al frenar, el indicador debe quedar dentro de su rango.",
  ["Bandas gastadas → la [[11|leva interna]] gira de más → el freno pierde fuerza."], ["9", "11", "19"],
  [["ok", "Revisión cada 5.000 km y cambio a los 10.000, 20.000 y 30.000 km si hace falta: " + MAN + ", cronograma (p. 36)."], ["ok", PED + "."]], {"porque": "ok", "cuando": "ok"})
F("13", "Rodamientos de la rueda", "Los dos rodamientos del centro del [[19|rin]], uno a cada lado del [[14|buje separador]].",
  "Dejan que la rueda gire suave sobre el eje. Son dos balineras, una a cada lado del centro del rin.",
  "Dejan girar la rueda sobre el [[31|eje]].", ["Zumbido que sube con la velocidad.", "La rueda juega de lado."], [["desgaste", "Agua y barro secan la grasa."]],
  "cambia", "No se reparan: si suenan o juegan, van nuevos, los dos.", "taller", "Revisa el juego de la rueda en cada mantenimiento.",
  ["Rodamiento gastado → la rueda juega → la cadena trabaja torcida."], ["14", "19", "31"], [["ok", "Medida 12 × 37 × 12 mm, dos piezas: " + CAT + "."]])
F("14", "Buje separador", "El tubo dentro del centro del [[19|rin]], entre los dos [[13|rodamientos]].", "Mantiene la distancia entre los rodamientos. Va escondido dentro del centro de la rueda.",
  "Aguanta el apriete del eje entre los rodamientos.", ["Rodamientos nuevos que suenan pronto."], [["olvidado", "Sin él, el apriete carga los rodamientos."]], "reutiliza", "Se reutiliza si no está doblado.", "taller",
  "Revísalo cuando cambies rodamientos.", ["Sin el buje → la tuerca aprieta los rodamientos → se dañan en pocos km."], ["13", "31"])
F("15", "Retenedor del cubo", "El anillo que va en el cubo del [[19|rin]], junto a los [[21|cauchos]], del lado de la corona.",
  "Sella el cubo donde entra el porta sprocket. Es el anillo delgado del cubo, junto a los cauchos.",
  "Sella el cubo del lado de la corona.", ["Agua o barro dentro del cubo."], [["reseco", "Se endurece y deja pasar agua."]], "cambia", "Si está duro o roto, va nuevo.", "media",
  "Revísalo cuando cambies los cauchos.", [], ["21", "23"], [["ap", "Que va junto a los cauchos: por el plano de la fig. 30."]])
F("17", "Llanta trasera", "La llanta 3.00-17 con su neumático (el tubo), montada en el [[19|rin]].",
  "Agarra el piso y lleva la fuerza al suelo. Es la llanta de la rueda de atrás, con el neumático por dentro.",
  "Agarra el piso y lleva la fuerza al suelo.", ["La moto patina al frenar.", "Se desinfla seguido."], [["presion", "Baja de aire se gasta y se calienta."], ["pinchazo", "Un clavo pincha el neumático."]],
  "cambia", "Con el labrado en el indicador o con cortes, va nueva; el neumático se parcha o se cambia.", "taller", "Calibra a 28 psi solo o 32 psi con acompañante, en frío.",
  ["Llanta baja → un hueco aprieta el neumático contra el rin → se pincha."], ["19"], [["ok", "Medida 3.00-17 50P 6PR y presión de 28 / 32 psi: " + MAN + ", p. 15."]], {"cuando": "ok"})
F("19", "Rin trasero", "El rin de aleación de 1.60 × 17 con aspas; por dentro está el tambor del freno de 110 mm y del otro lado el cubo de los [[21|cauchos]].",
  "Sostiene la llanta, lleva el tambor del freno y el cubo de los cauchos. Es la rueda de aluminio con aspas.",
  "Sostiene la llanta y lleva el tambor y el cubo.", ["Vibración que no se quita.", "Freno que pulsa: tambor ovalado."], [["golpe", "Un hueco fuerte dobla la pestaña."], ["tambor", "Bandas hasta el metal rayan el tambor."]],
  "cambia", "Un rin doblado o rajado no se endereza: va nuevo.", "taller", "Míralo cuando bajes la rueda.", ["Tambor rayado → las bandas nuevas se gastan rápido → el freno pierde fuerza."], ["13", "17", "12", "21"],
  [["ok", "Rin de aleación 1.60 × 17: " + CAT + "; tambor trasero de 110 mm: " + MAN + ", p. 15."]], {"que": "ok"})
F("20", "Buje largo del porta sprocket", "El buje que atraviesa el [[27|rodamiento]] del [[23|porta sprocket]]; por dentro pasa el [[31|eje]].",
  "Guía el porta sprocket sobre el eje. Es el tubo largo que pasa por el centro del porta sprocket.",
  "Guía el porta sprocket sobre el eje.", ["La corona cabecea."], [["desgaste", "Rayado, el rodamiento gira flojo."]], "reutiliza", "Se reutiliza si no está rayado.", "taller",
  "Revísalo cuando cambies el rodamiento del porta sprocket.", [], ["23", "27", "31"], [["ap", "Lugar y función: por el plano de la fig. 30."]])
F("21", "Cauchos del cubo", "Los tacos de caucho del cubo del [[19|rin]] donde entran las uñas del [[23|porta sprocket]].",
  "Suavizan los tirones de la cadena para que no golpeen la transmisión. Son los tacos de caucho dentro del cubo, del lado de la corona.",
  "Suavizan los tirones entre la corona y la rueda.", ["«Tac» al soltar y acelerar.", "La corona se mueve sin que gire la rueda."], [["gastados", "Se aplastan y se parten con los tirones."]],
  "cambia", "Gastados o partidos, van nuevos todos.", "media", "Revísalos cada 5.000 km y cámbialos cada 10.000 km.",
  ["Cauchos gastados → la corona golpea en cada tirón → la cadena da latigazos y se estira."], ["23", "19", "15"],
  [["ok", "Cauchos del sprocket: revisar y cambiar cada 10.000 km: " + MAN + ", cronograma (p. 37)."]], {"cuando": "ok"})
F("23", "Porta sprocket", "La pieza que lleva la [[24|corona]] y entra en el cubo sobre los [[21|cauchos]]; gira en su [[27|rodamiento]].",
  "Pasa la fuerza de la corona a la rueda a través de los cauchos. Es la pieza redonda donde va atornillada la corona.",
  "Lleva la corona y pasa la fuerza a la rueda.", ["La corona cabecea.", "Ruido del lado de la cadena."], [["rodamiento", "Su rodamiento seco hace juego."]],
  "reutiliza", "Se reutiliza; si está rajado o con las uñas gastadas, va nuevo.", "taller", "Revísalo cuando cambies la corona.", [], ["24", "21", "27", "20"])
F("24", "Corona (sprocket)", "La corona de 39 dientes atornillada al [[23|porta sprocket]].",
  "Recibe la cadena y hace girar la rueda. Es el engranaje grande del lado de la cadena.",
  "Recibe la cadena y hace girar la rueda.", ["La cadena salta o hace ruido.", "Dientes afilados como aletas de tiburón."], [["desgaste", "Con la cadena estirada, los dientes se afilan."]],
  "cambia", "Se cambia junto con la cadena y el piñón: es el kit de arrastre.", "taller", "Mírala cada vez que ajustes la cadena.",
  ["Corona gastada → la cadena nueva se estira rápido → salta."], ["23", "25", "26"], [["ok", "Corona de 39 dientes y paso 428: " + CAT + "."], ["ok", "Kit de arrastre = piñón, cadena y sprocket: " + MAN + ", p. 66."]], {"porque": "ok"})
F("25", "Arandelas de seguro de la corona", "Las dos platinas de seguro que se doblan contra las [[26|tuercas]] de la [[24|corona]].",
  "No dejan que las tuercas de la corona se aflojen. Son dos platinas que se doblan sobre las tuercas.",
  "Traban las tuercas de la corona.", ["Tuercas de la corona flojas."], [["fatiga", "Dobladas varias veces, se parten."]], "cambia", "Van nuevas cada vez que sueltes la corona.", "taller",
  "Cámbialas al cambiar la corona.", ["Sin seguro → las tuercas se aflojan → la corona cabecea y daña la cadena."], ["26", "24"], [["ok", "Dos piezas: " + CAT + "."]])
F("26", "Tuercas de la corona", "Las cuatro tuercas M8 que sujetan la [[24|corona]] al [[23|porta sprocket]].",
  "Sujetan la corona. Son las cuatro tuercas alrededor del centro de la corona.", "Sujetan la corona.", ["La corona cabecea."], [["floja", "Sin su seguro, se aflojan."]],
  "reutiliza", "Se reutilizan si la rosca está sana; se aprietan en cruz.", "taller", "Revísalas al ajustar la cadena; torque: manual de servicio.", [], ["25", "24"], [["ok", "Cuatro tuercas M8: " + CAT + "."]])
F("27", "Rodamiento del porta sprocket", "El rodamiento del centro del [[23|porta sprocket]], sobre el [[20|buje largo]].",
  "Deja girar el porta sprocket suave. Es la balinera grande del centro del porta sprocket.", "Deja girar el porta sprocket.", ["Zumbido del lado de la cadena.", "La corona juega de lado."],
  [["desgaste", "Agua y barro secan la grasa."]], "cambia", "Si suena o juega, va nuevo.", "taller", "Revisa el juego de la corona al cambiar la cadena.",
  ["Rodamiento gastado → la corona cabecea → la cadena se gasta de lado."], ["23", "20", "28"], [["ok", "Medida 20 × 42 × 12 mm: " + CAT + "."]])
F("28", "Buje del porta sprocket", "El buje corto del lado de la cadena, entre el [[27|rodamiento]] y la [[29|arandela]] de la tuerca grande.",
  "Separa el rodamiento del porta sprocket del basculante. Es un tubo corto del lado de la cadena.", "Separa el rodamiento del basculante.", ["La corona roza el basculante."], [["olvidado", "Sin él, el porta sprocket queda corrido."]],
  "reutiliza", "Se reutiliza si no está rayado.", "taller", "Revísalo cuando saques el porta sprocket.", [], ["27", "29"], [["ap", "Lugar por el plano de la fig. 30."]])
F("29", "Arandela de la tuerca grande", "La arandela de 18,5 mm bajo la [[30|tuerca grande]] del lado de la cadena.", "Reparte el apriete de la tuerca grande. Es la arandela gruesa del lado de la cadena.",
  "Reparte el apriete de la tuerca grande.", ["Marcas en el basculante."], [["deformada", "Apretada de más se dobla."]], "reutiliza", "Se reutiliza si está plana.", "taller", "Mírala al soltar la tuerca grande.", [], ["30", "28"],
  [["ok", "Medida 18,5 × 32 × 3,2 mm: " + CAT + "."]])
F("30", "Tuerca grande del porta sprocket", "La tuerca M18 del lado de la cadena que cierra el [[20|buje largo]] y el [[23|porta sprocket]].",
  "Sujeta el porta sprocket en su sitio del lado de la cadena. Es la tuerca grande del lado de la corona.",
  "Sujeta el porta sprocket.", ["La corona cabecea o se corre."], [["floja", "Floja, el porta sprocket juega."]], "reutiliza", "Se reutiliza si la rosca está sana; torque: manual de servicio.", "taller",
  "Revísala cuando ajustes la cadena.", [], ["29", "20"], [["ok", "Tuerca M18: " + CAT + "."], ["ap", "Qué sujeta: por el plano de la fig. 30."]])
F("31", "Eje de la rueda", "El eje que atraviesa el basculante, el [[20|buje largo]], el [[19|rin]] y el [[9|plato]].",
  "Sostiene la rueda en el basculante y sobre él gira. Es la barra de acero que atraviesa el centro de la rueda.",
  "Sostiene la rueda en el basculante.", ["La rueda juega o la tuerca no aprieta."], [["torcido", "Un golpe lo dobla."], ["oxido", "Sin grasa se pega."]],
  "reutiliza", "Se reutiliza engrasado; torcido, va nuevo: no se endereza.", "basico", "Engrásalo cuando bajes la rueda.", ["Eje torcido → los [[13|rodamientos]] trabajan torcidos → se dañan."], ["1", "8", "20", "9"])
for r in REFS: assert r in d["fichas"], r

# ---------- «Cómo funciona» (mismo dibujo de la hermana; datos de la Sport 100) ----------
fp = d["funciona"]["pasos"]
fp[0]["t"] = "<b>1 · Motor en neutro.</b> El piñón del motor está quieto aunque el motor esté prendido: la cadena y la rueda no se mueven. La cadena cuelga un poco por abajo: ese es su juego."
fp[1]["t"] = "<b>2 · Arrancas en primera.</b> El piñón del motor jala la cadena por el tramo de arriba, que se tensa; la [[24|corona]] de 39 dientes gira más despacio y con más fuerza. Los [[21|cauchos]] se aprietan y suavizan el tirón."
fp[2]["t"] = "<b>3 · Andando con buen juego.</b> Con 20–30 mm de juego y las marcas de los dos tensores iguales, la cadena entra derecha en la corona y se gasta poco."
fp[3]["t"] = "<b>4 · Cadena floja y cauchos gastados.</b> Al soltar y acelerar, la cadena da latigazos; con los [[21|cauchos]] gastados se siente un «tac». Si sigue así, la cadena salta de la corona."
fp[4]["t"] = "<b>5 · Ajustas con los tensores.</b> Moto apagada, en neutro: aflojas la tuerca del eje y giras igual los dos tensores hasta 20–30 mm de juego y marcas iguales. Aprietas el eje y reajustas el pedal del freno (15–20 mm)."

# ---------- «Si falla» ----------
d["cadenas"] = [
  {"t": "Cadena sin lubricar", "p": [["24", "La cadena seca se estira y su juego pasa de 30 mm; la corona se gasta con ella."], ["21", "Los tirones de la cadena floja aplastan los cauchos."], ["23", "El porta sprocket golpea en cada tirón y su rodamiento se gasta."], ["24", "Con los dientes afilados, la cadena salta de la corona."]]},
  {"t": "Bandas sin revisar", "p": [["12", "El forro se gasta hasta el metal de las bandas."], ["19", "El metal raya el tambor del rin."], ["11", "Con el forro gastado y el tambor rayado, la leva interna gira de más."], ["4", "El pedal baja hasta el fondo y el freno ya no agarra."]]},
  {"t": "Rueda corrida", "p": [["8", "Al armar se olvida el buje del eje o se aprietan disparejos los tensores."], ["31", "El eje queda torcido respecto a la cadena."], ["24", "La cadena entra de lado en la corona y gasta los dientes de un costado."], ["27", "El rodamiento del porta sprocket trabaja cargado y se daña."]]},
]

# ---------- «Cuándo» ----------
cu = {c.get("tarea"): c for c in e["cuando"]}
c1 = cu["bandas-tras"]; c1["que"] = "Bandas del freno trasero"; c1["cuando"] = "Revísalas cada <b>5.000 km</b>; el cronograma pide cambiarlas cada <b>10.000 km</b> si hace falta."
c2 = cu["cadena-lubricar"]; c2["que"] = "Limpiar y lubricar la cadena"
d["cuando"] = [c1, c2,
  {"que": "Holgura de la cadena", "cuando": "Entre <b>20 y 30 mm</b>, moviéndola con el dedo; si pasa, ajústala o llévala al taller.", "fuente": MAN + ", «Cadena», p. 49 " + S},
  {"que": "Juego libre del pedal del freno", "cuando": "Entre <b>15 y 20 mm</b>; ajústalo con la tuerca de la varilla en la rueda.", "fuente": MAN + ", «Freno trasero», p. 46 " + S},
  {"que": "Cauchos del cubo", "cuando": "Revísalos cada <b>5.000 km</b> y cámbialos cada <b>10.000 km</b>.", "fuente": MAN + ", cronograma, p. 37 " + S},
  {"que": "Presión de la llanta", "cuando": "<b>28 psi</b> solo o <b>32 psi</b> con acompañante, en frío.", "fuente": MAN + ", especificaciones, p. 15 " + S}]

d["fuentes"] = {
  "seguro": ["Números, nombres, cantidades y códigos de las 28 referencias: " + CAT + "; corona de 39 dientes (paso 428), rodamientos 12 × 37 × 12 y 20 × 42 × 12, llanta 3.00-17 y rin 1.60 × 17.",
             "Juego libre del pedal 15-20 mm e indicador de desgaste (p. 46), holgura de la cadena 20-30 mm (p. 49), bandas y cauchos del sprocket (cronograma, pp. 36-37), llanta, presiones y tambor de 110 mm (p. 15), kit de arrastre (p. 66): " + MAN + "."],
  "aproximado": ["Vista desde el lado izquierdo (el de la cadena), en caballera: el freno queda detrás de la rueda; el arte parte de otra rueda trasera del piloto, adaptada a esta figura.",
                 "Orden del desarme, fallas y síntomas: práctica de taller (el manual del propietario no trae el desmontaje).",
                 "Lugar y función de los bujes 8, 20 y 28, del retenedor 15 y de la tuerca grande 30: por el plano de la fig. 30."],
  "lista": ["Catálogo de partes TVS Sport 100 ELS/KLS 2026 (Auteco), fig. 30.", "Manual del propietario TVS Sport 100 ELS (Auteco)."]}
d["pendientes"] = ["Torques del eje, de la tuerca grande 30 y de las tuercas de la corona: no están en el manual del propietario (manual de servicio).",
  "Confirmar en una moto el orden del lado de la cadena (bujes 8, 20 y 28 y tuerca grande 30) y por qué lado sale el eje.",
  "16, 18 y 22 del plano (¿tubo, espárragos?) no tienen fila en el catálogo; el tubo viene con la llanta 17.",
  "Con la página a 1024 y 1280 px, al entrar a un grupo «Desarmar» queda fuera de la pantalla: es del motor (avisado, no se toca)."]
d = reemplazar(d, [("Piezas de la rueda trasera", "Piezas de la rueda trasera")])
guardar(L, d); final(L)

# 1.ª revisión (3,5/3,5): textos en datos/sport100-rueda-trasera.hallazgos.json (los reaplica final); a mano, cadenas «arrastra» vacías
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
d["fichas"]["30"]["arrastra"] = ["Tuerca floja → el [[23|porta sprocket]] juega → la [[24|corona]] cabecea y gasta la cadena."]
d["fichas"]["23"]["arrastra"] = ["Porta sprocket con juego → la [[24|corona]] cabecea → la cadena se gasta de lado y salta."]
d["fichas"]["20"]["arrastra"] = ["Buje rayado → el [[27|rodamiento]] gira flojo → la [[24|corona]] cabecea."]
d["fichas"]["26"]["arrastra"] = ["Tuercas flojas → la [[24|corona]] golpea en cada tirón → se rompen los espárragos del porta sprocket."]
d["fichas"]["15"]["arrastra"] = ["Anillo del cubo vencido → entra agua → los [[21|cauchos]] y el [[27|rodamiento]] se dañan antes."]
guardar(L, d); final(L)

# 2.ª revisión (3,5/4,5): el ajuste de la cadena cierra con las dos tuercas apretadas (a mano por largo)
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
d["funciona"]["pasos"][4]["t"] = "<b>5 · Ajustas con los tensores.</b> Moto apagada, en neutro: aflojas la tuerca del eje y la grande del porta sprocket y giras igual los dos tensores hasta 20–30 mm de juego y marcas iguales. Aprietas las dos tuercas y reajustas el pedal (15–20 mm)."
guardar(L, d); final(L)
