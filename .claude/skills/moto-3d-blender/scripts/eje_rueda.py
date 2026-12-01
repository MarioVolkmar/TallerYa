# Eje real de una rueda de Tripo y cuánto «bambolea» al girar sobre un eje dado (sin scipy).
# Una superficie de revolución tiene el mismo perfil (radio máximo por altura a lo largo del eje) en todos los sectores;
# una rueda ladeada que gira sobre z muestra perfiles corridos de un sector a otro: eso es lo que se ve cabecear.
import numpy as np

def _base(n):
    a = np.array([1.0, 0, 0]) if abs(n[0]) < 0.9 else np.array([0, 1.0, 0])
    u = np.cross(n, a); u /= np.linalg.norm(u); return u, np.cross(n, u)

def _centro(u_, v_, r, nsec=48):
    """Centro del borde exterior en el plano (u, v): punto más lejano por sector y ajuste de círculo robusto."""
    c = np.zeros(2)
    for _ in range(3):
        a = np.arctan2(v_ - c[1], u_ - c[0]); rr = np.hypot(u_ - c[0], v_ - c[1]); s = ((a + np.pi) / (2 * np.pi) * nsec).astype(int) % nsec
        o = np.lexsort((rr, s)); ult = o[np.r_[s[o][1:] != s[o][:-1], True]]; q = np.c_[u_[ult], v_[ult]]
        ok = np.ones(len(q), bool)
        for _ in range(3):
            A = np.c_[2 * q[ok, 0], 2 * q[ok, 1], np.ones(ok.sum())]; k3 = np.linalg.lstsq(A, (q[ok] ** 2).sum(1), rcond=None)[0]
            R = np.sqrt(k3[2] + k3[0] ** 2 + k3[1] ** 2); res = np.abs(np.hypot(q[:, 0] - k3[0], q[:, 1] - k3[1]) - R)
            ok = res < max(0.003, 2.5 * np.median(res))
        c = k3[:2]
    return c

def bamboleo(pos, n, c0, nsec=24, paso=0.004, con_centro=False):
    """mm medios que se corre el perfil de la rueda entre sectores al girar sobre el eje n (centro recalculado en su plano)."""
    n = n / np.linalg.norm(n); u, v = _base(n); d = pos - c0
    h = d @ n; pu, pv = d @ u, d @ v; c = _centro(pu, pv, None)
    pu, pv = pu - c[0], pv - c[1]; r = np.hypot(pu, pv); a = np.arctan2(pv, pu)
    s = ((a + np.pi) / (2 * np.pi) * nsec).astype(int) % nsec; b = np.floor((h - h.min()) / paso).astype(int); nb = b.max() + 1
    M = np.full(nsec * nb, -1.0); np.maximum.at(M, s * nb + b, r); M = M.reshape(nsec, nb); M[M < 0] = np.nan
    llenas = np.isfinite(M).mean(0) > 0.8  # alturas presentes en casi todos los sectores
    w = 1e9 if not llenas.any() else float(np.nanmedian(np.abs(M[:, llenas] - np.nanmedian(M[:, llenas], 0)), 0).mean() * 1000)
    return (w, c0 + c[0] * u + c[1] * v) if con_centro else w

def mejor_eje(pos, c0):
    """(dirección, centro en el eje, bamboleo con ella, bamboleo sobre z): la dirección (cerca de +z) que minimiza el bamboleo: búsqueda en rejilla de grueso a fino (±7°)."""
    rng = np.random.default_rng(0); p = pos if len(pos) < 8000 else pos[rng.choice(len(pos), 8000, replace=False)]
    def dir_(ax, ay):
        t, f = np.radians(ax), np.radians(ay); n = np.array([np.sin(t), np.sin(f), 1.0]); return n / np.linalg.norm(n)
    best = (bamboleo(p, dir_(0, 0), c0), 0.0, 0.0)
    for rango, paso in ((6, 1.5), (1.5, 0.3), (0.3, 0.1)):
        cx, cy = best[1], best[2]
        for ax in np.arange(cx - rango, cx + rango + 1e-9, paso):
            for ay in np.arange(cy - rango, cy + rango + 1e-9, paso):
                w = bamboleo(p, dir_(ax, ay), c0)
                if w < best[0]: best = (w, ax, ay)
    n = dir_(best[1], best[2]); _, cen = bamboleo(p, n, c0, con_centro=True)
    return n, cen, best[0], bamboleo(p, np.array([0, 0, 1.0]), c0)

def plano_sectores(pos, eje_xy, nsec=36, banda=(0.75, 0.98)):
    """Eje real robusto: por sector, el punto medio del ancho (percentiles 3-97 % de z) en la banda exterior; plano
    ajustado a esos puntos con rechazo de sectores raros (huecos, restos). Cada sector pesa igual (el PCA de la malla
    entera se sesga hacia donde Tripo dejó más material). Devuelve (normal +z, centro 3D, inclinación °, residuo mm, sectores usados)."""
    e = np.asarray(eje_xy, float); d = pos[:, :2] - e; r = np.hypot(d[:, 0], d[:, 1]); R = np.percentile(r, 99)
    a = np.arctan2(d[:, 1], d[:, 0]); s = ((a + np.pi) / (2 * np.pi) * nsec).astype(int) % nsec
    sel = (r > banda[0] * R) & (r < banda[1] * R); q = []
    for k in range(nsec):
        z = pos[sel & (s == k), 2]
        if len(z) < 8: continue
        xy = pos[sel & (s == k), :2].mean(0); q.append([xy[0], xy[1], (np.percentile(z, 3) + np.percentile(z, 97)) / 2])
    q = np.array(q); ok = np.ones(len(q), bool)
    for _ in range(4):
        A = np.c_[q[ok, 0], q[ok, 1], np.ones(ok.sum())]; k3 = np.linalg.lstsq(A, q[ok, 2], rcond=None)[0]
        res = np.abs(q[:, 2] - np.c_[q[:, 0], q[:, 1], np.ones(len(q))] @ k3); ok = res < max(0.002, 2.5 * np.median(res[ok]))
    n = np.array([-k3[0], -k3[1], 1.0]); n /= np.linalg.norm(n); c = np.array([e[0], e[1], k3[0] * e[0] + k3[1] * e[1] + k3[2]])
    return n, c, float(np.degrees(np.arccos(n[2]))), float(np.median(res[ok]) * 1000), int(ok.sum())
