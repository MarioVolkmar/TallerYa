# Arma datos/crypton-rueda-trasera.json desde la copia limpia del remapeo (crypton-rueda-trasera.remap.json).
# Se edita este script y se vuelve a correr; nunca el JSON a mano.
import json, subprocess, sys, os
R = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(R, '..', '..'))
M = os.path.join(RAIZ, 'informes_noche', 'piloto-esquema', 'motor')
PY = os.path.join(RAIZ, 'venv', 'Scripts', 'python.exe')
L = 'crypton-rueda-trasera'
d = json.load(open(os.path.join(M, 'datos', L + '.remap.json'), encoding='utf-8'))
E = json.load(open(os.path.join(M, 'datos', L + '.esqueleto.json'), encoding='utf-8'))
for k in ('moto', 'figura', 'catalogo', 'intervalos'):
    d[k] = E[k]

# ---------- movimiento total de cada pieza heredada ----------
tot = {}
for s in d['pasos']:
    for k, v in s['m'].items():
        t = tot.setdefault(k, [0, 0]); t[0] += v[0]; t[1] += v[1]

# ---------- piezas heredadas: limpiar y renombrar ----------
P = {p['id']: p for p in d['piezas']}
for x in ('x11', 'x12', 'x13'):
    P.pop(x, None)
# llanta (25) y neumático/cámara (26): el catálogo del Crypton los numera al revés que la NKD
tubo, llanta = P.pop('25'), P.pop('26')
tubo['id'] = tubo['n'] = '26'; llanta['id'] = llanta['n'] = '25'
tot['26n'], tot['25n'] = tot.get('25', [0, 0]), tot.get('26', [0, 0])
P['26'], P['25'] = tubo, llanta
cor = P.pop('20a'); cor['id'] = '20'; P['20'] = cor; tot['20'] = tot.get('20a', [0, 0])
cad = P.pop('20b'); cad['id'] = cad['n'] = '35'; P['35'] = cad; tot['35'] = tot.get('20b', [0, 0])
P['9']['p'].pop('copias', None)
P['3']['p'].pop('copias', None)
# rin de aleación con su cubo (la campana y el tambor vienen fundidos en la misma pieza)
P['1'] = {"id": "1", "n": "1", "comun": "rin", "p": {"x": 560, "y": 250, "r": 106, "tipo": "aleacion", "brazos": 5, "radios": 0, "pestana": 9},
          "anc": [611, 161], "et": [30, -42], "vis": "arm"}
mov = {}  # id -> (paso, [dx,dy])
def heredada(i, paso, k=None):
    mov[i] = (paso, tot.get(k or i, [0, 0]))

# ---------- piezas nuevas ----------
NUEVAS = []
def nueva(i, n, tipo, p, fin, paso, arm=(560, 250), et=(0, -24), arte=False):
    ax, ay = arm
    pz = {"id": i, "n": n}
    if arte:
        pz.update({"arte": tipo, "args": [ax, ay]})
    else:
        q = dict(p); q['x'], q['y'] = ax, ay; pz.update({"comun": tipo, "p": q})
    pz.update({"anc": [ax, ay], "et": list(et), "vis": "exp"})
    NUEVAS.append(pz); P[i] = pz
    mov[i] = (paso, [round(fin[0] - ax, 1), round(fin[1] - ay, 1)])

FR = (585, 234)  # lado del freno, armado
nueva('37', '37', 'tornillo', {"cabeza": 7, "largo": 22, "d": 8}, (335, 52), 0, arm=FR)
nueva('38a', '38', 'arandela', {"r": 8, "ri": 4}, (372, 52), 0, arm=FR)
nueva('39a', '39', 'tuerca', {"r": 8}, (405, 52), 0, arm=FR)
nueva('40a', '40', 'pasador', {"r": 2.5, "largo": 16, "cuerpo": "lateral", "cabeza": 5}, (440, 52), 0, arm=FR)
nueva('29', '29', 'arandela', {"r": 12, "ri": 7}, (108, 556), 1, arm=(537, 265))
nueva('33', '33', 'tuerca', {"r": 8}, (26, 425), 1, arm=(491, 261))
nueva('34', '34', 'tuerca', {"r": 8, "alto": 5}, (24, 505), 1, arm=(497, 266))
nueva('36', '36', 'arteBarra', None, (40, 40), 2, arm=(330, 300), arte=True)
P['36']['anc'] = [460, 296]   # el número, al medio de la barra
nueva('41', '41', 'tornillo', {"cabeza": 7, "largo": 22, "d": 8}, (34, 86), 2, arm=FR)
nueva('38b', '38', 'arandela', {"r": 8, "ri": 4}, (72, 86), 2, arm=FR)
nueva('39b', '39', 'tuerca', {"r": 8}, (106, 86), 2, arm=FR)
nueva('40b', '40', 'pasador', {"r": 2.5, "largo": 16, "cuerpo": "lateral", "cabeza": 5}, (140, 86), 2, arm=FR)
nueva('10', '10', 'resorte', {"r": 4, "largo": 26}, (845, 368), 3, arm=(580, 252))
nueva('15', '15', 'tuerca', {"r": 8}, (842, 62), 3, arm=(600, 195))
nueva('5', '5', 'oring', {"r": 15, "g": 3}, (452, 540), 4, arm=(553, 254))
nueva('24', '24', 'arandela', {"r": 26, "ri": 17, "e": 2}, (578, 572), 4, arm=(550, 256))
nueva('21', '21', 'arandela', {"r": 10, "ri": 5, "copias": [[-28, 0]]}, (612, 656), 4, arm=(578, 228))
nueva('23', '23', 'tuerca', {"r": 8, "copias": [[26, 0], [52, 0], [78, 0]]}, (722, 656), 4, arm=(590, 240))
nueva('4', '4', 'rodamiento', {"r": 14, "ri": 7}, (652, 416), 6, arm=(556, 252))
nueva('2', '2', 'buje', {"r": 10, "ri": 6, "largo": 30}, (790, 446), 6, arm=(558, 251))

for i in ('37', '38a', '39a', '40a'): pass
for i in ('28', '27', '30', '31', '32a', '32b', '35'): heredada(i, 1)
for i in ('7', '8', '9', '11', '12', '13', '14'): heredada(i, 3)
for i in ('16', '6', '20', '22'): heredada(i, 4)
for i in ('18', '17', '19'): heredada(i, 5)
heredada('3', 6); heredada('25', 6, '25n'); heredada('26', 6, '26n'); mov['1'] = (6, [0, 0])

ORDEN = ['27', '7', '13', '8', '9', '10', '11', '12', '14', '15', '31', '32b', '3', '4', '2', '1', '26', '25',
         '6', '5', '24', '18', '19', '17', '16', '20', '21', '22', '23', '35', '30', '32a', '33', '34', '29', '28',
         '36', '37', '38a', '39a', '40a', '41', '38b', '39b', '40b']
assert set(ORDEN) == set(P), set(P) ^ set(ORDEN)
d['piezas'] = [P[i] for i in ORDEN]

# ---------- pasos ----------
T = [
 "<b>Moto firme y barra suelta.</b> Motor apagado, en neutro y en el gato central. Quita la tuerca de ajuste de la varilla del freno. En el plato, saca la [[40|chaveta]], la [[39|tuerca]], la [[38|arandela]] y el [[37|perno]] de la barra.",
 "<b>Eje y cadena.</b> Afloja las [[33|contratuercas]] y las [[34|tuercas de ajuste]] de los [[32|tensores]]. Quita [[28|tuerca]] y [[29|arandela]], saca el [[27|eje]] y los bujes, empuja la rueda y saca la [[35|cadena]] de la corona.",
 "<b>Barra de torsión.</b> Solo si la cambias: del lado del basculante saca la [[40|chaveta]], la [[39|tuerca]], la [[38|arandela]] y el [[41|perno]]. Al armar: grasa en los pernos, chavetas nuevas y 19 N·m del lado del plato.",
 "<b>Freno de tambor.</b> Saca el [[7|plato]]; limpia el polvo con trapo húmedo, sin soplarlo. Quita las [[8|bandas]] y sus resortes. Marca [[11|leva]] y [[13|eje abrebandas]] antes de aflojar [[15|tuerca]] y [[14|tornillo]]. Al armar: marcas alineadas.",
 "<b>Porta sprocket y corona.</b> El [[16|porta sprocket]] sale de la rueda con la corona; revisa el [[5|O-ring]] y los [[6|cauchos]]. Para cambiar la [[20|corona]], quita [[23|tuercas]], [[21|arandelas]] y [[22|tornillos]] en cruz.",
 "<b>Rodamiento del porta sprocket.</b> Saca el [[18|retén]], el [[17|buje]] y el [[19|rodamiento]] con extractor o botador desde el otro lado, sin golpear la pista de adentro. Al armar: rodamiento y retén nuevos, grasa en el labio.",
 "<b>Rueda.</b> Cambiar la [[25|llanta]] o el [[26|neumático]] es trabajo de desmontadora. Saca un [[3|rodamiento]], el [[2|buje separador]] y el [[4|otro]] con extractor. Al armar: rodamientos nuevos, empujados por la pista de afuera.",
]
pasos = [{"t": t, "m": {}} for t in T]
for i, (k, v) in mov.items():
    pasos[k]['m'][i] = v
d['pasos'] = pasos
d['textoArmado'] = "La rueda trasera vista desde el lado de la cadena. El freno de tambor y la barra de torsión van del otro lado, detrás de la rueda. Toca un grupo para ver sus piezas."
d['sujeta'] = {"40a": ["39a"], "39a": ["37"], "37": ["36"], "33": ["34"], "28": ["29", "27"],
               "27": ["30", "31", "16", "7", "32a", "32b"], "40b": ["39b"], "39b": ["41"], "41": ["36"],
               "15": ["14"], "14": ["11"], "11": ["12", "13"], "9": ["8"], "10": ["8"],
               "23": ["21", "22", "20"], "16": ["17", "19", "18"], "18": ["19"]}

# ---------- grupos ----------
d['v2']['grupos'] = [
 {"id": "eje", "nombre": "Eje y tensores", "corto": "Eje", "piezas": ["27", "30", "31", "32a", "32b"],
  "torn": [{"nombre": "Tuerca y arandela del eje", "corto": "Tuerca", "ids": ["28", "29"], "cant": 2},
           {"nombre": "Tuercas de los tensores", "corto": "Tuercas", "ids": ["33", "34"], "cant": 4}],
  "pasos": [1], "marca": [430, 330]},
 {"id": "barra", "nombre": "Barra de torsión del freno", "corto": "Barra", "piezas": ["36"],
  "torn": [{"nombre": "Pernos de la barra", "corto": "Pernos", "ids": ["37", "41"], "cant": 2},
           {"nombre": "Arandelas, tuercas y chavetas de la barra", "corto": "Tuercas", "ids": ["38a", "39a", "40a", "38b", "39b", "40b"], "cant": 6}],
  "pasos": [0, 2], "marca": [560, 440]},
 {"id": "arrastre", "nombre": "Cadena, corona y porta sprocket", "corto": "Arrastre", "piezas": ["35", "20", "16", "5", "6", "24", "17", "19", "18"],
  "torn": [{"nombre": "Tornillos, tuercas y arandelas de la corona", "corto": "Tornillería", "ids": ["22", "23", "21"], "cant": 10}],
  "pasos": [1, 4, 5], "marca": [330, 170]},
 {"id": "freno", "nombre": "Freno de tambor", "corto": "Freno", "piezas": ["7", "8", "9", "10", "11", "12", "13"],
  "torn": [{"nombre": "Tornillo y tuerca de la leva", "corto": "Tornillo", "ids": ["14", "15"], "cant": 2}],
  "pasos": [3], "marca": [690, 150]},
 {"id": "rueda", "nombre": "Rueda, llanta y rodamientos", "corto": "Rueda", "piezas": ["1", "25", "26", "3", "4", "2"], "torn": [],
  "pasos": [6], "marca": [680, 380]},
]
d['v2']['con3d'] = ["16", "1"]
d['v2']['inicio'] = "Piezas de la rueda trasera"
d['v2'].pop('deriva', None)
d['remapeo']['mapa']['25'], d['remapeo']['mapa']['26'] = '26', '25'  # en el Crypton la llanta es 25 y el neumático 26

# ---------- fichas ----------
CAT = "catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 26"
MT = "manual de taller Crypton FI 115, cap. 6 «Rueda trasera y freno»"
def F(n, nombre, que, sirve, sint, fallas, dec, porque, dif, cuando, arr, con, extra_ok=None, cd=None):
    e = E['fichas'][n]
    f = {"nombre": nombre, "cat": e['cat'], "codigo": e.get('codigo', ''), "que": que, "sirve": sirve,
         "sintomas": sint, "fallas": fallas, "decision": dec, "porque": porque, "dif": dif, "cuando": cuando,
         "arrastra": arr, "conecta": con,
         "certeza": [["ok", f"Nombre, cantidad y código: {CAT}."]] + ([["ok", extra_ok]] if extra_ok else []) +
                    [["ap", "Función, fallas y decisión: práctica de taller."]],
         "certezaDe": cd or {"que": "ok", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap"}}
    return f
FI = {}
FI['1'] = F('1', "Rin trasero", "La rueda de aleación de cinco brazos: el cubo con el tambor del freno viene fundido en la misma pieza.",
  "Sostiene la [[25|llanta]], lleva los [[3|rodamientos]] y es el tambor donde frenan las [[8|bandas]].",
  ["La rueda vibra a cierta velocidad.", "La llanta pierde aire por el borde del rin."],
  [["golpe", "Un hueco a velocidad tuerce la pestaña o raja un brazo."], ["desgaste", "El tambor se ovala o se raya con bandas gastadas hasta el metal."]],
  "cambia", "Torcido o rajado no se endereza con seguridad: va nuevo.", "taller",
  "Revisa que gire derecho cada vez que cambies la llanta.", ["Rin torcido → la [[25|llanta]] se gasta dispareja y la moto vibra."], ["25", "3", "4", "8", "6"],
  "Rin de aleación con tambor: catálogo, fig. 26 (rueda fundida).")
FI['2'] = F('2', "Buje separador de la rueda", "El tubo que va adentro del cubo, entre los dos [[3|rodamientos]], por donde pasa el [[27|eje]].",
  "Deja la distancia justa entre los rodamientos para que el apriete del eje no los aplaste.",
  ["La rueda queda dura después de apretar el eje.", "Rodamientos que se dañan seguido."],
  [["maluso", "Se olvida al cambiar rodamientos o se mete torcido."], ["desgaste", "Las puntas se marcan si los rodamientos giraron flojos."]],
  "cambia", "Es barato; marcado o doblado, va nuevo.", "taller", "Revísalo cada vez que cambies los rodamientos de la rueda.",
  ["Sin buje → el apriete del [[28|eje]] carga de lado los [[3|rodamientos]]."], ["3", "4", "27"])
FI['3'] = F('3', "Rodamiento de la rueda (lado del freno)", "El rodamiento sellado del cubo del lado del [[7|plato del freno]].",
  "Deja girar la rueda sobre el [[27|eje]] sin juego.",
  ["Zumbido que sube con la velocidad.", "La rueda tiene juego de lado con la moto en el gato."],
  [["humedad", "El agua del lavado a presión lo oxida."], ["desgaste", "Los kilómetros le abren juego."]],
  "cambia", "Un rodamiento con juego no se repara: va nuevo, en pareja con el otro.", "taller",
  "Mueve la rueda de lado cada vez que la desmontes.", ["Rodamiento con juego → la rueda bambolea y la [[35|cadena]] se sale."], ["4", "2", "1", "27"])
FI['4'] = F('4', "Rodamiento de la rueda (lado de la corona)", "El rodamiento sellado del cubo del lado de la cadena, debajo del [[16|porta sprocket]].",
  "Comparte con el otro [[3|rodamiento]] el peso de la moto y el tirón de la cadena.",
  ["Zumbido que sube con la velocidad.", "Juego de lado en la rueda."],
  [["humedad", "Entra agua si el [[5|O-ring]] está roto."], ["desgaste", "Una cadena muy tensa lo carga de más."]],
  "cambia", "Se cambia nuevo y en pareja con el otro rodamiento.", "taller",
  "Revísalo con el otro rodamiento cada vez que desmontes la rueda.", ["Rodamiento malo → la corona bambolea y la [[35|cadena]] se gasta torcida."], ["3", "2", "16", "5"])
FI['5'] = F('5', "O-ring del porta sprocket", "El anillo de caucho entre el cubo de la rueda y el [[16|porta sprocket]].",
  "Sella la unión para que no entre agua ni polvo a los [[6|cauchos]] ni al [[4|rodamiento]].",
  ["Óxido o barro adentro del cubo al desarmar."], [["edad", "Se reseca y se parte."], ["maluso", "Se pellizca al meter el porta sprocket torcido."]],
  "cambia", "Es barato: cámbialo cada vez que lo saques.", "media", "Cámbialo cada vez que desarmes el porta sprocket.",
  ["O-ring roto → entra agua y se oxida el [[4|rodamiento]]."], ["16", "6", "4"])
FI['6'] = F('6', "Cauchos del cubo", "Los cuatro tacos de caucho que van entre el cubo de la rueda y el [[16|porta sprocket]].",
  "Amortiguan el tirón de la [[35|cadena]] al acelerar y al soltar.",
  ["Golpe o «tac» al acelerar y al soltar.", "La corona se mueve hacia adelante y atrás con la rueda quieta."],
  [["desgaste", "Se aplastan con los kilómetros."], ["edad", "Se resecan y se rajan."]],
  "cambia", "Gastados no se reparan: los cuatro van nuevos.", "media", "Revísalos cada vez que cambies el kit de arrastre.",
  ["Cauchos gastados → el [[16|porta sprocket]] golpea el cubo y la [[35|cadena]] da tirones."], ["16", "1", "35"])
FI['7'] = F('7', "Plato del freno", "El plato que tapa el tambor del lado derecho: lleva las [[8|bandas]], el [[13|eje abrebandas]] y la [[11|leva]].",
  "Sostiene las bandas; la [[36|barra de torsión]] no lo deja girar con la rueda.",
  ["Chirrido al frenar.", "El pedal baja más de lo normal."],
  [["humedad", "El agua entra y oxida el eje abrebandas."], ["golpe", "Se raja si la barra queda suelta."]],
  "repara", "Se limpia y se engrasa el eje; rajado, va nuevo.", "media", "Límpialo cada vez que cambies las bandas.",
  ["Plato suelto → gira con la rueda y el freno se traba."], ["8", "13", "11", "36"])
FI['8'] = F('8', "Bandas del freno", "Las dos bandas con forro que se abren adentro del tambor del [[1|rin]].",
  "Rozan el tambor y frenan la rueda cuando pisas el pedal.",
  ["El freno trasero no agarra.", "Chirrido o rayado metálico.", "El [[12|indicador]] llega al final de la escala."],
  [["desgaste", "El forro se gasta hasta el metal."], ["humedad", "Mojadas o con grasa, resbalan."]],
  "cambia", "Se cambian en juego cuando el forro llega a 2,0 mm.", "media",
  "Mira el indicador en cada mantenimiento; forro mínimo 2,0 mm.", ["Bandas gastadas → rayan el tambor del [[1|rin]]."], ["7", "9", "10", "13", "1"],
  f"Forro mínimo 2,0 mm y cambio en juego: {MT}, p. 6-20.", {"que": "ok", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ok", "cuando": "ok"})
FI['9'] = F('9', "Resorte de las bandas", "Uno de los dos resortes que unen las [[8|bandas]] por sus puntas.",
  "Cierra las bandas cuando sueltas el pedal, para que no rocen.",
  ["El freno queda pegado o la rueda se calienta."], [["calor", "El calor del frenado lo debilita."], ["edad", "Se estira y pierde fuerza."]],
  "cambia", "Se cambia con las bandas: es barato.", "media", "Cámbialo cada vez que cambies las bandas.",
  ["Resorte flojo → las [[8|bandas]] rozan y se recalientan."], ["8", "10"])
FI['10'] = F('10', "Resorte de las bandas (el otro)", "El otro resorte de las [[8|bandas]], distinto del primero: va en la otra punta.",
  "Junto con el [[9|otro resorte]], devuelve las bandas a su lugar.",
  ["El freno queda pegado."], [["calor", "El calor lo debilita."], ["maluso", "Se cambia de punta con el otro al armar."]],
  "cambia", "Se cambia con las bandas.", "media", "Cámbialo cada vez que cambies las bandas.",
  ["Resortes cambiados de punta → las [[8|bandas]] no cierran parejo."], ["8", "9"])
FI['11'] = F('11', "Leva del freno", "El brazo en la punta del [[13|eje abrebandas]], donde llega la varilla del pedal.",
  "Convierte el tirón de la varilla en giro del eje que abre las [[8|bandas]].",
  ["Pedal largo o esponjoso.", "El freno no suelta del todo."],
  [["maluso", "Montada fuera de su marca, el freno pierde recorrido."], ["desgaste", "Las estrías se comen si el tornillo queda flojo."]],
  "repara", "Se monta de nuevo en su marca; con estrías comidas, va nueva.", "media",
  "Revisa su marca cada vez que cambies las bandas.", ["Leva corrida → el pedal pierde recorrido y el freno no agarra."], ["13", "12", "14", "8"],
  f"Marca del eje alineada con la de la leva al armar: {MT}, p. 6-21.")
FI['12'] = F('12', "Indicador de desgaste", "La placa con flecha que va en el [[13|eje abrebandas]] y apunta a una escala del [[7|plato]].",
  "Te dice sin desarmar cuánto forro les queda a las [[8|bandas]].",
  ["La flecha llega al final de la escala al pisar el freno."], [["maluso", "Se monta en otro diente y marca mal."]],
  "repara", "Se monta en su posición; casi nunca se daña.", "facil", "Míralo con el pedal pisado en cada mantenimiento.",
  ["Indicador mal puesto → crees que hay forro y las [[8|bandas]] llegan al metal."], ["13", "8", "7"])
FI['13'] = F('13', "Eje abrebandas", "El eje que atraviesa el [[7|plato]]: adentro tiene una leva plana que separa las [[8|bandas]].",
  "Al girar, abre las bandas contra el tambor.",
  ["Pedal duro.", "El freno queda pegado."], [["humedad", "Se oxida en el plato y se pega."], ["desgaste", "La leva plana se gasta y pierde recorrido."]],
  "repara", "Se limpia y se engrasa poco; gastado, va nuevo.", "media", "Engrásalo poco cada vez que cambies las bandas.",
  ["Eje pegado → el freno trasero queda frenando."], ["11", "12", "7", "8"],
  f"Grasa de litio en el eje abrebandas al armar: {MT}, p. 6-22.")
FI['14'] = F('14', "Tornillo de la leva", "El tornillo que aprieta la [[11|leva]] sobre el [[13|eje abrebandas]].",
  "Cierra la leva para que no patine sobre las estrías.", ["La leva se mueve sobre el eje."], [["maluso", "Flojo, la leva se come las estrías."]],
  "cambia", "Si la rosca está pasada, va nuevo.", "facil", "Revísalo cada vez que cambies las bandas.",
  ["Tornillo flojo → la [[11|leva]] patina y el freno pierde recorrido."], ["11", "15"],
  f"Tornillo de la leva 7 N·m: {MT}, p. 6-21.", {"que": "ok", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ok"})
FI['15'] = F('15', "Tuerca de la leva", "La tuerca que cierra el [[14|tornillo]] de la [[11|leva]].",
  "Mantiene apretada la leva.", ["La leva se mueve sobre el eje."], [["maluso", "Se pierde si no se aprieta."]],
  "cambia", "Es barata: va nueva si se daña.", "facil", "Revísala con el tornillo.", ["Sin tuerca → el [[14|tornillo]] se sale."], ["14", "11"])
FI['16'] = F('16', "Porta sprocket", "La pieza que lleva la [[20|corona]] atornillada y entra en el cubo del [[1|rin]] sobre los [[6|cauchos]].",
  "Pasa el giro de la [[35|cadena]] a la rueda.",
  ["La corona bambolea.", "Golpe al acelerar."],
  [["desgaste", "Se comen los asientos de los cauchos."], ["golpe", "Se raja si los tornillos de la corona se aprietan chuecos."]],
  "repara", "Se le cambian rodamiento y retén; rajado, va nuevo.", "taller", "Revisa su juego cada vez que cambies el kit de arrastre.",
  ["Porta sprocket con juego → la corona se tuerce y la [[35|cadena]] se sale."], ["20", "6", "19", "22", "5"])
FI['17'] = F('17', "Buje del porta sprocket", "El tubo que va adentro del [[19|rodamiento]] del porta sprocket, por donde pasa el [[27|eje]].",
  "Aguanta el apriete del eje sin aplastar el rodamiento.", ["Rodamiento que se daña seguido."], [["desgaste", "Se marca si el rodamiento giró flojo."]],
  "cambia", "Marcado, va nuevo.", "taller", "Revísalo cada vez que cambies el rodamiento.",
  ["Buje gastado → el [[19|rodamiento]] gira flojo sobre el eje."], ["19", "16", "27"])
FI['18'] = F('18', "Retén del porta sprocket", "El retén del lado de afuera del [[16|porta sprocket]].",
  "Tapa el [[19|rodamiento]] contra el agua y el polvo.", ["Óxido o grasa sucia saliendo junto al eje."],
  [["edad", "El labio se reseca."], ["humedad", "El lavado a presión lo atraviesa."]],
  "cambia", "Un retén sacado no se vuelve a usar.", "taller", "Cámbialo cada vez que cambies el rodamiento.",
  ["Retén roto → el agua oxida el [[19|rodamiento]]."], ["19", "16"], f"Grasa en los labios del retén al armar: {MT}, p. 6-22.")
FI['19'] = F('19', "Rodamiento del porta sprocket", "El rodamiento sellado que va adentro del [[16|porta sprocket]].",
  "Deja girar el porta sprocket sobre el [[27|eje]] con la rueda.", ["La corona tiene juego de lado.", "Zumbido del lado de la cadena."],
  [["humedad", "Entra agua si el retén está roto."], ["desgaste", "Una cadena muy tensa lo carga de más."]],
  "cambia", "Con juego no se repara: va nuevo.", "taller", "Revisa el juego de la corona cada vez que ajustes la cadena.",
  ["Rodamiento con juego → la [[20|corona]] bambolea y la [[35|cadena]] se sale."], ["16", "18", "17"])
FI['20'] = F('20', "Corona", "El sprocket de 41 dientes atornillado al [[16|porta sprocket]].",
  "Recibe la [[35|cadena]] y mueve la rueda más despacio y con más fuerza que el piñón del motor.",
  ["La cadena salta al acelerar.", "Dientes afilados o en gancho."],
  [["desgaste", "Una cadena estirada le afila los dientes."], ["maluso", "Sin lubricar, se gasta en pocos miles de km."]],
  "cambia", "Se cambia en juego con la cadena y el piñón.", "media", "Revísala cada vez que ajustes la cadena.",
  ["Corona gastada → se come la [[35|cadena]] nueva en poco tiempo."], ["35", "16", "22", "23"], "41 dientes: catálogo, fig. 26.")
FI['21'] = F('21', "Arandelas de la corona", "Las dos arandelas que van bajo las tuercas de la [[20|corona]], una por cada par.",
  "Reparten el apriete de las [[23|tuercas]] sobre la corona.", ["Tornillos flojos en la corona."], [["maluso", "Se dejan por fuera al cambiar la corona."]],
  "cambia", "Son baratas: nuevas si se doblan.", "media", "Revísalas cada vez que cambies la corona.",
  ["Sin arandelas → las [[23|tuercas]] se aflojan."], ["20", "22", "24"])
FI['22'] = F('22', "Tornillos de la corona", "Los cuatro tornillos que pasan por la [[20|corona]] y el [[16|porta sprocket]].",
  "Sujetan la corona junto con sus [[23|tuercas]].", ["La corona se mueve sobre el porta sprocket."], [["maluso", "Apretados sin cruz, tuercen la corona."]],
  "cambia", "Con la rosca dañada, van nuevos.", "media", "Revísalos cada vez que cambies la corona.",
  ["Tornillos flojos → la [[20|corona]] bambolea y la [[35|cadena]] se sale."], ["20", "23", "16"])
FI['23'] = F('23', "Tuercas de la corona", "Las cuatro tuercas que cierran los [[22|tornillos]] de la [[20|corona]].",
  "Aprietan la corona contra el [[16|porta sprocket]].", ["La corona se mueve."], [["maluso", "Se aprietan sin cruz o sin torque."]],
  "cambia", "Nuevas si la rosca se daña.", "media", "Apriétalas en cruz cada vez que cambies la corona.",
  ["Tuercas flojas → la [[20|corona]] se tuerce."], ["22", "21", "20"])
FI['24'] = F('24', "Espaciador de la corona", "El aro delgado que va junto a la [[20|corona]], del lado de las tuercas.",
  "Da la distancia justa para que la corona quede en línea con el piñón.", ["Los tornillos de la corona se aflojan."],
  [["maluso", "Se pierde al cambiar la corona."]], "cambia", "Si falta, va nuevo: sin él la corona queda corrida.", "media",
  "Revisa que esté cada vez que cambies la corona.", ["Sin espaciador → la [[35|cadena]] trabaja torcida."], ["20", "16"],
  cd={"que": "ap", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap"})
FI['25'] = F('25', "Llanta trasera", "La cubierta 80/90-17 con labrado, montada en el [[1|rin]] con el [[26|neumático]] adentro.",
  "Agarra el piso y lleva la fuerza de la rueda al pavimento.",
  ["La moto se va de lado en curva.", "Labrado liso en el centro."],
  [["desgaste", "Se gasta en el centro con los kilómetros."], ["maluso", "Con poca presión se calienta y se raja de lado."]],
  "cambia", "Se cambia cuando el labrado llega al indicador.", "taller",
  "Revisa la presión en frío cada semana: 33 psi hasta 90 kg y 41 psi con más carga.",
  ["Llanta baja → se gasta de lado y la moto pierde agarre."], ["26", "1"],
  "Medida 80/90-17: catálogo; presión 33 y 41 psi: manual del propietario Crypton FI.",
  {"que": "ok", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ok"})
FI['26'] = F('26', "Neumático", "La cámara 2.75-17 que va adentro de la [[25|llanta]], con su válvula.",
  "Guarda el aire que sostiene la llanta.", ["La llanta se baja de un día para otro."],
  [["golpe", "Un hueco con poca presión la pellizca."], ["edad", "Se reseca junto a la válvula."]],
  "repara", "Un pinchazo pequeño se parcha; rajada en la válvula, va nueva.", "taller", "Revísala cada vez que la llanta pierda aire.",
  ["Neumático con fuga → rodar bajo daña la [[25|llanta]]."], ["25", "1"])
FI['27'] = F('27', "Eje de la rueda trasera", "La varilla de acero que atraviesa los [[32|tensores]], los bujes, la rueda y el [[7|plato del freno]].",
  "Sostiene la rueda en el basculante y, con los tensores, deja ajustar la cadena.",
  ["La rueda tiene juego aunque los rodamientos estén bien."], [["humedad", "Sin grasa se oxida y se pega."], ["golpe", "Se dobla en una caída."]],
  "cambia", "Doblado no se endereza: va nuevo.", "media", "Engrásalo cada vez que saques la rueda.",
  ["Eje doblado → la rueda va cruzada y gasta la [[35|cadena]]."], ["28", "30", "31", "32", "2"], f"Grasa de litio en el eje: {MT}, p. 6-22.")
FI['28'] = F('28', "Tuerca del eje", "La tuerca autoblocante que cierra el [[27|eje]] trasero.",
  "Aprieta el eje para que la rueda no se mueva.", ["La rueda se corre al frenar."], [["maluso", "Apretada sin torque o reusada muchas veces."]],
  "cambia", "Es autoblocante: si ya gira suelta con la mano, va nueva.", "media", "Apriétala a 60 N·m cada vez que ajustes la cadena.",
  ["Tuerca floja → el [[27|eje]] se corre y la cadena se suelta."], ["27", "29", "32"], f"Torque 60 N·m: {MT}, p. 6-23.",
  {"que": "ok", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ok"})
FI['29'] = F('29', "Arandela del eje", "La arandela plana bajo la [[28|tuerca del eje]].",
  "Reparte el apriete sobre el [[32|tensor]].", ["El tensor se marca con la tuerca."], [["maluso", "Se pierde al sacar la rueda."]],
  "cambia", "Es barata: nueva si se dobla.", "facil", "Revisa que esté cada vez que saques la rueda.",
  ["Sin arandela → la [[28|tuerca]] se come el tensor."], ["28", "32"])
FI['30'] = F('30', "Buje izquierdo", "El collar del lado de la cadena, entre el [[32|tensor]] y el [[16|porta sprocket]].",
  "Centra la rueda en el basculante.", ["La corona queda corrida y la cadena roza."], [["maluso", "Se cambia de lado con el otro buje."]],
  "cambia", "Marcado, va nuevo.", "facil", "Anota su lado cada vez que saques la rueda.",
  ["Bujes cambiados de lado → la [[35|cadena]] trabaja torcida."], ["27", "16", "31"])
FI['31'] = F('31', "Buje derecho", "El collar del lado del freno, entre el basculante y el [[7|plato]].",
  "Centra la rueda del lado del freno.", ["El plato roza el basculante."], [["maluso", "Se cambia de lado con el otro buje."]],
  "cambia", "Marcado, va nuevo.", "facil", "Anota su lado cada vez que saques la rueda.",
  ["Buje fuera de lugar → la rueda queda corrida."], ["27", "7", "30"])
FI['32'] = F('32', "Tensores de la cadena", "Las dos platinas en las puntas del basculante, con su perno de ajuste y la escala de marcas.",
  "Corren el [[27|eje]] hacia atrás para dar el juego de la [[35|cadena]] y dejan la rueda en línea.",
  ["Las marcas de los dos lados no coinciden.", "Ya no alcanzan a tensar la cadena."],
  [["maluso", "Se corre uno más que el otro."], ["desgaste", "Con la cadena estirada llegan al tope."]],
  "repara", "Se ajustan; con la rosca dañada, van nuevos.", "facil", "Ajústalos cada vez que la holgura pase de 40 mm.",
  ["Tensores desiguales → el [[27|eje]] queda cruzado y la [[35|cadena]] se sale."], ["27", "33", "34", "35"],
  "Holgura de la cadena 30–40 mm: manual de taller, p. 6-70.")
FI['33'] = F('33', "Contratuercas de los tensores", "Las tuercas hexagonales de afuera, en el perno de cada [[32|tensor]]: frenan a las [[34|tuercas de ajuste]].",
  "Impiden que el tensor se afloje con la vibración.", ["El juego de la cadena cambia solo."], [["maluso", "Se olvida apretarlas después de ajustar."]],
  "cambia", "Nuevas si la rosca se daña. Apriétalas a 7 N·m (manual de taller, p. 6-15).", "facil", "Apriétalas cada vez que tenses la cadena.",
  ["Contratuerca floja → el [[32|tensor]] se mueve con la vibración."], ["34", "32"],
  cd={"que": "ap", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap"})
FI['34'] = F('34', "Tuercas de ajuste de los tensores", "Las tuercas especiales de adentro, contra el basculante, en el perno de cada [[32|tensor]]: con ellas corres el eje.",
  "Fijan la posición del tensor y con ella el juego de la cadena.", ["El juego de la cadena cambia solo."], [["maluso", "Se pasa la rosca por girar con la tuerca del eje apretada."]],
  "cambia", "Con la rosca pasada, van nuevas.", "facil", "Ajústalas cada vez que tenses la cadena.",
  ["Tuerca pasada → el [[32|tensor]] se corre y la cadena se afloja."], ["32", "33"],
  cd={"que": "ap", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ap"})
FI['35'] = F('35', "Cadena", "La cadena RK 420SBZ1 de 106 eslabones que une el piñón del motor con la [[20|corona]].",
  "Lleva la fuerza del motor a la rueda.",
  ["Ruido de cadena seca.", "Golpea la caja de la cadena al soltar el acelerador.", "Juego de más de 40 mm."],
  [["desgaste", "Se estira con los kilómetros."], ["maluso", "Sin lubricar se oxida y se pega."]],
  "cambia", "Estirada no se recorta: se cambia en juego con corona y piñón.", "facil",
  "Lubrícala cada 600 km y revisa que tenga 30–40 mm de juego.", ["Cadena estirada → afila los dientes de la [[20|corona]]."], ["20", "32", "16"],
  "Holgura 30–40 mm: manual de taller, p. 6-70, y manual del propietario.",
  {"que": "ok", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ok"})
FI['36'] = F('36', "Barra de torsión del freno", "La platina que une el [[7|plato del freno]] con el basculante.",
  "No deja que el plato gire con la rueda cuando las [[8|bandas]] frenan.",
  ["Golpe seco en la rueda trasera al frenar.", "El pedal se va hasta el fondo de golpe."],
  [["maluso", "Se monta sin chaveta y la tuerca se cae."], ["golpe", "Se dobla con una piedra."]],
  "cambia", "Doblada o con los huecos ovalados, va nueva.", "media", "Revisa pernos y chavetas cada vez que saques la rueda.",
  ["Barra suelta → el [[7|plato]] gira con la rueda y la frena de golpe."], ["7", "37", "41"],
  f"Perno del lado del plato: 19 N·m: {MT}, p. 6-22.")
FI['37'] = F('37', "Perno de la barra (lado del plato)", "El perno que une la [[36|barra]] con el [[7|plato del freno]].",
  "Sujeta la barra al plato.", ["Golpe al frenar."], [["maluso", "Sin chaveta, su tuerca se afloja."]],
  "cambia", "Gastado o doblado, va nuevo.", "facil", "Apriétalo a 19 N·m y con chaveta nueva cada vez que lo saques.",
  ["Perno suelto → la [[36|barra]] se suelta."], ["36", "39", "40"], f"19 N·m: {MT}, p. 6-22.",
  {"que": "ok", "sirve": "ap", "sintomas": "ap", "fallas": "ap", "porque": "ap", "cuando": "ok"})
FI['38'] = F('38', "Arandelas de la barra", "Las dos arandelas bajo las [[39|tuercas]] de la barra, una en cada punta.",
  "Reparten el apriete sobre la [[36|barra]].", ["La barra se marca con la tuerca."], [["maluso", "Se pierden al desarmar."]],
  "cambia", "Son baratas: nuevas si se doblan.", "facil", "Revisa que estén cada vez que saques la barra.",
  ["Sin arandela → la [[39|tuerca]] se afloja."], ["39", "36"])
FI['39'] = F('39', "Tuercas de la barra", "Las dos tuercas de los pernos de la [[36|barra]], frenadas con [[40|chaveta]].",
  "Cierran los pernos de la barra.", ["Golpe al frenar."], [["maluso", "Sin chaveta se aflojan."]],
  "cambia", "Nuevas si la rosca se daña.", "facil", "Revísalas cada vez que saques la rueda.",
  ["Tuerca perdida → la [[36|barra]] se suelta."], ["37", "41", "40"])
FI['40'] = F('40', "Chavetas de la barra", "Los pasadores partidos que atraviesan los pernos de la [[36|barra]] por encima de la [[39|tuerca]].",
  "Impiden que la tuerca se salga aunque se afloje.", ["Chaveta ausente al revisar."], [["maluso", "Se reusan y se parten."]],
  "cambia", "Siempre nuevas: las chavetas dobladas ya no se reusan.", "facil", "Ponlas nuevas cada vez que saques la barra.",
  ["Sin chaveta → la [[39|tuerca]] se cae y la barra se suelta."], ["39", "37", "41"])
FI['41'] = F('41', "Perno de la barra (lado del basculante)", "El perno que une la [[36|barra]] con el basculante.",
  "Sujeta la barra al basculante.", ["Golpe al frenar."], [["maluso", "Sin chaveta, su tuerca se afloja."]],
  "cambia", "Gastado o doblado, va nuevo.", "facil", "Revísalo con chaveta nueva cada vez que saques la barra.",
  ["Perno suelto → la [[36|barra]] se suelta."], ["36", "39", "40"])
d['fichas'] = FI
d['nombres'] = {k: v['nombre'] for k, v in FI.items()}
d['refsFigura'] = [str(i) for i in range(1, 42)]
d['ordenChips'] = ["27", "30", "31", "32", "28", "29", "33", "34", "36", "37", "41", "38", "39", "40", "35", "20", "16", "5", "6", "24",
                   "17", "19", "18", "22", "23", "21", "7", "8", "9", "10", "11", "12", "13", "14", "15", "1", "25", "26", "3", "4", "2"]
d['kits'] = {}
d['ocultas'] = []
d['contexto'] = [{"arte": "arteTijera", "alPrincipio": True}]

# ---------- página ----------
d['cabeza'] = {"cinta": "TallerYa · esquema piloto · fig. 26", "titulo": "Rueda trasera · Yamaha Crypton FI 115",
               "aviso": "Prototipo local. Dibujos propios de TallerYa; números de la fig. 26 del catálogo de partes (BF24): rin de aleación y freno de tambor."}
d['visor'] = {"titulo": "Rueda trasera", "sub": "Fig. 26 · 41 números"}
d['textos'] = {"pestanasAria": "Qué ver de la rueda trasera",
  "laminaAria": "Dibujo de la rueda trasera de la Yamaha Crypton FI 115 desde el lado de la cadena: corona, cadena, porta sprocket, tensores, eje y, detrás, el freno de tambor con su barra de torsión. Cada número abre la ficha de su pieza.",
  "introFunciona": "Cómo llega la fuerza del motor a la rueda, en cinco pasos. A la izquierda, piñón, cadena y corona; a la derecha, los cauchos del cubo y las marcas de los tensores.",
  "introCadenas": "En la rueda trasera una pieza mala gasta a las demás: así se encadenan las fallas.",
  "introCuando": "Lo que pide el manual y lo que conviene revisar en la rueda trasera."}
d['pie'] = "TallerYa · piloto del esquema · rueda trasera Crypton FI 115 · 28-nov-2026 · solo local"
d['fuentes'] = {"seguro": [
  "Números, nombres, cantidades y códigos de las 41 referencias: catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 26; corona de 41 dientes, cadena RK 420SBZ1 de 106 eslabones, llanta 80/90-17 y neumático 2.75-17.",
  "Tuerca del eje 60 N·m, barra de torsión al plato 19 N·m y al basculante 16 N·m, tuercas de la corona 30 N·m (dibujo de la p. 6-15), forro mínimo de las bandas 2,0 mm, marcas de la leva y grasa de litio al armar: manual de taller Crypton FI 115, cap. 6 «Rueda trasera y freno» (págs. 6-15 a 6-23).",
  "Holgura de la cadena 30–40 mm: manual de taller, p. 6-70, y manual del propietario Crypton FI; presión de la llanta: manual del propietario."],
  "aproximado": ["Vista desde el lado izquierdo, en caballera: el freno queda detrás de la rueda; el arte parte de otra rueda trasera del piloto, adaptada a esta figura.",
  "Orden del desarme, fallas y síntomas: práctica de taller; el manual da el orden del desmontaje (págs. 6-15 a 6-18).",
  "Lugar del espaciador (24) y cuál de las tuercas del tensor (33, 34) es la contratuerca: por confirmar con la moto."],
  "lista": ["Catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 26.", "Manual de taller Yamaha Crypton FI 115 (traducción), cap. 6.", "Manual del propietario Yamaha Crypton FI (BF2)."]}
ok = '<span class="esq-s-ok">Seguro</span>'; ap = '<span class="esq-s-ap">Aprox.</span>'
d['cuando'] = [E['cuando'][0],
  {"que": "Revisar el juego de la cadena", "cuando": "Cada vez que la lubricas: <b>30–40 mm</b> en el centro del tramo de abajo, con la moto en el gato.",
   "fuente": f"Holgura: manual de taller, p. 6-70; frecuencia: práctica de taller. {ap}"},
  {"que": "Presión de la llanta trasera", "cuando": "Cada semana, en frío: <b>33 psi</b> hasta 90 kg y <b>41 psi</b> con más carga.",
   "fuente": f"Manual del propietario Crypton FI, sección «Neumáticos». {ok}"},
  {"que": "Revisar las bandas del freno", "cuando": "Mira el <b>indicador de desgaste</b> con el pedal pisado en cada mantenimiento; forro mínimo <b>2,0 mm</b>.",
   "fuente": f"Límite: manual de taller, p. 6-20; frecuencia: práctica de taller. {ap}"}]
d['pendientes'] = ["Paso 2: el manual (p. 6-17) saca con la varilla un resorte de compresión y un pasador de la leva; no caben en el paso (250 caracteres): llevarlos a la ficha que corresponda."]
for _n, _c in (('2', 'ESPACIADOR · 1 pieza'), ('27', 'EJE DE RUEDA · 1 pieza')):
    FI[_n]['cat'] = _c

# ---------- «Cómo funciona» y cadenas ----------
fp = d['funciona']['pasos']
fp[1]['t'] = "<b>2 · Arrancas en primera.</b> El piñón del motor jala la cadena por el tramo de arriba, que se tensa; la corona de 41 dientes gira más despacio y con más fuerza. Los cauchos se aprietan y suavizan el tirón."
fp[3]['t'] = fp[3]['t'].replace("golpea el deslizador", "golpea la caja de la cadena")
fp[4]['t'] = "<b>5 · Ajustas con los tensores.</b> Moto apagada, en neutro: aflojas la tuerca del eje y giras los dos tensores igual, hasta 30–40 mm de juego y marcas iguales. Aprietas la tuerca a 60 N·m y reajustas el pedal del freno."
fp[2]['t'] = "<b>3 · Andando con buen juego.</b> Con 30–40 mm de juego y las marcas de los dos tensores iguales, la cadena entra derecha en la corona y se gasta poco."
d['cadenas'] = [
 {"t": "Cadena sin lubricar", "p": [["35", "Seca, la cadena se estira y su juego pasa de 40 mm."], ["32", "Corres los tensores hasta que ya no alcanzan."],
   ["20", "Los dientes de la corona se afilan y la cadena salta."], ["6", "Los tirones de la cadena floja rompen los cauchos."]]},
 {"t": "Tensores desiguales", "p": [["32", "Corres uno de los tensores más que el otro."], ["27", "El eje queda cruzado y la rueda no va en línea con el piñón."],
   ["35", "La cadena se come los costados de la corona y se puede salir."], ["19", "El rodamiento del porta sprocket recibe carga de lado y toma juego."]]},
 {"t": "Barra de torsión sin chaveta", "p": [["40", "Montas la tuerca sin chaveta o reusas una partida."], ["39", "La vibración afloja la tuerca hasta que se cae."],
   ["36", "La barra queda suelta del plato."], ["7", "Al frenar, el plato gira con la rueda y el freno se traba de golpe."]]},
]

# auditoría 29-nov: el plato (7) y la barra (36) asoman detrás de la rueda: su número se ve armado, así la píldora no flota
for _p in d['piezas']:
    if _p['id'] in ('7', '36'):
        _p['vis'] = 'arm'; _p.pop('oculto', None); _p['et'] = {'7': [110, -40], '36': [10, 60]}[_p['id']]
out = os.path.join(M, 'datos', L + '.json')
json.dump(d, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def run(*a):
    r = subprocess.run([PY, *a], cwd=RAIZ, capture_output=True, text=True, encoding='utf-8', errors='replace')
    print((r.stdout + r.stderr).strip()[-1500:])
run(os.path.join(M, 'plantillas_ficha.py'), out, '--escribir')
run(os.path.join(M, 'separar_numeros.py'), out, '--escribir')
if os.path.exists(os.path.join(M, 'datos', L + '.hallazgos.json')):
    run(os.path.join(M, 'aplicar_hallazgos.py'), '--reaplicar', L)
run(os.path.join(M, 'autocontrol.py'), L, '--rapido')
