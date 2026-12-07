# Velocidad, 6-dic-2026 (sin commit)

Perfil: 375 px, CPU ×4, 4G, carga fría, servidor `tallerya-medir` (8024, runserver: estáticos sin comprimir). La CPU estaba compartida con otras sesiones: valen las comparaciones, no los absolutos.

## Hallazgo principal (solo desarrollo/DEBUG)
`garaje/esquemas.py` `indice()` revisaba en cada llamada (6 por ficha de moto) si la fuente de láminas era más nueva que `indice.json` (~450 `stat()`), y como `publicar()` no tocaba el índice cuando nada cambiaba, **republicaba (~1000 archivos leídos/escritos) en cada visita**. Producción no se afecta (`DEBUG` apagado), pero deformaba todas las mediciones locales y la sensación de lentitud al probar.
Arreglo: `publicar()` hace `touch()` del índice y `indice()` revisa la fuente a lo sumo cada 3 s.

| Medida (375/4G fría) | Antes | Después |
|---|---|---|
| Servidor `/garaje/3/` (ms, mejor de 3) | 3300-4000 | 900 (todavía alto por CPU compartida; 43 consultas) |
| Servidor `/garaje/57/` | 2980-3500 | 660 |
| Ficha NMAX (3): TTFB / FCP / 3D listo | 5,2 / 11,0 / 39,8 s | 1,6 / 5,0 / 19,4 s |
| Ficha MT-03 (57): TTFB / FCP / 3D listo | 1,8 / 5,1 / 22,1 s | 0,9 / 4,4 / 14,8 s |
| Ficha NMAX tibia, 3D listo | 21,7 | 16,9 |
| Ficha MT-03 tibia, 3D listo | 13,8 | 11,0 |

## Otras páginas (antes; sin cambio)
Servidor: portada 55 ms/15 consultas · talleres 36/10 · mecánicos 33/13 · usadas 18/6 · usadas/3 13/2.
Cliente: portada FCP 2,6 (tibia 1,2), tarea larga 2,2 s · talleres FCP 2,0 · usadas FCP 2,5 · detalle usadas FCP 1,9 / LCP 3,3 (foto).

## Probado y revertido (<10 % de mejora, regla de la skill)
- Portada: `content-visibility:auto` en las 4 secciones de abajo → tarea larga 2,4 s igual. La traza muestra 1,8 s de Layout dentro de la evaluación de `controles.js` (primer layout forzado por `innerWidth`), no en las secciones de abajo (el relayout completo en escritorio es 45 ms).
- Detalle de usadas: `fetchpriority="high"` en la primera foto → LCP 3,3 → 3,1-3,2. El LCP está atado al FCP (CSS que bloquea).
- Leaflet ya carga a demanda; no se tocó.

## GLB con textura (Duke, FZ 25, MT-03, NMAX): sin cambio
Ya van en WebP + meshopt: base 3072² de 435-520 KB, máscara 63-114 KB, 1,25-1,53 MB en total (~1,1-1,2 MB br, sobre el tope de 600). Pasar la base a 2048² ahorraría ~230 KB por modelo (≈0,2 s en 4G) y ~28 MB de GPU, pero cambia lo que se ve de cerca: **decisión del usuario / prueba visual** antes de hacerlo. La geometría no se tocó.

## Pendiente (impacto ÷ esfuerzo)
1. Medir de verdad con CSS comprimido y minificado (producción): en dev el CSS son 381 KB sin comprimir y domina FCP/LCP; en producción son 93 KB br en la ficha (tope 60).
2. Textura base a 2048² (arriba), probar a ojo en las 4 motos.
3. Ficha: 43 consultas (tope 35) y 1 repetida (`reglapicoplaca`).
4. Tarea larga de la portada (primer Layout 1,8 s a CPU×4): revisar peso del hero SVG (684 nodos) y del CSS.
5. Lo ya listado en `informes_noche/velocidad-moto.md` (armado genérico antes del GLB, espera de GPU).

Pruebas: `garaje.tests_esquemas` y `garaje.tests_despiece_publico` (26) OK. Sin cambios visuales: `revisar-ux` no aplica. Archivos tocados: solo `garaje/esquemas.py` (los demás intentos se revirtieron; `usadas/_galeria.html`, `talleres.css` e `inicio.html` pueden figurar modificados solo por fin de línea).

---
# Ronda 2: como producción (pedido del Ejecutivo)

Método: `DEBUG` apagado, `collectstatic` con la misma compresión (hash + .gz/.br, CSS minificado), servido con **waitress** (el de `C:\dev\TallerYa-produccion\venv`) en puertos 8031-8033 propios (no el 8080; ya detenidos), sin `build_js/` como en producción. Mismas mediciones 375/4G ×4, fría.

## Consultas de la ficha (`/garaje/3/`): 43 → 35, ninguna repetida
| Cambio | Consultas |
|---|---|
| `lecturas` precargadas en `detalle` y usadas por `pregunta_km`, `gastos._puntos`, historial (eran 4 consultas a la misma tabla) | −3 |
| `Despiece.para` reutiliza la línea ya cargada de la moto (antes pedía línea y marca otra vez) | −2 |
| `pico_placa.resumen` guardado en la moto por petición (la vista y la etiqueta lo pedían los dos: era la `reglapicoplaca` repetida) | −1 |
| Campanita: una consulta para «sin leer» y «urgentes» (antes dos); sirve a todas las páginas con sesión | −1 |
| Etiqueta de domiciliario: una consulta de verificaciones (antes dos) | −1 |
Moto 57: 38 → 32. Portada con sesión: 22.

| Servidor (ms, mejor de 3, DEBUG) | Antes | Después |
|---|---|---|
| `/garaje/3/` | 897 (con el arreglo de esquemas; 3300 al inicio) | **132** (35 consultas) |
| `/garaje/57/` | 663 | **102** (32) |
Parte de la baja es que la máquina estaba más libre; las consultas por sí solas pesan poco en sqlite local.

Pruebas: 293 (`garaje.tests`, `tests_kilometraje`, `tests_gastos`, `tests_avisos`, `tests_velocidad`, `tests_hoja_vida`, `notificaciones`, `domiciliarios`) OK.

## Cliente, producción simulada (375/4G ×4, fría; ficha NMAX con textura)
| Medida | Valor | Tope |
|---|---|---|
| TTFB | 0,5-0,7 s | |
| FCP / LCP | 1,8 / 2,3 s | 3,0 / 4,0 ✓ |
| 3D listo | 10,3-10,6 s (MT-03 9,0-10,6) | 20 ✓ (meta 12) |
| Tarea larga máx. | 1,25 s | 1,0 ✗ |
| CSS br / JS br / GLB br | 71 / 234 / 1177 KB | 60 ✗ / 250 ✓ / 600 ✗ |
La corrida «antes» de la ronda 2 no es comparable (usó un `build_js/` viejo que servía el modelo anterior).

## CSS bloqueante de la ficha: no se toca
71 KB br en 6 hojas (`tallerya.css` 42, `garaje.css` 22, `tw.css` ~5). A 9 Mbps son ~0,06 s; quitar 11 KB ahorra ~0,01 s. Con FCP 1,8 s el CSS no es el cuello (RTT + CPU ×4). Partir `tallerya.css` solo se justifica si se mide ganancia real en el celular; riesgo visual alto.

## JS del 3D minificado (`npm run js`): sin ganancia medida
A/B intercalado de 3 corridas, ficha NMAX: 3D listo 13,9/15,8/14,8 s sin minificar contra 17,6/15,4/15,5 s minificado; FCP igual. Producción sirve hoy sin `build_js/` (no hay Node allí): no hace falta.

## Portada: tarea larga (2,2-2,6 s a ×4): sin arreglo
- El Layout largo ocurre dentro de `controles.js` (lee `innerWidth` y fuerza el primer layout, que se haría igual antes del primer pintado). Aplazar esa lectura solo lo movería.
- Es de carga fría: en tibia la tarea máxima es 0,1-0,2 s. Un relayout completo ya cargada la página cuesta ~23 ms (escritorio); `contain` sobre el hero SVG (684 nodos, 328 círculos) no cambia nada (22→25-34 ms) y `content-visibility` en las secciones de abajo tampoco (probado antes).
- Hipótesis sin verificar: relayout por el cambio de fuente (Archivo/Oswald de Google Fonts llegan ~0,4 s después). Pendiente: fuentes propias con `size-adjust` en la tipografía de reserva, o bajar el nº de nodos del hero. Toca diseño.

## Pendiente
1. Tarea larga de la portada (arriba) y de la ficha (1,25 s).
2. GLB con textura 1,18 MB br: base 3072→2048 (decisión del usuario).
3. Decidir si la CPU compartida deja repetir A/B del 3D (ruido ±20 %).
Archivos tocados en esta ronda: `garaje/{views,kilometraje,gastos,models,pico_placa}.py`, `notificaciones/servicios.py`, `domiciliarios/templatetags/domiciliarios_tags.py`.

---
# Ronda 3: 3D sin tocar textura ni geometría
**Aplicado:** `moto3d/glb.js` `prepararGlb()` + `moto3d.js`: la lectura del GLB (JSON, descuantizado, meshopt, decodificación de las dos texturas) arranca antes de armar la moto genérica y corre a la par, en vez de después (`construirMoto` → `montarGlb`). No cambia lo que se dibuja.
A/B intercalado (ficha NMAX, 375/4G ×4, fría, servidor de desarrollo, 3 pares): 3D listo **13,6 / 15,2 / 15,8 s con el cambio** contra 16,5 / 16,1 / 18,0 sin él (−1,5 s de media, −9 %; la máquina estaba ocupada, pero fue mejor en los 3 pares).
Pruebas 3D estáticas (`tests_ver_3d`, `tests_visor_secundario`, `tests_velocidad`, `tests_etiquetar_3d`) OK. Abierto con 3D listo, sin errores de ejecución.

**No aplicado (por qué):**
- Saltarse el armado genérico en modelos de Tripo: `montarGlb` usa esa moto para piezas, placa y Personalizar; reescribirlo es riesgo alto en 2200 líneas sin red de pruebas visuales.
- Espera de GPU (`compilaAsync` ≈ 1 s, shaders): ya se cubre con el «boceto» (primer cuadro sin sombras con el aviso de carga quitado) y la caché de shaders en tibia; sin más margen sin cambiar materiales.
- Reflejos (`PMREM`, 0,7 s): ya se generan después del primer cuadro.
- Tarea larga máxima de la ficha: una `MajorGC` de ~1,4 s (memoria de texturas 3072² y geometrías). Solo baja con menos memoria (texturas), que está descartado por ahora.
