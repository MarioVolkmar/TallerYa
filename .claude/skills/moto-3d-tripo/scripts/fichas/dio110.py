# Ficha de la Honda Dio 110 (scooter) para ciclo.py, modo «despiece»: Tripo la entrego de UNA sola malla (61 mil
# triangulos, sin textura). Solo se separa en partes con nombre (sin piezas propias, sin mover geometria); el material
# lo ponen las etiquetas de /garaje/etiquetar-3d/ y el armado lo hace moto-3d-blender.
# Coordenadas: x adelante, y arriba, z hacia el escape (derecha). Distancia entre ejes 1,26 m. Rines de 10".
import numpy as np

from motor import O, Y, banda

EJES = 1.26
ISLAS = {"isla": 24, "isla_pintura": 120, "rigidas": ("llanta", "rin", "disco", "corona", "freno", "_quitar", "direccional")}
SOBRANTES = False


def cortar(m):
    x, y, z, az = m.x, m.y, m.z, m.az
    nx, ny = m.nx, m.ny
    xd, yd, Rd, rd = m.rueda(0.634, 0.21, 0.21, 0.02)
    xt, yt, Rt, rt = m.rueda(-0.624, 0.21, 0.21, 0.02)
    m.medidas.update(eje_del=[xd, yd], eje_tras=[xt, yt], R_del=Rd, R_tras=Rt)
    print(f"ruedas del ({xd:.3f},{yd:.3f}) R={Rd:.3f}  tras ({xt:.3f},{yt:.3f}) R={Rt:.3f}")
    pol = lambda P: m.poligono(x, y, P)

    # --- Luces: faro en el escudo frontal (la «V» bajo el emblema), direccionales a sus lados; stop en la cola con
    # las direccionales traseras en las esquinas
    m.regla("ambar.direccional_del_der", Y([x - 0.52, banda(y, 0.69, 0.80), banda(z, 0.105, 0.18), nx - 0.25]))
    m.regla("ambar.direccional_del_izq", Y([x - 0.52, banda(y, 0.69, 0.80), banda(-z, 0.105, 0.18), nx - 0.25]))
    m.regla("luz.faro", Y([x - 0.55, banda(y, 0.62, 0.78), 0.105 - az, nx - 0.35]))
    m.regla("ambar.direccional_tras_der", Y([-0.76 - x, banda(y, 0.58, 0.66), banda(z, 0.13, 0.20), -0.3 - nx]))
    m.regla("ambar.direccional_tras_izq", Y([-0.76 - x, banda(y, 0.58, 0.66), banda(-z, 0.13, 0.20), -0.3 - nx]))
    m.regla("stop.stop", Y([-0.76 - x, banda(y, 0.63, 0.77), 0.13 - az, -0.4 - nx]))

    # --- Ruedas (rin de 10": llanta desde r 0,135; tambores en ambas)
    m.regla("caucho.llanta_del", Y([rd - 0.135, Rd + 0.010 - rd, 0.075 - az]))
    m.regla("caucho.llanta_tras", Y([rt - 0.135, Rt + 0.010 - rt, 0.085 - az]))
    df = m.recta(x, y, (xd, yd), (0.42, 0.80))
    m.regla("metal.horquilla", Y([0.035 - df, banda(az, 0.045, 0.12), 0.50 - y, y - (yd - 0.02)]))
    m.regla("rin.rin_del", Y([0.136 - rd, 0.10 - az]))
    m.regla("metal.freno_tras", Y([0.10 - rt, banda(z, 0.05, 0.11)]))
    m.regla("rin.rin_tras", Y([0.136 - rt, 0.06 - az]))

    # --- Tren delantero
    m.regla("cromo.barras", Y([0.035 - df, banda(az, 0.04, 0.12), banda(y, 0.25, 0.50)]))
    m.regla("pintura.guardabarros_del", Y([banda(rd, Rd - 0.01, Rd + 0.12), banda(y, 0.33, 0.56), 0.09 - az, df - 0.03]))

    # --- Manubrio, espejos y cubierta del manubrio
    m.regla("espejo.espejo_der", Y([y - 1.10, z - 0.10]))
    m.regla("espejo.espejo_izq", Y([y - 1.10, -z - 0.10]))
    m.regla("caucho.puno_der", Y([banda(y, 0.96, 1.05), z - 0.25]))
    m.regla("caucho.puno_izq", Y([banda(y, 0.96, 1.05), -z - 0.25]))
    m.regla("oscuro.manubrio", Y([banda(y, 0.94, 1.10), az - 0.19, banda(x, 0.05, 0.45)]))
    m.regla("pintura.frente", Y([banda(x, 0.08, 0.45), banda(y, 0.93, 1.12), 0.23 - az]))

    # --- Carroceria
    ASIENTO = [(-0.82, 0.835), (-0.55, 0.855), (-0.25, 0.835), (0.00, 0.80), (0.04, 0.73), (-0.25, 0.745), (-0.55, 0.765), (-0.82, 0.755)]
    m.regla("asiento.asiento", Y([pol(ASIENTO), 0.16 - az, ny + 0.2]))
    m.regla("oscuro.agarradera", Y([banda(x, -0.97, -0.60), banda(y, 0.74, 0.87), az - 0.08]))
    m.regla("plastico.portaplaca", Y([-0.87 - x, banda(y, 0.25, 0.54), 0.15 - az]))
    m.regla("plastico.guardabarros_tras", Y([banda(x, -0.98, -0.70), banda(y, 0.26, 0.56), 0.12 - az]))
    ESCUDO = [(0.20, 0.93), (0.42, 0.93), (0.68, 0.80), (0.68, 0.52), (0.50, 0.50), (0.38, 0.30), (0.25, 0.27), (0.20, 0.45), (0.17, 0.75)]
    m.regla("pintura.carenado", Y([pol(ESCUDO), 0.24 - az]))
    m.regla("plastico.piso", Y([banda(x, -0.12, 0.40), banda(y, 0.21, 0.36), 0.22 - az, ny - 0.3]))
    COLA = [(-0.97, 0.80), (-0.60, 0.78), (0.03, 0.75), (0.04, 0.55), (-0.10, 0.44), (-0.45, 0.38), (-0.80, 0.43), (-0.97, 0.58)]
    m.regla("pintura.colin", Y([pol(COLA), 0.24 - az]))

    # --- Mecanica a la vista
    ESCAPE = [(-0.90, 0.36), (-0.88, 0.29), (-0.50, 0.16), (-0.10, 0.13), (0.05, 0.16), (0.05, 0.22), (-0.35, 0.30), (-0.55, 0.38), (-0.85, 0.40)]
    m.regla("metal.escape", Y([pol(ESCAPE), z - 0.06]))
    MOTOR = [(-0.62, 0.40), (-0.10, 0.42), (0.06, 0.35), (0.02, 0.13), (-0.40, 0.10), (-0.64, 0.22)]
    m.regla("motor.motor", Y([pol(MOTOR), 0.21 - az]))
    m.resto("chasis.chasis")


# Pre-etiquetas (despiezar.py): regla -> (texto, pieza, acabado). Dio negra con escudo rojo (fotos Galgo).
ETIQUETAS = {
    "direccional_del_der": ("Direccional delantera derecha, mica ambar", "direccional", "mica_ambar"),
    "direccional_del_izq": ("Direccional delantera izquierda, mica ambar", "direccional", "mica_ambar"),
    "faro": ("Faro, mica de faro", "faro", "mica_faro"),
    "direccional_tras_der": ("Direccional trasera derecha, mica ambar", "direccional", "mica_ambar"),
    "direccional_tras_izq": ("Direccional trasera izquierda, mica ambar", "direccional", "mica_ambar"),
    "stop": ("Stop, mica roja", "stop", "mica_roja"),
    "llanta_del": ("Llanta delantera", "llanta_del", "caucho"),
    "llanta_tras": ("Llanta trasera", "llanta_tras", "caucho"),
    "horquilla": ("Botellas de la horquilla, aluminio", "horquilla", "aluminio"),
    "rin_del": ("Rin delantero", "rin_del", "aluminio"),
    "freno_tras": ("Freno trasero de tambor", "freno_tras", "aluminio"),
    "rin_tras": ("Rin trasero", "rin_tras", "aluminio"),
    "barras": ("Barras de la horquilla, cromo", "horquilla", "cromo"),
    "guardabarros_del": ("Guardabarros delantero, color moto (principal)", "guardabarros_del", "pintura"),
    "espejo_der": ("Espejo derecho", "espejo", "plastico_mate"),
    "espejo_izq": ("Espejo izquierdo", "espejo", "plastico_mate"),
    "puno_der": ("Puno derecho, caucho", "puno", "caucho"),
    "puno_izq": ("Puno izquierdo, caucho", "puno", "caucho"),
    "manubrio": ("Manubrio y mandos", "manubrio", "plastico_mate"),
    "frente": ("Cubierta del manubrio, color moto (principal)", "carenado", "pintura"),
    "asiento": ("Asiento", "asiento", "vinilo"),
    "agarradera": ("Agarradera", "otra", "plastico_mate"),
    "portaplaca": ("Porta placa", "portaplaca", "plastico_mate"),
    "guardabarros_tras": ("Guardabarros trasero", "guardabarros_tras", "plastico_mate"),
    "carenado": ("Escudo, color moto (principal)", "escudo", "pintura"),
    "piso": ("Piso del scooter, plastico negro", "pisadera", "plastico_mate"),
    "colin": ("Colin, color moto (principal)", "colin", "pintura"),
    "escape": ("Escape", "escape", "aluminio"),
    "motor": ("Motor y caja de la CVT", "motor", "motor"),
    "chasis": ("Chasis", "chasis", "chasis"),
}
