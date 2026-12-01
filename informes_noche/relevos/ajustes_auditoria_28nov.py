"""Correcciones de la auditoría externa del 28-nov (orden de desarme y mecánica) sobre los JSON ya armados.

Idempotente: cada cambio comprueba si ya está hecho. Correr desde la raíz:
  venv/Scripts/python.exe informes_noche/relevos/ajustes_auditoria_28nov.py
Si una lámina se regenera con su script de armado, volver a correr este.
"""
import copy, json, pathlib, re, sys

M = pathlib.Path(__file__).resolve().parents[1] / "piloto-esquema" / "motor" / "datos"
VIS = lambda t: len(re.sub(r"\[\[[^|\]]+\|([^\]]+)\]\]", r"\1", re.sub(r"<[^>]+>", "", t)))


def cargar(l):
    return json.loads((M / f"{l}.json").read_text(encoding="utf-8"))


def guardar(l, D):
    for i, p in enumerate(D.get("pasos", [])):
        if VIS(p["t"]) > 250:
            print(f"  ⚠ {l} paso {i}: {VIS(p['t'])} caracteres")
    (M / f"{l}.json").write_text(json.dumps(D, ensure_ascii=False, indent=1), encoding="utf-8")
    print("ok", l)


def reordenar(D, orden):
    """orden = lista de índices viejos en el orden nuevo; ajusta v2.grupos[].pasos."""
    viejo = D["pasos"]
    D["pasos"] = [viejo[i] for i in orden]
    nuevo_de = {v: n for n, v in enumerate(orden)}
    for g in D["v2"]["grupos"]:
        g["pasos"] = sorted(nuevo_de[i] for i in g["pasos"])


def poner(D, i, inicio, texto):
    """Reemplaza el texto del paso i si todavía no empieza por `texto[:40]`."""
    assert D["pasos"][i]["t"].startswith(inicio) or D["pasos"][i]["t"] == texto, (i, D["pasos"][i]["t"][:60])
    D["pasos"][i]["t"] = texto


def suspension():
    l = "cb125f-suspension-trasera"; D = cargar(l)
    if D["pasos"][1]["t"].startswith("<b>Cadena"):
        reordenar(D, [0, 2, 1, 3, 4])
        gs = D["v2"]["grupos"]; i, j = [g["id"] for g in gs].index("cadena"), [g["id"] for g in gs].index("freno")
        gs[i], gs[j] = gs[j], gs[i]
    poner(D, 1, "<b>Brazo del freno", "<b>Brazo del freno.</b> Suelta la varilla del freno. En la tijera quita el [[14|pasador]], la [[11|tuerca]] y las arandelas, y saca el [[10|tornillo]] y el [[4|brazo]]: ya sale la rueda (fig. F-13-1). Al armar: pasador nuevo con las puntas dobladas; sin él, el freno se traba.")
    poner(D, 2, "<b>Cadena", "<b>Cadena.</b> Con la rueda afuera, abre el [[3|eslabón de unión]] con pinza y saca la [[2|cadena]]. Al armar: grapa con la punta cerrada hacia donde gira la cadena y holgura de 25-35 mm.")
    c = D["cuando"][0]
    c["cuando"] = "Cada <b>500 km</b>, como pide el manual (en el plan de TallerYa, 600 km para todas las motos)."
    c["fuente"] = ("Manual del propietario Honda CB125F Twister (español), cuadro de mantenimiento, p. 35-36, fila «Cadena de transmisión: cada 500 km»; "
                   "consultado el 14-nov-2026 <span class=\"esq-s-ok\">Seguro</span>")
    guardar(l, D)


def nkd_freno():
    l = "nkd-freno"; D = cargar(l)
    if D["pasos"][1]["t"].startswith("<b>Unión en el cáliper"):
        reordenar(D, [0, 2, 3, 1, 4, 5, 6, 7, 8])
    poner(D, 1, "<b>Cáliper", "<b>Cáliper.</b> Saca los dos tornillos que lo sujetan a la barra y sácalo del disco con la manguera puesta: déjalo colgando sin estirarla. No aprietes la manigueta con el cáliper fuera: sacarías el pistón.")
    poner(D, 3, "<b>Unión en el cáliper", "<b>Unión en el cáliper.</b> Solo si cambias la manguera o el cáliper. Trapo sobre la pintura y saca el líquido del depósito con una jeringa. Afloja la unión y sácala con sus dos arandelas de cobre (van nuevas).")
    f = D["funciona"]["pasos"][1]
    f["t"] = f["t"].replace(" Si pisas el pedal, el cable del freno combinado jala la misma bomba.", "")
    D["fichas"]["7"]["cuando"] = "Límpialo en cada cambio de pastillas. Al cambiar el líquido, mira si fuga o si el pistón no regresa: los sellos no se venden aparte."
    guardar(l, D)
    a = M / "nkd-freno-arte.js"; s = a.read_text(encoding="utf-8")
    s2 = s.replace('data-ym="68">DOT 3/4<', 'data-ym="68">líquido<').replace(">DOT 3/4</text>", ">DOT</text>")
    if s2 != s: a.write_text(s2, encoding="utf-8"); print("ok arte nkd-freno (rótulos DOT)")


def cb_freno():
    l = "cb125f-freno"; D = cargar(l)
    ids = [p["id"] for p in D["piezas"]]
    for base in ("10", "9"):
        if base + "b" not in ids:
            p = copy.deepcopy(next(x for x in D["piezas"] if x["id"] == base))
            p["id"] = base + "b"; p["anc"] = [p["anc"][0] + 8, p["anc"][1] + 26]
            if "p" in p: p["p"] = dict(p["p"], y=p["p"]["y"] + 26, x=p["p"]["x"] + 8)
            if "args" in p: pass
            p["et"] = [p["et"][0] + 60, p["et"][1]]
            D["piezas"].insert(ids.index(base) + 1, p); ids = [x["id"] for x in D["piezas"]]
    g = next(g for g in D["v2"]["grupos"] if g["id"] == "pastillas")
    for x in ("10b", "9b"):
        if x not in g["piezas"]: g["piezas"].append(x)
    D["pasos"][2]["m"].setdefault("9b", [-300, -159])
    D["pasos"][3]["m"].setdefault("10b", [-222, -86])
    poner(D, 2, "<b>Tapón", "<b>Tapones de los pasadores.</b> Desenrosca los dos con la herramienta que calce en su cabeza. Guárdalos donde no se pierdan.")
    poner(D, 3, "<b>Pasador", "<b>Pasadores de las pastillas.</b> Saca los dos: sostienen las pastillas y, al salir el segundo, caen. Si alguno está oxidado o doblado, va nuevo.")
    guardar(l, D)


def cb_clutch():
    l = "cb125f-clutch"; D = cargar(l)
    D["pasos"][4]["m"]["13"] = [-140, -101]   # entre la campana (-178) y la placa de presión (-103), como dice el texto
    D["pasos"][4]["m"]["2"] = [-225, -162]    # la guía va dentro de la campana: sale por detrás de ella
    t = D["pasos"][3]["t"]
    D["pasos"][3]["t"] = t.replace("Anota o fotografía el orden en que salen los discos.", "Orden del plano: tipo B en los extremos y un separador entre cada par.")
    D["pendientes"] = [p for p in D["pendientes"] if "detrás de la campana" not in p]
    D["pendientes"] = [("Orden de los discos tomado del plano E-6-1 (5-6-4-6-4-6-5: los tipo B en los extremos), aprox.; confirmar con el manual de servicio."
                        if p.startswith("Confirmar con el manual de servicio el orden interno") else p) for p in D["pendientes"]]
    ap = D["fuentes"]["aproximado"]
    D["fuentes"]["aproximado"] = [a.replace("guía y arandela de 17 mm detrás de la campana", "guía detrás de la campana y arandela de 17 mm entre la campana y la placa de presión") for a in ap]
    for n in ("4", "5"):
        f = D["fichas"][n]
        if "extremos" not in f.get("que", ""):
            f["que"] = f["que"].rstrip() + (" Según el plano van los dos en los extremos del paquete (aprox.)." if n == "5" else " Según el plano van los dos en el medio, entre separadores (aprox.).")
    guardar(l, D)


def cb_culata():
    l = "cb125f-culata"; D = cargar(l)
    if "Distribución" in D["pasos"][2]["t"]:
        return print("ya (29-nov)", l)
    poner(D, 2, "<b>Tuercas de la culata", "<b>Tuercas de la culata.</b> En frío, quita la tapa de la culata (fig. E-1-1) y pon el PMS de compresión (marca T del volante y la del piñón alineadas). Luego afloja en cruz y en 2-3 pasadas las 4 tuercas y quita los tornillos del portalevas y la placa.")
    poner(D, 3, "<b>Portalevas", "<b>Portalevas.</b> Afloja el tensor, suelta el piñón del árbol de levas y amarra la cadena con alambre: que no caiga al cárter. Saca el [[5|portalevas]]. Al armar: marcas alineadas, tuercas al torque del manual de servicio y dos vueltas a mano para comprobarlas.")
    guardar(l, D)


def cb_horquilla():
    l = "cb125f-horquilla"; D = cargar(l)
    poner(D, 0, "<b>Barra fuera", "<b>Barra fuera de la moto.</b> Rueda delantera al aire con elevador bajo el chasis. Quita la rueda, la pinza y el guardabarros. Suelta la [[18|pinza de la manguera]] y afloja el perno de la tijera de arriba; el de abajo sigue apretado y frena la barra.")
    poner(D, 1, "<b>Tapón", "<b>Tapón.</b> Aflójalo unas vueltas; luego afloja el perno de la tijera de abajo, saca la barra y termina de soltarlo en una prensa con mordazas blandas. Sujétalo al final: el resorte lo empuja. Al armar: [[17|o-ring]] nuevo.")
    poner(D, 3, "<b>Tornillo allen", "<b>Tornillo allen del fondo.</b> Aflójalo. Si el [[8|asiento]] gira con él, pon un momento el resorte y el tapón para frenarlo, o sujétalo desde arriba con la herramienta de taller. Al armar: [[14|arandela]] nueva, traba roscas y torque del manual de servicio.")
    poner(D, 6, "<b>Limpieza", "<b>Limpieza y la otra barra.</b> Lava todo, revisa que la barra esté recta y repite en la derecha. Al armar: mismo aceite y nivel en las dos, misma altura, tijera al torque del manual de servicio, eje a 59 N·m y prueba los frenos quieto antes de rodar.")
    guardar(l, D)


def nmax_horquilla():
    l = "nmax-horquilla"; D = cargar(l)
    poner(D, 3, "<b>Tornillo allen", "<b>Tornillo allen del fondo.</b> Aflójalo. Si el [[8|amortiguador]] gira con él, sujétalo desde arriba con la herramienta de taller (mango en T). Al armar: [[12|empaque]] nuevo, traba roscas y torque del manual de servicio.")
    for n in ("10", "26"):
        D["fichas"][n]["que"] = D["fichas"][n]["que"].replace("del amortiguador del amortiguador", "del amortiguador")
    guardar(l, D)


def boxer():
    l = "boxer-carburador"; D = cargar(l)
    c0, c1 = D["cuando"][0], D["cuando"][1]
    c0["cuando"] = "El manual de la CT 100 de India (otra versión) dice cada <b>15.000 km</b>; con el polvo de la ciudad, límpialo antes y cámbialo si está roto o empapado."
    c1["cuando"] = "Límpiala y calibra cada <b>10.000 km</b> y cámbiala a los <b>30.000 km</b> (manual de la CT 100 de India, otra versión); antes, si la moto prende mal."
    guardar(l, D)


def apache():
    l = "apache-clutch"; D = cargar(l)
    # «antibrinco» parece parte del slipper: aclarar que es el resorte de la arandela de juego y no la rampa antirrebote
    for n in ("8", "9"):
        f = D["fichas"][n]
        if "No es el slipper" not in f.get("que", ""):
            f["que"] = f["que"].rstrip() + " No es el slipper: el antirrebote lo hacen las rampas entre la [[12|manzana]] y la [[4|placa de presión]]."
    guardar(l, D)


for fn in (suspension, nkd_freno, cb_freno, cb_clutch, cb_culata, cb_horquilla, nmax_horquilla, boxer, apache):
    try:
        fn()
    except AssertionError as e:
        print("✗", fn.__name__, e)
