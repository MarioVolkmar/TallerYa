# Ficha de la Suzuki Best 125 (semiautomatica tipo cub) para ciclo.py, modo «despiece»: Tripo la entrego de UNA
# sola malla (62 mil triangulos, sin textura). Solo se separa en partes con nombre (sin piezas propias, sin mover
# geometria); el material lo ponen las etiquetas de /garaje/etiquetar-3d/ y el armado lo hace moto-3d-blender.
# Coordenadas: x adelante, y arriba, z hacia el escape (derecha). Distancia entre ejes 1,23 m.
import numpy as np

from motor import O, Y, banda

EJES = 1.23
ISLAS = {"isla": 24, "isla_pintura": 120, "rigidas": ("llanta", "rin", "disco", "corona", "freno", "_quitar", "direccional")}
SOBRANTES = False


def cortar(m):
    x, y, z, az = m.x, m.y, m.z, m.az
    nx, ny = m.nx, m.ny
    xd, yd, Rd, rd = m.rueda(0.611, 0.273, 0.271, 0.02)
    xt, yt, Rt, rt = m.rueda(-0.616, 0.305, 0.29, 0.02)
    m.medidas.update(eje_del=[xd, yd], eje_tras=[xt, yt], R_del=Rd, R_tras=Rt)
    print(f"ruedas del ({xd:.3f},{yd:.3f}) R={Rd:.3f}  tras ({xt:.3f},{yt:.3f}) R={Rt:.3f}")
    pol = lambda P: m.poligono(x, y, P)

    # --- Luces: faro ancho en la cara frontal de la cubierta del manubrio, direccionales en sus esquinas;
    # stop en la cara trasera del colin con las direccionales traseras a los lados
    m.regla("ambar.direccional_del_der", Y([x - 0.30, banda(y, 0.955, 1.065), banda(z, 0.155, 0.23), nx - 0.1]))
    m.regla("ambar.direccional_del_izq", Y([x - 0.30, banda(y, 0.955, 1.065), banda(-z, 0.155, 0.23), nx - 0.1]))
    m.regla("luz.faro", Y([x - 0.30, banda(y, 0.955, 1.065), 0.155 - az, nx - 0.3]))
    m.regla("ambar.direccional_tras_der", Y([-0.78 - x, banda(y, 0.72, 0.86), banda(z, 0.10, 0.17), -0.3 - nx]))
    m.regla("ambar.direccional_tras_izq", Y([-0.78 - x, banda(y, 0.72, 0.86), banda(-z, 0.10, 0.17), -0.3 - nx]))
    m.regla("stop.stop", Y([-0.78 - x, banda(y, 0.72, 0.86), 0.10 - az, -0.4 - nx]))

    # --- Ruedas
    m.regla("caucho.llanta_del", Y([rd - 0.195, Rd + 0.010 - rd, 0.05 - az]))
    m.regla("caucho.llanta_tras", Y([rt - 0.208, Rt + 0.010 - rt, 0.055 - az]))
    m.regla("disco.disco_del", Y([banda(rd, 0.03, 0.125), banda(z, 0.035, 0.062)]))
    m.regla("rin.rin_del", Y([0.196 - rd, banda(z, -0.05, 0.035)]))
    m.regla("metal.corona", Y([0.13 - rt, banda(-z, 0.045, 0.09)]))
    m.regla("metal.freno_tras", Y([0.11 - rt, banda(z, 0.045, 0.10)]))
    m.regla("rin.rin_tras", Y([0.209 - rt, 0.045 - az]))

    # --- Tren delantero
    df = m.recta(x, y, (xd, yd), (0.31, 0.84))
    m.regla("oscuro.caliper_del", Y([banda(x, 0.52, 0.70), banda(y, 0.26, 0.42), banda(z, 0.04, 0.11), 0.15 - rd, df - 0.03]))
    m.regla("cromo.barras", Y([0.030 - df, banda(az, 0.04, 0.12), banda(y, 0.42, 0.62)]))
    m.regla("metal.horquilla", Y([0.040 - df, banda(az, 0.04, 0.12), 0.62 - y]))
    m.regla("pintura.guardabarros_del", Y([banda(rd, Rd - 0.01, Rd + 0.10), banda(y, 0.50, 0.72), 0.08 - az, df - 0.03]))

    # --- Manubrio, espejos y cubierta del manubrio
    m.regla("espejo.espejo_der", Y([y - 1.07, z - 0.10]))
    m.regla("espejo.espejo_izq", Y([y - 1.07, -z - 0.10]))
    m.regla("caucho.puno_der", Y([banda(y, 0.93, 1.03), z - 0.24]))
    m.regla("caucho.puno_izq", Y([banda(y, 0.93, 1.03), -z - 0.24]))
    m.regla("oscuro.manubrio", Y([banda(y, 0.90, 1.07), az - 0.16, banda(x, 0.10, 0.45)]))
    m.regla("pintura.frente", Y([banda(x, 0.12, 0.46), banda(y, 0.92, 1.13), 0.23 - az]))

    # --- Carroceria
    ASIENTO = [(-0.80, 0.865), (-0.55, 0.915), (-0.25, 0.89), (-0.08, 0.80), (-0.04, 0.72), (-0.25, 0.745), (-0.55, 0.79), (-0.80, 0.825)]
    m.regla("asiento.asiento", Y([pol(ASIENTO), 0.15 - az, ny + 0.2]))
    m.regla("oscuro.agarradera", Y([banda(x, -0.96, -0.58), banda(y, 0.80, 0.96), az - 0.085]))
    COLA = [(-0.98, 0.88), (-0.80, 0.87), (-0.55, 0.80), (-0.25, 0.75), (-0.08, 0.67), (-0.20, 0.58), (-0.55, 0.60), (-0.85, 0.69), (-1.00, 0.80)]
    m.regla("pintura.colin", Y([pol(COLA), 0.20 - az]))
    m.regla("plastico.portaplaca", Y([-0.88 - x, banda(y, 0.52, 0.72), 0.16 - az]))
    m.regla("plastico.guardabarros_tras", Y([banda(x, -1.0, -0.66), banda(y, 0.40, 0.74), 0.12 - az]))
    ESCUDO = [(0.08, 0.96), (0.28, 0.96), (0.56, 0.73), (0.56, 0.62), (0.32, 0.55), (0.24, 0.22), (0.15, 0.20), (0.10, 0.44), (-0.08, 0.52), (-0.10, 0.62), (0.02, 0.80)]
    m.regla("pintura.carenado", Y([pol(ESCUDO), 0.24 - az]))
    TAPA = [(-0.55, 0.64), (-0.25, 0.72), (-0.02, 0.64), (0.06, 0.47), (-0.15, 0.40), (-0.55, 0.47)]
    m.regla("pintura.tapa_lateral", Y([pol(TAPA), az - 0.05]))

    # --- Mecanica a la vista
    ESCAPE = [(-0.88, 0.43), (-0.86, 0.36), (-0.45, 0.26), (-0.10, 0.17), (0.12, 0.18), (0.12, 0.24), (-0.30, 0.34), (-0.62, 0.46)]
    m.regla("metal.escape", Y([pol(ESCAPE), z - 0.055]))
    m.regla("resorte.amortiguador_der", Y([banda(x, -0.63, -0.50), banda(y, 0.38, 0.67), banda(z, 0.06, 0.17)]))
    m.regla("resorte.amortiguador_izq", Y([banda(x, -0.63, -0.50), banda(y, 0.38, 0.67), banda(-z, 0.06, 0.17)]))
    MOTOR = [(-0.32, 0.40), (-0.10, 0.47), (0.13, 0.46), (0.17, 0.30), (0.06, 0.17), (-0.26, 0.19)]
    m.regla("motor.motor", Y([pol(MOTOR), 0.17 - az]))
    BASC = [(-0.68, 0.24), (-0.68, 0.37), (-0.15, 0.43), (-0.06, 0.38), (-0.10, 0.27)]
    m.regla("chasis.basculante", Y([pol(BASC), az - 0.035]))
    m.regla("oscuro.posapies", Y([banda(y, 0.14, 0.29), banda(x, -0.45, 0.25), az - 0.12]))
    m.resto("chasis.chasis")


# Pre-etiquetas (despiezar.py): regla -> (texto, pieza, acabado). Best 125 negra con calcas naranja (fotos Galgo).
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
