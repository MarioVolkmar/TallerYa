import sys, copy, subprocess, re; sys.path.insert(0, r"C:\dev\TallerYa\informes_noche\relevos\auteco-nuevas")
from comun_armar import *
L = "victory-carburador"; d = cargar(L); e = esq(L)
CAT = "catálogo de partes Victory One MP 2026 (Auteco), fig. 17 «Carburador» (pp. 33-34)"
MAN = "Manual de garantía y mantenimiento Victory ONE MP (Auteco, sep. 2025)"

# ---------- arte: parte siempre del de la hermana (idempotente) ----------
A = open(os.path.join(M, "datos", "sport100-carburador-arte.js"), encoding="utf8").read()
A = A.replace('ESQ_ARTE["sport100-carburador"]', 'ESQ_ARTE["victory-carburador"]')
A = A.replace("Arte del carburador de la TVS Sport 100 ELS (fig. 15 del catálogo Auteco), a partir del de la Boxer CT100",
              "Arte del carburador de la Victory One MP (fig. 17 del catálogo Auteco), a partir del de la TVS Sport 100")
A = A.replace("«Flotador»", "«Flota»").replace(">Flotador<", ">Flota<")
NUEVO = r'''
/* ---------- piezas propias de la Victory One (fig. 17): leva del choke, filtro y tapón de la taza ---------- */
function arteLeva(x,y){
  return `<g filter="url(#cbSombra)"><rect x="${x-12}" y="${y-12}" width="24" height="24" rx="3" fill="url(#cbAlumV)" stroke="#2c3236"/>
  <circle cx="${x}" cy="${y}" r="5" fill="url(#cbAcero)" stroke="#2a3034"/>
  <path d="M${x} ${y} L${x+22} ${y-18}" stroke="#2c3134" stroke-width="6" stroke-linecap="round"/><path d="M${x} ${y} L${x+22} ${y-18}" stroke="#9aa3a8" stroke-width="3" stroke-linecap="round"/>
  <circle cx="${x+22}" cy="${y-18}" r="3" fill="#15191b"/>${toque(x-14,y-26,42,40)}</g>`;
}
function arteFiltro(x,y){
  return `<g class="esq-oculto-arm" filter="url(#cbSombra)"><rect x="${x-6}" y="${y-9}" width="12" height="18" rx="2" fill="#2a3134" stroke="#c9cfd2" stroke-width=".8"/>
  ${[-5,-1,3,7].map(k=>`<line x1="${x-6}" y1="${y+k-1}" x2="${x+6}" y2="${y+k-1}" stroke="#c9cfd2" stroke-width=".6"/>`).join("")}${[-3,0,3].map(k=>`<line x1="${x+k}" y1="${y-9}" x2="${x+k}" y2="${y+9}" stroke="#c9cfd2" stroke-width=".6"/>`).join("")}${toque(x-12,y-12,24,24)}</g>`;
}
function arteTaponHex(x,y){
  return `<g filter="url(#cbSombra)"><rect x="${x-11}" y="${y-4}" width="22" height="4" rx="1" fill="url(#cbAlum)" stroke="#2c3236"/>
  <path d="M${x-9} ${y} h18 v10 h-18 Z" fill="url(#cbAlum)" stroke="#2c3236"/><line x1="${x-3}" y1="${y}" x2="${x-3}" y2="${y+10}" stroke="#2c3236" stroke-width=".7"/><line x1="${x+3}" y1="${y}" x2="${x+3}" y2="${y+10}" stroke="#2c3236" stroke-width=".7"/>${toque(x-13,y-8,26,22)}</g>`;
}
'''
i = A.index("/* ---------- Cómo funciona")
A = A[:i] + NUEVO + "\n" + A[i:]
A = A.replace("artePasadorH,funciona:", "artePasadorH,arteLeva,arteFiltro,arteTaponHex,funciona:")
open(os.path.join(M, "datos", L + "-arte.js"), "w", encoding="utf8").write(A)

# ---------- quitar lo de la Sport 100 que esta figura no tiene ----------
for r in ("x2", "x6", "x7", "x11", "x12", "x13", "x14", "x16", "x33"): quitar(d, r)
d.update(moto="victory-one", catalogo="victory-one", figura=17, intervalos="victory_one", hermana="sport100-carburador")
d["cabeza"].update(cinta="TallerYa · esquema piloto · lámina 17", titulo="Carburador · Victory One MP",
  aviso="Prototipo local. Dibujos propios de TallerYa; números de la fig. 17 del catálogo Auteco. El grifo de gasolina, la palanca del choke del manubrio y el múltiple van en otras figuras.")
d["visor"].update(titulo="Carburador: cortina, aguja, chiclés, flota, filtro y choke", sub="Fig. 17 · 40 números · dibujo TallerYa")
d["textos"].update(laminaAria="Dibujo de lado del carburador de la Victory One MP: paso del aire, torre de la cortina, leva del choke, taza con su filtro y tornillos de ajuste. Cada número abre la ficha de su pieza.",
  introCuando="Qué revisar y cuándo, según el manual de la Victory One MP y la práctica de taller.")
d["pie"] = "TallerYa · piloto del esquema · carburador Victory One MP · 30-nov-2026 · solo local"
d["textoArmado"] = "<b>Armado, fuera de la moto.</b> El carburador visto de lado: el aire entra por la derecha y sale al motor por la izquierda. Lo de adentro (cortina, aguja, chiclés, flota y filtro) no se ve: elige «Transparente» o tócalo en la lista."
d["fuentes"] = {"seguro": [f"Números, nombres, códigos y cantidades de las 40 piezas: {CAT}.",
   f"Ralentí 1.500 ± 100 rpm y tornillo del aire a 1 vuelta (0-1.000 m), 1¼ (1.000-2.000 m) o 2 (2.000-3.000 m), ± ¼: {MAN}, p. 40. Carburador: revisar, limpiar y ajustar; filtro de combustible: limpiar; choke y línea de combustible: revisar, a los 500 km y cada 5.000 km; filtro de aire: limpiar cada 5.000 y cambiar cada 10.000 km: tabla, p. 41.",
   f"Choke con palanca en el comando izquierdo (sube = ON): {MAN}, p. 23; la leva del manubrio es otra pieza (fig. 23 del catálogo)."],
  "aproximado": ["Vista, proporciones y lugar de cada pieza dentro del cuerpo: deducidos del plano; el arte parte del carburador de otra lámina TallerYa del mismo tipo.",
   "Cómo enriquece la mezcla la leva del choke por dentro, y la función del buje 22 y del o-ring 36: por el plano y la práctica de taller.",
   "Número de los chiclés y nivel de la flota: no están en el manual del propietario; van como «manual de servicio»."],
  "lista": ["Catálogo de partes Victory One MP 2026, Auteco (manual_despiece/victory-one, solo local).", f"{MAN} (solo local)."]}

# ---------- piezas ----------
P = {p["id"]: p for p in d["piezas"]}
for i in ("40", "12"): P[i]["p"].pop("copias", None)
def pz(i, antes=None, **k):
    base = {"id": i, "n": i}; base.update(k)
    if antes: d["piezas"].insert([p["id"] for p in d["piezas"]].index(antes), base)
    else: d["piezas"].append(base)
    P[i] = base
pz("2", comun="manguera", p={"x": 430, "y": 178, "g": 6, "puntos": [[0, 0], [6, -16], [24, -30]]}, anc=[440, 160], et=[34, -10], vis="arm")
pz("4", comun="arandela", p={"x": 430, "y": 214, "r": 14, "ri": 9, "e": 2, "material": "plast", "eje": "vertical"}, anc=[430, 214], et=[-50, 4], vis="exp", oculto=True)
pz("14", comun="resorte", p={"x": 480, "y": 262, "r": 5, "largo": 14, "vueltas": 5, "eje": "horizontal"}, anc=[480, 262], et=[0, -30], vis="exp", oculto=True)
pz("16", antes="17", comun="abrazadera", p={"x": 538, "y": 304, "r": 6}, anc=[538, 304], et=[34, -14], vis="arm")
pz("22", comun="buje", p={"x": 330, "y": 420, "r": 9, "ri": 4, "largo": 12, "eje": "vertical"}, anc=[330, 420], et=[-36, 10], vis="arm")
pz("30", comun="oring", p={"x": 430, "y": 446, "r": 6, "g": 2, "eje": "vertical"}, anc=[430, 446], et=[-40, 0], vis="exp", oculto=True)
pz("32", arte="arteFiltro", args=[430, 448], anc=[430, 448], et=[-40, 6], vis="exp")
pz("31", comun="oring", p={"x": 430, "y": 455, "r": 6, "g": 2, "eje": "vertical"}, anc=[430, 455], et=[-40, 12], vis="exp", oculto=True)
pz("33", arte="arteTaponHex", args=[430, 458], anc=[430, 463], et=[-30, 30], vis="arm")
pz("36", comun="oring", p={"x": 498, "y": 372, "r": 7, "g": 2, "eje": "horizontal"}, anc=[498, 372], et=[-10, 40], vis="exp", oculto=True)
pz("37", arte="arteLeva", args=[512, 372], anc=[512, 372], et=[40, 10], vis="arm")
pz("38", comun="arandela", p={"x": 526, "y": 364, "r": 5, "ri": 2, "e": 1.2, "eje": "horizontal", "copias": [[0, 16]]}, anc=[526, 364], et=[40, -6], vis="exp", oculto=True)
pz("39", comun="tornillo", p={"x": 530, "y": 364, "cabeza": 5, "largo": 12, "d": 4, "eje": "horizontal", "copias": [[0, 16]]}, anc=[530, 380], et=[44, 18], vis="arm")
d["refsFigura"] = [str(i) for i in range(1, 41)]
d["ordenChips"] = ["3", "2", "4", "5", "9", "8", "6", "7", "37", "36", "39", "38", "10", "15", "17", "16", "22", "18", "19", "20", "21",
                   "27", "26", "25", "24", "23", "33", "31", "32", "30", "29", "28", "35", "34", "11", "12", "40", "13", "14"]
d["kits"] = {"1": [str(i) for i in range(3, 41) if i not in (16, 17, 34, 35)]}
for i in d["ordenChips"]:
    d["fichas"].setdefault(i, copy.deepcopy(e["fichas"][i]))

# ---------- grupos, sujeta y pasos ----------
def G(i, nombre, corto, piezas, pasos, marca, torn=None):
    return {"id": i, "nombre": nombre, "corto": corto, "piezas": piezas, "torn": torn or [], "pasos": pasos, "marca": marca}
d["v2"]["grupos"] = [
  G("tapa", "Tapa, cortina y aguja", "Cortina", ["3", "2", "4", "5", "9", "8", "6", "7"], [0, 1], [470, 200]),
  G("choke", "Leva del choke", "Choke", ["37", "36"], [2], [548, 384], torn=[{"nombre": "Tornillos y arandelas de la leva", "corto": "Tornillos", "ids": ["39", "38"], "cant": 4}]),
  G("cuerpo", "Cuerpo, chiclés y mangueras", "Cuerpo", ["10", "15", "17", "22", "18", "19", "20", "21"], [3, 7], [300, 300],
    torn=[{"nombre": "Abrazadera de la manguera del cuerpo", "corto": "Abrazadera", "ids": ["16"], "cant": 1}]),
  G("taza", "Taza, flota y filtro", "Taza", ["27", "26", "35", "25", "24", "23", "33", "31", "32", "30"], [4, 5, 6], [392, 452],
    torn=[{"nombre": "Tornillo de drenaje y su arandela", "corto": "Drenaje", "ids": ["29", "28"], "cant": 2}, {"nombre": "Abrazadera de la manguera de drenaje", "corto": "Abrazadera", "ids": ["34"], "cant": 1}]),
  G("ajuste", "Tornillos de ajuste", "Ajuste", ["11", "13"], [8], [520, 262], torn=[{"nombre": "Resortes y arandela de los tornillos de ajuste", "corto": "Resortes", "ids": ["12", "14", "40"], "cant": 3}])]
d["v2"]["con3d"] = ["9", "8", "20"]
d["sujeta"] = {"3": ["4", "5", "9", "8"], "9": ["8"], "7": ["8"], "6": ["7", "8"], "39": ["37", "36"], "37": ["36"], "16": ["17"], "34": ["35"],
  "33": ["31", "32", "30"], "27": ["25", "23", "24", "20", "19", "18", "21"], "23": ["25", "24"], "20": ["19"], "19": ["18"]}
def paso(t, m): return {"t": t, "m": m}
FUEGO = "Motor frío, llave de gasolina cerrada, sin chispas y un trapo debajo"
d["pasos"] = [
  paso(f"<b>Antes.</b> Afloja el cable del acelerador y suelta el del choke de la [[37|leva]]. {FUEGO}. Quita la [[2|manguera]], desenrosca la [[3|tapa]] y saca la [[9|cortina]] con su [[5|resorte]]. Al armar: acelerador que vuelve solo.",
       {"2": [40, -130], "3": [0, -120], "4": [0, -96], "5": [-34, -59], "9": [0, -40]}),
  paso("<b>Aguja.</b> Con la cortina fuera, comprime su resorte y suelta el cable. Saca el [[6|soporte]] y la [[8|aguja]] con su [[7|pin de seguridad]]. Al armar: el pin en la misma ranura de la aguja.",
       {"6": [37, -164], "8": [89, -119], "7": [124, -140]}),
  paso("<b>Leva del choke.</b> Quita los dos [[39|tornillos]] con sus [[38|arandelas]] y saca la [[37|leva]] con su [[36|o-ring]]. Al armar: o-ring sano y que la leva suba y baje suave con la palanca del manubrio.",
       {"37": [70, -30], "36": [40, -30], "38": [110, -30], "39": [130, -30]}),
  paso(f"<b>Fuera de la moto.</b> {FUEGO}: afloja el [[29|drenaje]] y vacía la taza por su [[35|manguera]] en un recipiente. Suelta la [[17|manguera del cuerpo]], el ducto y las tuercas; saca el [[15|o-ring]]. Al armar: o-ring nuevo, sin goteo.",
       {"17": [80, 40], "16": [80, 40], "15": [-32, -29], "22": [-50, 40]}),
  paso(f"<b>Filtro.</b> {FUEGO}. Desenrosca el [[33|tapón]] de la base de la taza y saca el [[32|filtro]] con sus [[31|o-rings]]. Lávalo con gasolina limpia. Al armar: o-rings sanos y revisa que no gotee antes de prender.",
       {"30": [60, 140], "32": [60, 158], "31": [60, 172], "33": [60, 188]}),
  paso(f"<b>Taza.</b> {FUEGO}: vacía lo que quede por el [[29|tornillo de drenaje]] en un recipiente. Quita los tornillos de la [[27|taza]] y bájala con su [[26|empaque]]. Al armar: empaque nuevo y revisa que no gotee antes de prender.",
       {"27": [0, 120], "26": [0, 62], "29": [80, 120], "28": [100, 120], "35": [-64, 171], "34": [-55, 103]}),
  paso("<b>Flota y aguja de corte.</b> Saca el [[23|pasador]] y levanta la [[25|flota]] con la [[24|aguja]] colgada. Mira la punta de la aguja: con un escalón o rayas no sella y la taza rebosa.",
       {"23": [-175, 126], "25": [-173, 51], "24": [-207, 59]}),
  paso("<b>Chiclés.</b> Desenrosca el [[20|chiclé de alta]], su [[19|base]], el [[18|difusor]] y el [[21|boquerel de baja]] con un destornillador justo. Límpialos con limpiador y aire, nunca con alambre: agranda el orificio.",
       {"20": [-112, 115], "19": [-147, 126], "18": [-209, 162], "21": [110, 150]}),
  paso("<b>Ajuste.</b> Cierra la [[11|aguja del aire]] suave contando las vueltas y sácala con su resorte. Al armar: en Medellín (1.000-2.000 m), 1¼ vueltas desde cerrada; ralentí 1.500 ± 100 rpm en caliente con el [[13|tornillo]].",
       {"11": [-27, -7], "12": [-66, 12], "40": [-110, -30], "13": [71, 10], "14": [40, 24]})]

# ---------- textos heredados ----------
GG = [("TVS Sport 100", "Victory One MP"), ("Sport 100", "Victory One"), ("entre 1.300 y 1.700 rpm", "unas 1.500 rpm"), ("1.300 - 1.700 rpm", "1.500 ± 100 rpm"),
      ("1.300 a 1.700 rpm", "1.500 ± 100 rpm"), (" (#42)", ""), ("[[18|pulverizador]]", "[[18|difusor]]"), ("Pulverizador", "Difusor"), ("pulverizador", "difusor"),
      ("boquerel de mínima", "boquerel de baja"), ("Boquerel de mínima", "Boquerel de baja"), ("cebador", "choke")]
for k in ("funciona", "cadenas", "fichas"): d[k] = reemplazar(d[k], GG)
d["cadenas"][2] = {"t": "Choke que no vuelve", "p": [["37", "El cable del choke se pega o queda sin juego y la [[37|leva]] no vuelve del todo a OFF."],
  ["10", "Por el paso del choke, en el [[10|cuerpo]], sigue entrando mezcla rica también en caliente."],
  ["11", "Mover la [[11|aguja del aire]] no lo arregla: humo negro, bujía con hollín y más consumo. Revisa primero el cable y la leva."]]}
d["cuando"] = [dict(e["cuando"][0], que="Filtro de aire", cuando="Límpialo cada <b>5.000 km</b> y cámbialo cada <b>10.000 km</b>; con polvo, antes."),
  {"que": "Revisar, limpiar y ajustar el carburador", "cuando": "En el servicio de los 500 km y luego cada <b>5.000 km</b>. En taller, antes si prende mal o se apaga.", "fuente": f"{MAN}, tabla (p. 41). <span class=\"esq-s-ok\">Seguro</span>"},
  {"que": "Ralentí y aguja del aire", "cuando": "Con el motor caliente: <b>1.500 ± 100 rpm</b>; aguja del aire a 1¼ vueltas entre 1.000 y 2.000 m. Cada 5.000 km.", "fuente": f"{MAN}, pp. 40-41. <span class=\"esq-s-ok\">Seguro</span>"},
  {"que": "Filtro de gasolina", "cuando": "Límpialo en el servicio de los 500 km y luego cada <b>5.000 km</b>; si llega mugre a la taza, antes.", "fuente": f"{MAN}, tabla (p. 41). <span class=\"esq-s-ok\">Seguro</span>"},
  {"que": "Choke del carburador", "cuando": "Revisa que la leva suba y vuelva completa cada <b>5.000 km</b>.", "fuente": f"{MAN}, tabla (p. 41). <span class=\"esq-s-ok\">Seguro</span>"}]
d["pendientes"] = ["Número de los chiclés de alta y de baja y nivel de la flota: manual de servicio (el catálogo no los da).",
  "Cómo enriquece la leva 37 por dentro y para qué sirven el buje 22 y el o-ring 36: el plano no lo muestra.",
  "Los tornillos de la taza no tienen fila en la tabla del catálogo (vendrían con el cuerpo).",
  "Contenido del carburador completo (kit 1): aprox., todas las piezas menos mangueras y abrazaderas.",
  "El grifo de gasolina (en un costado del carburador, manual p. 25) y el múltiple van en otras figuras."]
guardar(L, d)
subprocess.run([PY, os.path.join(M, "plantillas_ficha.py"), os.path.join(M, "datos", L + ".json"), "--hermana", "sport100-carburador", "--escribir"], capture_output=True)
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
cat_de(d, e, f"Nombre, código y cantidad: {CAT}.")
F = lambda r, **k: ficha(d, r, **k)
OK = {"que": "ok", "sirve": "ap"}
F("6", nombre="Soporte de la aguja", que="La pieza que el catálogo llama «pin»: va dentro de la [[9|cortina]] y aprieta la [[8|aguja]] en su sitio.")
F("7", nombre="Pin de seguridad de la aguja", que="El seguro que va en una de las ranuras de la [[8|aguja]].", sirve="Fija la altura de la aguja: cambiarlo de ranura cambia la mezcla a media aceleración.")
F("18", nombre="Difusor", que="El tubo de latón con agujeros por donde sube la gasolina del chiclé de alta; en él entra la punta de la [[8|aguja]].")
F("19", nombre="Base del chiclé de alta", que="La pieza roscada que el catálogo llama «boquerel»: une el [[20|chiclé de alta]] con el [[18|difusor]].")
F("20", nombre="Chiclé de alta", que="El chiclé grande, abajo del [[19|boquerel]]: mide la gasolina a media y alta aceleración. Su número no lo da el catálogo.")
F("21", nombre="Boquerel de baja", que="El chiclé fino del ralentí. Su número no lo da el catálogo.")
F("2", nombre="Manguera de la tapa", que="El tubo de caucho que sale de la [[3|tapa]] y guía el cable del acelerador.", sirve="Protege el cable a la entrada de la tapa y no deja entrar agua ni polvo a la cortina.",
  sintomas=["Acelerador duro o que no vuelve bien después de lavar la moto."], fallas=[["desgaste", "El caucho se reseca y se raja con el sol y el calor."]], decision="cambia",
  porque="Rajada o suelta, va nueva: es barata.", dif="basico", cuando="Revísala cada vez que quites la tapa o cambies el cable.",
  arrastra=["Manguera rajada → entra agua → la [[9|cortina]] se pega y el acelerador no vuelve."], certezaDe=OK)
F("4", nombre="Empaque de la tapa", que="El anillo que sella la [[3|tapa]] sobre la torre del cuerpo.", sirve="No deja entrar agua ni aire falso por arriba de la cortina.",
  sintomas=["Entra agua a la torre de la cortina.", "La tapa queda floja aunque esté apretada."], fallas=[["edad", "Se aplasta y se endurece con el calor."]], decision="cambia",
  porque="Si está aplastado, roto o duro, va nuevo cuando abras la tapa.", dif="basico", cuando="Revísalo cada vez que quites la tapa.",
  arrastra=["Empaque aplastado → entra agua → la [[9|cortina]] se oxida y se pega."], certezaDe=OK)
F("14", nombre="Resorte del tornillo del ralentí", que="El resorte que va en el [[13|tornillo del ralentí]].", sirve="Frena el tornillo para que no se mueva con la vibración.",
  sintomas=["El ralentí se desajusta solo al poco tiempo."], fallas=[["edad", "Se vence o se oxida y deja de frenar el tornillo."]], decision="reutiliza",
  porque="Se reutiliza si frena firme; si está vencido u oxidado, va nuevo.", dif="taller", cuando="Míralo cada vez que saques el tornillo del ralentí.",
  arrastra=["Resorte vencido → el [[13|tornillo]] se corre → el ralentí cambia solo."], certezaDe=OK)
F("16", nombre="Abrazadera de la manguera del cuerpo", que="La abrazadera que aprieta la [[17|manguera]] en la boquilla del cuerpo.", sirve="No deja que la manguera se salga con la vibración.",
  sintomas=["La manguera del cuerpo está suelta o se sale."], fallas=[["desgaste", "Pierde tensión con el calor."]], decision="reutiliza",
  porque="Si aprieta firme, se vuelve a poner; si quedó abierta, va nueva.", dif="basico", cuando="Revísala cada vez que sueltes la manguera.",
  arrastra=["Abrazadera floja → la [[17|manguera]] se sale."], certezaDe=OK)
F("17", nombre="Manguera del cuerpo", que="La manguera que sale de la boquilla del [[10|cuerpo]] hacia abajo.", sirve="Deja respirar el carburador y saca lejos del motor lo que sobre (por el plano, aprox.).", certezaDe={"que": "ok", "sirve": "ap"})
F("22", nombre="Buje del carburador", que="El buje en forma de copa que va en el [[10|cuerpo]], junto a los chiclés (su lugar exacto, por el plano).", sirve="Tapa y asienta una pieza del cuerpo; su función exacta no la muestra el plano.",
  sintomas=["Falta o está roto al desarmar."], fallas=[["edad", "Se endurece o se raja con los años."]], decision="cambia", porque="Si está roto o falta, va nuevo: es barato.",
  dif="taller", cuando="Míralo cada vez que desarmes el carburador.", arrastra=["Buje roto → puede entrar aire falso o mugre al cuerpo."], certezaDe={"que": "ap", "sirve": "ap"})
F("27", nombre="Taza del carburador", que="El vaso de abajo donde se guarda la gasolina; adentro van la [[25|flota]] y su [[24|aguja]], y en su base, el [[32|filtro]].")
F("30", nombre="O-ring de arriba del filtro", que="El anillo de caucho que va arriba del [[32|filtro]], contra la [[27|taza]].", sirve="Sella el filtro en su asiento para que la gasolina no pase por un lado.",
  sintomas=["Gotea gasolina por el tapón del filtro."], fallas=[["edad", "Se endurece y se aplasta con la gasolina."]], decision="cambia",
  porque="Si está aplastado, duro o roto, va nuevo cuando saques el filtro.", dif="basico", cuando="Revísalo cada vez que limpies el filtro.",
  arrastra=["O-ring aplastado → la mugre pasa por un lado del [[32|filtro]] → se tapan los chiclés."], certezaDe=OK)
F("31", nombre="O-ring del tapón del filtro", que="El anillo de caucho que sella el [[33|tapón]] contra la base de la [[27|taza]].", sirve="No deja gotear la gasolina por el tapón.",
  sintomas=["Gotea gasolina por el tapón de la taza."], fallas=[["edad", "Se endurece y se aplasta con la gasolina."]], decision="cambia",
  porque="Si está aplastado, duro o roto, va nuevo cuando saques el tapón.", dif="basico", cuando="Revísalo cada vez que limpies el filtro.",
  arrastra=["O-ring duro → gotea gasolina sobre el motor caliente: riesgo de incendio."], certezaDe=OK)
F("32", nombre="Filtro de gasolina", que="La malla fina que va en la base de la [[27|taza]], debajo de su [[33|tapón]].", sirve="Atrapa la mugre de la gasolina para que no tape los chiclés.",
  sintomas=["La moto se apaga o pierde fuerza a media aceleración.", "El ralentí se cae y hay mugre al fondo de la taza."], fallas=[["mugre", "Se tapa con óxido del tanque y mugre de la gasolina."], ["desgaste", "La malla se rompe y deja pasar la mugre."]],
  decision="repara", porque="Se lava con gasolina limpia y aire; si la malla está rota, va nuevo.", dif="basico",
  cuando="Límpialo a los 500 km y luego cada 5.000 km (manual, p. 41).", arrastra=["Filtro tapado → llega poca gasolina a los chiclés → la moto se apaga al acelerar."], certezaDe=OK)
F("33", nombre="Tapón del filtro", que="El tapón roscado de la base de la [[27|taza]] que guarda el [[32|filtro]].", sirve="Cierra la taza por abajo y deja sacar el filtro para limpiarlo.",
  sintomas=["Gotea gasolina por la base de la taza."], fallas=[["rosca", "Apretado de más, daña la rosca blanda de la taza."]], decision="reutiliza",
  porque="Se reutiliza si la rosca está sana; apriétalo suave a mano y un poco más con la llave.", dif="basico", cuando="Quítalo cada vez que limpies el filtro.",
  arrastra=["Tapón flojo → gotea gasolina sobre el motor: riesgo de incendio."], certezaDe=OK)
F("36", nombre="O-ring de la leva del choke", que="El anillo de caucho entre la [[37|leva del choke]] y el carburador.", sirve="Sella el eje de la leva para que no entre aire falso (por el plano, aprox.).",
  sintomas=["Ralentí inestable que no se corrige con la aguja del aire."], fallas=[["edad", "Se endurece y se aplasta."]], decision="cambia",
  porque="Si está duro o aplastado, va nuevo cuando saques la leva.", dif="taller", cuando="Revísalo cada vez que saques la leva.",
  arrastra=["O-ring duro → entra aire falso → ralentí que sube y baja."], certezaDe={"que": "ok", "sirve": "ap"})
F("37", nombre="Leva del choke", que="La palanca del carburador donde llega el cable del choke; va atornillada con dos [[39|tornillos]]. La palanca que mueves está en el comando izquierdo.",
  sirve="Al subir la palanca del manubrio (ON), el cable mueve esta leva y la mezcla se enriquece para prender en frío; al bajarla (OFF), vuelve a la normal.",
  sintomas=["La moto no prende en frío aunque subas el choke.", "Humo negro y más consumo con el choke abajo."], fallas=[["traba", "El cable se pega o queda sin juego y la leva no llega a ON o no vuelve a OFF."], ["mugre", "Se traba con mugre y óxido."]],
  decision="reutiliza", porque="Se limpia y se reutiliza si se mueve suave; si está partida o con juego, va nueva.", dif="taller",
  cuando="Revísala cada 5.000 km (manual, p. 41).", arrastra=["Leva que no vuelve → mezcla rica en caliente → bujía con hollín."], certezaDe={"que": "ok", "sirve": "ap"})
F("38", nombre="Arandelas de la leva", que="Las dos arandelas de 4 mm de los [[39|tornillos de la leva]].", sirve="Reparten el apriete para no marcar la leva.",
  sintomas=["Tornillo de la leva flojo."], fallas=[["falta", "Se pierden al desarmar."]], decision="reutiliza", porque="Se reutilizan si están planas; si faltan, van nuevas.",
  dif="taller", cuando="Míralas cada vez que saques la leva.", arrastra=["Sin arandela → el tornillo se afloja con la vibración."], certezaDe=OK)
F("39", nombre="Tornillos de la leva", que="Los dos tornillos de 4 × 12 mm que sujetan la [[37|leva del choke]].", sirve="Sujetan la leva al carburador.",
  sintomas=["La leva del choke está floja o con juego."], fallas=[["rosca", "Apretados de más barren la rosca blanda del carburador."]], decision="reutiliza",
  porque="Se reutilizan si la rosca y la cabeza están sanas; apriétalos suave.", dif="taller", cuando="Revísalos cada vez que saques la leva.",
  arrastra=["Tornillo flojo → la leva se mueve y entra aire falso por su [[36|o-ring]]."], certezaDe=OK)
F("40", nombre="Arandela de la aguja del aire", que="La arandela que va con el resorte de la [[11|aguja del aire]].", sirve="Asienta el resorte de la aguja del aire.")
F("12", nombre="Resorte de la aguja del aire", que="El resorte de la [[11|aguja del aire]].", sirve="Frena la aguja para que no se mueva con la vibración.")
F("11", nombre="Aguja del aire")
F("13", nombre="Tornillo del ralentí")
for f in d["fichas"].values():
    for c in f.get("certeza", []) or []:
        if isinstance(c, list) and len(c) > 1 and isinstance(c[1], str):
            c[1] = c[1].replace("TVS Sport 100", "Victory One MP").replace("Sport 100", "Victory One").replace("TVS", "Auteco")
guardar(L, d); final(L)
# página
H = open(os.path.join(M, "sport100-carburador.html"), encoding="utf8").read()
H = H.replace("datos/sport100-carburador", "datos/victory-carburador").replace("<title>Piloto carburador TVS Sport 100</title>", "<title>Piloto carburador Victory One MP</title>")
H = re.sub(r'(<meta name="description" content=")[^"]*"', r'\1Esquema piloto de TallerYa: carburador de la Victory One MP (figura 17: cortina, aguja, leva del choke, chiclés, flota, filtro y taza), armado, despiece animado, funcionamiento, fallas y mantenimiento."', H)
open(os.path.join(M, "victory-carburador.html"), "w", encoding="utf8").write(H)
# ---------- 1.ª validación: textos y separación ----------
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
AR = {"7": "Si el pin de seguridad se afloja → la [[8|aguja]] baja de ranura → la mezcla cambia a media aceleración.",
  "12": "Si el resorte se vence → la aguja del aire se corre con la vibración → la mezcla del ralentí cambia sola.",
  "18": "Si el difusor se ovala → mezcla rica, humo negro y bujía con hollín.",
  "17": "Si la manguera del cuerpo se tapa o se dobla → la taza no respira y la gasolina no baja pareja: la moto falla.",
  "35": "Si la manguera de drenaje se raja o se suelta → la gasolina cae sobre el motor caliente.",
  "34": "Si la abrazadera se afloja → la manguera gotea gasolina sobre el motor.",
  "2": "Si la manguera de la tapa se raja → entra agua → la [[9|cortina]] se pega y el acelerador no vuelve.",
  "16": "Si la abrazadera se afloja → la [[17|manguera]] se sale.",
  "14": "Si el resorte se vence → el [[13|tornillo]] se corre → el ralentí cambia solo."}
for r, t in AR.items(): d["fichas"][r]["arrastra"] = [t]
d["fichas"]["39"]["que"] = "Los dos tornillos de 4 × 12 mm (según el catálogo) que sujetan la [[37|leva del choke]]."
d["fichas"]["38"]["que"] = "Las dos arandelas de 4 mm (según el catálogo) de los [[39|tornillos de la leva]]."
d["fichas"]["22"]["que"] = "El buje en forma de copa que va en el [[10|cuerpo]], junto al chiclé y el boquerel (su lugar exacto, por el plano)."
d["fichas"]["32"]["sirve"] = "Atrapa la mugre de la gasolina para que no tape el chiclé ni el boquerel."
FU = "Motor frío, llave cerrada, sin chispas y un trapo debajo"
d["pasos"][0]["t"] = f"<b>Antes.</b> Afloja el cable del acelerador y suelta el del choke de la [[37|leva]]. {FU}. Saca la [[2|manguera]], la [[3|tapa]] y la [[9|cortina]] con su [[5|resorte]]. Al armar: acelerador que vuelve solo y que no gotee antes de prender."
d["pasos"][3]["t"] = f"<b>Fuera de la moto.</b> {FU}: vacía la taza por el [[29|drenaje]] y su [[35|manguera]] en un recipiente. Suelta la [[17|manguera del cuerpo]], el ducto y las tuercas; saca el [[15|o-ring]]. Al armar: o-ring nuevo y que no gotee antes de prender."
d["pasos"][4]["t"] = f"<b>Filtro.</b> {FU}. Desenrosca el [[33|tapón]] de la taza y saca el [[32|filtro]] con sus [[31|o-rings]]; lávalo con gasolina limpia. Al armar: o-rings sanos y que no gotee antes de prender."
d["pasos"][5]["t"] = f"<b>Taza.</b> {FU}: vacía lo que quede por el [[29|drenaje]]. Quita los tornillos de la [[27|taza]] y bájala con su [[26|empaque]]. Al armar: empaque nuevo y revisa que no gotee antes de prender."
P = {p["id"]: p for p in d["piezas"]}
P["37"]["et"] = [36, -30]; P["39"]["et"] = [50, 30]
guardar(L, d); final(L)
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
d["fichas"]["39"]["que"] = "Los dos tornillos que sujetan la [[37|leva del choke]] (la medida va en «Para pedirla»)."
d["fichas"]["38"]["que"] = "Las dos arandelas de los [[39|tornillos de la leva]] (la medida va en «Para pedirla»)."
for r in d["kits"]["1"]:
    f = d["fichas"].get(r)
    if f and "kit ref. 1" not in f.get("cat", ""): f["cat"] = f.get("cat", "") + " · también en el kit ref. 1 (carburador completo, PGC16100A2A00)"
for f in d["fichas"].values():
    if isinstance(f.get("arrastra"), list): f["arrastra"] = [t.replace("los chiclés", "el chiclé y el boquerel") for t in f["arrastra"]]
guardar(L, d); final(L)
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
d["pasos"][0]["t"] = f"<b>Antes.</b> Suelta los cables del acelerador y del choke ([[37|leva]]). {FU}. Saca la [[2|manguera]], la [[3|tapa]] y la [[9|cortina]] con su [[5|resorte]]. Al armar: acelerador que vuelve solo y que no gotee antes de prender."
d["pasos"][3]["t"] = f"<b>Fuera de la moto.</b> {FU}: vacía la taza por el [[29|drenaje]] y su [[35|manguera]]. Suelta la [[17|manguera del cuerpo]], el ducto y las tuercas; saca el [[15|o-ring]]. Al armar: o-ring nuevo y que no gotee antes de prender."
d["fichas"]["7"]["que"] = "El pin que va en una de las ranuras de la [[8|aguja]]."
for p in d["piezas"]:
    if p["id"] == "36": p["et"] = [-24, -28]
guardar(L, d); final(L)
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
for p in d["piezas"]:
    if p["id"] == "22": p.update(p={"x": 478, "y": 356, "r": 7, "ri": 3, "largo": 12, "eje": "vertical"}, anc=[478, 356], et=[-6, 40])
guardar(L, d); final(L)
# ---------- 1.ª revisión (3,0/3,5): 37 es el grifo de gasolina; filtro antes de bajar el carburador ----------
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
FU = "Motor frío, grifo en OFF, sin chispas y un trapo debajo"
P = {p["id"]: p for p in d["piezas"]}
P["37"].update(args=[512, 408], anc=[512, 408], et=[40, -20])
P["36"]["p"].update(x=498, y=408); P["36"].update(anc=[498, 408], et=[-20, -30])
P["38"]["p"].update(x=526, y=400); P["38"]["anc"] = [526, 400]
P["39"]["p"].update(x=530, y=400); P["39"].update(anc=[530, 416], et=[48, 24])
P["35"]["p"] = {"x": 512, "y": 420, "g": 6, "puntos": [[0, 0], [6, 22], [26, 44]]}; P["35"].update(anc=[524, 452], et=[30, 16])
P["34"].update(args=[512, 426, 7], anc=[519, 426], et=[-30, 30])
d["v2"]["grupos"] = [
  G("tapa", "Tapa, cortina y aguja", "Cortina", ["3", "2", "4", "5", "9", "8", "6", "7"], [0, 1], [470, 200]),
  G("grifo", "Grifo y manguera de gasolina", "Grifo", ["37", "36", "35"], [3, 4], [552, 440], torn=[{"nombre": "Tornillos y arandelas del grifo", "corto": "Tornillos", "ids": ["39", "38"], "cant": 4}, {"nombre": "Abrazadera de la manguera de gasolina", "corto": "Abrazadera", "ids": ["34"], "cant": 1}]),
  G("cuerpo", "Cuerpo, chiclés y mangueras", "Cuerpo", ["10", "15", "17", "22", "18", "19", "20", "21"], [3, 7], [300, 300],
    torn=[{"nombre": "Abrazadera de la manguera del cuerpo", "corto": "Abrazadera", "ids": ["16"], "cant": 1}]),
  G("taza", "Taza, flota y filtro", "Taza", ["27", "26", "25", "24", "23", "33", "31", "32", "30"], [2, 5, 6], [392, 452],
    torn=[{"nombre": "Tornillo de drenaje y su arandela", "corto": "Drenaje", "ids": ["29", "28"], "cant": 2}]),
  G("ajuste", "Tornillos de ajuste", "Ajuste", ["11", "13"], [8], [520, 262], torn=[{"nombre": "Resortes y arandela de los tornillos de ajuste", "corto": "Resortes", "ids": ["12", "14", "40"], "cant": 3}])]
d["ordenChips"] = ["3", "2", "4", "5", "9", "8", "6", "7", "37", "36", "35", "34", "39", "38", "10", "15", "17", "16", "22", "18", "19", "20", "21",
                   "27", "26", "25", "24", "23", "33", "31", "32", "30", "29", "28", "11", "12", "40", "13", "14"]
d["pasos"] = [
  paso(f"<b>Antes.</b> Da juego al cable del acelerador y suelta el del choke del cuerpo. {FU}. Saca la [[2|manguera]], la [[3|tapa]] y la [[9|cortina]] con su [[5|resorte]]. Al armar: acelerador que vuelve solo y que no gotee antes de prender.",
       {"2": [40, -130], "3": [0, -120], "4": [0, -96], "5": [-34, -59], "9": [0, -40]}),
  paso("<b>Aguja.</b> Con la cortina fuera, comprime su resorte y suelta el cable. Saca el [[6|soporte]] y la [[8|aguja]] con su [[7|pin de seguridad]]. Al armar: el pin en la misma ranura de la aguja.",
       {"6": [37, -164], "8": [89, -119], "7": [124, -140]}),
  paso(f"<b>Filtro, en la moto.</b> {FU}: vacía la taza por el [[29|drenaje]] en un recipiente. Desenrosca el [[33|tapón]] y saca el [[32|filtro]] y sus o-rings ([[30|arriba]] y [[31|del tapón]]). Al armar: que no gotee antes de prender.",
       {"30": [60, 140], "32": [60, 158], "31": [60, 172], "33": [60, 188]}),
  paso(f"<b>Fuera de la moto.</b> {FU}: aprieta la [[35|manguera de gasolina]] con una pinza y suéltala del grifo con su [[34|abrazadera]]. Suelta la [[17|manguera del cuerpo]] y el ducto, quita las tuercas y el [[15|o-ring]]. Al armar: o-ring nuevo, sin goteo.",
       {"35": [60, 110], "34": [60, 96], "17": [80, 40], "16": [80, 40], "15": [-32, -29]}),
  paso(f"<b>Grifo.</b> {FU}. En el banco, quita los dos [[39|tornillos]] con sus [[38|arandelas]] y saca el [[37|grifo]] con su [[36|o-ring]]. Al armar: o-ring nuevo y revisa que no gotee en ON ni en OFF antes de prender.",
       {"37": [80, 30], "36": [50, 30], "38": [110, 30], "39": [130, 30]}),
  paso(f"<b>Taza.</b> {FU}. Quita los tornillos de la [[27|taza]] y bájala con su [[26|empaque]] y su [[29|tornillo de drenaje]]. Al armar: empaque nuevo y revisa que no gotee antes de prender.",
       {"27": [0, 120], "26": [0, 62], "29": [80, 120], "28": [100, 120]}),
  paso("<b>Flota y aguja de corte.</b> Saca el [[23|pasador]] y levanta la [[25|flota]] con la [[24|aguja]] colgada. Mira la punta de la aguja: con un escalón o rayas no sella y la taza rebosa.",
       {"23": [-175, 126], "25": [-173, 51], "24": [-207, 59]}),
  paso("<b>Chiclés.</b> Desenrosca el [[20|chiclé de alta]], su [[19|base]], el [[18|difusor]] y el [[21|boquerel de baja]], y saca el [[22|buje]]. Límpialos con limpiador y aire, nunca con alambre: agranda el orificio.",
       {"20": [-112, 115], "19": [-147, 126], "18": [-209, 162], "21": [110, 150], "22": [150, 60]}),
  paso("<b>Ajuste.</b> Cierra la [[11|aguja del aire]] suave contando vueltas y sácala con su [[12|resorte]] y [[40|arandela]]; igual el [[13|tornillo]] y su [[14|resorte]]. Al armar: 1¼ vueltas en Medellín; ralentí 1.500 ± 100 rpm en caliente.",
       {"11": [-27, -7], "12": [-66, 12], "40": [-110, -30], "13": [71, 10], "14": [40, 24]})]
d["cadenas"][1]["p"][2] = ["17", "La gasolina que sobra sale por la [[17|manguera del cuerpo]] y puede caer sobre el motor caliente: riesgo de incendio."]
d["cadenas"][2] = {"t": "Grifo que no cierra", "p": [["37", "El [[37|grifo]] se gasta por dentro y ya no cierra en OFF."],
  ["24", "Con la moto parada la gasolina sigue llegando y, si la [[24|aguja de corte]] no sella del todo, la taza se llena de más."],
  ["17", "La taza rebosa por la [[17|manguera del cuerpo]]: charco y olor a gasolina donde parqueas; riesgo de incendio."]]}
fp = d["funciona"]["pasos"][0]
fp["t"] = fp["t"].replace("Abres la llave.", "Abres el grifo.").replace("La gasolina baja del tanque", "Con el [[37|grifo]] en ON, la gasolina baja del tanque")
d["cuando"][4] = {"que": "Grifo y mangueras de gasolina", "cuando": "Revisa que no goteen y que el grifo cierre a los 500 km y luego cada <b>5.000 km</b>. El choke, igual.", "fuente": f"{MAN}, tabla: línea de combustible y choke (p. 41). <span class=\"esq-s-ok\">Seguro</span>"}
d["cabeza"]["aviso"] = "Prototipo local. Dibujos propios de TallerYa; números de la fig. 17 del catálogo Auteco. La palanca del choke del manubrio y el múltiple van en otras figuras."
d["visor"]["titulo"] = "Carburador: cortina, aguja, chiclés, flota, filtro y grifo"
d["textos"]["laminaAria"] = "Dibujo de lado del carburador de la Victory One MP: paso del aire, torre de la cortina, taza con su grifo y su filtro, y tornillos de ajuste. Cada número abre la ficha de su pieza."
d["textoArmado"] = d["textoArmado"].replace("flota y filtro)", "flota y filtro; el grifo va en el costado de la taza)")
d["fuentes"]["seguro"][2] = f"Grifo de gasolina en un costado del carburador, con ON y OFF: {MAN}, p. 25. Choke con palanca en el comando izquierdo: p. 23."
d["fuentes"]["aproximado"][1] = "La pieza 37 el catálogo la nombra como leva del choke; por el plano (atornillada a la taza, con la boquilla de la manguera 35) y el manual (p. 25) es el grifo. La función del buje 22: por el plano."
d["pendientes"] = [x for x in d["pendientes"] if not x.startswith(("El grifo", "Cómo enriquece"))] + [
  "Pieza 37: el catálogo dice leva del choke y aquí va como grifo (plano y manual p. 25): confirmarlo en una moto. El choke de cable actúa en el cuerpo, sin repuesto propio en esta figura.",
  "Función exacta del buje 22: por el plano."]
F = lambda r, **k: ficha(d, r, **k)
F("37", nombre="Grifo de gasolina", que="La llave de la gasolina, atornillada al costado de la [[27|taza]] con dos [[39|tornillos]]; a su boquilla llega la [[35|manguera de gasolina]]. El catálogo lo nombra como leva del choke.",
  sirve="Abre (ON) o cierra (OFF) el paso de la gasolina del tanque al carburador (manual, p. 25).",
  sintomas=["Gotea gasolina por el grifo.", "Con el grifo en OFF la taza se sigue llenando y rebosa.", "La moto se apaga por falta de gasolina aunque haya en el tanque."],
  fallas=[["desgaste", "El sello de adentro se gasta y ya no cierra en OFF."], ["mugre", "Se tapa con mugre del tanque."]],
  decision="cambia", porque="Si gotea o no cierra, va nuevo: no se repara por dentro.", dif="taller",
  cuando="Revísalo a los 500 km y luego cada 5.000 km (manual, p. 41).", arrastra=["Grifo que no cierra → la taza rebosa con la moto parada → riesgo de incendio."], certezaDe={"que": "ap", "sirve": "ok"})
F("36", nombre="O-ring del grifo", que="El anillo de caucho entre el [[37|grifo]] y la [[27|taza]].", sirve="Sella la unión para que no gotee la gasolina.",
  sintomas=["Gotea gasolina por la unión del grifo con la taza."], fallas=[["edad", "Se endurece y se aplasta con la gasolina."]], decision="cambia",
  porque="Va nuevo cada vez que saques el grifo.", dif="taller", cuando="Cámbialo cada vez que saques el grifo.",
  arrastra=["O-ring duro → gotea gasolina sobre el motor caliente: riesgo de incendio."], certezaDe={"que": "ap", "sirve": "ap"})
F("38", nombre="Arandelas del grifo", que="Las dos arandelas de los [[39|tornillos del grifo]] (la medida va en «Para pedirla»).", sirve="Reparten el apriete para no marcar el grifo.",
  cuando="Míralas cada vez que saques el grifo.", sintomas=["Tornillo del grifo flojo."])
F("39", nombre="Tornillos del grifo", que="Los dos tornillos que sujetan el [[37|grifo]] a la taza (la medida va en «Para pedirla»).", sirve="Aprietan el grifo contra su [[36|o-ring]].",
  sintomas=["El grifo está flojo o gotea por la unión."], cuando="Revísalos cada vez que saques el grifo.",
  arrastra=["Tornillo flojo → el [[36|o-ring]] no aprieta y gotea gasolina."])
F("35", nombre="Manguera de gasolina", que="La manguera que baja del tanque y entra en la boquilla del [[37|grifo]].", sirve="Lleva la gasolina del tanque al carburador.",
  sintomas=["Olor a gasolina o gotas en la manguera.", "La moto se apaga por falta de gasolina."], fallas=[["edad", "Se reseca y se raja con el calor y los años."]], decision="cambia",
  porque="Rajada, dura o hinchada, va nueva.", dif="basico", cuando="Revísala a los 500 km y luego cada 5.000 km (manual, p. 41).",
  arrastra=["Si la manguera de gasolina se raja → gotea sobre el motor caliente: riesgo de incendio."], certezaDe={"que": "ap", "sirve": "ap"})
F("34", nombre="Abrazadera de la manguera de gasolina", que="La abrazadera que aprieta la [[35|manguera de gasolina]] en la boquilla del [[37|grifo]].", sirve="No deja que la manguera se salga ni gotee.",
  arrastra=["Si la abrazadera se afloja → la manguera gotea gasolina sobre el motor."])
F("28", nombre="Arandela del tornillo de drenaje", que="La arandela del [[29|tornillo de drenaje]].", sirve="Sella el tornillo para que la taza no gotee.")
F("30", sintomas=["Mugre al fondo de la taza o chiclés tapados aunque el filtro esté limpio."])
F("22", sirve="Tapa un conducto del cuerpo (aprox., por el plano).")
F("17", sirve="Deja respirar la taza y saca lejos del motor la gasolina que sobra si rebosa (aprox., por el plano).")
for f in d["fichas"].values():
    if isinstance(f.get("arrastra"), list): f["arrastra"] = [t.replace("a el chiclé", "al chiclé") for t in f["arrastra"]]
guardar(L, d); final(L)

d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
for p in d["piezas"]:
    if p["id"] == "37": p["et"] = [44, -38]
d["pasos"][0]["t"] = f"<b>Antes.</b> Afloja el cable del acelerador y suelta el del choke. {FU}. Saca la [[2|manguera]], la [[3|tapa]] y la [[9|cortina]] con su [[5|resorte]]. Al armar: acelerador que vuelve solo y sin goteo antes de prender."
d["pasos"][3]["t"] = f"<b>Fuera de la moto.</b> {FU}: pinza la [[35|manguera de gasolina]] y suéltala del grifo con su [[34|abrazadera]]. Suelta la [[17|manguera del cuerpo]], el ducto y las tuercas; saca el [[15|o-ring]]. Al armar: o-ring nuevo, sin goteo."
guardar(L, d); final(L)
# ---------- 2.ª revisión (3,5/3,5): 1½ vueltas (p. 40), tarjetitas heredadas, boquilla del grifo ----------
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
d = reemplazar(d, [("1¼ vueltas", "1½ vueltas"), ("1¼ (1.000-2.000 m)", "1½ (1.000-2.000 m)")])
F = lambda r, **k: ficha(d, r, **k)
F("35", corto="Lleva la gasolina del tanque al carburador. Es la manguera que baja del tanque y entra en la boquilla del grifo, al costado de la taza.")
F("34", corto="Aprieta la manguera de gasolina en la boquilla del grifo para que no se salga ni gotee. Es una abrazadera pequeña, al costado de la taza.")
F("17", corto=d["fichas"]["17"].get("corto", "").replace("que sale de la taza donde se guarda la gasolina", "que sale de la boquilla del cuerpo del carburador"))
d["fichas"]["39"]["fallas"] = [["rosca", "Apretados de más barren la rosca blanda de la taza."]]
F("37", decision="reutiliza")
F("22", que="El buje en forma de copa que va en el [[10|cuerpo]], junto al chiclé y el boquerel.")
d["pasos"][0]["t"] = f"<b>Antes.</b> Afloja el acelerador y suelta el cable del choke. {FU}. Saca la [[2|manguera]], la [[3|tapa]] con su [[4|empaque]], la [[9|cortina]] y su [[5|resorte]]. Al armar: acelerador que vuelve solo y sin goteo antes de prender."
d["pasos"][4]["t"] = d["pasos"][4]["t"].replace("En el banco, quita los dos", "Si gotea o no cierra, quita los dos")
d["pasos"][5]["t"] = d["pasos"][5]["t"].replace("y su [[29|tornillo de drenaje]].", "y su [[29|tornillo de drenaje]] con su [[28|arandela]].")
fp = d["funciona"]["pasos"][0]
fp["t"] = fp["t"].replace("la gasolina baja del tanque y entra por la [[24|aguja de corte]]", "la gasolina baja del tanque, pasa por el [[32|filtro]] y entra por la [[24|aguja de corte]]")
d["cadenas"][0]["p"][0] = ["10", "El agua pesa más que la gasolina: entra al carburador y se junta al fondo de la [[27|taza]], debajo del [[10|cuerpo]]."]
# dibujo: boquilla en el grifo y manguera que sube hacia el tanque
A = open(os.path.join(M, "datos", L + "-arte.js"), encoding="utf8").read()
A = A.replace('<circle cx="${x+22}" cy="${y-18}" r="3" fill="#15191b"/>${toque(x-14,y-26,42,40)}',
  '<circle cx="${x+22}" cy="${y-18}" r="3" fill="#15191b"/><rect x="${x+12}" y="${y+5}" width="12" height="6" rx="1.5" fill="url(#cbLaton)" stroke="#5a4313" stroke-width=".8"/>${toque(x-14,y-26,42,40)}')
open(os.path.join(M, "datos", L + "-arte.js"), "w", encoding="utf8").write(A)
P = {p["id"]: p for p in d["piezas"]}
P["38"]["p"].update(x=502, y=400); P["38"]["anc"] = [502, 400]
P["39"]["p"].update(x=504, y=400); P["39"].update(anc=[504, 416], et=[-44, 26])
P["17"]["p"]["puntos"] = [[0, 0], [24, 10], [36, 56], [30, 100]]
P["35"]["p"] = {"x": 534, "y": 416, "g": 6, "puntos": [[0, 0], [24, 8], [56, 6], [76, -30], [80, -80]]}; P["35"].update(anc=[610, 380], et=[24, -10])
d["piezas"] = [p for p in d["piezas"] if p["id"] != "34"]
i = [p["id"] for p in d["piezas"]].index("35")
d["piezas"].insert(i, {"id": "34", "n": "34", "comun": "abrazadera", "p": {"x": 542, "y": 418, "r": 5}, "anc": [542, 418], "et": [10, 34], "vis": "arm"})
guardar(L, d); final(L)

# 3.ª revisión (4,0/4,3): textos en datos/victory-carburador.hallazgos.json (los reaplica final); aquí el empaque 26 en singular
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
d["fichas"]["26"]["cuando"] = "Cámbialo cada vez que abras la taza."
d["fichas"]["26"]["fallas"][0][1] = "La gasolina lo hincha o lo endurece."
d["fichas"]["28"]["arrastra"] = ["Si la arandela del drenaje se vence → gotea gasolina sobre el motor caliente."]
guardar(L, d); final(L)

# 5.ª revisión (4,5/4,5 sin graves): ducto y tuercas con nombre (a mano por largo); la aguja entra en el difusor 18
d = json.load(open(os.path.join(M, "datos", L + ".json"), encoding="utf8"))
p3 = d["pasos"][3]
p3["t"] = p3["t"].replace("sin chispas y un trapo debajo: pinza la [[35|manguera de gasolina]] y suéltala del grifo", "sin chispas, trapo debajo: suelta la [[35|manguera de gasolina]] pinzada").replace("el ducto y las tuercas", "el ducto del filtro y las tuercas")
d["fichas"]["8"]["conecta"] = ["9", "18"]
guardar(L, d); final(L)
