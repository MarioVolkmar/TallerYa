"""Arma motor/datos/crypton-valvulas.json (Crypton FI 115, fig. 3: válvulas y balancines).
Parte de datos/crypton-valvulas.remap.json (remapeo desde nmax-fig3, solo estructura) y del .esqueleto.json (catálogo).
Nunca de su propia salida. Arte: datos/crypton-valvulas-arte.js (adaptado del de nmax-fig3, sin VVA)."""
import json, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent
M = R.parent / "piloto-esquema" / "motor"
L = "crypton-valvulas"
PY = sys.executable
d = json.loads((M / "datos" / f"{L}.remap.json").read_text(encoding="utf-8"))
e = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
T_BAL = "manual de taller Crypton FI 115, «Árbol de levas» (balancines y ejes, p. 4-18 y 4-19)"
T_VAL = "manual de taller Crypton FI 115, «Válvulas y muelles de válvulas» (p. 4-20 a 4-27)"
CAT_P = "catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 3"

pz = {p["id"]: p for p in d["piezas"] if not p["id"].startswith("x")}
for i in ("10", "9"):
    pz[i]["p"]["copias"] = [[0, 0], [360, 0]]
pz["8"]["arte"] = "arteBalancines"
pz["8"]["et"] = [0, -46]
pz["11"] = {"id": "11", "n": "11", "comun": "buje", "p": {"r": 9, "ri": 5, "largo": 8, "x": 290, "y": 128, "copias": [[0, 0], [220, 0]]},
            "anc": [290, 128], "et": [-20, -34], "vis": "exp", "oculto": True}
d["ocultas"] = []
orden = ["1", "2", "3", "7", "4", "6", "5", "8", "10", "9", "12", "11"]
d["piezas"] = [pz[i] for i in orden]
for k in ("moto", "catalogo", "intervalos", "figura", "refsFigura"):
    d[k] = e[k]
NOM = {"1": "Válvula de admisión", "2": "Válvula de escape", "3": "Retén de válvula", "4": "Resorte de válvula",
       "5": "Seguros de válvula", "6": "Platillo del resorte", "7": "Asiento del resorte", "8": "Balancines",
       "9": "Tuerca del tornillo de ajuste", "10": "Tornillo de ajuste", "11": "Collares del balancín", "12": "Ejes de los balancines"}
d["nombres"] = dict(NOM)
d["ordenChips"] = ["12", "11", "8", "10", "9", "5", "6", "4", "3", "7", "1", "2"]
d["pasos"] = [
    {"m": {"12": [150, -129], "11": [-146, -122]},
     "t": "<b>Ejes (taller).</b> Con la culata fuera (fig. 1), en el banco: quita la placa del árbol (fig. 4) y saca los [[12|ejes]] con un perno enroscado en su punta, con sus [[11|collares]]. Al armar: ejes metidos del todo en la culata."},
    {"m": {"8": [0, -80], "10": [0, -150], "9": [0, -118]},
     "t": "<b>Balancines (taller).</b> Saca los dos [[8|balancines]] y márcalos: el de admisión y el de escape vuelven a su sitio. Después sale el árbol (fig. 4). Al armar: balancines, ejes y collares con aceite de disulfuro de molibdeno."},
    {"m": {"5": [-54, -141], "6": [0, -120], "4": [0, -40], "7": [60, 30], "3": [-60, 40], "1": [0, 120], "2": [0, 120]},
     "t": "<b>Válvulas (taller).</b> Antes, prueba de sellado con solvente. Con el compresor 90890-04019 y su accesorio 90890-04108 saca [[5|seguros]], [[6|platillo]], [[4|resorte]], [[3|retén]], [[7|asiento]] y válvulas. Al armar: retén nuevo."},
]
d["textoArmado"] = "Armado, la culata vista de lado y en corte: a la izquierda la válvula de admisión y a la derecha la de escape; arriba, el árbol de levas (fig. 4) mueve los dos balancines, que giran en sus ejes y empujan cada válvula con su tornillo de ajuste."
d["sujeta"] = {"12": ["8", "11"], "8": ["10", "9"], "9": ["10"], "5": ["6", "4", "7", "1", "2", "3"]}
d["encuadreArmado"] = [80, 60, 640, 497.8]
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["v2"] = {"inicio": "Piezas de las válvulas", "con3d": [], "toqueExtra": [],
           "grupos": [
               {"id": "balancines", "nombre": "Balancines y ejes", "corto": "Balancines", "piezas": ["8", "10", "9", "12", "11"],
                "torn": [], "pasos": [0, 1], "marca": [400, 96]},
               {"id": "valvulas", "nombre": "Válvulas y resortes", "corto": "Válvulas", "piezas": ["1", "2", "3", "4", "5", "6", "7"],
                "torn": [], "pasos": [2], "marca": [400, 300]},
           ]}

OKC = lambda n: [["ok", f"Nombre, código y cantidad: {CAT_P}, ref. {n}."]]
AP = {"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}
def F(n, *v, cert=None, **cd):
    b = e["fichas"][n]; c = dict(AP); c.update(cd)
    f = {"nombre": NOM[n], "cat": b["cat"], "codigo": b["codigo"], "certeza": OKC(n) + (cert or [])}
    f.update(zip(("que", "sirve", "sintomas", "fallas", "decision", "porque", "dif", "cuando", "arrastra", "conecta"), v))
    f["certezaDe"] = c
    return f
CBAL = ["ok", f"Holgura balancín-eje 0,019–0,034 mm (límite 0,080); eje 9,966–9,976 mm (límite 9,936); balancines, ejes y collares con aceite de disulfuro de molibdeno; ejes metidos del todo: {T_BAL}."]
CGUI = ["ok", f"Juego vástago-guía: admisión 0,010–0,037 mm (límite 0,080), escape 0,025–0,052 mm (límite 0,100); ancho del asiento 0,90–1,20 mm (límite 1,6): {T_VAL}."]
CRES = ["ok", f"Resorte: largo libre 33,75 mm (límite 32,10), inclinación hasta 1,5 mm; se monta con el paso mayor hacia arriba: {T_VAL}."]
CDES = ["ok", f"Prueba de sellado con solvente; compresor 90890-04019 con accesorio 90890-04108; orden de desarme; vástago y retén con aceite de disulfuro de molibdeno: {T_VAL}."]
HOLG = "La holgura de válvulas va a los 5.000 km y luego cada 4.000 km, en frío y en taller."
fi = {}
fi["1"] = F("1", "La válvula de la izquierda, la de admisión: un vástago largo con una cabeza en forma de hongo que tapa el paso de la mezcla.",
    "Abre para que entre la mezcla de aire y gasolina al cilindro y cierra para que la compresión no se escape.",
    ["Cuesta prender en frío.", "Pierde fuerza.", "Petardeo por el filtro de aire."],
    [["desgaste", "Con los km se gasta la cara que asienta."], ["maluso", "Sin holgura no cierra del todo y se quema."]],
    "cambia", "Si el juego con la guía pasa de 0,080 mm o la cara está quemada o doblada, va nueva; si el asiento solo está marcado, se pule (manual, p. 4-22 a 4-25).", "taller",
    HOLG, ["Válvula que no asienta → se pierde compresión → cuesta prender."], ["3", "4", "8"], cert=[CGUI, CDES], porque="ok")
fi["2"] = F("2", "La válvula de la derecha, la de escape: igual a la de admisión pero de otro material, porque aguanta más calor.",
    "Abre para que salgan los gases quemados al escape y cierra en la compresión.",
    ["Pierde compresión: cuesta prender.", "Petardeo por el escape.", "Pierde fuerza en subidas."],
    [["desgaste", "El calor la va quemando en el borde."], ["maluso", "Sin holgura queda abierta y se quema rápido."]],
    "cambia", "Si el juego con la guía pasa de 0,100 mm o la cara está quemada, va nueva (manual, p. 4-22). No se cruza con la de admisión.", "taller",
    HOLG, ["Holgura cerrada → la válvula no cierra → se quema el borde → baja la compresión."], ["3", "4", "8"], cert=[CGUI, CDES], porque="ok")
fi["3"] = F("3", "Los dos retenes de caucho que van encima de la guía, abrazando el vástago de cada válvula.",
    "No dejan que el aceite de la culata baje por el vástago al cilindro.",
    ["Humo azul al prender en frío o al soltar el acelerador en bajada.", "Gasta aceite.", "Bujía con hollín aceitoso."],
    [["desgaste", "Con el calor se endurecen y dejan pasar aceite."]],
    "cambia", "Cuestan poco: van nuevos cada vez que se saquen las válvulas, con el vástago untado de aceite de disulfuro de molibdeno (manual, p. 4-27).", "taller",
    "Nuevos cada vez que se saquen las válvulas.", ["Retén duro → baja aceite → carbón en la válvula y humo azul."], ["1", "2"], cert=[CDES], porque="ok")
fi["4"] = F("4", "Los dos resortes de alambre, uno por válvula, entre el asiento de abajo y el platillo de arriba.",
    "Cierran la válvula con fuerza cada vez que la leva deja de empujar.",
    ["Pierde fuerza arriba (la válvula «flota» a altas rpm).", "Ruido metálico en la culata."],
    [["desgaste", "Con los km se acortan y pierden fuerza."], ["maluso", "Pasar de vueltas el motor los castiga."]],
    "cambia", "Si el largo libre baja de 32,10 mm o la inclinación pasa de 1,5 mm, va nuevo (manual, p. 4-26). Se monta con el paso mayor de las espiras hacia arriba.", "taller",
    "Mídelos cada vez que se saquen las válvulas.", ["Resorte cansado → la válvula no cierra a tiempo → pierde fuerza arriba."], ["6", "7", "1", "2"], cert=[CRES], porque="ok")
fi["5"] = F("5", "Los cuatro seguros pequeños, dos por válvula, en forma de media luna, que encajan en la ranura de la punta del vástago.",
    "Trancan el [[6|platillo]] en el vástago para que el resorte quede comprimido.",
    ["Si uno se sale, la válvula cae al cilindro: golpe fuerte y el motor se para."],
    [["maluso", "Mal asentados al armar, saltan con el motor andando."]],
    "reutiliza", "Si no están gastados, se vuelven a poner; al armar, golpea suave la punta del vástago con un mazo de goma para asentarlos (práctica de taller).", "taller",
    "Revísalos cada vez que se saquen las válvulas.", ["Seguro mal puesto → la válvula cae → el pistón la golpea → motor dañado."], ["6", "1", "2"])
fi["6"] = F("6", "Los dos platillos de arriba, uno por válvula, con un agujero cónico en el centro.",
    "Sostienen la punta del [[4|resorte]] y lo trancan en el vástago con los [[5|seguros]].",
    ["Ruido metálico si está rajado."],
    [["desgaste", "Con los km se marca donde asientan los seguros."]],
    "reutiliza", "Si no está rajado ni marcado, se vuelve a poner.", "taller",
    "Revísalos cada vez que se saquen las válvulas.", ["Platillo rajado → saltan los seguros → la válvula cae."], ["4", "5"])
fi["7"] = F("7", "Las dos arandelas de acero de abajo, una por válvula, apoyadas en la culata alrededor de la guía.",
    "Sirven de base al [[4|resorte]] para que no se coma el aluminio de la culata.",
    ["Marcas en la culata alrededor de la guía."],
    [["desgaste", "Con los km se marcan donde apoya el resorte."]],
    "reutiliza", "Si está plana y sin marcas, se vuelve a poner.", "taller",
    "Revísalos cada vez que se saquen las válvulas.", ["Asiento gastado → el resorte apoya torcido → la válvula no cierra parejo."], ["4"])
fi["8"] = F("8", "Los dos brazos de acero que van encima de las válvulas, uno de admisión y otro de escape: la misma pieza, pero no se cruzan al armar. En el extremo que toca la leva llevan un rodillo.",
    "La leva levanta el rodillo del balancín, el balancín gira en su [[12|eje]] y con el [[10|tornillo de ajuste]] empuja la válvula hacia abajo.",
    ["Tic-tic en la culata que no se quita al ajustar la holgura.", "Holgura que se descuadra rápido."],
    [["desgaste", "Con aceite viejo se gasta el agujero del eje y la punta que toca la leva."]],
    "cambia", "Si la holgura con el eje pasa de 0,080 mm o la punta está picada, va nuevo, y revisa la leva que lo gastó (manual, p. 4-18).", "taller",
    HOLG, ["Balancín gastado → la holgura cambia → tic-tic y la válvula abre poco."], ["12", "10", "11"], cert=[CBAL], porque="ok")
fi["9"] = F("9", "La tuerca pequeña que va enroscada en el [[10|tornillo de ajuste]], encima del balancín.",
    "Fija el tornillo de ajuste cuando la holgura ya quedó bien.",
    ["Tic-tic que aparece poco después de ajustar."],
    [["maluso", "Floja, el tornillo se gira y la holgura se pierde."]],
    "reutiliza", "Si la rosca está sana, se vuelve a poner, al torque del manual de servicio.", "taller",
    HOLG, ["Tuerca floja → el tornillo se gira → la holgura cambia."], ["10", "8"])
fi["10"] = F("10", "El tornillo con punta redonda que atraviesa el extremo del [[8|balancín]] y toca la punta del vástago.",
    "Con él se ajusta la holgura de válvulas: el pequeño espacio entre su punta y la válvula, en frío.",
    ["Tic-tic en la culata (holgura grande).", "Cuesta prender y la válvula se quema (holgura cerrada)."],
    [["desgaste", "La punta se aplana con los km."], ["maluso", "Ajustado en caliente, la holgura queda mal."]],
    "reutiliza", "Con la punta sana se reutiliza; aplanada o picada, va nuevo. La holgura se ajusta en frío con galga, al valor del manual de servicio.", "taller",
    HOLG, ["Sin holgura → la válvula no cierra → se quema."], ["8", "9", "1", "2"])
fi["11"] = F("11", "Los dos casquillos cortos que van en los [[12|ejes]], junto a los balancines.",
    "Centran el balancín en su eje para que no se corra de lado.",
    ["Tic-tic en la culata.", "Desgaste de lado en el balancín."],
    [["desgaste", "Con aceite viejo se gastan."]],
    "reutiliza", "Si no están gastados se vuelven a poner, con aceite de disulfuro de molibdeno (manual, p. 4-19).", "taller",
    "Revísalos cada vez que se saquen los balancines.", ["Collar gastado → el balancín se corre → empuja torcida la válvula."], ["12", "8"], cert=[CBAL], porque="ok")
fi["12"] = F("12", "Los dos ejes de acero metidos en la culata, uno por balancín.",
    "Son el pivote en el que gira cada [[8|balancín]].",
    ["Tic-tic en la culata.", "Holgura que se descuadra rápido."],
    [["desgaste", "Con aceite viejo o poco aceite se gastan."]],
    "cambia", "Si miden menos de 9,936 mm o están rayados, van nuevos (manual, p. 4-18). Se sacan con un perno enroscado en su punta.", "taller",
    "Mídelos cada vez que se saquen los balancines.", ["Eje gastado → el balancín baila → tic-tic y holgura que cambia."], ["8", "11"], cert=[CBAL], porque="ok")
d["fichas"] = fi

S = lambda leva, lev, ang, **k: dict(leva=leva, lev=lev, ang=ang, **k)
d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Cerrada.</b> En la compresión la leva no empuja: el [[4|resorte]] tiene la [[1|válvula]] contra su asiento. Entre el [[10|tornillo de ajuste]] y la válvula queda la holgura, un espacio mínimo.",
     "s": S(0, 0, 0)},
    {"t": "<b>2 · Abre.</b> El árbol de levas gira a la mitad del cigüeñal. La leva levanta el extremo del [[8|balancín]], que gira en su [[12|eje]] y empuja la válvula: entra la mezcla y el resorte se comprime.",
     "s": S(60, 3, 120, levTxt="3 mm")},
    {"t": "<b>3 · Máximo.</b> En la punta de la leva la válvula está del todo abierta. Luego la leva baja y el [[4|resorte]] cierra la válvula; los [[5|seguros]] y el [[6|platillo]] lo sostienen.",
     "s": S(90, 6, 180, levTxt="6 mm")},
    {"t": "<b>4 · Sin holgura.</b> Si la holgura se cierra, el tornillo sigue apoyado y la válvula no asienta del todo: se escapa la compresión, cuesta prender y la de escape se quema.",
     "s": S(0, 0, 0, hg="cerrada", hol="la válvula no asienta.")},
    {"t": "<b>5 · Demasiada holgura.</b> Con mucho espacio el tornillo golpea la válvula: suena tic-tic y abre menos. Se revisa en frío con galga a los 5.000 km y luego cada 4.000, en el taller.",
     "s": S(0, 0, 0, hg="grande", hol="tic-tic: se revisa en frío con galga.")},
]}
d["cadenas"] = [
    {"t": "Holgura sin revisar", "p": [["10", "La holgura se cierra con los km."], ["8", "El balancín queda apoyado sobre la válvula."], ["2", "La de escape no asienta, se quema y cuesta prender."]]},
    {"t": "Aceite viejo", "p": [["12", "Los ejes de los balancines se gastan."], ["8", "El balancín baila en su eje."], ["10", "La holgura cambia y suena tic-tic."]]},
    {"t": "Retén de válvula duro", "p": [["3", "El retén deja bajar aceite por el vástago."], ["1", "Se hace carbón en la cabeza de la válvula."], ["4", "La válvula no asienta bien: humo azul y menos fuerza."]]},
]
c0 = dict(e["cuando"][0])
c0["que"] = "Holgura de válvulas"
c0["cuando"] = "A los <b>5.000 km</b> y luego cada <b>4.000 km</b>, en frío y en taller."
c1 = {"que": "Retenes de válvula", "cuando": "Nuevos cada vez que saques las válvulas.",
      "fuente": f"{T_VAL}: retén con aceite de disulfuro de molibdeno al armar (p. 4-27); cambiarlos siempre es práctica de taller <span class=\"esq-s-ap\">Aproximado</span>"}
d["cuando"] = [c0, c1]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · Crypton FI 115 · fig. 3",
               "titulo": "Válvulas y balancines",
               "aviso": "La figura trae las dos válvulas (una de admisión y una de escape) con sus resortes, retenes, asientos, platillos y seguros, y los dos balancines con su tornillo de ajuste, tuerca, eje y collar. El árbol de levas va en la fig. 4."}
d["visor"] = {"titulo": "Válvulas y balancines", "sub": "Fig. 3 · 12 piezas · dibujo TallerYa"}
d["textos"] = {"pestanasAria": "Qué ver de las válvulas y los balancines",
    "laminaAria": "Dibujo de la culata de la Crypton FI 115 en corte: la válvula de admisión a la izquierda, la de escape a la derecha y arriba los dos balancines con sus ejes. Cada grupo abre sus piezas.",
    "introFunciona": "Cómo la leva abre la válvula con el balancín, por qué el resorte la cierra y qué pasa si la holgura se cierra o queda grande.",
    "introCadenas": "Una holgura sin revisar o un aceite vencido no fallan solos: se llevan la válvula, el balancín o la compresión.",
    "introCuando": "Las válvulas no tienen cambio por km: se cuidan con la holgura a tiempo y el aceite al día."}
d["pie"] = "TallerYa · piloto de esquema v2 · 29-nov-2026 · solo local"
d["sistema"] = "Válvulas y balancines"
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades y códigos: {CAT_P}.",
               f"Holgura balancín-eje, medida del eje, lubricación de balancines, ejes y collares: {T_BAL}.",
               f"Prueba de sellado, compresor y accesorio, orden de desarme, juego vástago-guía, ancho del asiento, resorte (largo libre, inclinación, paso mayor arriba), retén y vástago con aceite de disulfuro de molibdeno: {T_VAL}.",
               "Holgura de válvulas a los 5.000 km y cada 4.000: manual del propietario Crypton FI (T115FL-5), cuadro, fila 3."],
    "aproximado": ["Dibujo: culata vista de lado y en corte, adaptado de otra lámina del piloto, con una válvula por lado y sin VVA. Proporciones aproximadas.",
                   "Función de los collares 11: deducida del plano y de la p. 4-19 (casquillos de los balancines).",
                   "«Cómo funciona»: esquema de una válvula; levante en mm solo para mostrar la idea.",
                   "Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller."],
    "lista": [CAT_P + ".", T_BAL + ".", T_VAL + ".", "Manual del propietario Crypton FI (T115FL-5)."]}
d["pendientes"] = ["Valor de la holgura de válvulas y torque de la tuerca del tornillo de ajuste: el manual de taller disponible no trae el capítulo 3 ni la culata (van «manual de servicio»).",
                   "Sin 3D: la válvula y el balancín se entienden bien en el dibujo."]
d["v2"].pop("deriva", None)
(M / "datos" / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
if (M / "datos" / f"{L}.hallazgos.json").exists():
    subprocess.run([PY, str(M / "aplicar_hallazgos.py"), "--reaplicar", L], cwd=M)
subprocess.run([PY, str(M / "separar_numeros.py"), f"datos/{L}.json", "--escribir"], cwd=M)
print("escrito", L)
