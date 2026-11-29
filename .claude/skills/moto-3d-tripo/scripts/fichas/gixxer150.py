# Ficha de la Suzuki Gixxer 150 para ciclo.py, modo «despiece» (metodo de informes_noche/3d-tripo-entero/metodo.md):
# Tripo la entrego de UNA sola malla (63 mil triangulos, sin textura); preparar con giro 90.
# Solo se separa en partes con nombre (sin piezas propias, sin mover geometria).
# Coordenadas: x adelante, y arriba, z hacia el escape (derecha). Distancia entre ejes 1,335 m.
import numpy as np

from motor import O, Y, banda

EJES = 1.335
ISLAS = {"isla": 24, "isla_pintura": 120, "rigidas": ("llanta", "rin", "disco", "corona", "freno", "_quitar", "direccional")}
SOBRANTES = False


def cortar(m):
    x, y, z, az = m.x, m.y, m.z, m.az
    nx, ny = m.nx, m.ny
    xd, yd, Rd, rd = m.rueda(0.665, 0.29, 0.29)
    xt, yt, Rt, rt = m.rueda(-0.665, 0.29, 0.29)
    m.medidas.update(eje_del=[xd, yd], eje_tras=[xt, yt], R_del=Rd, R_tras=Rt)
    print(f"ruedas del ({xd:.3f},{yd:.3f}) R={Rd:.3f}  tras ({xt:.3f},{yt:.3f}) R={Rt:.3f}")
    pol = lambda P: m.poligono(x, y, P)

    # --- Luces
    m.regla("ambar.direccional_del_der", Y([banda(x, 0.43, 0.54), banda(y, 0.775, 0.855), banda(z, 0.09, 0.26)]))
    m.regla("ambar.direccional_del_izq", Y([banda(x, 0.43, 0.54), banda(y, 0.775, 0.855), banda(-z, 0.09, 0.26)]))
    # (traseras: puntas de la barra del portaplaca)
    m.regla("ambar.direccional_tras_der", Y([banda(x, -0.98, -0.85), banda(y, 0.715, 0.775), banda(z, 0.14, 0.26)]))
    m.regla("ambar.direccional_tras_izq", Y([banda(x, -0.98, -0.85), banda(y, 0.715, 0.775), banda(-z, 0.14, 0.26)]))
    m.regla("stop.stop", Y([-0.80 - x, banda(y, 0.76, 0.93), 0.07 - az, -0.4 - nx]))
    m.regla("luz.faro", Y([x - 0.53, banda(y, 0.66, 0.87), 0.10 - az, nx - 0.25]))

    # --- Ruedas (disco delantero y trasero al lado +z; corona al -z)
    m.regla("caucho.llanta_del", Y([rd - 0.235, Rd + 0.010 - rd, 0.075 - az]))
    m.regla("caucho.llanta_tras", Y([rt - 0.245, Rt + 0.010 - rt, 0.09 - az]))
    m.regla("disco.disco_del", Y([banda(rd, 0.06, 0.14), banda(z, 0.062, 0.10)]))
    m.regla("rin.rin_del", Y([0.2355 - rd, banda(z, -0.07, 0.065)]))
    m.regla("metal.corona", Y([0.14 - rt, banda(-z, 0.035, 0.09)]))
    m.regla("disco.freno_tras", Y([0.14 - rt, banda(z, 0.092, 0.13)]))
    m.regla("rin.rin_tras", Y([0.2455 - rt, 0.09 - az]))

    # --- Tren delantero
    df = m.recta(x, y, (xd, yd), (0.37, 0.93))
    m.regla("oscuro.caliper_del", Y([banda(x, 0.50, 0.64), banda(y, 0.27, 0.45), banda(z, 0.06, 0.14), 0.21 - rd, df - 0.03]))
    m.regla("cromo.barras", Y([0.035 - df, banda(az, 0.04, 0.13), banda(y, 0.55, 0.88)]))
    m.regla("metal.horquilla", Y([0.05 - df, banda(az, 0.04, 0.13), 0.62 - y, x - 0.45, y - yd + 0.05]))
    m.regla("pintura.guardabarros_del", Y([banda(rd, Rd - 0.01, Rd + 0.08), banda(y, 0.45, 0.62), 0.08 - az, df - 0.035]))

    # --- Manubrio, espejos, tablero y mascara
    m.regla("espejo.espejo_der", Y([y - 1.08, z - 0.20, 0.40 - x]))
    m.regla("espejo.espejo_izq", Y([y - 1.08, -z - 0.20, 0.40 - x]))
    m.regla("caucho.puno_der", Y([banda(y, 0.93, 1.06), z - 0.29]))
    m.regla("caucho.puno_izq", Y([banda(y, 0.93, 1.06), -z - 0.29]))
    m.regla("oscuro.tablero", Y([banda(x, 0.41, 0.53), banda(y, 0.87, 0.98), 0.09 - az]))
    m.regla("oscuro.manubrio", Y([y - 0.93, 0.44 - x, x - 0.10]))
    m.regla("pintura.farola", Y([banda(x, 0.42, 0.64), banda(y, 0.64, 0.88), 0.17 - az]))

    # --- Carroceria
    COLA = [(-0.89, 0.86), (-0.86, 0.95), (-0.65, 0.93), (-0.45, 0.86), (-0.42, 0.78), (-0.60, 0.74), (-0.85, 0.77)]
    ASIENTO = [(-0.64, 0.87), (-0.45, 0.865), (-0.30, 0.85), (-0.16, 0.84), (-0.15, 0.76), (-0.40, 0.75), (-0.62, 0.79)]
    TANQUE = [(-0.24, 0.79), (-0.12, 0.89), (0.05, 0.94), (0.22, 0.95), (0.33, 0.91), (0.40, 0.84), (0.36, 0.76), (0.10, 0.73), (-0.15, 0.74)]
    ALETA = [(0.00, 0.80), (0.38, 0.82), (0.47, 0.70), (0.42, 0.50), (0.28, 0.46), (0.03, 0.55)]
    TAPA = [(-0.46, 0.76), (-0.12, 0.76), (-0.08, 0.58), (-0.30, 0.55), (-0.46, 0.62)]
    m.regla("asiento.asiento", Y([pol(ASIENTO), 0.15 - az, ny + 0.2]))
    m.regla("pintura.colin", Y([pol(COLA), 0.22 - az]))
    m.regla("pintura.aleta_tanque", Y([pol(ALETA), az - 0.10]))
    m.regla("pintura.tanque", Y([pol(TANQUE), 0.20 - az]))
    m.regla("pintura.tapa_lateral", Y([pol(TAPA), az - 0.07]))
    m.regla("plastico.guardabarros_tras", Y([banda(rt, Rt + 0.005, Rt + 0.09), y - 0.36, xt + 0.05 - x, 0.12 - az]))
    m.regla("plastico.portaplaca", Y([-0.92 - x, banda(y, 0.22, 0.78), 0.14 - az]))

    # --- Mecanica a la vista
    ESCAPE = [(-0.69, 0.47), (-0.55, 0.52), (-0.30, 0.46), (-0.18, 0.30), (0.05, 0.20), (0.22, 0.24), (0.22, 0.12), (0.0, 0.11), (-0.30, 0.22), (-0.69, 0.30)]
    m.regla("metal.escape", Y([pol(ESCAPE), z - 0.065]))
    m.regla("resorte.amortiguador", Y([banda(x, -0.36, -0.14), banda(y, 0.38, 0.64), 0.06 - az]))
    m.regla("oscuro.posapies", Y([banda(y, 0.20, 0.40), banda(x, -0.58, 0.15), az - 0.15]))
    MOTOR = [(-0.31, 0.24), (-0.32, 0.50), (-0.12, 0.60), (0.12, 0.60), (0.23, 0.48), (0.23, 0.26), (0.10, 0.18), (-0.15, 0.18)]
    m.regla("motor.motor", Y([pol(MOTOR), 0.17 - az]))
    BASC = [(-0.71, 0.24), (-0.71, 0.36), (-0.25, 0.42), (-0.17, 0.40), (-0.17, 0.30), (-0.25, 0.29)]
    m.regla("chasis.basculante", Y([pol(BASC), az - 0.04]))
    m.resto("chasis.chasis")


# Pre-etiquetas para /garaje/etiquetar-3d/ (despiezar.py): nombre de la regla (tras el punto) -> (texto, pieza, acabado).
# Gixxer 150 negra con verde (fotos Galgo): tanque, aletas, colin, tapas, mascara y guardabarros delantero del color de la moto.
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
    "freno_tras": ("Disco de freno trasero", "freno_tras", "aluminio"),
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
