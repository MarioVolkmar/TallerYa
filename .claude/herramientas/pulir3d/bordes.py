"""Bordes de la pintura sin serrucho (30-nov). El corte de Tripo entre una pieza `pintura.*` y su vecina (plástico,
asiento, chasis, faro) sigue las aristas de los triángulos y queda en zigzag.
1. Se busca la polilínea de frontera (aristas entre una pieza pintada y otra) y se alisa a lo largo de sí misma
   (Laplaciano 1D sobre la superficie, puntas y cruces de tres piezas fijos): es la curva deseada.
2. Cada vértice cerca de la curva recibe su distancia con signo (+ del lado de la pintura).
3. Los triángulos de la franja se cortan por la línea de distancia cero (el punto de corte depende solo de la arista,
   así no se abren huecos) y cada parte pasa a la pieza de su lado. Mover los vértices no servía: los triángulos de
   Tripo son gruesos y se aplastaban. Solo agrega triángulos en la franja del borde.
Antes, limpiar_islas pasa las manchitas (< 12 cm²) a la pieza de alrededor. Orden en pulir.py: islas -> pulido ->
corte (cortar antes del pulido deja astillas que el Taubin tuerce y sus normales se marcan). Las luces no se tocan.
Uso: pulir.py ... --islas 0.0012 --bordes 20. Trampa al evaluar: dos capturas de la misma moto salen con luz algo
distinta; comparar siempre antes y después capturados seguidos."""
import numpy as np
from pulir import soldar, normales_cara

PINTADAS = {"pintura", "pintura2", "secundario"}
LUCES = {"luz", "luz_reflector", "stop", "ambar", "mica_dir", "reflector", "vidrio_oscuro", "pantalla"}  # (luces.py las trabaja aparte)


def _cerca(Q, A, B):
    """punto más cercano de cada Q (k,3) entre los segmentos A-B (m,3), por bloques; devuelve (dist, idx, t)"""
    D = np.full(len(Q), np.inf); IX = np.zeros(len(Q), int); T = np.zeros(len(Q))
    AB = B - A; L2 = np.maximum((AB * AB).sum(1), 1e-12)
    for i in range(0, len(Q), 1000):
        q = Q[i:i + 1000][:, None]
        t = np.clip(((q - A[None]) * AB[None]).sum(-1) / L2[None], 0, 1)
        d = np.linalg.norm(q - (A[None] + t[..., None] * AB[None]), axis=-1)
        j = d.argmin(1); r = np.arange(len(j))
        D[i:i + 1000] = d[r, j]; IX[i:i + 1000] = j; T[i:i + 1000] = t[r, j]
    return D, IX, T


def _reescribir(piezas, vivas, nuevas, quitar, et=None, ini=None):
    """quita las caras de quitar[i] y agrega nuevas[i] = [[(clave, pos, normal) x3], ...]; tira las caras degeneradas"""
    for i in vivas:
        if not nuevas[i] and not quitar[i]: continue
        p = piezas[i]
        keep = np.ones(len(p["I"]), bool); keep[quitar[i]] = False
        P = list(p["P"]); N = list(p["N"]) if p["N"] is not None else None
        mapa = {}; extra = []
        if et is not None and N is not None:
            # (los vértices que la pieza ya tiene se reusan: misma posición soldada y misma normal)
            for j in np.unique(p["I"][keep]):
                mapa.setdefault((("v", int(et[ini[i] + j])), tuple(np.round(p["N"][j] * 40).astype(int))), int(j))
        for t in nuevas[i]:
            if np.linalg.norm(np.cross(t[1][1] - t[0][1], t[2][1] - t[0][1])) < 1e-9: continue
            fila = []
            for (k, pos_, nrm) in t:
                k = (k[0], int(k[1])) if k[0] == "v" else k
                kk = (k, tuple(np.round(nrm / max(np.linalg.norm(nrm), 1e-9) * 40).astype(int)))
                if kk not in mapa:
                    mapa[kk] = len(P); P.append(pos_)
                    if N is not None: N.append(nrm / max(np.linalg.norm(nrm), 1e-9))
                fila.append(mapa[kk])
            extra.append(fila)
        I = p["I"][keep]
        if extra: I = np.vstack([I, np.array(extra, dtype=np.int64)])
        # (sin los vértices que quedaron sin cara: si no, el GLB pesa de más)
        P = np.array(P); N = np.array(N) if N is not None else None
        usados, inv = np.unique(I.ravel(), return_inverse=True)
        p["P"] = P[usados]; p["N"] = N[usados] if N is not None else None; p["I"] = inv.reshape(-1, 3)


def _malla(piezas):
    """soldadura común: V, et, ini, F, fp (pieza), fl (cara local), vivas"""
    for p in piezas:
        if len(p["I"]) == 0: p["I"] = np.zeros((0, 3), dtype=np.int64)
    vivas = [i for i, p in enumerate(piezas) if len(p["I"])]
    ini = np.cumsum([0] + [len(p["P"]) for p in piezas])
    Ptodo = np.vstack([p["P"] for p in piezas])
    et = soldar(Ptodo); nv = et.max() + 1
    V = np.zeros((nv, 3)); cnt = np.zeros(nv)
    np.add.at(V, et, Ptodo); np.add.at(cnt, et, 1); V /= cnt[:, None]
    F = np.vstack([et[piezas[i]["I"] + ini[i]] for i in vivas])
    fp = np.concatenate([np.full(len(piezas[i]["I"]), i) for i in vivas])
    fl = np.concatenate([np.arange(len(piezas[i]["I"])) for i in vivas])
    return vivas, ini, et, nv, V, F, fp, fl


def limpiar_islas(piezas, area_max=0.0012, log=print):
    """Manchitas de una pieza (< area_max m²) rodeadas por UNA sola pieza, con pintura de un lado: pasan a la de alrededor
    (las motas negras dentro del azul y al revés, que de lejos se ven como borde aserrado)."""
    vivas, ini, et, nv, V, F, fp, fl = _malla(piezas)
    pint = np.array([piezas[i]["nombre"].split(".")[0] in PINTADAS for i in range(len(piezas))])
    _, ar = normales_cara(V, F)
    E = np.sort(np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), axis=1); ce = np.tile(np.arange(len(F)), 3)
    clave = E[:, 0] * nv + E[:, 1]; o = np.argsort(clave, kind="stable"); clave, ce = clave[o], ce[o]
    uni, prim, veces = np.unique(clave, return_index=True, return_counts=True)
    dos = veces == 2; f1 = ce[prim[dos]]; f2 = ce[prim[dos] + 1]
    misma = fp[f1] == fp[f2]
    # componentes por pieza (unión-búsqueda)
    padre = np.arange(len(F))
    def raiz(x):
        while padre[x] != x: padre[x] = padre[padre[x]]; x = padre[x]
        return x
    for u, w in zip(f1[misma], f2[misma]):
        ru, rw = raiz(u), raiz(w)
        if ru != rw: padre[max(ru, rw)] = min(ru, rw)
    comp = np.array([raiz(x) for x in range(len(F))])
    area = np.bincount(comp, weights=ar, minlength=len(F))
    abierta = np.zeros(len(F), bool); u1 = ce[prim[veces == 1]]; abierta[comp[u1]] = True  # tocan un borde abierto
    raro = np.zeros(len(F), bool); raro[comp[ce[prim[veces > 2]]]] = True
    vec = {}  # comp -> set de piezas vecinas
    for u, w in zip(f1[~misma], f2[~misma]):
        vec.setdefault(comp[u], set()).add(fp[w]); vec.setdefault(comp[w], set()).add(fp[u])
    nuevas = {i: [] for i in vivas}; quitar = {i: [] for i in vivas}; n = 0
    for c, vs in vec.items():
        if len(vs) != 1 or area[c] >= area_max or abierta[c] or raro[c]: continue
        y = next(iter(vs)); x = fp[c]
        if not (pint[x] or pint[y]): continue
        if piezas[x]["nombre"].split(".")[0] in LUCES or piezas[y]["nombre"].split(".")[0] in LUCES: continue
        # (no se come una pieza entera: solo si la pieza tiene más que esta mancha)
        if area[c] > 0.5 * ar[fp == x].sum(): continue
        n += 1
        for f in np.flatnonzero(comp == c):
            li = piezas[x]["I"][fl[f]]; Nn = piezas[x]["N"]
            quitar[x].append(fl[f])
            nuevas[y].append([(("v", F[f, k]), V[F[f, k]], Nn[li[k]] if Nn is not None else np.zeros(3)) for k in range(3)])
    _reescribir(piezas, vivas, nuevas, quitar)
    log(f"  islas de pintura: {n} manchitas pasadas a la pieza de alrededor")
    return piezas


def filtro_mayoria(piezas, radio=0.03, umbral=0.6, vueltas=3, log=print):
    """Lenguas, entrantes e islas medianas (la forma del recorte de la etiqueta, no los dientes de los triángulos):
    cerca de una frontera pintura/otra, cada cara pasa a la pieza que cubre más de «umbral» del área a menos de «radio»
    sobre la misma superficie (normales a menos de 60°). Quita lenguas e islas más angostas que ~radio y llena entrantes."""
    total = 0
    for _ in range(vueltas):
        vivas, ini, et, nv, V, F, fp, fl = _malla(piezas)
        pint = np.array([p["nombre"].split(".")[0] in PINTADAS for p in piezas])
        luz = np.array([p["nombre"].split(".")[0] in LUCES for p in piezas])
        nf, ar = normales_cara(V, F)
        bien = ar > 1e-12
        E = np.sort(np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), axis=1); ce = np.tile(np.arange(len(F)), 3)
        clave = E[:, 0] * nv + E[:, 1]; o = np.argsort(clave, kind="stable"); clave, ce = clave[o], ce[o]
        uni, prim, veces = np.unique(clave, return_index=True, return_counts=True)
        dos = veces == 2; f1 = ce[prim[dos]]; f2 = ce[prim[dos] + 1]
        fr = (fp[f1] != fp[f2]) & (pint[fp[f1]] | pint[fp[f2]]) & ~luz[fp[f1]] & ~luz[fp[f2]]
        vb = np.zeros(nv, bool); vb[F[f1[fr]].ravel()] = True; vb[F[f2[fr]].ravel()] = True
        if not vb.any(): break
        Cc = V[F].mean(1)
        # caras candidatas: a menos de radio de un vértice de frontera (rejilla)
        celda = lambda X: np.floor(X / radio).astype(np.int64)
        def llave(c): return (c[:, 0] * 73856093) ^ (c[:, 1] * 19349663) ^ (c[:, 2] * 83492791)
        cf = celda(Cc); kf = llave(cf)
        orden = np.argsort(kf); kf_o = kf[orden]
        def vecinas(c):
            out = []
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    for dz in (-1, 0, 1):
                        k = llave((c + np.array([dx, dy, dz]))[None])[0]
                        i0, i1 = np.searchsorted(kf_o, [k, k + 1])
                        if i1 > i0: out.append(orden[i0:i1])
            return np.concatenate(out) if out else np.zeros(0, int)
        vbc = set(map(tuple, celda(V[vb])))
        cand = [f for f in np.flatnonzero(bien & ~luz[fp]) if tuple(cf[f]) in vbc]
        nuevas = {i: [] for i in vivas}; quitar = {i: [] for i in vivas}; n = 0
        for f in cand:
            vs = vecinas(cf[f])
            vs = vs[(np.linalg.norm(Cc[vs] - Cc[f], axis=1) < radio) & ((nf[vs] @ nf[f]) > 0.5) & ~luz[fp[vs]]]
            x = fp[f]
            if len(vs) < 4: continue
            pz, w = np.unique(fp[vs], return_inverse=True); area = np.bincount(w, weights=ar[vs])
            y = pz[area.argmax()]
            if y == x or not (pint[x] or pint[y]): continue
            if area.max() < umbral * area.sum(): continue
            if len(quitar[x]) >= 0.3 * len(piezas[x]["I"]): continue  # (no vaciar una pieza chica)
            li = piezas[x]["I"][fl[f]]; Nn = piezas[x]["N"]
            quitar[x].append(fl[f]); n += 1
            nuevas[y].append([(("v", F[f, k]), V[F[f, k]], Nn[li[k]] if Nn is not None else np.zeros(3)) for k in range(3)])
        _reescribir(piezas, vivas, nuevas, quitar, et, ini)
        total += n
        if not n: break
    log(f"  mayoría (radio {radio * 100:.0f} cm): {total} caras cambiadas de pieza")
    return piezas


def cortar_bordes(piezas, it=20, tope=0.015, franja=None, pegar=0.003, log=print):
    franja = franja or max(0.02, 1.3 * tope)
    vivas, ini, et, nv, V, F, fp, fl = _malla(piezas)
    bien = (F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])
    pint = np.array([piezas[i]["nombre"].split(".")[0] in PINTADAS for i in range(len(piezas))])
    # aristas y las piezas a cada lado
    Fb = F[bien]; pb = fp[bien]; cb = np.flatnonzero(bien)
    E = np.sort(np.vstack([Fb[:, [0, 1]], Fb[:, [1, 2]], Fb[:, [2, 0]]]), axis=1); pe = np.tile(pb, 3); ce = np.tile(cb, 3)
    clave = E[:, 0] * nv + E[:, 1]
    o = np.lexsort((pe, clave)); clave, pe, ce = clave[o], pe[o], ce[o]
    uni, prim, veces = np.unique(clave, return_index=True, return_counts=True)
    pmin = pe[prim]; pmax = pe[prim + veces - 1]
    luz = np.array([piezas[k]["nombre"].split(".")[0] in LUCES for k in range(len(piezas))])
    front = (veces == 2) & (pmin != pmax) & (pint[pmin] | pint[pmax]) & ~luz[pmin] & ~luz[pmax]
    if not front.any(): return piezas
    a, b = uni[front] // nv, uni[front] % nv
    esP = pint[pmin[front]]
    Pp = np.where(esP, pmin[front], pmax[front])  # pieza pintada del segmento
    Pq = np.where(esP, pmax[front], pmin[front])  # su vecina
    cara_p = np.where(esP, ce[prim[front]], ce[prim[front] + 1])  # cara pintada que toca la arista
    grado = np.bincount(np.r_[a, b], minlength=nv)
    mov = grado == 2
    nf, ar = normales_cara(V, Fb)
    Nv = np.zeros((nv, 3))
    for k in range(3): np.add.at(Nv, Fb[:, k], nf * ar[:, None])
    Nv /= np.maximum(np.linalg.norm(Nv, axis=1, keepdims=True), 1e-12)
    # 1. curva alisada (sobre la superficie, con tope)
    C = V.copy()
    for _ in range(it):
        S = np.zeros((nv, 3)); np.add.at(S, a, C[b]); np.add.at(S, b, C[a])
        L = np.where(mov[:, None], S / np.maximum(grado, 1)[:, None] - C, 0)
        C += 0.5 * (L - Nv * (L * Nv).sum(1, keepdims=True))
    d = C - V; n = np.linalg.norm(d, axis=1); pasa = n > tope
    C[pasa] = V[pasa] + d[pasa] * (tope / n[pasa])[:, None]
    A, B = C[a], C[b]
    # lado de la pintura de cada segmento: del medio de la arista hacia el tercer vértice de la cara pintada
    tercero = F[cara_p].sum(1) - a - b
    m = (V[a] + V[b]) / 2; tg = V[b] - V[a]; tg /= np.maximum(np.linalg.norm(tg, axis=1, keepdims=True), 1e-12)
    lado = V[tercero] - m; lado -= tg * (lado * tg).sum(1, keepdims=True)
    lado /= np.maximum(np.linalg.norm(lado, axis=1, keepdims=True), 1e-12)
    # 2. distancia con signo de los vértices cerca de la curva
    cand = np.unique(Fb)
    D, IX, T = _cerca(V[cand], A, B)
    en = D < franja
    # (punto más cercano en una punta de la polilínea: el signo no es fiable, fuera de la franja)
    en &= ~(((T < 1e-3) & ~mov[a[IX]]) | ((T > 1 - 1e-3) & ~mov[b[IX]]))
    q = A[IX] + T[:, None] * (B[IX] - A[IX])
    sv = ((V[cand] - q) * lado[IX]).sum(1)
    # (signo seguro: un vértice que era solo de un lado únicamente cambia de lado si está a menos de «tope» de la curva,
    # lo más que la curva se pudo correr; y solo cuentan los vértices de las dos piezas del segmento)
    lado_p = np.zeros(nv, bool); lado_q = np.zeros(nv, bool)
    for k in range(3):
        np.logical_or.at(lado_p, Fb[:, k], pint[pb]); np.logical_or.at(lado_q, Fb[:, k], ~pint[pb])
    toca = np.zeros(nv, bool)
    for k in range(3): np.logical_or.at(toca, Fb[:, k], np.ones(len(Fb), bool))
    orig = np.where(lado_p[cand] & ~lado_q[cand], 1.0, np.where(lado_q[cand] & ~lado_p[cand], -1.0, 0.0))
    lejos = (orig != 0) & (np.sign(sv) != orig) & (np.abs(sv) > tope)
    sv = np.where(lejos, orig * np.abs(sv), sv)
    # vértice de una pieza que no es ninguna de las dos del segmento: fuera
    pz = {}
    for k in range(3):
        for v_, p_ in zip(Fb[:, k], pb): pz.setdefault(v_, set()).add(p_)
    de_par = np.array([bool(pz.get(v_, set()) & {Pp[j_], Pq[j_]}) for v_, j_ in zip(cand, IX)])
    en &= de_par
    s = np.full(nv, np.nan); seg = np.full(nv, -1)
    s[cand[en]] = sv[en]; seg[cand[en]] = IX[en]
    # (vértices a < pegar de la curva: se llevan a la curva y quedan del lado de la pintura; así no salen astillas)
    cerca = np.isfinite(s) & (np.abs(s) < pegar)
    k = np.flatnonzero(cerca)
    V[k] -= lado[seg[k]] * s[k][:, None]
    s[k] = 1e-7
    for i in vivas: piezas[i]["P"][:ini[i + 1] - ini[i]] = V[et[ini[i]:ini[i + 1]]]
    # 3. cortar las caras de la franja
    nuevas = {i: [] for i in vivas}; quitar = {i: [] for i in vivas}
    cortes = cambios = 0
    cache = {}

    def punto(u, w):
        k = (min(u, w), max(u, w))
        if k not in cache:
            t = s[k[0]] / (s[k[0]] - s[k[1]])
            cache[k] = V[k[0]] + t * (V[k[1]] - V[k[0]])
        return ("c",) + k, cache[k]

    for f in np.flatnonzero(bien & np.isfinite(s[F]).all(1)):
        x = fp[f]; tri = F[f]; sv3 = s[tri]
        j = seg[tri[np.argmin(np.abs(sv3))]]
        P_, Q_ = Pp[j], Pq[j]
        pos = sv3 > 0
        mixto = 0 < pos.sum() < 3
        ajena = x != P_ and x != Q_
        if ajena and not mixto: continue
        Nn = piezas[x]["N"]
        li = piezas[x]["I"][fl[f]]
        Nl = Nn[li] if Nn is not None else np.zeros((3, 3))
        if not mixto:
            dest = P_ if pos.all() else Q_
            if dest != x:
                quitar[x].append(fl[f]); cambios += 1
                nuevas[dest].append([(("v", tri[k]), V[tri[k]], Nl[k]) for k in range(3)])
            continue
        # el vértice que queda solo de su signo y los otros dos
        k0 = int(np.flatnonzero(pos)[0]) if pos.sum() == 1 else int(np.flatnonzero(~pos)[0])
        k1, k2 = (k0 + 1) % 3, (k0 + 2) % 3
        u0, u1, u2 = tri[k0], tri[k1], tri[k2]
        (c1, p1), (c2, p2) = punto(u0, u1), punto(u0, u2)
        fr = lambda p, u, w: np.linalg.norm(p - V[u]) / max(np.linalg.norm(V[w] - V[u]), 1e-12)
        t1, t2 = fr(p1, u0, u1), fr(p2, u0, u2)
        v0 = (("v", u0), V[u0], Nl[k0]); v1 = (("v", u1), V[u1], Nl[k1]); v2 = (("v", u2), V[u2], Nl[k2])
        w1 = (c1, p1, Nl[k0] + t1 * (Nl[k1] - Nl[k0])); w2 = (c2, p2, Nl[k0] + t2 * (Nl[k2] - Nl[k0]))
        # (cara de otra pieza con la arista cortada por la vecina: se parte igual, sin cambiar de pieza, para no dejar grietas)
        solo, resto = (x, x) if ajena else ((P_, Q_) if pos[k0] else (Q_, P_))
        quitar[x].append(fl[f]); cortes += 1
        nuevas[solo].append([v0, w1, w2])
        nuevas[resto].append([w1, v1, v2]); nuevas[resto].append([w1, v2, w2])
    t0 = sum(len(piezas[i]["I"]) for i in vivas)
    _reescribir(piezas, vivas, nuevas, quitar, et, ini)
    t1 = sum(len(piezas[i]["I"]) for i in vivas)
    log(f"  bordes de pintura: {len(a)} aristas de frontera, {cortes} caras cortadas, {cambios} cambiadas de pieza, "
        f"triángulos {t0} -> {t1} (+{100 * (t1 - t0) / t0:.1f} %)")
    return piezas
