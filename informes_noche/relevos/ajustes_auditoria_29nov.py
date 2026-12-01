"""Correcciones de la auditoría externa del 29-nov sobre JSON sin script de armado (cb125f-culata).

Idempotente. Correr desde la raíz:
  venv/Scripts/python.exe informes_noche/relevos/ajustes_auditoria_29nov.py
Las láminas del Crypton se corrigen en su propio armar_<lámina>.py.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ajustes_auditoria_28nov import cargar, guardar  # noqa: E402  (al importarlo corre también el 28-nov: es idempotente)


def cb_culata():
    l = "cb125f-culata"; D = cargar(l)
    p2, p3 = D["pasos"][2], D["pasos"][3]
    if "suelta el piñón y" in p2["t"]:
        return print("ya", l)
    m = {**p2["m"], **p3["m"]}
    m = {k: v for k, v in m.items()}
    p2["m"] = {k: m[k] for k in ("15", "16")}
    p3["m"] = {k: m[k] for k in ("12", "6", "20", "5", "18")}
    p2["t"] = ("<b>Distribución y tuercas.</b> En frío, quita la tapa de culata (fig. E-1-1) y pon el PMS de compresión "
               "(marcas T y del piñón alineadas). Afloja el tensor, suelta el piñón y amarra la cadena: que no caiga al cárter. "
               "Después, en cruz, afloja las 4 [[15|tuercas]].")
    p3["t"] = ("<b>Portalevas.</b> Quita los [[12|tornillos]] del portalevas y la [[6|placa]] y saca el [[5|portalevas]]. "
               "Al armar: marcas alineadas, tuercas en cruz al torque del manual de servicio y dos vueltas a mano para comprobarlas.")
    guardar(l, D)


cb_culata()
