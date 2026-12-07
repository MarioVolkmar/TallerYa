# Mejora de la skill moto-3d-textura: placa bien puesta (5-dic)
Lo tiene que aplicar una sesión dueña de la carpeta (el hook no deja a las demás escribir en `.claude/`).

1. Copiar `placa_portaplaca.js` a `.claude/herramientas/textura3d/placa_portaplaca.js`.
2. `fichas/mt03.json`, línea de la placa: `"c": [-1.016, 0.6, 0], "incl": -0.39` (hoy dice -0.985 y -0.3; la placa quedaba dentro del portaplaca). Es la única diferencia con `informes_noche/mt03-textura/ficha-mt03.json`.
3. `sin-etiquetas.md`, después de la viñeta «Grietas negras», agregar:
   - **Placa:** que no quede dentro ni lejos del portaplaca de Tripo. Medir con `placa_portaplaca.js` (rayos desde atrás sin la placa; PRE `const Y0,Y1,YC,SEP`: alto de la cara plana sin bloques, centro y separación) y copiar `c`/`incl` a la ficha. Sale pegada a lo más saliente (reflector); si se ve separada, mueve `c[0]` hasta 1 cm hacia adelante y prueba moviendo `moto.placa` desde PRE antes de rearmar. Revisar de atrás, de lado y en 3/4. Ejemplo: `fichas/mt03.json`.
4. `SKILL.md` línea 31 («placa en su sitio»): sin cambio.
