# Ficha de la Honda Wave 110S para ciclo.py, modo «despiece» (Tripo de UNA malla, 62 mil triangulos, sin textura;
# tanda 28-nov-2026, metodo de informes_noche/3d-tripo-entero/metodo.md). Solo separa partes con nombre: sin piezas
# propias ni geometria movida. Coordenadas: x adelante, y arriba, z hacia el escape (derecha). Entre ejes 1,227 m.
import numpy as np

from motor import Y, banda

EJES = 1.227
ISLAS = {"isla": 24, "isla_pintura": 120, "rigidas": ("llanta", "rin", "disco", "corona", "freno", "_quitar", "direccional")}
SOBRANTES = False


def cortar(m):
    x, y, z, az = m.x, m.y, m.z, m.az
    nx, ny = m.nx, m.ny
    # (centros con la vuelta entera sin los sectores con guardabarros: circulo.py; la delantera da 0,268-0,271 en todos)
    xd, yd, Rd = 0.6116, 0.2687, 0.2662
    xt, yt, Rt = -0.6138, 0.2808, 0.2727
    rd, rt = np.hypot(x - xd, y - yd), np.hypot(x - xt, y - yt)
    m.medidas.update(eje_del=[xd, yd], eje_tras=[xt, yt], R_del=Rd, R_tras=Rt)
    pol = lambda P: m.poligono(x, y, P)

    # --- Luces
    m.regla("ambar.direccional_del_der", Y([banda(x, 0.36, 0.52), banda(y, 0.70, 0.84), banda(z, 0.09, 0.18), nx - 0.2]))
    m.regla("ambar.direccional_del_izq", Y([banda(x, 0.36, 0.52), banda(y, 0.70, 0.84), banda(-z, 0.09, 0.18), nx - 0.2]))
    m.regla("ambar.direccional_tras_der", Y([banda(x, -0.88, -0.76), banda(y, 0.618, 0.69), banda(z, 0.06, 0.17)]))
    m.regla("ambar.direccional_tras_izq", Y([banda(x, -0.88, -0.76), banda(y, 0.618, 0.69), banda(-z, 0.06, 0.17)]))
    m.regla("stop.stop", Y([-0.86 - x, banda(y, 0.74, 0.88), 0.07 - az, -0.3 - nx]))
    m.regla("luz.faro", Y([x - 0.30, banda(y, 0.87, 1.02), 0.12 - az, nx - 0.30]))

    # --- Ruedas: llanta, rin; disco adelante (+z); corona (-z) y tambor (+z) atras
    m.regla("caucho.llanta_del", Y([rd - 0.186, 0.273 - rd, 0.045 - az]))
    m.regla("caucho.llanta_tras", Y([rt - 0.186, 0.281 - rt, 0.047 - az]))
    m.regla("disco.disco_del", Y([banda(rd, 0.03, 0.135), banda(z, 0.035, 0.058)]))
    m.regla("rin.rin_del", Y([0.187 - rd, 0.035 - az]))
    m.regla("metal.corona", Y([0.092 - rt, banda(-z, 0.044, 0.066)]))
    m.regla("metal.freno_tras", Y([0.10 - rt, banda(z, 0.054, 0.08)]))
    m.regla("rin.rin_tras", Y([0.187 - rt, 0.040 - az]))  # (con 0,054 se llevaba la cadena y el brazo del freno: no de revolucion)

    # --- Tren delantero
    df = m.recta(x, y, (xd, yd), (0.33, 0.92))
    m.regla("oscuro.caliper_del", Y([0.16 - rd, rd - 0.05, banda(z, 0.04, 0.12), df - 0.034, xd + 0.02 - x]))
    m.regla("metal.horquilla", Y([0.045 - df, banda(az, 0.04, 0.12), 0.62 - y, y - 0.18]))
    m.regla("pintura.guardabarros_del", Y([banda(rd, 0.25, 0.42), banda(y, 0.45, 0.68), 0.07 - az, x - 0.35]))

    # --- Manubrio, espejos, tablero, frente
    m.regla("espejo.espejo_der", Y([y - 1.06, z - 0.18]))
    m.regla("espejo.espejo_izq", Y([y - 1.06, -z - 0.18]))
    m.regla("caucho.puno_der", Y([banda(y, 0.86, 1.00), z - 0.29]))
    m.regla("caucho.puno_izq", Y([banda(y, 0.86, 1.00), -z - 0.29]))
    m.regla("oscuro.tablero", Y([banda(x, 0.08, 0.26), banda(y, 0.95, 1.06), 0.10 - az, ny - 0.3]))
    m.regla("pintura.cubre_manubrio", Y([y - 0.86, 0.40 - x, x - 0.02]))
    FRENTE = [(0.24, 0.88), (0.42, 0.85), (0.56, 0.72), (0.52, 0.58), (0.40, 0.45), (0.28, 0.40), (0.22, 0.60)]
    m.regla("pintura.frente", Y([pol(FRENTE), 0.20 - az]))

    # --- Carroceria
    ASIENTO = [(-0.68, 0.84), (-0.40, 0.84), (-0.10, 0.82), (0.02, 0.76), (-0.05, 0.71), (-0.40, 0.73), (-0.68, 0.77)]
    COLA = [(-0.98, 0.86), (-0.70, 0.84), (-0.40, 0.76), (0.05, 0.72), (0.12, 0.58), (-0.10, 0.48), (-0.45, 0.52), (-0.80, 0.62), (-0.98, 0.72)]
    PISO = [(0.12, 0.58), (0.26, 0.64), (0.30, 0.42), (0.22, 0.20), (0.05, 0.25), (-0.05, 0.42)]
    m.regla("asiento.asiento", Y([pol(ASIENTO), 0.15 - az, ny + 0.2]))
    m.regla("pintura.carenado_trasero", Y([pol(COLA), 0.20 - az]))
    m.regla("plastico.escudo", Y([pol(PISO), 0.20 - az]))
    m.regla("plastico.portaplaca", Y([-0.82 - x, banda(y, 0.28, 0.66), 0.16 - az]))
    m.regla("oscuro.agarradera", Y([banda(x, -0.90, -0.55), banda(y, 0.80, 0.92), az - 0.11]))

    # --- Mecanica a la vista
    ESCAPE = [(-0.78, 0.36), (-0.74, 0.46), (-0.40, 0.42), (-0.10, 0.30), (0.12, 0.22), (0.10, 0.15), (-0.10, 0.17), (-0.40, 0.26), (-0.78, 0.30)]
    m.regla("metal.escape", Y([pol(ESCAPE), z - 0.05]))
    m.regla("resorte.amortiguador_der", Y([banda(x, -0.64, -0.48), banda(y, 0.36, 0.64), banda(z, 0.05, 0.14)]))
    m.regla("resorte.amortiguador_izq", Y([banda(x, -0.64, -0.48), banda(y, 0.36, 0.64), banda(-z, 0.05, 0.14)]))
    MOTOR = [(-0.20, 0.20), (-0.22, 0.42), (-0.05, 0.48), (0.12, 0.42), (0.20, 0.30), (0.15, 0.17), (-0.05, 0.13)]
    m.regla("motor.motor", Y([pol(MOTOR), 0.15 - az]))
    BASC = [(-0.66, 0.24), (-0.66, 0.34), (-0.20, 0.38), (-0.12, 0.36), (-0.12, 0.26), (-0.20, 0.24)]
    m.regla("chasis.basculante", Y([pol(BASC), az - 0.03]))
    m.regla("oscuro.posapies", Y([banda(y, 0.15, 0.30), banda(x, -0.45, 0.20), az - 0.12]))
    m.resto("chasis.chasis")


# Pre-etiquetas (despiezar.py): regla -> (texto, pieza, acabado). Wave 110S blanca con negro (fotos): frente, cubre
# manubrio, carenado trasero y guardabarros del color de la moto; escudo y piso negros.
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
    "horquilla": ("Botellas de la horquilla, aluminio", "horquilla", "aluminio"),
    "guardabarros_del": ("Guardabarros delantero, color moto (principal)", "guardabarros_del", "pintura"),
    "espejo_der": ("Espejo derecho", "espejo", "plastico_brillo"),
    "espejo_izq": ("Espejo izquierdo", "espejo", "plastico_brillo"),
    "puno_der": ("Puno derecho, caucho", "puno", "caucho"),
    "puno_izq": ("Puno izquierdo, caucho", "puno", "caucho"),
    "tablero": ("Tablero", "tablero", "plastico_brillo"),
    "cubre_manubrio": ("Cubre manubrio, color moto (principal)", "manubrio", "pintura"),
    "frente": ("Frente, color moto (principal)", "frente", "pintura"),
    "asiento": ("Asiento", "asiento", "vinilo"),
    "carenado_trasero": ("Carenado trasero, color moto (principal)", "carenado", "pintura"),
    "escudo": ("Escudo y piso, plastico mate", "otra", "plastico_mate"),
    "portaplaca": ("Porta placa", "portaplaca", "plastico_mate"),
    "agarradera": ("Agarradera trasera, plastico mate", "otra", "plastico_mate"),
    "escape": ("Escape", "escape", "aluminio"),
    "amortiguador_der": ("Amortiguador derecho", "amortiguador", "aluminio"),
    "amortiguador_izq": ("Amortiguador izquierdo", "amortiguador", "aluminio"),
    "motor": ("Motor", "motor", "motor"),
    "basculante": ("Basculante", "basculante", "chasis"),
    "posapies": ("Posapies", "posapies", "plastico_mate"),
    "chasis": ("Chasis", "chasis", "chasis"),
}
