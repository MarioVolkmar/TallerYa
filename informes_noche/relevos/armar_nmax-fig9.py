"""Arma motor/datos/nmax-fig9.json (escape NMAX 155) desde el esqueleto (sin hermana).
Correr desde la raíz: venv/Scripts/python.exe informes_noche/relevos/armar_nmax-fig9.py"""
import json, re, subprocess, sys
from pathlib import Path

M = Path("informes_noche/piloto-esquema/motor")
D = M / "datos"
L = "nmax-fig9"
d = json.loads((D / f"{L}.esqueleto.json").read_text(encoding="utf-8"))
F = d["fichas"]
OK = '<span class="esq-s-ok">Seguro</span>'
AP = '<span class="esq-s-ap">Aproximado</span>'
PROP = "manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4)"
CAT = "catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 9 «Exhaust»"

d["piezas"] = [
    {"id": "1", "n": "1", "arte": "arteMuffler", "anc": [700, 330], "et": [60, 60], "vis": "arm"},
    {"id": "4", "n": "4", "comun": "arandela", "p": {"x": 200, "y": 456, "r": 15, "ri": 10, "e": 4, "material": "acero", "eje": "vertical"}, "anc": [200, 456], "et": [-60, -6], "vis": "exp", "oculto": True},
    {"id": "5", "n": "5", "comun": "tuerca", "p": {"x": 176, "y": 490, "r": 9, "eje": "vertical", "copias": [[0, 0], [48, 0]]}, "anc": [176, 490], "et": [-50, 20], "vis": "arm"},
    {"id": "6", "n": "6", "comun": "tornillo", "p": {"x": 408, "y": 186, "cabeza": 8, "brida": 11, "largo": 30, "d": 8, "eje": "horizontal", "copias": [[0, 0], [-62, 0]]}, "anc": [400, 186], "et": [-44, -20], "vis": "arm"},
    {"id": "2", "n": "2", "arte": "arteProtector", "anc": [620, 340], "et": [-10, 70], "vis": "arm"},
    {"id": "3", "n": "3", "comun": "tornillo", "p": {"x": 500, "y": 318, "cabeza": 7, "largo": 14, "d": 6, "copias": [[0, 0], [244, -6]]}, "anc": [500, 318], "et": [-60, 10], "vis": "arm"},
    {"id": "7", "n": "7", "comun": "tornillo", "p": {"x": 400, "y": 218, "cabeza": 8, "brida": 11, "largo": 38, "d": 8, "eje": "horizontal"}, "anc": [392, 218], "et": [-48, 10], "vis": "arm"},
]
d["contexto"] = [{"arte": "arteCtx", "alPrincipio": True}]
d["arte"] = L
d["comun"] = {"atras": [0.5, -0.32], "sombra": "url(#e9Sombra)", "colores": {"acero": "url(#e9Acero)", "cromo": "url(#e9Acero)", "rosca": "url(#e9AceroOsc)", "plast": "url(#e9Prot)"}}
d["encuadreArmado"] = [80, 150, 800, 622.2]
d["v2"]["grupos"] = [
    {"id": "protector", "nombre": "Protector de calor", "corto": "Protector", "piezas": ["2"],
     "torn": [{"nombre": "Tornillos del protector", "corto": "Tornillos", "ids": ["3"], "cant": 2}], "pasos": [0], "marca": [640, 300]},
    {"id": "muffler", "nombre": "Escape completo", "corto": "Escape", "piezas": ["1", "4"],
     "torn": [{"nombre": "Tuercas del codo", "corto": "Tuercas", "ids": ["5"], "cant": 2},
              {"nombre": "Tornillos del soporte", "corto": "Tornillos", "ids": ["6", "7"], "cant": 3}], "pasos": [1, 2], "marca": [470, 560]},
]
d["pasos"] = [
    {"m": {"3": [-120, -150], "2": [-60, -170]},
     "t": "<b>Protector.</b> Con el <b>motor frío</b>: el escape quema. Quita los dos [[3|tornillos]] y saca el [[2|protector]]. Al armar: suaves y parejos."},
    {"m": {"5": [0, 110]},
     "t": "<b>Codo.</b> Afloja las dos [[5|tuercas]] del codo en la culata, sin sacarlas del todo, y sostén el escape para que no cuelgue de ellas."},
    {"m": {"6": [-120, 0], "7": [-150, 20], "1": [120, 80], "4": [-90, -40]},
     "t": "<b>Escape (taller).</b> Quita las tuercas y, sosteniendo el escape, los [[6|tornillos]] y el [[7|largo]] del soporte; bájalo y saca el empaque viejo. Al armar: [[4|empaque]] nuevo, todo flojo, primero el codo y luego el soporte; torques: manual de servicio."},
]
d["textoArmado"] = "Armado, de lado: el codo sale de la culata con su brida y dos tuercas, pasa por el catalizador y sube al silenciador, atornillado por su soporte; delante, el protector de calor."
d["sujeta"] = {"3": ["2"], "2": ["1"], "5": ["1"], "6": ["1"], "7": ["1"], "1": ["4"]}
d["ordenChips"] = ["2", "3", "1", "4", "5", "6", "7"]
d["ocultas"] = ["4"]

def ficha(n, nombre, que, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None, cert=None):
    F[n].update(nombre=nombre, que=que, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision, porque=porque, dif=dif,
                cuando=cuando, arrastra=arrastra, conecta=conecta,
                certezaDe=dict({"sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap", "que": "ok"}, **(cd or {})))
    F[n]["certeza"] = [["ok", f"Nombre, código y cantidad: {CAT}, ref. {n}."]] + (cert or [])

ficha("1", "Escape", "El escape completo: el codo con su brida que sale de la culata, el catalizador (el abultamiento del tubo) y el silenciador con su soporte y la salida. Se vende entero.",
      "Saca los gases quemados del motor, los limpia en el catalizador y les baja el ruido.",
      ["Ruido más fuerte o ronco que antes.", "Traqueteo o explosiones al soltar el acelerador.", "Óxido o huecos en el tubo o el silenciador."],
      [["humedad", "Por dentro se pudre con el agua que condensa en recorridos cortos."], ["golpe", "Un golpe en un hueco o una caída lo abolla o lo raja."]],
      "cambia", "Rajado o con huecos va nuevo: viene entero con su catalizador. Una abolladura chica que no tapa el paso se deja. No le quites el catalizador.", "taller",
      "Míralo cuando laves la moto: óxido, golpes y fugas en el codo.", ["Silenciador roto → más ruido y gases sin limpiar → multa en la revisión técnica."], ["4", "5", "6", "2"],
      {"que": "ap"}, [["ap", "Que trae catalizador (el abultamiento del tubo en el plano) y que se vende entero: plano y práctica de taller."]])
ficha("2", "Protector del escape", "La chapa con ranuras que tapa el silenciador por fuera, sujeta con dos [[3|tornillos]].", "Tapa el calor del silenciador para que no te quemes la pierna ni dañes la ropa.",
      ["Protector suelto que vibra o suena.", "Te quemas al rozar el escape."], [["golpe", "Se dobla en una caída."], ["maluso", "Sin sus tornillos vibra y se raja."]],
      "reutiliza", "Sano se vuelve a usar; rajado o doblado, nuevo.", "facil", "Míralo cuando laves la moto.", ["Protector flojo → vibra → se raja y suena."], ["3", "1"])
ficha("3", "Tornillos del protector", "Los dos tornillos allen de cabeza redonda que sujetan el [[2|protector]].", "Aprietan el protector al silenciador.",
      ["Protector que vibra."], [["maluso", "Apretados de más se barre la rosca."]],
      "reutiliza", "Sanos se vuelven a usar, apretados suave y parejos.", "facil", "Cuando saques el protector.", ["Tornillo flojo → el protector vibra → suena."], ["2"])
ficha("4", "Empaque del codo", "El anillo que va entre la brida del codo del [[1|escape]] y la boca de la culata.", "Sella la unión para que no se escapen los gases.",
      ["Traqueteo o silbido en el codo con el motor frío.", "Hollín negro alrededor de la brida.", "Explosiones al soltar el acelerador."],
      [["calor", "El calor lo aplasta y ya no recupera su forma."]],
      "cambia", "Siempre nuevo cada vez que sueltes el codo: aplastado ya no sella.", "taller", "Nuevo cada vez que saques el escape.",
      ["Empaque roto → fuga en el codo → explosiones y el sensor de la inyección lee mal."], ["1", "5"], {"cuando": "ap"},
      [["ok", f"Dos códigos que sirven igual (2DP-E4613-00 o BK7-E4613-00): {CAT}."]])
ficha("5", "Tuercas del codo", "Las dos tuercas con brida que aprietan la brida del codo contra la culata, en sus espárragos.", "Aprietan el codo sobre el [[4|empaque]].",
      ["Traqueteo en el codo.", "Hollín en la brida."], [["calor", "Con el calor se pegan a los espárragos."], ["maluso", "Apretadas de más parten el espárrago."]],
      "reutiliza", "Sanas se vuelven a usar; si se pegaron, nuevas. Aflójalas en frío, con penetrante y sin forzar: un espárrago partido es trabajo de taller. Torque: manual de servicio.", "taller",
      "Cuando saques el escape.", ["Tuerca floja → el codo no aprieta el empaque → fuga."], ["4", "1"], {"porque": "ap"})
ficha("6", "Tornillos del soporte", "Los dos tornillos con brida que sujetan el soporte del [[1|escape]] al motor.", "Sostienen el peso del escape.",
      ["Escape que vibra o suena.", "Golpeteo en huecos."], [["maluso", "Flojos, el escape vibra y raja el codo."]],
      "reutiliza", "Sanos se vuelven a usar. Al armar: aprieta primero el codo y luego estos; torque del manual de servicio.", "taller", "Cuando saques el escape.",
      ["Tornillo flojo → el escape vibra → se raja el codo."], ["7", "1"])
ficha("7", "Tornillo largo del soporte", "El tornillo con brida más largo del soporte del [[1|escape]].", "Sostiene el escape junto con los [[6|otros dos]].",
      ["Escape que vibra o suena."], [["maluso", "Flojo, el escape vibra."]],
      "reutiliza", "Sano se vuelve a usar. Al armar: con los otros dos, después del codo.", "taller", "Cuando saques el escape.", ["Tornillo flojo → el escape vibra."], ["6", "1"])
d["nombres"] = {n: F[n]["nombre"] for n in F}

d["funciona"] = {"vbCelular": "0 0 470 700", "vbEscritorio": "0 0 900 440", "pasos": [
    {"t": "<b>1 · Salen los gases.</b> Al abrir la válvula de escape, los gases quemados salen muy calientes de la culata por el codo del [[1|escape]].", "s": {"gas": 1, "t": "700 °C aprox.", "tp": .9, "r": "fuerte", "rp": .9}},
    {"t": "<b>2 · El empaque sella.</b> El [[4|empaque]] tapa la unión del codo con la culata. Si se rompe, sale gas por ahí: traqueteo, hollín y explosiones al soltar el acelerador.", "s": {"gas": 1, "fuga": 1, "t": "700 °C aprox.", "tp": .9, "r": "traqueteo", "rp": 1}},
    {"t": "<b>3 · El catalizador limpia.</b> Ya caliente, el catalizador del tubo convierte buena parte de los gases tóxicos en otros menos dañinos. Frío casi no trabaja.", "s": {"gas": 1, "cat": 1, "t": "500 °C aprox.", "tp": .7, "r": "fuerte", "rp": .8}},
    {"t": "<b>4 · El silenciador calla.</b> En el silenciador los gases pasan por cámaras y tubos perforados que les bajan la presión y el ruido antes de salir.", "s": {"gas": 1, "cat": 1, "t": "300 °C aprox.", "tp": .45, "r": "bajo", "rp": .3}},
    {"t": "<b>5 · El protector.</b> Todo el [[1|escape]] queda caliente un buen rato. El [[2|protector]] tapa el calor para que no te quemes: trabaja en él solo con el <b>motor frío</b>.", "s": {"gas": 1, "cat": 1, "prot": 1, "t": "300 °C aprox.", "tp": .45, "r": "bajo", "rp": .3}},
]}
d["textos"] = {"pestanasAria": "Qué ver del escape", "laminaAria": "Dibujo simplificado, de lado, del escape de la NMAX 155: el codo con su brida y dos tuercas en la culata, el catalizador, el silenciador con su soporte y el protector de calor. Cada grupo abre sus piezas.",
               "introFunciona": "Por dónde salen los gases, quién los limpia y quién les baja el ruido.",
               "introCadenas": "Casi todo se nota en el ruido: traqueteo en el codo o un silenciador más ronco.",
               "introCuando": "El escape no tiene cambio por km: se mira al lavar la moto y el empaque va nuevo cada vez que se suelta."}
d["cabeza"] = {"cinta": "TallerYa · esquema piloto · lámina 9", "titulo": "Escape · Yamaha NMAX 155", "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la lámina 9 del catálogo de partes (NMAX BBE4)."}
d["visor"] = {"titulo": "Escape", "sub": "Lámina 9 · 7 piezas"}
d["pie"] = "Esquema pedagógico de TallerYa. Torques: manual de servicio Yamaha."
d["cadenas"] = [
    {"t": "Empaque reutilizado", "p": [["4", "El empaque aplastado ya no sella."], ["5", "Las tuercas aprietan pero el gas se escapa por la brida."], ["1", "Traqueteo, hollín en el codo y explosiones al soltar el acelerador."]]},
    {"t": "Tornillos del soporte flojos", "p": [["6", "El soporte queda flojo."], ["1", "El escape vibra y todo su peso queda en el codo."], ["5", "El codo se raja o se afloja en la culata: fuga y ruido."]]},
    {"t": "Recorridos cortos", "p": [["1", "El agua que condensa no alcanza a evaporarse."], ["1", "El silenciador se oxida por dentro y se rompe."], ["2", "El protector queda suelto sobre un escape roto y ruidoso."]]},
]
d["cuando"] = [
    {"que": "Escape: revisar", "cuando": "Míralo al lavar la moto: óxido, golpes, fugas y tornillos del soporte.", "fuente": f"Práctica de taller; no hay tarea del escape en el plan de la NMAX {AP}"},
    {"que": "Empaque del codo", "cuando": "<b>Nuevo</b> cada vez que sueltes el codo.", "fuente": f"Práctica de taller {AP}"},
]
d["fuentes"] = {
    "seguro": [f"Números, nombres, cantidades y códigos (empaque con dos códigos que sirven igual): {CAT}."],
    "aproximado": ["Dibujo simplificado de lado, como el plano; el catalizador es el abultamiento del tubo.",
                   "Orden del desarme y del apriete (primero el codo, luego el soporte): práctica de taller (no hay manual de servicio de la NMAX en la carpeta).",
                   "Temperaturas de «Cómo funciona»: aproximadas, para mostrar la idea.",
                   "Fallas, síntomas y decisiones: práctica de taller."],
    "lista": [f"{CAT}.", "Manual del propietario Yamaha NMAX 155 (B6Y4, 2022)."]}
d["pendientes"] = ["Torques de las tuercas del codo y de los tornillos del soporte: no hay manual de servicio de la NMAX.",
                   "3D: ninguno (escape y protector son formas grandes y fáciles de imaginar)."]
d["v2"]["con3d"] = []
d["v2"]["inicio"] = "Piezas del escape"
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
