---
name: moto-3d-textura
description: Arma el 3D «textura pintable» de una moto para el visor de TallerYa desde el GLB de Tripo CON TEXTURA (calcas, logos, faros y dos tonos salen de la textura) y, o bien el «modelo completo» ya etiquetado de esa moto, o bien sin etiquetas (ficha de zonas), dejando que Personalizar siga cambiando pintura, acabado, rines y sillín. Un comando, ~1 min. Úsala cuando el usuario envíe un GLB de Tripo con textura de una moto, o pida «pasar la X al método con textura», «el 3D con textura de la X» o «que la X se vea como la Aerox».
---

# moto-3d-textura

Hecha con la Aerox 155 (30-nov-2026). El color sale de la textura horneada de Tripo; una máscara dice dónde va la pintura de Personalizar. La geometría de Tripo no se toca. Trampas: `trampas.md` (leer antes de ajustar la máscara o el visor).

**Elegir camino:** Tripo despiezado (`tripo_part_N`) con etiquetas hechas → camino A (abajo). Tripo de UNA malla, o sin etiquetas → **camino B: `sin-etiquetas.md`** (10-46 s por armada). Publicar, verificar y reglas valen para los dos.

## Entradas del camino A (sin las tres, no empezar)
1. **GLB de Tripo con textura** de la moto, con la **misma segmentación** del despiezado ya etiquetado (mismas partes `tripo_part_N`). Pedirlo al usuario; guardarlo en `FOTOS_MODELADO_TRIPO/<moto>/` (solo local).
2. **GLB «modelo completo» del visor** de esa moto (`garaje/static/garaje/modelos/<moto>_tripoN.glb`): de él se heredan nodos «material.pieza» y extras por cercanía. Si no existe, primero `moto-3d-blender`.
3. **Ficha** `moto-3d-blender/fichas/<moto>.json`: su bloque `ruedas` da las partes de malla fina.

## Flujo
1. Armar (salida primero al scratchpad):
   `venv/Scripts/python.exe -I .claude/skills/moto-3d-textura/correr.py <moto> <tripo_textura.glb> <glb_actual.glb> <salida.glb> [--quitar N,N] [--vista carpeta]`
   - Encadena `weld`, `simplify` 0.25/0.002 (cuerpo) y 0.36/0.0006 (ruedas), `.claude/herramientas/textura3d/armar_textura.py` y `validate`.
   - `--quitar`: partes etiquetadas «Quitar» en `garaje/etiquetas_3d/` (por defecto 0, la base). `--vista`: vuelca atlas y máscara para mirarlos.
2. Revisar la salida del comando: validación sin errores, peso ≤ ~2,2 MB, nodos `pintura.*`, `asiento.*`, `rin.*` y `caucho.*` presentes.
3. Publicar: copiar a `garaje/static/garaje/modelos/<moto>_textura1.glb` y sumar la línea en `MODELOS_TEXTURA` de `garaje/static/garaje/js/moto3d/glb.js` (regex de línea → archivo `?v=1`; subir `?v=` en cada rearmado). Con eso la textura es el modelo por defecto de esa línea; `?modelo3d=tripo` muestra el anterior.
4. Verificar en el visor real con una moto de prueba de esa línea (servidor en 8001):
   `venv/Scripts/python.exe .claude/skills/moto-3d-blender/scripts/capturar.py salida.png <pk> 0 .claude/herramientas/pulir3d/vistas3.json 600 400`
   Tres capturas: de fábrica y dos combinaciones (color, rines, sillín y acabado se cambian en `Moto.color`, `color_secundario` y `estilo` de la moto de prueba; restaurarla al final). Una sola hoja ≤ 900 px junto a la foto.
5. Informe corto en `informes_noche/<moto>-textura/` con la hoja y lo que no quedó bien.

## Listo cuando
- De fábrica se parece a la foto más que el modelo liso (calcas, logos, faros).
- Al cambiar color la pintura cambia pareja y las calcas quedan; rines y sillín toman su color; faros y stop encienden; placa en su sitio.
- `validate` sin errores; `node --check` sobre una copia `.mjs` de `glb.js` si se tocó.
- Sin commit salvo orden del usuario. Si cambia la carga, medir con `optimizar-velocidad`; cambios visibles, `revisar-ux`.

## Reglas
- No cambiar la geometría ni la textura de Tripo (el camino B parte triángulos sobre sí mismos y limpia solo la franja del borde de la pintura); solo la máscara (`mascara_regla.py`) y las reglas del visor.
- Una moto por sesión (`opus`, `medium`). No tocar los GLB de otras motos.
- Si la textura viene con poca resolución o con la luz de la foto horneada, decirlo con franqueza y pedir al usuario otra exportación antes de pelear con la máscara.
