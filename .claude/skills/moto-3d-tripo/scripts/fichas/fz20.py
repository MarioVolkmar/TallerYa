# Ficha de la Yamaha FZ 2.0 para ciclo.py, modo «despiece» (metodo de informes_noche/3d-tripo-entero/metodo.md):
# Tripo la entrego de UNA sola malla (63 mil triangulos, sin textura) y girada 17 grados en planta (preparar con giro 73.2).
# Solo se separa en partes con nombre (sin piezas propias, sin mover geometria).
# Coordenadas: x adelante, y arriba, z hacia el escape (derecha). Distancia entre ejes 1,334 m.
import numpy as np

from motor import O, Y, banda

EJES = 1.334
ISLAS = {"isla": 24, "isla_pintura": 120, "rigidas": ("llanta", "rin", "disco", "corona", "freno", "_quitar", "direccional")}
SOBRANTES = False


def cortar(m):
    x, y, z, az = m.x, m.y, m.z, m.az
    nx, ny = m.nx, m.ny
    xd, yd, Rd, rd = m.rueda(0.668, 0.291, 0.289)
    xt, yt, Rt, rt = m.rueda(-0.647, 0.336, 0.328)
    m.medidas.update(eje_del=[xd, yd], eje_tras=[xt, yt], R_del=Rd, R_tras=Rt)
    print(f"ruedas del ({xd:.3f},{yd:.3f}) R={Rd:.3f}  tras ({xt:.3f},{yt:.3f}) R={Rt:.3f}")
    pol = lambda P: m.poligono(x, y, P)

    # --- Luces
    m.regla("ambar.direccional_del_der", Y([banda(x, 0.43, 0.54), banda(y, 0.73, 0.81), banda(z, 0.10, 0.24)]))
    m.regla("ambar.direccional_del_izq", Y([banda(x, 0.43, 0.54), banda(y, 0.73, 0.81), banda(-z, 0.10, 0.24)]))
    m.regla("ambar.direccional_tras_der", Y([banda(x, -0.96, -0.85), banda(y, 0.725, 0.785), banda(z, 0.06, 0.24)]))
    m.regla("ambar.direccional_tras_izq", Y([banda(x, -0.96, -0.85), banda(y, 0.725, 0.785), banda(-z, 0.06, 0.24)]))
    m.regla("stop.stop", Y([-0.84 - x, banda(y, 0.785, 0.87), 0.08 - az, -0.3 - nx]))
    m.regla("luz.faro", Y([x - 0.50, banda(y, 0.72, 0.90), 0.09 - az, nx - 0.25]))

    # --- Ruedas
    m.regla("caucho.llanta_del", Y([rd - 0.245, Rd + 0.010 - rd, 0.06 - az]))
    m.regla("caucho.llanta_tras", Y([rt - 0.268, Rt + 0.010 - rt, 0.08 - az]))
    m.regla("disco.disco_del", Y([banda(rd, 0.06, 0.13), banda(z, 0.038, 0.064)]))
    m.regla("rin.rin_del", Y([0.2455 - rd, banda(z, -0.06, 0.075)]))
    m.regla("metal.corona", Y([0.14 - rt, banda(-z, 0.075, 0.12)]))
    m.regla("metal.freno_tras", Y([0.11 - rt, banda(z, 0.035, 0.07)]))
    m.regla("rin.rin_tras", Y([0.2685 - rt, 0.075 - az]))

    # --- Tren delantero
    df = m.recta(x, y, (xd, yd), (0.30, 0.94))
    m.regla("oscuro.caliper_del", Y([banda(x, 0.47, 0.63), banda(y, 0.27, 0.46), banda(z, 0.05, 0.12), 0.20 - rd, df - 0.03]))
    m.regla("cromo.barras", Y([0.032 - df, banda(az, 0.04, 0.12), banda(y, 0.55, 0.85)]))
    m.regla("metal.horquilla", Y([0.045 - df, banda(az, 0.04, 0.12), 0.62 - y, x - 0.45, y - yd + 0.05]))
    m.regla("pintura.guardabarros_del", Y([banda(rd, Rd - 0.01, Rd + 0.08), banda(y, 0.45, 0.66), 0.075 - az, df - 0.035]))

    # --- Manubrio, espejos, tablero y mascara
    m.regla("espejo.espejo_der", Y([y - 1.08, z - 0.18, 0.40 - x]))
    m.regla("espejo.espejo_izq", Y([y - 1.08, -z - 0.18, 0.40 - x]))
    m.regla("caucho.puno_der", Y([banda(y, 0.94, 1.07), z - 0.27]))
    m.regla("caucho.puno_izq", Y([banda(y, 0.94, 1.07), -z - 0.27]))
    m.regla("oscuro.tablero", Y([banda(x, 0.28, 0.43), banda(y, 0.95, 1.06), 0.10 - az]))
    m.regla("oscuro.manubrio", Y([y - 0.94, 0.42 - x, x - 0.08]))
    m.regla("pintura.farola", Y([banda(x, 0.38, 0.64), banda(y, 0.70, 1.06), 0.17 - az]))

    # --- Carroceria
    COLA = [(-1.01, 0.80), (-0.95, 0.96), (-0.75, 0.96), (-0.55, 0.89), (-0.48, 0.80), (-0.60, 0.72), (-0.85, 0.70), (-0.99, 0.74)]
    ASIENTO = [(-0.74, 0.91), (-0.50, 0.89), (-0.30, 0.87), (-0.17, 0.85), (-0.16, 0.77), (-0.40, 0.76), (-0.62, 0.80), (-0.76, 0.85)]
    TANQUE = [(-0.25, 0.80), (-0.15, 0.91), (0.00, 0.96), (0.15, 0.97), (0.28, 0.94), (0.37, 0.86), (0.35, 0.75), (0.10, 0.72), (-0.15, 0.74)]
    ALETA = [(0.10, 0.80), (0.37, 0.82), (0.41, 0.66), (0.36, 0.50), (0.24, 0.48), (0.12, 0.60)]
    TAPA = [(-0.42, 0.74), (-0.15, 0.73), (-0.12, 0.55), (-0.25, 0.45), (-0.42, 0.55)]
    m.regla("oscuro.agarradera", Y([banda(x, -0.82, -0.55), banda(y, 0.82, 0.96), az - 0.15]))
    m.regla("asiento.asiento", Y([pol(ASIENTO), 0.15 - az, ny + 0.2]))
    m.regla("pintura.colin", Y([pol(COLA), 0.20 - az]))
    m.regla("pintura.aleta_tanque", Y([pol(ALETA), az - 0.10]))
    m.regla("pintura.tanque", Y([pol(TANQUE), 0.19 - az]))
    m.regla("pintura.tapa_lateral", Y([pol(TAPA), az - 0.07]))
    m.regla("plastico.portaplaca", Y([-0.86 - x, banda(y, 0.30, 0.73), 0.20 - az]))

    # --- Mecanica a la vista
    ESCAPE = [(-0.79, 0.50), (-0.62, 0.57), (-0.35, 0.50), (-0.20, 0.33), (0.05, 0.22), (0.23, 0.26), (0.23, 0.13), (0.0, 0.12), (-0.30, 0.24), (-0.79, 0.35)]
    m.regla("metal.escape", Y([pol(ESCAPE), z - 0.06]))
    m.regla("resorte.amortiguador", Y([banda(x, -0.42, -0.20), banda(y, 0.40, 0.66), 0.06 - az]))
    m.regla("oscuro.posapies", Y([banda(y, 0.22, 0.40), banda(x, -0.58, 0.15), az - 0.15]))
    MOTOR = [(-0.32, 0.25), (-0.33, 0.50), (-0.15, 0.62), (0.10, 0.62), (0.25, 0.50), (0.25, 0.28), (0.10, 0.19), (-0.15, 0.19)]
    m.regla("motor.motor", Y([pol(MOTOR), 0.17 - az]))
    BASC = [(-0.71, 0.27), (-0.71, 0.41), (-0.25, 0.48), (-0.17, 0.45), (-0.17, 0.32), (-0.25, 0.32)]
    m.regla("chasis.basculante", Y([pol(BASC), az - 0.04]))
    m.resto("chasis.chasis")


# Pre-etiquetas para /garaje/etiquetar-3d/ (despiezar.py): nombre de la regla (tras el punto) -> (texto, pieza, acabado).
# FZ 2.0 gris mate (fotos Galgo): tanque, aletas, colin, tapas, mascara y guardabarros delantero del color de la moto.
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
    "corona": ("Corona y cadena", "cadena", "aluminio"),
    "freno_tras": ("Freno trasero de tambor", "freno_tras", "aluminio"),
    "rin_tras": ("Rin trasero", "rin_tras", "aluminio"),
    "caliper_del": ("Caliper del freno delantero", "otra", "aluminio"),
    "barras": ("Barras de la horquilla, cromo", "horquilla", "cromo"),
    "horquilla": ("Botellas de la horquilla, aluminio", "horquilla", "aluminio"),
    "guardabarros_del": ("Guardabarros delantero, color moto (principal)", "guardabarros_del", "pintura"),
    "espejo_der": ("Espejo derecho", "espejo", "plastico_mate"),
    "espejo_izq": ("Espejo izquierdo", "espejo", "plastico_mate"),
    "puno_der": ("Puno derecho, caucho", "puno", "caucho"),
    "puno_izq": ("Puno izquierdo, caucho", "puno", "caucho"),
    "tablero": ("Tablero", "tablero", "plastico_mate"),
    "manubrio": ("Manubrio y mandos", "manubrio", "plastico_mate"),
    "farola": ("Mascara de la farola, color moto (principal)", "frente", "pintura"),
    "asiento": ("Asiento", "asiento", "vinilo"),
    "colin": ("Colin, color moto (principal)", "colin", "pintura"),
    "aleta_tanque": ("Aletas del tanque, color moto (principal)", "carenado", "pintura"),
    "tanque": ("Tanque, color moto (principal)", "tanque", "pintura"),
    "tapa_lateral": ("Tapas laterales, color moto (principal)", "tapa_lateral", "pintura"),
    "portaplaca": ("Porta placa", "portaplaca", "plastico_mate"),
    "agarradera": ("Agarradera", "otra", "plastico_mate"),
    "escape": ("Escape", "escape", "aluminio"),
    "amortiguador": ("Amortiguador trasero (monoshock)", "amortiguador", "aluminio"),
    "motor": ("Motor", "motor", "motor"),
    "basculante": ("Basculante", "basculante", "plastico_mate"),
    "posapies": ("Posapies", "posapies", "plastico_mate"),
    "chasis": ("Chasis", "chasis", "chasis"),
}
