"""Pule la carrocería de un GLB del visor: quita el «arrugado» de Tripo (suavizado Taubin que conserva volumen,
aristas de diseño y costuras con otras piezas) y recalcula normales con ángulo de quiebre.
Uso: python pulir.py entrada.glb salida.glb [--iter 14] [--arista 50] [--quiebre 38] [--tope 0.008] [--solo-normales] [--islas 0.0012]
No cambia nombres, extras ni piezas mecánicas (motor, chasis, ruedas, luces)."""
import sys, argparse
import numpy as np
import glbio

SUAVES_MAT = {"pintura", "asiento", "pintura2", "secundario"}
SUAVES_PIEZA = ("guardabarros", "colin", "tapa", "carenaje", "tanque", "frente", "cupula", "quilla", "cubierta", "coraza", "asiento", "piso", "escudo")


def es_suave(nombre):
    mat, _, pieza = nombre.partition(".")
    return mat in SUAVES_MAT or (mat in ("plastico", "negro_brillo", "negro_mate") and any(k in pieza for k in SUAVES_PIEZA))


def soldar(P, h=2e-4):
    """Etiqueta por vértice: iguales si están a menos de ~h/2 (8 rejillas corridas + propagación de mínimos)."""
    n = len(P); et = np.arange(n)
    for _ in range(4):
        antes = et.copy()
        for dx in (0, .5):
            for dy in (0, .5):
                for dz in (0, .5):
                    k = np.floor(P / h + np.array([dx, dy, dz])).astype(np.int64)
                    _, inv = np.unique(k, axis=0, return_inverse=True); inv = inv.ravel()
                    m = np.full(inv.max() + 1, n, dtype=np.int64); np.minimum.at(m, inv, et); et = m[inv]
        if (et == antes).all(): break
    _, et = np.unique(et, return_inverse=True)
    return et.ravel()


def normales_cara(V, F):
    c = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    a = np.linalg.norm(c, axis=1)
    return c / np.maximum(a, 1e-20)[:, None], a / 2


def pulir(piezas, it=14, arista=50, quiebre=38, tope=0.008, solo_normales=False, subdiv=0, lam=0.5, mu=-0.53, log=print):
    suaves = [i for i, p in enumerate(piezas) if es_suave(p["nombre"]) and len(p["I"])]
    if not suaves: return piezas
    ini = np.cumsum([0] + [len(p["P"]) for p in piezas])
    Ptodo = np.vstack([p["P"] for p in piezas])
    et = soldar(Ptodo)
    nv = et.max() + 1
    V = np.zeros((nv, 3)); cnt = np.zeros(nv)
    np.add.at(V, et, Ptodo); np.add.at(cnt, et, 1); V /= cnt[:, None]
    V0 = V.copy()
    F = np.vstack([et[piezas[i]["I"] + ini[i]] for i in suaves])
    fp = np.concatenate([np.full(len(piezas[i]["I"]), i) for i in suaves])
    bien = (F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])
    F = F[bien]; fp = fp[bien]
    usado_duro = np.zeros(nv, bool)
    for i, p in enumerate(piezas):
        if i not in suaves and len(p["I"]): usado_duro[et[np.unique(p["I"]) + ini[i]]] = True
    en_suave = np.zeros(nv, bool); en_suave[np.unique(F)] = True
    # aristas
    E = np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); cara = np.tile(np.arange(len(F)), 3)
    Es = np.sort(E, axis=1); clave = Es[:, 0] * nv + Es[:, 1]
    orden = np.argsort(clave, kind="stable"); clave_o = clave[orden]; cara_o = cara[orden]
    uni, prim, veces = np.unique(clave_o, return_index=True, return_counts=True)
    a, b = uni // nv, uni % nv
    nf, _ = normales_cara(V, F)
    viva = np.ones(len(uni), bool)  # arista marcada (borde, no variedad o filo de diseño)
    dos = veces == 2
    f1 = cara_o[prim[dos]]; f2 = cara_o[prim[dos] + 1]
    ang = np.degrees(np.arccos(np.clip((nf[f1] * nf[f2]).sum(1), -1, 1)))
    viva[dos] = ang > arista
    nviva = np.zeros(nv, int); np.add.at(nviva, a[viva], 1); np.add.at(nviva, b[viva], 1)
    fijo = usado_duro | (~en_suave) | ((nviva != 0) & (nviva != 2))
    filo = (nviva == 2) & ~fijo
    libre = en_suave & ~fijo & ~filo
    log(f"  suaves: {len(suaves)} piezas, {int(en_suave.sum())} vértices ({int(libre.sum())} libres, {int(filo.sum())} en filo, {int((fijo & en_suave).sum())} fijos); aristas vivas {int(viva.sum())}/{len(uni)}")
    if not solo_normales and it > 0:
        def paso(V, k):
            S = np.zeros((nv, 3)); c = np.zeros(nv)
            # libres: todos los vecinos; filo: solo vecinos por arista viva
            for (m, sel) in ((libre, np.ones(len(uni), bool)), (filo, viva)):
                S[:] = 0; c[:] = 0
                np.add.at(S, a[sel], V[b[sel]]); np.add.at(c, a[sel], 1)
                np.add.at(S, b[sel], V[a[sel]]); np.add.at(c, b[sel], 1)
                ok = m & (c > 0)
                if m is libre: L1 = np.where(ok[:, None], S / np.maximum(c, 1)[:, None] - V, 0)
                else: L2 = np.where(ok[:, None], S / np.maximum(c, 1)[:, None] - V, 0)
            return V + k * (L1 + L2)
        for _ in range(it):
            V = paso(V, lam); V = paso(V, mu)
        d = V - V0; n = np.linalg.norm(d, axis=1); pasa = n > tope
        V[pasa] = V0[pasa] + d[pasa] * (tope / n[pasa])[:, None]
        log(f"  corrimiento: medio {n[en_suave].mean()*1000:.2f} mm, p95 {np.percentile(n[en_suave],95)*1000:.2f} mm, máx {min(n.max(),tope)*1000:.2f} mm")
    for _ in range(subdiv):
        # Loop: punto de arista 3/8(a+b)+1/8(c+d) (medio en bordes, filos y fijos); vértices viejos relajados
        clave_f = np.stack([np.minimum(F[:, i], F[:, (i + 1) % 3]) * nv + np.maximum(F[:, i], F[:, (i + 1) % 3]) for i in range(3)], 1)
        ie = np.searchsorted(uni, clave_f)
        medio = (V[a] + V[b]) / 2
        inter = (veces == 2) & ~viva & ~(fijo[a] & fijo[b])
        k = np.flatnonzero(inter)
        f1 = cara_o[prim[k]]; f2 = cara_o[prim[k] + 1]
        c = F[f1].sum(1) - a[k] - b[k]; d = F[f2].sum(1) - a[k] - b[k]
        medio[k] = 0.375 * (V[a[k]] + V[b[k]]) + 0.125 * (V[c] + V[d])
        S = np.zeros((nv, 3)); cn = np.zeros(nv)
        np.add.at(S, a, V[b]); np.add.at(cn, a, 1); np.add.at(S, b, V[a]); np.add.at(cn, b, 1)
        beta = np.where(cn > 3, 3 / (8 * np.maximum(cn, 1)), 3 / 16)
        Vl = (1 - cn * beta)[:, None] * V + beta[:, None] * S
        S2 = np.zeros((nv, 3)); np.add.at(S2, a[viva], V[b[viva]]); np.add.at(S2, b[viva], V[a[viva]])
        Vf = 0.75 * V + 0.125 * S2
        Vn = np.where(libre[:, None], Vl, np.where(filo[:, None], Vf, V))
        ne = len(uni)
        V = np.vstack([Vn, medio]); m = ie + nv
        F = np.vstack([np.stack([F[:, 0], m[:, 0], m[:, 2]], 1), np.stack([F[:, 1], m[:, 1], m[:, 0]], 1),
                       np.stack([F[:, 2], m[:, 2], m[:, 1]], 1), m])
        fp = np.tile(fp, 4)
        # clases de los vértices nuevos y aristas de la malla nueva
        fijo = np.r_[fijo, fijo[a] & fijo[b]]; filo_n = viva & ~(fijo[a] & fijo[b]); filo = np.r_[filo, filo_n]
        libre = np.r_[libre, ~viva & ~(fijo[a] & fijo[b])]
        viva_ant = dict.fromkeys(zip(*[x[viva] for x in (a, b)]), True) if False else None
        nv2 = len(V)
        E = np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); cara = np.tile(np.arange(len(F)), 3)
        Es = np.sort(E, axis=1); clave = Es[:, 0] * nv2 + Es[:, 1]
        orden = np.argsort(clave, kind="stable"); clave_o = clave[orden]; cara_o = cara[orden]
        uni2, prim, veces = np.unique(clave_o, return_index=True, return_counts=True)
        a2, b2 = uni2 // nv2, uni2 % nv2
        # arista nueva viva: mitad de una arista viva vieja (une vértice viejo con el punto medio de esa arista)
        viva2 = np.zeros(len(uni2), bool)
        es_mitad = (a2 < nv) & (b2 >= nv)
        j = b2[es_mitad] - nv
        viva2[es_mitad] = viva[j] & ((a[j] == a2[es_mitad]) | (b[j] == a2[es_mitad]))
        viva2 |= veces != 2
        uni, a, b, viva, nv = uni2, a2, b2, viva2, nv2
        log(f"  subdivisión: {len(F)} triángulos")
    # normales por esquina: caras vecinas del vértice a menos de «quiebre» grados, ponderadas por área
    nf, ar = normales_cara(V, F)
    cq = np.cos(np.radians(quiebre))
    vf_v = F.ravel(); vf_f = np.repeat(np.arange(len(F)), 3)
    o = np.argsort(vf_v, kind="stable"); vf_v = vf_v[o]; vf_f = vf_f[o]
    lim = np.flatnonzero(np.r_[True, vf_v[1:] != vf_v[:-1], True])
    NE = np.zeros((len(F), 3, 3))  # normal por (cara, esquina)
    esq = {}
    for k in range(len(lim) - 1):
        fs = vf_f[lim[k]:lim[k + 1]]; v = vf_v[lim[k]]
        nn = nf[fs]; w = ar[fs]
        M = (nn @ nn.T) > cq
        R = (M * w[None, :]) @ nn
        R /= np.maximum(np.linalg.norm(R, axis=1, keepdims=True), 1e-12)
        for j, f in enumerate(fs): esq[(f, v)] = R[j]
    # reescribir cada pieza suave: vértices nuevos = (vértice soldado, normal redondeada)
    for i in suaves:
        p = piezas[i]; fs = np.flatnonzero(fp == i)
        mapa = {}; Pn = []; Nn = []; In = np.zeros((len(fs), 3), dtype=np.int64)
        for r, f in enumerate(fs):
            for c in range(3):
                v = F[f, c]; nrm = esq[(f, v)]
                kk = (v, int(round(nrm[0] * 60)), int(round(nrm[1] * 60)), int(round(nrm[2] * 60)))
                j = mapa.get(kk)
                if j is None:
                    j = len(Pn); mapa[kk] = j; Pn.append(V[v]); Nn.append(nrm)
                In[r, c] = j
        p["P"] = np.array(Pn); p["N"] = np.array(Nn); p["I"] = In
    return piezas


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada"); ap.add_argument("salida")
    ap.add_argument("--iter", type=int, default=14); ap.add_argument("--arista", type=float, default=50)
    ap.add_argument("--quiebre", type=float, default=38); ap.add_argument("--tope", type=float, default=0.008)
    ap.add_argument("--solo-normales", action="store_true"); ap.add_argument("--subdiv", type=int, default=0); ap.add_argument("--pintura", default="")  # "rugosidad,metal,barniz,rugosidad_barniz"
    ap.add_argument("--islas", type=float, default=0); ap.add_argument("--mayoria", type=float, default=0); ap.add_argument("--bordes", type=int, default=0); ap.add_argument("--tope-bordes", type=float, default=0.015)  # bordes.py
    a = ap.parse_args()
    esc, piezas = glbio.leer(a.entrada)
    t0 = sum(len(p["I"]) for p in piezas)
    if a.islas > 0:
        from bordes import limpiar_islas
        piezas = limpiar_islas(piezas, a.islas)
    if a.mayoria > 0:
        from bordes import filtro_mayoria
        piezas = filtro_mayoria(piezas, a.mayoria)
    if a.iter >= 0: piezas = pulir(piezas, a.iter, a.arista, a.quiebre, a.tope, a.solo_normales, a.subdiv)
    if a.bordes > 0:
        # (después del pulido: si se corta antes, el Taubin tuerce las astillas del corte y sus normales se marcan)
        from bordes import cortar_bordes
        piezas = cortar_bordes(piezas, a.bordes, a.tope_bordes)
    if a.pintura:
        r, m, cc, ccr = [float(x) for x in a.pintura.split(",")]
        for p in piezas:
            if p["nombre"].split(".")[0] == "pintura" and not any(k in p["extras"] for k in ("tono", "emisivo", "acabado")):
                p["extras"] = {**p["extras"], "acabado": {"roughness": r, "metalness": m, "clearcoat": cc, "clearcoatRoughness": ccr}}
    glbio.escribir(a.salida, esc, piezas)
    print(f"  {a.salida}: {len(piezas)} piezas, {t0} -> {sum(len(p['I']) for p in piezas)} triángulos")
