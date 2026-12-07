"""Ráster de triángulos 2D sin bucles: los píxeles de cada triángulo y el punto 3D interpolado (atlas y hoja de zonas)."""
import numpy as np


def rasterizar(u, T, P, lote=3000000, pesos=False):
    """u: 2D por vértice (px); T: triángulos; P: atributos por vértice. Devuelve (y, x, triángulo, atributos), en orden de triángulo. pesos=True agrega
    w1 y w2 (para interpolar después solo los píxeles que queden a la vista)."""
    q = u[T]; x0 = np.trunc(q[:, :, 0].min(1) - .5).astype(int); x1 = np.trunc(q[:, :, 0].max(1) + 1.5).astype(int)
    y0 = np.trunc(q[:, :, 1].min(1) - .5).astype(int); y1 = np.trunc(q[:, :, 1].max(1) + 1.5).astype(int)
    a, b, c = q[:, 0], q[:, 1], q[:, 2]; D = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (c[:, 0] - a[:, 0]) * (b[:, 1] - a[:, 1])
    n = (x1 - x0) * (y1 - y0) * (abs(D) >= 1e-9); ac = np.r_[0, np.cumsum(n)]; R = [[], [], [], [], []]; i = 0
    while i < len(T):
        j = max(i + 1, int(np.searchsorted(ac, ac[i] + lote, "right")) - 1); t = np.repeat(np.arange(i, j), n[i:j])
        if len(t):
            k = np.arange(len(t)) - (ac[t] - ac[i]); an = (x1 - x0)[t]; X = x0[t] + k % an + .5; Y = y0[t] + k // an + .5
            ax, ay = X - a[t, 0], Y - a[t, 1]
            w1 = (ax * (c[t, 1] - a[t, 1]) - (c[t, 0] - a[t, 0]) * ay) / D[t]; w2 = ((b[t, 0] - a[t, 0]) * ay - ax * (b[t, 1] - a[t, 1])) / D[t]
            m = (w1 >= -1e-3) & (w2 >= -1e-3) & (w1 + w2 <= 1.001); t, w1, w2 = t[m], w1[m, None], w2[m, None]
            for l, v in zip(R, (Y[m].astype(int), X[m].astype(int), t, P[T[t, 0]] * (1 - w1 - w2) + P[T[t, 1]] * w1 + P[T[t, 2]] * w2, np.c_[w1, w2] if pesos else t[:0])): l.append(v)
        i = j
    return tuple(np.concatenate(l) for l in (R if pesos else R[:4]))
