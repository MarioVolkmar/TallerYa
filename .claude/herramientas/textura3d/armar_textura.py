# Piloto «textura pintable» (30-nov-2026): arma el GLB del visor desde el Tripo CON TEXTURA.
#   python -I armar_textura.py <tripo_simplificado.glb> <glb_actual_del_visor.glb> <salida.glb> [--atlas 2048] [--calidad 82] [--vista carpeta]
# Entrada 1: el GLB de Tripo con textura, ya pasado por `npx gltf-transform weld` y `simplify` (conserva UV y las 75 partes).
# Entrada 2: el GLB «modelo completo» que ya usa el visor (mismas superficies, etiquetadas): de él se heredan el nodo
#            «material.pieza» de cada triángulo (por cercanía) y sus extras (ruedas, luces, placa, acabados).
# Salida: nodos «material.pieza» con POSITION int16, NORMAL int8 y TEXCOORD_0 uint16; un atlas de color WebP y una
#         máscara WebP (R = dónde va la pintura de Personalizar, G = claroscuro / 2). La geometría de Tripo no se toca.
import sys, os, io, json, struct, argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ap = argparse.ArgumentParser()
ap.add_argument("tripo"); ap.add_argument("actual"); ap.add_argument("salida")
ap.add_argument("--atlas", type=int, default=2048); ap.add_argument("--calidad", type=int, default=82)
ap.add_argument("--vista", default=""); ap.add_argument("--quitar", default="0")  # partes de Tripo marcadas «Quitar»
ap.add_argument("--ejes", type=float, default=1.35)
# (ruedas y otras partes a la vista: se toman de un GLB simplificado más fino; con el simplificado fuerte el borde
# entre rin y llanta salía en dientes de sierra, porque las islas de UV de Tripo son muy pequeñas)
ap.add_argument("--fino", default=""); ap.add_argument("--partes-finas", default="")
A = ap.parse_args()

TIPOS = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
COMP = {"SCALAR": 1, "VEC2": 2, "VEC3": 3}
def leer(ruta):
    b = open(ruta, "rb").read(); n = struct.unpack("<I", b[12:16])[0]
    return json.loads(b[20:20 + n]), b, 20 + n + 8
def atributo(g, b, base, i):
    a = g["accessors"][i]; bv = g["bufferViews"][a["bufferView"]]; T = TIPOS[a["componentType"]]; c = COMP[a["type"]]
    tam = np.dtype(T).itemsize; paso = bv.get("byteStride", tam * c)
    arr = np.ndarray((a["count"], c), T, buffer=b, offset=base + bv.get("byteOffset", 0) + a.get("byteOffset", 0), strides=(paso, tam)).astype(np.float64)
    if a.get("normalized"): arr /= {np.int16: 32767, np.int8: 127, np.uint16: 65535, np.uint8: 255}[T]
    return arr

# ---------- 1. Tripo con textura: partes con posición, normal, UV, índices e imagen
quitar = {int(x) for x in A.quitar.split(",") if x != ""}
finas = {int(x) for x in A.partes_finas.split(",") if x != ""}
partes = {}
for archivo, es_fino in ((A.tripo, False), (A.fino, True)):
  if not archivo: continue
  g, b, base = leer(archivo)
  for n in g["nodes"]:
    if "mesh" not in n: continue
    k = int(n["name"].rsplit("_", 1)[1])
    if (k in finas) != es_fino and A.fino: continue
    pr = g["meshes"][n["mesh"]]["primitives"][0]; at = pr["attributes"]
    img = g["images"][g["textures"][g["materials"][pr["material"]]["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]]
    bv = g["bufferViews"][img["bufferView"]]; o = base + bv.get("byteOffset", 0)
    partes[k] = {"pos": atributo(g, b, base, at["POSITION"]), "nor": atributo(g, b, base, at["NORMAL"]), "uv": atributo(g, b, base, at["TEXCOORD_0"]),
                   "idx": atributo(g, b, base, pr["indices"]).astype(np.int64).reshape(-1, 3), "img": Image.open(io.BytesIO(b[o:o + bv["byteLength"]])).convert("RGB")}

# ---------- 2. GLB actual del visor: puntos etiquetados con su nodo (sin las piezas internas de Rayos X)
ga, ba, basea = leer(A.actual)
nodos_act, pts, etq = [], [], []
for n in ga["nodes"]:
    if "mesh" not in n or n.get("extras", {}).get("interno"): continue
    pr = ga["meshes"][n["mesh"]]["primitives"][0]
    p = atributo(ga, ba, basea, pr["attributes"]["POSITION"]) * np.array(n.get("scale", [1, 1, 1])) + np.array(n.get("translation", [0, 0, 0]))
    i = atributo(ga, ba, basea, pr["indices"]).astype(np.int64).reshape(-1, 3)
    c = p[i].mean(1); todo = np.vstack([c, p])
    nodos_act.append(n); pts.append(todo); etq.append(np.full(len(todo), len(nodos_act) - 1))
pts = np.vstack(pts); etq = np.concatenate(etq)

# ---------- 3. Tripo -> ejes del visor (x adelante, y arriba). Escala por la distancia entre ejes de las llantas del GLB actual.
def centro_de(nombre):
    n = next(n for n in nodos_act if n["name"] == nombre); return np.array(n["translation"])
ct, cd = centro_de("caucho.llanta_tras"), centro_de("caucho.llanta_del")
todo = np.vstack([p["pos"] for k, p in partes.items() if k not in quitar])
# (llantas de Tripo: las dos partes más delgadas y redondas se hallan por cercanía tras probar las 4 orientaciones posibles)
CELDA = 0.02
def rejilla(P):
    q = np.floor(P / CELDA).astype(np.int64); d = {}
    orden = np.lexsort(q.T[::-1]); qs = q[orden]; corte = np.flatnonzero(np.any(np.diff(qs, axis=0) != 0, axis=1)) + 1
    for tr in np.split(orden, corte): d[tuple(q[tr[0]])] = tr
    return d
REJ = rejilla(pts)
VEC = [(i, j, k) for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)]
def cercano(Q):
    """Para cada punto: (distancia, etiqueta) del punto etiquetado más cercano (hasta ~2 celdas; si no hay, inf)."""
    q = np.floor(Q / CELDA).astype(np.int64); dist = np.full(len(Q), np.inf); et = -np.ones(len(Q), np.int64)
    orden = np.lexsort(q.T[::-1]); qs = q[orden]; corte = np.flatnonzero(np.any(np.diff(qs, axis=0) != 0, axis=1)) + 1
    for tr in np.split(orden, corte):
        c = q[tr[0]]; cand = [REJ[t] for v in VEC if (t := (c[0] + v[0], c[1] + v[1], c[2] + v[2])) in REJ]
        if not cand: continue
        cand = np.concatenate(cand); d = np.linalg.norm(Q[tr][:, None, :] - pts[cand][None, :, :], axis=2)
        j = d.argmin(1); dist[tr] = d[np.arange(len(tr)), j]; et[tr] = etq[cand[j]]
    return dist, et
mejor = None
ext = todo.max(0) - todo.min(0)
for largo in (2, 0):                       # eje de Tripo que va a lo largo de la moto
    ancho = 2 - largo
    for sx in (1, -1):
        for sz in (1, -1):
            escala = (pts[:, 0].max() - pts[:, 0].min()) / ext[largo]
            def T(p, largo=largo, ancho=ancho, sx=sx, sz=sz, escala=escala):
                x = sx * (p[:, largo] - (todo[:, largo].max() + todo[:, largo].min()) / 2) * escala + (pts[:, 0].max() + pts[:, 0].min()) / 2
                y = (p[:, 1] - todo[:, 1].min()) * escala + pts[:, 1].min()
                z = sz * (p[:, ancho] - (todo[:, ancho].max() + todo[:, ancho].min()) / 2) * escala + (pts[:, 2].max() + pts[:, 2].min()) / 2
                return np.stack([x, y, z], 1)
            muestra = todo[:: max(1, len(todo) // 4000)]
            d, _ = cercano(T(muestra)); costo = np.minimum(d, 0.05).mean()
            if mejor is None or costo < mejor[0]: mejor = (costo, T, largo, sx, sz)
costo, T, largo, sx, sz = mejor
det = np.linalg.det(np.array([[sx if largo == 0 else 0, 0, sx if largo == 2 else 0], [0, 1, 0], [sz if largo == 2 else 0, 0, sz if largo == 0 else 0]]))
espejo = det < 0
print(f"orientación: largo=eje {largo}, sx={sx}, sz={sz}, espejo={espejo}, error medio {costo*1000:.1f} mm")
def Tn(nn):
    out = np.stack([sx * nn[:, largo], nn[:, 1], sz * nn[:, 2 - largo]], 1); return out

# ---------- 4. Cada triángulo hereda el nodo del GLB actual más cercano; voto de vecinos para limpiar bordes
RENOMBRAR = {"pintura.borde_faro_1": "pintura.piezas", "pintura.borde_faro_2": "pintura.piezas", "plastico.borde_faro_2": "plastico.piezas",
             "plastico.portaplaca": "plastico.soporte_placa", "plastico.restos_rueda_del": "plastico.guardabarros_del"}
nombre_de = [RENOMBRAR.get(n["name"], n["name"]) for n in nodos_act]
nombres = sorted(set(nombre_de)); cod = {n: i for i, n in enumerate(nombres)}
cod_de = np.array([cod[n] for n in nombre_de])
grupos = {}   # nombre -> lista de (parte, selección de triángulos)
lejos = 0
for k, p in partes.items():
    if k in quitar: continue
    p["pos"] = T(p["pos"]); p["nor"] = Tn(p["nor"])
    if espejo: p["idx"] = p["idx"][:, [0, 2, 1]]
    c = p["pos"][p["idx"]].mean(1); d, e = cercano(c)
    lab = np.where(e >= 0, cod_de[np.maximum(e, 0)], -1)
    # voto por vecinos (triángulos que comparten vértice soldado por posición)
    _, vid = np.unique(np.round(p["pos"], 5), axis=0, return_inverse=True); tv = vid[p["idx"]]
    for _ in range(3):
        votos = np.zeros((vid.max() + 1, len(nombres) + 1), np.int32)
        for j in range(3): np.add.at(votos, (tv[:, j], lab + 1), 1)
        vt = votos[tv[:, 0]] + votos[tv[:, 1]] + votos[tv[:, 2]]; vt[:, 0] = 0
        nuevo = vt.argmax(1) - 1; lab = np.where(vt.max(1) > 0, nuevo, lab)
    # (parte casi entera de un nodo: toda al nodo; evita motas en piezas de un solo material)
    val, cnt = np.unique(lab, return_counts=True)
    if cnt.max() > 0.93 * len(lab): lab[:] = val[cnt.argmax()]
    lejos += int((lab < 0).sum()); p["lab"] = lab
    for v in np.unique(lab):
        if v >= 0: grupos.setdefault(nombres[v], []).append((k, lab == v))
print(f"triángulos sin nodo cercano (se quitan): {lejos}")

# ---------- 5. Atlas: cada textura de parte en su casilla (potencias de dos, de mayor a menor), con borde repetido
W = A.atlas
tam_total = sum(p["img"].size[0] ** 2 for k, p in partes.items() if k not in quitar)
f = 1.0
while tam_total * f * f > W * W: f /= 2
orden = sorted((k for k in partes if k not in quitar), key=lambda k: -partes[k]["img"].size[0])
atlas = Image.new("RGB", (W, W)); B = 2
libres = [(0, 0, W)]   # casillas cuadradas libres (x, y, lado)
for k in orden:
    p = partes[k]; s = max(8, int(p["img"].size[0] * f))
    libres.sort(key=lambda c: (c[2], c[1], c[0]))
    i = next(i for i, c in enumerate(libres) if c[2] >= s); x, y, l = libres.pop(i)
    while l > s:
        l //= 2; libres += [(x + l, y, l), (x, y + l, l), (x + l, y + l, l)]
    im = p["img"].resize((s - 2 * B, s - 2 * B), Image.LANCZOS)
    cas = im.resize((s, s), Image.NEAREST)  # relleno
    a = np.asarray(im); c = np.pad(a, ((B, B), (B, B), (0, 0)), mode="edge")
    atlas.paste(Image.fromarray(c), (x, y))
    uv = np.clip(p["uv"], 0, 1)
    p["uv2"] = np.stack([(x + B + uv[:, 0] * (s - 2 * B)) / W, (y + B + uv[:, 1] * (s - 2 * B)) / W], 1)
    p["casilla"] = (x, y, s)

# ---------- 6. Máscara de pintura: triángulos de nodos «pintura» ∧ píxel del color de la carrocería (calcas, negros y luces fuera)
SS = 2  # (se dibuja al doble y se reduce: bordes suaves)
def islas(es_pintura):
    im = Image.new("L", (W * SS, W * SS), 0); dib = ImageDraw.Draw(im)
    for nombre, lst in grupos.items():
        if nombre.startswith("pintura.") != es_pintura: continue
        for k, sel in lst:
            for t in partes[k]["uv2"][partes[k]["idx"][sel]] * W * SS: dib.polygon([tuple(v) for v in t], fill=255, outline=255)
    return im.resize((W, W), Image.BOX)
pint_im = islas(True); pint = np.asarray(pint_im).astype(np.float32) / 255
# (la pintura se ensancha 4 px fuera de sus islas de UV, sin pisar las de otras piezas: en las costuras el filtrado de
# la textura toma píxeles de fuera de la isla y, sin esto, asomaba el color horneado como vetas)
otros = np.asarray(islas(False)).astype(np.float32) / 255
pint_ancho = np.maximum(pint, (np.asarray(pint_im.filter(ImageFilter.MaxFilter(9))).astype(np.float32) / 255) * (otros < 0.5))
rgb = np.asarray(atlas).astype(np.float32) / 255
lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
lum = lin @ np.array([0.2126, 0.7152, 0.0722], np.float32)
mx, mn = rgb.max(2), rgb.min(2); sat = (mx - mn) / np.maximum(mx, 1e-3)
dentro = pint > 0.5
# color de la carrocería: mediana de los píxeles pintados (en sRGB); la calca es lo que se aparta de él
ref = np.median(rgb[dentro], axis=0); ref_lum = float(np.median(lum[dentro]))
dist = np.linalg.norm(rgb - ref, axis=2)
print("color de carrocería (sRGB)", np.round(ref * 255).astype(int).tolist(), "luminancia", round(ref_lum, 4), "píxeles pintura", int(dentro.sum()))
INFO = {"ref": ref, "ref_lum": ref_lum, "dist": dist, "sat": sat, "lum": lum, "pint": pint, "pint_ancho": pint_ancho, "rgb": rgb, "casillas": [partes[k]["casilla"] for k in orden]}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mascara_regla.py"), encoding="utf-8").read())
mascara, sombra = regla(INFO)   # mascara 0..1, sombra = claroscuro (1 = tono medio)
mk = np.zeros((W, W, 3), np.uint8)
mk[..., 0] = np.clip(mascara * 255, 0, 255); mk[..., 1] = np.clip(sombra / 2 * 255, 0, 255)
mascara_img = Image.fromarray(mk).resize((W // 2, W // 2), Image.BOX)   # (la máscara va a la mitad: pesa poco y sus bordes ya son suaves)

def webp(im, calidad, **k):
    o = io.BytesIO(); im.save(o, "WEBP", quality=calidad, method=6, **k); return o.getvalue()
img_color = webp(atlas, A.calidad); img_masc = webp(mascara_img, 80)
if A.vista:
    os.makedirs(A.vista, exist_ok=True)
    atlas.resize((1024, 1024)).save(os.path.join(A.vista, "atlas.jpg"), quality=80)
    Image.fromarray(mk).resize((1024, 1024)).save(os.path.join(A.vista, "mascara.png"))
    ver = (rgb * (1 - mascara[..., None]) + np.array([1, 0, 1]) * sombra[..., None].clip(0, 1) * mascara[..., None])
    Image.fromarray((ver * 255).astype(np.uint8)).resize((1024, 1024)).save(os.path.join(A.vista, "atlas_mascara.jpg"), quality=80)

# ---------- 7. Nodos y escritura
ext_de = {}
for n in nodos_act:
    nm = RENOMBRAR.get(n["name"], n["name"])
    if n["name"] != nm and nm in ext_de: continue
    e = {k: v for k, v in n.get("extras", {}).items() if k not in ("calcas_fabrica", "zonas", "eje", "tono")}
    if n["name"] == nm or nm not in ext_de: ext_de[nm] = e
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
tri_total = 0
for nombre in sorted(grupos):
    pos, nor, uv, idx, o = [], [], [], [], 0
    for k, sel in grupos[nombre]:
        p = partes[k]; t = p["idx"][sel]; u = np.unique(t); mapa = -np.ones(len(p["pos"]), np.int64); mapa[u] = np.arange(len(u))
        pos.append(p["pos"][u]); nor.append(p["nor"][u]); uv.append(p["uv2"][u]); idx.append(mapa[t] + o); o += len(u)
    pos, nor, uv, idx = np.vstack(pos), np.vstack(nor), np.vstack(uv), np.vstack(idx)
    trozos = [(pos, nor, uv, idx)]
    if len(pos) >= 65535:   # (índices uint16: un nodo muy grande se parte en dos por triángulos)
        trozos = []
        for mitad in np.array_split(np.arange(len(idx)), int(np.ceil(len(pos) / 60000))):
            t = idx[mitad]; u = np.unique(t); mapa = -np.ones(len(pos), np.int64); mapa[u] = np.arange(len(u))
            trozos.append((pos[u], nor[u], uv[u], mapa[t]))
    for j, (pos, nor, uv, idx) in enumerate(trozos):
        centro = (pos.min(0) + pos.max(0)) / 2; esc = float(np.abs(pos - centro).max()) or 1.0
        q = np.clip(np.round((pos - centro) / esc * 32767), -32767, 32767).astype(np.int16)
        nn = nor / np.maximum(np.linalg.norm(nor, axis=1, keepdims=True), 1e-9); qn = np.clip(np.round(nn * 127), -127, 127).astype(np.int8)
        qu = np.clip(np.round(uv * 65535), 0, 65535).astype(np.uint16)
        ip = agregar(q, 5122, "VEC3", 34962, paso=8, minmax=True, norm=True); inn = agregar(qn, 5120, "VEC3", 34962, paso=4, norm=True)
        iu = agregar(qu, 5123, "VEC2", 34962, norm=True); ii = agregar(idx.reshape(-1).astype(np.uint16), 5123, "SCALAR", 34963)
        nm = nombre if j == 0 else f"{nombre}_{j + 1}"
        ms.append({"name": nm, "primitives": [{"attributes": {"POSITION": ip, "NORMAL": inn, "TEXCOORD_0": iu}, "indices": ii, "material": 0}]})
        nd = {"name": nm, "mesh": len(ms) - 1, "translation": [round(float(v), 5) for v in centro], "scale": [round(esc, 5)] * 3}
        e = dict(ext_de.get(nombre, {}))
        if j and "placa" in e: del e["placa"]
        if e: nd["extras"] = e
        nodos.append(nd); tri_total += len(idx)
imgs = []
for bts in (img_color, img_masc):
    while len(datos) % 4: datos.append(0)
    vistas.append({"buffer": 0, "byteOffset": len(datos), "byteLength": len(bts)}); datos.extend(bts)
    imgs.append({"bufferView": len(vistas) - 1, "mimeType": "image/webp"})
while len(datos) % 4: datos.append(0)
G = {"asset": {"version": "2.0", "generator": "TallerYa textura pintable"},
     "extensionsUsed": ["KHR_mesh_quantization", "EXT_texture_webp"], "extensionsRequired": ["KHR_mesh_quantization", "EXT_texture_webp"],
     "scene": 0, "scenes": [{"nodes": list(range(len(nodos))), "extras": {"modelo_completo": True, "textura": {"color": 0, "mascara": 1,
        "fabrica": "#%02x%02x%02x" % tuple(int(round(v * 255)) for v in ref)}}}],
     "nodes": nodos, "meshes": ms, "accessors": accs, "bufferViews": vistas, "buffers": [{"byteLength": len(datos)}],
     "images": imgs, "samplers": [{"magFilter": 9729, "minFilter": 9987, "wrapS": 33071, "wrapT": 33071}],
     "textures": [{"sampler": 0, "extensions": {"EXT_texture_webp": {"source": 0}}}, {"sampler": 0, "extensions": {"EXT_texture_webp": {"source": 1}}}],
     "materials": [{"name": "textura", "doubleSided": True, "pbrMetallicRoughness": {"baseColorTexture": {"index": 0}, "metallicFactor": 0, "roughnessFactor": 0.5}, "extras": {"mascara": 1}}]}
js = json.dumps(G, separators=(",", ":"), ensure_ascii=False).encode(); js += b" " * (-len(js) % 4)
glb = struct.pack("<III", 0x46546C67, 2, 28 + len(js) + len(datos)) + struct.pack("<II", len(js), 0x4E4F534A) + js + struct.pack("<II", len(datos), 0x004E4942) + bytes(datos)
open(A.salida, "wb").write(glb)
print(f"{A.salida}: {len(glb)/1e6:.3f} MB ({tri_total} tri, {len(nodos)} nodos; color {len(img_color)/1e3:.0f} KB, máscara {len(img_masc)/1e3:.0f} KB)")
print("nodos:", ", ".join(f"{n['name']}({accs[ms[n['mesh']]['primitives'][0]['indices']]['count']//3})" for n in nodos))
