"""Arma motor/datos/crypton-bomba-aceite.json (Crypton FI 115, fig. 5: bomba de aceite, filtro y drenaje).
Parte de datos/crypton-bomba-aceite.remap.json (nmax-fig7 remapeada, 40 %) y del .esqueleto.json; nunca de su propia salida.
Arte: datos/crypton-bomba-aceite-arte.js (copia de la hermana editada: bomba sin piñón, tapa del filtro, cartucho, colador plano)."""
import json, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent
M = R.parent / "piloto-esquema" / "motor"
L = "crypton-bomba-aceite"
PY = sys.executable
d = json.loads((M / "datos" / f"{L}.remap.json").read_text(encoding="utf-8"))
e = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
for k in ("moto", "figura", "catalogo", "intervalos", "refsFigura"):
    d[k] = e[k]
TALLER = "manual de taller Crypton FI 115, «Bomba de aceite» (p. 4-53 a 4-55)"
PROP = "manual del propietario Crypton FI (T115FL-5)"
USU = "manual de usuario Crypton FI (otra edición de Yamaha Colombia)"

def com(i, tipo, p, anc, et, vis="exp", oculto=False):
    q = {"id": i, "n": i, "comun": tipo, "p": p, "anc": anc, "et": et, "vis": vis}
    if oculto:
        q["oculto"] = True
    return q
def art(i, f, anc, et, vis="exp"):
    return {"id": i, "n": i, "arte": f, "anc": anc, "et": et, "vis": vis}

d["piezas"] = [
    art("1", "arteBomba", [600, 300], [10, -86], "arm"),
    com("7", "pinon", {"r": 40, "dientes": 30, "ri": 9, "x": 600, "y": 300}, [600, 300], [-74, 58], "arm"),
    com("2", "tornillo", {"cabeza": 7, "largo": 22, "d": 5, "tipo": "allen", "x": 676, "y": 262, "copias": [[-14, 70]]}, [676, 262], [44, -18], "arm"),
    art("5", "arteColador", [540, 396], [0, 40]),
    art("6", "arteCartucho", [330, 300], [0, 48]),
    com("11", "oring", {"r": 40, "g": 5, "x": 330, "y": 300}, [330, 300], [52, 30], oculto=True),
    art("8", "arteTapaFiltro", [330, 300], [-92, -36], "arm"),
    com("9", "tornillo", {"cabeza": 8, "brida": 10, "largo": 20, "d": 6, "x": 330, "y": 242, "copias": [[-50, 87]]}, [330, 242], [0, -38], "arm"),
    com("10", "tornillo", {"cabeza": 8, "brida": 10, "largo": 40, "d": 6, "x": 380, "y": 329}, [380, 329], [42, 14], "arm"),
    art("3", "arteTapon", [330, 470], [64, 24], "arm"),
    com("4", "arandela", {"r": 17, "ri": 7, "e": 2, "eje": "vertical", "x": 330, "y": 458}, [330, 458], [-60, 10], oculto=True),
]
d["contexto"] = [{"arte": "arteCarter", "alPrincipio": True, "clase": "esq-ctx-barra"}]
d["carcasas"] = [{"id": "8", "transparente": 0.35, "rayosx": 0.2, "brillo": True}, {"id": "1", "transparente": 0.42, "rayosx": 0.2}]
d["ocultas"] = ["4", "5", "6", "11"]
d["encuadreArmado"] = [200, 170, 540, 420]
d.pop("kits", None)
NOM = {"1": "Bomba de aceite", "2": "Tornillos de la bomba", "3": "Tornillo de drenaje", "4": "Junta del drenaje",
       "5": "Colador de aceite", "6": "Cartucho del filtro", "7": "Piñón de la bomba", "8": "Tapa del filtro",
       "9": "Tornillos cortos de la tapa", "10": "Tornillo largo de la tapa", "11": "O-ring de la tapa"}
d["nombres"] = dict(NOM)
d["ordenChips"] = ["3", "4", "8", "9", "10", "11", "6", "5", "7", "1", "2", "aceite"]

d["pasos"] = [
    {"m": {"3": [0, 110], "4": [0, 70]},
     "t": "<b>Drenaje.</b> Motor tibio y apagado, moto en el gato central y bandeja debajo. Quita el tapón de llenado y saca el [[3|tornillo de drenaje]] con su [[4|junta]]. <b>Cuidado:</b> el aceite quema. Al armar: junta nueva · 20 N·m."},
    {"m": {"9": [-120, -150], "10": [-40, -190], "8": [-160, -50], "11": [-150, 70]},
     "t": "<b>Tapa del filtro.</b> Con el aceite ya drenado, quita los [[9|dos tornillos cortos]] y el [[10|largo]], y saca la [[8|tapa]] con su [[11|o-ring]]. Fíjate dónde iba el tornillo largo."},
    {"m": {"6": [40, -190]},
     "t": "<b>Cartucho.</b> Saca el [[6|cartucho]] y limpia el asiento. Al armar: cartucho y o-ring nuevos con aceite, tornillos a 10 N·m y 0,85 L de SAE 10W-40. Prende, mira que no gotee y revisa el nivel."},
    {"m": {"5": [-90, 150], "7": [140, -170]},
     "t": "<b>Colador y piñón (taller).</b> Quita la tapa derecha y el embrague (fig. 12). Saca el [[5|colador]] y lávalo con disolvente: roto, va nuevo. Saca el [[7|piñón]] de la bomba."},
    {"m": {"2": [120, -50], "1": [170, 60]},
     "t": "<b>Bomba.</b> Quita los [[2|dos tornillos]] y saca la [[1|bomba]]. Con grietas o rotores gastados, va completa. Al armar: rotores con aceite de motor, tornillos a 7 N·m y que gire suave."},
]
d["textoArmado"] = "Armado, desde el lado derecho del motor: la tapa del filtro con sus tres tornillos, la bomba con su piñón (detrás de la tapa derecha y el embrague) y el tornillo de drenaje abajo. Toca un grupo para ver sus piezas."
d["sujeta"] = {"3": ["4"], "9": ["8"], "10": ["8"], "8": ["11", "6"], "7": ["1"], "2": ["1"]}
d["v2"] = {"inicio": "Piezas de la lubricación", "con3d": ["7"], "toqueExtra": [],
           "grupos": [
               {"id": "drenaje", "nombre": "Tornillo de drenaje y junta", "corto": "Drenaje", "piezas": ["3", "4"], "torn": [], "pasos": [0], "marca": [330, 536]},
               {"id": "filtro", "nombre": "Filtro de aceite", "corto": "Filtro", "piezas": ["8", "11", "6"],
                "torn": [{"nombre": "Tornillos de la tapa", "corto": "Tornillos", "ids": ["9", "10"], "cant": 3}], "pasos": [1, 2], "marca": [236, 236]},
               {"id": "bomba", "nombre": "Bomba, piñón y colador", "corto": "Bomba", "piezas": ["1", "7", "5"],
                "torn": [{"nombre": "Tornillos de la bomba", "corto": "Tornillos", "ids": ["2"], "cant": 2}], "pasos": [3, 4], "marca": [716, 360]},
           ]}

OKC = lambda n: [["ok", f"Nombre, código y cantidad: catálogo Yamaha Crypton FI 115 (BF24), fig. 5, ref. {n}."]]
AP = {"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}
CAT = {"1": "BOMBA DE ACEITE COMPLETA · 1 pieza", "2": "TORNILLO ALLEN · 2 piezas", "3": "TORNILLO DE DRENAJE · 1 pieza",
       "4": "JUNTA · 1 pieza", "5": "FILTRO DE ACEITE (STRAINER) · 1 pieza", "6": "ELEMENTO FILTRO DE ACEITE · 1 pieza",
       "7": "ENGRANAJE TRACC. DE BOMBA · 1 pieza", "8": "TAPA DEL ELEMENTO · 1 pieza", "9": "CERROJO, REBORDE HUECO PROFUND · 2 piezas",
       "10": "CERROJO, REBORDE HUECO PROFUND · 1 pieza", "11": "ANILLO O · 1 pieza"}
def F(n, *v, cert=None, **cd):
    b = e["fichas"][n]; c = dict(AP); c.update(cd)
    f = {"nombre": NOM[n], "cat": CAT[n], "codigo": b["codigo"], "certeza": OKC(n) + (cert or [])}
    f.update(zip(("que", "sirve", "sintomas", "fallas", "decision", "porque", "dif", "cuando", "arrastra", "conecta"), v))
    f["certezaDe"] = c
    return f
CT = ["ok", f"Torque, rotores con aceite, colador y bomba: {TALLER}."]
CP = ["ok", f"Torques de la tapa y el drenaje, aceite y cantidades: {PROP}, p. 7-12 y especificaciones."]
fi = {}
fi["1"] = F("1", "La bomba de rotores que va por dentro de la tapa derecha del motor, detrás del embrague; la mueve el [[7|piñón]].",
    "Chupa el aceite del fondo del cárter por el [[5|colador]] y lo manda a presión por el [[6|filtro]] al cigüeñal, la biela y la culata.",
    ["Suena un golpeteo metálico en la culata al arrancar en frío.", "El motor se calienta más de lo normal.", "El aceite viejo sale con brillo metálico."],
    [["desgaste", "Se gasta por dentro si el aceite está sucio o el [[5|colador]] tapado."], ["maluso", "Con poco aceite chupa aire y trabaja en seco."]],
    "cambia", "No se repara por partes: con grietas, daños o rotores gastados va completa (manual, p. 4-54). Llegar a ella es trabajo de taller.", "taller",
    "No tiene mantenimiento propio: dura si cambias el aceite y el cartucho a tiempo.",
    ["Bomba gastada → llega poco aceite → se gastan la biela y el árbol de levas."], ["7", "2", "5", "aceite"], cert=[CT], porque="ok")
fi["2"] = F("2", "Los dos tornillos allen que sujetan la [[1|bomba]] al cárter.",
    "Mantienen la bomba firme y bien sellada contra el cárter.",
    ["Fuga de presión: la bomba suena o el motor se lubrica mal."],
    [["maluso", "Apretados de más barren la rosca del cárter."]],
    "reutiliza", "Se vuelven a poner si la cabeza y la rosca están sanas, a 7 N·m (manual, p. 4-53).", "taller",
    "Solo cuando se desarma la bomba.",
    ["Tornillo flojo → la bomba se mueve → entra aire y baja la presión."], ["1"], cert=[CT], porque="ok")
fi["3"] = F("3", "El tornillo de cabeza hexagonal del fondo del cárter, por donde sale el aceite viejo.",
    "Cierra el orificio de drenaje; con su [[4|junta]] no deja gotear.",
    ["Gotea aceite por debajo del motor.", "La cabeza está redondeada de tanto meterle llave."],
    [["maluso", "Apretado de más barre la rosca del cárter; flojo, gotea."], ["edad", "Con la [[4|junta]] vieja, gotea."]],
    "reutiliza", "Se vuelve a poner si la rosca está sana, siempre con [[4|junta]] nueva y a 20 N·m (manual del propietario, p. 7-12). Con la cabeza o la rosca dañadas, va nuevo.", "facil",
    "Se quita en cada cambio de aceite: a los 1.000 km y luego cada 2.000 km (manual del propietario, cuadro).",
    ["Tornillo barrido → fuga de aceite → el nivel baja y el motor se daña."], ["4", "aceite"], cert=[CP], porque="ok", cuando="ok")
fi["3"]["hazlo"] = {"herr": "Llave de copa, bandeja para el aceite y aceite nuevo", "min": 30}
fi["4"] = F("4", "La arandela de sello que va bajo la cabeza del [[3|tornillo de drenaje]].",
    "Se aplasta al apretar el tornillo y sella el orificio de drenaje.",
    ["Gotea aceite por el tornillo de drenaje aunque esté apretado."],
    [["edad", "Ya aplastada no vuelve a sellar."]],
    "cambia", "Es barata y de un solo uso: va nueva en cada cambio de aceite.", "facil",
    "Nueva en cada cambio de aceite.",
    ["Junta vieja → gotea el drenaje → el nivel baja sin que lo notes."], ["3"])
fi["5"] = F("5", "La placa de malla metida en la boca de aspiración del cárter, junto a la [[1|bomba]]; queda detrás del embrague.",
    "Atrapa las limaduras y la mugre gruesa antes de que lleguen a la bomba.",
    ["La presión baja y el motor suena más seco.", "Al desarmar, la malla sale llena de mugre o rota."],
    [["desgaste", "Con aceite sin cambiar se tapa."], ["golpe", "Al limpiarlo con fuerza se rompe la malla."]],
    "repara", "Se lava con disolvente; si la malla está rota, va nuevo (manual, p. 4-55).", "taller",
    "El manual pide limpiarlo en el servicio de los 1.000 km (rodaje) y cuando se abre la tapa derecha.",
    ["Colador tapado → la bomba chupa poco → el motor se lubrica mal."], ["1", "aceite"], cert=[CT, ["ok", f"Limpieza en el rodaje: {USU}, p. 5-4 y cuadro (p. 6-4)."]], porque="ok", cuando="ok")
fi["6"] = F("6", "El cartucho de papel plegado que va dentro de la [[8|tapa del filtro]], en la tapa derecha del motor.",
    "Filtra lo fino del aceite que sale de la bomba antes de que llegue al cigüeñal y a la culata.",
    ["El aceite se oscurece rápido después del cambio.", "Se pasó el km del cambio de cartucho."],
    [["edad", "Se llena de mugre con los km."], ["maluso", "Un cartucho genérico mal medido deja pasar aceite sin filtrar."]],
    "cambia", "No se lava: va nuevo, con el [[11|o-ring]] nuevo y aceitado.", "facil",
    "Cámbialo a los 1.000, 5.000 y 9.000 km, como pide el cuadro del manual del propietario (p. 7-6).",
    ["Cartucho vencido → pasa mugre fina → se gastan la biela y el árbol de levas."], ["8", "11", "1", "aceite"], cert=[CP, ["ok", f"Cambios del cartucho: {PROP}, cuadro de mantenimiento, fila 21 (p. 7-6)."]], porque="ok", cuando="ok")
fi["6"]["hazlo"] = {"herr": "Llave de copa de 8 mm, cartucho y o-ring nuevos, bandeja y aceite", "min": 30}
fi["7"] = F("7", "El engranaje que va en el eje de la [[1|bomba]]; lo mueve el engranaje primario del embrague.",
    "Le da giro a la bomba siempre que el motor esté prendido.",
    ["Golpeteo en la tapa derecha.", "Sin presión de aceite: el motor se calienta y suena."],
    [["desgaste", "Con aceite sucio se le gastan los dientes."]],
    "cambia", "Con dientes gastados o partidos va nuevo; revisa también el engranaje que lo mueve.", "taller",
    "Revísalo cuando se desarme el embrague.",
    ["Piñón partido → la bomba se para → el motor se queda sin aceite."], ["1"])
fi["8"] = F("8", "La tapa redonda de aluminio con tres orejas, en la tapa derecha del motor.",
    "Cierra el alojamiento del [[6|cartucho]] y lo mantiene en su sitio; sella con el [[11|o-ring]].",
    ["Gotea aceite alrededor de la tapa."],
    [["maluso", "Tornillos apretados de más la tuercen o barren la rosca."]],
    "reutiliza", "Se vuelve a poner si no está torcida ni rajada; los tornillos van a 10 N·m (manual del propietario, p. 7-12).", "facil",
    "Se quita en cada cambio de cartucho.",
    ["Tapa mal sellada → gotea aceite → baja el nivel."], ["9", "10", "11", "6"], cert=[CP], porque="ok", cuando="ok")
fi["9"] = F("9", "Los dos tornillos cortos con brida que sujetan la [[8|tapa del filtro]].",
    "Aprietan parejo la tapa contra el [[11|o-ring]].",
    ["La tapa gotea por un lado."],
    [["maluso", "Apretados de más barren la rosca de la tapa derecha."]],
    "reutiliza", "Se vuelven a poner a 10 N·m. No los cambies de sitio con el [[10|largo]].", "facil",
    "Se quitan en cada cambio de cartucho.",
    ["Tornillo barrido → la tapa no aprieta → gotea aceite."], ["8", "10"], cert=[CP], porque="ok")
fi["10"] = F("10", "El tornillo largo con brida de la [[8|tapa del filtro]]; va en la oreja que pide más rosca.",
    "Sujeta la tapa junto con los dos [[9|tornillos cortos]].",
    ["La tapa gotea o el tornillo no agarra."],
    [["maluso", "Puesto en el hueco de uno corto, toca fondo y no aprieta la tapa."]],
    "reutiliza", "Se vuelve a poner en su mismo hueco, a 10 N·m.", "facil",
    "Se quita en cada cambio de cartucho.",
    ["Tornillo en el hueco equivocado → la tapa queda floja → gotea aceite."], ["8", "9"], cert=[CP], porque="ok")
fi["11"] = F("11", "El anillo de caucho que va en la [[8|tapa del filtro]].",
    "Sella la tapa para que el aceite a presión no se salga.",
    ["Gotea aceite por el borde de la tapa del filtro."],
    [["edad", "Se endurece y se aplasta con el calor."]],
    "cambia", "Va nuevo en cada cambio de cartucho, untado con aceite de motor.", "facil",
    "Nuevo en cada cambio de cartucho.",
    ["O-ring viejo → gotea la tapa → el nivel baja."], ["8", "6"], cert=[CP], porque="ok")
fi["aceite"] = dict(d["fichas"]["aceite"])
fi["aceite"].update({
    "que": "Aceite SAE 10W-40, API SG o superior, norma JASO MA. En el cambio lleva 0,80 L; con cambio de cartucho, 0,85 L.",
    "sirve": "Lubrica, enfría y limpia el motor. Lo mueve la [[1|bomba]] y lo limpian el [[5|colador]] y el [[6|cartucho]].",
    "sintomas": ["En la varilla, el nivel está por debajo de la marca baja.", "Sale negro y espeso al drenar."],
    "fallas": [["edad", "Con los kilómetros pierde su viscosidad y se ensucia."], ["maluso", "Un aceite de carro (sin JASO MA) hace patinar el embrague."]],
    "porque": "Se cambia completo a los 1.000 km y luego cada 2.000 km (manual del propietario, cuadro). Tras el cambio, el manual pide comprobar la presión aflojando un perno de comprobación; si no lo ubicas, que lo haga el taller.",
    "cuando": "A los 1.000 km y cada 2.000 km; mira el nivel antes de cada salida larga.",
    "arrastra": ["Aceite vencido → se tapan colador y cartucho → el motor se lubrica mal."],
    "conecta": ["1", "3", "5", "6"],
    "certeza": [CP, ["ok", f"Intervalo: {PROP}, cuadro de mantenimiento, fila 20."]],
})
fi["aceite"]["certezaDe"] = {"que": "ok", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ok", "cuando": "ok"}
# el cartucho lo cambia el dueño según su manual (p. 7-12), pero pide drenar: «media»
for n in ("6", "8", "9", "10", "11"):
    fi[n]["dif"] = "media"
d["fichas"] = fi

FUN = [
    "<b>1 · Moto apagada.</b> El aceite está quieto en el fondo del cárter. La bomba no gira y el manómetro marca 0 bar. Aceite nuevo: color miel, 0 km.",
    "<b>2 · Arrancas.</b> El [[7|piñón]] hace girar la [[1|bomba]]. Sus dos rotores giran descentrados: del lado de entrada el hueco crece y chupa aceite por el [[5|colador]]; del de salida se achica y lo empuja. Ralentí: 1 bar, aprox.",
    "<b>3 · A presión.</b> El aceite pasa por el [[6|cartucho]], sube al cigüeñal y la biela, y por un ducto a las levas. Después baja solo al cárter. Con más rpm la presión sube (unos 3 bar, aprox.).",
    "<b>4 · Se ensucia con los km.</b> El aceite arrastra hollín y limaduras: se oscurece; el colador atrapa lo grueso y el cartucho lo fino. A mitad del intervalo ya no es color miel.",
    "<b>5 · Colador y cartucho tapados.</b> Con la malla y el papel llenos de mugre la bomba chupa poco: baja la presión y al cigüeñal, la biela y las levas llega poco aceite. Se calientan y se gastan rápido.",
    "<b>6 · Cambio de aceite.</b> Tibio y apagado, sacas el [[3|tornillo de drenaje]]. <b>Quema:</b> usa guantes. Junta nueva, 20 N·m y 0,80 L de SAE 10W-40 (0,85 L si cambias el cartucho). Cada 2.000 km.",
    "<b>7 · Aceite nuevo.</b> Con aceite nuevo y el cartucho al día, la bomba vuelve a dar presión normal y el aceite llega a todas partes. El color vuelve a ser miel: así arranca otra vez la cuenta.",
]
KM = [0, 0, 0, 1000, 2000, 2000, 0]
for s, t, k in zip(d["funciona"]["pasos"], FUN, KM):
    s["t"] = t; s["s"]["km"] = k
d["cadenas"] = [
    {"t": "Aceite sin cambiar", "p": [["aceite", "Se ensucia y pierde viscosidad."], ["6", "El cartucho se llena y el colador se tapa."], ["1", "La bomba chupa poco: el motor se lubrica mal y se gasta."]]},
    {"t": "Junta del drenaje reutilizada", "p": [["4", "Aplastada, ya no sella."], ["3", "El tornillo de drenaje gotea."], ["aceite", "El nivel baja sin que lo notes."]]},
    {"t": "Tornillos de la tapa trocados", "p": [["10", "El tornillo largo va en el hueco de uno corto."], ["8", "La tapa queda floja sobre el o-ring."], ["11", "El o-ring no sella: gotea aceite a presión."]]},
]
c0 = dict(e["cuando"][0])
c0["cuando"] = "A los <b>1.000 km</b> y cada <b>2.000 km</b>. <b>0,80 L</b> de SAE 10W-40 (0,85 L con cartucho)."
d["cuando"] = [c0,
    {"que": "Cartucho del filtro", "cuando": "Cambiar a los <b>1.000, 5.000 y 9.000 km</b> (cuadro del manual; después sigue el ciclo).",
     "fuente": f"{PROP}, cuadro de mantenimiento, fila 21 «Filtro de aceite del motor» (p. 7-6) <span class=\"esq-s-ok\">Seguro</span>"},
    {"que": "Colador de aceite", "cuando": "Limpiar en el servicio de los <b>1.000 km</b> (rodaje).",
     "fuente": f"{USU}, «Rodaje del motor» (p. 5-4) y cuadro de mantenimiento (p. 6-4) <span class=\"esq-s-ok\">Seguro</span>"}]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · Crypton FI 115 · fig. 5",
               "titulo": "Bomba de aceite, filtro y drenaje",
               "aviso": "La figura trae la bomba con su piñón y colador, el filtro de cartucho con su tapa y el tornillo de drenaje; el cárter y la tapa derecha (fig. 8) van de fondo."}
d["visor"] = {"titulo": "Bomba de aceite, filtro y drenaje", "sub": "Fig. 5 · 11 piezas · dibujo TallerYa"}
d["textos"].update(pestanasAria="Qué ver de la lubricación",
    laminaAria="Dibujo de la Crypton FI 115 desde el lado derecho del motor: la tapa del filtro de aceite, la bomba con su piñón y el tornillo de drenaje. Cada grupo abre sus piezas.",
    introFunciona="Cómo llega el aceite del fondo del cárter a todo el motor, y por qué se ensucia.",
    introCadenas="El aceite viejo o un tornillo mal puesto no fallan solos: se llevan la bomba y el motor.",
    introCuando="Lo que pide el manual para el aceite, el cartucho y el colador, y cada cuánto.")
d["pie"] = "TallerYa · piloto de esquema v2 · 29-nov-2026 · solo local"
d["fuentes"] = {
    "seguro": ["Números, nombres, cantidades y códigos: catálogo de partes Yamaha Crypton FI 115 (BF24, Colombia), fig. 5 «Bomba de aceite».",
               f"Orden (embrague, colador, piñón, bomba), tornillos de la bomba 7 N·m, rotores con aceite, colador con disolvente, bomba completa si tiene grietas: {TALLER}.",
               f"Drenaje 20 N·m con junta nueva, tapa del filtro 10 N·m, o-ring nuevo, SAE 10W-40 JASO MA, 0,80 L y 0,85 L con cartucho, intervalos del aceite y el cartucho: {PROP} (p. 7-6, 7-12 y especificaciones); limpieza del colador en el rodaje: {USU} (p. 5-4)."],
    "aproximado": ["Dibujo: proporciones de la lámina, vista desde el lado derecho; la bomba se dibuja como si la tapa derecha fuera transparente.",
                   "Presiones del «Cómo funciona» (1 y 3 bar): aproximadas, para mostrar la idea.",
                   "Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller."],
    "lista": ["Catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 5.", TALLER + ".", PROP + ".", USU + "."]}
d["pendientes"] = ["Cuál es el perno de comprobación de la presión de aceite (propietario, p. 7-12): el texto sale cortado; el paso 3 lo nombra sin ubicarlo.",
                   "El cambio del cartucho no tiene tarea propia en garaje/intervalos (va solo en «Cuándo»)."]
d.pop("hermana", None) if False else None
(M / "datos" / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
hal = M / "datos" / f"{L}.hallazgos.json"
if hal.exists():
    subprocess.run([PY, str(M / "aplicar_hallazgos.py"), "--reaplicar", L], cwd=M)
subprocess.run([PY, str(M / "separar_numeros.py"), f"datos/{L}.json", "--escribir"], cwd=M)
print("escrito", L)
