import sys, copy, subprocess; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "sport100-carburador"; d = cargar(L); e = esq(L)
CAT = "catálogo de partes TVS Sport 100 ELS/KLS (Auteco, nov. 2026), fig. 15 «Carburador» (pp. 31-32), versión AHO"
MAN = "Manual de usuario TVS Sport 100 ELS (Auteco, V3)"
for r in ("x2", "x3", "x9", "x13", "x14", "x15"): quitar(d, r)
d.pop("kits", None)
d.update(moto="tvs-sport100", catalogo="tvs-sport100", figura=15, intervalos="tvs_sport_100")
d["cabeza"].update(cinta="TallerYa · esquema piloto · lámina 15", titulo="Carburador · TVS Sport 100",
  aviso="Prototipo local. Dibujos propios de TallerYa; números de la fig. 15 del catálogo Auteco, versión AHO (la vigente). Las piezas «aplica hasta 2016» y las de la versión anterior no van.")
d["visor"].update(titulo="Carburador: cortina, aguja, choke, chiclés y flota", sub="Fig. 15 · 34 números · dibujo TallerYa")
d["textos"].update(laminaAria="Dibujo de lado del carburador de la TVS Sport 100: paso del aire, torre de la cortina, choke de cable, taza y tornillos de ajuste. Cada número abre la ficha de su pieza.",
  introCuando="Qué revisar y cuándo, según el manual de usuario de la Sport 100 y la práctica de taller.")
d["pie"] = "TallerYa · piloto del esquema · carburador TVS Sport 100 · 29-nov-2026 · solo local"
d["textoArmado"] = "<b>Armado, fuera de la moto.</b> El carburador visto de lado: el aire entra por la derecha y sale al motor por la izquierda. Lo de adentro (cortina, aguja, choke, chiclés y flota) no se ve: elige «Transparente» o tócalo en la lista."
d["fuentes"] = {"seguro": [f"Números, nombres, códigos y cantidades de las 34 piezas: {CAT}; boquerel de mínima #42 por su descripción.",
   f"Ralentí 1.300 - 1.700 rpm y bujía Bosch UR4AC: {MAN}, p. 15. Filtro de aire: limpiar cada 5.000 km y cambiar cada 10.000 km; carburador: revisar en cada servicio; filtro de gasolina: cambiar si hace falta a los 20.000 km: cronograma, pp. 35 y 37."],
  "aproximado": ["Vista, proporciones y lugar de cada pieza dentro del cuerpo: deducidos del plano; el arte parte del carburador de otra lámina TallerYa del mismo tipo.",
   "Choke de émbolo movido por cable (palanca en el manubrio, p. 23 del manual): cómo trabaja, por la práctica de taller.",
   "Número del chiclé de alta, vueltas del tornillo de la mezcla y nivel de la flota: no están en el manual de usuario; van como «manual de servicio»."],
  "lista": ["Catálogo de partes TVS Sport 100 ELS/KLS, Auteco, nov. 2026 (manual_despiece/tvs-sport-100, solo local).", f"{MAN}, 15-ago-2025 (solo local)."]}
# piezas nuevas
P = {p["id"]: p for p in d["piezas"]}
def pz(i, **k):
    base = {"id": i, "n": i}; base.update(k); d["piezas"].append(base); P[i] = base
pz("2", arte="arteTapon", args=[474, 150, 352, 236], anc=[474, 150], et=[34, -16], vis="arm")
pz("11", arte="arteConexChoke", args=[352, 250], anc=[352, 236], et=[-44, -20], vis="arm")
pz("12", comun="oring", p={"x": 352, "y": 268, "r": 8, "g": 2.5, "eje": "vertical"}, anc=[352, 268], et=[-40, 6], vis="exp", oculto=True)
pz("13A", comun="resorte", p={"x": 352, "y": 262, "r": 5, "largo": 22, "vueltas": 6, "eje": "vertical"}, anc=[352, 262], et=[-40, -4], vis="exp", oculto=True)
pz("14", arte="arteValvChoke", args=[352, 284], anc=[352, 284], et=[-40, 14], vis="exp")
pz("5", arte="arteSoporte", args=[430, 262], anc=[430, 262], et=[-40, -10], vis="exp")
pz("6", comun="resorte", p={"x": 430, "y": 270, "r": 4, "largo": 10, "vueltas": 4, "eje": "vertical"}, anc=[430, 270], et=[-40, 0], vis="exp", oculto=True)
pz("7", comun="arandela", p={"x": 430, "y": 300, "r": 6, "ri": 2, "e": 2, "material": "plast", "eje": "vertical"}, anc=[430, 300], et=[-40, 8], vis="exp", oculto=True)
pz("8", comun="pasador", p={"x": 430, "y": 294, "r": 2, "largo": 10, "eje": "horizontal"}, anc=[430, 294], et=[-40, 16], vis="exp", oculto=True)
pz("10", comun="arandela", p={"x": 346, "y": 372, "r": 6, "ri": 3, "e": 1.5, "eje": "horizontal", "copias": [[164, -110]]}, anc=[346, 372], et=[-30, 26], vis="exp", oculto=True)
pz("16", comun="oring", p={"x": 340, "y": 372, "r": 5, "g": 2, "eje": "horizontal", "copias": [[164, -110]]}, anc=[340, 372], et=[-30, 40], vis="exp", oculto=True)
pz("17", comun="resorte", p={"x": 352, "y": 372, "r": 5, "largo": 14, "vueltas": 5, "eje": "horizontal", "copias": [[150, -110]]}, anc=[352, 372], et=[-30, 54], vis="exp", oculto=True)
pz("20A", arte="artePulv", args=[430, 360], anc=[430, 360], et=[-44, -8], vis="exp")
pz("25A", arte="arteBaseBoq", args=[430, 392], anc=[430, 392], et=[-44, 8], vis="exp")
pz("28", arte="artePasadorH", args=[430, 414, 40], anc=[440, 414], et=[50, 0], vis="exp")
pz("21", comun="manguera", p={"x": 536, "y": 300, "g": 6, "puntos": [[0, 0], [24, 10], [36, 60], [30, 120]]}, anc=[568, 380], et=[30, 0], vis="arm")
pz("23", arte="arteOringLado", args=[290, 320], anc=[290, 352], et=[-30, 30], vis="arm")
pz("27", arte="arteTornillo", args=[494, 444, -1, 20, 0, 6], anc=[496, 446], et=[20, 50], vis="arm")
pz("22", comun="oring", p={"x": 486, "y": 444, "r": 5, "g": 2, "eje": "horizontal"}, anc=[486, 444], et=[60, 14], vis="exp", oculto=True)
pz("34A", arte="arteAnilloH", args=[386, 470, 8], anc=[394, 470], et=[40, 4], vis="arm")
pz("35", comun="manguera", p={"x": 386, "y": 462, "g": 6, "puntos": [[0, 0], [-6, 16], [4, 34]]}, anc=[384, 480], et=[-34, 10], vis="arm")
for i in ["2", "11", "12", "13A", "14", "5", "6", "7", "8", "10", "16", "17", "20A", "25A", "28", "21", "23", "27", "22", "35", "32", "34A"]:
    if i not in d["ordenChips"]: d["ordenChips"].append(i)
    if i not in d["refsFigura"]: d["refsFigura"].append(i)
    d["fichas"].setdefault(i, copy.deepcopy(e["fichas"][i]))
# cuerpo: cortina, aguja y chiclé ajustados de lugar
P["32"]["n"] = "32"; P["26A"]["args"] = [430, 404]; P["26A"]["anc"] = [440, 400]
# grupos
def G(i, nombre, corto, piezas, pasos, marca, torn=None):
    return {"id": i, "nombre": nombre, "corto": corto, "piezas": piezas, "torn": torn or [], "pasos": pasos, "marca": marca}
d["v2"]["grupos"] = [
  G("tapa", "Tapa, cortina y aguja", "Cortina", ["3", "2", "4A", "15", "9A", "5", "6", "7", "8"], [0, 1], [470, 200]),
  G("choke", "Choke de cable", "Choke", ["11", "12", "13A", "14"], [2], [330, 228]),
  G("cuerpo", "Cuerpo, chiclés y mangueras", "Cuerpo", ["1A", "23", "21", "20A", "25A", "26A", "24"], [3, 6], [300, 300]),
  G("taza", "Taza, flota y drenaje", "Taza", ["32", "31", "35", "30", "29A", "28"], [4, 5], [392, 452], torn=[{"nombre": "Tornillos y drenaje de la taza", "corto": "Tornillos", "ids": ["33", "27", "22"], "cant": 4}, {"nombre": "Abrazaderas de la manguera de drenaje", "corto": "Abrazaderas", "ids": ["34A"], "cant": 2}]),
  G("ajuste", "Tornillos de ajuste", "Ajuste", ["18", "19"], [7], [520, 262], torn=[{"nombre": "Resortes, o-rings y arandelas de los tornillos de ajuste", "corto": "Resortes", "ids": ["17", "16", "10"], "cant": 6}])]
d["v2"]["con3d"] = ["15", "9A", "26A"]
d["sujeta"] = {"3": ["4A", "15", "9A"], "15": ["9A"], "8": ["9A"], "5": ["6", "8", "9A"], "11": ["13A", "14", "12"], "33": ["32", "31"], "32": ["30", "28", "29A", "26A", "25A", "20A", "24"], "28": ["30", "29A"], "26A": ["25A"], "25A": ["20A"]}
def paso(t, m): return {"t": t, "m": m}
d["pasos"] = [
  paso("<b>Antes.</b> Afloja los cables del acelerador y del choke. Motor frío, llave cerrada, sin chispas y un trapo debajo. Saca la [[3|tapa]], la [[15|cortina]], el [[4A|resorte]] y la aguja. Al armar: acelerador que vuelve solo y nada gotea antes de prender.",
       {"3": [0, -120], "2": [0, -150], "4A": [0, -80], "15": [0, -40]}),
  paso("<b>Aguja.</b> En el banco, suelta el cable de la cortina y saca el [[5|soporte]], su [[6|resorte]] y la [[9A|aguja]] con su [[8|pin]] y su [[7|arandela]]. Al armar: el pin en la misma ranura de la aguja.",
       {"5": [60, -150], "6": [80, -150], "9A": [100, -110], "8": [120, -150], "7": [140, -150]}),
  paso("<b>Choke.</b> Desenrosca la [[11|conexión del cable]] del choke y saca el [[13A|resorte]], la [[14|válvula]] y el [[12|o-ring]]. Al armar: que la válvula baje sola al soltar la palanca, si no, el motor se ahoga.",
       {"11": [-60, -140], "12": [-90, -70], "13A": [-70, -100], "14": [-60, -40]}),
  paso("<b>Fuera de la moto.</b> Suelta la manguera de gasolina sobre un trapo (sin chispas), la [[21|del respiradero]], la [[35|de drenaje]] y el ducto del filtro, y saca el conjunto del múltiple. Al armar: [[23|o-ring]] sano y que nada gotee.",
       {"21": [80, 40], "35": [-60, 80], "34A": [-115, 60], "23": [-60, 0]}),
  paso("<b>Taza.</b> Motor frío, sin chispas: drena la gasolina por el [[27|tornillo de drenaje]] en un recipiente. Quita los [[33|tornillos]] y baja la [[32|taza]] con su [[31|empaque]]. Al armar: empaque nuevo y revisa que no gotee antes de prender.",
       {"33": [0, 190], "32": [0, 120], "31": [0, 62], "27": [80, 120], "22": [100, 120]}),
  paso("<b>Flota y aguja de corte.</b> Saca el [[28|pasador]] y levanta la [[30|flota]] con la [[29A|aguja]] colgada. Mira la punta de la aguja: con un escalón o rayas no sella y la taza rebosa.",
       {"28": [-170, 125], "30": [-170, 60], "29A": [-170, 30]}),
  paso("<b>Chiclés.</b> Desenrosca el [[26A|chiclé de alta]], su [[25A|base]], el [[20A|pulverizador]] y el [[24|boquerel de mínima]] con un destornillador justo. Límpialos con limpiador y aire, nunca con alambre: agranda el orificio.",
       {"26A": [-120, 120], "25A": [-160, 120], "20A": [-200, 120], "24": [110, 150]}),
  paso("<b>Ajuste.</b> Cierra la [[18|aguja del aire]] suave, sin forzar, contando las vueltas; anótalas antes de sacarla con su resorte y su o-ring. Al armar: mismas vueltas y ralentí de 1.300 a 1.700 rpm en caliente con el [[19|tornillo del ralentí]].",
       {"18": [-60, 0], "17": [-80, 0], "16": [-100, 0], "10": [-120, 0], "19": [60, 0]})]
# textos de la hermana
GG = [("Boxer CT100", "Sport 100"), ("Boxer", "Sport 100"), ("[[26A|chiclé]]", "[[26A|chiclé de alta]]"), ("unas 1.300 rpm", "entre 1.300 y 1.700 rpm"), ("boquerel de baja", "boquerel de mínima"), ("Boquerel de baja", "Boquerel de mínima")]
for k in ("funciona", "cadenas", "fichas"): d[k] = reemplazar(d[k], GG)
d["cadenas"][0]["p"][1][1] = "Tapa primero el boquerel de mínima (#42), el más fino: el ralentí se cae."
d["cadenas"][2] = {"t": "Choke que no baja", "p": [["11", "El cable del choke se pega o queda sin juego y la [[14|válvula]] no baja del todo."], ["14", "Sigue entrando gasolina extra por el paso del choke, también en caliente."], ["26A", "La mezcla queda rica: humo negro, bujía con hollín y más consumo."]]}
d["cuando"] = [dict(e["cuando"][0], que="Filtro de aire", cuando="Límpialo cada <b>5.000 km</b> y cámbialo cada <b>10.000 km</b>; con polvo, antes."),
  {"que": "Revisar el carburador", "cuando": "En cada servicio de la tabla (cada <b>5.000 km</b>). En taller, también cuando prenda mal o se apague.", "fuente": f"{MAN}, cronograma (p. 37). <span class=\"esq-s-ok\">Seguro</span>", "tarea": ""},
  {"que": "Revisar el ralentí", "cuando": "Con el motor caliente: <b>1.300 - 1.700 rpm</b>, en cada servicio.", "fuente": f"{MAN}, pp. 15 y 37. <span class=\"esq-s-ok\">Seguro</span>"},
  {"que": "Filtro de gasolina", "cuando": "Revísalo en cada servicio y cámbialo si hace falta a los <b>20.000 km</b>; si llega mugre a la taza, antes.", "fuente": f"{MAN}, cronograma (p. 37). <span class=\"esq-s-ok\">Seguro</span>"}]
for c in d["cuando"]:
    if not c.get("tarea"): c.pop("tarea", None)
d["pendientes"] = ["Número del chiclé de alta (el catálogo solo da el #82 de la versión hasta 2016), vueltas de la aguja del aire y nivel de la flota: manual de servicio.",
  "El tapón 2 va dos veces (tapa y choke): se dibuja uno; el o-ring 36 del plano no está en la tabla.",
  "El múltiple de admisión y la llave de gasolina son de otras figuras."]
d["hermana"] = "boxer-carburador"
guardar(L, d)
subprocess.run([PY, os.path.join(M, "plantillas_ficha.py"), os.path.join(M, "datos", L + ".json"), "--escribir"], capture_output=True)
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
cat_de(d, e, f"Nombre, código y cantidad: {CAT}.")
F = lambda r, **k: ficha(d, r, **k)
F("1A", nombre="Cuerpo del carburador")
F("3", nombre="Tapa del carburador")
F("2", nombre="Tapón de la tapa", que="El capuchón de caucho que cubre la entrada del cable en la [[3|tapa]] (el catálogo pide 2: el otro va en el choke).", sirve="No deja entrar agua ni mugre por donde pasa el cable.")
F("4A", nombre="Resorte de la cortina")
F("15", nombre="Cortina")
F("9A", nombre="Aguja de la cortina", que="La aguja cónica que cuelga de la [[15|cortina]] y entra en el [[20A|pulverizador]]. Arriba tiene ranuras para su [[8|pin]].")
F("5", nombre="Soporte de la aguja", que="La pieza que va dentro de la [[15|cortina]] y aprieta la [[9A|aguja]] en su sitio.", sirve="Sostiene la aguja y recibe el cable del acelerador.")
F("6", nombre="Resorte de la aguja", que="El resorte chico que va encima del [[5|soporte]], dentro de la [[15|cortina]].", sirve="Mantiene la [[9A|aguja]] apretada para que no vibre.")
F("7", nombre="Arandela plástica de la aguja", arrastra=["Si falta, la aguja queda con juego y la mezcla cambia a media aceleración."], que="La arandela plástica que va con el [[8|pin]] en la [[9A|aguja]].", sirve="Asienta la aguja en la cortina sin juego.")
F("8", nombre="Pin de la aguja", que="El seguro que va en una de las ranuras de la [[9A|aguja]].", sirve="Fija la altura de la aguja: cambiarlo de ranura cambia la mezcla a media aceleración.")
F("11", nombre="Conexión del cable del choke", que="La tuerca roscada al cuerpo por donde entra el cable del choke; la palanca está en el manubrio.", sirve="Guía el cable y tapa el alojamiento de la [[14|válvula del choke]].")
F("12", nombre="O-ring de la conexión del choke", que="El anillo de caucho que sella la [[11|conexión del cable]] contra el cuerpo.", sirve="No deja entrar aire falso por el choke.")
F("13A", nombre="Resorte del choke", que="El resorte que va sobre la [[14|válvula del choke]].", sirve="Baja la válvula y cierra el paso extra de gasolina al soltar la palanca.")
F("14", nombre="Válvula del choke", que="El émbolo con punta de caucho que sube con el cable del choke.", sirve="Al subir, abre un paso extra de gasolina para el arranque en frío; al bajar, lo cierra.")
F("10", nombre="Arandelas de los tornillos de ajuste", dif="taller", arrastra=["Si falta, el resorte no asienta y el tornillo se corre con la vibración."], que="Las arandelas que van en la [[18|aguja del aire]] y en el [[19|tornillo del ralentí]].", sirve="Asientan el resorte de cada tornillo.")
F("16", nombre="O-rings de los tornillos de ajuste", que="Los anillos de caucho de la [[18|aguja del aire]] y del [[19|tornillo del ralentí]].", sirve="Sellan para que no entre aire falso por el tornillo.")
F("17", nombre="Resortes de los tornillos de ajuste", que="Los resortes de la [[18|aguja del aire]] y del [[19|tornillo del ralentí]].", sirve="Frenan el tornillo para que no se mueva con la vibración.")
F("18", nombre="Aguja del aire")
F("19", nombre="Tornillo del ralentí", dif="taller")
F("20A", nombre="Pulverizador", que="El tubo de latón con agujeros por donde sube la gasolina del chiclé de alta; en él entra la punta de la [[9A|aguja]].", sirve="Mezcla la gasolina con aire antes de que salga al paso del aire.")
F("25A", nombre="Base del chiclé de alta", que="La pieza roscada que une el [[26A|chiclé de alta]] con el [[20A|pulverizador]].", sirve="Sostiene el chiclé en el cuerpo.")
F("26A", nombre="Chiclé de alta")
F("24", nombre="Boquerel de mínima", que="El chiclé fino del ralentí, número 42 según el catálogo.")
F("28", nombre="Pasador de la flota", que="El eje fino sobre el que gira la [[30|flota]].", sirve="Deja que la flota suba y baje con el nivel.")
F("29A", nombre="Aguja de la flota")
F("30", nombre="Flota")
F("32", nombre="Taza del carburador", que="El vaso de abajo donde se guarda la gasolina que usa el carburador; adentro van la [[30|flota]] y su [[29A|aguja]].", sirve="Mantiene una reserva de gasolina al nivel justo para los chiclés.", sintomas=["Gotea por la unión o la moto se apaga por mugre al fondo."], fallas=[["mugre", "Se le junta agua y sedimento de la gasolina."]], decision="reutiliza", porque="Se lava y se vuelve a poner; si está rajada o con la rosca del drenaje dañada, va nueva.", dif="taller", cuando="Límpiala cada vez que revises el carburador.", certezaDe={"que": "ok", "sirve": "ap"})
F("31", nombre="Empaque de la taza", que="El empaque de caucho entre la [[32|taza]] y el cuerpo.")
F("33", nombre="Tornillos de la taza")
F("27", nombre="Tornillo de drenaje", dif="taller", que="El tornillo del costado de la [[32|taza]] que se afloja para vaciarla.", sirve="Saca la gasolina vieja, el agua y la mugre sin desarmar.")
F("22", nombre="O-ring del tornillo de drenaje", que="El anillo de caucho del [[27|tornillo de drenaje]].", sirve="No deja gotear la taza.")
F("23", nombre="O-ring del carburador", que="El anillo de caucho grande entre el carburador y el múltiple de admisión.", sirve="Sella para que el motor no chupe aire falso.")
F("21", nombre="Manguera del respiradero", que="La manguera que deja respirar la [[32|taza]].", sirve="Iguala la presión para que la gasolina baje pareja.")
F("35", nombre="Manguera de drenaje", que="La manguera que sale de la [[32|taza]] hacia abajo.", sirve="Lleva lejos del motor la gasolina que sale al drenar o si la taza rebosa.")
for f in d["fichas"].values():
    if isinstance(f.get("certeza"), list):
        for c in f["certeza"]:
            c[1] = c[1].replace("Boxer CT100", "Sport 100").replace("Bajaj", "TVS")
d["fichas"]["5"]["porque"] = d["fichas"]["5"].get("porque", "").replace("ranura del clip", "ranura del pin")
d["fichas"]["20A"]["cuando"] = "Revísalo cada vez que limpies el chiclé de alta y el boquerel."
F("2", sintomas=["Agua o polvo en la cortina: el acelerador se pone duro."], fallas=[["desgaste", "El caucho se reseca y se raja con el sol."]], decision="cambia", porque="Rajado o suelto, va nuevo: es barato.", cuando="Revísalo cuando quites la tapa o el cable.", dif="basico", arrastra=["Tapón roto → entra agua y la [[15|cortina]] se pega."])
F("20A", sintomas=["Se ahoga o falla a media aceleración aunque el chiclé esté limpio."], fallas=[["mugre", "Sus agujeros finos se tapan con gasolina vieja."], ["desgaste", "La [[9A|aguja]] lo ovala por dentro con los años y la mezcla se enriquece."]], decision="repara", porque="Se limpia con limpiador y aire, sin alambre; si está ovalado, va nuevo junto con la aguja.", cuando="Revísalo cada vez que limpies los chiclés.", dif="taller", arrastra=["Pulverizador ovalado → mezcla rica, humo negro y bujía con hollín."])
F("25A", sintomas=["Falla a media y alta aceleración."], fallas=[["mugre", "Se tapa por dentro igual que el chiclé."], ["rosca", "Apretarla de más daña la rosca del cuerpo."]], decision="repara", porque="Se limpia y se reutiliza; si la rosca está dañada, va nueva.", cuando="Revísala cada vez que saques el chiclé de alta.", dif="taller", arrastra=["Base floja → pasa gasolina sin dosificar y la mezcla se enriquece."])
F("28", sintomas=["La taza rebosa o se queda sin gasolina aunque la aguja esté sana."], fallas=[["desgaste", "Se gasta o se tuerce y la [[30|flota]] se traba."]], decision="reutiliza", porque="Si está recto y la flota gira libre, se vuelve a poner.", cuando="Revísalo cada vez que bajes la taza.", dif="taller", arrastra=["Pasador torcido → la [[30|flota]] se traba y la taza rebosa."])
d["pasos"][1]["t"] = "<b>Aguja.</b> Con la cortina fuera, comprime su resorte y suelta el cable. Saca el [[5|soporte]], su [[6|resorte]] y la [[9A|aguja]] con su [[8|pin]] y su [[7|arandela]]. Al armar: el pin en la misma ranura de la aguja."
d["pasos"][3]["t"] = "<b>Fuera de la moto.</b> Motor frío, sin chispas: afloja el [[27|drenaje]] y vacía la taza por su [[35|manguera]] en un recipiente. Suelta la gasolina sobre un trapo, el [[21|respiradero]], las [[34A|abrazaderas]], el ducto y las tuercas del múltiple. Al armar: que no gotee."
d["pasos"][4]["t"] = d["pasos"][4]["t"].replace("drena la gasolina por el [[27|tornillo de drenaje]] en un recipiente.", "vacía lo que quede por el [[27|tornillo de drenaje]] en un recipiente.")
fp = d["funciona"]["pasos"][3]
fp["t"] = fp["t"].replace("destapa más el [[26A|chiclé de alta]]: sale más gasolina en la misma proporción.", "destapa más el [[20A|pulverizador]]: pasa más gasolina del [[26A|chiclé de alta]] en la misma proporción.")
d["cadenas"][2]["p"][2][0] = "1A"
d["cadenas"][2]["p"][2][1] = "Por el paso del choke, en el [[1A|cuerpo]], la mezcla queda rica: humo negro, bujía con hollín y más consumo."
F("34A", nombre="Abrazaderas de la manguera de drenaje", que="Las dos abrazaderas que aprietan la [[35|manguera de drenaje]] en la [[32|taza]].", sirve="No dejan que la manguera se salga ni gotee.", sintomas=["Gotea gasolina por la punta de la manguera de drenaje."], fallas=[["desgaste", "Pierden tensión con el calor y la manguera se afloja."]], decision="reutiliza", porque="Si aprietan firme, se vuelven a poner; si quedaron abiertas, van nuevas.", dif="taller", cuando="Revísalas cada vez que sueltes la manguera.", arrastra=["Abrazadera floja → la manguera gotea gasolina sobre el motor."], certezaDe={"que": "ok", "sirve": "ap"})
F("5", sintomas=["La moto falla a media aceleración aunque la aguja esté sana."], fallas=[["desgaste", "Se gasta o se deforma y la aguja queda floja."]], decision="reutiliza", porque="Se reutiliza si sostiene firme la aguja; si está gastado o deformado y la aguja baila, va nuevo.", arrastra=["Soporte gastado → la [[9A|aguja]] baila y la mezcla cambia a media aceleración."])
F("6", sintomas=["La moto falla a media aceleración aunque la aguja esté sana."], fallas=[["desgaste", "Se vence o se oxida y deja de apretar."]], decision="reutiliza", porque="Se reutiliza si no está vencido ni oxidado; si quedó más corto, va nuevo.", arrastra=["Resorte vencido → la [[9A|aguja]] vibra y gasta el [[20A|pulverizador]]."])
F("8", sintomas=["La mezcla cambia sola a media aceleración."], fallas=[["desgaste", "Se abre o se afloja y se sale de la ranura."]], decision="reutiliza", porque="Se reutiliza si agarra firme en la ranura; si está abierto o flojo, va nuevo. Al armar, va en la misma ranura.", arrastra=["Pin flojo → la [[9A|aguja]] baja de ranura → la mezcla cambia a media aceleración."])
F("22", sintomas=["La taza gotea gasolina por el tornillo de drenaje."])
F("27", porque="Al armar, apriétalo suave con el destornillador: la rosca de la taza es blanda.", cuando="Revísalo cada vez que drenes la taza.")
F("17", sintomas=["El ralentí se desajusta solo al poco tiempo."], arrastra=["Resorte vencido → el tornillo se corre con la vibración → el ralentí y la mezcla de mínima cambian solos."])
F("7", porque="Se reutiliza si está plana y sana; si está rajada o deformada, va nueva.", cuando="Mírala cada vez que saques la aguja.", fallas=[["desgaste", "Se raja o se deforma con los años."]])
d["pendientes"] = [x for x in d["pendientes"] if not x.startswith("El tapón 2")] + ["El o-ring 36 del plano no tiene fila en la tabla del catálogo."]
d["pasos"][0]["t"] = d["pasos"][0]["t"].replace("Saca la [[3|tapa]], la [[15|cortina]], el [[4A|resorte]] y la aguja.", "Quita el [[2|tapón]], desenrosca la [[3|tapa]] y saca la [[15|cortina]] con su [[4A|resorte]] y la aguja adentro.")
d["pasos"][3]["t"] = d["pasos"][3]["t"].replace("el ducto y las tuercas del múltiple. Al armar: que no gotee.", "el ducto y las tuercas; saca el [[23|o-ring]]. Al armar: o-ring nuevo, sin goteo.")
c3 = d["fichas"]["3"].get("conecta", []); d["fichas"]["3"]["conecta"] = ["2" if x == "31" else x for x in c3]
F("13A", porque="Se reutiliza si baja la válvula con fuerza; si está vencido, oxidado o más corto, va nuevo.", fallas=[["edad", "Se vence y ya no baja la válvula del todo."]], sintomas=["El motor queda ahogado o gasta más con el choke suelto."], arrastra=["Resorte vencido → la [[14|válvula]] no cierra → mezcla rica."])
F("14", porque="Se limpia y se reutiliza si se mueve libre; si se traba o la punta de caucho está gastada o marcada, va nueva.")
F("27", fallas=[["rosca", "Apretado de más, barre la rosca blanda de la taza; flojo, gotea gasolina."]], sintomas=["Gotea gasolina por el tornillo de drenaje.", "La ranura de la cabeza está barrida y no deja aflojarlo."], arrastra=["Tornillo flojo → gotea gasolina sobre el motor caliente."])
for r in ("5", "6", "8"): d["fichas"][r]["cuando"] = d["fichas"][r].get("cuando", "").replace("Revísala", "Revísalo")
F("32", arrastra=["Mugre o agua al fondo de la taza → se tapa el [[24|boquerel de mínima]] → el ralentí se cae."])
d["fichas"]["10"]["porque"] = d["fichas"]["10"].get("porque", "").replace("si es de sello (cobre o aluminio), va nueva cada vez.", "si está doblada o falta, va nueva: sin ella el resorte no asienta.")
F("10", sintomas=["El tornillo de ajuste se corre solo con la vibración."])
F("17", decision="reutiliza")
# 4.ª revisión: 35 y 34A salen con la taza (paso 5), no al bajar el carburador; el eslabón del rebose es la manguera 35
for r in ("35", "34A"): d["pasos"][3]["m"].pop(r, None)
d["pasos"][4]["m"]["35"] = [-40, 150]; d["pasos"][4]["m"]["34A"] = [-80, 120]
d["cadenas"][1]["p"][2][0] = "35"
guardar(L, d); final(L)
