# Ficha de la Honda CB 125F (MAX) para ciclo.py, modo «despiece»: Tripo la entrego de UNA sola malla (62 mil
# triangulos, sin textura). Aqui solo se separa en partes con nombre (sin piezas propias, sin mover geometria); el
# material lo ponen las etiquetas de /garaje/etiquetar-3d/ y el armado lo hace la skill moto-3d-blender.
# Coordenadas: x adelante, y arriba, z hacia el escape (derecha). Distancia entre ejes 1,28 m.
import numpy as np

from motor import O, Y, banda

EJES = 1.28
ISLAS = {"isla": 24, "isla_pintura": 120, "rigidas": ("llanta", "rin", "disco", "corona", "freno", "_quitar", "direccional")}
SOBRANTES = False   # (modo despiece: no se quita nada; lo suelto lo decide el usuario en la pagina de etiquetas)


def cortar(m):
    x, y, z, az = m.x, m.y, m.z, m.az
    nx, ny = m.nx, m.ny
    xd, yd, Rd, rd = m.rueda(0.636, 0.297, 0.293)
    xt, yt, Rt, rt = m.rueda(-0.632, 0.30, 0.296)
    m.medidas.update(eje_del=[xd, yd], eje_tras=[xt, yt], R_del=Rd, R_tras=Rt)
    print(f"ruedas del ({xd:.3f},{yd:.3f}) R={Rd:.3f}  tras ({xt:.3f},{yt:.3f}) R={Rt:.3f}")
    pol = lambda P: m.poligono(x, y, P)

    # --- Luces (primero: son chicas y las demas reglas no deben comerselas)
    # direccionales delanteras: las dos islas sueltas junto a la farola
    m.regla("ambar.direccional_del_der", Y([banda(x, 0.33, 0.42), banda(y, 0.90, 0.98), banda(z, 0.17, 0.30)]))
    m.regla("ambar.direccional_del_izq", Y([banda(x, 0.33, 0.42), banda(y, 0.90, 0.98), banda(-z, 0.17, 0.30)]))
    # Tripo dejo la direccional delantera izquierda suelta (3,8 cm del soporte; la derecha casi toca): pieza flotando,
    # se acerca 3,4 cm a su soporte sin deformarla (unico arreglo permitido por la regla del usuario)
    m.desplazar("ambar.direccional_del_izq", lambda P: P + np.array([0.006, -0.002, 0.034]))
    # direccionales traseras: bulbos a los lados del portaplaca
    m.regla("ambar.direccional_tras_der", Y([banda(x, -1.0, -0.88), banda(y, 0.625, 0.70), banda(z, 0.055, 0.19)]))
    m.regla("ambar.direccional_tras_izq", Y([banda(x, -1.0, -0.88), banda(y, 0.625, 0.70), banda(-z, 0.055, 0.19)]))
    # stop: bloque de la cola que mira atras
    m.regla("stop.stop", Y([-0.80 - x, banda(y, 0.765, 0.89), 0.075 - az, -0.4 - nx]))
    # faro: cara frontal de la farola bajo la ceja (mira adelante)
    m.regla("luz.faro", Y([x - 0.50, banda(y, 0.73, 0.905), 0.135 - az, nx - 0.25]))

    # --- Ruedas: llanta (r > 0,218), rin con manzana y rayos; disco adelante (+z), tambor y corona atras
    m.regla("caucho.llanta_del", Y([rd - 0.218, Rd + 0.010 - rd, 0.05 - az]))
    # (adelante-abajo de la rueda trasera, angulo -50 a 20, hay restos de otra pieza pegados a la banda: tope mas bajo)
    angt = np.degrees(np.arctan2(y - yt, x - xt))
    m.regla("caucho.llanta_tras", Y([rt - 0.218, Rt + 0.010 - 0.013 * (banda(angt, -50, 20) > 0) - rt, 0.05 - az]))
    m.regla("disco.disco_del", Y([banda(rd, 0.055, 0.125), banda(z, 0.022, 0.052)]))
    m.regla("rin.rin_del", Y([0.2185 - rd, banda(z, -0.05, 0.03)]))
    m.regla("metal.corona", Y([0.13 - rt, banda(-z, 0.045, 0.085)]))
    m.regla("metal.freno_tras", Y([0.10 - rt, banda(z, 0.045, 0.10)]))
    m.regla("rin.rin_tras", Y([0.2185 - rt, 0.045 - az]))
    

    # --- Tren delantero
    df = m.recta(x, y, (xd, yd), (0.385, 0.93))
    # (la mordaza va DESPUES de la horquilla: con la caja sola se llevaba la botella derecha y salia dorada)
    m.regla("oscuro.caliper_del", Y([banda(x, 0.50, 0.66), banda(y, 0.30, 0.45), banda(z, 0.04, 0.11), 0.16 - rd, df - 0.036]))
    m.regla("cromo.barras", Y([0.032 - df, banda(az, 0.05, 0.13), banda(y, 0.55, 0.80)]))
    m.regla("metal.horquilla", Y([0.042 - df, banda(az, 0.05, 0.13), 0.62 - y, x - 0.45]))
    m.regla("pintura.guardabarros_del", Y([banda(rd, 0.25, Rd + 0.07), banda(y, 0.42, 0.66), 0.075 - az, df - 0.035]))

    # --- Manubrio, espejos, tablero y farola
    m.regla("espejo.espejo_der", Y([y - 1.02, z - 0.17, 0.33 - x]))
    m.regla("espejo.espejo_izq", Y([y - 1.02, -z - 0.17, 0.33 - x]))
    m.regla("caucho.puno_der", Y([banda(y, 0.93, 1.06), z - 0.30]))
    m.regla("caucho.puno_izq", Y([banda(y, 0.93, 1.06), -z - 0.30]))
    m.regla("oscuro.tablero", Y([banda(x, 0.28, 0.44), banda(y, 0.93, 1.03), 0.10 - az]))
    m.regla("oscuro.manubrio", Y([y - 0.93, 0.44 - x, x - 0.08]))
    m.regla("pintura.farola", Y([banda(x, 0.36, 0.64), banda(y, 0.72, 1.06), 0.15 - az]))

    # --- Carroceria
    COLA = [(-1.02, 0.80), (-0.95, 0.93), (-0.80, 0.93), (-0.60, 0.86), (-0.52, 0.80), (-0.62, 0.74), (-0.85, 0.70), (-0.98, 0.70)]
    ASIENTO = [(-0.80, 0.885), (-0.55, 0.87), (-0.30, 0.83), (-0.17, 0.79), (-0.15, 0.73), (-0.35, 0.74), (-0.60, 0.79), (-0.78, 0.84)]
    TANQUE = [(-0.20, 0.73), (-0.18, 0.81), (-0.07, 0.895), (0.08, 0.915), (0.22, 0.885), (0.33, 0.83), (0.30, 0.74), (0.10, 0.70), (-0.10, 0.70)]
    ALETA = [(0.00, 0.86), (0.25, 0.84), (0.48, 0.72), (0.45, 0.64), (0.30, 0.47), (0.20, 0.47), (0.12, 0.60), (-0.05, 0.66)]
    TAPA = [(-0.60, 0.79), (-0.30, 0.74), (-0.05, 0.69), (0.10, 0.62), (0.05, 0.58), (-0.30, 0.60), (-0.58, 0.68)]
    m.regla("asiento.asiento", Y([pol(ASIENTO), 0.15 - az, ny + 0.2]))
    m.regla("pintura.colin", Y([pol(COLA), 0.18 - az]))
    m.regla("pintura.aleta_tanque", Y([pol(ALETA), az - 0.105]))
    m.regla("pintura.tanque", Y([pol(TANQUE), 0.16 - az]))
    m.regla("pintura.tapa_lateral", Y([pol(TAPA), az - 0.06]))
    m.regla("plastico.guardabarros_tras", Y([banda(x, -0.95, -0.62), banda(y, 0.55, 0.72), 0.10 - az]))
    m.regla("plastico.portaplaca", Y([-0.90 - x, banda(y, 0.25, 0.70), 0.20 - az]))
    m.regla("oscuro.agarradera", Y([banda(x, -0.85, -0.55), banda(y, 0.70, 0.80), az - 0.12]))

    # --- Mecanica a la vista
    ESCAPE = [(-0.82, 0.47), (-0.76, 0.52), (-0.40, 0.40), (-0.05, 0.28), (0.20, 0.26), (0.22, 0.20), (-0.10, 0.18), (-0.45, 0.25), (-0.82, 0.40)]
    m.regla("metal.escape", Y([pol(ESCAPE), z - 0.06]))
    m.regla("resorte.amortiguador_der", Y([banda(x, -0.58, -0.42), banda(y, 0.36, 0.70), banda(z, 0.08, 0.17)]))
    m.regla("resorte.amortiguador_izq", Y([banda(x, -0.58, -0.42), banda(y, 0.36, 0.70), banda(-z, 0.08, 0.17)]))
    MOTOR = [(-0.20, 0.25), (-0.22, 0.48), (-0.05, 0.62), (0.10, 0.62), (0.22, 0.50), (0.22, 0.30), (0.10, 0.22), (-0.10, 0.21)]
    m.regla("motor.motor", Y([pol(MOTOR), 0.17 - az]))
    BASC = [(-0.66, 0.26), (-0.66, 0.36), (-0.20, 0.42), (-0.12, 0.40), (-0.12, 0.30), (-0.20, 0.30)]
    m.regla("chasis.basculante", Y([pol(BASC), az - 0.04]))
    m.regla("oscuro.posapies", Y([banda(y, 0.15, 0.28), banda(x, -0.45, 0.20), az - 0.12]))
    m.resto("chasis.chasis")


# Pre-etiquetas para /garaje/etiquetar-3d/ (despiezar.py): nombre de la regla (tras el punto) -> (texto, pieza, acabado).
# CB 125F negra (fotos Galgo): tanque, aletas, colin, tapas, farola y guardabarros delantero del color de la moto;
# resortes rojos y mordaza dorada (accesorios de color: se dejan en metal/aluminio, el usuario corrige si quiere).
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
    "farola": ("Carenado de la farola, color moto (principal)", "frente", "pintura"),
    "asiento": ("Asiento", "asiento", "vinilo"),
    "colin": ("Colin, color moto (principal)", "colin", "pintura"),
    "aleta_tanque": ("Aletas del tanque, color moto (principal)", "carenado", "pintura"),
    "tanque": ("Tanque, color moto (principal)", "tanque", "pintura"),
    "tapa_lateral": ("Tapas laterales, color moto (principal)", "tapa_lateral", "pintura"),
    "guardabarros_tras": ("Guardabarros trasero", "guardabarros_tras", "plastico_mate"),
    "portaplaca": ("Porta placa", "portaplaca", "plastico_mate"),
    "agarradera": ("Agarradera", "otra", "plastico_mate"),
    "escape": ("Escape", "escape", "aluminio"),
    "amortiguador_der": ("Amortiguador derecho", "amortiguador", "aluminio"),
    "amortiguador_izq": ("Amortiguador izquierdo", "amortiguador", "aluminio"),
    "motor": ("Motor", "motor", "motor"),
    "basculante": ("Basculante", "basculante", "plastico_mate"),
    "posapies": ("Posapies", "posapies", "plastico_mate"),
    "chasis": ("Chasis", "chasis", "chasis"),
}
