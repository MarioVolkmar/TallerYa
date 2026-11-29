# Ficha de la KTM RC 200 para ciclo.py, modo «despiece» (Tripo de UNA malla, 62 mil triangulos, sin textura; tanda
# 28-nov-2026, metodo de informes_noche/3d-tripo-entero/metodo.md). Solo separa partes con nombre: sin piezas propias
# ni geometria movida. Coordenadas: x adelante, y arriba, z hacia el escape (derecha). Entre ejes 1,34 m.
import numpy as np

from motor import Y, banda

EJES = 1.34
ISLAS = {"isla": 24, "isla_pintura": 120, "rigidas": ("llanta", "rin", "disco", "corona", "freno", "_quitar", "direccional")}
SOBRANTES = False


def cortar(m):
    x, y, z, az = m.x, m.y, m.z, m.az
    nx, ny = m.nx, m.ny
    # (centros ajustados con la vuelta entera, sin los sectores con guardabarros: m.rueda usa solo la mitad de abajo y la
    # banda de Tripo viene aplanada abajo -> centro alto y llanta trasera ovalada; medido con circulo.py)
    xd, yd, Rd = 0.6731, 0.2940, 0.2892
    xt, yt, Rt = -0.6705, 0.2968, 0.2980
    rd, rt = np.hypot(x - xd, y - yd), np.hypot(x - xt, y - yt)
    m.medidas.update(eje_del=[xd, yd], eje_tras=[xt, yt], R_del=Rd, R_tras=Rt)
    print(f"ruedas del ({xd:.3f},{yd:.3f}) R={Rd:.3f}  tras ({xt:.3f},{yt:.3f}) R={Rt:.3f}")
    pol = lambda P: m.poligono(x, y, P)

    # --- Luces
    # direccionales delanteras: la RC 200 (2022+) las lleva en el frente de los espejos (cara que mira adelante, borde de afuera)
    m.regla("ambar.direccional_del_der", Y([y - 0.97, z - 0.29, x - 0.55, nx - 0.55]))
    m.regla("ambar.direccional_del_izq", Y([y - 0.97, -z - 0.29, x - 0.55, nx - 0.55]))
    m.regla("ambar.direccional_tras_der", Y([banda(x, -1.06, -0.93), banda(y, 0.55, 0.70), banda(z, 0.05, 0.17)]))
    m.regla("ambar.direccional_tras_izq", Y([banda(x, -1.06, -0.93), banda(y, 0.55, 0.70), banda(-z, 0.05, 0.17)]))
    m.regla("stop.stop", Y([banda(x, -0.90, -0.78), banda(y, 0.76, 0.86), 0.08 - az, -0.3 - nx]))
    m.regla("luz.faro", Y([x - 0.70, banda(y, 0.72, 0.87), 0.11 - az, nx - 0.35]))

    # --- Ruedas: llanta (r > rin), rin; disco adelante (-z), corona (-z) y disco (+z) atras
    m.regla("caucho.llanta_del", Y([rd - 0.205, Rd + 0.006 - rd, 0.065 - az]))
    m.regla("caucho.llanta_tras", Y([rt - 0.212, Rt + 0.007 - rt, 0.08 - az]))
    m.regla("disco.disco_del", Y([banda(rd, 0.055, 0.168), banda(-z, 0.035, 0.058)]))
    m.regla("rin.rin_del", Y([0.206 - rd, banda(z, -0.035, 0.035)]))
    # (vistas de cerca: la corona con dientes queda en -z y el disco trasero con su mordaza en +z)
    m.regla("metal.corona", Y([0.135 - rt, banda(-z, 0.072, 0.10)]))
    m.regla("disco.disco_tras", Y([0.125 - rt, banda(z, 0.052, 0.078)]))
    m.regla("rin.rin_tras", Y([0.213 - rt, 0.052 - az]))

    # --- Tren delantero
    df = m.recta(x, y, (xd, yd), (0.50, 0.92))
    m.regla("oscuro.caliper_del", Y([0.20 - rd, rd - 0.10, banda(-z, 0.04, 0.12), df - 0.036, x - xd + 0.12]))
    m.regla("cromo.barras", Y([0.030 - df, banda(az, 0.05, 0.12), banda(y, 0.52, 0.80)]))
    m.regla("metal.horquilla", Y([0.042 - df, banda(az, 0.05, 0.12), 0.52 - y, y - 0.20]))
    m.regla("pintura.guardabarros_del", Y([banda(rd, 0.26, Rd + 0.07), banda(y, 0.45, 0.66), 0.075 - az, x - 0.50]))

    # --- Manubrio, espejos, tablero, parabrisas
    m.regla("espejo.espejo_der", Y([y - 0.93, z - 0.20, x - 0.50]))
    m.regla("espejo.espejo_izq", Y([y - 0.93, -z - 0.20, x - 0.50]))
    m.regla("caucho.puno_der", Y([banda(y, 0.80, 0.95), banda(x, 0.30, 0.55), z - 0.25]))
    m.regla("caucho.puno_izq", Y([banda(y, 0.80, 0.95), banda(x, 0.30, 0.55), -z - 0.25]))
    m.regla("oscuro.manubrio", Y([banda(y, 0.82, 0.97), banda(x, 0.30, 0.56), az - 0.06]))
    PARAB = [(0.48, 0.97), (0.60, 1.05), (0.68, 1.02), (0.74, 0.92), (0.66, 0.90), (0.55, 0.92)]
    m.regla("vidrio.parabrisas", Y([pol(PARAB), 0.15 - az, ny - 0.1]))
    m.regla("oscuro.tablero", Y([banda(x, 0.42, 0.58), banda(y, 0.88, 1.00), 0.10 - az]))

    # --- Carenado (RC: carenado completo)
    FRENTE = [(0.50, 0.98), (0.78, 0.92), (0.80, 0.70), (0.72, 0.62), (0.55, 0.65), (0.45, 0.80)]
    m.regla("pintura.carenado_frontal", Y([pol(FRENTE)]))
    LATERAL = [(0.10, 0.80), (0.45, 0.82), (0.62, 0.66), (0.58, 0.45), (0.50, 0.24), (0.20, 0.22), (0.12, 0.40), (0.05, 0.62)]
    m.regla("pintura.carenado_lateral", Y([pol(LATERAL), az - 0.10]))
    COLA = [(-0.95, 0.86), (-0.92, 1.01), (-0.60, 1.00), (-0.45, 0.92), (-0.40, 0.84), (-0.70, 0.78), (-0.90, 0.76)]
    ASIENTO = [(-0.55, 0.87), (-0.20, 0.85), (-0.15, 0.80), (-0.40, 0.78), (-0.55, 0.81)]
    PASAJERO = [(-0.88, 1.02), (-0.58, 1.01), (-0.50, 0.95), (-0.80, 0.97)]
    TANQUE = [(-0.25, 0.78), (-0.20, 0.88), (0.00, 0.98), (0.20, 0.97), (0.32, 0.88), (0.30, 0.78), (0.05, 0.74), (-0.15, 0.74)]
    m.regla("asiento.asiento", Y([pol(ASIENTO), 0.14 - az, ny + 0.2]))
    m.regla("asiento.asiento_pasajero", Y([pol(PASAJERO), 0.12 - az, ny + 0.2]))
    m.regla("pintura.colin", Y([pol(COLA), 0.18 - az]))
    m.regla("pintura.tanque", Y([pol(TANQUE), 0.17 - az]))
    m.regla("plastico.portaplaca", Y([-0.92 - x, banda(y, 0.40, 0.86), 0.18 - az]))
    m.regla("plastico.guardabarros_tras", Y([banda(rt, 0.30, Rt + 0.06), banda(x, -0.80, -0.40), banda(y, 0.45, 0.72), 0.11 - az]))

    # --- Mecanica a la vista
    ESCAPE = [(-0.32, 0.27), (0.08, 0.28), (0.12, 0.20), (0.05, 0.14), (-0.30, 0.15)]
    m.regla("metal.escape", Y([pol(ESCAPE), z - 0.0]))
    m.regla("resorte.amortiguador", Y([banda(x, -0.36, -0.18), banda(y, 0.40, 0.57), 0.06 - az]))
    MOTOR = [(-0.18, 0.22), (-0.20, 0.50), (-0.02, 0.62), (0.12, 0.60), (0.22, 0.45), (0.20, 0.25), (0.08, 0.17), (-0.10, 0.17)]
    m.regla("motor.motor", Y([pol(MOTOR), 0.15 - az]))
    BASC = [(-0.70, 0.28), (-0.70, 0.38), (-0.20, 0.45), (-0.10, 0.42), (-0.10, 0.32), (-0.20, 0.30)]
    m.regla("chasis.basculante", Y([pol(BASC), az - 0.04]))
    m.regla("oscuro.posapies", Y([banda(y, 0.25, 0.40), banda(x, -0.45, -0.05), az - 0.13]))
    m.resto("chasis.chasis")


# Pre-etiquetas (despiezar.py): regla -> (texto, pieza, acabado). RC 200 azul y negra (fotos): carenados, tanque y
# colin color moto; rines naranja (el armado los fuerza con @naranja si la deduccion no lo da).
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
    "disco_tras": ("Disco de freno trasero", "disco_tras", "aluminio"),
    "rin_tras": ("Rin trasero", "rin_tras", "aluminio"),
    "caliper_del": ("Caliper del freno delantero", "otra", "aluminio"),
    "barras": ("Barras de la horquilla, cromo", "horquilla", "cromo"),
    "horquilla": ("Botellas de la horquilla, aluminio", "horquilla", "aluminio"),
    "guardabarros_del": ("Guardabarros delantero, color moto (principal)", "guardabarros_del", "pintura"),
    "espejo_der": ("Espejo derecho", "espejo", "plastico_mate"),
    "espejo_izq": ("Espejo izquierdo", "espejo", "plastico_mate"),
    "puno_der": ("Puno derecho, caucho", "puno", "caucho"),
    "puno_izq": ("Puno izquierdo, caucho", "puno", "caucho"),
    "manubrio": ("Manubrio y mandos", "manubrio", "plastico_mate"),
    "parabrisas": ("Parabrisas", "parabrisas", "vidrio"),
    "tablero": ("Tablero", "tablero", "plastico_mate"),
    "carenado_frontal": ("Carenado frontal, color moto (principal)", "frente", "pintura"),
    "carenado_lateral": ("Carenado lateral, color moto (principal)", "carenado", "pintura"),
    "asiento": ("Asiento", "asiento", "vinilo"),
    "asiento_pasajero": ("Asiento del pasajero", "asiento", "vinilo"),
    "colin": ("Colin, color moto (principal)", "colin", "pintura"),
    "tanque": ("Tanque, color moto (principal)", "tanque", "pintura"),
    "portaplaca": ("Porta placa", "portaplaca", "plastico_mate"),
    "guardabarros_tras": ("Guardabarros trasero", "guardabarros_tras", "plastico_mate"),
    "escape": ("Escape", "escape", "aluminio"),
    "amortiguador": ("Amortiguador trasero", "amortiguador", "aluminio"),
    "motor": ("Motor", "motor", "motor"),
    "basculante": ("Basculante", "basculante", "plastico_mate"),
    "posapies": ("Posapies", "posapies", "plastico_mate"),
    "chasis": ("Chasis", "chasis", "chasis"),
}
