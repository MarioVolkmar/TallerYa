# Ficha de la Hero Hunk 125R para ciclo.py, modo «despiece» (metodo de informes_noche/3d-tripo-entero/metodo.md):
# Tripo la entrego de UNA sola malla (61 mil triangulos, sin textura); preparar con giro 90.
# Solo se separa en partes con nombre (sin piezas propias, sin mover geometria).
# Coordenadas: x adelante, y arriba, z hacia el escape (derecha). Distancia entre ejes 1,319 m.
import numpy as np

from motor import O, Y, banda

EJES = 1.319
ISLAS = {"isla": 24, "isla_pintura": 120, "rigidas": ("llanta", "rin", "disco", "corona", "freno", "_quitar", "direccional")}
SOBRANTES = False


def cortar(m):
    x, y, z, az = m.x, m.y, m.z, m.az
    nx, ny = m.nx, m.ny
    xd, yd, Rd, rd = m.rueda(0.645, 0.30, 0.31)
    xt, yt, Rt, rt = m.rueda(-0.675, 0.30, 0.31)
    m.medidas.update(eje_del=[xd, yd], eje_tras=[xt, yt], R_del=Rd, R_tras=Rt)
    print(f"ruedas del ({xd:.3f},{yd:.3f}) R={Rd:.3f}  tras ({xt:.3f},{yt:.3f}) R={Rt:.3f}")
    pol = lambda P: m.poligono(x, y, P)

    # --- Luces (direccionales delanteras en varillas a los lados de la mascara; traseras bajo el colin)
    m.regla("ambar.direccional_del_der", Y([banda(x, 0.36, 0.56), banda(y, 0.885, 0.96), banda(z, 0.17, 0.31)]))
    m.regla("ambar.direccional_del_izq", Y([banda(x, 0.36, 0.56), banda(y, 0.885, 0.96), banda(-z, 0.15, 0.29)]))
    m.regla("ambar.direccional_tras_der", Y([banda(x, -1.03, -0.87), banda(y, 0.75, 0.83), banda(z, 0.075, 0.20)]))
    m.regla("ambar.direccional_tras_izq", Y([banda(x, -1.03, -0.87), banda(y, 0.75, 0.83), banda(-z, 0.075, 0.21)]))
    m.regla("stop.stop", Y([-0.72 - x, banda(y, 0.83, 0.97), 0.10 - az, -0.5 - nx]))
    m.regla("luz.faro", Y([x - 0.55, banda(y, 0.78, 0.94), 0.11 - az, nx - 0.25]))

    # --- Ruedas (disco delantero al lado +z; tambor atras +z y corona -z)
    m.regla("caucho.llanta_del", Y([rd - 0.255, Rd + 0.010 - rd, 0.09 - az]))
    m.regla("caucho.llanta_tras", Y([rt - 0.26, Rt + 0.010 - rt, 0.09 - az]))
    m.regla("disco.disco_del", Y([banda(rd, 0.06, 0.14), banda(z, 0.045, 0.075)]))
    m.regla("rin.rin_del", Y([0.2555 - rd, banda(z, -0.07, 0.08)]))
    m.regla("metal.corona", Y([0.14 - rt, banda(-z, 0.045, 0.09)]))
    m.regla("metal.freno_tras", Y([0.11 - rt, banda(z, 0.04, 0.09)]))
    m.regla("rin.rin_tras", Y([0.2605 - rt, 0.09 - az]))

    # --- Tren delantero
    df = m.recta(x, y, (xd, yd), (0.33, 1.03))
    m.regla("oscuro.caliper_del", Y([banda(x, 0.48, 0.64), banda(y, 0.27, 0.47), banda(z, 0.05, 0.14), 0.21 - rd, df - 0.03]))
    m.regla("cromo.barras", Y([0.035 - df, banda(az, 0.04, 0.13), banda(y, 0.58, 0.92)]))
    m.regla("metal.horquilla", Y([0.05 - df, banda(az, 0.04, 0.13), 0.65 - y, x - 0.43, y - yd + 0.05]))
    m.regla("pintura.guardabarros_del", Y([banda(rd, Rd - 0.01, Rd + 0.08), banda(y, 0.48, 0.68), 0.085 - az, df - 0.035]))

    # --- Manubrio, espejos, tablero y mascara
    m.regla("espejo.espejo_der", Y([y - 1.12, z - 0.18, 0.42 - x]))
    m.regla("espejo.espejo_izq", Y([y - 1.12, -z - 0.18, 0.42 - x]))
    m.regla("caucho.puno_der", Y([banda(y, 1.00, 1.12), z - 0.30]))
    m.regla("caucho.puno_izq", Y([banda(y, 1.00, 1.12), -z - 0.30]))
    m.regla("oscuro.tablero", Y([banda(x, 0.36, 0.50), banda(y, 1.02, 1.12), 0.10 - az]))
    m.regla("oscuro.manubrio", Y([y - 1.00, 0.46 - x, x - 0.10]))
    m.regla("pintura.farola", Y([banda(x, 0.40, 0.68), banda(y, 0.76, 1.11), 0.17 - az]))

    # --- Carroceria
    COLA = [(-0.95, 0.94), (-0.90, 1.00), (-0.65, 0.98), (-0.47, 0.92), (-0.44, 0.82), (-0.60, 0.79), (-0.92, 0.84)]
    ASIENTO = [(-0.63, 0.94), (-0.45, 0.93), (-0.30, 0.92), (-0.13, 0.91), (-0.12, 0.81), (-0.40, 0.80), (-0.62, 0.84)]
    TANQUE = [(-0.17, 0.86), (-0.08, 0.97), (0.10, 1.01), (0.27, 1.00), (0.38, 0.95), (0.42, 0.86), (0.36, 0.79), (0.10, 0.77), (-0.15, 0.79)]
    ALETA = [(0.00, 0.86), (0.40, 0.86), (0.47, 0.72), (0.43, 0.55), (0.28, 0.52), (0.05, 0.60)]
    TAPA = [(-0.48, 0.81), (-0.12, 0.80), (-0.08, 0.60), (-0.30, 0.56), (-0.48, 0.63)]
    m.regla("asiento.asiento", Y([pol(ASIENTO), 0.15 - az, ny + 0.2]))
    m.regla("pintura.colin", Y([pol(COLA), 0.22 - az]))
    m.regla("pintura.aleta_tanque", Y([pol(ALETA), az - 0.10]))
    m.regla("pintura.tanque", Y([pol(TANQUE), 0.21 - az]))
    m.regla("pintura.tapa_lateral", Y([pol(TAPA), az - 0.07]))
    m.regla("plastico.guardabarros_tras", Y([banda(rt, Rt + 0.005, Rt + 0.09), y - 0.38, xt + 0.05 - x, 0.12 - az]))
    m.regla("plastico.portaplaca", Y([-0.91 - x, banda(y, 0.50, 0.85), 0.10 - az]))

    # --- Mecanica a la vista
    ESCAPE = [(-0.79, 0.43), (-0.62, 0.47), (-0.35, 0.44), (-0.20, 0.32), (0.05, 0.22), (0.25, 0.26), (0.25, 0.13), (0.0, 0.12), (-0.30, 0.22), (-0.79, 0.23)]
    m.regla("metal.escape", Y([pol(ESCAPE), z - 0.07]))
    m.regla("resorte.amortiguador", Y([banda(x, -0.36, -0.14), banda(y, 0.40, 0.68), 0.06 - az]))
    m.regla("oscuro.posapies", Y([banda(y, 0.22, 0.42), banda(x, -0.58, 0.15), az - 0.15]))
    MOTOR = [(-0.27, 0.24), (-0.28, 0.52), (-0.10, 0.64), (0.15, 0.64), (0.29, 0.50), (0.29, 0.26), (0.12, 0.18), (-0.15, 0.18)]
    m.regla("motor.motor", Y([pol(MOTOR), 0.17 - az]))
    BASC = [(-0.72, 0.25), (-0.72, 0.38), (-0.25, 0.45), (-0.17, 0.43), (-0.17, 0.32), (-0.25, 0.30)]
    m.regla("chasis.basculante", Y([pol(BASC), az - 0.04]))
    m.resto("chasis.chasis")


# Pre-etiquetas para /garaje/etiquetar-3d/ (despiezar.py): nombre de la regla (tras el punto) -> (texto, pieza, acabado).
# Hunk 125R roja/gris con negro (fotos Galgo): tanque, aletas, colin, tapas, mascara y guardabarros delantero del color de la moto.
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
    "guardabarros_tras": ("Guardabarros trasero", "guardabarros_tras", "plastico_mate"),
    "portaplaca": ("Porta placa", "portaplaca", "plastico_mate"),
    "escape": ("Escape", "escape", "aluminio"),
    "amortiguador": ("Amortiguador trasero (monoshock)", "amortiguador", "aluminio"),
    "motor": ("Motor", "motor", "motor"),
    "basculante": ("Basculante", "basculante", "plastico_mate"),
    "posapies": ("Posapies", "posapies", "plastico_mate"),
    "chasis": ("Chasis", "chasis", "chasis"),
}
