# Ficha de la Yamaha Crypton FI 115 (semiautomatica tipo cub) para ciclo.py, modo «despiece»: Tripo la entrego de UNA
# sola malla (61 mil triangulos, sin textura) y girada 33 grados en planta (preparar.py con giro 56.63). Solo se separa en
# partes con nombre (sin piezas propias, sin mover geometria); el material lo ponen las etiquetas y el armado moto-3d-blender.
# Coordenadas: x adelante, y arriba, z hacia el escape (derecha). Distancia entre ejes 1,24 m.
# (La cola de Tripo esta corrida ~3 cm hacia -z: el stop y las direccionales traseras se reparten alrededor de z = -0,03.)
import numpy as np

from motor import O, Y, banda

EJES = 1.24
ISLAS = {"isla": 24, "isla_pintura": 120, "rigidas": ("llanta", "rin", "disco", "corona", "freno", "_quitar", "direccional")}
SOBRANTES = False


def cortar(m):
    x, y, z, az = m.x, m.y, m.z, m.az
    nx, ny = m.nx, m.ny
    xd, yd, Rd, rd = m.rueda(0.609, 0.257, 0.252, 0.02)
    xt, yt, Rt, rt = m.rueda(-0.611, 0.262, 0.258, 0.02)
    m.medidas.update(eje_del=[xd, yd], eje_tras=[xt, yt], R_del=Rd, R_tras=Rt)
    print(f"ruedas del ({xd:.3f},{yd:.3f}) R={Rd:.3f}  tras ({xt:.3f},{yt:.3f}) R={Rt:.3f}")
    pol = lambda P: m.poligono(x, y, P)

    # --- Luces: faro en la cara frontal de la cubierta del manubrio, direccionales en sus esquinas; stop en la cara
    # trasera de la cola con las direccionales a los lados
    m.regla("ambar.direccional_del_der", Y([x - 0.25, banda(y, 0.78, 0.92), banda(z, 0.11, 0.18), nx - 0.1]))
    m.regla("ambar.direccional_del_izq", Y([x - 0.25, banda(y, 0.78, 0.92), banda(-z, 0.11, 0.18), nx - 0.1]))
    m.regla("luz.faro", Y([x - 0.25, banda(y, 0.78, 0.92), 0.11 - az, nx - 0.35]))
    m.regla("ambar.direccional_tras_der", Y([-0.74 - x, banda(y, 0.57, 0.76), banda(z, 0.025, 0.10), -0.35 - nx]))
    m.regla("ambar.direccional_tras_izq", Y([-0.74 - x, banda(y, 0.57, 0.76), banda(-z, 0.085, 0.16), -0.35 - nx]))
    m.regla("stop.stop", Y([-0.74 - x, banda(y, 0.57, 0.76), banda(z, -0.085, 0.025), -0.4 - nx]))

    # --- Ruedas (rines de aluminio de 5 brazos dobles; disco adelante a la derecha, tambor atras)
    m.regla("caucho.llanta_del", Y([rd - 0.195, Rd + 0.010 - rd, 0.055 - az]))
    m.regla("caucho.llanta_tras", Y([rt - 0.200, Rt + 0.010 - rt, 0.06 - az]))
    m.regla("disco.disco_del", Y([banda(rd, 0.03, 0.12), banda(z, 0.03, 0.065)]))
    m.regla("rin.rin_del", Y([0.196 - rd, banda(z, -0.05, 0.03)]))
    m.regla("metal.corona", Y([0.12 - rt, banda(-z, 0.045, 0.095)]))
    m.regla("metal.freno_tras", Y([0.11 - rt, banda(z, 0.035, 0.10)]))
    m.regla("rin.rin_tras", Y([0.201 - rt, 0.045 - az]))

    # --- Tren delantero
    df = m.recta(x, y, (xd, yd), (0.30, 0.65))
    # (la mordaza de Tripo queda dentro de la horquilla y el disco: sin regla propia)
    m.regla("cromo.barras", Y([0.030 - df, banda(az, 0.04, 0.12), banda(y, 0.40, 0.56)]))
    m.regla("metal.horquilla", Y([0.040 - df, banda(az, 0.04, 0.12), 0.56 - y]))
    m.regla("pintura.guardabarros_del", Y([banda(rd, Rd - 0.01, Rd + 0.10), banda(y, 0.42, 0.62), 0.08 - az, df - 0.03]))

    # --- Manubrio, espejos y cubierta del manubrio
    m.regla("espejo.espejo_der", Y([y - 0.93, z - 0.04]))
    m.regla("espejo.espejo_izq", Y([y - 0.93, -z - 0.04]))
    m.regla("caucho.puno_der", Y([banda(y, 0.78, 0.89), z - 0.19]))
    m.regla("caucho.puno_izq", Y([banda(y, 0.78, 0.89), -z - 0.19]))
    m.regla("oscuro.manubrio", Y([banda(y, 0.76, 0.93), az - 0.15, banda(x, 0.05, 0.40)]))
    m.regla("pintura.frente", Y([banda(x, 0.10, 0.45), banda(y, 0.75, 0.96), 0.20 - az]))

    # --- Carroceria
    ASIENTO = [(-0.86, 0.735), (-0.55, 0.725), (-0.25, 0.695), (-0.10, 0.665), (-0.07, 0.58), (-0.30, 0.60), (-0.60, 0.65), (-0.86, 0.69)]
    m.regla("asiento.asiento", Y([pol(ASIENTO), 0.15 - az, ny + 0.2]))
    m.regla("oscuro.agarradera", Y([banda(x, -0.97, -0.60), banda(y, 0.68, 0.79), az - 0.07]))
    COLA = [(-0.95, 0.77), (-0.80, 0.755), (-0.50, 0.685), (-0.20, 0.635), (-0.08, 0.58), (-0.30, 0.55), (-0.60, 0.55), (-0.85, 0.60), (-0.97, 0.70)]
    m.regla("pintura.colin", Y([pol(COLA), 0.20 - az]))
    m.regla("plastico.portaplaca", Y([-0.88 - x, banda(y, 0.28, 0.56), 0.15 - az]))
    m.regla("plastico.guardabarros_tras", Y([banda(x, -1.02, -0.66), banda(y, 0.33, 0.62), 0.11 - az]))
    ESCUDO = [(0.10, 0.78), (0.25, 0.80), (0.45, 0.77), (0.57, 0.62), (0.53, 0.50), (0.36, 0.45), (0.28, 0.14), (0.18, 0.12), (0.14, 0.33), (-0.05, 0.40), (-0.10, 0.50), (0.00, 0.62)]
    m.regla("pintura.carenado", Y([pol(ESCUDO), 0.22 - az]))
    TAPA = [(-0.65, 0.56), (-0.30, 0.56), (-0.06, 0.575), (0.05, 0.40), (-0.15, 0.33), (-0.60, 0.40)]
    m.regla("pintura.tapa_lateral", Y([pol(TAPA), az - 0.05]))

    # --- Mecanica a la vista
    ESCAPE = [(-0.80, 0.40), (-0.78, 0.33), (-0.40, 0.21), (-0.10, 0.15), (0.11, 0.16), (0.11, 0.23), (-0.25, 0.30), (-0.60, 0.42)]
    m.regla("metal.escape", Y([pol(ESCAPE), z - 0.05]))
    m.regla("resorte.amortiguador_der", Y([banda(x, -0.58, -0.44), banda(y, 0.30, 0.53), banda(z, 0.05, 0.16)]))
    m.regla("resorte.amortiguador_izq", Y([banda(x, -0.58, -0.44), banda(y, 0.30, 0.53), banda(-z, 0.05, 0.16)]))
    MOTOR = [(-0.30, 0.38), (-0.10, 0.44), (0.14, 0.42), (0.18, 0.28), (0.08, 0.15), (-0.25, 0.17)]
    m.regla("motor.motor", Y([pol(MOTOR), 0.17 - az]))
    BASC = [(-0.66, 0.21), (-0.66, 0.32), (-0.15, 0.38), (-0.08, 0.33), (-0.10, 0.23)]
    m.regla("chasis.basculante", Y([pol(BASC), az - 0.035]))
    m.regla("oscuro.posapies", Y([banda(y, 0.11, 0.25), banda(x, -0.45, 0.25), az - 0.11]))
    m.resto("chasis.chasis")


# Pre-etiquetas (despiezar.py): regla -> (texto, pieza, acabado). Crypton FI roja o gris con calcas (fotos Galgo).
ETIQUETAS = {
    "direccional_del_der": ("Direccional delantera derecha, mica ambar", "direccional", "mica_ambar"),
    "direccional_del_izq": ("Direccional delantera izquierda, mica ambar", "direccional", "mica_ambar"),
    "faro": ("Faro, mica de faro", "faro", "mica_faro"),
    "direccional_tras_der": ("Direccional trasera derecha, mica ambar", "direccional", "mica_ambar"),
    "direccional_tras_izq": ("Direccional trasera izquierda, mica ambar", "direccional", "mica_ambar"),
    "stop": ("Stop, mica roja", "stop", "mica_roja"),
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
    "manubrio": ("Manubrio y mandos", "manubrio", "plastico_mate"),
    "frente": ("Carenado de la farola, color moto (principal)", "frente", "pintura"),
    "asiento": ("Asiento", "asiento", "vinilo"),
    "agarradera": ("Agarradera", "otra", "plastico_mate"),
    "colin": ("Colin, color moto (principal)", "colin", "pintura"),
    "portaplaca": ("Porta placa", "portaplaca", "plastico_mate"),
    "guardabarros_tras": ("Guardabarros trasero", "guardabarros_tras", "plastico_mate"),
    "carenado": ("Escudo y carenado delantero, color moto (principal)", "carenado", "pintura"),
    "tapa_lateral": ("Tapas laterales, color moto (principal)", "tapa_lateral", "pintura"),
    "escape": ("Escape", "escape", "aluminio"),
    "amortiguador_der": ("Amortiguador derecho", "amortiguador", "aluminio"),
    "amortiguador_izq": ("Amortiguador izquierdo", "amortiguador", "aluminio"),
    "motor": ("Motor", "motor", "motor"),
    "basculante": ("Basculante", "basculante", "plastico_mate"),
    "posapies": ("Posapies", "posapies", "plastico_mate"),
    "chasis": ("Chasis", "chasis", "chasis"),
}
