"""Arma motor/datos/nmax-fig17.json (brazo trasero y amortiguadores NMAX 155) desde el esqueleto (sin hermana).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig17.py"""
import json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig17"
d = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
F = d["fichas"]

def com(i, n, tipo, x, y, p=None, vis="exp", oculto=True, et=(0, -26)):
    q = {"id": i, "n": n, "comun": tipo, "p": dict(p or {}, x=x, y=y), "anc": [x, y], "et": list(et), "vis": vis}
    if oculto: q["oculto"] = True
    return q
def arte(i, n, fn, args, anc, et, vis="arm"):
    return {"id": i, "n": n, "arte": fn, "args": args, "anc": anc, "et": et, "vis": vis}

T = {"cabeza": 9, "brida": 11, "largo": 34, "d": 9}
piezas = [
    arte("14b", "14", "arteAmort", [470, 118, 500, 368, True], [492, 300], [52, -6]),
    com("16b", "16", "tornillo", 470, 118, T), com("17c", "17", "arandela", 472, 117, {"r": 11, "ri": 6}), com("17d", "17", "arandela", 476, 115, {"r": 11, "ri": 6}),
    com("18b", "18", "tuerca", 480, 112, {"r": 10}), com("15b", "15", "tornillo", 500, 368, T),
    arte("1", "1", "arteBrazo", [], [560, 470], [10, 60]),
    com("9", "9", "buje", 676, 465, {"r": 16, "ri": 10, "largo": 12}),
    com("3b", "3", "reten", 672, 467, {"r": 22, "ri": 12}),
    com("4", "4", "rodamiento", 668, 470, {"r": 22, "ri": 11}),
    com("3", "3", "reten", 664, 472, {"r": 22, "ri": 12}),
    com("5", "5", "buje", 660, 475, {"r": 15, "ri": 10, "largo": 12}),
    com("2", "2", "buje", 454, 404, {"r": 15, "ri": 8, "largo": 22, "material": "caucho"}),
    {"id": "6", "n": "6", "comun": "placa", "p": {"x": 668, "y": 470, "contorno": [[-38, -26], [44, -24], [30, 40], [-30, 34]], "huecos": [[-34, -24, 4], [40, -22, 4], [22, 38, 4]], "e": 6, "material": "acero"}, "anc": [690, 500], "et": [56, 40], "vis": "arm"},
    com("7", "7", "tornillo", 634, 446, {"cabeza": 6, "brida": 8, "largo": 18, "d": 6}),
    com("7b", "7", "tornillo", 708, 448, {"cabeza": 6, "brida": 8, "largo": 18, "d": 6}),
    com("7c", "7", "tornillo", 690, 508, {"cabeza": 6, "brida": 8, "largo": 18, "d": 6}),
    {"id": "8", "n": "8", "comun": "placa", "p": {"x": 712, "y": 420, "contorno": [[-8, 22], [8, 26], [14, -4], [26, -14], [20, -22], [4, -8]], "huecos": [[0, 22, 3]], "e": 3, "material": "acero"}, "anc": [722, 408], "et": [48, -26], "vis": "arm"},
    {"id": "11", "n": "11", "comun": "placa", "p": {"x": 330, "y": 466, "contorno": [[-10, 10], [10, 12], [14, -10], [4, -22], [-6, -14]], "huecos": [[0, 4, 3]], "e": 3, "material": "acero"}, "anc": [330, 458], "et": [-30, -50], "vis": "arm"},
    com("12", "12", "tornillo", 330, 470, {"cabeza": 6, "brida": 8, "largo": 16, "d": 6}),
    com("13", "13", "abrazadera", 520, 446, {"r": 8, "giro": -90}, vis="arm", oculto=False, et=(0, -40)),
    com("10", "10", "tornillo", 232, 428, {"cabeza": 10, "brida": 13, "largo": 60, "d": 10}, vis="arm", oculto=False, et=(-50, -30)),
    com("10b", "10", "tornillo", 248, 558, {"cabeza": 10, "brida": 13, "largo": 60, "d": 10}, vis="arm", oculto=False, et=(-58, -4)),
    arte("14", "14", "arteAmort", [420, 150, 454, 404, False], [436, 276], [-60, 0]),
    com("17a", "17", "arandela", 424, 148, {"r": 11, "ri": 6}), com("17b", "17", "arandela", 428, 146, {"r": 11, "ri": 6}),
    com("18", "18", "tuerca", 432, 143, {"r": 10}),
    com("16", "16", "tornillo", 420, 150, T, vis="arm", oculto=False, et=(-44, -34)),
    com("15", "15", "tornillo", 454, 404, T, vis="arm", oculto=False, et=(-40, 40)),
]
d["piezas"] = piezas
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["arte"] = L
d["comun"] = {"atras": [0.5, -0.32], "sombra": "url(#saSombra)", "colores": {"acero": "url(#saAcero)", "cromo": "url(#saCromo)", "plast": "url(#saAlum)"}}
d["encuadreArmado"] = [130, 30, 720, 560]

def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision,
                porque=porque, dif=dif, cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}, **(cd or {})))

ficha("1", "Brazo trasero",
      "La pieza de aluminio fundido que va atornillada al motor con dos [[10|pernos]] y llega hasta la punta del eje de la rueda, al otro lado de la caja de la transmisión.",
      "Sostiene la punta del eje con su [[4|rodamiento]], recibe el [[14|amortiguador]] de su lado y lleva la manguera del freno trasero.",
      ["Golpe o zumbido atrás que sube con la velocidad.", "La rueda trasera tiene juego de lado.", "El escape o el brazo muestran una raja después de un golpe."],
      [["golpe", "Una caída o un hueco fuerte lo raja o lo tuerce."], ["vibracion", "Con los pernos flojos, los asientos del motor se gastan."]],
      "cambia", "Rajado o torcido va nuevo: el aluminio fundido no se suelda ni se endereza. Lo que se cambia aparte son el rodamiento, los retenes y los collares.",
      "taller", "Revisa sus pernos con las fijaciones del chasis cada 6.000 km o 6 meses.",
      ["Pernos flojos → el brazo trabaja suelto → la rueda se desalinea y el rodamiento se daña."], ["10", "4", "14"], {"cuando": "ok"})
ficha("2", "Caucho del amortiguador",
      "El buje de caucho que va en el ojo del brazo donde se atornilla el [[14|amortiguador]] de ese lado.",
      "Absorbe la vibración entre el amortiguador y el brazo y deja que el ojo gire un poco.",
      ["Golpeteo atrás en los huecos.", "El amortiguador se mueve en su perno."],
      [["desgaste", "Con los años el caucho se endurece, se raja o se ovaliza."]],
      "cambia", "Rajado o con juego va nuevo; es barato y se cambia con el amortiguador fuera.",
      "media", "Míralo cada vez que quites el amortiguador.",
      ["Caucho rajado → el amortiguador golpea en su perno → ruido y perno gastado."], ["14", "15"])
ficha("3", "Retenes del brazo",
      "Los dos retenes de caucho, uno a cada lado del [[4|rodamiento]] del brazo.",
      "Guardan la grasa del rodamiento y no dejan entrar agua ni barro.",
      ["Grasa café alrededor de la tapa.", "El rodamiento del brazo suena pronto."],
      [["desgaste", "El labio se endurece y se raja con los años."], ["maluso", "El chorro a presión en la tapa le mete agua."]],
      "cambia", "Van nuevos cada vez que se sacan, porque al sacarlos se doblan.",
      "taller", "Cámbialos junto con el rodamiento.",
      ["Retén rajado → entra agua → rodamiento oxidado."], ["4", "5", "9"])
ficha("4", "Rodamiento del brazo",
      "El rodamiento de bolas que va en la punta del [[1|brazo trasero]], entre los dos [[3|retenes]].",
      "Sostiene la punta del eje de la rueda, que gira: así el eje no trabaja solo desde la caja de la transmisión.",
      ["Zumbido atrás que sube con la velocidad.", "La rueda trasera tiene juego de lado.", "Gira áspero con el brazo fuera."],
      [["desgaste", "Con los km se gastan las bolas y las pistas."], ["humedad", "Agua que pasa los retenes lo oxida."]],
      "cambia", "No se repara: va nuevo con retenes nuevos, empujado por la pista de afuera.",
      "taller", "Revisa que gire suave junto con los rodamientos de las ruedas, cada 6.000 km o 6 meses.",
      ["Rodamiento gastado → juego en la punta del eje → la rueda trasera se mueve de lado."], ["3", "5", "1"])
ficha("5", "Collar de afuera",
      "El buje de acero que va por fuera del [[4|rodamiento]], debajo de la [[6|tapa]].",
      "Da la superficie lisa donde roza el labio del [[3|retén]] de afuera y centra la punta del eje.",
      ["Retén que se gasta rápido."],
      [["humedad", "Se oxida y raya el labio del retén."]],
      "repara", "Se limpia y se engrasa; rayado o picado va nuevo.",
      "media", "Límpialo cuando cambies el rodamiento.",
      ["Collar oxidado → raya el retén → entra agua al rodamiento."], ["3", "4"])
ficha("6", "Tapa del brazo",
      "La tapa de aluminio que cierra la punta del [[1|brazo trasero]], sujeta con tres [[7|tornillos]].",
      "Protege el [[4|rodamiento]] y la punta del eje del agua y del barro.",
      ["Barro o agua dentro de la punta del brazo.", "Tapa floja o que suena."],
      [["golpe", "Un golpe la raja."], ["vibracion", "Con los tornillos flojos se suelta."]],
      "cambia", "Rajada va nueva; si solo está floja, basta con apretar sus tornillos.",
      "media", "Revísala cuando laves la moto.",
      ["Tapa rajada → entra agua → rodamiento oxidado."], ["7", "8", "1"])
ficha("7", "Tornillos de la tapa",
      "Los tres tornillos de la [[6|tapa]]; uno también sujeta el [[8|soporte de la manguera en la tapa]].",
      "Mantienen la tapa cerrada y el soporte firme.",
      ["Tapa floja.", "La manguera del freno se mueve en la punta del brazo."],
      [["vibracion", "Se aflojan sin el apriete."], ["maluso", "Se barren con una punta que no es la del tornillo."]],
      "cambia", "Barridos van nuevos; se aprietan al torque del manual de servicio.",
      "media", "Revísalos cuando quites la tapa.",
      ["Tornillo flojo → la tapa y el soporte se sueltan → la manguera roza."], ["6", "8"])
ficha("8", "Soporte de la manguera en la tapa",
      "La platina que va bajo uno de los [[7|tornillos]] de la [[6|tapa]] y guía la manguera del freno trasero.",
      "Mantiene la manguera lejos de la rueda y del escape.",
      ["La manguera roza la llanta o el escape.", "Soporte doblado."],
      [["golpe", "Se dobla al montar o desmontar la rueda."]],
      "repara", "Se endereza con cuidado si está poco doblado; rajado va nuevo. La manguera no se suelta del freno: no hace falta purgar.",
      "media", "Míralo cuando quites el brazo.",
      ["Soporte doblado → la manguera roza → se gasta y bota líquido de freno."], ["7", "6"])
ficha("9", "Collar de adentro",
      "El buje de acero que va entre la rueda y el [[4|rodamiento]] del brazo, del lado de adentro.",
      "Separa la rueda del brazo a la medida y da apoyo al [[3|retén]] de adentro.",
      ["La rueda queda corrida.", "Retén de adentro gastado."],
      [["humedad", "Se oxida y raya el retén."], ["maluso", "Se pierde al sacar el brazo si no se mira."]],
      "repara", "Se limpia y se engrasa; rayado va nuevo. No lo olvides al armar.",
      "media", "Míralo cada vez que quites el brazo.",
      ["Collar olvidado → el brazo aprieta mal la rueda → rodamiento y estrías sufren."], ["3", "1"])
ficha("10", "Pernos del brazo",
      "Los dos pernos con brida que fijan el [[1|brazo trasero]] al motor.",
      "Unen el brazo y el motor en un solo bloque.",
      ["Golpe atrás al acelerar o frenar.", "Rueda trasera desalineada."],
      [["vibracion", "Sin el apriete se aflojan."], ["maluso", "Con llave de impacto se barre la rosca del motor."]],
      "cambia", "Se aprietan al torque del manual de servicio; con la rosca dañada van nuevos.",
      "taller", "Revísalos con las fijaciones del chasis cada 6.000 km o 6 meses.",
      ["Perno flojo → el brazo se mueve → el rodamiento y la rueda sufren."], ["1"], {"cuando": "ok"})
ficha("11", "Soporte de la manguera en el brazo",
      "La platina que va adelante en el [[1|brazo trasero]], con un [[12|tornillo]], y guía la manguera del freno.",
      "Sujeta la manguera para que no cuelgue ni roce.",
      ["La manguera cuelga o roza.", "Soporte doblado."],
      [["golpe", "Se dobla al trabajar en el brazo."]],
      "repara", "Se endereza si está poco doblado; rajado va nuevo.",
      "media", "Míralo cuando quites el brazo.",
      ["Soporte suelto → la manguera roza → se gasta."], ["12", "13"])
ficha("12", "Tornillo del soporte",
      "El tornillo que sujeta el [[11|soporte de la manguera en el brazo]].",
      "Mantiene el soporte firme.",
      ["Soporte flojo."],
      [["vibracion", "Se afloja sin el apriete."]],
      "cambia", "Barrido va nuevo; se aprieta firme, sin pasarse en el aluminio.",
      "media", "Revísalo cuando quites el brazo.",
      ["Tornillo flojo → el soporte se mueve → la manguera roza."], ["11"])
ficha("13", "Abrazadera de la manguera",
      "La grapa que sujeta la manguera del freno al [[1|brazo trasero]].",
      "Mantiene la manguera en su camino a lo largo del brazo.",
      ["Manguera suelta a mitad del brazo."],
      [["desgaste", "Se rompe con el sol y el calor."]],
      "cambia", "Rota va nueva; es barata.",
      "media", "Mírala cuando laves la moto.",
      ["Grapa rota → la manguera se mueve → roza con la rueda."], ["11", "1"])
ficha("14", "Amortiguadores",
      "Los dos amortiguadores traseros, uno a cada lado: el de este lado va al [[1|brazo trasero]] y el del otro, al motor. Cada uno trae resorte, depósito de aceite y aro de precarga.",
      "Sostienen el motor y la rueda desde el chasis: el resorte aguanta el peso y el aceite frena el rebote.",
      ["La moto rebota varias veces después de un hueco.", "Aceite en el cuerpo del amortiguador.", "Golpe seco atrás o la cola muy baja con pasajero."],
      [["desgaste", "Con los km el aceite pierde fuerza y el retén interno bota aceite."], ["golpe", "Un golpe dobla el vástago."]],
      "cambia", "No se desarman en el taller común: van nuevos, y en par aunque solo falle uno. La precarga se ajusta igual en los dos: posición 1 estándar, 2 dura.",
      "media", "Revisa su funcionamiento y que no boten aceite cada 6.000 km o 6 meses.",
      ["Amortiguador sin aceite → la moto rebota → la llanta pierde agarre en los huecos."], ["15", "16", "2"], {"porque": "ok", "cuando": "ok"})
ficha("15", "Pernos de abajo",
      "Los dos pernos con brida de la parte de abajo de los [[14|amortiguadores]]: uno al [[1|brazo trasero]] (por el [[2|caucho]]) y otro al motor.",
      "Sujetan la punta de abajo de cada amortiguador.",
      ["Golpeteo atrás.", "Amortiguador flojo abajo."],
      [["vibracion", "Se aflojan sin el apriete."]],
      "cambia", "Gastados o con la rosca dañada van nuevos; se aprietan al torque del manual de servicio.",
      "media", "Revísalos con las fijaciones del chasis cada 6.000 km o 6 meses.",
      ["Perno flojo → el amortiguador golpea → el ojo y el caucho se gastan."], ["14", "2"], {"cuando": "ok"})
ficha("16", "Pernos de arriba",
      "Los dos pernos largos de arriba que unen cada [[14|amortiguador]] al chasis, con su [[18|tuerca]].",
      "Sujetan la punta de arriba de cada amortiguador.",
      ["Golpeteo atrás.", "Amortiguador flojo arriba."],
      [["vibracion", "Se aflojan si la tuerca no tiene el apriete."]],
      "cambia", "Torcidos o con la rosca dañada van nuevos; tuerca al torque del manual de servicio.",
      "media", "Revísalos con las fijaciones del chasis cada 6.000 km o 6 meses.",
      ["Perno flojo → golpe arriba → el ojo del amortiguador se ovaliza."], ["14", "18", "17"], {"cuando": "ok"})
ficha("17", "Arandelas",
      "Las cuatro arandelas planas de los [[16|pernos de arriba]], una a cada lado del ojo del [[14|amortiguador]].",
      "Reparten el apriete y protegen el ojo del amortiguador.",
      ["Marcas en el ojo del amortiguador."],
      [["desgaste", "Se marcan con los aprietes."]],
      "cambia", "Se vuelven a usar si están planas; marcadas van nuevas.",
      "media", "Revísalas cuando quites los amortiguadores.",
      ["Arandela olvidada → el ojo se marca → el amortiguador queda flojo."], ["16", "18"])
ficha("18", "Tuercas",
      "Las dos tuercas de los [[16|pernos de arriba]].",
      "Aprietan cada perno de arriba contra el chasis.",
      ["Perno de arriba flojo."],
      [["vibracion", "Se aflojan sin el apriete."]],
      "cambia", "Con la rosca dañada van nuevas; al torque del manual de servicio.",
      "media", "Revísalas con las fijaciones del chasis cada 6.000 km o 6 meses.",
      ["Tuerca floja → perno flojo → golpe arriba."], ["16"], {"cuando": "ok"})

d["v2"]["grupos"] = [
    {"id": "soportes", "nombre": "Soportes de la manguera", "corto": "Soportes", "piezas": ["11", "13"],
     "torn": [{"nombre": "Tornillo del soporte", "corto": "Tornillo", "ids": ["12"], "cant": 1}], "pasos": [0]},
    {"id": "amort", "nombre": "Amortiguadores", "corto": "Amortiguadores", "piezas": ["14", "14b"],
     "torn": [{"nombre": "Pernos de abajo", "corto": "Pernos abajo", "ids": ["15", "15b"], "cant": 2},
              {"nombre": "Pernos de arriba", "corto": "Pernos arriba", "ids": ["16", "16b"], "cant": 2},
              {"nombre": "Arandelas", "corto": "Arandelas", "ids": ["17a", "17b", "17c", "17d"], "cant": 4},
              {"nombre": "Tuercas", "corto": "Tuercas", "ids": ["18", "18b"], "cant": 2}], "pasos": [1, 2]},
    {"id": "brazo", "nombre": "Brazo, rodamiento y retenes", "corto": "Brazo", "piezas": ["1", "6", "8", "9", "4", "3", "3b", "5", "2"],
     "torn": [{"nombre": "Tornillos de la tapa", "corto": "Tornillos", "ids": ["7", "7b", "7c"], "cant": 3},
              {"nombre": "Pernos del brazo", "corto": "Pernos", "ids": ["10", "10b"], "cant": 2}], "pasos": [3, 4], "marca": [330, 545]},
]
d["pasos"] = [
    {"m": {"11": [-110, -70], "12": [-140, -40], "13": [0, 70]},
     "t": "<b>Moto calzada y soportes.</b> Gato central y un bloque firme bajo el motor: al soltar los amortiguadores, motor y rueda bajan. Quita el escape (fig. 9) y suelta la [[13|abrazadera]] y el [[11|soporte]] de la manguera."},
    {"m": {"14": [-240, 0], "15": [-180, 100], "16": [-340, 30], "17a": [-300, 20], "17b": [-160, -30], "18": [-120, -50]},
     "t": "<b>Amortiguador de este lado.</b> Quita el [[15|perno de abajo]] y el [[16|de arriba]] con su [[18|tuerca]] y [[17|arandelas]]; sale el [[14|amortiguador]]. Al armar: pernos al torque del manual."},
    {"m": {"14b": [250, -10], "16b": [330, -20], "17c": [290, -10], "17d": [240, 0], "18b": [200, 10], "15b": [300, 40]},
     "t": "<b>El otro amortiguador.</b> Solo si los cambias (van en par): perno de abajo, al motor, y perno de arriba con tuerca y arandelas. Al armar: la misma precarga en los dos."},
    {"m": {"1": [0, 90], "6": [150, 110], "7": [150, 140], "7b": [180, 110], "7c": [170, 160], "8": [180, 70], "9": [40, -140], "10": [-160, 0], "10b": [-160, 30]},
     "t": "<b>Brazo.</b> Suelta y cuelga el cáliper (fig. 24) sin estirar la manguera. Quita los [[7|tornillos]] de la [[6|tapa]] y los [[10|pernos]]; saca el [[1|brazo]] del eje y el [[9|collar]] de adentro. Al armar: collar en su sitio."},
    {"m": {"4": [120, -120], "3": [150, -160], "3b": [70, -60], "5": [190, -190], "2": [0, -90]},
     "t": "<b>Rodamiento y caucho.</b> Solo si suena o tiene juego: saca el [[5|collar]] y los dos [[3|retenes]] y bota el [[4|rodamiento]]. Cambia el [[2|caucho]] si está rajado. Al armar: rodamiento y retenes nuevos, con grasa."},
]
d["sujeta"] = {"12": ["11"], "15": ["14", "2"], "16": ["14", "17"], "18": ["16"], "15b": ["14b"], "16b": ["14b"], "18b": ["16b"],
               "14": ["1"], "7": ["6", "8"], "10": ["1"], "1": ["9", "4"], "6": ["5"], "5": ["3"], "3": ["4"]}
d["nombres"] = {n: F[n]["nombre"] for n in F}
d["ordenChips"] = ["11", "12", "13", "14", "15", "16", "17", "18", "1", "6", "7", "8", "9", "10", "4", "3", "5", "2"]
d["ocultas"] = ["2", "3", "4", "5", "7", "9", "12", "17", "18"]

d["funciona"] = {"vbCelular": "0 0 470 880", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Un solo bloque.</b> El motor y el [[1|brazo trasero]] van unidos y giran juntos sobre el soporte del motor. Los dos [[14|amortiguadores]] los sostienen desde el chasis.", "s": {"giro": 0}},
    {"t": "<b>2 · El hueco.</b> La rueda sube, el bloque gira sobre el soporte y los amortiguadores se acortan: el resorte se comprime y aguanta el golpe.", "s": {"giro": 7}},
    {"t": "<b>3 · Dos lados iguales.</b> Uno va al brazo y el otro al motor. Por eso trabajan en par y la precarga va igual en los dos: posición 1 estándar o 2 dura (con pasajero o carga).", "s": {"giro": 3, "lados": True, "pre": True}},
    {"t": "<b>4 · El rebote.</b> El resorte empuja la rueda de vuelta al piso y el aceite del amortiguador frena el regreso: sin aceite, la moto rebota como un resorte suelto.", "s": {"giro": 2, "rebote": True}},
    {"t": "<b>5 · La punta del eje.</b> El [[4|rodamiento]] del brazo sostiene la punta del eje de la rueda, que gira. Si se gasta, la rueda trasera toma juego de lado.", "s": {"giro": 0, "rod": True}},
]}
d["cadenas"] = [
    {"t": "Amortiguador sin aceite", "p": [["14", "El retén interno bota el aceite y el amortiguador ya no frena el rebote."], ["2", "El ojo golpea en cada hueco y el caucho se raja."], ["15", "El perno de abajo se gasta y la cola suena y rebota."]]},
    {"t": "Rodamiento del brazo gastado", "p": [["3", "Uno de los retenes se raja y deja entrar agua."], ["4", "El rodamiento se oxida, suena y toma juego."], ["1", "La punta del eje se mueve en el brazo: la rueda trasera se siente floja en las curvas."]]},
    {"t": "Pernos del brazo flojos", "p": [["10", "Los pernos pierden el apriete."], ["1", "El brazo se mueve contra el motor y desalinea la rueda."], ["4", "El rodamiento trabaja torcido y se daña."]]},
]
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · NMAX 155 · fig. 17",
               "titulo": "Brazo trasero y amortiguadores · Yamaha NMAX 155",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la fig. 17 del catálogo Yamaha (BBE4). La rueda va en la fig. 23 y el escape en la fig. 9."}
d["visor"] = {"titulo": "Brazo trasero y amortiguadores", "sub": "Fig. 17 · 18 piezas · dibujo TallerYa"}
d["textos"] = {"pestanasAria": "Qué ver del brazo y los amortiguadores",
               "laminaAria": "Dibujo del brazo trasero de la NMAX 155 atornillado al motor, con su tapa, los dos amortiguadores y los soportes de la manguera del freno. Cada grupo abre sus piezas.",
               "introFunciona": "Motor y brazo giran juntos sobre el soporte; los amortiguadores los sostienen y frenan el rebote.",
               "introCadenas": "Un amortiguador sin aceite, un rodamiento gastado o unos pernos flojos terminan en una cola que rebota o una rueda floja.",
               "introCuando": "Lo que pide el manual para los amortiguadores, los pernos y el rodamiento."}
d["textoArmado"] = "Armado: el brazo trasero atornillado al motor y a la punta del eje, con su tapa; adelante, el amortiguador de este lado y, detrás, el del motor. Toca un grupo para ver sus piezas."
OK = '<span class="esq-s-ok">Seguro</span>'
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"
d["cuando"] = [
    {"que": "Amortiguadores", "cuando": "Que funcionen bien y no boten aceite: cada 6.000 km o 6 meses (no en el de 1.000).", "fuente": f"{PROP}, cuadro de mantenimiento (p. 9-6, fila 19 «Conjuntos amortiguadores») {OK}"},
    {"que": "Pernos del brazo y de los amortiguadores", "cuando": "Que estén apretados: cada 6.000 km o 6 meses.", "fuente": f"{PROP}, cuadro de mantenimiento (p. 9-5, fila 13 «Fijaciones del bastidor») {OK}"},
    {"que": "Rodamiento del brazo", "cuando": "Que gire suave, junto con los rodamientos de las ruedas: cada 6.000 km o 6 meses.", "fuente": f"{PROP}, cuadro de mantenimiento (p. 9-5, fila 11 «Cojinetes de rueda»); que incluya el del brazo es lectura de TallerYa {AP}"},
]
d["fuentes"] = {
    "seguro": ["Números, nombres, cantidades y códigos: catálogo de partes Yamaha NMAX 155 2024 (BBE4, Colombia), fig. 17 «Rear arm & suspension».",
               f"Precarga de los amortiguadores (aro con posición 1 estándar y 2 dura, los dos por igual: p. 6-19 y 6-20) y revisión de amortiguadores, fijaciones y cojinetes cada 6.000 km o 6 meses (p. 9-5 y 9-6): {PROP}."],
    "aproximado": ["Dibujo simplificado como en el plano; el amortiguador del lado del motor va detrás. Lo que va dentro del brazo (rodamiento, retenes, collares y caucho) solo se ve desarmado.",
                   "Orden del desarme, que el cáliper se suelte antes del brazo y que el amortiguador de este lado vaya al brazo y el otro al motor: práctica de taller y el plano (no hay manual de servicio de la NMAX en la carpeta).",
                   "Torques: sin dato (manual de servicio). «Cómo funciona»: recorrido en %, sin cifra del manual.",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": ["Catálogo de partes Yamaha NMAX 155 2024 (BBE4, Colombia), fig. 17.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torques del brazo, de la tapa y de los amortiguadores: no hay manual de servicio de la NMAX.",
                   "Defecto en otra lámina: el cáliper trasero va del lado derecho, en el brazo (soportes de la manguera de la fig. 17), y nmax-fig24 dice lado izquierdo: corregir nmax-fig24. Sin manual de servicio: si la punta del eje lleva algo bajo la tapa.",
                   "El 3D del brazo y del amortiguador no se hizo (formas difíciles de revolución con piezas propias)."]
d["v2"]["con3d"] = ["4"]
d["v2"]["inicio"] = "Piezas del brazo y los amortiguadores"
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
