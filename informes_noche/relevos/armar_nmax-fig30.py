"""Arma motor/datos/nmax-fig30.json (generador de arranque NMAX 155) desde el esqueleto (sin hermana).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig30.py"""
import json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig30"
d = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
F = d["fichas"]
OK = '<span class="esq-s-ok">Seguro</span>'
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"
CAT = "catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 30 «Generator»"
CAT37 = "mismo catálogo, fig. 37 (ref. 1, «Starter gen. cont. unit assy») y sin motor de arranque en ninguna figura"

d["piezas"] = [
    {"id": "2", "n": "2", "arte": "arteEstator", "anc": [640, 214], "et": [20, -50], "vis": "arm"},
    {"id": "3", "n": "3", "comun": "tornillo", "p": {"x": 420, "y": 334, "cabeza": 7, "largo": 22, "d": 6, "tipo": "allen", "copias": [[0, 0], [31.2, 54], [-31.2, 54]]}, "anc": [420, 334], "et": [-50, -40], "vis": "exp", "oculto": True},
    {"id": "1", "n": "1", "arte": "arteRotor", "anc": [520, 270], "et": [60, -40], "vis": "arm"},
    {"id": "4", "n": "4", "comun": "arandela", "p": {"x": 420, "y": 370, "r": 24, "ri": 11, "e": 3, "material": "acero"}, "anc": [438, 384], "et": [70, 60], "vis": "arm"},
    {"id": "5", "n": "5", "comun": "tuerca", "p": {"x": 420, "y": 370, "r": 16, "alto": 10}, "anc": [420, 370], "et": [-70, 70], "vis": "arm"},
]
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["arte"] = L
d["comun"] = {"atras": [0.4, -0.3], "sombra": "url(#g30Sombra)", "colores": {"acero": "url(#g30Acero)", "cromo": "url(#g30Acero)", "rosca": "url(#g30AceroOsc)", "plast": "#2a3034"}}
d["encuadreArmado"] = [40, 60, 840, 653.3]
G = d["v2"]
G["grupos"] = [
    {"id": "rotor", "nombre": "Rotor", "piezas": ["1"],
     "torn": [{"nombre": "Tuerca y arandela del rotor", "corto": "Tuerca", "ids": ["5", "4"], "cant": 2}], "pasos": [0], "marca": [280, 250]},
    {"id": "estator", "nombre": "Estator", "piezas": ["2"],
     "torn": [{"nombre": "Tornillos del estator", "corto": "Tornillos", "ids": ["3"], "cant": 3}], "pasos": [1], "marca": [560, 270]},
]
d["pasos"] = [
    {"m": {"5": [-340, -230], "4": [-280, -200], "1": [-200, 40]},
     "t": "<b>Rotor (taller).</b> Motor frío, batería desconectada y sin radiador ni ventilador (fig. 6). Sostén el rotor, quita la [[5|tuerca]] y la [[4|arandela]] y sácalo con extractor. Al armar: chaveta (fig. 2) en su ranura, cono limpio y seco; torque: manual de servicio."},
    {"m": {"3": [200, 20], "2": [60, 150]},
     "t": "<b>Estator (taller).</b> Sigue el cable del [[2|estator]] hasta su conector y suéltalo. Quita los tres [[3|tornillos]] allen y saca el estator con su cable. Al armar: cable por el mismo recorrido, sin pellizcar, y tornillos parejos; torque: manual de servicio."},
]
d["textoArmado"] = "Armado, desde la derecha y con la punta del cigüeñal hacia ti: el rotor, una campana de acero, tapa al estator; al centro, su tuerca con la arandela. Arriba sale el cable del estator con su conector."
d["sujeta"] = {"5": ["1"], "4": ["1"], "1": ["2"], "3": ["2"]}
d["ordenChips"] = ["1", "4", "5", "2", "3"]
d["ocultas"] = ["3"]


def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None, cert=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision, porque=porque, dif=dif,
                cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}, **(cd or {})))
    F[n]["certeza"] = [["ok", f"Nombre, código y cantidad: {CAT}, ref. {n}."]] + (cert or [])


ficha("1", "Rotor del generador", "La campana de acero con imanes por dentro que va en la punta derecha del cigüeñal, sobre su chaveta (fig. 2), con su [[5|tuerca]] y [[4|arandela]]. El ventilador del radiador (fig. 6) se atornilla encima.",
      "Gira con el cigüeñal: sus imanes hacen corriente en el [[2|estator]] y, al arrancar, el estator lo empuja a él para mover el motor.",
      ["Ruido metálico o roce en el lado derecho del motor.", "La batería deja de cargar después de un golpe o de un desarme.", "Vibración nueva en el lado derecho."],
      [["maluso", "Con la tuerca floja, la chaveta se corta y el rotor se corre."], ["suciedad", "Limaduras pegadas a los imanes rozan las bobinas."]],
      "cambia", "Con un imán despegado o el cono marcado va nuevo; sano se vuelve a usar. Guárdalo limpio: los imanes atraen limaduras.", "taller",
      "Cuando haya ruido en el lado derecho o la batería no cargue.", ["Tuerca floja → el rotor se corre → roza el estator → no carga ni arranca."], ["2", "4", "5"],
      cert=[["ok", f"Va en la punta derecha del cigüeñal, con el ventilador encima: plano de la fig. 30 (vista desde la derecha) y fig. 6 del {CAT[:30]}."]])
ficha("2", "Estator", "Las bobinas de cobre fijas, en estrella, atornilladas al cárter con tres [[3|tornillos]], con su cable y conector hacia la unidad de control del arranque y la carga (fig. 37). Armado, el rotor lo tapa: solo asoma el cable.",
      "Genera la corriente que carga la batería y alimenta la moto y, al arrancar, recibe corriente de la batería para mover el [[1|rotor]]: la NMAX no tiene motor de arranque aparte.",
      ["La batería se descarga aunque andes.", "La moto no arranca con el botón ni después de la parada automática.", "Bobinas oscuras u olor a quemado al desarmar."],
      [["calor", "Una bobina se recalienta y su barniz se quema."], ["humedad", "El conector se sulfata y deja de pasar corriente."]],
      "cambia", "Con una bobina quemada va nuevo, con su cable: no se rebobina en un taller común. Antes de cambiarlo, revisa la batería y el conector; las medidas de las bobinas: manual de servicio.", "taller",
      "Cuando la batería no cargue o la moto no arranque con el botón.", ["Conector sulfatado → no llega la carga → batería descargada → no arranca."], ["1", "3"],
      {"sirve": "ok"}, [["ok", f"Que también arranca el motor (no hay motor de arranque): {CAT37}."]])
ficha("3", "Tornillos del estator", "Los tres tornillos allen que sujetan el [[2|estator]] al cárter.", "Mantienen el estator centrado dentro del rotor.",
      ["Roce o ruido en el lado derecho."], [["maluso", "Flojos, el estator se mueve y roza el rotor."]],
      "reutiliza", "Sanos se vuelven a usar, apretados parejos; torque: manual de servicio.", "taller", "Cuando saques el estator.",
      ["Tornillo flojo → el estator se mueve → roza el rotor."], ["2"])
ficha("4", "Arandela del rotor", "La arandela plana que va entre la [[5|tuerca]] y el cubo del [[1|rotor]].", "Reparte el apriete de la tuerca sobre el cubo.",
      ["Rotor flojo."], [["maluso", "Se olvida al armar y la tuerca no aprieta parejo."]],
      "reutiliza", "Sana se vuelve a usar; marcada o doblada, nueva.", "taller", "Cuando saques el rotor.", ["Sin arandela → la tuerca no aprieta parejo → el rotor se afloja."], ["5", "1"])
ficha("5", "Tuerca del rotor", "La tuerca que aprieta el [[1|rotor]] en la punta derecha del cigüeñal, sobre su [[4|arandela]].", "Mantiene el rotor apretado sobre el cono y la chaveta.",
      ["Ruido o roce en el lado derecho.", "Rotor flojo."], [["maluso", "Mal apretada, el rotor se corre y corta la chaveta."]],
      "reutiliza", "Sana se vuelve a usar; con la rosca dañada, nueva. Al armar: sostén el rotor sin meter nada entre los imanes; torque: manual de servicio.", "taller",
      "Cuando saques el rotor.", ["Tuerca floja → chaveta cortada → el rotor se corre."], ["4", "1"])
d["nombres"] = {n: F[n]["nombre"] for n in F}

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Imanes y bobinas.</b> El [[1|rotor]] es una campana con imanes por dentro que gira con el cigüeñal alrededor de las bobinas fijas del [[2|estator]].", "s": {"modo": "quieto", "bat": .6}},
    {"t": "<b>2 · Arranca.</b> Al oprimir el arranque, la unidad de control manda corriente de la batería a las bobinas y el mismo generador hace girar el cigüeñal: no hay motor de arranque aparte.", "s": {"gira": 1.2, "bob": "arr", "rpm": "arrancando", "rp": .15, "modo": "arranca", "v": "de la batería", "cor": "batería → bobinas", "bat": .55}},
    {"t": "<b>3 · Genera.</b> Ya prendido, los imanes que pasan junto a las bobinas hacen corriente alterna. La unidad de control la vuelve continua para cargar la batería.", "s": {"gira": .6, "bob": 1, "rpm": "ralentí", "rp": .25, "modo": "genera", "v": "≈14 V aprox.", "cor": "bobinas → batería", "bat": .7}},
    {"t": "<b>4 · Más vueltas.</b> Acelerando, los imanes pasan más rápido y las bobinas hacen más corriente; la unidad la limita para no sobrecargar la batería.", "s": {"gira": .25, "bob": 1, "rpm": "altas", "rp": .8, "modo": "genera", "v": "≈14 V (limitado)", "cor": "bobinas → batería", "bat": .9}},
    {"t": "<b>5 · Parada y arranque.</b> Con el sistema activado, el motor se apaga cuando te detienes y, al girar el puño, el generador lo vuelve a arrancar enseguida.", "s": {"gira": 1.2, "bob": "arr", "rpm": "rearranca", "rp": .15, "modo": "arranca", "v": "de la batería", "cor": "batería → bobinas", "bat": .65}},
]}
d["textos"] = {"pestanasAria": "Qué ver del generador", "laminaAria": "Dibujo simplificado, desde la derecha, del generador de la NMAX 155: el rotor en forma de campana con su tuerca y arandela tapa al estator, una estrella de bobinas atornillada al cárter con tres tornillos, y su cable con el conector. Cada grupo abre sus piezas.",
               "introFunciona": "Cómo el mismo generador arranca el motor y luego carga la batería.",
               "introCadenas": "Casi todo se nota en la batería: que se descarga andando o que la moto no arranca con el botón.",
               "introCuando": "El generador no tiene cambio por km: se revisa cuando la batería no carga o la moto no arranca."}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 30", "titulo": "Generador de arranque · Yamaha NMAX 155", "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la lámina 30 del catálogo de partes (NMAX BBE4)."}
d["visor"] = {"titulo": "Generador", "sub": "Lámina 30 · 5 piezas"}
d["pie"] = "Esquema pedagógico de TallerYa. Torques y medidas de las bobinas: manual de servicio Yamaha."
d["cadenas"] = [
    {"t": "Conector sulfatado", "p": [["2", "El conector del estator se moja y se sulfata."], ["2", "La corriente de las bobinas no llega a la unidad de control."], ["1", "El rotor gira, pero la batería se descarga y la moto deja de arrancar con el botón."]]},
    {"t": "Tuerca del rotor floja", "p": [["5", "La tuerca queda sin el torque del manual."], ["1", "El rotor se corre y corta la chaveta."], ["2", "El rotor roza las bobinas: ni carga ni arranca."]]},
    {"t": "Bobina quemada", "p": [["2", "Una bobina se recalienta y su barniz se quema."], ["2", "El estator hace menos corriente."], ["1", "Andando, la batería no se carga y al final no arranca."]]},
]
d["cuando"] = [
    {"que": "Generador: revisar", "cuando": "Si la batería se descarga andando o la moto no arranca con el botón: revisa primero la batería y el conector del estator.", "fuente": f"Práctica de taller; no hay tarea del generador en el plan de la NMAX {AP}"},
    {"que": "Tuerca del rotor", "cuando": "Al torque del manual de servicio cada vez que saques el rotor.", "fuente": f"Práctica de taller {AP}"},
]
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades y códigos: {CAT}.", f"El generador también arranca el motor: {CAT37}.",
               f"Parada y arranque automáticos al detenerte y al girar el puño: {PROP}, pág. 4-1.", f"El arranque se oprime con el freno delantero o trasero apretado: {PROP}, pág. 6-10."],
    "aproximado": ["Dibujo simplificado desde la derecha, como el plano; número de bobinas e imanes, aproximado.",
                   "Orden del desarme: práctica de taller (no hay manual de servicio de la NMAX en la carpeta).",
                   "Voltaje de carga y animación de «Cómo funciona»: aproximados, para mostrar la idea.",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": [f"{CAT}.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torque de la tuerca del rotor y de los tornillos del estator, medidas de las bobinas y voltaje de carga: no hay manual de servicio de la NMAX.",
                   "3D: ninguno (rotor y estator se entienden en el dibujo)."]
G["con3d"] = []
G["inicio"] = "Piezas del generador"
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
