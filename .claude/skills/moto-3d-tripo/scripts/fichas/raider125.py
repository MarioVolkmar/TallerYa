# Ficha de la TVS Raider 125 para ciclo.py, modo «despiece» (Tripo de UNA malla, 63 mil triangulos, sin textura; tanda
# 28-nov-2026, metodo de informes_noche/3d-tripo-entero/metodo.md). Solo separa partes con nombre: sin piezas propias
# ni geometria movida. Coordenadas: x adelante, y arriba, z hacia el escape (derecha). Entre ejes 1,326 m.
import numpy as np

from motor import Y, banda

EJES = 1.326
ISLAS = {"isla": 24, "isla_pintura": 120, "rigidas": ("llanta", "rin", "disco", "corona", "freno", "_quitar", "direccional")}
SOBRANTES = False


def cortar(m):
    x, y, z, az = m.x, m.y, m.z, m.az
    nx, ny = m.nx, m.ny
    # (centros con la vuelta entera sin los sectores con guardabarros: circulo.py)
    xd, yd, Rd = 0.6524, 0.2914, 0.2819
    xt, yt, Rt = -0.6602, 0.3117, 0.2987
    rd, rt = np.hypot(x - xd, y - yd), np.hypot(x - xt, y - yt)
    m.medidas.update(eje_del=[xd, yd], eje_tras=[xt, yt], R_del=Rd, R_tras=Rt)
    pol = lambda P: m.poligono(x, y, P)

    # --- Luces
    m.regla("ambar.direccional_del_der", Y([banda(x, 0.40, 0.52), banda(y, 0.76, 0.88), banda(z, 0.11, 0.22)]))
    m.regla("ambar.direccional_del_izq", Y([banda(x, 0.40, 0.52), banda(y, 0.76, 0.88), banda(-z, 0.11, 0.22)]))
    m.regla("ambar.direccional_tras_der", Y([banda(x, -1.06, -0.93), banda(y, 0.60, 0.71), banda(z, 0.065, 0.17)]))
    m.regla("ambar.direccional_tras_izq", Y([banda(x, -1.06, -0.93), banda(y, 0.60, 0.71), banda(-z, 0.065, 0.17)]))
    m.regla("stop.stop", Y([-0.88 - x, banda(y, 0.74, 0.90), 0.09 - az, -0.3 - nx]))
    m.regla("luz.faro", Y([x - 0.47, banda(y, 0.70, 0.93), 0.11 - az, nx - 0.30]))

    # --- Ruedas: llanta, rin; disco adelante (+z); corona (-z) y tambor (+z) atras
    m.regla("caucho.llanta_del", Y([rd - 0.205, 0.293 - rd, 0.065 - az]))
    m.regla("caucho.llanta_tras", Y([rt - 0.210, 0.313 - rt, 0.08 - az]))
    m.regla("disco.disco_del", Y([banda(rd, 0.03, 0.128), banda(z, 0.018, 0.045)]))
    m.regla("rin.rin_del", Y([0.206 - rd, 0.045 - az]))
    m.regla("metal.corona", Y([0.105 - rt, banda(-z, 0.038, 0.068)]))
    m.regla("metal.freno_tras", Y([0.112 - rt, banda(z, 0.065, 0.10)]))
    m.regla("rin.rin_tras", Y([0.211 - rt, 0.065 - az]))

    # --- Tren delantero
    df = m.recta(x, y, (xd, yd), (0.47, 0.98))
    m.regla("oscuro.caliper_del", Y([0.17 - rd, rd - 0.07, banda(z, 0.03, 0.11), df - 0.036, x - xd + 0.15]))
    m.regla("cromo.barras", Y([0.030 - df, banda(az, 0.05, 0.12), banda(y, 0.55, 0.85)]))
    m.regla("metal.horquilla", Y([0.042 - df, banda(az, 0.05, 0.12), 0.55 - y, y - 0.20]))
    m.regla("pintura.guardabarros_del", Y([banda(rd, 0.27, Rd + 0.08), banda(y, 0.45, 0.66), 0.075 - az, x - 0.45]))

    # --- Manubrio, espejos, tablero
    m.regla("espejo.espejo_der", Y([y - 1.06, z - 0.20]))
    m.regla("espejo.espejo_izq", Y([y - 1.06, -z - 0.20]))
    m.regla("caucho.puno_der", Y([banda(y, 0.93, 1.06), z - 0.31]))
    m.regla("caucho.puno_izq", Y([banda(y, 0.93, 1.06), -z - 0.31]))
    m.regla("oscuro.tablero", Y([banda(x, 0.36, 0.50), banda(y, 0.93, 1.04), 0.10 - az]))
    m.regla("oscuro.manubrio", Y([y - 0.93, 0.50 - x, x - 0.15]))
    m.regla("pintura.farola", Y([banda(x, 0.40, 0.62), banda(y, 0.68, 0.98), 0.15 - az]))

    # --- Carroceria
    COLA = [(-1.02, 0.80), (-0.98, 0.98), (-0.80, 1.00), (-0.50, 0.93), (-0.45, 0.80), (-0.65, 0.70), (-0.90, 0.68)]
    ASIENTO = [(-0.80, 0.90), (-0.55, 0.86), (-0.25, 0.83), (-0.10, 0.79), (-0.12, 0.72), (-0.35, 0.73), (-0.60, 0.78), (-0.80, 0.84)]
    TANQUE = [(-0.14, 0.72), (-0.12, 0.86), (0.05, 0.98), (0.25, 1.00), (0.40, 0.92), (0.44, 0.78), (0.30, 0.68), (0.05, 0.66)]
    ALETA = [(0.00, 0.80), (0.30, 0.80), (0.46, 0.70), (0.42, 0.60), (0.32, 0.52), (0.15, 0.55), (0.02, 0.65)]
    TAPA = [(-0.55, 0.78), (-0.25, 0.73), (-0.05, 0.70), (0.02, 0.62), (-0.10, 0.56), (-0.40, 0.58), (-0.55, 0.68)]
    m.regla("asiento.asiento", Y([pol(ASIENTO), 0.15 - az, ny + 0.2]))
    # (revisión 28-nov: la agarradera va ANTES del colín; detrás quedaba vacía y salía del color de la moto)
    m.regla("oscuro.agarradera", Y([banda(x, -1.0, -0.55), banda(y, 0.86, 1.0), az - 0.09]))
    m.regla("pintura.colin", Y([pol(COLA), 0.18 - az]))
    m.regla("pintura.aleta_tanque", Y([pol(ALETA), az - 0.10]))
    m.regla("pintura.tanque", Y([pol(TANQUE), 0.17 - az]))
    m.regla("pintura.tapa_lateral", Y([pol(TAPA), az - 0.06]))
    m.regla("plastico.portaplaca", Y([-0.92 - x, banda(y, 0.35, 0.72), 0.18 - az]))
    m.regla("plastico.guardabarros_tras", Y([banda(rt, 0.30, Rt + 0.07), banda(x, -0.85, -0.45), banda(y, 0.50, 0.75), 0.10 - az]))

    # --- Mecanica a la vista
    ESCAPE = [(-0.76, 0.48), (-0.70, 0.54), (-0.40, 0.48), (-0.10, 0.36), (0.12, 0.26), (0.15, 0.17), (-0.05, 0.18), (-0.35, 0.24), (-0.76, 0.38)]
    m.regla("metal.escape", Y([pol(ESCAPE), z - 0.05]))
    MOTOR = [(-0.18, 0.22), (-0.20, 0.50), (-0.02, 0.60), (0.12, 0.60), (0.26, 0.48), (0.25, 0.25), (0.10, 0.16), (-0.10, 0.18)]
    m.regla("motor.motor", Y([pol(MOTOR), 0.16 - az]))
    BASC = [(-0.68, 0.27), (-0.68, 0.37), (-0.20, 0.42), (-0.12, 0.40), (-0.12, 0.30), (-0.20, 0.28)]
    m.regla("chasis.basculante", Y([pol(BASC), az - 0.04]))
    m.regla("oscuro.posapies", Y([banda(y, 0.22, 0.36), banda(x, -0.45, 0.25), az - 0.13]))
    m.resto("chasis.chasis")


# Pre-etiquetas (despiezar.py): regla -> (texto, pieza, acabado). Raider 125 gris oscuro (fotos): tanque, aletas, colin,
# tapas, farola y guardabarros delantero del color de la moto.
ETIQUETAS = {
    "direccional_del_der": ("Direccional delantera derecha, mica ambar", "direccional", "mica_ambar"),
    "direccional_del_izq": ("Direccional delantera izquierda, mica ambar", "direccional", "mica_ambar"),
    "direccional_tras_der": ("Direccional trasera derecha, mica ambar", "direccional", "mica_ambar"),
    "direccional_tras_izq": ("Direccional trasera izquierda, mica ambar", "direccional", "mica_ambar"),
    "stop": ("Stop, mica roja", "stop", "mica_roja"),
    "faro": ("Faro, mica de faro", "faro", "mica_faro"),
    "llanta_del": ("Llanta delantera", "llanta_del", "caucho"),
    "llanta_tras": ("Llanta trasera", "llanta_tras", "caucho"),
    "disco_del": ("Disco de freno delantero", "disco_del", "aluminio"),
    "rin_del": ("Rin delantero", "rin_del", "aluminio"),
    "corona": ("Corona y cadena", "cadena", "motor"),
    "freno_tras": ("Freno trasero de tambor", "freno_tras", "aluminio"),
    "rin_tras": ("Rin trasero", "rin_tras", "aluminio"),
    "caliper_del": ("Caliper del freno delantero", "disco_del", "aluminio"),
    "barras": ("Barras de la horquilla, cromo", "horquilla", "cromo"),
    "horquilla": ("Botellas de la horquilla, aluminio", "horquilla", "aluminio"),
    "guardabarros_del": ("Guardabarros delantero, color moto (principal)", "guardabarros_del", "pintura"),
    "espejo_der": ("Espejo derecho", "espejo", "plastico_brillo"),
    "espejo_izq": ("Espejo izquierdo", "espejo", "plastico_brillo"),
    "puno_der": ("Puno derecho, caucho", "puno", "caucho"),
    "puno_izq": ("Puno izquierdo, caucho", "puno", "caucho"),
    "tablero": ("Tablero", "tablero", "plastico_brillo"),
    "manubrio": ("Manubrio y mandos", "manubrio", "plastico_mate"),
    "farola": ("Carenado de la farola, color moto (principal)", "frente", "pintura"),
    "asiento": ("Asiento", "asiento", "vinilo"),
    "colin": ("Colin, color moto (principal)", "colin", "pintura"),
    "aleta_tanque": ("Aletas del tanque, color moto (principal)", "tanque", "pintura"),
    "tanque": ("Tanque, color moto (principal)", "tanque", "pintura"),
    "tapa_lateral": ("Tapas laterales, color moto (principal)", "tapa_lateral", "pintura"),
    "guardabarros_tras": ("Guardabarros trasero", "guardabarros_tras", "plastico_mate"),
    "portaplaca": ("Porta placa", "portaplaca", "plastico_mate"),
    "agarradera": ("Agarradera trasera, plastico mate", "otra", "plastico_mate"),
    "escape": ("Escape", "escape", "aluminio"),
    "motor": ("Motor", "motor", "motor"),
    "basculante": ("Basculante", "basculante", "chasis"),
    "posapies": ("Posapies", "posapies", "plastico_mate"),
    "chasis": ("Chasis", "chasis", "chasis"),
}
