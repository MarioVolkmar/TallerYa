# Ficha de la Suzuki DR 150 (doble proposito) para ciclo.py, modo «despiece»: Tripo la entrego de UNA sola malla (63 mil
# triangulos, sin textura), corrida 15 cm a un lado e inclinada 8,6 grados sobre el lateral (parada en el gato): antes de
# cortar se centra en z y se endereza con un giro rigido de todo el modelo (nivelar.py; no cambia la forma).
# Solo se separa en partes con nombre (sin piezas propias, sin mover geometria); material con las etiquetas y armado moto-3d-blender.
# Coordenadas: x adelante, y arriba, z a la derecha.
# Distancia entre ejes 1,34 m.
import numpy as np

from motor import O, Y, banda

EJES = 1.34
ISLAS = {"isla": 24, "isla_pintura": 120, "rigidas": ("llanta", "rin", "disco", "corona", "freno", "_quitar", "direccional")}
SOBRANTES = False


def cortar(m):
    x, y, z, az = m.x, m.y, m.z, m.az
    nx, ny = m.nx, m.ny
    xd, yd, Rd, rd = m.rueda(0.672, 0.293, 0.29, 0.02)
    xt, yt, Rt, rt = m.rueda(-0.667, 0.304, 0.298, 0.02)
    m.medidas.update(eje_del=[xd, yd], eje_tras=[xt, yt], R_del=Rd, R_tras=Rt)
    print(f"ruedas del ({xd:.3f},{yd:.3f}) R={Rd:.3f}  tras ({xt:.3f},{yt:.3f}) R={Rt:.3f}")
    pol = lambda P: m.poligono(x, y, P)

    # --- Luces: faro en la mascara, direccionales delanteras sueltas a sus lados; stop en la punta de la cola y
    # direccionales traseras sobre el guardabarros
    m.regla("ambar.direccional_del_der", Y([banda(x, 0.30, 0.50), banda(y, 0.84, 0.98), banda(z, 0.10, 0.24)]))
    m.regla("ambar.direccional_del_izq", Y([banda(x, 0.30, 0.50), banda(y, 0.84, 0.98), banda(-z, 0.10, 0.24)]))
    m.regla("luz.faro", Y([x - 0.50, banda(y, 0.83, 1.0), 0.08 - az, nx - 0.3]))
    m.regla("ambar.direccional_tras_der", Y([banda(x, -0.88, -0.70), banda(y, 0.75, 0.88), banda(z, 0.12, 0.28)]))
    m.regla("ambar.direccional_tras_izq", Y([banda(x, -0.88, -0.70), banda(y, 0.75, 0.88), banda(-z, 0.12, 0.28)]))
    m.regla("stop.stop", Y([-0.88 - x, banda(y, 0.84, 0.98), 0.12 - az, -0.4 - nx]))

    # --- Ruedas (rayos; disco adelante en +z; atras tambor en +z y corona en -z)
    m.regla("caucho.llanta_del", Y([rd - 0.212, Rd + 0.010 - rd, 0.05 - az]))
    m.regla("caucho.llanta_tras", Y([rt - 0.200, Rt + 0.010 - rt, 0.06 - az]))
    m.regla("disco.disco_del", Y([banda(rd, 0.03, 0.11), banda(z, 0.025, 0.07)]))
    m.regla("rin.rin_del", Y([0.213 - rd, banda(z, -0.05, 0.025)]))
    m.regla("metal.corona", Y([0.13 - rt, banda(-z, 0.045, 0.11)]))
    m.regla("metal.freno_tras", Y([0.10 - rt, banda(z, 0.04, 0.09)]))
    m.regla("rin.rin_tras", Y([0.201 - rt, 0.045 - az]))

    # --- Tren delantero
    df = m.recta(x, y, (xd, yd), (0.294, 1.01))
    m.regla("cromo.barras", Y([0.032 - df, banda(az, 0.04, 0.13), banda(y, 0.60, 0.90)]))
    m.regla("metal.horquilla", Y([0.042 - df, banda(az, 0.04, 0.13), 0.60 - y]))
    GDEL = [(0.48, 0.80), (0.70, 0.81), (0.96, 0.64), (0.90, 0.61), (0.60, 0.66), (0.46, 0.72)]
    m.regla("pintura.guardabarros_del", Y([pol(GDEL), 0.12 - az, df - 0.03]))

    # --- Manubrio, espejos y mascara
    m.regla("espejo.espejo_der", Y([y - 1.08, z - 0.08]))
    m.regla("espejo.espejo_izq", Y([y - 1.08, -z - 0.08]))
    m.regla("caucho.puno_der", Y([banda(y, 0.97, 1.07), z - 0.26]))
    m.regla("caucho.puno_izq", Y([banda(y, 0.97, 1.07), -z - 0.26]))
    m.regla("oscuro.manubrio", Y([banda(y, 0.96, 1.10), az - 0.10, banda(x, 0.12, 0.40)]))
    m.regla("pintura.farola", Y([banda(x, 0.37, 0.68), banda(y, 0.78, 1.07), 0.15 - az]))

    # --- Carroceria
    ASIENTO = [(-0.85, 0.935), (-0.55, 0.925), (-0.30, 0.885), (-0.10, 0.865), (-0.08, 0.80), (-0.35, 0.80), (-0.60, 0.84), (-0.85, 0.87)]
    m.regla("asiento.asiento", Y([pol(ASIENTO), 0.15 - az, ny + 0.2]))
    m.regla("oscuro.agarradera", Y([banda(x, -0.97, -0.50), banda(y, 0.86, 1.0), az - 0.07]))
    TANQUE = [(-0.12, 0.86), (0.00, 0.935), (0.20, 0.935), (0.30, 0.86), (0.32, 0.78), (0.10, 0.74), (-0.10, 0.76)]
    m.regla("pintura.tanque", Y([pol(TANQUE), 0.17 - az]))
    ALETA = [(0.00, 0.80), (0.30, 0.87), (0.46, 0.78), (0.46, 0.62), (0.30, 0.59), (0.15, 0.67), (0.00, 0.73)]
    m.regla("pintura.aleta_tanque", Y([pol(ALETA), az - 0.08]))
    # (Tripo no dejo un silenciador reconocible: el tubo queda dentro del motor y el chasis; bajo el asiento hay dos tapas)
    TAPA = [(-0.80, 0.81), (-0.35, 0.81), (-0.28, 0.58), (-0.45, 0.50), (-0.78, 0.50)]
    m.regla("pintura.tapa_lateral", Y([pol(TAPA), az - 0.115]))
    m.regla("plastico.portaplaca", Y([-0.88 - x, banda(y, 0.47, 0.84), 0.14 - az]))
    COLA = [(-0.97, 0.91), (-0.70, 0.89), (-0.30, 0.85), (-0.12, 0.79), (-0.18, 0.60), (-0.40, 0.55), (-0.75, 0.62), (-0.97, 0.80)]
    m.regla("pintura.colin", Y([pol(COLA), 0.22 - az]))

    # --- Mecanica a la vista
    MOTOR = [(-0.20, 0.62), (0.05, 0.66), (0.25, 0.60), (0.26, 0.40), (0.15, 0.24), (-0.15, 0.24), (-0.22, 0.40)]
    m.regla("motor.motor", Y([pol(MOTOR), 0.16 - az]))
    BASC = [(-0.72, 0.25), (-0.72, 0.36), (-0.15, 0.48), (-0.08, 0.42), (-0.12, 0.32)]
    m.regla("chasis.basculante", Y([pol(BASC), az - 0.04]))
    m.regla("oscuro.posapies", Y([banda(y, 0.22, 0.34), banda(x, -0.40, 0.10), az - 0.12]))
    m.resto("chasis.chasis")


# Pre-etiquetas (despiezar.py): regla -> (texto, pieza, acabado). DR 150 negra con calcas doradas (fotos Galgo).
ETIQUETAS = {
    "direccional_del_der": ("Direccional delantera derecha, mica ambar", "direccional", "mica_ambar"),
    "direccional_del_izq": ("Direccional delantera izquierda, mica ambar", "direccional", "mica_ambar"),
    "faro": ("Faro, mica de faro", "faro", "mica_faro"),
    "farola": ("Carenado de la farola, color moto (principal)", "frente", "pintura"),
    "tanque": ("Tanque, color moto (principal)", "tanque", "pintura"),
    "aleta_tanque": ("Aletas del tanque, color moto (principal)", "carenado", "pintura"),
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
    "barras": ("Barras de la horquilla, cromo", "horquilla", "cromo"),
    "horquilla": ("Botellas de la horquilla, aluminio", "horquilla", "aluminio"),
    "guardabarros_del": ("Guardabarros delantero, color moto (principal)", "guardabarros_del", "pintura"),
    "espejo_der": ("Espejo derecho", "espejo", "plastico_mate"),
    "espejo_izq": ("Espejo izquierdo", "espejo", "plastico_mate"),
    "puno_der": ("Puno derecho, caucho", "puno", "caucho"),
    "puno_izq": ("Puno izquierdo, caucho", "puno", "caucho"),
    "manubrio": ("Manubrio y mandos", "manubrio", "plastico_mate"),
    "asiento": ("Asiento", "asiento", "vinilo"),
    "agarradera": ("Agarradera", "otra", "plastico_mate"),
    "colin": ("Colin, color moto (principal)", "colin", "pintura"),
    "portaplaca": ("Porta placa", "portaplaca", "plastico_mate"),
    "tapa_lateral": ("Tapas laterales, color moto (principal)", "tapa_lateral", "pintura"),
    "motor": ("Motor", "motor", "motor"),
    "basculante": ("Basculante", "basculante", "plastico_mate"),
    "posapies": ("Posapies", "posapies", "plastico_mate"),
    "chasis": ("Chasis", "chasis", "chasis"),
}
