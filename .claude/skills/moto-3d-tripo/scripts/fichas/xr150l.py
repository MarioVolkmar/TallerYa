# Ficha de la Honda XR 150L para ciclo.py, modo «despiece» (Tripo de UNA malla, 62 mil triangulos, sin textura; tanda
# 28-nov-2026, metodo de informes_noche/3d-tripo-entero/metodo.md). Solo separa partes con nombre: sin piezas propias
# ni geometria movida. Coordenadas: x adelante, y arriba, z hacia el escape (derecha). Entre ejes 1,347 m.
import numpy as np

from motor import Y, banda

EJES = 1.347
ISLAS = {"isla": 24, "isla_pintura": 120, "rigidas": ("llanta", "rin", "disco", "corona", "freno", "_quitar", "direccional")}
SOBRANTES = False


def cortar(m):
    x, y, z, az = m.x, m.y, m.z, m.az
    nx, ny = m.nx, m.ny
    # (centros con la vuelta entera sin los sectores con guardabarros: circulo.py; redondez 9 y 4 mm)
    xd, yd, Rd = 0.6698, 0.3058, 0.3053
    xt, yt, Rt = -0.6740, 0.3028, 0.2978
    rd, rt = np.hypot(x - xd, y - yd), np.hypot(x - xt, y - yt)
    m.medidas.update(eje_del=[xd, yd], eje_tras=[xt, yt], R_del=Rd, R_tras=Rt)
    pol = lambda P: m.poligono(x, y, P)

    # --- Luces
    m.regla("ambar.direccional_del_der", Y([banda(x, 0.30, 0.50), banda(y, 0.90, 1.02), banda(z, 0.16, 0.28)]))
    m.regla("ambar.direccional_del_izq", Y([banda(x, 0.30, 0.50), banda(y, 0.90, 1.02), banda(-z, 0.16, 0.28)]))
    m.regla("ambar.direccional_tras_der", Y([banda(x, -1.10, -0.94), banda(y, 0.70, 0.84), banda(z, 0.06, 0.20)]))
    m.regla("ambar.direccional_tras_izq", Y([banda(x, -1.10, -0.94), banda(y, 0.70, 0.84), banda(-z, 0.06, 0.20)]))
    m.regla("stop.stop", Y([-0.90 - x, banda(y, 0.76, 0.90), 0.075 - az, -0.3 - nx]))
    m.regla("luz.faro", Y([x - 0.42, banda(y, 0.86, 1.06), 0.10 - az, nx - 0.30]))

    # --- Ruedas de rayos: llanta, rin (aro, rayos y manzana); disco adelante (-z); corona (-z) y tambor (+z) atras
    m.regla("caucho.llanta_del", Y([rd - 0.205, 0.312 - rd, 0.047 - az]))
    m.regla("caucho.llanta_tras", Y([rt - 0.199, 0.305 - rt, 0.047 - az]))
    m.regla("disco.disco_del", Y([banda(rd, 0.035, 0.132), banda(-z, 0.033, 0.058)]))
    m.regla("rin.rin_del", Y([0.206 - rd, 0.05 - az]))  # (con 0,06 se llevaba un pedazo de la botella: bulto arriba-atras)
    m.regla("metal.corona", Y([0.12 - rt, banda(-z, 0.053, 0.082)]))
    m.regla("metal.freno_tras", Y([0.10 - rt, banda(z, 0.045, 0.075)]))
    m.regla("rin.rin_tras", Y([0.200 - rt, 0.055 - az]))

    # --- Tren delantero
    df = m.recta(x, y, (xd, yd), (0.42, 1.00))
    m.regla("oscuro.caliper_del", Y([0.17 - rd, rd - 0.06, banda(-z, 0.04, 0.12), df - 0.034, x - xd + 0.15]))
    m.regla("cromo.barras", Y([0.032 - df, banda(az, 0.05, 0.12), banda(y, 0.50, 0.85)]))
    m.regla("metal.horquilla", Y([0.045 - df, banda(az, 0.05, 0.12), 0.50 - y, y - 0.20]))
    m.regla("plastico.guardabarros_del", Y([banda(x, 0.40, 0.96), banda(y, 0.62, 0.86), 0.10 - az, rd - 0.25]))

    # --- Manubrio, espejos, tablero, farola
    m.regla("espejo.espejo_der", Y([y - 1.12, z - 0.18]))
    m.regla("espejo.espejo_izq", Y([y - 1.12, -z - 0.18]))
    m.regla("caucho.puno_der", Y([banda(y, 0.98, 1.12), z - 0.31]))
    m.regla("caucho.puno_izq", Y([banda(y, 0.98, 1.12), -z - 0.31]))
    m.regla("oscuro.tablero", Y([banda(x, 0.28, 0.42), banda(y, 1.02, 1.12), 0.09 - az]))
    m.regla("oscuro.manubrio", Y([y - 0.99, 0.45 - x, x - 0.10]))
    m.regla("plastico.farola", Y([banda(x, 0.32, 0.56), banda(y, 0.84, 1.12), 0.14 - az]))

    # --- Carroceria
    COLA = [(-1.06, 0.80), (-1.00, 0.90), (-0.70, 0.90), (-0.55, 0.85), (-0.50, 0.76), (-0.70, 0.70), (-0.98, 0.70)]
    PARRILLA = [(-1.02, 0.97), (-0.62, 0.97), (-0.60, 0.88), (-1.02, 0.88)]
    ASIENTO = [(-0.70, 0.93), (-0.40, 0.93), (-0.05, 0.92), (0.05, 0.86), (0.00, 0.80), (-0.30, 0.82), (-0.70, 0.86)]
    TANQUE = [(-0.05, 0.80), (0.00, 0.90), (0.15, 0.96), (0.32, 0.93), (0.40, 0.86), (0.35, 0.78), (0.10, 0.75)]
    ALETA = [(0.05, 0.84), (0.35, 0.84), (0.45, 0.74), (0.40, 0.60), (0.25, 0.55), (0.10, 0.62), (0.02, 0.74)]
    TAPA = [(-0.55, 0.82), (-0.20, 0.80), (-0.05, 0.75), (-0.10, 0.58), (-0.35, 0.55), (-0.55, 0.65)]
    m.regla("oscuro.parrilla", Y([pol(PARRILLA), 0.14 - az, ny - 0.2]))
    m.regla("asiento.asiento", Y([pol(ASIENTO), 0.15 - az, ny + 0.2]))
    m.regla("plastico.guardabarros_tras", Y([pol(COLA), 0.16 - az]))
    m.regla("pintura.aleta_tanque", Y([pol(ALETA), az - 0.10]))
    m.regla("pintura.tanque", Y([pol(TANQUE), 0.17 - az]))
    m.regla("pintura.tapa_lateral", Y([pol(TAPA), az - 0.07]))
    m.regla("plastico.portaplaca", Y([-0.98 - x, banda(y, 0.50, 0.80), 0.12 - az]))

    # --- Mecanica a la vista
    ESCAPE = [(-0.80, 0.62), (-0.74, 0.70), (-0.40, 0.66), (-0.15, 0.55), (0.05, 0.45), (0.15, 0.32), (0.08, 0.26), (-0.05, 0.38), (-0.40, 0.50), (-0.80, 0.54)]
    m.regla("metal.escape", Y([pol(ESCAPE), z - 0.07]))
    MOTOR = [(-0.20, 0.22), (-0.22, 0.48), (-0.05, 0.66), (0.12, 0.66), (0.22, 0.50), (0.22, 0.25), (0.10, 0.16), (-0.10, 0.17)]
    m.regla("motor.motor", Y([pol(MOTOR), 0.15 - az]))
    BASC = [(-0.70, 0.27), (-0.70, 0.36), (-0.20, 0.44), (-0.12, 0.42), (-0.12, 0.32), (-0.20, 0.30)]
    m.regla("chasis.basculante", Y([pol(BASC), az - 0.04]))
    m.regla("oscuro.posapies", Y([banda(y, 0.20, 0.34), banda(x, -0.45, 0.20), az - 0.13]))
    m.resto("chasis.chasis")


# Pre-etiquetas (despiezar.py): regla -> (texto, pieza, acabado). XR 150L roja (fotos): tanque, aletas y tapas del color
# de la moto; guardabarros, farola y cola en plastico (blanco/negro segun el color de fabrica).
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
    "parrilla": ("Parrilla trasera", "parrilla", "plastico_mate"),
    "asiento": ("Asiento", "asiento", "vinilo"),
    "guardabarros_tras": ("Guardabarros trasero y cola, color moto (principal)", "guardabarros_tras", "pintura"),
    "aleta_tanque": ("Aletas del tanque, color moto (principal)", "tanque", "pintura"),
    "tanque": ("Tanque, color moto (principal)", "tanque", "pintura"),
    "tapa_lateral": ("Tapas laterales, color moto (principal)", "tapa_lateral", "pintura"),
    "portaplaca": ("Porta placa", "portaplaca", "plastico_mate"),
    "escape": ("Escape", "escape", "aluminio"),
    "motor": ("Motor", "motor", "motor"),
    "basculante": ("Basculante", "basculante", "chasis"),
    "posapies": ("Posapies", "posapies", "plastico_mate"),
    "chasis": ("Chasis", "chasis", "chasis"),
}
