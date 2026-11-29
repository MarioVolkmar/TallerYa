# Ficha de la TVS Apache RTR 160 4V para ciclo.py, modo «despiece» (Tripo de UNA malla, 61 mil triangulos, sin textura;
# 28-nov-2026, metodo de informes_noche/3d-tripo-entero/metodo.md). El GLB llego como «modelo-3d-raider160.glb», pero
# es una Apache RTR 160 4V (la Raider 160 no existe). Tripo la dejo girada 37 grados en planta: preparar.py con giro 52,6.
# Solo separa partes con nombre: sin piezas propias ni geometria movida. Coordenadas: x adelante, y arriba, z hacia el
# escape (derecha). Entre ejes 1,300 m (ficha TVS de la RTR 160 4V).
import numpy as np

from motor import O, Y, banda

EJES = 1.300
ISLAS = {"isla": 24, "isla_pintura": 120, "rigidas": ("llanta", "rin", "disco", "corona", "freno", "_quitar", "direccional")}
SOBRANTES = False


def cortar(m):
    x, y, z, az = m.x, m.y, m.z, m.az
    nx, ny = m.nx, m.ny
    # (centros con la vuelta entera sin los sectores con guardabarros: circulo.py)
    xd, yd, Rd = 0.6497, 0.2546, 0.2580
    xt, yt, Rt = -0.6450, 0.2612, 0.2630
    rd, rt = np.hypot(x - xd, y - yd), np.hypot(x - xt, y - yt)
    ad, at = np.degrees(np.arctan2(y - yd, x - xd)), np.degrees(np.arctan2(y - yt, x - xt))
    m.medidas.update(eje_del=[xd, yd], eje_tras=[xt, yt], R_del=Rd, R_tras=Rt)
    pol = lambda P: m.poligono(x, y, P)

    # --- Luces
    m.regla("ambar.direccional_del_der", Y([banda(x, 0.32, 0.43), banda(y, 0.765, 0.815), banda(z, 0.10, 0.16)]))
    m.regla("ambar.direccional_del_izq", Y([banda(x, 0.42, 0.56), banda(y, 0.70, 0.82), banda(-z, 0.12, 0.23)]))
    m.regla("ambar.direccional_tras_der", Y([banda(x, -0.85, -0.79), banda(y, 0.61, 0.65), banda(z, 0.09, 0.16)]))
    m.regla("ambar.direccional_tras_izq", Y([banda(x, -0.82, -0.75), banda(y, 0.60, 0.70), banda(-z, 0.11, 0.19)]))
    m.regla("stop.stop", Y([-0.74 - x, banda(y, 0.68, 0.80), 0.065 - az, -0.3 - nx]))
    m.regla("luz.faro", Y([x - 0.54, banda(y, 0.62, 0.78), 0.08 - az, nx - 0.40]))

    # --- Ruedas: llanta, rin; disco adelante (+z); disco trasero (+z) y corona (-z) atras
    # Tripo pego los guardabarros a la llanta (mismo radio): en su sector la llanta llega solo a R - 2 mm y lo de afuera es guardabarros
    m.regla("caucho.llanta_del", Y([rd - 0.183, Rd + 0.007 - rd, 0.065 - az, O([-banda(ad, 58, 135), 0.256 - rd])]))
    m.regla("caucho.llanta_tras", Y([rt - 0.168, Rt + 0.003 - rt, 0.08 - az, O([-banda(at, 45, 170), 0.262 - rt])]))
    m.regla("disco.disco_del", Y([banda(rd, 0.03, 0.130), banda(z, 0.018, 0.045)]))
    m.regla("rin.rin_del", Y([0.184 - rd, 0.045 - az]))
    m.regla("disco.disco_tras", Y([banda(rt, 0.03, 0.115), banda(z, 0.038, 0.068)]))
    m.regla("metal.corona", Y([0.105 - rt, banda(-z, 0.05, 0.09)]))
    m.regla("rin.rin_tras", Y([0.169 - rt, 0.05 - az]))

    # --- Tren delantero
    df = m.recta(x, y, (xd, yd), (0.385, 0.82))
    m.regla("oscuro.caliper_del", Y([0.16 - rd, rd - 0.06, banda(z, 0.03, 0.11), df - 0.036, x - xd + 0.15]))
    m.regla("cromo.barras", Y([0.045 - df, banda(az, 0.035, 0.12), banda(y, 0.55, 0.82)]))
    m.regla("metal.horquilla", Y([0.050 - df, banda(az, 0.035, 0.12), 0.55 - y, y - 0.20]))
    m.regla("pintura.guardabarros_del", Y([banda(rd, 0.254, Rd + 0.08), banda(ad, 50, 160), 0.075 - az]))

    # --- Manubrio, espejos, tablero
    m.regla("espejo.espejo_der", Y([y - 0.92, z - 0.15]))
    m.regla("espejo.espejo_izq", Y([y - 0.92, -z - 0.15]))
    m.regla("caucho.puno_der", Y([banda(y, 0.82, 0.89), z - 0.19, x - 0.215]))  # manubrio girado: el puno derecho queda atras
    m.regla("caucho.puno_izq", Y([banda(y, 0.78, 0.92), -z - 0.27]))
    m.regla("oscuro.tablero", Y([banda(x, 0.36, 0.52), banda(y, 0.80, 0.92), 0.08 - az]))
    m.regla("oscuro.manubrio", Y([y - 0.80, 0.46 - x, x - 0.05, O([x - 0.13, az - 0.13])]))  # sin la cima del tanque
    m.regla("pintura.farola", Y([banda(x, 0.38, 0.72), banda(y, 0.58, 0.92), 0.16 - az]))

    # --- Carroceria
    COLA = [(-0.90, 0.68), (-0.88, 0.82), (-0.70, 0.82), (-0.45, 0.70), (-0.40, 0.58), (-0.60, 0.56), (-0.86, 0.62)]
    ASIENTO = [(-0.78, 0.79), (-0.55, 0.74), (-0.30, 0.68), (-0.12, 0.71), (-0.12, 0.60), (-0.35, 0.58), (-0.60, 0.64), (-0.78, 0.71)]
    TANQUE = [(-0.15, 0.68), (-0.12, 0.80), (0.05, 0.84), (0.25, 0.83), (0.40, 0.76), (0.42, 0.64), (0.25, 0.62), (0.00, 0.62)]
    ALETA = [(-0.02, 0.72), (0.38, 0.75), (0.44, 0.62), (0.42, 0.48), (0.25, 0.48), (0.05, 0.52), (-0.05, 0.62)]
    TAPA = [(-0.46, 0.62), (-0.12, 0.64), (-0.04, 0.56), (-0.10, 0.45), (-0.40, 0.48)]
    QUILLA = [(-0.12, 0.30), (0.10, 0.33), (0.43, 0.40), (0.44, 0.30), (0.25, 0.17), (-0.08, 0.16)]
    m.regla("asiento.asiento", Y([pol(ASIENTO), 0.15 - az, ny + 0.2]))
    m.regla("pintura.colin", Y([pol(COLA), 0.17 - az]))
    m.regla("pintura.aleta_tanque", Y([pol(ALETA), az - 0.10]))
    m.regla("pintura.tanque", Y([pol(TANQUE), 0.17 - az]))
    m.regla("pintura.tapa_lateral", Y([pol(TAPA), az - 0.06]))
    m.regla("plastico.portaplaca", Y([-0.86 - x, banda(y, 0.30, 0.70), 0.18 - az]))
    m.regla("plastico.guardabarros_tras", Y([banda(rt, 0.260, Rt + 0.07), banda(at, 40, 175), 0.10 - az]))
    m.regla("oscuro.agarradera", Y([banda(x, -0.92, -0.55), banda(y, 0.76, 0.90), az - 0.07]))

    # --- Mecanica a la vista
    ESCAPE = [(-0.80, 0.46), (-0.74, 0.53), (-0.55, 0.51), (-0.30, 0.41), (-0.05, 0.31), (0.22, 0.23), (0.26, 0.15), (0.00, 0.15), (-0.35, 0.24), (-0.80, 0.36)]
    m.regla("metal.escape", Y([pol(ESCAPE), z - 0.05]))
    m.regla("oscuro.quilla", Y([pol(QUILLA), 0.16 - az, 0.32 - y]))
    MOTOR = [(-0.30, 0.25), (-0.32, 0.48), (-0.05, 0.56), (0.15, 0.56), (0.30, 0.46), (0.30, 0.25), (0.10, 0.17), (-0.15, 0.18)]
    m.regla("motor.motor", Y([pol(MOTOR), 0.16 - az]))
    BASC = [(-0.66, 0.21), (-0.66, 0.33), (-0.25, 0.41), (-0.18, 0.39), (-0.18, 0.28), (-0.30, 0.25)]
    m.regla("chasis.basculante", Y([pol(BASC), az - 0.04]))
    m.regla("oscuro.posapies", Y([banda(y, 0.20, 0.34), banda(x, -0.50, 0.25), az - 0.13]))
    m.resto("chasis.chasis")


# Pre-etiquetas (despiezar.py): regla -> (texto, pieza, acabado). Apache RTR 160 4V negra (foto de Galgo): tanque,
# aletas, colin, tapas, farola y guardabarros delantero del color de la moto; quilla negra.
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
    "disco_tras": ("Disco de freno trasero", "disco_tras", "aluminio"),
    "corona": ("Corona y cadena", "cadena", "motor"),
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
    "quilla": ("Quilla, plastico mate", "bajos", "plastico_mate"),
    "motor": ("Motor", "motor", "motor"),
    "basculante": ("Basculante", "basculante", "chasis"),
    "posapies": ("Posapies", "posapies", "plastico_mate"),
    "chasis": ("Chasis", "chasis", "chasis"),
}
