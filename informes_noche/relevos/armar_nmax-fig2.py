"""Arma motor/datos/nmax-fig2.json (cigüeñal y pistón NMAX 155) desde datos/nmax-fig2.remap.json
(hermana crypton-ciguenal ya remapeada; NO se remapea otra vez). Correr desde la raíz:
venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig2.py"""
import json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig2"
d = json.loads((D / f"{L}.remap.json").read_text(encoding="utf-8"))
esq = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
OK = '<span class="esq-s-ok">Seguro</span>'
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"
CAT = "catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 2 «Crankshaft & piston»"

# --- quitar lo de la Crypton que la NMAX no trae (contrapesa suelta y rodamiento del cigüeñal) ---
for k in ("x5", "x6"):
    d["fichas"].pop(k, None); d["nombres"].pop(k, None)
d["piezas"] = [p for p in d["piezas"] if p["id"] not in ("x5", "x6")]
for p in d["piezas"]:
    if p["id"] == "1":
        p.update(arte="arteCig", anc=[450, 570], et=[-170, -12])
d["ordenChips"] = ["8", "7", "6", "9", "1", "5", "4", "2", "3"]
d["refsFigura"] = [str(i) for i in range(1, 10)]
d["ocultas"] = ["5"]
d["sujeta"] = {"8": ["7"], "7": ["6"], "6": ["9"], "1": ["5"]}
d["v2"]["grupos"] = [g for g in d["v2"]["grupos"]]
for g in d["v2"]["grupos"]:
    if g["id"] == "ciguenal":
        g["piezas"] = ["1", "4", "2", "3"]
d["v2"]["con3d"] = ["3"]
d.pop("remapeo", None)
d["v2"].pop("deriva", None)

# --- catálogo nuevo: cat y código del esqueleto ---
for k in ("catalogo", "figura", "intervalos", "moto", "lamina", "sistema"):
    if k in esq: d[k] = esq[k]
F = d["fichas"]
for n, f in F.items():
    f["cat"] = esq["fichas"][n]["cat"]; f["codigo"] = esq["fichas"][n]["codigo"]
    f["certeza"] = [["ok", f"Nombre, código y cantidad: {CAT}, ref. {n}."]]

def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None, cert=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision, porque=porque, dif=dif,
                cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}, **(cd or {})))
    for c in cert or []:
        F[n]["certeza"].append(c)

ACE = "Lo cuida el aceite: a los 1.000 km y luego cada 6.000 km (el aviso OIL del tablero), SAE 10W-40, 0,90 L."
ACERT = [["ok", f"Aceite a los 1.000 km y luego cada 6.000 km, SAE 10W-40, 0,90 L: {PROP}, cuadro de mantenimiento y especificaciones."]]
SINSERV = ["ap", "Juegos, cabeceo y límites: manual de servicio (no está en la carpeta); práctica de taller."]
ficha("1", "Cigüeñal", "El eje de acero con dos contrapesas que convierte el sube y baja del [[6|pistón]] en giro; viene armado con la [[4|biela]], el [[2|muñón]] y su [[3|rodamiento]].",
      "Recibe el empuje de la biela y lo pasa a la CVT por un lado y al alternador por el otro.",
      ["Golpeteo grave desde abajo del motor que sube con las rpm.", "Vibración nueva que antes no tenía.", "Ruido metálico al acelerar en vacío."],
      [["desgaste", "Con aceite vencido o poco aceite se gastan el rodamiento de la biela y los apoyos."], ["maluso", "Un golpe o una caída sobre el lado del alternador lo descentra."]],
      "cambia", "Descentrado o con la biela floja se cambia completo o se repara con prensa en un taller de motores (biela, rodamiento y muñón juntos). Juegos y cabeceo: manual de servicio.",
      "taller", ACE, ["Cigüeñal descentrado → vibra y golpea → se dañan los apoyos del cárter y el sello del lado de la CVT."], ["4", "2", "3", "5"],
      {"cuando": "ok"}, [SINSERV] + ACERT)
ficha("2", "Muñón del cigüeñal", "El pasador grueso que une las dos mitades del [[1|cigüeñal]], metido a presión; sobre él gira la [[4|biela]] con su [[3|rodamiento]].",
      "Hace de eje para la cabeza de la biela.",
      ["Golpeteo grave que sube con las rpm."], [["desgaste", "Con aceite vencido se marca donde trabaja el rodamiento."]],
      "cambia", "Marcado va nuevo, junto con la biela y el rodamiento: se cambia con prensa y se vuelve a centrar el cigüeñal, o se cambia el cigüeñal completo.",
      "taller", ACE, ["Muñón marcado → la biela toma juego → golpea."], ["1", "3", "4"], {"cuando": "ok"}, ACERT)
ficha("3", "Rodamiento de la biela", "El rodamiento de agujas entre el ojo grande de la [[4|biela]] y el [[2|muñón]].",
      "Deja girar la biela sobre el muñón con poco roce.",
      ["Golpeteo grave desde abajo que sube con las rpm.", "Limaduras brillantes en el aceite."], [["desgaste", "Con aceite sucio las agujas se gastan y la biela toma juego."]],
      "cambia", "Con juego va nuevo, siempre con la biela y el muñón: se gastan juntos.", "taller", ACE,
      ["Agujas gastadas → la biela golpea → se puede romper y dañar el cárter."], ["4", "2", "1"], {"cuando": "ok"}, ACERT)
ficha("4", "Biela", "La barra de acero que va del [[2|muñón]] del cigüeñal al [[7|pasador]] del pistón: ojo grande abajo, ojo chico arriba.",
      "Convierte el sube y baja del [[6|pistón]] en el giro del [[1|cigüeñal]].",
      ["Golpeteo grave que sube con las rpm.", "Ruido seco al soltar el acelerador."], [["desgaste", "El ojo grande toma juego con aceite vencido."], ["maluso", "Pasarse de vueltas o quedarse sin aceite la dobla o la parte."]],
      "cambia", "Con juego o doblada va nueva con su rodamiento y su muñón, a prensa, o el cigüeñal completo. Juego de la biela: manual de servicio.",
      "taller", ACE, ["Biela con juego → golpea → si se parte, rompe el cilindro y el cárter."], ["2", "3", "7", "1"], {"cuando": "ok"}, [SINSERV] + ACERT)
ficha("5", "Chaveta del alternador", "La cuña de media luna que va en la ranura del eje del [[1|cigüeñal]], del lado del alternador.",
      "Pone el rotor del alternador (fig. 30) en su posición exacta sobre el cigüeñal.",
      ["Batería que no carga bien.", "Motor que prende mal o con explosiones raras."], [["maluso", "Si la tuerca del rotor queda floja, la chaveta se corta y el rotor se corre."]],
      "cambia", "Cortada o marcada va nueva: es barata. Al armar: bien sentada en su ranura antes de meter el rotor.", "taller", "Cuando saques el rotor del alternador.",
      ["Chaveta cortada → el rotor se corre → falla la chispa y la carga."], ["1"], {"cuando": "ap"})
ficha("6", "Pistón", "El pistón de aluminio que sube y baja dentro del cilindro (fig. 1), con tres ranuras para los [[9|anillos]] y una marca en la cabeza que indica hacia dónde va.",
      "Recibe la explosión y empuja la [[4|biela]]; con los anillos, sella la cámara.",
      ["Humo azul y consumo de aceite.", "Golpeteo metálico en frío que se calma al calentar.", "Pierde fuerza y compresión."],
      [["desgaste", "Se gasta la falda contra el cilindro."], ["maluso", "Si el motor se recalienta (refrigerante bajo), se pega o se raya."]],
      "cambia", "Gastado o rayado va nuevo con anillos nuevos. El catálogo solo trae medida normal: si el cilindro está rayado o fuera de medida, no se rectifica; va cilindro nuevo (manual de servicio).",
      "taller", "Revísalo cuando bajes el cilindro.", ["Pistón gastado → pasa aceite a la cámara → humo azul y bujía sucia."], ["9", "7", "8", "4"],
      {"cuando": "ap", "porque": "ap"}, [["ok", f"Pistón y anillos solo de medida normal (STD), sin sobremedidas: {CAT}."], ["ap", "Cilindro de pared tratada que no se rectifica: práctica de taller para esta plataforma; confirmar con el manual de servicio."]])
ficha("7", "Pasador del pistón", "El tubo de acero que atraviesa el [[6|pistón]] y el ojo chico de la [[4|biela]].",
      "Une el pistón a la biela y le deja bascular.", ["Golpeteo agudo arriba del motor."], [["desgaste", "Con aceite vencido se marca y toma juego."]],
      "cambia", "Marcado o con juego va nuevo; se saca con el dedo o con extractor, nunca a martillo.", "taller", "Revísalo cuando saques el pistón.",
      ["Pasador con juego → golpetea → gasta la biela y el pistón."], ["6", "4", "8"])
ficha("8", "Seguros del pasador", "Los dos anillos de acero que traban el [[7|pasador]] en sus ranuras del [[6|pistón]].",
      "Evitan que el pasador se corra y raye el cilindro.", ["Rayas verticales en el cilindro."], [["maluso", "Reutilizados pierden tensión y se salen."]],
      "cambia", "Siempre nuevos: un seguro suelto raya el cilindro. Al armar: bien metidos en su ranura y con la abertura lejos de la muesca.", "taller", "Nuevos cada vez que saques el pasador.",
      ["Seguro reutilizado → se sale → el pasador raya el cilindro."], ["7", "6"])
ficha("9", "Juego de anillos", "Los anillos del [[6|pistón]]: dos de compresión arriba y uno de aceite abajo; vienen en juego.",
      "Sellan la compresión y raspan el aceite de la pared del cilindro.",
      ["Humo azul y consumo de aceite.", "Pierde fuerza y le cuesta prender.", "Gases que salen por la manguera del respiradero."],
      [["desgaste", "Se gastan y pierden tensión con los km."], ["maluso", "Si el motor se recalienta, se pegan en su ranura."]],
      "cambia", "Gastados van nuevos en juego. Al armar: marcas hacia arriba, aberturas repartidas y todo con aceite. Abertura y holgura: manual de servicio.",
      "taller", "Cámbialos si sale humo azul o baja la compresión.", ["Anillos gastados → pasa compresión al cárter y aceite a la cámara → humo azul y poca fuerza."], ["6", "7", "1"],
      {"cuando": "ap"}, [SINSERV])
d["nombres"] = {n: F[n]["nombre"] for n in F}

d["pasos"] = [
    {"m": {"8": [300, -40], "7": [220, -30]},
     "t": "<b>Pasador (taller).</b> Con la culata y el cilindro fuera (fig. 1), tapa la boca del cárter con un trapo limpio. Saca un [[8|seguro]] y empuja el [[7|pasador]] con el dedo; si se pega, usa el extractor. Sin martillo."},
    {"m": {"6": [-240, -20], "9": [-240, 170]},
     "t": "<b>Pistón y anillos.</b> Saca el [[6|pistón]] y abre los [[9|anillos]] con los dedos, sin rayarlo. Al armar: marcas de los anillos hacia arriba, marca del pistón como dice el manual, todo con aceite y seguros nuevos."},
    {"m": {"1": [4, 24], "5": [-300, 130]},
     "t": "<b>Cigüeñal (taller).</b> Sin la polea de la CVT (fig. 12), el rotor del alternador (fig. 30), la [[5|chaveta]] ni la cadena de distribución (fig. 4), y con el cárter abierto (fig. 10), saca el [[1|cigüeñal]], sin golpes. Al armar: con aceite e instalador."},
    {"m": {"4": [226, 126], "2": [330, 0], "3": [330, 120]},
     "t": "<b>Por dentro.</b> La [[4|biela]] gira en el [[3|rodamiento de agujas]] sobre el [[2|muñón]], metido a presión entre las dos mitades del [[1|cigüeñal]]. Con juego fuera del límite (manual de servicio): biela, rodamiento y muñón a prensa, o el conjunto."},
]
fp = d["funciona"]["pasos"]
fp[0]["t"] = "<b>1 · Admisión.</b> El [[6|pistón]] baja desde arriba y chupa el aire con la gasolina que pone el inyector, por la válvula de admisión. El cigüeñal da media vuelta: 180°."
fp[4]["t"] = "<b>5 · Equilibrio.</b> Las contrapesas del [[1|cigüeñal]] equilibran el peso del pistón y la biela: por eso el motor vibra menos. Lo sostienen sus apoyos en el cárter (fig. 10)."
fp[5]["t"] = "<b>6 · Anillos gastados.</b> En la explosión los gases pasan por los [[9|anillos]] al cárter y el motor pierde fuerza; como ya no raspan la pared, sube aceite a la cámara y sale humo azul. Toca cambiar anillos y revisar el cilindro."
d["cadenas"] = [
    {"t": "Aceite vencido", "p": [["3", "Las agujas trabajan con aceite sucio y se gastan."], ["4", "La biela toma juego y golpea."], ["2", "El muñón se marca: toca cambiar a prensa biela, rodamiento y muñón, que se gastan juntos, o el cigüeñal completo."]]},
    {"t": "Anillos gastados", "p": [["9", "Ya no sellan contra el cilindro."], ["6", "Se escapa compresión al cárter y sube aceite a la cámara: humo azul."], ["1", "Pasa menos fuerza al cigüeñal y el motor rinde poco."]]},
    {"t": "Seguro reutilizado", "p": [["8", "Pierde tensión y se sale de su ranura."], ["7", "El pasador se corre hacia un lado."], ["6", "Raya el cilindro: como no hay sobremedidas, va cilindro nuevo con pistón y anillos."]]},
]
d["cuando"] = [{"que": "Aceite del motor (cuida biela, rodamiento y pistón)", "cuando": "A los <b>1.000 km</b> y luego cada <b>6.000 km</b> (aviso OIL del tablero). SAE 10W-40, 0,90 L.",
                "fuente": f"Plan de la NMAX en TallerYa = {PROP}, cuadro de mantenimiento y especificaciones {OK}", "tarea": "aceite"}]
d["textoArmado"] = "Armado, con el eje del cigüeñal hacia ti: el cigüeñal con sus dos contrapesas, la biela que sube al pistón y el pasador con sus seguros."
d["textos"] = {"pestanasAria": "Qué ver del cigüeñal y el pistón",
               "laminaAria": "Dibujo del cigüeñal y el pistón de la NMAX 155 con el eje del cigüeñal hacia ti: el cigüeñal con sus contrapesas, la biela, el pistón con sus anillos y el pasador. Cada grupo abre sus piezas.",
               "introFunciona": "Cómo el pistón, la biela y el cigüeñal convierten la explosión en giro, en cuatro tiempos.",
               "introCadenas": "El aceite viejo y unos anillos gastados no fallan solos: se llevan la biela, el pistón y el cilindro.",
               "introCuando": "El cigüeñal y el pistón no tienen cambio por km: los cuida el aceite a tiempo."}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 2", "titulo": "Cigüeñal y pistón · Yamaha NMAX 155",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la lámina 2 del catálogo de partes (NMAX BBE4). El cigüeñal viene armado con biela, muñón y rodamiento; pistón y anillos solo de medida normal."}
d["visor"] = {"titulo": "Cigüeñal y pistón", "sub": "Lámina 2 · 9 piezas"}
d["pie"] = "Esquema pedagógico de TallerYa. Juegos, torques y límites: manual de servicio Yamaha."
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades y códigos; pistón y anillos solo de medida normal: {CAT}.",
               f"Aceite a los 1.000 km y luego cada 6.000 km, SAE 10W-40, 0,90 L: {PROP}, cuadro de mantenimiento y especificaciones."],
    "aproximado": ["Dibujo: vista con el eje del cigüeñal hacia el lector, proporciones aproximadas.",
                   "Orden del desarme, extractor del pasador, separador del cárter y que el cilindro no se rectifica: práctica de taller (no hay manual de servicio de la NMAX en la carpeta).",
                   "«Cómo funciona»: esquema de un motor de cuatro tiempos; ángulos redondos para mostrar la idea.",
                   "Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller."],
    "lista": [f"{CAT}.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Juego de la biela, cabeceo del cigüeñal, juego pistón-cilindro y abertura de anillos: no hay manual de servicio de la NMAX.",
                   "Hacia dónde va la marca del pistón y si el cilindro es de pared tratada: confirmar con el manual de servicio.",
                   "Cigüeñal y pistón sin tarea en garaje/intervalos (no tienen cambio por km; «Cuándo» solo trae el aceite)."]
d["hermana"] = "crypton-ciguenal"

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
