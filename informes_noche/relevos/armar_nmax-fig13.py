"""Arma motor/datos/nmax-fig13.json (transmisión final NMAX 155) desde el esqueleto (sin hermana).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig13.py"""
import json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig13"
d = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
F = d["fichas"]
OK = '<span class="esq-s-ok">Seguro</span>'
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"

def com(i, tipo, x, y, p=None, vis="exp", oculto=True, et=(0, -26)):
    q = {"id": i, "n": i, "comun": tipo, "p": dict(p or {}, x=x, y=y), "anc": [x, y], "et": list(et), "vis": vis}
    if oculto: q["oculto"] = True
    return q
def arte(i, fn, anc, et, vis="arm", oculto=False):
    q = {"id": i, "n": i, "arte": fn, "anc": anc, "et": et, "vis": vis}
    if oculto: q["oculto"] = True
    return q

C9, C1, C3 = (260, 420), (370, 340), (450, 300)
d["piezas"] = [
    com("12", "rodamiento", *C9, {"r": 20, "ri": 8, "ancho": 9}),
    com("10", "rodamiento", *C9, {"r": 26, "ri": 10, "ancho": 10}),
    com("11", "reten", *C9, {"r": 22, "ri": 10, "ancho": 6}),
    com("2", "rodamiento", *C1, {"r": 24, "ri": 9, "ancho": 9, "copias": [[0, 0], [34, -22]]}),
    com("7", "rodamiento", *C3, {"r": 26, "ri": 12, "ancho": 10}),
    com("8", "reten", *C3, {"r": 28, "ri": 12, "ancho": 7}),
    com("6", "rodamiento", *C3, {"r": 28, "ri": 13, "ancho": 10}),
    arte("1", "arteIntermedio", [330, 250], [-40, -30]),
    arte("4", "arteEngranaje", [500, 330], [44, 20]),
    arte("3", "arteEjeRueda", [540, 248], [30, -20]),
    arte("9", "arteEntrada", [240, 440], [-44, 22]),
    com("5", "seguro", *C3, {"r": 18}, vis="arm", oculto=False, et=(34, -40)),
]
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["arte"] = L
d["comun"] = {"atras": [0.5, -0.32], "sombra": "url(#r13Sombra)", "colores": {"acero": "url(#r13Acero)", "cromo": "url(#r13Acero)", "rosca": "url(#r13AceroOsc)", "plast": "url(#r13Plast)"}}
d["encuadreArmado"] = [100, 150, 560, 435.6]

d["v2"]["grupos"] = [
    {"id": "intermedio", "nombre": "Eje intermedio", "corto": "Intermedio", "piezas": ["1", "2"], "torn": [], "pasos": [0], "marca": [300, 300]},
    {"id": "rueda", "nombre": "Eje de la rueda", "corto": "Eje rueda", "piezas": ["3", "4", "6", "7", "8"],
     "torn": [{"nombre": "Seguro del engranaje", "corto": "Seguro", "ids": ["5"], "cant": 1}], "pasos": [1], "marca": [470, 360]},
    {"id": "entrada", "nombre": "Eje de entrada", "corto": "Entrada", "piezas": ["9", "10", "11", "12"], "torn": [], "pasos": [2], "marca": [210, 400]},
]
d["pasos"] = [
    {"m": {"1": [-20, -200], "2": [-250, -190]},
     "t": "<b>Eje intermedio (taller).</b> Con aceite drenado, rueda (fig. 23) y tapa (lado de la rueda) fuera: saca el [[1|eje intermedio]]. Gira sus [[2|rodamientos]] (caja y tapa): ásperos, con extractor. Al armar: empaque nuevo, drenaje con junta nueva a 20 N·m y 0,10 L."},
    {"m": {"5": [200, -120], "4": [260, 0], "3": [300, 160], "6": [170, 170], "7": [330, -190], "8": [390, -110]},
     "t": "<b>Eje de la rueda (taller).</b> Quita el [[5|seguro]] y saca el [[4|engranaje]]; empuja el [[3|eje]] hacia adentro de la caja. Los [[6|rodamientos]] y el [[8|retén]] salen con extractor. Al armar: retén nuevo y seguro nuevo, bien en su ranura."},
    {"m": {"9": [-60, 190], "10": [60, 210], "11": [130, 220], "12": [-170, 120]},
     "t": "<b>Eje de entrada (taller).</b> Saca el [[9|eje de entrada]] por dentro de la caja; el [[11|retén]] del lado del embrague y los [[10|rodamientos]] salen con extractor. Al armar: retén nuevo con grasa en el labio y aceite nuevo: 0,10 L."},
]
d["textoArmado"] = "Armado (tapa de la caja quitada): el eje de entrada recibe el giro del embrague; el eje intermedio baja las vueltas dos veces y el eje de la rueda sale hacia la rueda trasera."
d["sujeta"] = {"5": ["4"], "4": ["3"], "3": ["6", "7", "8"], "9": ["10", "11", "12"]}
d["ordenChips"] = ["1", "2", "5", "4", "3", "6", "7", "8", "9", "10", "11", "12"]
d["ocultas"] = ["2", "6", "7", "8", "10", "11", "12"]

def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None, cert=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision,
                porque=porque, dif=dif, cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}, **(cd or {})))
    for c in cert or []:
        F[n]["certeza"].append(c)

ACE = "Aceite de la caja a los 1.000 km y luego cada 12.000 km o 1 año (10W-40, 0,10 L)."
ACERT = [["ok", f"Aceite de la transmisión final: primer cambio a los 1.000 km, luego cada 12.000 km o 1 año, 10W-40, 0,10 L: {PROP}, cuadro de mantenimiento y especificaciones."]]
DIEN = [["ok", "Dientes (16, 56/12, 35): catálogo nmax-bbe4, fig. 13 (nombres de las piezas)."]]
RUIDO = ["Zumbido o aullido que sube con la velocidad.", "Golpeteo al acelerar o soltar el acelerador."]
ficha("1", "Eje intermedio", "El eje con dos engranajes de una pieza: uno grande de 56 dientes y un piñón de 12.", "Baja las vueltas dos veces: recibe el giro del [[9|eje de entrada]] con el grande y lo pasa con el piñón al [[4|engranaje de la rueda]].",
      RUIDO, [["desgaste", "Los dientes se gastan si el aceite está viejo o falta."], ["maluso", "Arrancar fuerte con la moto cargada golpea los dientes."]],
      "cambia", "Con dientes picados o despostillados va nuevo: no se repara. Mira también el engranaje con el que trabaja.", "taller", ACE,
      ["Aceite viejo → dientes picados → zumbido → se rompe un diente."], ["2", "9", "4"], {"cuando": "ok"}, ACERT + DIEN)
ficha("2", "Rodamientos del eje intermedio", "Los dos rodamientos de bolas que sostienen el [[1|eje intermedio]], uno en la caja y otro en la tapa.", "Lo dejan girar suave y alineado con los otros ejes.",
      ["Zumbido que sube con la velocidad."], [["desgaste", "Las bolas y las pistas se gastan con los kilómetros."], ["humedad", "Agua en el aceite los oxida."]],
      "cambia", "Ásperos o con juego van nuevos, a presión y derechos.", "taller", "Gíralos con la mano cuando abras la caja.",
      ["Rodamiento gastado → el eje se ladea → los dientes trabajan mal → ruido y desgaste."], ["1"], {"cuando": "ap"})
ficha("3", "Eje de la rueda", "El eje largo de acero con estrías que sale de la caja hacia la rueda trasera.", "Recibe el giro del [[4|engranaje]] y lo lleva al cubo de la rueda por sus estrías (fig. 23).",
      ["Juego de la rueda trasera hacia los lados.", "Gotea aceite por el retén del eje."], [["desgaste", "Las estrías se gastan si la tuerca de la rueda queda floja."], ["maluso", "Golpearlo al sacar la rueda daña la rosca."]],
      "cambia", "Con estrías gastadas o rosca dañada va nuevo, con retén nuevo.", "taller", "Míralo cada vez que saques la rueda trasera.",
      ["Tuerca floja → estrías gastadas → la rueda juega → se daña el retén y gotea."], ["4", "5", "6", "7", "8"], {"cuando": "ap"})
ficha("4", "Engranaje de la rueda", "El engranaje grande de 35 dientes que va en el [[3|eje de la rueda]], sujeto con su [[5|seguro]].", "Recibe el giro del piñón del [[1|eje intermedio]] y mueve el eje de la rueda con más fuerza y menos vueltas.",
      RUIDO, [["desgaste", "Los dientes se gastan con aceite viejo o poco aceite."], ["maluso", "Arranques bruscos con carga golpean los dientes."]],
      "cambia", "Con dientes picados va nuevo, y se revisa el piñón del eje intermedio.", "taller", ACE,
      ["Poco aceite → dientes calientes → se pican → zumbido."], ["3", "5", "1"], {"cuando": "ok"}, ACERT + DIEN)
ficha("5", "Seguro del engranaje", "El anillo de acero abierto que va en una ranura del [[3|eje de la rueda]].", "Sostiene el [[4|engranaje]] en su sitio para que no se corra sobre el eje.",
      ["Golpeteo en la caja."], [["maluso", "Se deforma si se saca sin la pinza adecuada."]],
      "cambia", "Va nuevo cada vez que lo saques: deformado no agarra.", "taller", "Cuando saques el engranaje.", ["Seguro flojo → el engranaje se corre → dientes mal apoyados → se rompen."], ["4", "3"], {"cuando": "ap"})
ficha("6", "Rodamiento interior del eje de la rueda", "El rodamiento de bolas del [[3|eje de la rueda]] del lado de la tapa de la caja.", "Sostiene la punta de adentro del eje.",
      ["Zumbido que sube con la velocidad."], [["desgaste", "Se gasta con los kilómetros."], ["humedad", "Agua en el aceite lo oxida."]],
      "cambia", "Áspero o con juego va nuevo, a presión y derecho.", "taller", "Gíralo con la mano cuando abras la caja.",
      ["Rodamiento gastado → el eje se ladea → ruido y desgaste de dientes."], ["3", "7"], {"cuando": "ap"})
ficha("7", "Rodamiento exterior del eje de la rueda", "El rodamiento de bolas del [[3|eje de la rueda]] del lado de la rueda, junto a su [[8|retén]].", "Sostiene el eje donde carga el peso de la rueda.",
      ["Zumbido que sube con la velocidad.", "Juego de la rueda trasera."], [["desgaste", "Es el que más carga: se gasta primero."], ["humedad", "Si el retén pasa, entra agua y lo oxida."]],
      "cambia", "Áspero o con juego va nuevo, con retén nuevo.", "taller", "Gíralo con la mano cuando abras la caja.",
      ["Retén vencido → entra agua → rodamiento oxidado → juego de la rueda."], ["3", "8", "6"], {"cuando": "ap"})
ficha("8", "Retén del eje de la rueda", "El sello de caucho donde el [[3|eje de la rueda]] sale de la caja.", "No deja salir el aceite de la caja ni entrar agua o polvo.",
      ["Mancha de aceite en el lado de la rueda trasera.", "Baja el aceite de la caja."], [["edad", "El labio se endurece con el calor."], ["maluso", "Un eje con juego o rayado lo daña."]],
      "cambia", "Si gotea va nuevo: no se repara. Va nuevo cada vez que saques el eje; con grasa en el labio.", "taller", "Míralo cada vez que saques la rueda trasera.",
      ["Retén que gotea → aceite al freno y la llanta trasera → frena menos y patina."], ["3", "7"], {"cuando": "ap"}, [["ap", "Aceite que sale por el retén puede llegar al freno trasero: práctica de taller."]])
ficha("9", "Eje de entrada", "El eje con el piñón de 16 dientes tallado en él; su punta con estrías recibe el embrague (fig. 12).", "Lleva el giro del embrague a la caja y mueve el engranaje grande del [[1|eje intermedio]].",
      RUIDO + ["Gotea aceite en la caja de la correa."], [["desgaste", "El piñón se gasta con aceite viejo."], ["maluso", "Golpes al sacar el embrague dañan las estrías."]],
      "cambia", "Con dientes o estrías gastados va nuevo, con retén nuevo.", "taller", ACE,
      ["Retén vencido → aceite a la caja de la correa → la correa patina."], ["10", "11", "12", "1"], {"cuando": "ok", "que": "ap"}, ACERT + DIEN)
ficha("10", "Rodamiento grande del eje de entrada", "El rodamiento de bolas del [[9|eje de entrada]] del lado del embrague.", "Sostiene el eje donde trabaja el embrague.",
      ["Zumbido que sube con las rpm aun en vacío."], [["desgaste", "Se gasta con los kilómetros."], ["humedad", "Agua en el aceite lo oxida."]],
      "cambia", "Áspero o con juego va nuevo, a presión y derecho.", "taller", "Gíralo con la mano cuando abras la caja.",
      ["Rodamiento gastado → el eje vibra → daña el retén → gotea aceite a la correa."], ["9", "11"], {"cuando": "ap"})
ficha("11", "Retén del eje de entrada", "El sello de caucho donde el [[9|eje de entrada]] pasa de la caja al lado de la correa.", "No deja pasar el aceite de la caja a la correa.",
      ["Aceite en la caja de la correa.", "La correa patina o huele a quemado.", "Baja el aceite de la caja."], [["edad", "El labio se endurece con el calor de la correa."], ["maluso", "Un eje con juego lo daña."]],
      "cambia", "Si gotea va nuevo; con grasa en el labio. Limpia la correa y las poleas si les llegó aceite.", "taller", "Míralo cuando abras la caja de la correa (fig. 12).",
      ["Retén vencido → aceite en la correa → patina → la moto no hala."], ["9", "10"], {"cuando": "ap"})
ficha("12", "Rodamiento chico del eje de entrada", "El rodamiento de bolas de la punta de adentro del [[9|eje de entrada]].", "Sostiene la punta del eje en el fondo de la caja.",
      ["Zumbido que sube con las rpm."], [["desgaste", "Se gasta con los kilómetros."], ["humedad", "Agua en el aceite lo oxida."]],
      "cambia", "Áspero o con juego va nuevo, a presión y derecho.", "taller", "Gíralo con la mano cuando abras la caja.",
      ["Rodamiento gastado → el piñón trabaja ladeado → ruido y desgaste."], ["9"], {"cuando": "ap"})
d["nombres"] = {n: F[n]["nombre"] for n in F}

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Parada.</b> Con el embrague suelto (fig. 12) el [[9|eje de entrada]] está quieto y la rueda trasera también: los engranajes van siempre engranados, no hay cambios.", "s": {"rpm": 0}},
    {"t": "<b>2 · Primera reducción.</b> El embrague pega y mueve el [[9|eje de entrada]]. Su piñón de 16 dientes mueve el engranaje de 56 del [[1|eje intermedio]]: 3,5 veces menos vueltas y más fuerza.", "s": {"rpm": 2000, "par": 1, "rel": "56 ÷ 16 = 3,5"}},
    {"t": "<b>3 · Segunda reducción.</b> El piñón de 12 del [[1|eje intermedio]] mueve el [[4|engranaje]] de 35 del [[3|eje de la rueda]]: otras 2,9 veces menos. En total, unas 10,2 vueltas de entrada por una de la rueda.", "s": {"rpm": 5000, "par": 2, "rel": "35 ÷ 12 = 2,9 · total 10,2"}},
    {"t": "<b>4 · A la rueda.</b> El [[3|eje de la rueda]] sale por su [[8|retén]] y mueve el cubo por las estrías (fig. 23). A más rpm del embrague, más velocidad: la relación nunca cambia.", "s": {"rpm": 7000, "par": 3, "rel": "10,2 : 1"}},
    {"t": "<b>5 · El aceite.</b> Solo 0,10 L bañan los engranajes y los retenes no lo dejan salir. Cámbialo a los 1.000 km y luego cada 12.000 km o 1 año.", "s": {"rpm": 5000, "par": 3, "rel": "10,2 : 1", "aceite": 1}},
]}
d["textos"] = {"pestanasAria": "Qué ver de la transmisión final", "laminaAria": "Dibujo simplificado, desde el lado de la rueda con la tapa de la caja quitada, de los tres ejes de la transmisión final de la NMAX 155 con sus engranajes de frente.",
               "introFunciona": "Tres ejes y cuatro engranajes bajan las vueltas del embrague unas 10 veces para mover la rueda trasera.",
               "introCadenas": "Casi todo empieza con el aceite de la caja o con un retén vencido.",
               "introCuando": "Lo que pide el manual para el aceite de la caja, y qué mirar."}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 13", "titulo": "Transmisión final · Yamaha NMAX 155", "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la lámina 13 del catálogo de partes (NMAX BBE4)."}
d["visor"] = {"titulo": "Transmisión final", "sub": "Lámina 13 · 12 piezas"}
d["pie"] = "Esquema pedagógico de TallerYa. Torques y medidas: manual de servicio Yamaha."
d["cadenas"] = [
    {"t": "Aceite de la caja viejo", "p": [["4", "El aceite viejo ya no protege los dientes y se pican."], ["1", "El piñón del eje intermedio se pica igual."], ["2", "Aparece el zumbido que sube con la velocidad."]]},
    {"t": "Retén de entrada vencido", "p": [["11", "El retén deja pasar aceite al lado de la correa."], ["9", "Baja el aceite que baña el piñón del eje de entrada."], ["1", "Con poco aceite los engranajes se gastan y zumban."]]},
    {"t": "Tuerca de la rueda floja", "p": [["3", "Las estrías del eje se gastan y la rueda juega."], ["7", "El rodamiento exterior carga de lado y se gasta."], ["8", "El retén ya no sella: gotea aceite hacia el freno."]]},
]
q0 = d["cuando"][0]
d["cuando"] = [
    dict(q0, que="Aceite de la caja: cambiar", cuando="A los <b>1.000 km</b> y luego cada <b>12.000 km</b> o <b>1 año</b>. 10W-40, 0,10 L."),
    {"que": "Retenes", "cuando": "Cada vez que saques la rueda trasera o el embrague, mira si hay aceite.", "fuente": f"Práctica de taller; no hay manual de servicio de la NMAX en la carpeta {AP}"},
]
d["fuentes"] = {
    "seguro": ["Números, nombres, cantidades, códigos y dientes de los engranajes: catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 13 «Transmission».",
               f"Aceite de la transmisión final a los 1.000 km y luego cada 12.000 km o 1 año, 10W-40, 0,10 L: {PROP}, cuadro de mantenimiento y especificaciones.", f"Perno de drenaje de la caja con junta nueva, 20 N·m; aceite SG o superior: {PROP}, págs. 9-15 y especificaciones."],
    "aproximado": ["Dibujo simplificado desde el lado de la rueda con la tapa de la caja quitada (la tapa va del lado de la rueda, como en las scooters Yamaha); rodamientos y retenes solo se ven desarmados.",
                   "Lado de cada rodamiento y retén y orden del desarme: plano y práctica de taller (no hay manual de servicio de la NMAX en la carpeta).",
                   "Rpm y km/h de «Cómo funciona»: aprox., calculados con los dientes y una llanta 130/70-13 de unos 1,6 m de vuelta.",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": ["Catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 13.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torques de la tapa de la caja y límites de desgaste de dientes y rodamientos: manual de servicio (el perno de drenaje, 20 N·m, sí está en el del propietario).",
                   "Cómo sale el eje de la rueda (prensa) y en qué mitad queda cada rodamiento; tapa de la caja del lado de la rueda: confirmar con el manual de servicio o una foto.",
                   "3D: los engranajes serían candidatos a `torno` con dientes; por ahora ninguno."]
d["v2"]["con3d"] = []
d["v2"]["inicio"] = "Piezas de la transmisión"
d["radioToqueMin"] = 9

(D / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
for c in ([sys.executable, str(M / "separar_numeros.py"), str(D / f"{L}.json"), "--escribir"],
          [sys.executable, str(M / "aplicar_hallazgos.py"), "--reaplicar", L]):
    if c[-1] == L and not (D / f"{L}.hallazgos.json").exists():
        continue
    r = subprocess.run(c, capture_output=True, text=True, encoding="utf-8")
    print((r.stdout + r.stderr).strip()[-300:])
for p in d["pasos"] + d["funciona"]["pasos"]:
    t = re.sub(r"\[\[[^|]+\|([^\]]+)\]\]", r"\1", re.sub("<[^>]+>", "", p["t"]))
    if len(t) > 250: print("paso largo", len(t), t[:40])
