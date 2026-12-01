"""Arma motor/datos/crypton-ciguenal.json (Crypton FI 115, fig. 2: cigüeñal y pistón). Sin hermana.
Parte de datos/crypton-ciguenal.esqueleto.json; nunca de su propia salida. Arte propio: datos/crypton-ciguenal-arte.js."""
import json, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent
M = R.parent / "piloto-esquema" / "motor"
L = "crypton-ciguenal"
PY = sys.executable
d = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
e = json.loads((M / "datos" / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
T_PIS = "manual de taller Crypton FI 115, «Cilindro y pistón» (p. 4-29 a 4-34)"
T_CIG = "manual de taller Crypton FI 115, «Cigüeñal» (p. 4-62 a 4-65)"
CAT_P = "catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 2"
CX, CY = 450, 480

def com(i, tipo, p, anc, et, vis="exp", oculto=False):
    q = {"id": i, "n": i, "comun": tipo, "p": p, "anc": anc, "et": et, "vis": vis}
    if oculto:
        q["oculto"] = True
    return q
def art(i, f, anc, et, vis="exp"):
    return {"id": i, "n": i, "arte": f, "anc": anc, "et": et, "vis": vis}

d["arte"] = L
d["piezas"] = [
    art("1", "arteCig1", [568, 420], [70, -20], "arm"),
    art("7", "arteChaveta", [484, 474], [40, 40]),
    art("5", "arteCig2", [CX, 570], [-170, -12], "arm"),
    com("6", "rodamiento", {"r": 40, "ri": 22, "ancho": 10, "x": CX, "y": CY}, [CX, CY], [-110, -10], "arm"),
    art("4", "arteBiela", [CX, CY - 220], [-80, 0], "arm"),
    com("3", "rodamiento", {"r": 26, "ri": 14, "tipo": "agujas", "x": CX, "y": CY - 120}, [CX, CY - 120], [-70, 10], "arm"),
    com("2", "pasador", {"r": 14, "largo": 40, "x": CX, "y": CY - 120}, [CX, CY - 120], [70, 10], "arm"),
    art("8", "artePiston", [CX - 50, CY - 270], [-130, -10], "arm"),
    art("11", "arteAnillos", [CX + 60, CY - 350], [100, -30], "arm"),
    com("9", "pasador", {"r": 13, "largo": 46, "x": CX, "y": CY - 292}, [CX, CY - 292], [110, 8], "arm"),
    com("10", "seguro", {"r": 15, "x": CX, "y": CY - 292, "copias": [[0, 0]]}, [CX + 12, CY - 280], [110, 50], "arm"),
]
d["contexto"] = []
d["carcasas"] = [{"id": "8", "transparente": 0.4, "rayosx": 0.2}]
d["ocultas"] = ["7"]
d["encuadreArmado"] = [110, 60, 690, 537]
d["comun"] = {"atras": [0.5, -0.32], "colores": {}}
NOM = {"1": "Cigüeñal", "2": "Muñón del cigüeñal", "3": "Rodamiento de la biela", "4": "Biela", "5": "Contrapesa derecha",
       "6": "Rodamiento del cigüeñal", "7": "Chaveta del generador", "8": "Pistón", "9": "Pasador del pistón",
       "10": "Seguros del pasador", "11": "Juego de anillos"}
d["nombres"] = dict(NOM)
d["ordenChips"] = ["10", "9", "8", "11", "1", "5", "6", "7", "4", "2", "3"]

d["pasos"] = [
    {"m": {"10": [300, -40], "9": [220, -30]},
     "t": "<b>Pasador (taller).</b> Con la culata y el cilindro fuera (fig. 1), tapa la boca del cárter con un trapo limpio. Saca un [[10|seguro]] y empuja el [[9|pasador]] con el dedo. Sin martillo."},
    {"m": {"8": [-240, -20], "11": [-240, 170]},
     "t": "<b>Pistón y anillos.</b> Saca el [[8|pistón]] y abre los [[11|anillos]] con los dedos, sin rayarlo. Al armar: marcas de los anillos hacia arriba, flecha del pistón al escape, todo con aceite y seguros nuevos."},
    {"m": {"1": [0, 20], "6": [-250, 60], "7": [-300, 130]},
     "t": "<b>Cigüeñal (taller).</b> Con el cárter separado (fig. 8), saca el [[1|cigüeñal]] con la herramienta 90890-01135. Mide el descentramiento: límite 0,045 mm. Gira el [[6|rodamiento]] a mano. Al armar: instalador del cigüeñal."},
    {"m": {"4": [230, 130], "2": [330, 0], "3": [330, 120], "5": [-10, 210]},
     "t": "<b>Por dentro.</b> La [[4|biela]] gira en el [[3|rodamiento de agujas]] sobre el [[2|muñón]], metido a presión entre la [[5|contrapesa derecha]] y la izquierda. No se desarma en el taller: con juego lateral fuera de 0,11–0,41 mm va el conjunto."},
]
d["textoArmado"] = "Armado, con el eje del cigüeñal hacia ti: la contrapesa de adelante con su rodamiento, la de atrás asomando, la biela que sube al pistón y el pasador con sus seguros."
d["sujeta"] = {"10": ["9"], "9": ["8"], "8": ["11"], "1": ["6", "7"]}
d["v2"] = {"inicio": "Piezas del cigüeñal y el pistón", "con3d": ["6"], "toqueExtra": [],
           "grupos": [
               {"id": "piston", "nombre": "Pistón, pasador y anillos", "corto": "Pistón", "piezas": ["8", "9", "11"],
                "torn": [{"nombre": "Seguros del pasador", "corto": "Seguros", "ids": ["10"], "cant": 2}], "pasos": [0, 1], "marca": [620, 120]},
               {"id": "ciguenal", "nombre": "Cigüeñal y biela", "corto": "Cigüeñal", "piezas": ["1", "5", "4", "2", "3", "6"],
                "torn": [{"nombre": "Chaveta del generador", "corto": "Chaveta", "ids": ["7"], "cant": 1}], "pasos": [2, 3], "marca": [640, 560]},
           ]}

OKC = lambda n: [["ok", f"Nombre, código y cantidad: {CAT_P}, ref. {n}."]]
AP = {"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}
def F(n, *v, cert=None, **cd):
    b = e["fichas"][n]; c = dict(AP); c.update(cd)
    f = {"nombre": NOM[n], "cat": b["cat"], "codigo": b["codigo"], "certeza": OKC(n) + (cert or [])}
    f.update(zip(("que", "sirve", "sintomas", "fallas", "decision", "porque", "dif", "cuando", "arrastra", "conecta"), v))
    f["certezaDe"] = c
    return f
CPI = ["ok", f"Medidas del pistón, los anillos y el pasador, marcas y flecha al escape: {T_PIS}."]
CCI = ["ok", f"Descentramiento, juego lateral de la biela, herramientas: {T_CIG}."]
CSO = ["ok", f"Sobremedidas 0,50 y 1,00 mm de pistón y anillos: {CAT_P}."]
fi = {}
fi["1"] = F("1", "El eje de acero del motor, armado a presión: dos mitades unidas por el [[2|muñón]], con la [[4|biela]] en medio. Del lado izquierdo sale el eje cónico del generador.",
    "Convierte el sube y baja del [[8|pistón]] en giro, que pasa al embrague y a la caja.",
    ["Golpeteo grave desde abajo del motor que sube con las rpm.", "Vibración rara en todo el motor.", "Limaduras en el aceite."],
    [["desgaste", "Con aceite viejo o poco aceite se gasta el rodamiento de la biela."], ["maluso", "Pasarse de rpm en frío lo castiga."]],
    "cambia", "Se cambia completo si el descentramiento pasa de 0,045 mm o la biela tiene juego de más (manual, p. 4-63 y 4-64). Hay talleres que lo rectifican y le cambian biela y muñón, pero el manual pide el conjunto.", "taller",
    "No tiene mantenimiento propio: lo cuida el aceite a tiempo.",
    ["Cigüeñal descentrado → vibra y castiga los rodamientos → el motor se daña."], ["4", "6", "5", "7"], cert=[CCI], porque="ok")
fi["2"] = F("2", "El eje corto que une las dos mitades del cigüeñal por arriba; sobre él gira la [[4|biela]].",
    "Es el codo del cigüeñal: el punto donde la biela empuja para hacerlo girar.",
    ["Golpeteo grave desde abajo del motor."],
    [["desgaste", "Con aceite sucio se marca donde corren las agujas."]],
    "cambia", "Va metido a presión: no se cambia suelto en el taller; si está marcado, va el cigüeñal completo.", "taller",
    "Solo cuando se abre el cárter.",
    ["Muñón marcado → la biela golpea → se daña el cigüeñal entero."], ["4", "3", "1"])
fi["3"] = F("3", "El rodamiento de agujas que va dentro del ojo grande de la [[4|biela]], sobre el [[2|muñón]].",
    "Deja girar la biela con poco roce, a muchas rpm.",
    ["Golpeteo grave que sube con las rpm.", "Juego de la biela al moverla hacia arriba y abajo."],
    [["desgaste", "Se gasta si el aceite está viejo o el nivel bajo."]],
    "cambia", "Viene armado en el cigüeñal: con juego, va el conjunto.", "taller",
    "Revísalo cuando se abra el cárter: la biela no debe tener juego hacia arriba y abajo.",
    ["Agujas gastadas → la biela golpea → el muñón se marca."], ["4", "2"])
fi["4"] = F("4", "La barra de acero que une el [[8|pistón]] con el cigüeñal: el ojo chico arriba, en el [[9|pasador]], y el grande abajo, en el [[2|muñón]].",
    "Lleva el empuje del pistón al cigüeñal y lo hace girar.",
    ["Golpeteo desde abajo del motor.", "Juego lateral de más al moverla de lado."],
    [["desgaste", "Con aceite viejo se gastan los dos ojos."], ["maluso", "Si el motor se recalienta o se queda sin aceite, se puede partir."]],
    "cambia", "Juego lateral en el ojo grande: 0,11 a 0,41 mm (manual, p. 4-64). Fuera de eso, va el cigüeñal completo.", "taller",
    "Revísala cuando se abra el motor.",
    ["Biela con juego → golpea → puede partirse y romper el cárter."], ["2", "3", "9", "8"], cert=[CCI], porque="ok")
fi["5"] = F("5", "La contrapesa de adelante del cigüeñal, con el eje estriado que va hacia el embrague.",
    "Hace de contrapeso: equilibra el peso del pistón y la biela para que el motor no vibre, y saca el giro hacia el embrague.",
    ["Vibración rara en el motor.", "Estrías gastadas en el eje."],
    [["golpe", "Un golpe al armar la descentra."]],
    "cambia", "No se vende suelta: va con el cigüeñal completo.", "taller",
    "Solo cuando se abre el cárter.",
    ["Contrapesa descentrada → vibra → castiga los rodamientos."], ["1", "6"])
fi["6"] = F("6", "El rodamiento de bolas grande donde gira el eje del cigüeñal, metido en el cárter.",
    "Sostiene el cigüeñal centrado y lo deja girar suave.",
    ["Ronquido desde abajo del motor que sube con las rpm.", "Aspereza o juego al girarlo con la mano."],
    [["desgaste", "Se gasta con los km y con aceite sucio."]],
    "cambia", "Con aspereza o juego va nuevo, montado a presión y aceitado (manual, p. 4-65).", "taller",
    "Gíralo con la mano cuando se abra el cárter.",
    ["Rodamiento gastado → el cigüeñal se descentra → golpea y vibra."], ["1", "5"], cert=[CCI])
fi["7"] = F("7", "La chaveta de media luna del eje cónico del cigüeñal, lado izquierdo.",
    "Pone en su sitio el rotor del generador para que el encendido quede a tiempo.",
    ["Encendido fuera de tiempo: arranca mal o pierde fuerza.", "Chaveta cortada al quitar el rotor."],
    [["maluso", "Si la tuerca del rotor queda floja, la chaveta se corta."]],
    "cambia", "Cortada o marcada, va nueva: es barata.", "taller",
    "Revísala cuando se quite el generador.",
    ["Chaveta cortada → el rotor se corre → la chispa sale a destiempo."], ["1"])
fi["8"] = F("8", "El pistón de aluminio que sube y baja dentro del cilindro, con tres ranuras para los [[11|anillos]] y una flecha en la cabeza.",
    "Recibe la explosión y empuja la [[4|biela]]; con los anillos, sella la cámara.",
    ["Humo azul y consumo de aceite.", "Golpeteo metálico en frío (cascabeleo).", "Pierde fuerza y compresión."],
    [["desgaste", "Se gasta la falda contra el cilindro."], ["maluso", "Si el motor se recalienta, se pega o se raya."]],
    "cambia", "Juego con el cilindro: 0,020 a 0,035 mm, límite 0,15 mm. Fuera de eso: cilindro rectificado y pistón y anillos de sobremedida (0,50 o 1,00 mm), o cilindro nuevo.", "taller",
    "Revísalo cuando se baje el cilindro.",
    ["Pistón gastado → pasa aceite a la cámara → humo azul y bujía sucia."], ["11", "9", "10", "4"], cert=[CPI, CSO], porque="ok")
fi["9"] = F("9", "El eje hueco de acero que une el [[8|pistón]] con el ojo chico de la [[4|biela]].",
    "Deja que la biela oscile mientras el pistón sube y baja.",
    ["Golpeteo seco arriba del motor."],
    [["desgaste", "Se gasta y le da juego al ojo chico de la biela."]],
    "cambia", "Diámetro de 12,996 a 13,000 mm, límite 12,976 mm (manual, p. 4-33). Por debajo, va nuevo.", "taller",
    "Revísalo cuando se baje el cilindro.",
    ["Pasador gastado → golpea → se agranda el ojo de la biela."], ["8", "10", "4"], cert=[CPI], porque="ok")
fi["10"] = F("10", "Los dos aros de alambre que trancan el [[9|pasador]] en el [[8|pistón]], uno a cada lado.",
    "No dejan que el pasador se corra y raye el cilindro.",
    ["Raya vertical en el cilindro."],
    [["maluso", "Reutilizado o mal metido, se sale de su ranura."]],
    "cambia", "Van nuevos en cada armado (manual, p. 4-34); antes de meterlos, tapa la boca del cárter con un trapo para que no caigan adentro.", "taller",
    "Nuevos cada vez que se saque el pasador.",
    ["Seguro suelto → el pasador se corre → raya el cilindro."], ["9", "8"], cert=[CPI])
fi["11"] = F("11", "Tres aros que van en las ranuras del [[8|pistón]]: el de arriba, el segundo y el de aceite.",
    "Sellan la cámara para que no pase la compresión al cárter y raspan el aceite de la pared del cilindro.",
    ["Humo azul y consumo de aceite.", "Pierde fuerza y le cuesta arrancar.", "Sale vapor por el respiradero del cárter."],
    [["desgaste", "Se gastan con los km y pierden tensión."], ["maluso", "Con aceite viejo se pegan en su ranura."]],
    "cambia", "Abertura del de arriba: 0,10 a 0,20 mm, límite 0,40 mm (manual, p. 4-32). Fuera de eso, el juego completo nuevo, del mismo tamaño que el pistón.", "taller",
    "Revísalos cuando se baje el cilindro.",
    ["Anillos gastados → pasa compresión al cárter → humo, aceite consumido y menos fuerza."], ["8", "9"], cert=[CPI, CSO], porque="ok")
fi["9"]["cat"] = "PASADOR, PISTON · 1 pieza"
fi["10"]["certezaDe"]["porque"] = "ok"
d["fichas"] = fi

S = lambda ang, tiempo, **k: dict(ang=ang, tiempo=tiempo, **k)
d["funciona"] = {"vbCelular": "0 0 480 880", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Admisión.</b> El [[8|pistón]] baja del punto muerto superior y chupa la mezcla de aire y gasolina por la válvula de admisión. El cigüeñal da media vuelta: 180°.",
     "s": S(180, "Admisión", mezcla=1, adm=1)},
    {"t": "<b>2 · Compresión.</b> Con las válvulas cerradas, el pistón sube y aprieta la mezcla. Los [[11|anillos]] sellan contra el cilindro para que no se escape. Cigüeñal: 360°.",
     "s": S(360, "Compresión", mezcla=1)},
    {"t": "<b>3 · Explosión.</b> Salta la chispa, la mezcla se quema y empuja el pistón hacia abajo con fuerza. La [[4|biela]] convierte ese empujón en giro del [[1|cigüeñal]]: 540°.",
     "s": S(540, "Explosión", chispa=1, llama=1, fuerza="Empuja")},
    {"t": "<b>4 · Escape.</b> El pistón vuelve a subir y saca los gases quemados por la válvula de escape. Con dos vueltas (720°) termina el ciclo y vuelve a empezar.",
     "s": S(720, "Escape", humo=1, esc=1)},
    {"t": "<b>5 · Equilibrio.</b> Las mitades del cigüeñal hacen de contrapeso y equilibran el peso del pistón y la biela: por eso el motor gira parejo y no vibra. El [[6|rodamiento]] lo mantiene centrado.",
     "s": S(900, "Admisión", mezcla=1, adm=1)},
    {"t": "<b>6 · Anillos gastados.</b> En la explosión los gases pasan por los anillos al cárter: el motor pierde fuerza, sube aceite a la cámara y sale humo azul. Toca medir y cambiar anillos.",
     "s": S(1260, "Explosión", llama=1, sopla=1, anillos="Dejan pasar", fuerza="Poca")},
]}
d["cadenas"] = [
    {"t": "Aceite vencido", "p": [["3", "Las agujas trabajan con aceite sucio y se gastan."], ["4", "La biela toma juego y golpea."], ["2", "El muñón se marca: va el cigüeñal completo."]]},
    {"t": "Anillos gastados", "p": [["11", "Ya no sellan contra el cilindro."], ["8", "Sube aceite a la cámara y se quema: humo azul."], ["1", "Pasa menos fuerza al cigüeñal y el motor rinde poco."]]},
    {"t": "Seguro reutilizado", "p": [["10", "Pierde tensión y se sale de su ranura."], ["9", "El pasador se corre hacia un lado."], ["8", "Raya el cilindro: toca rectificar con pistón de sobremedida."]]},
]
c0 = dict(e["cuando"][0])
c0["que"] = "Aceite del motor (cuida biela y pistón)"
c0["cuando"] = "A los <b>1.000 km</b> y cada <b>2.000 km</b>."
d["cuando"] = [c0]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · Crypton FI 115 · fig. 8".replace("fig. 8", "fig. 2"),
               "titulo": "Cigüeñal y pistón",
               "aviso": "La figura trae el cigüeñal completo (con biela, muñón y rodamiento de agujas, que vienen armados), su rodamiento, la chaveta del generador y el pistón con pasador, seguros y anillos de medida normal; el catálogo también trae pistón y anillos de sobremedida."}
d["visor"] = {"titulo": "Cigüeñal y pistón", "sub": "Fig. 2 · 11 piezas · dibujo TallerYa"}
d["textos"] = {"pestanasAria": "Qué ver del cigüeñal y el pistón",
    "laminaAria": "Dibujo del cigüeñal y el pistón de la Crypton FI 115 con el eje del cigüeñal hacia ti: las contrapesas, la biela, el pistón con sus anillos y el pasador. Cada grupo abre sus piezas.",
    "introFunciona": "Cómo el pistón, la biela y el cigüeñal convierten la explosión en giro, en cuatro tiempos.",
    "introCadenas": "El aceite viejo y unos anillos gastados no fallan solos: se llevan la biela, el pistón y el cilindro.",
    "introCuando": "El cigüeñal y el pistón no tienen cambio por km: los cuida el aceite a tiempo."}
d["pie"] = "TallerYa · piloto de esquema v2 · 29-nov-2026 · solo local"
d["sistema"] = "Cigüeñal y pistón"
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades, códigos y sobremedidas (0,50 y 1,00 mm): {CAT_P}.",
               f"Trapo en la boca del cárter, pasador sin martillo, marcas de los anillos hacia arriba, flecha al escape, seguros nuevos (p. 4-34), juego pistón-cilindro (0,020 a 0,035 mm, límite 0,15), abertura de anillos y pasador: {T_PIS}.",
               f"Herramienta 90890-01135, descentramiento (límite 0,045 mm), juego lateral de la biela (0,11 a 0,41 mm), rodamientos con aceite e instalador del cigüeñal: {T_CIG}.",
               "Aceite a los 1.000 km y cada 2.000 km: manual del propietario Crypton FI (T115FL-5), cuadro, fila 20."],
    "aproximado": ["Dibujo: vista con el eje del cigüeñal hacia el lector, proporciones aproximadas.",
                   "«Cómo funciona»: esquema de un motor de cuatro tiempos; ángulos redondos para mostrar la idea.",
                   "Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller."],
    "lista": [CAT_P + ".", T_PIS + ".", T_CIG + ".", "Manual del propietario Crypton FI (T115FL-5)."]}
d["pendientes"] = ["Cigüeñal y pistón sin tarea en garaje/intervalos (no tienen cambio por km; «Cuándo» solo trae el aceite).",
                   "Medidas de la falda del pistón (49,970 a 49,985 mm) y del cilindro (50,000 a 50,010 mm) quedan en el manual; la ficha da solo el juego."]
(M / "datos" / f"{L}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
if (M / "datos" / f"{L}.hallazgos.json").exists():
    subprocess.run([PY, str(M / "aplicar_hallazgos.py"), "--reaplicar", L], cwd=M)
subprocess.run([PY, str(M / "separar_numeros.py"), f"datos/{L}.json", "--escribir"], cwd=M)
print("escrito", L)
