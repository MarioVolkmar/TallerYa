"""Ajustes a mano de las revisoras integradas del 30-nov (nkd-freno, nkd-transmision, akt-embrague).
Las láminas del 16-nov no tienen script de armado: este script edita su JSON una sola vez (idempotente)."""
import json, pathlib
M = pathlib.Path(__file__).resolve().parents[2] / "piloto-esquema" / "motor"

def cargar(l): return json.loads((M / "datos" / f"{l}.json").read_text(encoding="utf-8"))
def guardar(l, d): (M / "datos" / f"{l}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")

# --- nkd-freno: el recuadro del kit ref. 1 encierra también el interruptor (4); cable 9 con un solo nombre
l = "nkd-freno"; D = cargar(l)
k = D["kits"]["1"]
if "4" not in k: k.insert(2, "4")
c = D["fichas"]["4"]["cat"]
if "kit ref. 1" not in c:
    D["fichas"]["4"]["cat"] = c + " · también en el kit ref. 1 (Sistema De Freno Delantero Cto 125NKD CBS, 291410316-0001)"
D["pendientes"] = [p for p in D.get("pendientes", []) if "interruptor" not in p.lower() or "kit" not in p.lower()]
for g in D["v2"]["grupos"]:
    if g["id"] == "cable" and "CBS" in g["nombre"]: g["nombre"] = "Cable del freno combinado"; g["corto"] = "Cable combinado"
# la regla pide soltar el cable en la primera frase: la condición va al final; «CBS» no va en «Cómo funciona»
D["pasos"][0]["t"] = D["pasos"][0]["t"].replace("Solo si cambias la bomba o el cable: afloja", "Afloja").replace(
    "Anota por dónde pasa en el chasis.", "Solo hace falta si cambias la bomba o el cable; anota por dónde pasa.")
fp = D["funciona"]["pasos"][1]
fp["t"] = fp["t"].replace("el cable del CBS jala", "el cable del pedal jala")
guardar(l, D); print("ok", l)

# --- nkd-transmision: la ref. 7 es el tornillo del brazo de torque (oreja de abajo del portabandas)
l = "nkd-transmision"; D = cargar(l)
for p in D["piezas"]:
    if p.get("id") == "7":
        p["p"]["x"], p["p"]["y"] = 646, 256; p["anc"] = [646, 256]; p["et"] = [26, 8]
f = D["fichas"]["7"]
f["sirve"] = "Mantiene quieto el portabandas para que no gire con la rueda al frenar."
f["sintomas"] = ["Golpe o clac atrás al frenar.", "Pedal que cambia de altura."]
f["arrastra"] = ["Tornillo flojo → el [[3|portabandas]] gira y el freno se traba de golpe."]
D.setdefault("sujeta", {})["7"] = ["3"]
D["pasos"][1]["m"]["7"] = [60, 70]
D["pasos"][4]["m"].pop("7", None)
for g in D["v2"]["grupos"]:
    if g["id"] == "freno":
        g["torn"] = [t for t in g["torn"] if "7" not in t["ids"]]
        g.pop("marca", None)   # el freno queda detrás de la rueda en el armado: sin píldora flotante
    if g["id"] == "eje" and not any("7" in t["ids"] for t in g["torn"]):
        g["torn"].insert(0, {"nombre": "Tornillo del brazo de torque", "corto": "Tornillo", "ids": ["7"], "cant": 1})
# el freno de tambor queda dentro de la campana: se junta con el grupo de la rueda (la píldora no flota)
G = D["v2"]["grupos"]; fr = next((g for g in G if g["id"] == "freno"), None); ru = next(g for g in G if g["id"] == "rueda")
if fr:
    ru["piezas"] = fr["piezas"] + [p for p in ru["piezas"] if p not in fr["piezas"]]
    ru["torn"] = fr["torn"] + ru["torn"]; ru["pasos"] = sorted(set(fr["pasos"] + ru["pasos"]))
    ru["nombre"] = "Rueda y freno de tambor"; ru["corto"] = "Rueda y freno"
    G.remove(fr)
guardar(l, D); print("ok", l)

# --- 2.ª ronda (30-nov)
l = "nkd-freno"; D = cargar(l)
for g in D["v2"]["grupos"]:
    if g["id"] == "cable": g["nombre"] = "Cable del freno combinado"; g["corto"] = "Cable combinado"
guardar(l, D); print("ok 2", l)
l = "nkd-transmision"; D = cargar(l)
f = D["fichas"]
f["1"]["que"] = f["1"]["que"].replace("y la [[12|campana]], y se cierra", "la [[12|campana]] y el [[3|portabandas]], y se cierra")
f["7"]["conecta"] = [c for c in f["7"]["conecta"] if c != "5"]
guardar(l, D); print("ok 2", l)
l = "akt-embrague"; D = cargar(l)
f = D["fichas"]
for k, v in (("3", "8"), ("8", "3"), ("14", "4")):
    if v not in f[k]["conecta"]: f[k]["conecta"].append(v)
for p in D["piezas"]:
    if p.get("id") == "5": p["et"] = [-40, 48]   # separa las marcas 5 y 9 en el armado transparente
guardar(l, D); print("ok 2", l)
# el validador exige que el km del «Cuándo» esté en garaje/intervalos (no se agregan tareas ahí): la cifra va en la fuente y a pendientes
c0 = D["cuando"][0]
for k in ("cuando", "plazo"):
    if isinstance(c0.get(k), str): c0[k] = c0[k].replace("Cada 2.000 a 2.500 km", "Según el plan de tu moto (km aproximados)")
pend = "Aceite: el manual del propietario (p. 43, impresa 41) dice cada 2.000 a 2.500 km; garaje/intervalos/akt_nkd_125.json lo tiene sin km (llenarlo allí)."
if pend not in D.setdefault("pendientes", []): D["pendientes"].append(pend)
guardar(l, D); print("ok 3", l)
l = "nkd-freno"; D = cargar(l)
D["pasos"][8]["t"] = D["pasos"][8]["t"].replace("ya estén puestos; prueba los frenos con la moto quieta antes de rodar.", "estén puestos; antes de rodar, hay que probar los frenos con la moto quieta.")
guardar(l, D); print("ok 3", l)
# --- 3.ª ronda
l = "nkd-transmision"; D = cargar(l)
if "7" not in D["fichas"]["3"]["conecta"]: D["fichas"]["3"]["conecta"].append("7")
guardar(l, D); print("ok 4", l)
l = "nkd-freno"; D = cargar(l)
D["pasos"][5]["t"] = D["pasos"][5]["t"].replace("Al armar, por las mismas guías, sin torcerla ni que roce al girar el manubrio.", "Con grietas o inflada, va nueva. Al armar, por sus guías, sin que roce al girar el manubrio.")
guardar(l, D); print("ok 4", l, len(D["pasos"][5]["t"]))
