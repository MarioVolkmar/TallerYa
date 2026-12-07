"""Hoja de zonas (correr.py --sin-etiquetas --zonas carpeta): la textura vista de lado, frente, atrás y arriba, con rejilla en
metros del visor y el borde exacto de cada zona, sin Blender ni visor. Recortes: RECORTES="frente,-.3,.3,.7,1.1;izq,0,.5,.3,.8"
(vista,h0,h1,v0,v1 en metros; vistas: izq der frente atras arriba). Sin RECORTES salen las 5 enteras. LIMPIO=1: sin zonas."""
import os, colorsys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from raster import rasterizar

# vista: (eje horizontal, sentido en pantalla, eje vertical, eje de profundidad, sentido hacia la cámara). Los ejes rotulados
# son los de los polígonos de la ficha: lado x,y · frente/atras z,y (z + = izquierda de la moto) · arriba x,z.
VISTAS = {"izq": (0, -1, 1, 2, 1), "der": (0, 1, 1, 2, -1), "frente": (2, 1, 1, 0, 1), "atras": (2, -1, 1, 0, -1), "arriba": (0, 1, 2, 1, 1)}


def hacer(carpeta, F, zonas, campos, KP, P1, I1, PV, J, COL, SENT):
    os.makedirs(carpeta, exist_ok=True); limpio = os.environ.get("LIMPIO"); ancho = int(os.environ.get("ANCHO", "1000")); K = len(campos)
    FC = np.stack([c[1] for c in campos], 1); tono = [(np.array(colorsys.hsv_to_rgb((k * .381966) % 1, .95, 1)) * 255) for k in range(K)]
    pedidos = []
    for r in filter(None, os.environ.get("RECORTES", "").split(";")):
        v, *m = r.split(","); pedidos.append((v, *map(float, m)))
    if not pedidos:
        for v, (a, _, b, _, _) in VISTAS.items(): pedidos.append((v, P1[:, a].min() - .02, P1[:, a].max() + .02, P1[:, b].min() - .02, P1[:, b].max() + .02))
    def una(n_, v, h0, h1, v0, v1):
        a, sa, b, d, sd = VISTAS[v]; px = ancho / (h1 - h0); alto = int((v1 - v0) * px)
        izq = -h1 if sa < 0 else h0
        def z_buffer(P, T, attr, sent):
            u = np.c_[(sa * P[:, a] - izq) * px, (v1 - P[:, b]) * px]; q = u[T]; T = T[((q.max(1) > 0) & (q.min(1) < (ancho, alto))).all(1)]
            fn = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); T = T[fn[:, d] * sd * sent > 0]     # (solo las caras que miran a la cámara)
            y, x, t, z, w = rasterizar(u, T, sd * P[:, [d]], pesos=True)
            ok = (x >= 0) & (x < ancho) & (y >= 0) & (y < alto); o = np.flatnonzero(ok); o = o[np.argsort(z[o, 0], kind="stable")]
            gana = np.full((alto, ancho), -1); gana[y[o], x[o]] = o; m = gana >= 0; g = gana[m]; w1, w2 = w[g, :1], w[g, 1:]; t = T[t[g]]
            im = np.full((alto, ancho, attr.shape[1]), np.nan, np.float32); im[m] = attr[t[:, 0]] * (1 - w1 - w2) + attr[t[:, 1]] * w1 + attr[t[:, 2]] * w2; return im
        col = z_buffer(PV, J, COL, SENT); fondo = np.isnan(col[..., 0]); im = np.where(fondo[..., None], (.45, .6, .65), np.clip(np.nan_to_num(col), 0, 1) ** .7) * 255
        centros = []
        if not limpio:
            f = z_buffer(P1, I1, FC, 1); lab = np.full((alto, ancho), -1)
            for k in range(K): lab[f[..., k] > 0] = k
            orilla = nd.grey_erosion(lab, 3) != lab
            for k in np.unique(lab[lab >= 0]):
                m = lab == k; im[m] = im[m] * (.8 if k != KP else .75) + tono[k] * (.2 if k != KP else .25); im[(orilla & m)] = tono[k]
                l, n = nd.label(m)
                if n: j = np.bincount(l.ravel())[1:].argmax() + 1; yy, xx = np.nonzero(l == j); centros.append((k, xx.mean(), yy.mean()))
        I = Image.fromarray(im.astype(np.uint8)); D = ImageDraw.Draw(I, "RGBA"); paso = .1 if h1 - h0 > 1 else .05 if h1 - h0 > .5 else .02
        for m in np.arange(np.ceil(h0 / paso), h1 / paso) * paso:
            t = (sa * m - izq) * px; D.line((t, 0, t, alto), fill=(255, 0, 0, 90)); D.text((t + 2, 0), "%.2f" % m, fill=(255, 255, 0))
        for m in np.arange(np.ceil(v0 / paso), v1 / paso) * paso:
            t = (v1 - m) * px; D.line((0, t, ancho, t), fill=(255, 0, 0, 90)); D.text((2, t + 1), "%.2f" % m, fill=(255, 255, 0))
        for k, x, y in centros:
            nm = campos[k][0]; w = D.textlength(nm) / 2; D.rectangle((x - w - 2, y - 6, x + w + 2, y + 7), fill=(0, 0, 0, 170)); D.text((x - w, y - 6), nm, fill=tuple(int(q) for q in tono[k]))
        I.save(os.path.join(carpeta, "%02d_%s.jpg" % (n_, v)), quality=85)
    with ThreadPoolExecutor(6) as ex: list(ex.map(lambda q: una(q[0], *q[1]), enumerate(pedidos)))
