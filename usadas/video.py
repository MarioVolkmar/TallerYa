"""Video de una publicación: solo enlaces de YouTube o TikTok (no se suben archivos).

Así el servidor no guarda, transcodifica ni sirve video; se reproduce con el reproductor de cada plataforma, que
se carga solo cuando el comprador toca «Reproducir» (privacidad y velocidad).
"""
import re
from urllib.parse import parse_qs, urlparse

_ID_YT = re.compile(r"^[A-Za-z0-9_-]{11}$")
_HOSTS_YT = {"youtube.com", "www.youtube.com", "m.youtube.com", "music.youtube.com", "youtu.be", "www.youtu.be"}
_HOSTS_TT = {"tiktok.com", "www.tiktok.com", "m.tiktok.com"}
_CORTOS_TT = {"vm.tiktok.com", "vt.tiktok.com"}
_TT_VIDEO = re.compile(r"^/@[\w.-]+/video/(\d{8,25})/?$")

ERROR = "Pega un enlace de YouTube o de TikTok (por ejemplo, youtube.com/watch?v=… o tiktok.com/@usuario/video/…)."
ERROR_CORTO_TT = ("Ese es un enlace corto de TikTok. Ábrelo en el navegador y copia la dirección completa "
                  "(tiktok.com/@usuario/video/…).")


class VideoInvalido(ValueError):
    pass


def analizar(url):
    """('youtube'|'tiktok', id) o VideoInvalido."""
    url = (url or "").strip()
    if not url:
        raise VideoInvalido(ERROR)
    if "://" not in url:
        url = "https://" + url
    u = urlparse(url)
    if u.scheme not in ("http", "https"):
        raise VideoInvalido(ERROR)
    host = (u.hostname or "").lower()
    if host in _HOSTS_YT:
        if host.endswith("youtu.be"):
            vid = u.path.strip("/").split("/")[0]
        elif u.path == "/watch":
            vid = (parse_qs(u.query).get("v") or [""])[0]
        else:
            partes = u.path.strip("/").split("/")
            vid = partes[1] if len(partes) >= 2 and partes[0] in ("shorts", "embed", "live", "v") else ""
        if _ID_YT.match(vid):
            return "youtube", vid
    elif host in _HOSTS_TT:
        m = _TT_VIDEO.match(u.path)
        if m:
            return "tiktok", m.group(1)
    elif host in _CORTOS_TT:
        raise VideoInvalido(ERROR_CORTO_TT)
    raise VideoInvalido(ERROR)


def normalizar(url):
    """Enlace canónico que se guarda (sin parámetros de rastreo)."""
    tipo, vid = analizar(url)
    if tipo == "youtube":
        return f"https://www.youtube.com/watch?v={vid}"
    return f"https://www.tiktok.com/@-/video/{vid}"


def reproductor(url):
    """URL del iframe, o None si el enlace guardado ya no es válido."""
    try:
        tipo, vid = analizar(url)
    except VideoInvalido:
        return None
    if tipo == "youtube":
        return f"https://www.youtube-nocookie.com/embed/{vid}?autoplay=1&rel=0&playsinline=1"
    return f"https://www.tiktok.com/player/v1/{vid}?autoplay=1&rel=0&description=0&music_info=0"


def miniatura(url):
    try:
        tipo, vid = analizar(url)
    except VideoInvalido:
        return None
    return f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg" if tipo == "youtube" else None
