# pulir3d: acabado de los GLB «modelo completo» armados desde Tripo (30-nov)

Qué arregla: la carrocería de Tripo sale arrugada y la pintura del visor (barniz de espejo) marcaba cada faceta con
parches blancos. `pulir.py` trabaja sobre el GLB ya despiezado (no cambia nombres, extras ni piezas mecánicas):
1. suelda vértices y suaviza solo carrocería (`pintura.*`, `asiento.*`, plásticos de carenaje) con Taubin
   (conserva volumen, filos de diseño > `--arista` y costuras con piezas duras; tope de corrimiento `--tope`);
2. recalcula normales con ángulo de quiebre `--quiebre`;
3. pone `extras.acabado` a las piezas `pintura.*` (barniz suave: sin parches; Personalizar sigue pintando).

Receta aplicada a las 19 motos (parte siempre del original, nunca de uno ya pulido):
`venv/Scripts/python.exe .claude/herramientas/pulir3d/pulir.py original.glb salida.glb --iter 45 --arista 72 --tope 0.02 --quiebre 50 --pintura 0.45,0.3,0.6,0.3 --islas 0.0012 --mayoria 0.05 --bordes 20`
(desde el 30-nov por la tarde, con islas, mayoría y bordes; luego `luces.py`)

- Originales sin pulir: `privado/respaldo_glb_30nov/` (solo local). Una moto nueva: pulir la salida de moto-3d-blender.
- `--subdiv 1` redondea más (Loop) pero sube ~0,5 MB por moto: solo si se acepta el peso.
- Trampa: el visor exige escala uniforme por nodo (con escala por eje el asiento salía transparente); `glbio.py` ya lo hace.
- Tras cambiar un GLB, subir su `?v=` en `garaje/static/garaje/js/moto3d/glb.js`.
- Ver el resultado: `capturar.py salida.png <pk> 0 .claude/herramientas/pulir3d/vistas3.json 800 600` (skill moto-3d-blender).
- No aplicado a nmax, nkd, boxer, xtz 125/150, mt03 ni fz25 (otra tubería, sin `modelo_completo`): probar una antes.
- Luces (30-nov): después de pulir, `luces.py pulido.glb salida.glb` (carcasa oscura, reflector hundido, lente y brillo
  de encendido; ver el docstring). Los pulidos sin luces están en `privado/respaldo_glb_30nov_pulido/`: partir de ahí.
- Bordes de la pintura (`bordes.py`): `--islas` pasa las manchitas sueltas a la pieza de alrededor y `--bordes` corta
  los triángulos del borde por una curva alisada (sin zigzag; +3,5 % de triángulos). Mover vértices no sirve (los
  triángulos de Tripo se aplastan) y cortar antes del pulido marca astillas. Comparar capturas tomadas seguidas: la luz
  cambia algo entre corridas y engaña.
- `--mayoria 0.05` (filtro de mayoría, antes del pulido): cerca de la frontera, cada cara pasa a la pieza que cubre >60 %
  del área a 5 cm sobre la misma superficie; quita lenguas, entrantes e islas medianas de la etiqueta de Tripo.
  Descartado: alisar la curva del corte con ventana larga (`--bordes 80 --tope-bordes 0.04`): el signo se confunde y
  salen astillas negras dentro del azul.
- Pendiente (no hecho): calcas y dos tonos de fábrica.
