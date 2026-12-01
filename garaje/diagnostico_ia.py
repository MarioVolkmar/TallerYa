"""Fase 2 de «Describe la falla»: un modelo local (Ollama + Qwen 2.5 de 1,5B o 3B) elige y explica entre los candidatos
que ya encontró la fase 1. No puede salirse del árbol:

- La salida va restringida por gramática (JSON Schema de Ollama): `elegido` es un enum con los identificadores de los
  candidatos y nada más; se vuelve a validar al recibirla.
- La explicación se recorta a ~150 palabras y no se muestra como diagnóstico: va con su aviso.
- Si el candidato es de seguridad (frenos, ruedas, dirección o «No la ruedes»), siempre termina en «llévala a un taller».
- Una consulta a la vez (las demás esperan en cola), tope por usuario y por día, caché por texto y candidatos, y si en
  ~8 s no hay respuesta (cola + modelo) se devuelve None: la página se queda con la fase 1.
- Solo usuarios registrados, con el interruptor `diagnostico_ia_activo` de la consola (apagado por defecto).

Hay un segundo motor, «nube» (API de Ollama Cloud, compatible con OpenAI), con su propio interruptor
`diagnostico_nube_activo` y las mismas reglas. Necesita `OLLAMA_API_KEY` en el .env; si está prendido y hay llave va
antes que el local; sin llave no cuenta. Si la API falla queda la fase 1 sola. La nube no admite salida con esquema:
el JSON se valida aquí. Al proveedor solo va el texto de la falla (sin correos, teléfonos ni placas) y las fichas.
"""
import hashlib
import json
import logging
import re
import threading
import time

from django.conf import settings
from django.core.cache import cache
from django.utils import timezone

from . import diagnostico_libre as libre

log = logging.getLogger(__name__)

MAX_PALABRAS = 150
CIERRE_SEGURIDAD = "Por seguridad, no lo dejes así: llévala a un taller para que la revisen antes de seguir rodando."
CACHE_SEGUNDOS = 7 * 24 * 3600

# una consulta a la vez por motor y por proceso (waitress: un proceso, varios hilos)
_turnos = {"local": threading.BoundedSemaphore(1), "nube": threading.BoundedSemaphore(1)}


def _ajuste(nombre, defecto):
    return getattr(settings, nombre, defecto)


def activo():
    """¿Hay algún interruptor de IA prendido? (con él prendido existe el cuadro, aunque no haya motor que explique)."""
    from consola.ajustes import ajuste
    return bool(ajuste("diagnostico_ia_activo") or ajuste("diagnostico_nube_activo"))


def motor():
    """«nube», «local» o None: quién explica ahora."""
    from consola.ajustes import ajuste
    if ajuste("diagnostico_nube_activo") and _ajuste("OLLAMA_API_KEY", ""):
        return "nube"
    return "local" if ajuste("diagnostico_ia_activo") else None


def disponible(usuario):
    return bool(usuario and usuario.is_authenticated) and motor() is not None


def _clave_tope(usuario, cual):
    quien = usuario.pk if usuario else "todos"
    return f"diag_ia:tope:{cual}:{quien}:{timezone.localdate().isoformat()}"


def usos_restantes(usuario, cual="local"):
    """Lo que le queda hoy a la persona; en la nube también cuenta un tope del sitio entero (cuida los créditos)."""
    prefijo = "DIAGNOSTICO_NUBE" if cual == "nube" else "DIAGNOSTICO_IA"
    queda = _ajuste(prefijo + "_TOPE_DIA", 10) - (cache.get(_clave_tope(usuario, cual)) or 0)
    if cual == "nube":
        queda = min(queda, _ajuste("DIAGNOSTICO_NUBE_TOPE_SITIO", 200) - (cache.get(_clave_tope(None, cual)) or 0))
    return max(0, queda)


def _contar_uso(usuario, cual):
    _sumar(_clave_tope(usuario, cual))
    if cual == "nube":
        _sumar(_clave_tope(None, cual))


def _sumar(clave):
    if cache.add(clave, 1, 26 * 3600):
        return
    try:
        cache.incr(clave)
    except ValueError:
        cache.set(clave, 1, 26 * 3600)


def esquema(ids):
    """JSON Schema que Ollama convierte en gramática: solo puede salir uno de `ids`."""
    return {"type": "object", "properties": {
        "elegido": {"type": "string", "enum": list(ids)},
        "explicacion": {"type": "string", "maxLength": 1100},
    }, "required": ["elegido", "explicacion"]}


def prompt(texto, candidatos):
    fichas = []
    for c in candidatos:
        r = c["res"]
        fichas.append(f'- id "{c["clave"]}": {r["causa"]}. Sistema: {r["sistema"]}. Síntoma: {" › ".join(c["pasos"])}. '
                      f'{r["explicacion"]}' + (f' Revisa: {r["revisa"]}' if r.get("revisa") else ""))
    return ("Eres el asistente de diagnóstico de TallerYa (talleres de motos en Medellín). Un motociclista describió la falla "
            "con sus palabras. Elige, SOLO entre las fichas de abajo, la que mejor explica lo que cuenta, y explícale en "
            f"español sencillo de Colombia, en máximo {MAX_PALABRAS - 30} palabras y tuteándolo, por qué se parece. "
            "Usa únicamente la información de las fichas: no inventes piezas, precios, procedimientos ni otras causas. "
            "No digas que es seguro: es una orientación.\n\n"
            f"Descripción del motociclista: «{texto}»\n\nFichas:\n" + "\n".join(fichas) +
            '\n\nResponde solo el JSON con "elegido" (el id) y "explicacion".')


def recortar(texto, maximo=MAX_PALABRAS):
    palabras = " ".join((texto or "").split()).split(" ")
    if len(palabras) <= maximo:
        return " ".join(palabras).strip()
    corto = " ".join(palabras[:maximo])
    fin = max(corto.rfind(". "), corto.rfind("? "), corto.rfind("! "))
    return (corto[:fin + 1] if fin > len(corto) // 2 else corto.rstrip(",;:") + "…").strip()


def _limpiar_salida(texto):
    return re.sub(r"[<>*#`_]", "", texto or "")


def validar(datos, candidatos):
    """{clave, explicacion, seguridad} solo si `elegido` es uno de los candidatos; si no, None."""
    if not isinstance(datos, dict):
        return None
    por_clave = {c["clave"]: c for c in candidatos}
    c = por_clave.get(datos.get("elegido"))
    explicacion = recortar(_limpiar_salida(str(datos.get("explicacion", ""))))
    if not c or not explicacion:
        return None
    seguridad = libre.es_de_seguridad(c["res"])
    if seguridad:
        # el cierre no cuenta en el tope: se garantiza que esté, diga lo que diga el modelo
        explicacion = recortar(explicacion, MAX_PALABRAS - len(CIERRE_SEGURIDAD.split())) + " " + CIERRE_SEGURIDAD
    return {"clave": c["clave"], "causa": c["res"]["causa"], "explicacion": explicacion, "seguridad": seguridad}


def _llamar_ollama(texto, candidatos, segundos):
    import requests
    url = _ajuste("OLLAMA_URL", "http://127.0.0.1:11434").rstrip("/") + "/api/chat"
    cuerpo = {
        "model": _ajuste("DIAGNOSTICO_IA_MODELO", "qwen2.5:1.5b-instruct"),
        "messages": [{"role": "user", "content": prompt(texto, candidatos)}],
        "format": esquema([c["clave"] for c in candidatos]),
        "stream": False,
        "keep_alive": _ajuste("DIAGNOSTICO_IA_KEEP_ALIVE", "15m"),
        "options": {"temperature": 0.2, "num_predict": 320, "num_ctx": 2048,
                    "num_thread": _ajuste("DIAGNOSTICO_IA_HILOS", 4)},
    }
    r = requests.post(url, json=cuerpo, timeout=(1.5, segundos))
    r.raise_for_status()
    return json.loads(r.json()["message"]["content"])


def sin_datos_personales(texto):
    """Quita correos, números largos (teléfono, cédula) y placas de moto antes de mandar el texto fuera."""
    texto = re.sub(r"\S+@\S+\.\w+", "[dato]", texto or "")
    texto = re.sub(r"\+?\d(?:[ .-]?\d){6,}", "[dato]", texto)
    return re.sub(r"\b[A-Za-z]{3}[ -]?\d{2}[A-Za-z]\b", "[dato]", texto)


def _leer_json(contenido):
    """El primer objeto JSON de la respuesta (sin esquema, el modelo puede envolverlo en ``` o en una frase)."""
    inicio, fin = contenido.find("{"), contenido.rfind("}")
    return json.loads(contenido[inicio:fin + 1])


def _llamar_nube(texto, candidatos, segundos):
    import requests
    cuerpo = {
        "model": _ajuste("DIAGNOSTICO_NUBE_MODELO", "gemma4:31b"),
        "messages": [{"role": "user", "content": prompt(sin_datos_personales(texto), candidatos)}],
        "response_format": {"type": "json_object"},
        "temperature": 0.2,
        "max_tokens": 450,
        "stream": False,
    }
    esfuerzo = _ajuste("DIAGNOSTICO_NUBE_ESFUERZO", "none")  # sin razonamiento: más rápido y barato
    if esfuerzo:
        cuerpo["reasoning_effort"] = esfuerzo
    r = requests.post(_ajuste("DIAGNOSTICO_NUBE_URL", "https://ollama.com/v1/chat/completions"), json=cuerpo,
                      headers={"Authorization": "Bearer " + _ajuste("OLLAMA_API_KEY", "")},
                      timeout=(min(3.0, segundos), segundos), allow_redirects=False)
    r.raise_for_status()
    return _leer_json(r.json()["choices"][0]["message"]["content"])


def explicar(texto, candidatos, usuario, llamar=None):
    """Explicación validada o None (apagado, sin turno a tiempo, tope del día, modelo caído o respuesta inválida).
    `llamar(texto, candidatos, segundos)` permite probar sin Ollama."""
    if not (candidatos and disponible(usuario)):
        return None
    cual = motor()
    turno = _turnos[cual]
    ids = "|".join(c["clave"] for c in candidatos)
    clave_cache = f"diag_ia:r:{cual}:" + hashlib.sha256(f"{libre.plano(texto).strip()}#{ids}".encode()).hexdigest()[:32]
    guardada = cache.get(clave_cache)
    if guardada:
        return guardada
    if usos_restantes(usuario, cual) <= 0:
        return None
    limite = time.monotonic() + _ajuste("DIAGNOSTICO_IA_SEGUNDOS", 8.0)
    if not turno.acquire(timeout=max(0.0, limite - time.monotonic())):
        return None  # la cola no avanzó a tiempo: fase 1 sola
    try:
        restante = limite - time.monotonic()
        if restante <= 0.5:
            return None
        _contar_uso(usuario, cual)
        try:
            datos = (llamar or (_llamar_nube if cual == "nube" else _llamar_ollama))(texto, candidatos, restante)
        except Exception as e:  # caído, sin el modelo, sin créditos, tiempo agotado o JSON roto
            log.info("diagnóstico IA (%s) sin respuesta: %s", cual, e)
            return None
    finally:
        turno.release()
    salida = validar(datos, candidatos)
    if salida:
        salida["motor"] = cual
        cache.set(clave_cache, salida, CACHE_SEGUNDOS)
    return salida
