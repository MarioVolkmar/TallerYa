# Ficha de la Suzuki GN 125 para ciclo.py, modo «despiece» (metodo de informes_noche/3d-tripo-entero/metodo.md):
# Tripo la entrego de UNA sola malla (65 mil triangulos, sin textura) y girada 11 grados en planta (preparar con giro 79).
# Solo se separa en partes con nombre (sin piezas propias, sin mover geometria). Nota del usuario: el bulto del tanque y
# de algunas tapas lo invento Tripo por las calcas de Suzuki; se deja tal cual (no se corrige ni se separa).
# Coordenadas: x adelante, y arriba, z hacia el escape (derecha). Distancia entre ejes 1,295 m.
import numpy as np

from motor import O, Y, banda

EJES = 1.295
ISLAS = {"isla": 24, "isla_pintura": 120, "rigidas": ("llanta", "rin", "disco", "corona", "freno", "_quitar", "direccional")}
SOBRANTES = False


def cortar(m):
    x, y, z, az = m.x, m.y, m.z, m.az
    nx, ny = m.nx, m.ny
    xd, yd, Rd, rd = m.rueda(0.645, 0.285, 0.285)
    xt, yt, Rt, rt = m.rueda(-0.65, 0.285, 0.285)
    m.medidas.update(eje_del=[xd, yd], eje_tras=[xt, yt], R_del=Rd, R_tras=Rt)
    print(f"ruedas del ({xd:.3f},{yd:.3f}) R={Rd:.3f}  tras ({xt:.3f},{yt:.3f}) R={Rt:.3f}")
    pol = lambda P: m.poligono(x, y, P)

    # --- Luces (farola redonda con direccionales redondas a los lados; stop rectangular bajo la parrilla)
    m.regla("ambar.direccional_del_der", Y([banda(x, 0.27, 0.43), banda(y, 0.795, 0.885), banda(z, 0.105, 0.21)]))
    m.regla("ambar.direccional_del_izq", Y([banda(x, 0.27, 0.43), banda(y, 0.795, 0.885), banda(-z, 0.075, 0.19)]))
    m.regla("ambar.direccional_tras_der", Y([banda(x, -0.83, -0.67), banda(y, 0.55, 0.65), banda(z, 0.115, 0.23)]))
    m.regla("ambar.direccional_tras_izq", Y([banda(x, -0.83, -0.67), banda(y, 0.55, 0.65), banda(-z, 0.115, 0.23)]))
    m.regla("stop.stop", Y([-0.88 - x, banda(y, 0.625, 0.73), 0.095 - az, -0.3 - nx]))
    m.regla("luz.faro", Y([x - 0.43, banda(y, 0.75, 0.955), 0.095 - az, nx - 0.3]))

    # --- Ruedas de rayos: disco delantero al lado -z, tambor atras (+z) y corona (-z)
    # guardabarros delantero: Tripo lo pego encima de la llanta (arriba no hay llanta mas alla de r 0,28): la parte de
    # arriba (20 a 160 grados) es guardabarros, va antes que la llanta para que no gire con ella
    angd = np.degrees(np.arctan2(y - yd, x - xd))
    m.regla("cromo.guardabarros_del", Y([banda(angd, 20, 165), banda(rd, Rd - 0.05, Rd + 0.08), 0.07 - az]))
    m.regla("caucho.llanta_del", Y([rd - 0.245, Rd + 0.010 - rd, 0.07 - az]))
    m.regla("caucho.llanta_tras", Y([rt - 0.245, Rt + 0.010 - rt, 0.08 - az]))
    m.regla("disco.disco_del", Y([banda(rd, 0.06, 0.13), banda(-z, 0.026, 0.052)]))
    m.regla("rin.rin_del", Y([0.2455 - rd, 0.065 - az]))
    m.regla("metal.corona", Y([0.13 - rt, banda(-z, 0.035, 0.08)]))
    m.regla("metal.freno_tras", Y([0.10 - rt, banda(z, 0.03, 0.09)]))
    m.regla("rin.rin_tras", Y([0.2455 - rt, 0.075 - az]))

    # --- Tren delantero
    df = m.recta(x, y, (xd, yd), (0.30, 0.86))
    m.regla("cromo.barras", Y([0.03 - df, banda(az, 0.04, 0.11), banda(y, 0.52, 0.80)]))
    m.regla("metal.horquilla", Y([0.042 - df, banda(az, 0.04, 0.11), 0.58 - y, x - 0.42, y - yd + 0.05]))

    # --- Manubrio, espejos, tablero y farola
    m.regla("espejo.espejo_der", Y([y - 1.08, z - 0.12, 0.40 - x]))
    m.regla("espejo.espejo_izq", Y([y - 1.08, -z - 0.12, 0.40 - x]))
    m.regla("caucho.puno_der", Y([banda(y, 0.90, 1.06), z - 0.25]))
    m.regla("caucho.puno_izq", Y([banda(y, 0.90, 1.06), -z - 0.25]))
    m.regla("oscuro.tablero", Y([banda(x, 0.25, 0.42), banda(y, 0.93, 1.04), 0.10 - az]))
    m.regla("cromo.manubrio", Y([y - 0.90, 0.40 - x, x - 0.05]))
    m.regla("cromo.farola", Y([banda(x, 0.30, 0.50), banda(y, 0.74, 0.97), 0.11 - az]))

    # --- Carroceria
    ASIENTO = [(-0.90, 0.78), (-0.60, 0.79), (-0.35, 0.80), (-0.17, 0.79), (-0.16, 0.71), (-0.40, 0.69), (-0.88, 0.69)]
    TANQUE = [(-0.21, 0.77), (-0.12, 0.85), (0.05, 0.89), (0.20, 0.88), (0.29, 0.82), (0.27, 0.70), (0.05, 0.64), (-0.18, 0.66)]
    TAPA = [(-0.52, 0.70), (-0.18, 0.70), (-0.18, 0.50), (-0.35, 0.47), (-0.52, 0.55)]
    m.regla("cromo.parrilla", Y([banda(x, -1.03, -0.55), banda(y, 0.69, 0.80), banda(az, 0.07, 0.17)]))
    m.regla("asiento.asiento", Y([pol(ASIENTO), 0.14 - az, ny + 0.2]))
    m.regla("pintura.tanque", Y([pol(TANQUE), 0.17 - az]))
    m.regla("pintura.tapa_lateral", Y([pol(TAPA), az - 0.06]))
    m.regla("plastico.guardabarros_tras", Y([banda(rt, Rt + 0.005, Rt + 0.10), y - yt, xt + 0.12 - x, 0.10 - az]))
    m.regla("plastico.portaplaca", Y([-0.85 - x, banda(y, 0.30, 0.625), 0.12 - az]))

    # --- Mecanica a la vista
    ESCAPE = [(-0.81, 0.41), (-0.55, 0.43), (-0.25, 0.37), (0.0, 0.29), (0.18, 0.34), (0.23, 0.20), (0.0, 0.15), (-0.30, 0.19), (-0.81, 0.21)]
    m.regla("cromo.escape", Y([pol(ESCAPE), z - 0.06]))
    m.regla("resorte.amortiguador_der", Y([banda(x, -0.61, -0.45), banda(y, 0.32, 0.60), banda(z, 0.065, 0.15)]))
    m.regla("resorte.amortiguador_izq", Y([banda(x, -0.61, -0.45), banda(y, 0.32, 0.60), banda(-z, 0.065, 0.15)]))
    m.regla("oscuro.posapies", Y([banda(y, 0.18, 0.36), banda(x, -0.55, 0.12), az - 0.14]))
    MOTOR = [(-0.21, 0.22), (-0.22, 0.48), (-0.10, 0.62), (0.10, 0.63), (0.21, 0.50), (0.21, 0.26), (0.10, 0.17), (-0.12, 0.17)]
    m.regla("motor.motor", Y([pol(MOTOR), 0.16 - az]))
    BASC = [(-0.70, 0.23), (-0.70, 0.35), (-0.25, 0.40), (-0.17, 0.38), (-0.17, 0.28), (-0.25, 0.27)]
    m.regla("chasis.basculante", Y([pol(BASC), az - 0.04]))
    m.resto("chasis.chasis")


# Pre-etiquetas para /garaje/etiquetar-3d/ (despiezar.py): nombre de la regla (tras el punto) -> (texto, pieza, acabado).
# GN 125 negra (fotos Galgo): tanque y tapas del color de la moto; guardabarros, farola, manubrio, escape y parrilla en cromo.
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
    "barras": ("Barras de la horquilla, cromo", "horquilla", "cromo"),
    "horquilla": ("Botellas de la horquilla, aluminio", "horquilla", "aluminio"),
    "guardabarros_del": ("Guardabarros delantero, cromo", "guardabarros_del", "cromo"),
    "espejo_der": ("Espejo derecho", "espejo", "plastico_mate"),
    "espejo_izq": ("Espejo izquierdo", "espejo", "plastico_mate"),
    "puno_der": ("Puno derecho, caucho", "puno", "caucho"),
    "puno_izq": ("Puno izquierdo, caucho", "puno", "caucho"),
    "tablero": ("Tablero", "tablero", "plastico_mate"),
    "manubrio": ("Manubrio, cromo", "manubrio", "cromo"),
    "farola": ("Carcasa de la farola, cromo", "frente", "cromo"),
    "asiento": ("Asiento", "asiento", "vinilo"),
    "tanque": ("Tanque, color moto (principal)", "tanque", "pintura"),
    "tapa_lateral": ("Tapas laterales, color moto (principal)", "tapa_lateral", "pintura"),
    "guardabarros_tras": ("Guardabarros trasero", "guardabarros_tras", "plastico_mate"),
    "portaplaca": ("Porta placa", "portaplaca", "plastico_mate"),
    "parrilla": ("Parrilla trasera, cromo", "parrilla", "cromo"),
    "escape": ("Escape, cromo", "escape", "cromo"),
    "amortiguador_der": ("Amortiguador derecho", "amortiguador", "aluminio"),
    "amortiguador_izq": ("Amortiguador izquierdo", "amortiguador", "aluminio"),
    "motor": ("Motor", "motor", "motor"),
    "basculante": ("Basculante", "basculante", "plastico_mate"),
    "posapies": ("Posapies", "posapies", "plastico_mate"),
    "chasis": ("Chasis", "chasis", "chasis"),
}
