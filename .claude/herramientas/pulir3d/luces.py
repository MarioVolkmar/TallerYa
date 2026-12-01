"""Faro, stop y direccionales de los GLB «modelo completo» de Tripo (30-nov). Parte del GLB ya pulido (pulir.py).
Uso: luces.py entrada.glb salida.glb [--banda 0.1] [--mica 0.0025] [--hondo 0.18]

Faro (luz_reflector.*): la placa gris de Tripo se parte en
  - negro_brillo.carcasa_<pieza>: caras de lado/atrás y una banda del borde del frente (la carcasa oscura);
  - luz_reflector.<pieza>: el centro del frente, cromo más oscuro (se lee como reflector detrás del lente);
  - vidrio_oscuro.mica_<pieza>: copia del frente corrida --mica m hacia afuera, casi transparente (el lente).
Stop y direccionales: mica brillante. Todas las luces con extras.brillo (factor del encendido, lo lee glb.js), así
encendidas no se queman en manchas blancas."""
import argparse, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import glbio

MICA = {"tono": "#e6edf0", "acabado": {"opacity": 0.2, "roughness": 0.02, "clearcoat": 1, "clearcoatRoughness": 0.02}}
CROMO = {"tono": "#c3cbd0", "acabado": {"metalness": 0.35, "roughness": 0.28, "clearcoat": 1, "clearcoatRoughness": 0.03}, "brillo": 0.6}
TIRA = {"brillo": 0.35}
STOP = {"tono": "#b0141c", "emisivo": "#ff1414", "acabado": {"roughness": 0.08, "clearcoat": 1, "clearcoatRoughness": 0.03}, "brillo": 0.28}
AMBAR = {"tono": "#f08a1e", "emisivo": "#9a4200", "acabado": {"roughness": 0.08, "clearcoat": 1, "clearcoatRoughness": 0.03}}


def normales_caras(P, I):
    n = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
    return n, np.linalg.norm(n, axis=1) / 2


def sub(p, mask, nombre, extras, desplazar=0.0):
    I = p["I"][mask]
    usados, inv = np.unique(I.ravel(), return_inverse=True)
    P = p["P"][usados].copy()
    N = p["N"][usados].copy() if p["N"] is not None else None
    if desplazar and N is not None:
        P += N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9) * desplazar
    return {"nombre": nombre, "extras": extras, "P": P, "N": N, "I": inv.reshape(-1, 3)}


def subdividir(p, veces=2):
    """parte cada triángulo en 4 (punto medio, aristas compartidas): el corte de la banda sale parejo"""
    P, N, I = p["P"], p["N"], p["I"]
    for _ in range(veces):
        A = np.sort(np.concatenate([I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]]), axis=1)
        u, inv = np.unique(A, axis=0, return_inverse=True)
        m = len(P) + np.arange(len(u))
        P = np.vstack([P, (P[u[:, 0]] + P[u[:, 1]]) / 2])
        if N is not None:
            nn = N[u[:, 0]] + N[u[:, 1]]; N = np.vstack([N, nn / np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-9)])
        k = len(I); ab, bc, ca = m[inv[:k]], m[inv[k:2 * k]], m[inv[2 * k:]]
        a, b, c = I[:, 0], I[:, 1], I[:, 2]
        I = np.concatenate([np.stack([a, ab, ca], 1), np.stack([ab, b, bc], 1), np.stack([ca, bc, c], 1), np.stack([ab, bc, ca], 1)])
    return {**p, "P": P, "N": N, "I": I}


def dist_a_borde(Q, segs):
    """distancia 2D de cada punto Q (k,2) al segmento más cercano de segs (m,2,2)"""
    a, b = segs[:, 0][None], segs[:, 1][None]
    ab = b - a
    t = np.clip(((Q[:, None] - a) * ab).sum(-1) / np.maximum((ab * ab).sum(-1), 1e-12), 0, 1)
    return np.linalg.norm(Q[:, None] - (a + t[..., None] * ab), axis=-1).min(1)


def partir_faro(p, banda, hondo):
    P, I = p["P"], p["I"]
    nc, area = normales_caras(P, I)
    un = nc / np.maximum(np.linalg.norm(nc, axis=1, keepdims=True), 1e-12)
    # dirección del lente: normal media de las caras que miran adelante (+x)
    d = (nc * (un[:, 0] > 0.2)[:, None]).sum(0); d /= np.linalg.norm(d) + 1e-12
    frente = un @ d > 0.3
    if frente.sum() < 8: return None
    # borde del frente: aristas que pertenecen a un solo triángulo del frente
    A = np.sort(np.concatenate([I[frente][:, [0, 1]], I[frente][:, [1, 2]], I[frente][:, [2, 0]]]), axis=1)
    u, c = np.unique(A, axis=0, return_counts=True)
    borde = u[c == 1]
    # plano del lente (u, v perpendiculares a d)
    e1 = np.cross(d, [0, 1, 0]); e1 /= np.linalg.norm(e1) + 1e-12; e2 = np.cross(d, e1)
    pr = lambda X: np.stack([X @ e1, X @ e2], -1)
    Q = pr(P[I].mean(1))
    ext = pr(P[np.unique(I[frente])]); tam = ext.max(0) - ext.min(0)
    ancho = max(0.006, banda * float(tam.min()))
    dist = dist_a_borde(Q, pr(P[borde]).reshape(-1, 2, 2)) if len(borde) else np.full(len(I), 1.0)
    centro = frente & (dist > ancho)
    if centro.sum() < 4: return None
    # el centro se hunde como un tazón (el reflector detrás del lente): hondo × lado menor, tope 3 cm
    v = np.unique(I[centro]); segs = pr(P[borde]).reshape(-1, 2, 2)
    vd = dist_a_borde(pr(P[v]), segs) if len(borde) else np.ones(len(v))
    t = np.clip((vd - ancho) / max(float(vd.max()) - ancho, 1e-6), 0, 1)
    P2 = P.copy()
    # (antes, el centro se alisa: el lente de Tripo sale arrugado y el cromo marcaba cada arruga; el borde queda fijo)
    fijo = np.zeros(len(P), bool); fijo[np.unique(I[~centro])] = True
    E = np.concatenate([I[centro][:, [0, 1]], I[centro][:, [1, 2]], I[centro][:, [2, 0]]]); E = np.vstack([E, E[:, ::-1]])
    grado = np.bincount(E[:, 0], minlength=len(P)).astype(float)
    mov = ~fijo & (grado > 0)
    for _ in range(12):
        prom = np.zeros_like(P2); np.add.at(prom, E[:, 0], P2[E[:, 1]])
        P2[mov] += 0.5 * (prom[mov] / grado[mov][:, None] - P2[mov])
    P2[v] -= d * (min(0.03, hondo * float(tam.min())) * (1 - (1 - t) ** 2))[:, None]
    return centro, frente, P2


def normales_vertices(P, I):
    n, _ = normales_caras(P, I)
    N = np.zeros_like(P)
    for k in range(3): np.add.at(N, I[:, k], n)
    return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada"); ap.add_argument("salida")
    ap.add_argument("--banda", type=float, default=0.1)
    ap.add_argument("--mica", type=float, default=0.0025)
    ap.add_argument("--hondo", type=float, default=0.18)
    a = ap.parse_args()
    esc, piezas = glbio.leer(a.entrada)
    nombres = {p["nombre"] for p in piezas}
    if any("negro_brillo.carcasa_" + n.partition(".")[2] in nombres for n in nombres if n.split(".")[0] in ("luz", "luz_reflector")): sys.exit("ya tiene las luces arregladas: partir del GLB pulido")
    nuevas, resumen = [], []
    # (faro de una sola pieza «luz», sin reflector aparte: GN 125, Eco Deluxe, XR 190L; su centro pasa a reflector)
    solo_luz = not any(p["nombre"].startswith("luz_reflector.") for p in piezas)
    for p in piezas:
        mat, _, pieza = p["nombre"].partition(".")
        ex = dict(p["extras"])
        if mat == "luz_reflector" or (solo_luz and mat == "luz" and ex.get("lampara", {}).get("tipo", "faro") == "faro"):
            p = subdividir(p, 1)
            r = partir_faro(p, a.banda, a.hondo)
            if r is None:
                ex.update(CROMO); p["extras"] = ex; nuevas.append(p); resumen.append(f"{pieza}: sin partir"); continue
            centro, frente, P2 = r
            ph = {**p, "P": P2, "N": normales_vertices(P2, p["I"])}
            nuevas.append(sub(ph, centro, "luz_reflector." + pieza, {**ex, **CROMO}))
            nuevas.append(sub(ph, ~centro, "negro_brillo.carcasa_" + pieza, {}))
            nuevas.append(sub(p, frente, "vidrio_oscuro.mica_" + pieza, dict(MICA), desplazar=a.mica))
            resumen.append(f"{pieza}: centro {centro.sum()} / carcasa {(~centro).sum()} caras")
            continue
        if mat == "luz": ex.update(TIRA)
        elif mat == "stop": ex.update(STOP)
        elif mat == "ambar": ex.update(AMBAR)
        p["extras"] = ex
        nuevas.append(p)
    glbio.escribir(a.salida, esc, nuevas)
    print("; ".join(resumen) or "sin faro")


if __name__ == "__main__":
    main()
