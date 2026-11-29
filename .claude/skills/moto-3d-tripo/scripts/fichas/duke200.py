# Ficha de la KTM Duke 200 (naked) para ciclo.py, modo «despiece»: Tripo la entrego de UNA sola malla (62 mil
# triangulos, sin textura) parada sobre dos placas planas (una bajo cada rueda), que se dejan como parte aparte
# pre-etiquetada «basura» (el usuario decide). Solo se separa en partes con nombre (sin piezas propias, sin mover
# geometria); el material lo ponen las etiquetas y el armado moto-3d-blender.
# Coordenadas: x adelante, y arriba, z a la derecha. Distancia entre ejes 1,367 m (preparar.py con 1,218: las placas
# corren el centro de las huellas; asi los ejes quedan a 1,365 m).
import numpy as np

from motor import O, Y, banda

EJES = 1.367
ISLAS = {"isla": 24, "isla_pintura": 120, "rigidas": ("llanta", "rin", "disco", "corona", "freno", "_quitar", "direccional")}
SOBRANTES = False


def cortar(m):
    x, y, z, az = m.x, m.y, m.z, m.az
    nx, ny = m.nx, m.ny
    xd, yd, Rd, rd = m.rueda(0.684, 0.282, 0.281, 0.02)
    xt, yt, Rt, rt = m.rueda(-0.681, 0.299, 0.299, 0.02)
    m.medidas.update(eje_del=[xd, yd], eje_tras=[xt, yt], R_del=Rd, R_tras=Rt)
    print(f"ruedas del ({xd:.3f},{yd:.3f}) R={Rd:.3f}  tras ({xt:.3f},{yt:.3f}) R={Rt:.3f}")
    pol = lambda P: m.poligono(x, y, P)

    # --- Luces: faro en la mascara, direccionales a sus lados; stop en la punta de la cola y direccionales traseras
    # en la punta del brazo del portaplaca
    m.regla("ambar.direccional_del_der", Y([banda(x, 0.40, 0.57), banda(y, 0.84, 0.95), banda(z, 0.13, 0.25)]))
    m.regla("ambar.direccional_del_izq", Y([banda(x, 0.40, 0.57), banda(y, 0.84, 0.95), banda(-z, 0.13, 0.25)]))
    m.regla("luz.faro", Y([x - 0.52, banda(y, 0.71, 0.92), 0.10 - az, nx - 0.3]))
    m.regla("ambar.direccional_tras_der", Y([banda(x, -1.03, -0.90), banda(y, 0.71, 0.80), banda(z, 0.06, 0.21)]))
    m.regla("ambar.direccional_tras_izq", Y([banda(x, -1.03, -0.90), banda(y, 0.71, 0.80), banda(-z, 0.06, 0.21)]))
    m.regla("stop.stop", Y([-0.70 - x, banda(y, 0.85, 0.96), 0.12 - az, -0.4 - nx]))

    # --- Placas planas de Tripo bajo las ruedas (no son de la moto)
    m.regla("plastico.base_tripo", Y([0.011 - y, np.abs(x - xd) - 0.04, np.abs(x - xt) - 0.04]))

    # --- Ruedas (rines de aluminio de brazos; disco adelante en -z; atras disco en +z y corona en -z)
    m.regla("caucho.llanta_del", Y([rd - 0.178, Rd + 0.010 - rd, 0.065 - az]))
    m.regla("caucho.llanta_tras", Y([rt - 0.188, Rt + 0.010 - rt, 0.09 - az]))
    m.regla("disco.disco_del", Y([banda(rd, 0.05, 0.15), banda(-z, 0.04, 0.085)]))
    m.regla("rin.rin_del", Y([0.179 - rd, banda(z, -0.04, 0.06)]))
    m.regla("metal.corona", Y([0.13 - rt, banda(-z, 0.07, 0.135)]))
    m.regla("disco.disco_tras", Y([banda(rt, 0.04, 0.12), banda(z, 0.04, 0.09)]))
    m.regla("rin.rin_tras", Y([0.189 - rt, banda(z, -0.07, 0.04)]))

    # --- Tren delantero
    df = m.recta(x, y, (xd, yd), (0.375, 0.953))
    m.regla("metal.horquilla", Y([0.045 - df, banda(az, 0.04, 0.14), 0.62 - y]))
    m.regla("cromo.barras", Y([0.038 - df, banda(az, 0.04, 0.14), banda(y, 0.62, 0.98)]))
    m.regla("pintura.guardabarros_del", Y([banda(rd, Rd - 0.01, Rd + 0.07), y - (yd + 0.05), 0.10 - az, df - 0.035]))

    # --- Manubrio, espejos y mascara
    m.regla("espejo.espejo_der", Y([y - 1.11, z - 0.08]))
    m.regla("espejo.espejo_izq", Y([y - 1.11, -z - 0.08]))
    m.regla("caucho.puno_der", Y([banda(y, 0.97, 1.11), z - 0.30]))
    m.regla("caucho.puno_izq", Y([banda(y, 0.97, 1.11), -z - 0.30]))
    m.regla("oscuro.manubrio", Y([banda(y, 0.96, 1.12), az - 0.06, banda(x, 0.20, 0.50)]))
    m.regla("pintura.farola", Y([banda(x, 0.45, 0.70), banda(y, 0.68, 0.95), 0.13 - az]))

    # --- Carroceria
    ASIENTO = [(-0.85, 0.995), (-0.40, 0.985), (-0.38, 0.935), (-0.05, 0.915), (-0.05, 0.85), (-0.40, 0.86), (-0.42, 0.90), (-0.85, 0.93)]
    # (asiento del piloto: la cara de arriba entre el tanque y el escalon del pasajero)
    m.regla("asiento.asiento", Y([O([Y([pol(ASIENTO), ny + 0.2]), Y([banda(x, -0.44, -0.03), y - 0.80, ny - 0.5])]), 0.15 - az]))
    TANQUE = [(-0.10, 0.88), (0.05, 1.00), (0.25, 1.00), (0.37, 0.92), (0.36, 0.80), (0.10, 0.75), (-0.10, 0.78)]
    m.regla("pintura.tanque", Y([pol(TANQUE), 0.18 - az]))
    ALETA = [(0.15, 0.88), (0.36, 0.92), (0.45, 0.80), (0.44, 0.55), (0.30, 0.55), (0.21, 0.70)]
    m.regla("pintura.aleta_tanque", Y([pol(ALETA), az - 0.07]))
    COLA = [(-0.92, 0.97), (-0.40, 0.995), (-0.30, 0.88), (-0.45, 0.82), (-0.85, 0.87), (-0.92, 0.92)]
    m.regla("pintura.colin", Y([pol(COLA), 0.15 - az]))
    m.regla("plastico.portaplaca", Y([-0.88 - x, banda(y, 0.55, 0.85), 0.20 - az]))

    # --- Mecanica a la vista
    m.regla("metal.escape", Y([banda(x, -0.50, -0.20), banda(y, 0.21, 0.345), 0.15 - az]))
    m.regla("resorte.amortiguador", Y([banda(x, -0.50, -0.30), banda(y, 0.36, 0.58), 0.12 - az]))
    MOTOR = [(-0.20, 0.50), (0.05, 0.60), (0.25, 0.60), (0.27, 0.35), (0.15, 0.22), (-0.18, 0.22)]
    m.regla("motor.motor", Y([pol(MOTOR), 0.17 - az]))
    BASC = [(-0.72, 0.26), (-0.72, 0.37), (-0.15, 0.48), (-0.08, 0.42), (-0.12, 0.33)]
    m.regla("chasis.basculante", Y([pol(BASC), az - 0.03]))
    m.resto("chasis.chasis")


# Pre-etiquetas (despiezar.py): regla -> (texto, pieza, acabado). Duke 200 blanca con chasis y rines naranja (fotos Galgo).
ETIQUETAS = {
    "direccional_del_der": ("Direccional delantera derecha, mica ambar", "direccional", "mica_ambar"),
    "direccional_del_izq": ("Direccional delantera izquierda, mica ambar", "direccional", "mica_ambar"),
    "faro": ("Faro, mica de faro", "faro", "mica_faro"),
    "base_tripo": ("Placas del piso que agrego Tripo, basura", "basura", "oculta"),
    "disco_tras": ("Disco de freno trasero", "disco_tras", "aluminio"),
    "farola": ("Carenado de la farola, color moto (principal)", "frente", "pintura"),
    "tanque": ("Tanque, color moto (principal)", "tanque", "pintura"),
    "aleta_tanque": ("Aletas del tanque, color moto (principal)", "carenado", "pintura"),
    "amortiguador": ("Amortiguador trasero", "amortiguador", "aluminio"),
    "direccional_tras_der": ("Direccional trasera derecha, mica ambar", "direccional", "mica_ambar"),
    "direccional_tras_izq": ("Direccional trasera izquierda, mica ambar", "direccional", "mica_ambar"),
    "stop": ("Stop, mica roja", "stop", "mica_roja"),
    "llanta_del": ("Llanta delantera", "llanta_del", "caucho"),
    "llanta_tras": ("Llanta trasera", "llanta_tras", "caucho"),
    "disco_del": ("Disco de freno delantero", "disco_del", "aluminio"),
    "rin_del": ("Rin delantero", "rin_del", "aluminio"),
    "corona": ("Corona y cadena", "cadena", "aluminio"),
    "rin_tras": ("Rin trasero", "rin_tras", "aluminio"),
    "barras": ("Barras de la horquilla, cromo", "horquilla", "cromo"),
    "horquilla": ("Botellas de la horquilla, aluminio", "horquilla", "aluminio"),
    "guardabarros_del": ("Guardabarros delantero, color moto (principal)", "guardabarros_del", "pintura"),
    "espejo_der": ("Espejo derecho", "espejo", "plastico_mate"),
    "espejo_izq": ("Espejo izquierdo", "espejo", "plastico_mate"),
    "puno_der": ("Puno derecho, caucho", "puno", "caucho"),
    "puno_izq": ("Puno izquierdo, caucho", "puno", "caucho"),
    "manubrio": ("Manubrio y mandos", "manubrio", "plastico_mate"),
    "asiento": ("Asiento", "asiento", "vinilo"),
    "colin": ("Colin, color moto (principal)", "colin", "pintura"),
    "portaplaca": ("Porta placa", "portaplaca", "plastico_mate"),
    "escape": ("Escape", "escape", "aluminio"),
    "motor": ("Motor", "motor", "motor"),
    "basculante": ("Basculante", "basculante", "plastico_mate"),
    "chasis": ("Chasis", "chasis", "chasis"),
}
