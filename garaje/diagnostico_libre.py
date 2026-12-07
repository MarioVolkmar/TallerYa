"""«Describe la falla»: lleva un texto libre del motero a las 2-3 causas más probables del árbol del diagnóstico guiado.

No inventa nada: solo puede devolver hojas del árbol de diagnostico.py (síntoma + respuestas → resultado), con el mismo
enlace que daría responder las preguntas. Dos capas, ambas locales y en CPU:

1. Léxica (siempre): texto normalizado + diccionario de jerga colombiana (JERGA) que traduce «tironea», «se ahoga»,
   «chilla» o «se apaga en frío» a las palabras del árbol, y BM25 sobre el texto de cada hoja. ~1 ms.
2. Semántica (opcional): embeddings de multilingual-e5-small en ONNX (onnxruntime + tokenizers), con el índice de las
   hojas precalculado por `manage.py indexar_diagnostico`. Solo se usa si están el modelo, el índice al día y las
   librerías; si falta algo queda la capa léxica sola. Ver informes_noche/diagnostico-ia.md para activarla.
"""
import difflib
import hashlib
import json
import logging
import math
import re
import threading
import unicodedata
from collections import Counter
from functools import lru_cache
from pathlib import Path

from django.conf import settings

from . import diagnostico as dx

log = logging.getLogger(__name__)

MAX_TEXTO = 500        # lo que se guarda y se manda al taller
MIN_PALABRAS = 2       # con menos no se busca: «ruido» solo es mejor elegirlo en los botones
MAX_CANDIDATOS = 3

# Jerga y formas de decirlo → palabras que usa el árbol. Patrones sobre el texto plano (sin tildes, minúsculas).
# Al revisar el árbol, mantener: si se agrega un síntoma o una opción con palabras nuevas, sumar aquí su jerga.
JERGA = [
    # Arranque
    (r"no (arranca|enciende|quiere prender|quiere arrancar|da arranque|prendio)|no me prende|no prendio", "no prende"),
    (r"(solo|nada mas) (suena|hace|da) (un )?(clic|click|tic)|hace clic", "solo suena un clic no hace nada"),
    (r"(burro|motor de arranque|arranque electrico)", "motor de arranque gira"),
    (r"(gira|da vueltas|crank\w*) (pero|y) no (prende|arranca|enciende)", "el motor gira pero no prende"),
    (r"(despacio|lento|sin fuerza|pesado) al (darle|dar) (arranque|encendido)|se le siente la bateria baja", "gira muy lento como sin fuerza bateria"),
    (r"no (da|tiene|hay) chispa|sin chispa", "chispa bujia bobina"),
    (r"pedal de arranque|patada|crank|cran\b", "motor gira no prende"),
    (r"(le doy|dandole|darle|doy|dar|le di) (pedal|patada)|pedal y pedal|pedalea", "el motor gira pero no prende"),
    (r"(cuesta|dificil|demora|tarda|no quiere|nada que|toca insistir)\w* (mucho |harto |para |en |de )*(prender|arrancar|encender|arranca|prende|enciende)|no (prende|arranca|enciende) (a la primera|rapido|facil)",
     "no prende cuesta prender"),
    (r"(prend|arranc|encend|enciend)\w*.{0,40}\b(frio|fria|mananas?|madrug\w*)|\b(frio|fria|mananas?|madrug\w*).{0,40}(prend|arranc|encend|enciend)|choque|cebador",
     "recien prendida en frio choque mezcla en frio"),
    (r"no (prende|arranca|enciende).{0,40}luces? (estan |se ven |muy |re )*(bajitas?|bajas?|debiles|apagadas?|no prenden)|luces? (bajitas?|bajas?|debiles).{0,40}no (prende|arranca|enciende)",
     "no hace nada o solo suena un clic no muy debiles bateria descargada gastada borne"),
    # Se apaga
    (r"se ahoga|ahogad[ao]|se le ahoga", "se apaga en minimo mezcla rica carburacion"),
    (r"se (apaga|muere|ahoga) (en|cuando esta) (frio|fria)|(en|recien) (frio|fria|prendida).{0,25}se (apaga|muere)|apaga.{0,12}(manana|madrugada)", "recien prendida en frio se apaga choque"),
    (r"se (apaga|muere) (en|cuando para en|cuando paro en) (los |el |un )?(semaforo|pare|trancon)|se apaga al frenar|se apaga en minimo|se apaga quieta", "se apaga en minimo al frenar en un semaforo"),
    (r"se (apaga|muere|corta|para)\w* (\w+ ){0,3}(andando|rodando|en marcha|en movimiento|en carretera)|se corta\b|se apaga de (repente|la nada)", "andando de repente se apaga corte"),
    (r"se (apaga|muere) (cuando|ya) (esta |se pone )?caliente|caliente se apaga", "despues de un rato cuando esta caliente se apaga"),
    (r"se (muere|apaga)\b", "se apaga"),
    (r"minimo.{0,20}\b(sube|baja|alto|bajo|loco|disparejo|irregular|inestable)|(sube|baja) y (baja|sube) (sola|solo)|(sube|baja) (sola|solo) (el minimo|las vueltas)|ralenti", "minimo inestable"),
    # Fuerza
    (r"tirone\w*|jalone\w*|tirones|cabece\w*|corcove\w*|\btos(e|io|iendo|iera|a)\b|atragant\w*|falla al acelerar|se queda al acelerar|\bhipo\b", "acelera con tirones pierde fuerza filtros bujia inyeccion gasolina"),
    (r"no (jala|tiene fuerza|tiene potencia|sube|coge velocidad|anda)|sin potencia|poca potencia|en las lomas|le falta fuerza|perdio fuerza|sin fuerza|floja|se queda en las subidas|no (le da|da) en las subidas|no pasa de", "pierde fuerza acelera lento"),
    (r"(se revoluciona|coge vueltas|sube de vueltas|acelera|se embala)\b.{0,20}(no avanza|no anda|no camina|no sale)", "el motor sube de vueltas pero la moto no avanza igual patina"),
    (r"(frenada|pesada|amarrada|arrastrando)", "se siente frenada o pesada como arrastrando algo"),
    # Ruidos
    (r"chill\w*|rechin\w*|pit\w* al frenar|suena fino|silba", "chillido chilla agudo"),
    (r"\bfren\w*\b.{0,30}\b(pit\w*|chill\w*|rechin\w*|silb\w*)|\b(pit\w*|chill\w*|rechin\w*|silb\w*).{0,30}\bfren\w*",
     "al frenar chillido agudo chilla pastillas"),
    (r"casca\w*|pistonea\w*|tiquetea|taca ?taca|tic ?tac|tiqui|golpeteo metalico", "tic tic metalico valvulas golpe"),
    (r"traque\w*|matraca|cascajo|suena como (lata|tarro|cadena)|suena suelt\w*|carraca", "traqueteo de cadena suelta ruido"),
    (r"^(?!.*(manubrio|timon|cacho|direccion|rueda|barras|freno|frenar)).*(golpe\w*|tun ?tun|toc ?toc|martill\w*)", "golpe seco y hondo"),
    (r"zumb\w*|aullido|silbido|zumbido", "zumba chilla"),
    (r"raspa\w*|metal con metal|metal contra metal|chirr\w*|suena a hierro", "raspado de metal contra metal"),
    (r"(?<!no )\b(suena|ruido|sonido|bulla|cruj\w*)", "ruido extrano"),
    (r"petarde\w*|explota|explosiones|tira tiros|tiros|truena|revienta|disparos", "petardeo escape"),
    (r"(exhosto|exosto|exhosto|mofle|mofler|silenciador|tubo de escape|escape) (sopla|pita|suena|roto)|sopla el (exhosto|exosto|mofle|escape)", "escape soplido fuga"),
    (r"exhosto|exosto|mofle|mofler|silenciador", "escape"),
    # Vibración e inestabilidad
    (r"tiembla\w*|tembl\w*|vibra\w*|zarandea|cosquill\w*", "vibra"),
    (r"\b(a|desde|pasando( de)?|de) (mas de )?\d{2,3}\b|a (alta )?velocidad|(voy|va|ir) (rapido|duro)|en (carretera|autopista)",
     "rodando desde cierta velocidad"),
    (r"bambole\w*|culea|colea|coletea|serpente\w*|se menea|zigzaguea|shimmy|se sacude", "inestable manubrio se sacude a velocidad"),
    (r"se (va|jala|tira|carga) (para|hacia|pa) (un|el) lado|se (va|jala|tira) (a la|para la) (derecha|izquierda)|tumba (para|a) un lado", "se va hacia un lado sin soltar el manubrio"),
    (r"(direccion|cacho|manubrio|timon) (dura|duro|pesada|pesado|tiesa|tieso|se traba|se pega)", "la direccion esta dura o pesada"),
    (r"(pinch\w*|ponch\w*|desinfl\w*|se baja la llanta|llanta (baja|vacia|bajita)|pinchazo|sin aire la llanta|llanta.{0,30}(sin aire|vacia|baja|desinfl\w*))", "una llanta se ve baja o se desinfla pinchada"),
    (r"\brin\b.{0,25}(torcid|chuec|dobl)\w*|llanta.{0,25}(torcid|chuec|deform)\w*|rin (torcido|chueco|doblado)", "rin torcido llanta deformada desbalanceada"),
    (r"(policias? acostados?|resaltos?|reductores?|huecos?|baches?|tumbones?)", "al pasar huecos o policias acostados suspension"),
    (r"telescopios?|barras? (delanteras?|de adelante)|botella", "barras de la suspension delantera"),
    (r"monoshock|mono\b|amortiguador(es)?|shock", "amortiguador suspension"),
    (r"tijera|basculante", "suspension trasera rueda trasera"),
    # Frenos
    (r"no frena|frena (muy |bien |re )?(poco|poquito|mal|nada)|no (agarra|coge) el freno|freno (malo|flojo|largo)|cuesta frenar", "frena mal firme pero frena poco"),
    (r"esponj\w*|se hunde|(manigueta|palanca|pedal) (de \w+ )?(esta |anda |queda )?(blanda|blando)|manigueta (blanda|floja|larga|se va al fondo|llega al manubrio)|(manigueta|pedal).{0,20}\b(llega|se va|toca|pega)\w* (hasta |al |el |con |la )*(fondo|manubrio|puno|timon|cacho|piso)|pedal (blando|se va al fondo|se hunde)", "la manigueta o el pedal se hunde esponjoso aire frenos"),
    (r"(freno|rueda) (pegado|pegada|amarrado|amarrada|se queda pegado|se queda frenado)|se queda frenad\w*|se calienta la rueda|rueda caliente", "se queda frenado o la rueda se calienta freno pegado"),
    (r"pastas?|zapatas?|pastilla(s)?|bandas? (de freno|del freno)", "pastillas bandas freno"),
    (r"pulsa|pulsea|late (el freno|la manigueta)|disco (torcido|chueco)", "al frenar pulsa la manigueta o el pedal disco torcido"),
    (r"liga de frenos|liquido de (freno|frenos)", "liquido de frenos"),
    # Humo, olores, fugas
    (r"humo (blanco|blanquito)|humo como vapor|vapor", "humo blanco y espeso por el escape"),
    (r"humo (azul|azulito|gris|grisoso)|quema aceite|(come|chupa|traga|gasta|consume)\w* (mucho |harto |muy |el |de )*aceite", "humo azul o gris por el escape quema aceite"),
    (r"humo negro|hollin|bota negro|tizna", "humo negro por el escape mezcla rica"),
    (r"(echa|bota|saca|tira|sale) humo|humea", "sale humo"),
    (r"olor a quemado|huele a quemado|huele a cable|olor a cable|huele a plastico", "a cable o plastico quemado"),
    (r"(bota|chorrea|gotea|suelta|pierde|sale) aceite|mancha de aceite|charco de aceite|aceite en el piso", "fuga o goteo aceite debajo del motor"),
    (r"(huele|olor) a gasolina|(bota|gotea|chorrea|pierde) gasolina|gasolina en el piso", "gasolina huele fuerte fuga de gasolina"),
    (r"(bota|gotea|pierde) (agua|refrigerante|coolant)|baja el (agua|refrigerante)|refrigerante (verde|rosado|azul)", "refrigerante fuga se recalienta"),
    (r"se (recalienta|calienta (mucho|demasiado|harto))|recalent\w*|hierve|se pone (muy )?caliente", "se recalienta"),
    (r"retenedor(es)? (de las barras|de la suspension)|barras (botan|bota|sudan|mojadas|con aceite)", "aceite en las barras de la suspension delantera retenedores"),
    # Transmisión
    (r"clutch|cloche|embrague", "clutch"),
    (r"patina|resbala|se (desliza|escurre)", "el clutch patina sube de vueltas y no avanza"),
    (r"(cambios?|marchas?) (duros?|no entran|cuesta|tranca|se traba|suenan)|cuesta (meter|pasar) (los )?(cambios?|marchas?)|totea al cambiar|truena al meter", "cuesta meter los cambios o suenan al entrar"),
    (r"(primera|segunda|tercera|cuarta|quinta|sexta|cambio|marcha)s? se (sale|salta|zafa|bota)\w*|(se sale|se salta|salta|se zafa|se bota) (el |la )?(cambio|marcha|cambios)|se (sale|salta|zafa) de (cambio|marcha)", "los cambios se salen solos"),
    (r"neutr[oa]|no encuentra (el )?neutro|no (entra|coge) (el )?neutro", "no encuentra el neutro"),
    (r"(se quiere ir|se va sola|camina sola|avanza sola|se arrastra) (con el clutch|apretando el clutch|en neutro|quieta|en minimo)?", "se quiere ir con el clutch apretado en minimo la rueda trasera gira"),
    (r"cadena (floja|suelta|seca|suena|se sale|brinca|estirada)|kit de arrastre|pinon|pi[nñ]on|corona|catalina|sprocket", "cadena floja seca kit de arrastre"),
    (r"correa|banda de la (moto|transmision)|rodillos|variador|polea", "correa transmision cvt"),
    (r"(lado|parte) izquierd\w*", "lado izquierdo donde va la correa"),
    # Eléctrico
    (r"(luces?|farola|bombillos?) (bajitas?|bajas?|titilan|parpade\w*|tiemblan|suben y bajan|debiles)|titila\w*|parpade\w*", "las luces bajan o parpadean con las revoluciones no carga"),
    (r"(no prende|no sirve|no funciona|fundid\w*|quemad\w*) (la |el )?(farola|luz|stop|direccional|bombillo|exploradoras?|pidevias?)|(farola|stop|direccional|bombillo|pidevias?) (no prende|fundid\w*|quemad\w*|no sirve|no funciona|no enciende)", "una luz no prende farola stop o direccional bombillo"),
    (r"(bateria|pila) (se descarga|se baja|descargada|muerta|no aguanta|no dura|se (le )?acaba)|amanece (sin(?! aire)|descargada)|se descarga (la bateria|sola)|no carga", "la bateria se descarga sola no carga"),
    (r"(pito|bocina|tablero|velocimetro|tacometro|odometro|pantalla|indicador(es)?|mandos?|suiche|switch|interruptor) (no )?(suena|sirve|funciona|prende|marca|se apaga)|no (pita|marca)", "el tablero el pito o un mando no funciona fusible"),
    (r"corto|chisp\w* (los|un|del) cables?|cable(s)? (quemad\w*|derretid\w*|pelad\w*)", "cortocircuito cable quemado"),
    (r"fusible", "fusible"),
    (r"\b(velocimetro|tacometro|odometro|tablero|pito|bocina|pantalla)\b.{0,30}(dej\w* de|no) (funcionar|funciona|marcar|marca|servir|sirve|sonar|suena|prender|prende)",
     "el tablero el pito o un mando no funciona fusible"),
    (r"\b(freno|frenos|frenar|frenada)\b.{0,30}(casi |nada que )?no (para|frena|agarra|coge|detiene)|cuesta (parar|detener)",
     "frena mal firme pero frena poco"),
    (r"no (suena|sirve|funciona|pita|prende|marca) (el |la )?(pito|bocina|tablero|velocimetro|tacometro|pantalla|mandos?|suiche)",
     "el tablero el pito o un mando no funciona fusible"),
    # Banco 2 (7-dic)
    (r"(huele|olor|huelen?) (a )?dulce|dulzon", "refrigerante verde azul o rosado huele dulce humo blanco y espeso empaque de culata"),
    (r"(bot\w*|gote\w*|chorre\w*|pierd\w*|sale\w*|se va\w*) (el |la |de |un )?(refrigerante|liquido refrigerante|agua verde|agua rosada)", "fuga o goteo de refrigerante manguera radiador"),
    (r"(boton|arranque|encendido|suiche|darle|doy|di\b|pulso|aprieto)\w*.{0,40}\b(tac|tic|clic|click|chasquido|trac)\b|\b(tac ?){3,}", "no prende no hace nada o solo suena un clic muy debiles bateria descargada"),
    (r"(burro|motor de arranque|arranque)\b.{0,15}no (gira|da vueltas|mueve)|(se apagan?|se van) las luces.{0,20}(clic|arranque|burro)|(clic|arranque|burro).{0,30}(se apagan?|se van) las luces",
     "no prende no hace nada o solo suena un clic muy debiles bateria descargada"),
    (r"no (le )?(entran|entra|pasan|pasa|engranan) (los |las |el |la )?(cambios?|marchas?)|(cambios?|marchas?) (no )?(entran|raspan|crujen)", "cuesta meter los cambios o suenan al entrar clutch"),
    (r"(manubrio|timon|cacho|direccion|barras?|adelante).{0,40}(golpe\w*|tun ?tun|toc ?toc|clac|clonc|cloc)|(golpe\w*|tun ?tun|toc ?toc|clac|clonc).{0,30}(manubrio|timon|cacho|direccion)",
     "vibra en el manubrio sobre todo al frenar o en curvas balineras de la direccion o barras"),
    (r"(zumb\w*|zumbido|silb\w*|ronronea|ronca|suena).{0,30}(rueda|llanta)\b.{0,40}(rod|velocidad|rapido|andando|voy)|(rueda|llanta)\b.{0,30}(zumb\w*|zumbido|ronronea|ronca)",
     "ruido extrano de las ruedas al rodar balineras de la rueda gastadas"),
    (r"(tirone\w*|jalone\w*|brinc\w*|patea|cabece\w*|sacude).{0,25}(al|cuando|para) (arrancar|salir|arranque|empezar|iniciar)|(al|cuando) (arrancar|salir|arranque|empezar).{0,25}(tirone\w*|jalone\w*|brinc\w*|patea|sacude)|(huele|olor).{0,12}quemad\w*.{0,30}(arranc|salir|embrague|correa|variador)",
     "tiembla o vibra al arrancar desde quieta clutch centrifugo o campana gastados"),
]
_JERGA = [(re.compile(p), extra) for p, extra in JERGA]

STOP = set("""a al algo algun alguna ante antes aun asi bien cada como con cosa cuando de del desde donde dos el ella ellos en
entre era es esa ese eso esta estaba este esto estoy fue ha hace hay he la las le les lo los mas me mi mia mis moto
mucho muy nada ni no nos o otra otro para pero poco por porque que se ser si sin sobre solo su sus tambien tan te tengo
tiene todo tu un una uno unos y ya yo cuesta toca harto pues parce siempre veces quiere quiero queria""".split())
STOP.discard("no")  # «no prende», «no frena»: se conserva
_SUFIJOS = ("iendo", "ando", "ados", "adas", "idos", "idas", "ado", "ada", "ido", "ida", "ar", "er", "ir", "as", "os",
            "es", "a", "o", "e", "s")


def plano(texto):
    return unicodedata.normalize("NFKD", texto or "").encode("ascii", "ignore").decode().lower()


def raiz(palabra):
    for suf in _SUFIJOS:
        if palabra.endswith(suf) and len(palabra) - len(suf) >= 4:
            return palabra[:-len(suf)]
    return palabra


# Raíces que significan lo mismo para el árbol: cuentan como una sola (en la consulta y en las hojas)
SINONIMOS = {"arranc": "prend", "encend": "prend", "enciend": "prend", "prendid": "prend", "fria": "frio",
             "muer": "apag", "chillid": "chill"}


def fichas(texto):
    """Raíces de las palabras con contenido (los sinónimos van a una sola raíz)."""
    salida = []
    for p in re.findall(r"[a-z]+", plano(texto)):
        if p not in STOP and len(p) > 1:
            r = raiz(p)
            salida.append(SINONIMOS.get(r, r))
    return salida


def _coloquial(t):
    """Formas coloquiales a la forma base: «se me apaga» → «se apaga», «negrito» → «negro», «bajitas» → «bajas»."""
    t = re.sub(r"\b(se|no) (me|le|nos|les) ", r"\1 ", t)
    return re.sub(r"\b([a-z]{3,})it([oa]s?)\b", r"\1\2", t)


# Errores de ortografía frecuentes que no alcanza a cubrir la comparación difusa
ERRORES = {"preende": "prende", "prensde": "prende", "aoga": "ahoga", "ahoga": "ahoga", "exoto": "exosto", "exausto": "exosto",
           "exhausto": "exosto", "esosto": "exosto", "cloch": "clutch", "klutch": "clutch", "clotch": "clutch", "freo": "freno",
           "fren": "freno", "bateia": "bateria", "baterja": "bateria", "vateria": "bateria", "vibre": "vibra", "bibra": "vibra",
           "tembla": "tiembla", "temblor": "tiembla", "aselero": "acelero", "asel": "acel", "gazolina": "gasolina",
           "gasolna": "gasolina", "acite": "aceite", "aseite": "aceite", "aseyte": "aceite", "bujia": "bujia", "buji": "bujia",
           "carburadro": "carburador", "karburador": "carburador", "cadean": "cadena", "cadenas": "cadena", "lanta": "llanta",
           "yanta": "llanta", "chanta": "llanta", "suspencion": "suspension", "suspension": "suspension", "ruido": "ruido",
           "recalienta": "recalienta", "recalentando": "recalienta", "calienta": "calienta", "kalienta": "calienta"}


@lru_cache(maxsize=1)
def _vocabulario():
    palabras = set()
    for t in ("cadena", "cvt"):
        for r in ("", "aire", "liquido"):
            for h in hojas(t, r):
                palabras.update(w for w in re.findall(r"[a-z]+", plano(h["texto"])) if len(w) >= 5)
    for patron, extra in JERGA:
        palabras.update(w for w in re.findall(r"[a-z]+", plano(extra)) if len(w) >= 5)
    return palabras


def corregir_ortografia(texto):
    """Texto plano con las palabras mal escritas llevadas a la palabra que probablemente quiso: lista ERRORES y, para
    palabras de 6+ letras que no están en el vocabulario del árbol, la más parecida (misma inicial, parecido ≥ 0,86)."""
    vocab = _vocabulario()

    def arreglar(m):
        w = m.group(0)
        if w in ERRORES:
            return ERRORES[w]
        if len(w) < 6 or w in vocab or raiz(w) in {raiz(v) for v in vocab if v[0] == w[0]}:
            return w
        cerca = difflib.get_close_matches(w, [v for v in vocab if v[0] == w[0]], n=1, cutoff=0.86)
        return cerca[0] if cerca else w
    return re.sub(r"[a-z]+", arreglar, texto)


def expandir(texto):
    """Texto plano (en su forma base) + las expansiones de jerga que dispara, buscadas en las dos formas."""
    original = corregir_ortografia(plano(texto))
    t = _coloquial(original)
    extra = [e for patron, e in _JERGA if patron.search(t) or patron.search(original)]
    return " ".join([t] + list(dict.fromkeys(extra)))


def limpiar(texto):
    """Texto plano para guardar y enviar: sin etiquetas, espacios compactados, con tope."""
    texto = re.sub(r"<[^>]*>", " ", texto or "")
    return " ".join(texto.split())[:MAX_TEXTO]


# ---------------- Hojas del árbol ----------------

def _recorrer(sintoma, contexto, base, salida):
    clave = dx.resultado(sintoma, contexto)
    if clave:
        salida.append((dict(base), clave))
        return
    faltante = next((p for p in dx.preguntas_visibles(sintoma, contexto)
                     if contexto.get(p["clave"]) not in {v for v, _ in p["opciones"]}), None)
    if not faltante:
        return  # sin regla que se cumpla: callejón
    for valor, _ in faltante["opciones"]:
        _recorrer(sintoma, {**contexto, faltante["clave"]: valor}, {**base, faltante["clave"]: valor}, salida)


@lru_cache(maxsize=8)
def hojas(t, r=""):
    """Hojas del árbol para una transmisión y refrigeración: [{id, sintoma, respuestas, clave, dicho, explica, texto}].

    «dicho» es lo que el motero diría (síntoma, respuestas elegidas y causa) y pesa más en la búsqueda; «explica» es la
    explicación, qué revisar, el sistema y las preguntas del camino. «texto» (los dos) es lo que indexa e5."""
    salida = []
    for s, datos in dx.sintomas_para(t):
        caminos = []
        _recorrer(s, {"t": t, "r": r}, {}, caminos)
        for respuestas, clave in caminos:
            contexto = {**respuestas, "t": t, "r": r}
            visibles = [p for p in dx.preguntas_visibles(s, contexto) if p["clave"] in respuestas]
            textos = [p_opc for p in visibles for v, p_opc in p["opciones"] if contexto.get(p["clave"]) == v]
            res = dx.RESULTADOS[clave]
            dicho = " ".join([datos["nombre"]] + textos + [res["causa"]])
            explica = " ".join([res["explicacion"], res.get("revisa", ""), res["sistema"], res.get("subgrupo", "")]
                               + [p["texto"] for p in visibles])
            ident = s + "?" + "&".join(f"{k}={v}" for k, v in sorted(respuestas.items()))
            salida.append({"id": ident, "sintoma": s, "respuestas": respuestas, "clave": clave, "dicho": dicho,
                           "explica": explica, "texto": dicho + ". " + explica, "pasos": [datos["nombre"]] + textos})
    return tuple(salida)


def todas_las_hojas():
    """Todas las hojas distintas (para el índice semántico): id → texto. El id ya distingue el camino."""
    vistas = {}
    for t in ("cadena", "cvt"):
        for r in ("", "aire", "liquido"):
            for h in hojas(t, r):
                vistas.setdefault(h["id"], h["texto"])
    return vistas


# ---------------- Capa léxica (BM25) ----------------

PESO_EXPLICA = 0.35  # coincidir con el síntoma y las respuestas pesa ~3 veces más que con la explicación


@lru_cache(maxsize=16)
def _bm25(t, r, campo):
    docs = [Counter(fichas(h[campo])) for h in hojas(t, r)]
    n = len(docs)
    df = Counter(f for d in docs for f in d)
    idf = {f: math.log(1 + (n - c + 0.5) / (c + 0.5)) for f, c in df.items()}
    largo = [sum(d.values()) for d in docs]
    promedio = sum(largo) / max(n, 1)
    return docs, idf, largo, promedio


def _bm25_campo(consulta, t, r, campo):
    docs, idf, largo, promedio = _bm25(t, r, campo)
    k1, b = 1.2, 0.6
    salida = []
    for d, ld in zip(docs, largo):
        s = 0.0
        for f, qf in consulta.items():
            tf = d.get(f)
            if tf:
                s += idf[f] * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * ld / promedio)) * min(qf, 2)
        salida.append(s)
    return salida


# Si el motero dice una y la hoja dice la otra (y no la primera), esa hoja no se parece: «caliente» ≠ «en frío»
OPUESTOS = [("calient", "frio")]


@lru_cache(maxsize=16)
def _fichas_dicho(t, r):
    return [set(fichas(h["dicho"])) for h in hojas(t, r)]


def puntajes_lexicos(texto, t, r):
    """(total, solo síntoma) por hoja: BM25 sobre «dicho» + PESO_EXPLICA × BM25 sobre «explica»."""
    consulta = Counter(fichas(expandir(texto)))
    dicho = _bm25_campo(consulta, t, r, "dicho")
    explica = _bm25_campo(consulta, t, r, "explica")
    total = [d + PESO_EXPLICA * e for d, e in zip(dicho, explica)]
    for a, b in OPUESTOS + [(b, a) for a, b in OPUESTOS]:
        if a in consulta and b not in consulta:
            for i, f in enumerate(_fichas_dicho(t, r)):
                if b in f and a not in f:
                    total[i] = dicho[i] = 0.0
    return total, dicho


def puntaje_lexico(texto, t, r):
    return puntajes_lexicos(texto, t, r)[0]


# ---------------- Capa semántica (opcional) ----------------

def _dir_modelo():
    return Path(getattr(settings, "DIAGNOSTICO_MODELO_DIR", Path(settings.BASE_DIR) / "privado" / "modelos" / "multilingual-e5-small"))


def huella_hojas():
    """Cambia si cambia el árbol: el índice guardado con otra huella ya no sirve."""
    return hashlib.sha256(json.dumps(todas_las_hojas(), sort_keys=True).encode()).hexdigest()[:16]


class Codificador:
    """multilingual-e5-small en ONNX: prefijos «query: » / «passage: », promedio de tokens y norma 1."""
    def __init__(self, carpeta):
        import numpy as np
        import onnxruntime as ort
        from tokenizers import Tokenizer
        modelo = next((carpeta / n for n in ("onnx/model_quantized.onnx", "model_quantized.onnx", "onnx/model.onnx", "model.onnx")
                       if (carpeta / n).exists()), None)
        if modelo is None:
            raise FileNotFoundError(f"sin modelo ONNX en {carpeta}")
        self.np = np
        self.tok = Tokenizer.from_file(str(carpeta / "tokenizer.json"))
        self.tok.enable_truncation(max_length=128)
        self.tok.enable_padding()
        opciones = ort.SessionOptions()
        # El servidor es el PC del usuario: pocos hilos para no acaparar la CPU
        opciones.intra_op_num_threads = int(getattr(settings, "DIAGNOSTICO_HILOS", 2))
        opciones.inter_op_num_threads = 1
        self.sesion = ort.InferenceSession(str(modelo), opciones, providers=["CPUExecutionProvider"])
        self.entradas = {i.name for i in self.sesion.get_inputs()}

    def __call__(self, textos, prefijo="query: "):
        np = self.np
        lotes = self.tok.encode_batch([prefijo + t for t in textos])
        ids = np.array([e.ids for e in lotes], dtype=np.int64)
        mascara = np.array([e.attention_mask for e in lotes], dtype=np.int64)
        datos = {"input_ids": ids, "attention_mask": mascara}
        if "token_type_ids" in self.entradas:
            datos["token_type_ids"] = np.zeros_like(ids)
        salida = self.sesion.run(None, datos)[0]
        m = mascara[..., None].astype(np.float32)
        v = (salida * m).sum(1) / np.clip(m.sum(1), 1e-9, None)
        return v / np.linalg.norm(v, axis=1, keepdims=True)


_semantica = {"cargada": False, "codificador": None, "ids": None, "vectores": None}
_candado = threading.Lock()


def ruta_indice():
    return _dir_modelo() / "indice_diagnostico.npz"


def _cargar_semantica():
    """(codificador, {id: fila}, matriz) o None. Se intenta una vez por proceso."""
    if _semantica["cargada"]:
        return _semantica["codificador"] and _semantica
    with _candado:
        if not _semantica["cargada"]:
            try:
                if not ruta_indice().exists():  # antes de importar numpy (~0,3 s)
                    raise FileNotFoundError
                import numpy as np
                datos = np.load(ruta_indice(), allow_pickle=False)
                if str(datos["huella"]) != huella_hojas():
                    log.warning("diagnóstico libre: índice semántico desactualizado; correr manage.py indexar_diagnostico")
                    raise FileNotFoundError
                _semantica.update(codificador=Codificador(_dir_modelo()), vectores=datos["vectores"],
                                  ids={i: n for n, i in enumerate(datos["ids"].tolist())})
            except Exception as e:  # sin modelo, sin librerías o sin índice: queda la capa léxica
                if not isinstance(e, FileNotFoundError):
                    log.info("diagnóstico libre sin capa semántica: %s", e)
                _semantica["codificador"] = None
            _semantica["cargada"] = True
    return _semantica["codificador"] and _semantica


def semantica_disponible():
    return bool(_cargar_semantica())


def puntaje_semantico(texto, lista):
    sem = _cargar_semantica()
    if not sem:
        return None
    return _sims(sem["codificador"]([plano(texto)])[0], lista)


_indice = {"cargado": False, "datos": None}


def _cargar_indice_solo():
    """Solo el índice (sin el modelo): basta para comparar un vector que llegó del navegador."""
    if _semantica.get("codificador"):
        return _semantica
    if not _indice["cargado"]:
        with _candado:
            try:
                import numpy as np
                if not ruta_indice().exists():
                    raise FileNotFoundError
                datos = np.load(ruta_indice(), allow_pickle=False)
                if str(datos["huella"]) != huella_hojas():
                    raise FileNotFoundError
                _indice["datos"] = {"vectores": datos["vectores"], "ids": {i: n for n, i in enumerate(datos["ids"].tolist())}}
            except Exception:
                _indice["datos"] = None
            _indice["cargado"] = True
    return _indice["datos"]


# ---------------- Búsqueda ----------------

def _normalizar(valores):
    alto = max(valores) if valores else 0
    return [v / alto if alto > 0 else 0.0 for v in valores]


def vector_de_navegador(b64):
    """Vector de la consulta calculado en el navegador (Transformers.js, mismo modelo): int8 en base64url → float
    normalizado, o None si no es válido o no hay índice con el que compararlo."""
    sem = _cargar_indice_solo()
    if not (b64 and sem):
        return None
    import base64
    import numpy as np
    try:
        crudo = base64.urlsafe_b64decode(b64 + "=" * (-len(b64) % 4))
    except (ValueError, TypeError):
        return None
    if len(crudo) != sem["vectores"].shape[1]:
        return None
    v = np.frombuffer(crudo, dtype=np.int8).astype(np.float32)
    norma = float(np.linalg.norm(v))
    return v / norma if norma > 0 else None


def _sims(vector, lista):
    sem = _cargar_indice_solo()
    filas = [sem["ids"].get(h["id"]) for h in lista]
    sims = sem["vectores"] @ vector
    return [float(sims[f]) if f is not None else 0.0 for f in filas]


def buscar_con_camino(texto, t, r="", n=MAX_CANDIDATOS, semantico=True, vector=None):
    """(candidatos, camino). camino: «navegador» (vector calculado en el navegador), «servidor_semantico» (modelo
    del servidor) o «servidor_lexico» (jerga + BM25). Con semantico=False (interruptor apagado) siempre léxico.
    El orden y el umbral son los mismos en los tres caminos: el navegador solo calcula el vector de la consulta."""
    if t not in ("cadena", "cvt") or len(re.findall(r"[a-zA-Záéíóúñ]+", texto or "")) < MIN_PALABRAS:
        return [], "servidor_lexico"
    lista = hojas(t, r or "")
    lex, dicho = puntajes_lexicos(texto, t, r or "")
    sem, camino = None, "servidor_lexico"
    if semantico and vector is not None:
        sem, camino = _sims(vector, lista), "navegador"
    elif semantico:
        sem = puntaje_semantico(texto, lista)
        camino = "servidor_semantico" if sem else camino
    return _elegir(lista, lex, dicho, sem, n), camino


def buscar(texto, t, r="", n=MAX_CANDIDATOS, semantico=True):
    """Las n causas más probables (una por resultado) para el texto: [{clave, res, sintoma, respuestas, pasos, puntaje}].
    Lista vacía si el texto es muy corto o no se parece a nada del árbol."""
    return buscar_con_camino(texto, t, r, n, semantico)[0]


# Umbrales (medidos con diagnostico_libre_casos.py; ver informes_noche/buscador-falla-v2.md)
MIN_SEMANTICO = 0.89   # sin palabras del síntoma en común, solo entra con coseno de e5 muy alto (saludos ~0,82; fallas 0,84-0,88)
SEM_BAJO, SEM_ALTO = 0.80, 0.88  # el coseno de e5 vive en ~0,75-0,90: se lleva a 0-1 con esta escala fija
PESO_SEMANTICO = 0.35
CORTE_RELATIVO = 0.75  # un candidato entra si tiene al menos esta fracción del mejor puntaje léxico…
MIN_DICHO = 0.5        # …y se parece al síntoma (fracción del mejor puntaje sobre «dicho») o e5 lo respalda fuerte


def _escala_sem(c):
    return min(1.0, max(0.0, (c - SEM_BAJO) / (SEM_ALTO - SEM_BAJO)))


def _elegir(lista, lex, dicho, sem, n):
    """Quién entra lo deciden las palabras (umbral sobre el puntaje léxico y sobre el síntoma); e5 solo reordena a los
    que entraron. Sin ninguna palabra del síntoma en común, e5 decide solo si el coseno es muy alto."""
    alto_lex, alto_dicho = max(lex, default=0), max(dicho, default=0)
    if alto_dicho > 0:
        entran = [i for i in range(len(lista))
                  if lex[i] >= alto_lex * CORTE_RELATIVO and dicho[i] >= alto_dicho * MIN_DICHO]
    elif sem and max(sem) >= MIN_SEMANTICO:
        entran = [i for i in range(len(lista)) if sem[i] >= MIN_SEMANTICO]
    else:
        return []  # nada coincide con un síntoma o una respuesta: mejor ninguna que una causa al azar
    final = _normalizar(lex)
    if sem:
        final = [(1 - PESO_SEMANTICO) * l + PESO_SEMANTICO * _escala_sem(s) for l, s in zip(final, sem)]
    elegidos, vistos = [], set()
    for i in sorted(entran, key=lambda i: -final[i]):
        h = lista[i]
        if h["clave"] in vistos:
            continue
        vistos.add(h["clave"])
        elegidos.append({"clave": h["clave"], "res": dx.RESULTADOS[h["clave"]], "sintoma": h["sintoma"],
                         "respuestas": h["respuestas"], "pasos": h["pasos"], "puntaje": round(final[i], 3)})
        if len(elegidos) >= n:
            break
    return elegidos


def candidatos_por_claves(claves, t, r=""):
    """Candidatos (primera hoja de cada causa) solo para claves que existan en el árbol de esa moto."""
    if t not in ("cadena", "cvt"):
        return []
    primera = {}
    for h in hojas(t, r or ""):
        primera.setdefault(h["clave"], h)
    salida = []
    for clave in dict.fromkeys(claves):
        h = primera.get(clave)
        if h:
            salida.append({"clave": clave, "res": dx.RESULTADOS[clave], "sintoma": h["sintoma"],
                           "respuestas": h["respuestas"], "pasos": h["pasos"], "puntaje": 0})
    return salida


SISTEMAS_SEGURIDAD = {"Frenos", "Ruedas", "Suspensión"}


def es_de_seguridad(res):
    """Frenos, ruedas y dirección/suspensión, o cualquier «No la ruedes»: siempre termina en «llévala a un taller»."""
    return res["sistema"] in SISTEMAS_SEGURIDAD or res["urgencia"] == "parar"
