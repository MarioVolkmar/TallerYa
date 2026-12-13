"""Auditoría de líneas de TallerYa: qué tiene y qué le falta cada línea del catálogo.

Uso (desde la raíz del proyecto):
    venv/Scripts/python.exe .claude/skills/agregar-moto/auditar.py            # tabla Markdown de todas las líneas
    venv/Scripts/python.exe .claude/skills/agregar-moto/auditar.py nmax       # solo las que contienen "nmax"
    venv/Scripts/python.exe .claude/skills/agregar-moto/auditar.py --faltas   # solo las líneas a las que les falta algo

La lógica vive en garaje/auditoria_lineas.py (la misma del informe de la consola: ?seccion=faltantes y su PDF).
Cada celda: estado (✔ completo, ½ parcial, ✘ falta, · sin datos) y el detalle.
  Intervalos   tareas exactas/total, aproximadas y «sin_dato»
  Fallas       fallas «del modelo»/total
  Despiece     láminas · partes · tareas del plan con pieza enlazada
  Traducción   % de partes con nombre visible en español
  Mapa         mapa en garaje/despiece_mapas/
  Láminas      láminas del esquema pedagógico (3 = completo)
  3D           textura / realista = completo; Tripo sin textura o rasgos = parcial; familia = falta
  Fotos        vistas de referencia en FOTOS_MODELADO_TRIPO/<slug>/texturizado (solo local)
  Fuentes      manual y catálogo en manual_despiece/ (solo local) y fuentes citadas
  %            avance ponderado (más bajo = más le falta)
"""
import os
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

import django  # noqa: E402

django.setup()

from garaje.auditoria_lineas import COLUMNAS, auditar  # noqa: E402

MARCA = {"completo": "✔", "parcial": "½", "falta": "✘", "na": "·"}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    solo_faltas = "--faltas" in sys.argv
    fichas = auditar(args[0] if args else "")
    print("| Línea | " + " | ".join(e for _, e, _ in COLUMNAS) + " | % | Prioridad |")
    print("|---" * (len(COLUMNAS) + 3) + "|")
    for f in fichas:
        if solo_faltas and f.porcentaje >= 100:
            continue
        celdas = " | ".join(f"{MARCA[c.estado]} {c.detalle}" for c in f.columnas)
        print(f"| {f.nombre} | {celdas} | {f.porcentaje} | {f.prioridad} |")
    print(f"\n{len(fichas)} líneas · ✔ completo · ½ parcial (aproximado o de otra referencia de la línea) · ✘ falta · · sin datos")


if __name__ == "__main__":
    main()
