import json, re, subprocess, sys
M = r"C:\dev\TallerYa\informes_noche\piloto-esquema\motor"
L = "crypton-horquilla"
d = json.load(open(f"{M}/datos/{L}.remap.json", encoding="utf-8"))
e = json.load(open(f"{M}/datos/{L}.esqueleto.json", encoding="utf-8"))
CAT = "catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 21"

# ---------- cabeza y textos ----------
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · fig. 21",
               "titulo": "Horquilla delantera · Yamaha Crypton FI 115",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la fig. 21 del catálogo de partes (BF24, 2019)."}
d["visor"] = {"titulo": "Horquilla delantera: barras, resortes, retenes y tija", "sub": "Fig. 21 · 21 números · dibujo TallerYa"}
d["textos"]["laminaAria"] = "Dibujo de las dos barras de la horquilla delantera del Crypton FI 115, vistas de frente, con la tija inferior que las sujeta: barra cromada, botella, tapón y retenes. Cada número abre la ficha de su pieza."
d["textos"]["introCuando"] = "Qué revisar y cuándo, según el manual del propietario, el de taller y la práctica de taller."
d["pie"] = "TallerYa · piloto del esquema · horquilla Crypton FI 115 · 28-nov-2026 · solo local"
d["textoArmado"] = "<b>Armado, fuera de la moto.</b> Las dos barras con la tija inferior que las sujeta: la cromada entra en la botella de aluminio. Lo de adentro (resorte, amortiguador, retén) no se ve: elige «Transparente» o tócalo en la lista."
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades y códigos de las 21 referencias: {CAT}.",
               "Aceite 10W, 65,0 cm³ por barra y nivel 99 mm; tornillo del amortiguador 23 N·m con traba roscas; resorte libre 312,3 mm (límite 306,0); pernos de la tija 7 N·m (arriba) y 53 N·m (abajo): manual de taller Crypton FI 115, cap. 6 «Horquilla delantera» (págs. 6-41 a 6-49).",
               "Cambio del aceite de la horquilla cada 20.000 km: manual del propietario Crypton FI (cuadro de mantenimiento)."],
    "aproximado": ["Vista de frente, con las barras verticales: proporciones a ojo; el arte parte de otra lámina de horquilla del piloto, adaptada a esta figura.",
                   "Recorrido en mm de «Cómo funciona» y fallas: práctica de taller."],
    "lista": [CAT.capitalize() + ".", "Manual de taller Yamaha Crypton FI 115 (traducción), cap. 6.", "Manual del propietario Yamaha Crypton FI (BF2)."]}
d["encuadreArmado"] = [0, 25, 780, 607]

d.update({"moto": "Yamaha Crypton FI 115 (BF24)", "catalogo": "crypton-bf24", "figura": 21, "intervalos": "yamaha_crypton_fi_115"})
# ---------- piezas ----------
P = {p["id"]: p for p in d["piezas"]}
for x in ("x6", "x18", "x19"):
    P.pop(x, None)
P["21"] = {"id": "21", "n": "21", "comun": "seguro", "p": {"x": 220, "y": 88, "r": 15, "eje": "vertical"},
           "anc": [236, 86], "et": [34, -14], "vis": "exp", "oculto": True}
P["3"] = {"id": "3", "n": "3", "comun": "reten", "p": {"x": 560, "y": 350, "r": 20, "eje": "vertical"},
          "anc": [580, 352], "et": [30, 10], "vis": "exp", "oculto": True}
P["4"] = {"id": "4", "n": "4", "comun": "seguro", "p": {"x": 560, "y": 340, "r": 18, "eje": "vertical"},
          "anc": [578, 338], "et": [30, -10], "vis": "exp", "oculto": True}
P["16"] = {"id": "16", "n": "16", "arte": "arteTija", "args": [390, 215], "anc": [390, 238], "et": [0, 34], "vis": "arm"}
P["17"] = {"id": "17", "n": "17", "comun": "rodamiento", "p": {"x": 390, "y": 196, "r": 17, "ri": 9, "ancho": 6, "eje": "vertical"},
           "anc": [407, 194], "et": [36, -16], "vis": "exp"}
P["18"] = {"id": "18", "n": "18", "comun": "tornillo", "p": {"x": 186, "y": 215, "cabeza": 7, "brida": 0, "largo": 30, "d": 8, "eje": "horizontal", "copias": [[408, 0]]},
           "anc": [182, 215], "et": [-36, 0], "vis": "arm"}
def espejo(src, nid):
    q = json.loads(json.dumps(P[src])); q["id"] = q["n"] = nid
    q["args"][0] += 340; q["anc"][0] += 340; return q
P["3"] = espejo("6", "3"); P["4"] = espejo("7", "4")
orden = ["8a", "5", "2", "14", "15", "9", "10", "11", "19", "20", "21", "7", "6", "4", "3", "8b", "16", "17", "12", "13", "18"]
P["11"]["et"] = [-40, 22]; P["2"]["anc"] = [592, 520]; P["8a"]["anc"] = [220, 160]; P["8b"]["anc"] = [560, 160]
d["piezas"] = [P[i] for i in orden]

d["refsFigura"] = [str(i) for i in range(1, 22)]
d["ordenChips"] = [str(i) for i in range(2, 22)]
d["ocultas"] = ["15", "11", "10", "9", "6", "7", "12", "20", "21", "3", "4"]
d["sujeta"] = {"21": ["19"], "19": ["15"], "13": ["9"], "7": ["6"], "4": ["3"], "18": ["8a", "8b"]}
d["kits"] = {"1": [str(i) for i in range(2, 16)] + ["19", "20", "21"]}
d.pop("carcasas", None)
d["carcasas"] = [{"id": "8a", "transparente": 0.3, "rayosx": 0.2}, {"id": "5", "transparente": 0.3, "rayosx": 0.2}]

# ---------- grupos ----------
d["v2"]["grupos"] = [
    {"id": "tapon", "nombre": "Tapón, seguro y resorte", "corto": "Tapón", "piezas": ["21", "19", "20", "15"], "torn": [], "pasos": [1, 2], "marca": [300, 112]},
    {"id": "barra", "nombre": "Barra, botella y retén", "corto": "Barra", "piezas": ["8a", "8b", "5", "14", "7", "6"], "torn": [], "pasos": [4, 6], "marca": [220, 262]},
    {"id": "amort", "nombre": "Amortiguador interno", "corto": "Amortiguador", "pasos": [3, 5], "piezas": ["9", "10", "11"],
     "torn": [{"nombre": "Tornillo allen y empaque del fondo", "corto": "Allen", "ids": ["13", "12"], "cant": 2}]},
    {"id": "derecha", "nombre": "Botella y retén derechos", "corto": "Derecha", "piezas": ["2", "4", "3"], "torn": [], "pasos": [7]},
    {"id": "tija", "nombre": "Tija inferior", "corto": "Tija", "pasos": [0, 8], "piezas": ["16", "17"],
     "torn": [{"nombre": "Pernos de la tija", "corto": "Pernos", "ids": ["18"], "cant": 4}]},
]
d["v2"]["con3d"] = ["9", "6", "16"]
d["v2"]["toqueExtra"] = ["6", "7", "14", "21", "3", "4"]
d["v2"].pop("deriva", None)

# ---------- pasos ----------
d["pasos"] = [
    {"t": "<b>Barra fuera de la moto.</b> Gato central y soporte bajo el motor. Quita carenado, guardabarros, rueda, pinza y soporte de la manguera (otras figuras). Sujeta la barra y afloja los [[18|pernos]] de la [[16|tija]]: sale hacia abajo.",
     "m": {"18": [-40, 0]}},
    {"t": "<b>Seguro y tapón.</b> Barra en prensa con mordazas blandas. Empuja el [[19|tapón]] hacia abajo con una varilla y saca el [[21|seguro]] con un destornillador: el resorte empuja, usa gafas. Al armar: [[20|o-ring]] nuevo con grasa y seguro nuevo bien asentado.",
     "m": {"21": [170, -40], "19": [170, -5], "20": [170, 23]}},
    {"t": "<b>Resorte y aceite.</b> Saca el [[15|resorte]], vacía el aceite boca abajo y bombea la barra hasta que no salga. Al armar: 65 cm³ de aceite 10W por barra, nivel 99 mm desde arriba (barra abajo, sin resorte); espiras juntas arriba.",
     "m": {"15": [170, 50]}},
    {"t": "<b>Tornillo allen del fondo.</b> Sujeta el [[9|amortiguador]] desde arriba con un dado hexagonal de 10 mm en un mango en T y afloja el allen. Al armar: [[12|empaque]] nuevo, traba roscas y 23 N·m.",
     "m": {"13": [0, 66], "12": [0, 28]}},
    {"t": "<b>Barra y retén.</b> Quita el [[14|guardapolvo]] y el [[7|seguro]] con un destornillador pequeño, saca la barra y después el [[6|retén]] sin rayar la botella. Al armar: retén nuevo con el número hacia arriba, metido parejo con instalador.",
     "m": {"8a": [-120, -31], "14": [-120, 140], "7": [-120, 160], "6": [-120, 197]}},
    {"t": "<b>Amortiguador interno.</b> Saca de la barra el [[9|amortiguador]] con el [[11|resorte de rebote]]. Lávalo y sopla sus orificios con aire. Revisa el [[10|aro]]: si está gastado o roto, cámbialo.",
     "m": {"9": [250, -110], "10": [250, -134], "11": [250, 93]}},
    {"t": "<b>La otra barra.</b> Repite en la derecha tapón, resorte, aceite y allen, y saca la [[8|barra]]: por dentro es igual. Al armar: mismo aceite y nivel en las dos.",
     "m": {"8b": [0, -100]}},
    {"t": "<b>Retén derecho.</b> Saca el [[4|seguro]] y el [[3|retén]] de la [[2|botella derecha]] como en la izquierda. Al armar: retén nuevo y la ranura de cada barra frente al perno de arriba de la tija.",
     "m": {"2": [0, 20], "4": [0, 160], "3": [0, 197]}},
    {"t": "<b>Tija inferior.</b> La [[16|tija]] y su [[17|pista]] salen con la dirección (otra figura). Al armar las barras: [[18|pernos]] de arriba a 7 N·m y de abajo a 53 N·m. Prueba el freno quieto antes de rodar.",
     "m": {"17": [0, -50], "16": [0, -20], "18": [-40, 0]}},
]

# ---------- fichas ----------
F = d["fichas"]
for x in ("x6", "x18", "x19"):
    F.pop(x, None)
def catde(k):
    ef = e["fichas"][k]
    return ef["cat"], ef["codigo"]
nombres = {"2": "Botella derecha", "3": "Retén (barra derecha)", "4": "Seguro del retén (barra derecha)", "5": "Botella izquierda",
           "6": "Retén de la horquilla", "7": "Seguro del retén", "8": "Barra cromada", "9": "Amortiguador (varilla)",
           "10": "Aro del pistón", "11": "Resorte de rebote", "12": "Empaque del allen", "13": "Tornillo allen del fondo",
           "14": "Guardapolvo", "15": "Resorte de la horquilla", "16": "Tija inferior", "17": "Pista de bolas de la tija",
           "18": "Pernos de la tija", "19": "Tapón de la barra", "20": "O-ring del tapón", "21": "Seguro del tapón"}
kit1 = "también en el kit ref. 1 (horquilla delantera completa, 1FD-F3100-10)"
# fichas nuevas copiadas de su gemela
F["3"] = json.loads(json.dumps(F["6"])); F["4"] = json.loads(json.dumps(F["7"]))
for k, nom in nombres.items():
    f = F.setdefault(k, {"sintomas": [], "fallas": [], "arrastra": [], "conecta": []})
    f["nombre"] = nom
    c, cod = catde(k)
    f["cat"] = c + (" · " + kit1 if k in d["kits"]["1"] else "")
    f["codigo"] = cod
    cz = [x for x in f.get("certeza", []) if "catálogo" not in x[1]]
    f["certeza"] = [["ok", "Nombre, cantidad y código: " + CAT + "."]] + cz
    f.setdefault("certezaDe", {})["que"] = "ok"

F["9"].update({"que": "Un tubo de acero con orificios que va fijo al fondo de la botella con el allen; la barra se desliza alrededor.",
               "sirve": "El aceite pasa por sus orificios al subir y bajar la barra: ese paso estrecho frena el golpe y el rebote.",
               "arrastra": ["orificios tapados → la horquilla queda dura y golpea en cada hueco"], "conecta": ["10", "11", "13", "8"]})
F["12"].update({"que": "El empaque que va bajo la cabeza del tornillo allen del fondo.",
                "arrastra": ["viejo → gotea el [[13|allen]]"]})
F["13"].update({"porque": "Se reutiliza si la cabeza y la rosca están sanas. Al armar: empaque nuevo, traba roscas y 23 N·m, con el amortiguador sujeto desde arriba.",
                "certezaDe": {**F["13"].get("certezaDe", {}), "porque": "ok"}})
F["15"].update({"porque": "Mide su largo libre: nuevo 312,3 mm; si está por debajo de 306,0 mm se cambia, y mejor en las dos barras.",
                "arrastra": ["resorte cansado → la [[8|barra]] toca fondo y golpea"],
                "certezaDe": {**F["15"].get("certezaDe", {}), "porque": "ok"}})
F["19"].update({"que": "El tapón que cierra la barra por arriba. No va roscado: lo sostiene un seguro.",
                "porque": "Se vuelve a usar con [[20|o-ring]] nuevo y engrasado, y el [[21|seguro]] nuevo bien metido en su ranura.",
                "conecta": ["20", "21", "15", "8"]})
F["21"].update({"que": "El anillo de acero que se mete en una ranura por dentro de la barra, encima del tapón.",
                "sirve": "Sostiene el tapón contra la fuerza del resorte.",
                "sintomas": ["El tapón sube o se ve torcido arriba de la barra."],
                "fallas": [["mal asentado", "Si no entra entero en la ranura, el resorte lo puede botar."], ["deformado", "Se abre de más al sacarlo con fuerza."]],
                "decision": "cambia", "porque": "Va nuevo cada vez que lo sacas (manual de taller). Comprueba que quede entero en la ranura, sin abrirlo de más.",
                "dif": "taller", "cuando": "Se saca cada vez que cambias el aceite.",
                "arrastra": ["mal puesto → el [[15|resorte]] bota el [[19|tapón]]"], "conecta": ["19", "15", "8"],
                "certezaDe": {"que": "ok", "sirve": "ok", "porque": "ok"}})
F["16"].update({"que": "La pieza de abajo de la dirección: un puente que abraza las dos barras con un eje que sube por la columna del chasis.",
                "sirve": "Une las dos barras para que giren juntas con el manubrio y las mantiene paralelas.",
                "sintomas": ["El manubrio queda torcido con la rueda derecha.", "Golpeteo en la dirección al frenar."],
                "fallas": [["golpe", "Una caída la tuerce y las barras quedan desalineadas."], ["desgaste", "La pista de abajo se marca y la dirección se siente a saltos."]],
                "decision": "cambia", "porque": "Torcida no se endereza: va nueva. Su pista y las bolas se revisan con la dirección.",
                "dif": "taller", "cuando": "Revísala después de una caída o si la dirección golpea.",
                "arrastra": ["tija torcida → barras desalineadas, la [[8|barra]] roza y rompe el [[6|retén]]"], "conecta": ["17", "18", "8"],
                "certezaDe": {"que": "ok", "sirve": "ap", "porque": "ap"}})
F["17"].update({"que": "El anillo de acero sobre el que ruedan las bolas de abajo de la dirección, encajado en el eje de la tija.",
                "sirve": "Deja girar la dirección suave, sin juego.",
                "sintomas": ["La dirección se queda en el centro o se siente a saltos.", "Golpeteo al frenar."],
                "fallas": [["picado", "Con agua y sin grasa se marca y la bola cae en los huecos."]],
                "decision": "cambia", "porque": "Marcada se cambia junto con las bolas y la pista del chasis (otra figura).",
                "dif": "taller", "cuando": "Revísala al engrasar la dirección o si se siente a saltos.",
                "arrastra": ["pista marcada → dirección a saltos y juego que golpea la [[16|tija]]"], "conecta": ["16"],
                "certezaDe": {"que": "ok", "sirve": "ap"}})
F["18"].update({"que": "Los cuatro pernos que aprietan las barras dentro de la tija, dos por barra.",
                "sirve": "Sujetan cada barra a la altura correcta. El de arriba pasa por una ranura de la barra.",
                "sintomas": ["Una barra se corre hacia arriba o abajo.", "Ruido en la tija al frenar."],
                "fallas": [["flojo", "Sin el apriete correcto la barra se corre al frenar."]],
                "decision": "reutiliza", "porque": "Se reutilizan con la rosca sana. Al armar: ranura de la barra frente al perno de arriba (7 N·m); el de abajo, 53 N·m.",
                "dif": "taller", "cuando": "Se aflojan cada vez que sacas las barras.",
                "arrastra": ["perno flojo → la [[8|barra]] se corre y la moto frena torcida"], "conecta": ["16", "8"],
                "certezaDe": {"que": "ok", "porque": "ok"}})
for k in ("6", "3"):
    F[k]["porque"] = "Sale dañado al sacarlo: va siempre nuevo, con el número hacia arriba, y en las dos barras."
    F[k]["arrastra"] = ["fuga → poco aceite y el [[9|amortiguador]] no frena", "aceite en la rueda → frena mal"]
F["3"]["conecta"] = ["8", "4", "2"]; F["4"]["conecta"] = ["3", "2"]
F["3"]["que"] = "El retén de la barra derecha, igual al de la izquierda."
F["4"]["que"] = "El seguro del retén de la barra derecha, igual al de la izquierda."
# limpiar enlaces y textos heredados
def limpia(s):
    s = re.sub(r"\[\[x\d+\|([^\]]+)\]\]", r"\1", s)
    s = s.replace("asiento del amortiguador", "amortiguador").replace("[[9|asiento]]", "[[9|amortiguador]]")
    s = s.replace("arandela nueva", "empaque nuevo").replace("Arandela nueva", "Empaque nuevo").replace("empaque nueva", "empaque nuevo")
    s = s.replace("arandela", "empaque").replace("Arandela", "Empaque")
    return s
def rec(o):
    if isinstance(o, dict): return {k: rec(v) for k, v in o.items()}
    if isinstance(o, list): return [rec(v) for v in o]
    if isinstance(o, str): return limpia(o)
    return o
for k in list(F):
    F[k] = rec(F[k]); F[k]["conecta"] = [c for c in F[k].get("conecta", []) if not c.startswith("x")]
d["nombres"] = {k: v["nombre"][0].lower() + v["nombre"][1:] for k, v in F.items()}

# ---------- funciona, cadenas, cuándo ----------
fp = d["funciona"]["pasos"]
fp[1]["t"] = "<b>2 · Frenas o pasas un bache.</b> La barra baja, el resorte se comprime y el aceite pasa por los orificios del amortiguador. Ese paso estrecho frena el golpe."
fp[2]["t"] = "<b>3 · Golpe fuerte.</b> Al final del recorrido, el aceite que no alcanza a pasar por los orificios frena la barra: no golpea metal con metal."
d["cadenas"][0]["p"][2][1] = "Con poco aceite el amortiguador no frena: la moto rebota y se hunde al frenar."
d["cadenas"][2]["p"][0][1] = "El aceite viejo se adelgaza y pasa muy rápido por los orificios del amortiguador."
d["cuando"] = [
    {"que": "Cambiar el aceite de la horquilla", "cuando": "Cada <b>20.000 km</b>. 65 cm³ de aceite 10W por barra.",
     "fuente": "Manual del propietario Crypton FI (cuadro de mantenimiento, fila «Horquilla delantera»); cantidad y tipo: manual de taller, p. 6-48. <span class=\"esq-s-ok\">Seguro</span>",
     "tarea": "suspension-del"},
    {"que": "Revisar la horquilla", "cuando": "En cada mantenimiento: que no haya aceite en las barras y que suba y baje suave al empujar el manubrio.",
     "fuente": "Manual de taller, p. 6-8 (comprobación de la horquilla); frecuencia: práctica de taller. <span class=\"esq-s-ap\">Aprox.</span>"},
    {"que": "Cambiar retenes y guardapolvos", "cuando": "Cuando veas aceite en la barra o en el guardapolvo, siempre en las dos barras.",
     "fuente": "Práctica de taller. <span class=\"esq-s-ap\">Aprox.</span>"}]
d["pendientes"] = ["Medición: en el grupo «Barra derecha» (1024 y 1280) el retén 3 y su seguro 4 no se seleccionan al tocarlos (criterio 6 en 3,5); a mano sí abren al tocarlos desarmados. Causa probable: el número 8 en dos grupos (8a/8b) o el motor con piezas internas de la barra repetida. Ya se arregló la 2 (8b al final del orden de dibujo).", "La tija inferior (16) y su pista (17) se desarman con la dirección (fig. 20): lámina aparte."]
for k in ("hermana",):
    pass
json.dump(d, open(f"{M}/datos/{L}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
py = sys.executable
subprocess.run([py, f"{M}/plantillas_ficha.py", f"{M}/datos/{L}.json", "--escribir"], capture_output=True)
subprocess.run([py, f"{M}/separar_numeros.py", f"{M}/datos/{L}.json", "--escribir"], capture_output=True)
import os
if os.path.exists(f"{M}/datos/{L}.hallazgos.json"):
    subprocess.run([py, f"{M}/aplicar_hallazgos.py", "--reaplicar", L])
r = subprocess.run([py, f"{M}/autocontrol.py", L, "--rapido"], capture_output=True, text=True, encoding="utf-8")
print(r.stdout[-2500:], r.stderr[-800:])
