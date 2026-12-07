"""«Textura pintable» SIN etiquetas (3-dic-2026): de un Tripo con textura de UNA sola malla al GLB del visor.
  python -I sin_etiquetas.py <tripo_textura.glb (weld)> <simplificado.glb> <ficha.json> <salida.glb> [--vista carpeta]
Corre con el Python global (numpy, scipy, Pillow); el venv no trae scipy. Lo encadena correr.py --sin-etiquetas.
Qué hace el trabajo de las etiquetas:
- escala y ejes: huella y círculo de las dos llantas; llanta, rin y disco: radio y franja de ancho alrededor del eje;
- pintura: color de la textura por vértice (malla entera), alisado sobre la superficie sin cruzar aristas, por área de mancha;
- lo demás (luces, sillín, visor…): zonas de la ficha = prisma (polígono de lado, frente o arriba) y, si se pide, color.
Los bordes entre piezas se CORTAN por la curva lisa: se parten triángulos con puntos sobre ellos mismos, la superficie
no cambia. La textura solo se limpia en la franja del borde de la pintura (el blanco y el negro mezclados del téxel)."""
import sys, os, io, json, struct, argparse, time, hashlib, tempfile
import numpy as np
from PIL import Image
from scipy.sparse import coo_matrix, diags
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # (con -I no entra solo)
from raster import rasterizar

ap = argparse.ArgumentParser()
ap.add_argument("tripo"); ap.add_argument("simple"); ap.add_argument("ficha"); ap.add_argument("salida")
ap.add_argument("--vista", default="")
ap.add_argument("--zonas", default="", help="carpeta: hoja de vistas con rejilla y zonas, y termina ahí (sin hornear)")
A = ap.parse_args(); T0 = time.time(); marca = lambda n: print("[%5.1f s] %s" % (time.time() - T0, n))
F = json.load(open(A.ficha, encoding="utf-8"))
CACHE = os.path.join(tempfile.gettempdir(), "textura3d_cache"); os.makedirs(CACHE, exist_ok=True)


def memo(nombre, f, *args):
    """Resultado de f(*args) guardado en disco por el contenido de los argumentos (arreglos o números): al repetir con otra
    ficha solo se recalcula lo que de verdad cambió. Borrar %TEMP%/textura3d_cache la vacía."""
    h = hashlib.blake2b(nombre.encode(), digest_size=16)
    for a in args:
        a = np.ascontiguousarray(a); h.update(str((a.dtype, a.shape)).encode()); h.update(a.tobytes() if a.ndim == 0 else memoryview(a).cast("B"))
    ruta = os.path.join(CACHE, nombre + "_" + h.hexdigest() + ".npy")
    if os.path.exists(ruta):
        try:
            v = np.load(ruta); os.utime(ruta); return v
        except Exception: pass      # (archivo a medias: se recalcula)
    v = f(*args); tmp = ruta + ".%d.tmp" % os.getpid()
    with open(tmp, "wb") as fh: np.save(fh, v)
    os.replace(tmp, ruta); return v


for _f in os.scandir(CACHE):     # (lo que no se usa en 3 días, fuera)
    if _f.is_file() and time.time() - _f.stat().st_mtime > 3 * 86400: os.remove(_f.path)
TP = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
CO = {"SCALAR": 1, "VEC2": 2, "VEC3": 3}


def cargar(ruta):
    d = open(ruta, "rb").read(); n = struct.unpack("<I", d[12:16])[0]; g = json.loads(d[20:20 + n]); b = 28 + n

    def at(i):
        a = g["accessors"][i]; v = g["bufferViews"][a["bufferView"]]; t = np.dtype(TP[a["componentType"]]); c = CO[a["type"]]
        return np.ndarray((a["count"], c), t, d, b + v.get("byteOffset", 0) + a.get("byteOffset", 0), (v.get("byteStride", t.itemsize * c), t.itemsize)).copy()
    # (varias mallas: se juntan; todas deben compartir la misma textura de color)
    P, N, U, I, o = [], [], [], [], 0
    for m in g["meshes"]:
        for p in m["primitives"]:
            q = p["attributes"]; x = at(q["POSITION"]); P.append(x); N.append(at(q["NORMAL"])); U.append(at(q["TEXCOORD_0"]) if "TEXCOORD_0" in q else np.zeros((len(x), 2)))
            I.append(at(p["indices"]).reshape(-1, 3).astype(np.int64) + o); o += len(x)
    if not g.get("images"): return np.vstack(P).astype(float), np.vstack(N).astype(float), np.vstack(U).astype(float), np.vstack(I), None
    tex = {m["pbrMetallicRoughness"]["baseColorTexture"]["index"] for m in g["materials"]}
    if len(tex) > 1: sys.exit("varias texturas de color: este camino es para un Tripo de una sola textura")
    im = g["images"][g["textures"][tex.pop()]["source"]]; v = g["bufferViews"][im["bufferView"]]; s = b + v.get("byteOffset", 0)
    return np.vstack(P).astype(float), np.vstack(N).astype(float), np.vstack(U).astype(float), np.vstack(I), Image.open(io.BytesIO(d[s:s + v["byteLength"]])).convert("RGB")


# ---------- 1. ejes del visor (x adelante, y arriba, z izquierda) y escala por las llantas
marca("paso 1")
P0, N0, U0, I0, IMG = cargar(A.tripo)
P1, N1, U1, I1, _ = cargar(A.simple)
GIRO = F.get("giro", 0)   # grados alrededor de y para que el frente quede en +x (0, 90, 180, 270)


def orientar(p):
    for _ in range(int(GIRO // 90)): p = np.c_[p[:, 2], p[:, 1], -p[:, 0]]
    return p


P0, P1 = orientar(P0), orientar(P1); y0 = P0[:, 1].min()


def rueda(sig):
    q = P0[(np.sign(P0[:, 0]) == sig) & (P0[:, 1] < y0 + .02)]; x = (q[:, 0].min() + q[:, 0].max()) / 2
    s = P0[(abs(P0[:, 2]) < .02) & (P0[:, 1] < y0 + .17) & (abs(P0[:, 0] - x) < .2)]; cx, cy, R = x, y0 + .14, .14
    for _ in range(30):
        a = np.arctan2(s[:, 1] - cy, s[:, 0] - cx); r = np.hypot(s[:, 0] - cx, s[:, 1] - cy); k = ((a + np.pi) / np.pi * 60).astype(int); sel = []
        for j in range(9, 52):
            m = np.flatnonzero((k == j) & (r < 1.15 * R))
            if len(m): sel.append(m[r[m].argmax()])
        t = s[sel]; v = np.linalg.lstsq(np.c_[2 * t[:, 0], 2 * t[:, 1], np.ones(len(t))], (t[:, :2] ** 2).sum(1), rcond=None)[0]
        cx, cy = v[:2]; R = (v[2] + cx * cx + cy * cy) ** .5
    return cx, cy, R, float(abs(np.hypot(t[:, 0] - cx, t[:, 1] - cy) - R).mean())


rd, rt = rueda(1), rueda(-1)
ESC = F["entre_ejes"] / (rd[0] - rt[0]); CX = (rd[0] + rt[0]) / 2
print("rejilla.py:", round(float(ESC), 6), round(float(CX), 6), round(float(y0), 6))
A_VISOR = lambda p: np.c_[(p[:, 0] - CX) * ESC, (p[:, 1] - y0) * ESC, -p[:, 2] * ESC]   # (el visor va espejado en z)
EJES = {n: ((r[0] - CX) * ESC, (r[1] - y0) * ESC, r[2] * ESC) for n, r in (("del", rd), ("tras", rt))}
print("ruedas (x, y, radio en m):", {k: [round(float(x), 3) for x in v] for k, v in EJES.items()}, "error mm", round(rd[3] * ESC * 1000, 1), round(rt[3] * ESC * 1000, 1))
P0, P1 = A_VISOR(P0), A_VISOR(P1); N1 = orientar(N1) * [1, 1, -1]; I1 = I1[:, [0, 2, 1]]

# ---------- 2. color por vértice de la malla entera y su versión lisa sobre la superficie
marca("paso 2")
# («hornear»: «directo», para texturas 2K o 4K: el atlas se lee de la textura en el triángulo más cercano y no del color por vértice,
# que no pasa de ~2 mm; el color por vértice, que decide las zonas, sale de una copia reducida)
if F.get("fuente_px") and IMG.width > F["fuente_px"]: IMG = IMG.resize((F["fuente_px"],) * 2, Image.LANCZOS)     # (8K: no cabe en memoria como decimales)
DIRECTO = F.get("hornear") == "directo"; IMG_V = IMG.resize((F.get("color_vertice", 1024),) * 2, Image.BOX) if DIRECTO else IMG
PX = np.asarray(IMG_V).astype(np.float32) / 255; H = len(PX)
muestra = lambda img, u: np.stack([nd.map_coordinates(img[..., c], [u[:, 1] * H - .5, u[:, 0] * H - .5], order=1, mode="nearest") for c in range(img.shape[2])], 1)
def soldar(p):
    u, i = np.unique(p, axis=0, return_inverse=True); return np.r_[u.ravel(), i.ravel().astype(float)]


_s = memo("soldar", soldar, np.round(P0, 5)); nv = (len(_s) - len(P0)) // 3; PV, inv = _s[:3 * nv].reshape(-1, 3), _s[3 * nv:].astype(np.int64)
cuenta = np.bincount(inv, minlength=nv)
col = muestra(PX, U0); COL = np.stack([np.bincount(inv, col[:, c], nv) / cuenta for c in range(3)], 1)
J = inv[I0]; J = J[(J[:, 0] != J[:, 1]) & (J[:, 1] != J[:, 2]) & (J[:, 2] != J[:, 0])]
fn = np.cross(PV[J[:, 1]] - PV[J[:, 0]], PV[J[:, 2]] - PV[J[:, 0]]); area = np.linalg.norm(fn, axis=1) / 2
NV = np.stack([np.bincount(J.ravel(), np.repeat(fn[:, c], 3), nv) for c in range(3)], 1); NV /= np.maximum(np.linalg.norm(NV, axis=1, keepdims=True), 1e-12)
AV = np.bincount(J.ravel(), np.repeat(area / 3, 3), nv)
def aristas(J):
    e = np.sort(np.vstack([J[:, [0, 1]], J[:, [1, 2]], J[:, [2, 0]]]), 1); c = np.unique(e[:, 0] * (J.max() + 1) + e[:, 1]); return np.c_[c // (J.max() + 1), c % (J.max() + 1)]


ar = memo("aristas", aristas, J)
peso = np.exp(-(1 - (NV[ar[:, 0]] * NV[ar[:, 1]]).sum(1)) / .06) + .02     # (una arista viva frena el alisado: el borde se pega a ella)
W = coo_matrix((np.r_[peso, peso], (np.r_[ar[:, 0], ar[:, 1]], np.r_[ar[:, 1], ar[:, 0]])), (nv, nv)).tocsr()
L = diags(1 / np.maximum(np.asarray(W.sum(1)).ravel(), 1e-9)) @ W


HUELLA = np.frombuffer(hashlib.blake2b(PV.tobytes() + ar.tobytes(), digest_size=16).digest(), np.uint8)     # (malla entera: parte de la clave de la caché)


def alisar(v, n):
    def f(v, n, _):
        for _ in range(n): v = .5 * v + .5 * (L @ v)
        return v
    return memo("alisar", f, np.asarray(v, float), n, HUELLA)


rampa = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1)
LUZ = COL.mean(1); SAT = (COL.max(1) - COL.min(1)) / np.maximum(COL.max(1), .05)


def mancha(cond, n):
    """Componentes de una condición sobre vértices: (etiqueta por vértice, área de cada una)."""
    v = memo("mancha", lambda c, *_: mancha_(c), cond, HUELLA, 1); return v[1:nv + 1].astype(np.int64), v[nv + 1:]


def mancha_(cond):
    e = ar[cond[ar[:, 0]] & cond[ar[:, 1]]]
    k, l = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (nv, nv)), False)
    return np.r_[k, l, np.bincount(l, AV * cond, k)]


# ---------- 3. campos: positivos dentro (metros para las formas, ±0,02 para el color)
marca("paso 3")
def poligono(q, pol):
    """Distancia con signo (+ dentro) de puntos 2D a un polígono."""
    pol = np.array(pol, float); d = np.full(len(q), np.inf); den = np.zeros(len(q), bool)
    for a, b in zip(pol, np.roll(pol, -1, 0)):
        ab = b - a; t = np.clip(((q - a) @ ab) / (ab @ ab), 0, 1); d = np.minimum(d, np.hypot(*(q - a - t[:, None] * ab).T))
        den ^= ((a[1] > q[:, 1]) != (b[1] > q[:, 1])) & (q[:, 0] < (b[0] - a[0]) * (q[:, 1] - a[1]) / (b[1] - a[1] + 1e-15) + a[0])
    return np.where(den, d, -d)


EJE2 = {"lado": (0, 1), "frente": (2, 1), "atras": (2, 1), "arriba": (0, 2)}


def forma(X, z):
    """(con caché por zona y por malla: al cambiar un polígono solo se recalcula ese)"""
    pide = {k: v for k, v in z.items() if k in ("poligonos", "ambos", "x", "y", "z", "az", "rueda", "r")}
    clave = np.frombuffer(json.dumps([pide, [float(v) for v in EJES[z["rueda"]]] if "rueda" in z else 0], sort_keys=True).encode(), np.uint8)
    return memo("forma", lambda *_: forma_(X, z), clave, HUELLA if X is PV else X, 1)


def forma_(X, z):
    """Zona de la ficha en puntos X: polígono(s) por vista, caja por eje («x», «y», «z», «az» = |z|) y rueda."""
    f = np.full(len(X), 1.0)
    for v, pol in (z.get("poligonos") or {}).items():
        a, b = EJE2[v]; q = X[:, [a, b]].copy()
        if z.get("ambos"):
            if a == 2: q[:, 0] = abs(q[:, 0])
            if b == 2: q[:, 1] = abs(q[:, 1])
        f = np.minimum(f, poligono(q, pol))
    for eje, v in (("x", X[:, 0]), ("y", X[:, 1]), ("z", X[:, 2]), ("az", abs(X[:, 2]))):
        if eje in z: f = np.minimum(f, np.minimum(v - z[eje][0], z[eje][1] - v))
    if "rueda" in z:
        cx, cy, R = EJES[z["rueda"]]; r = np.hypot(X[:, 0] - cx, X[:, 1] - cy); f = np.minimum(f, np.minimum(r - z["r"][0], z["r"][1] - r))
    return f


def color(z):
    """Campo de color liso: luz mínima/máxima, saturación mínima/máxima (±0,02 «metros»)."""
    s = np.ones(nv); m = .04
    if "luz" in z: s = np.minimum(s, rampa(LUZ, z["luz"][0] - m, z["luz"][0] + m) * (1 - rampa(LUZ, z["luz"][1] - m, z["luz"][1] + m)))
    if "sat" in z: s = np.minimum(s, rampa(SAT, z["sat"][0] - m, z["sat"][0] + m) * (1 - rampa(SAT, z["sat"][1] - m, z["sat"][1] + m)))
    return (alisar(s, z.get("suave", 8)) - .5) * .04


def ajustada(z):
    """«ajustar_mm»: el polígono solo dice más o menos dónde va el borde; dentro de esa franja se corre a la arista viva o al
    cambio de color más cercano (reparto armónico sobre la malla entera, con paso caro por aristas y saltos de color)."""
    def resolver(f, b, *_):
        den = np.where(f > 0, 1., 0.); li = np.flatnonzero(abs(f) < b); pos = np.full(nv, -1); pos[li] = np.arange(len(li))
        if not len(li): return (den - .5) * .04
        e = ar[(pos[ar[:, 0]] >= 0) | (pos[ar[:, 1]] >= 0)]
        w = (np.exp(-(1 - (NV[e[:, 0]] * NV[e[:, 1]]).sum(1)) / .03) + .004) * (np.exp(-np.linalg.norm(COL[e[:, 0]] - COL[e[:, 1]], axis=1) / .06) + .03)
        i, j, w = np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]], np.r_[w, w]; q = pos[i] >= 0; i, j, w = pos[i[q]], j[q], w[q]; n = len(li)
        rhs = np.bincount(i, w * np.where(pos[j] < 0, den[j], 0), n) + 1e-4 * den[li]; d = np.bincount(i, w, n) + 1e-4; k = pos[j] >= 0
        den[li] = spsolve((diags(d) - coo_matrix((w[k], (i[k], pos[j[k]])), (n, n))).tocsc(), rhs)
        return (den - .5) * .04
    return memo("ajustada", resolver, forma(PV, z), z["ajustar_mm"] / 1000, HUELLA, COL, 1)


# ruedas automáticas (radio del rin y franja de ancho se pueden ajustar en la ficha)
zonas = []
for n in ("del", "tras"):
    w = dict({"rin": .68, "ancho": .066, "ancho_rin": .052, "z": 0}, **(F.get("ruedas", {}).get(n) or {})); R = EJES[n][2]; c = w["z"]
    zonas.append({"nodo": "rin.rin_" + n, "rueda": n, "r": [-1, w["rin"] * R], "z": [c - w["ancho_rin"], c + w["ancho_rin"]], "extras": {"rueda": n, "pieza": "llanta_" + n, "rin": True}})
    zonas.append({"nodo": "caucho.llanta_" + n, "rueda": n, "r": [w["rin"] * R, R + w.get("margen", .009)], "z": [c - w["ancho"], c + w["ancho"]], "extras": {"rueda": n, "pieza": "llanta_" + n}})
    if "disco" in w:
        zonas.append({"nodo": "metal.disco_" + n, "rueda": n, "r": [-1, w["disco"]["r"]], "z": w["disco"]["z"], "luz": [.4, 2], "extras": {"pieza": "freno_" + n, "acabado": {"roughness": .4, "metalness": .6}}})
zonas += F["zonas"]
no_pintura = np.full(nv, -1.0)
for z in zonas:
    if z.get("bajo_pintura"): continue     # (esta cede ante la pintura: su borde lo da el color, no el polígono)
    no_pintura = np.maximum(no_pintura, np.minimum(ajustada(z) if "ajustar_mm" in z else forma(PV, z), color(z) if "luz" in z or "sat" in z else 1))
p = F["pintura"]
crudo = rampa(LUZ, p["luz"][0] - .12, p["luz"][0] + .12) * (1 - rampa(LUZ, p["luz"][1] - .05, p["luz"][1] + .05)) * (1 - rampa(SAT, p.get("sat", [0, .3])[1], p.get("sat", [0, .3])[1] + .15)) * rampa(SAT, p.get("sat", [0, .3])[0] - .1, p.get("sat", [0, .3])[0] + .001)
for z in F.get("con_pintura", []): crudo = np.where(((ajustada(z) if "ajustar_mm" in z else forma(PV, z)) > 0) & (LUZ > z["luz_min"]), 1, crudo)
for z in F.get("sin_pintura", []): crudo = np.where(forma(PV, z) > 0, 0, crudo)
liso = alisar(crudo, p.get("suave", 14))
l, a = mancha((liso > .5) & (no_pintura < 0), 0); sirve = a[l] > p.get("area_min_cm2", 60) / 1e4
liso = np.where((liso > .5) & ~sirve & (no_pintura < 0), .3, liso)                       # manchas claras pequeñas: no son carrocería
l, a = mancha((liso <= .5) & (no_pintura < 0), 0); hueco = (liso <= .5) & (no_pintura < 0) & (a[l] < p.get("hueco_max_cm2", 4) / 1e4)
# (huecos pequeños dentro de la pintura: letras, brillos y motas; quedan como claroscuro)
_pri = np.full(nv, len(inv)); np.minimum.at(_pri, inv, np.arange(len(inv)))
SENT = 1 if (NV * N0[_pri] * [1, 1, -1]).sum() > 0 else -1
liso = alisar(np.where(hueco, .8, liso), 5)
l, a = mancha((liso > .5) & (no_pintura < 0), 0)
print("manchas de pintura (cm²):", [round(x * 1e4) for x in np.sort(a)[::-1][:12] if x * 1e4 > p.get("area_min_cm2", 60)])

# («quitar»: cajas o polígonos de la ficha; fuera los triángulos simplificados cuyo centro cae dentro. Solo errores puntuales de Tripo
# que el usuario señala, como un pico suelto; la malla entera no cambia, así que colores y zonas siguen igual)
for z_ in F.get("quitar", []):
    fuera = forma_(P1[I1].mean(1), z_) > 0; print("quitar:", int(fuera.sum()), "triángulos"); I1 = I1[~fuera]
# ---------- 4. cortes sobre la malla simplificada
marca("paso 4")
arbol = cKDTree(PV)


_c = memo("cerca4", lambda a, b: np.hstack(arbol.query(a, k=4, workers=-1)), P1, HUELLA); D4, I4 = _c[:, :4], _c[:, 4:].astype(np.int64)


def en_simple(v):
    d, i = D4, I4; w = 1 / np.maximum(d, 1e-5) ** 2; return (v[i] * w).sum(1) / w.sum(1)


zonas.sort(key=lambda z: not z.get("bajo_pintura")); KP = sum(bool(z.get("bajo_pintura")) for z in zonas)     # (orden: ceden, pintura, resto)
campos = [("pintura.carroceria", (en_simple(liso) - .5) * .04, {"acabado": F["pintura"].get("acabado", {"roughness": .4, "metalness": .1, "clearcoat": .6, "clearcoatRoughness": .25})})]
for z in zonas:
    f = en_simple(ajustada(z)) if "ajustar_mm" in z else forma(P1, z)
    if "luz" in z or "sat" in z: f = np.minimum(f, en_simple(color(z)))
    campos.append((z["nodo"], f, z.get("extras")))
campos.insert(KP, campos.pop(0)); K = len(campos)
# (brillo parejo: normal dominante a 15 mm en la malla entera; quita abolladuras y motas del simplificado sin borrar aristas)
RN = F.get("radio_normal_mm", 15) / 1000; NW = NV * SENT


def normales_(P1, RN=RN, arbol=arbol, AV=AV, NW=NW, ref=None):
    dv, iv = arbol.query(P1, k=90, distance_upper_bound=RN, workers=-1); hay = iv < len(AV); iv = np.where(hay, iv, 0)
    pn = AV[iv] * hay * (1 - (np.where(hay, dv, 0) / RN) ** 2); cerca_n = NW[iv]
    if ref is not None: pn = pn * (np.matmul(cerca_n, ref[:, :, None])[:, :, 0] > .4)     # (lámina de doble cara: solo la del mismo lado)
    # (arranque: de los normales vecinos, el que más apoyo tiene entre los demás)
    c30 = np.matmul(cerca_n, cerca_n[:, :30].transpose(0, 2, 1)); base = cerca_n[:, :3].sum(1)
    apoyo = (pn[:, :, None] * np.clip(c30 - .6, 0, 1)).sum(1) * (np.matmul(cerca_n[:, :30], base[:, :, None])[:, :, 0] > .5); m_ = cerca_n[np.arange(len(P1)), apoyo.argmax(1)]
    for _ in range(4):
        w = pn * np.clip(np.matmul(cerca_n, m_[:, :, None])[:, :, 0] - .6, 0, 1); m_ = np.matmul(w[:, None], cerca_n)[:, 0]; m_ /= np.maximum(np.linalg.norm(m_, axis=1, keepdims=True), 1e-9)
    return m_


if A.zonas:
    import hoja_zonas
    hoja_zonas.hacer(A.zonas, F, zonas, campos, KP, P1, I1, PV, J, COL, SENT); marca("hoja de zonas"); sys.exit()
N1 = memo("normales", lambda a, rn, s_, _: np.vstack([normales_(q) for q in np.array_split(a, max(1, len(a) // 4000))]), P1, RN, SENT, HUELLA)
# («radio_normal_mm» de una zona: superficie lisa y brillante (visor) cuyas abolladuras de Tripo se ven en el reflejo; normales con radio
# mayor solo ahí, con una muestra rala de la malla entera para que 90 vecinos alcancen. La geometría no cambia)
for z_ in [z_ for z_ in zonas if "radio_normal_mm" in z_]:
    rn = z_["radio_normal_mm"] / 1000; paso = max(1, int((rn / RN) ** 2 / 2)); sub = np.arange(0, nv, paso); den = forma(P1, z_)
    if "luz" in z_ or "sat" in z_: den = np.minimum(den, en_simple(color(z_)))
    q = np.flatnonzero(den > -.004)
    if len(q):
        nz = memo("normales_z2", lambda a, r_, p_, n0, _: normales_(a, r_, cKDTree(PV[sub]), AV[sub] * paso, NW[sub], n0), P1[q], rn, paso, N1[q], HUELLA)
        nz = np.where(((nz * N1[q]).sum(1) > .3)[:, None], nz, N1[q])
        k_ = np.clip(den[q] / .004 + 1, 0, 1)[:, None]; m_ = N1[q] * (1 - k_) + nz * k_; N1 = N1.copy(); N1[q] = m_ / np.maximum(np.linalg.norm(m_, axis=1, keepdims=True), 1e-9); print("normales lisas:", z_["nodo"], len(q))
# («domo» 0-1 de una zona: lente plano de Tripo (faro, cocuyo) que se ve como calcomanía; inclina los normales hacia afuera desde
# el centro de la zona, como un lente abombado, y el barniz toma un brillo que corre al girar. La geometría no cambia)
for z_ in [z_ for z_ in zonas if z_.get("domo")]:
    den = forma(P1, z_); q = np.flatnonzero(den > -.004)
    if len(q) > 2:
        dentro = q[den[q] > 0] if (den[q] > 0).sum() > 2 else q; c_ = np.array(z_["domo_centro"], float) if "domo_centro" in z_ else P1[dentro].mean(0); nm = N1[dentro].mean(0); nm /= np.linalg.norm(nm)
        d_ = P1[q] - c_; d_ -= (d_ @ nm)[:, None] * nm; r_ = np.percentile(np.linalg.norm(d_[np.isin(q, dentro)], axis=1), 95) + 1e-6  # («domo_centro» [x,y,z]: un lente partido en dos zonas, faro_i y faro_d, con un solo domo)
        k_ = np.clip(den[q] / .004 + 1, 0, 1)[:, None]; m_ = N1[q] + z_["domo"] * k_ * np.clip(d_ / r_, -1.2, 1.2)
        N1 = N1.copy(); N1[q] = m_ / np.maximum(np.linalg.norm(m_, axis=1, keepdims=True), 1e-9); print("domo:", z_["nodo"], len(q))
V = np.hstack([P1, N1, U1] + [c[1][:, None] for c in campos]); T = I1
for k in range(K):
    f = V[:, 8 + k].copy(); f[abs(f) < 6e-4] = 0; V[:, 8 + k] = f; s = np.sign(f)
    ts = s[T]; cruza = (ts.max(1) > 0) & (ts.min(1) < 0); fijos = T[~cruza]; t = T[cruza]; st = ts[cruza]
    if not len(t): continue
    # (cada triángulo que cruza: con un vértice sobre la curva se parte en 2; si no, en 3. Aristas en su orden de aparición y
    # siempre i<j: los dos lados de una costura de UV se parten en el mismo punto)
    cero = (st == 0).any(1); solo = np.where(cero, (st == 0).argmax(1), (st == np.where((st > 0).sum(1) == 1, 1, -1)[:, None]).argmax(1)); n_ = np.arange(len(t))
    a, b, c = t[n_, solo], t[n_, (solo + 1) % 3], t[n_, (solo + 2) % 3]
    e1 = np.where(cero[:, None], np.c_[b, c], np.c_[a, b]); e2 = np.c_[a, c]
    es = np.sort(np.stack([e1, e2], 1).reshape(-1, 2), 1); vale = np.ones(len(es), bool); vale[1::2] = ~cero; es = es[vale]
    _, pri, cual = np.unique(es[:, 0] * len(V) + es[:, 1], return_index=True, return_inverse=True)
    rango = np.empty(len(pri), int); rango[np.argsort(pri)] = np.arange(len(pri)); num = np.full(2 * len(t), -1); num[vale] = len(V) + rango[cual.ravel()]
    ij = es[np.sort(pri)]; al = (f[ij[:, 0]] / (f[ij[:, 0]] - f[ij[:, 1]]))[:, None]; w = V[ij[:, 0]] * (1 - al) + V[ij[:, 1]] * al; w[:, 8 + k] = 0
    m, n = num[0::2], num[1::2]
    N3 = np.where(cero[:, None, None], np.stack([np.c_[a, b, m], np.c_[a, m, c], np.c_[a, m, c]], 1), np.stack([np.c_[a, m, n], np.c_[m, b, c], np.c_[m, c, n]], 1))
    queda = np.ones((len(t), 3), bool); queda[:, 2] = ~cero
    V = np.vstack([V, w]); T = np.vstack([fijos, N3[queda]])
lab = np.full(len(T), -1); cen = V[T][:, :, 8:].mean(1)
for k in range(K): lab[cen[:, k] > 0] = k
print("triángulos", len(I1), "->", len(T))

# (motas: islas pequeñas de un nodo rodeadas por otro pasan a ese otro)
_, vs = np.unique(np.round(V[:, :3], 5), axis=0, return_inverse=True); vs = vs.ravel(); TV = vs[T]
at = np.linalg.norm(np.cross(V[T[:, 1], :3] - V[T[:, 0], :3], V[T[:, 2], :3] - V[T[:, 0], :3]), axis=1) / 2
e = np.sort(np.vstack([TV[:, [0, 1]], TV[:, [1, 2]], TV[:, [2, 0]]]), 1); tri = np.tile(np.arange(len(T)), 3)
o = np.lexsort((e[:, 1], e[:, 0])); e, tri = e[o], tri[o]; par = np.flatnonzero((e[1:] == e[:-1]).all(1)); A1, A2 = tri[par], tri[par + 1]
for _ in range(2):
    ig = lab[A1] == lab[A2]; kc, lc = connected_components(coo_matrix((np.ones(ig.sum()), (A1[ig], A2[ig])), (len(T), len(T))), False); ac = np.bincount(lc, at, kc)
    chica = ac[lc] < F.get("mota_cm2", 1.2) / 1e4
    chica |= (lab == KP) & (ac[lc] < 25 / 1e4)     # (parche suelto de pintura: un triángulo grande que tocó un borde)
    dif = ~ig; x, y = np.r_[A1[dif], A2[dif]], np.r_[A2[dif], A1[dif]]; q = chica[x]
    vt = coo_matrix((np.ones(q.sum()), (lc[x[q]], lab[y[q]] + 1)), (kc, K + 1)).tocsr(); hay = np.flatnonzero(np.diff(vt.indptr)); cambio = np.full(kc, -9)
    if len(hay): cambio[hay] = vt[hay].toarray().argmax(1) - 1
    lab = np.where(cambio[lc] > -9, cambio[lc], lab)

# (borde final de la pintura: aristas entre un triángulo pintado y uno que no; ya sin los huecos ni las motas)
pos_v = np.zeros((vs.max() + 1, 3)); pos_v[vs] = V[:, :3]; be = e[par][(lab[A1] == KP) != (lab[A2] == KP)]
borde = np.vstack([pos_v[be[:, 0]] * (1 - a_) + pos_v[be[:, 1]] * a_ for a_ in (0, .25, .5, .75)])
# ---------- 5. UV propias (cada nodo y cada cara en su isla) y atlas horneado desde la malla entera
marca("paso 5")
# (las UV de Tripo son miles de islas sueltas que frenan el simplificado y mezclan pintura con plástico en un mismo téxel)
WA = F.get("atlas", 2048); BORDE = 2
VN = V[T][:, :, 3:6].mean(1); VN /= np.maximum(np.linalg.norm(VN, axis=1, keepdims=True), 1e-9)
Lt = coo_matrix((np.ones(2 * len(A1)), (np.r_[A1, A2], np.r_[A2, A1])), (len(T), len(T))).tocsr(); ns = VN.copy()
for _ in range(6): ns = ns + Lt @ ns; ns /= np.maximum(np.linalg.norm(ns, axis=1, keepdims=True), 1e-9)
DIR = np.array([[x, y, z] for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1) if abs(x) + abs(y) + abs(z) == 1], float)
cara = (ns @ DIR.T).argmax(1); mal = (VN * DIR[cara]).sum(1) < .1; cara[mal] = (VN[mal] @ DIR.T).argmax(1)
for vuelta in range(4):     # (islas mínimas: a la isla vecina con más borde común, si la cara la mira)
    ig = (lab[A1] == lab[A2]) & (cara[A1] == cara[A2]); ni, isla = connected_components(coo_matrix((np.ones(ig.sum()), (A1[ig], A2[ig])), (len(T), len(T))), False)
    n_i = np.bincount(isla, minlength=ni); dif = (lab[A1] == lab[A2]) & ~ig; x, y = np.r_[A1[dif], A2[dif]], np.r_[A2[dif], A1[dif]]
    q = (n_i[isla[x]] < 60) & (n_i[isla[y]] > n_i[isla[x]]) & ((VN[x] * DIR[cara[y]]).sum(1) > .12)
    if not q.any(): break
    vt = np.zeros((len(T), 6), np.int32); np.add.at(vt, (x[q], cara[y[q]]), 1); hay = vt.any(1); cara[hay] = vt[hay].argmax(1)
ig = (lab[A1] == lab[A2]) & (cara[A1] == cara[A2]); ni, isla = connected_components(coo_matrix((np.ones(ig.sum()), (A1[ig], A2[ig])), (len(T), len(T))), False)
CV, Tn = np.unique(np.c_[T.ravel(), np.repeat(isla, 3)], axis=0, return_inverse=True); V = V[CV[:, 0]]; isla_v = CV[:, 1]; T = Tn.ravel().reshape(-1, 3)
c_i = np.zeros(ni, int); c_i[isla] = cara; ejeu = np.array([1, 1, 0, 0, 0, 0])
d = abs(DIR[c_i]).argmax(1); q2 = np.where((d == 0)[isla_v, None], V[:, [2, 1]], np.where((d == 1)[isla_v, None], V[:, [0, 2]], V[:, [0, 1]]))
mn = np.full((ni, 2), 9.); mx = -mn; np.minimum.at(mn, isla_v, q2); np.maximum.at(mx, isla_v, q2); tam = mx - mn
gira = tam[:, 1] > tam[:, 0]; q2 = q2 - mn[isla_v]; q2[gira[isla_v]] = q2[gira[isla_v]][:, ::-1]; tam[gira] = tam[gira][:, ::-1]


def empacar(px):
    """Estantes de mayor a menor alto; None si no cabe."""
    w = np.ceil(tam[:, 0] * px).astype(int) + 2 * BORDE + 1; h = np.ceil(tam[:, 1] * px).astype(int) + 2 * BORDE + 1
    pos = np.zeros((ni, 2), int); est = []; y = 0
    for i in np.lexsort((-w, -h)):
        for e in est:     # (primer estante con ancho libre: los bajos rellenan el final de los altos)
            if e[1] + w[i] <= WA and h[i] <= e[2]: pos[i] = (e[1], e[0]); e[1] += w[i]; break
        else:
            if y + h[i] > WA or w[i] > WA: return None
            est.append([y, w[i], h[i]]); pos[i] = (0, y); y += h[i]
    return pos


lo, hi = 100., 2000.; pos_i = None
for _ in range(12):
    m_ = (lo + hi) / 2; e_ = empacar(m_)
    if e_ is None: hi = m_
    else: lo, pos_i = m_, e_
marca("empacado"); u = q2 * lo + pos_i[isla_v] + BORDE + .5; V[:, 6:8] = u / WA
print("islas", ni, "vértices", len(V), "téxel mm", round(1000 / lo, 2), "(el de Tripo: %.1f)" % (1000 * np.sqrt(area.sum() / (abs(np.cross(np.c_[U0[I0[:, 1]] - U0[I0[:, 0]], np.zeros(len(I0))], np.c_[U0[I0[:, 2]] - U0[I0[:, 0]], np.zeros(len(I0))])[:, 2]).sum() / 2)) / IMG.width))
yy, xx, tt, pp = rasterizar(u, T, V[:, :3]); dueno = np.full((WA, WA), -1, np.int32); dueno[yy, xx] = tt; marca("ráster del atlas")
# color: los 4 puntos más cercanos de la malla entera que miren al mismo lado (una lámina de doble cara no se mezcla)
nt = VN[tt]; colp = np.zeros((len(pp), 3), np.float32); PASO = 400000
def directo():
    """Color de cada téxel del atlas en la textura original: de los 10 triángulos más cercanos de la malla entera, el que queda más
    cerca mirando al mismo lado; su UV sale del punto proyectado."""
    A_, B_, C_ = (P0[I0[:, c]] for c in range(3)); fn_ = np.cross(B_ - A_, C_ - A_); fl = np.linalg.norm(fn_, axis=1); vale = np.flatnonzero(fl > 1e-14); fn_ = fn_ / np.maximum(fl, 1e-14)[:, None]
    signo = 1 if (fn_ * N0[I0[:, 0]] * [1, 1, -1]).sum() > 0 else -1; bosque = cKDTree(((A_ + B_ + C_) / 3)[vale]); G = np.asarray(IMG, np.float32) / 255; hg = len(G)
    for i in range(0, len(pp), 200000):
        s_ = slice(i, i + 200000); x = pp[s_]; ii = vale[bosque.query(x, k=10, workers=-1)[1]]; a = A_[ii]; e1, e2, d = B_[ii] - a, C_[ii] - a, x[:, None] - a
        d11, d12, d22, p1, p2 = ((u_ * v_).sum(2) for u_, v_ in ((e1, e1), (e1, e2), (e2, e2), (d, e1), (d, e2))); den = np.maximum(d11 * d22 - d12 ** 2, 1e-22)
        b = np.clip((d22 * p1 - d12 * p2) / den, 0, 1); c = np.clip((d11 * p2 - d12 * p1) / den, 0, 1); t_ = np.maximum(b + c, 1); b, c = b / t_, c / t_
        lejos = np.linalg.norm(d - b[..., None] * e1 - c[..., None] * e2, axis=2) + .006 * np.clip(.5 - (fn_[ii] * nt[s_][:, None]).sum(2) * signo, 0, 1.5)
        n_ = np.arange(len(x)); m = lejos.argmin(1); q = I0[ii[n_, m]]; b, c = b[n_, m][:, None], c[n_, m][:, None]
        uv_ = U0[q[:, 0]] * (1 - b - c) + U0[q[:, 1]] * b + U0[q[:, 2]] * c
        colp[s_] = np.stack([nd.map_coordinates(G[..., k], [uv_[:, 1] * hg - .5, uv_[:, 0] * hg - .5], order=1, mode="nearest") for k in range(3)], 1)


if DIRECTO: directo()
for i in range(0, 0 if DIRECTO else len(pp), PASO):
    s_ = slice(i, i + PASO); dd, ii = arbol.query(pp[s_], k=6, workers=-1); w = 1 / (dd + 8e-4) ** 2 * (.02 + np.clip((NV[ii] * nt[s_][:, None]).sum(2) * SENT, 0, 1)); colp[s_] = (COL[ii] * w[..., None]).sum(1) / w.sum(1)[:, None]
# «limpieza» (opcional): color parejo por material. Cada zona (nodos, forma y color como las demás; gana la última) cambia el
# color horneado por un tono; las manchas, la luz y las motas de una textura pobre desaparecen y el corte queda nítido.
LIMP = F.get("limpieza", []); luz_lisa = memo("luz_lisa", lambda c, *_: alisar(c, 40), LUZ, HUELLA) if LIMP else None
def en_texel(v):
    r_ = np.zeros((len(pp),) + v.shape[1:])
    for i in range(0, len(pp), PASO):
        s_ = slice(i, i + PASO); dd, ii = arbol.query(pp[s_], k=6, workers=-1); w = 1 / (dd + 8e-4) ** 2 * (.02 + np.clip((NV[ii] * nt[s_][:, None]).sum(2) * SENT, 0, 1))
        w /= w.sum(1)[:, None]; r_[s_] = (v[ii] * (w if v.ndim == 1 else w[..., None])).sum(1)
    return r_


NOMBRES = np.array(["plastico.piezas"] + [c[0] for c in campos])[lab[tt] + 1] if LIMP else None
for z in LIMP:
    a = np.ones(len(pp), bool)
    if "nodos" in z: a &= np.isin(NOMBRES, [n_ for n_ in np.unique(NOMBRES) if n_.startswith(tuple(z["nodos"]))])
    f = forma_(pp, z)
    if "luz" in z or "sat" in z: f = np.minimum(f, en_texel(color(z)))
    k_ = (np.clip(f / .0016 + .5, 0, 1) * a)[:, None].astype(np.float32); dentro = k_[:, 0] > .5
    if not dentro.any(): print("limpieza sin efecto:", z.get("nombre", z)); continue
    if "tono" in z:
        nuevo = np.array([int(z["tono"][i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)
        if z.get("detalle"):     # (algo del claroscuro original, ya alisado)
            l_ = en_texel(luz_lisa); nuevo = nuevo * (1 + z["detalle"] * (np.clip(l_ / max(float(np.median(l_[dentro])), .03), .5, 1.6) - 1))[:, None]
        if z.get("fino"):        # (dibujo fino de la textura sobre el tono: tornillos, letras, labrado)
            nuevo = nuevo * (np.clip((colp.mean(1) + .06) / (en_texel(luz_lisa) + .06), .45, 1.5) ** z["fino"])[:, None]
    elif "aplana" in z:          # (la textura sin su luz horneada: se divide por su luminancia lisa; el dibujo fino queda)
        l_ = en_texel(luz_lisa) + .03; nuevo = colp * (np.clip(np.median(l_[dentro]) / l_, .35, 2.2) ** z["aplana"])[:, None] * z.get("brillo", 1)
        if "tope" in z: q_ = nuevo.mean(1); nuevo = nuevo * np.minimum(1, (z["tope"] + (q_ - z["tope"]) * .25) / np.maximum(q_, .01))[:, None].clip(0, 1) if z["tope"] else nuevo
    else:                        # (sin tono: la textura, alisada «alisa» pasos y con el contraste acotado)
        nuevo = en_texel(np.stack([alisar(COL[:, c], z.get("alisa", 4)) for c in range(3)], 1)); m_ = np.median(nuevo[dentro], axis=0); nuevo = m_ + (nuevo - m_) * z.get("contraste", 1)
    colp = (colp * (1 - k_) + nuevo * k_).astype(np.float32)
at_img = np.zeros((WA, WA, 3), np.float32); at_img[yy, xx] = colp
es_p = lab[tt] == KP; PINT = np.zeros((WA, WA), bool); PINT[yy[es_p], xx[es_p]] = True
dist = cKDTree(borde).query(pp, distance_upper_bound=.04, workers=-1)[0]; franja = F.get("franja_mm", 9) / 1000; luces = [k for k, c in enumerate(campos) if c[0].split(".")[0] in ("luz", "stop", "ambar", "mica_dir")]
dist = np.where(np.isin(lab[tt], luces), dist * max(1, franja / .004), dist)     # (en los lentes, franja corta: su dibujo llega al borde)
cerca = dist < franja
for lado in (True, False):
    if LIMP: break     # (ya no hay mezcla de téxeles que limpiar)
    m = es_p == lado; ok = np.flatnonzero(m & ~cerca & (dist < .04)); mal = np.flatnonzero(m & cerca)
    if not len(mal) or not len(ok): continue
    dd, ii = cKDTree(pp[ok]).query(pp[mal], k=8, workers=-1); w = 1 / (dd + .002) ** 2; nuevo = (colp[ok][ii] * w[..., None]).sum(1) / w.sum(1)[:, None]
    k_ = np.clip((franja - dist[mal]) / (franja * .35), 0, 1)[:, None]; at_img[yy[mal], xx[mal]] = colp[mal] * (1 - k_) + nuevo * k_
# («filete_mm»: ribete de la pintura de fábrica que quedó del lado del plástico; se oscurece con el plástico vecino para que no salga blanco al repintar)
if F.get("filete_mm"):
    otros = [k for k in range(-1, K) if k < 0 or campos[k][0].split(".")[0] in ("plastico", "oscuro", "negro_brillo", "asiento")]
    q = np.isin(lab[tt], otros); cl = at_img[yy, xx]; clara = cl.mean(1) > F.get("filete_luz", .3); d_ = cKDTree(borde).query(pp, distance_upper_bound=.04, workers=-1)[0]
    mal = np.flatnonzero(q & clara & (d_ < F["filete_mm"] / 1000)); ok = np.flatnonzero(q & ~clara & (d_ < .04))
    if len(mal) and len(ok):
        ii = cKDTree(pp[ok]).query(pp[mal], k=4, workers=-1)[1]; at_img[yy[mal], xx[mal]] = cl[ok][ii].mean(1)
# («tinte» de una zona: lente de color sin luz propia en la textura; conserva su claroscuro)
for k, z in zip([k for k in range(K) if k != KP], zonas):
    if "tinte" in z:
        q = lab[tt] == k; c_ = np.array([int(z["tinte"][i:i + 2], 16) / 255 for i in (1, 3, 5)]); l_ = at_img[yy[q], xx[q]].mean(1, keepdims=True)
        if q.any(): at_img[yy[q], xx[q]] = np.clip(c_ * np.clip(l_ / max(float(np.median(l_)), .05), .45, 1.5), 0, 1)
# («calcas_texel»: dentro de la pintura, lo oscuro («luz_max») y lo de color («sat_min») es calca y no se repinta; filo claro de
# «filo_mm» alrededor de las letras para que se lean sobre cualquier color)
CALCA = None
if F.get("calcas_texel"):
    CALCA = np.zeros((WA, WA), np.float32); c_ = at_img[yy, xx].copy(); hexa = lambda h_: np.array([int(h_[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)
    for z in F["calcas_texel"]:
        d_ = cKDTree(borde).query(pp, distance_upper_bound=.04, workers=-1)[0]; den = es_p & (forma_(pp, z) > 0)
        l_, sa_ = c_.mean(1), (c_.max(1) - c_.min(1)) / np.maximum(c_.max(1), .05); osc = np.zeros((WA, WA), np.float32); nar = osc.copy()
        osc[yy, xx] = den & (l_ < z["luz_max"]) & (d_ > z.get("borde_mm", 5) / 1000); nar[yy, xx] = den & (sa_ > z.get("sat_min", 9)) & (l_ > .25)
        for m_ in (osc, nar):     # (motas fuera)
            lb, n_ = nd.label(m_ > 0); a_ = np.bincount(lb.ravel()); m_[(a_ < z.get("mota_px", 60))[lb]] = 0
        nar = nd.binary_fill_holes(nd.binary_closing(np.pad(nar, 12), iterations=6))[12:-12, 12:-12].astype(np.float32) * np.where(osc > 0, 0, 1)
        px = lo / 1000; osc = nd.gaussian_filter(osc, .7); nar = nd.gaussian_filter(nar, .9); halo = np.clip((z.get("filo_mm", 1.2) * px + .5 - nd.distance_transform_edt(osc < .5)), 0, 1) * (osc.max() > 0)
        pinta = lambda im, a, c: im * (1 - a[..., None]) + c * a[..., None]
        at_img = np.where((halo > 0)[..., None], hexa(z.get("filo", "#b9bdc2")), at_img); at_img = pinta(at_img, np.clip(nd.grey_dilation(nar, 3), 0, 1), hexa(z.get("naranja", "#f05a0a"))); at_img = pinta(at_img, osc, hexa(z.get("letra", "#121315")))
        CALCA = np.maximum.reduce([CALCA, osc, nar, halo])
lleno = dueno >= 0
iy, ix = nd.distance_transform_edt(~lleno, return_distances=False, return_indices=True)
at_img = at_img[iy, ix]; PINTE = PINT[iy, ix]                    # (fuera de las islas, el píxel más cercano: sin vetas en las costuras)
lum = np.clip(at_img, 0, 1) ** 2.2 @ np.array([.2126, .7152, .0722], np.float32); lg = np.sqrt(lum); w = PINTE.astype(np.float32)
medio = nd.gaussian_filter(lg * w, 24) / np.maximum(nd.gaussian_filter(w, 24), 1e-3)
sombra = np.clip((lg + .06) / (medio + .06), .5, 1.2) ** 1.4
sombra = 1 + (sombra - 1) * F["pintura"].get("claroscuro", 1) if "claroscuro" in F["pintura"] else sombra
sombra = np.where(PINTE, np.clip(sombra, .4, 1.25), 1)
# (las manchas negras grandes que quedan dentro de un nodo pintado no existen: ese borde es corte de malla)
ref = np.median(at_img[PINT], axis=0)
mk = np.zeros((WA, WA, 3), np.uint8); mk[..., 0] = PINTE * 255 if CALCA is None else PINTE * 255 * (1 - CALCA); mk[..., 1] = np.clip(sombra / 2 * 255, 0, 255)
color_img = Image.fromarray((np.clip(at_img, 0, 1) * 255).astype(np.uint8)); masc_img = Image.fromarray(mk)
if F.get("atlas_mascara"): masc_img = masc_img.resize((F["atlas_mascara"],) * 2, Image.BOX)


def webp(im, q):
    s = io.BytesIO(); im.save(s, "WEBP", quality=q, method=6); return s.getvalue()


bc, bm = webp(color_img, F.get("calidad", 84)), webp(masc_img, 80)
if A.vista: os.makedirs(A.vista, exist_ok=True); color_img.resize((1024, 1024)).save(os.path.join(A.vista, "atlas.jpg")); masc_img.resize((1024, 1024)).save(os.path.join(A.vista, "mascara.png"))

# ---------- 6. escritura (mismo formato que armar_textura.py)
marca("paso 6")
datos = bytearray(); vistas, accs, ms, nodos = [], [], [], []


def agregar(arr, comp, tipo, obj, paso=None, minmax=False, norm=False):
    while len(datos) % 4: datos.append(0)
    off = len(datos); c = arr.shape[1] if arr.ndim > 1 else 1
    if paso: r = np.zeros((arr.shape[0], paso // arr.itemsize), arr.dtype); r[:, :c] = arr; datos.extend(r.tobytes())
    else: datos.extend(arr.tobytes())
    bv = {"buffer": 0, "byteOffset": off, "byteLength": len(datos) - off, "target": obj}
    if paso: bv["byteStride"] = paso
    vistas.append(bv); a = {"bufferView": len(vistas) - 1, "componentType": comp, "count": int(arr.shape[0]), "type": tipo}
    if norm: a["normalized"] = True
    if minmax: a["min"] = arr.min(0).astype(int).tolist(); a["max"] = arr.max(0).astype(int).tolist()
    accs.append(a); return len(accs) - 1


por_nodo = {}; ext = {}
for k in range(-1, K):
    nm, ex = ("plastico.piezas", F.get("resto")) if k < 0 else (campos[k][0], campos[k][2])
    if (lab == k).any(): por_nodo.setdefault(nm, []).append(k); ext.setdefault(nm, ex)
cuadre = []
for nm in sorted(por_nodo):
    ts = T[np.isin(lab, por_nodo[nm])]; partes = np.array_split(np.arange(len(ts)), int(np.ceil(len(ts) / 30000)))
    if len(partes) > 1:   # (trozos de x parecida: así cada uno reúsa sus vértices)
        o = np.argsort(V[ts][:, :, 0].mean(1)); partes = [o[q] for q in partes]
    for j, q in enumerate(partes):
        t = ts[q]; us, t2 = np.unique(t, return_inverse=True); t2 = t2.reshape(-1, 3); pos, nor, uv = V[us, :3], V[us, 3:6], V[us, 6:8]
        ex = dict(ext[nm] or {})
        centro = (pos.min(0) + pos.max(0)) / 2
        if ex.get("rueda"): cx, cy, _ = EJES[ex["rueda"]]; centro = np.array([cx, cy, centro[2]])     # (la traslación queda en el eje de la rueda; las ruedas no giran en el visor)
        esc = float(abs(pos - centro).max()); qp = np.clip(np.round((pos - centro) / esc * 32767), -32767, 32767).astype(np.int16)
        nn = nor / np.maximum(np.linalg.norm(nor, axis=1, keepdims=True), 1e-9)
        ip = agregar(qp, 5122, "VEC3", 34962, 8, True, True); inn = agregar(np.round(nn * 127).astype(np.int8), 5120, "VEC3", 34962, 4, False, True)
        iu = agregar(np.clip(np.round(uv * 65535), 0, 65535).astype(np.uint16), 5123, "VEC2", 34962, None, False, True); ii = agregar(t2.reshape(-1).astype(np.uint16), 5123, "SCALAR", 34963)
        n2 = nm if j == 0 else f"{nm}_{j + 1}"
        ms.append({"name": n2, "primitives": [{"attributes": {"POSITION": ip, "NORMAL": inn, "TEXCOORD_0": iu}, "indices": ii, "material": 0}]})
        nd_ = {"name": n2, "mesh": len(ms) - 1, "translation": [round(float(v), 5) for v in centro], "scale": [round(esc, 5)] * 3}
        if j: ex.pop("placa", None)
        if j == 0 and nm == "plastico.piezas" and F.get("placa"): ex["placa"] = F["placa"]
        if ex: nd_["extras"] = ex
        nodos.append(nd_); cuadre.append((n2, len(t)))
# piezas internas de Rayos X (extras.interno) de otro GLB del visor con la misma distancia entre ejes: van tal cual, sin textura
if F.get("internos_de"):
    d = open(os.path.join(os.path.dirname(os.path.abspath(A.ficha)), F["internos_de"]), "rb").read(); n = struct.unpack("<I", d[12:16])[0]; gi = json.loads(d[20:20 + n]); bi = 28 + n
    def pasar(i):
        a = dict(gi["accessors"][i]); v = dict(gi["bufferViews"][a["bufferView"]]); o = bi + v.get("byteOffset", 0)
        while len(datos) % 4: datos.append(0)
        v["buffer"], v["byteOffset"] = 0, len(datos); datos.extend(d[o:o + v["byteLength"]]); vistas.append(v); a["bufferView"] = len(vistas) - 1; accs.append(a); return len(accs) - 1
    for nn_ in gi["nodes"]:
        if not (nn_.get("extras") or {}).get("interno"): continue
        p_ = gi["meshes"][nn_["mesh"]]["primitives"][0]
        ms.append({"name": nn_["name"], "primitives": [{"attributes": {k: pasar(i) for k, i in p_["attributes"].items()}, "indices": pasar(p_["indices"])}]})
        nodos.append({**{k: v for k, v in nn_.items() if k not in ("mesh", "children")}, "mesh": len(ms) - 1})
imgs = []
for bts in (bc, bm):
    while len(datos) % 4: datos.append(0)
    vistas.append({"buffer": 0, "byteOffset": len(datos), "byteLength": len(bts)}); datos.extend(bts); imgs.append({"bufferView": len(vistas) - 1, "mimeType": "image/webp"})
while len(datos) % 4: datos.append(0)
G = {"asset": {"version": "2.0", "generator": "TallerYa textura pintable sin etiquetas"}, "extensionsUsed": ["KHR_mesh_quantization", "EXT_texture_webp"], "extensionsRequired": ["KHR_mesh_quantization", "EXT_texture_webp"],
     "scene": 0, "scenes": [{"nodes": list(range(len(nodos))), "extras": {"modelo_completo": True, "textura": {"color": 0, "mascara": 1, "fabrica": "#%02x%02x%02x" % tuple(int(round(v * 255)) for v in ref)}}}],
     "nodes": nodos, "meshes": ms, "accessors": accs, "bufferViews": vistas, "buffers": [{"byteLength": len(datos)}], "images": imgs, "samplers": [{"magFilter": 9729, "minFilter": 9987, "wrapS": 33071, "wrapT": 33071}],
     "textures": [{"sampler": 0, "extensions": {"EXT_texture_webp": {"source": i}}} for i in (0, 1)],
     "materials": [{"name": "textura", "doubleSided": True, "pbrMetallicRoughness": {"baseColorTexture": {"index": 0}, "metallicFactor": 0, "roughnessFactor": .5}, "extras": {"mascara": 1}}]}
js = json.dumps(G, separators=(",", ":"), ensure_ascii=False).encode(); js += b" " * (-len(js) % 4)
glb = struct.pack("<III", 0x46546C67, 2, 28 + len(js) + len(datos)) + struct.pack("<II", len(js), 0x4E4F534A) + js + struct.pack("<II", len(datos), 0x004E4942) + bytes(datos)
open(A.salida, "wb").write(glb)
print(f"{A.salida}: {len(glb) / 1e6:.2f} MB, color {len(bc) // 1000} KB, máscara {len(bm) // 1000} KB, fábrica", G["scenes"][0]["extras"]["textura"]["fabrica"])
print("nodos:", ", ".join(f"{n}({t})" for n, t in cuadre))
marca("fin")
