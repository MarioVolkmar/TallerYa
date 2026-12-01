---
name: revisar-3d
description: Revisa una o varias motos 3D «modelo completo» de TallerYa ya armadas desde Tripo (revisión automática en tanda con fallas clasificadas, hoja del visor real con luces, imagen-resumen contra las fotos), arma la tabla de qué se ve mal, si se puede corregir sin romper la regla de Tripo y su prioridad, aplica solo las correcciones permitidas y anota el resto con su opción. Úsala cuando pidan «revisar las motos 3D», «¿qué motos 3D merecen mejora?», «auditar el 3D de la X» o al cerrar una tanda de motos de Tripo.
---

# revisar-3d

Meta: ~5 min por moto mirando poco (una hoja del visor + el resumen) y una tabla para que el usuario decida.

## Regla del usuario (no se negocia)
La geometría de Tripo NO se cambia. Permitido: etiquetas y material por zona, luces (separarlas, `recorte` del faro), placa,
piezas flotando (`m.desplazar`), basura de Tripo (`oculta`), colores (`forzar`, `rinColor` por línea) y errores puntuales que
el usuario señale. Prohibido: llantas, rines, farolas o piezas propias encima, y deformar ruedas.
**Excepción permitida (usuario, 29-nov-2026), solo ruedas y solo si queda bien:** enderezado rígido de una rueda ladeada
(`ruedas.<lado>.enderezar: true` en la ficha de armado: llanta + rin + disco giran juntos, sin deformarse, hasta que su eje
quede en z). Si no queda bien, se deja la original y se anota. Medir la inclinación con `revisar.py` (plano por sectores,
ya no PCA: el PCA daba 2-4° falsos). Caso de uso: `informes_noche/3d-tripo-entero/ruedas.md`.

## Flujo
1. **Revisión automática en tanda** (raíz del proyecto):
   `venv/Scripts/python.exe -I .claude/skills/revisar-3d/scripts/revisar_tanda.py informes_noche/<carpeta>/revision_auto.md [motos]`
   Clasifica cada falla de `moto-3d-blender/scripts/revisar.py`: CORREGIBLE (luces, placa, flotantes, tonos, peso) /
   GEOMETRÍA de Tripo (ruedas torcidas, achatadas, fundidas, huecos) / PROBABLE-FALSO (rin de rayos con `rines_rayos` en la ficha).
2. **Motos de prueba**: una por línea de `usuario@prueba.com` (crear las que falten copiando otra: `km_inicial` es obligatorio) y
   **color vivo** (`color='#1e6fd9'`): en negro no se ven derrames ni manchas.
3. **Hoja del visor** (servidor en 8001, preview `tallerya`):
   `venv/Scripts/python.exe .claude/skills/revisar-3d/scripts/hojas_visor.py <scratchpad>/visor moto=pk ...` → `<moto>.jpg`
   (6 vistas con luces, 960×480). Mirar UNA hoja por moto; de cerca solo lo dudoso (`capturar.py` con una vista propia).
4. **Resumen**: `informes_noche/<carpeta>/<moto>/resumen.png` achicado a 900 px (render | foto) para comparar colores con la foto.
5. **Datos baratos antes que imágenes**: `fichas/<moto>.armado.json` (texto → material por parte) y la caja de cada luz
   (dirección muy chica o asimétrica = recorte malo).
6. **Tabla** en `informes_noche/<carpeta>/revision.md`: moto | qué se ve mal | ¿se corrige sin romper la regla? | prioridad
   (Alta = se nota al girar o falta una pieza; Media = color o luz visible; Baja = detalle).
7. **Corregir solo lo permitido** (`trampas.md` dice cómo) y volver a correr el armado (`correr.py` o `vuelta.sh`) y el paso 1.
   Subir `?v=` en `MODELOS_TRIPO` de `glb.js` por cada GLB que cambie.
8. **Ruedas ladeadas** (> 1° en `revisar.py`): `enderezar` en la ficha y comparar antes/después girando las ruedas (frente y
   atrás a 0° y 180°). **Lo que no se corrige** va en otra tabla con su opción: **regenerar en Tripo** (achatada, fundida, con
   huecos, pieza que falta). No aplicarla sin el usuario.

## Archivos aparte
- `trampas.md`: hallazgos típicos de Tripo y cómo se corrige cada uno (o por qué no).
- `scripts/vistas_revision.json`: las 6 vistas de la hoja.
- Primera revisión completa (15 motos): `informes_noche/3d-tripo-entero/revision.md`.
