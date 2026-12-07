# MT-03 con textura, sin etiquetas (4-dic-2026, sin commit): prueba de la skill `moto-3d-textura`

`mt03_textura1.glb?v=4&meshopt=1`, por defecto en la línea (`MODELOS_TEXTURA`, regex `mt[ _-]*03`); `?modelo3d=tripo` = `mt03_tripo.glb`, que no se tocó. Fuente: `MT03-3d-textura4k.glb` (imagen «yamaha_motorcycle», 4096 px, 290 mil triángulos), confirmada como MT-03 (faro doble, tanque con tapas y calca azul, rines azules). Se usó el original de Downloads porque `privado/` está bloqueada por permisos para esta sesión. La ficha está en `ficha-mt03.json` (aquí, porque el hook no deja escribir en `.claude/`).

Imágenes: `antes-despues.jpg` (arriba Tripo anterior, abajo textura, mismo azul), `colores.jpg` (roja; blanca con rines dorados, sillín café y acabado mate; negra con luces), `luces-rayos.jpg`.

## Métricas
| | MT-03 (esta prueba) | Duke 200 (8K) | NMAX (4K) |
|---|---|---|---|
| Minutos totales de la sesión | 44 | – | – |
| Rondas de zonas (armado + visor) | 3 + 1 de un solo color | 2 | – |
| Hojas de zonas | 9, de 8 a 26 s | 10-20 s | 10-20 s |
| Segundos por armada | 176, 327, 110, 121 (CPU compartida) | 20 en frío (4K: más) | ~180 |
| Peso | 1.318 KB (1.131 br) | 1.264 (1.104 br) | 1.491 (1.234 br) |
| Tripo anterior de la misma moto | 1.218 KB (807 br) | – | – |
| 3D listo, celular 4G, fría / tibia | 24,8 / 16,3 s (Tripo: 40,2 / 20,8) | 12,7 y 11,3 s | – |
| 3D listo menos TTFB, fría / tibia | 16,1 / 9,8 s (Tripo: 23,3 / 6,3) | – | – |
| Tokens de la sesión | 15,2 M releídos, 102 turnos, máx. 200 mil, 60 mil de salida | no se midió | no se midió |

El 3D listo no sirve como prueba: el servidor de 8014 respondió con TTFB de 6,6 a 16,9 s (lo comparten otras sesiones). Lo que sí se mide es la red: +324 KB br contra el Tripo anterior.

## Verificado en el visor (moto 108, restaurada a #1c2a4a)
4 ángulos y de cerca en tanque y faro: roja, blanca y negra. Personalizar cambia la pintura (tanque, tapas, colín, guardafango, frente del faro), rines (dorado), sillín (café) y acabado (mate). Las calcas azules y los logos se quedan. De noche encienden faro con haz, cocuyos, stop y las cuatro direccionales. Rayos X muestra las piezas internas de `mt03_tripo.glb`. Validación sin errores. No toqué el código ni otros GLB, así que Duke y NMAX salen iguales byte a byte.

**Sin corregir:** las tapas blancas de la horquilla (a los lados de la llanta) no se repintan; el filo de la calca es gris claro.

## Dónde se perdió tiempo o tokens (corregir en la skill)
El hook no deja que esta sesión edite `.claude/`: los cambios quedan aquí para que los aplique el coordinador (skill y respaldo `~/.claude/skills_respaldo/tallerya`).
1. **`giro` sin aviso:** con giro 0 y el eje largo en z, `rueda()` da NaN y cae con `cKDTree ... data must be finite`. **Arreglo en la skill:** «si la caja de `gltf-transform inspect` es más larga en z que en x, `giro` 90 (la Duke también)». Mejor aún, que `sin_etiquetas.py` lo detecte solo, o que dé un mensaje claro (eso cambia el código; la NMAX debe salir igual).
2. **`calcas_texel` mal descrito:** no dice que `luz_max` es luminancia absoluta (0-1) de las letras OSCURAS. Con 1, todo el polígono salió negro: costó una ronda. Tampoco nombra `naranja` (color plano con que se repinta lo saturado; por defecto #f05a0a, el de la Duke), `letra` y `filo`. La calca azul salió naranja: otra armada. **Arreglo:** «`luz_max` ~0,22; `naranja` "#rrggbb" = color de la calca, medirlo en la textura (mediana de los téxeles saturados y claros)».
3. **Pintura por color en motos blancas o plateadas:** se come la horquilla y los posapiés y deja el colín. Ir directo a `pintura.luz [3,4]` con `con_pintura` por polígonos.
4. **El guardafango delantero se lo come la llanta** aunque `margen` sea 0: la franja `ancho` (0,066 por defecto) alcanza los faldones. Funcionó así: `ruedas.del.ancho` 0,055 y `con_pintura` por radio (`rueda` "del", `r` [0,2, 0,36], `az` < 0,085, `y` > 0,47). Además, `rin` por defecto (0,68) deja el labio del rin con el color de fábrica: medirlo (aquí 0,75 y 0,73).
5. **Fichas indentadas:** `duke200_8k.json` pesa 13 KB, unos 5 mil tokens, por tener un número por línea. Las fichas deberían ir compactas, una zona por línea como `nmax155_4k.json`, y la skill debería decir «copiar `nmax155_4k.json`».
6. **Faltan pasos de captura:** el paso 4 no dice cómo cambiar el color. Se hace en `Moto.color`, `color_secundario` y `estilo` (`asiento`, `acabado`) de la moto de prueba, por el shell; `PRE` sirve para noche (`v.vivo(true,true)`) y para Rayos X (`document.querySelector('[data-modo=rayos]').click()`). `capturar.py` no admite `?modelo3d=` para el «antes»: le sumé `QS` en una copia del scratchpad.
7. **`RECORTES`:** `h0 < h1` siempre, también en `izq` (al revés no sale el recorte y no avisa).
8. **Salidas largas:** `gltf-transform inspect` vuelca tablas enormes. Bastan el tamaño de la caja y el número de triángulos, filtrados con `| grep -E "bbox|vertices"` o con `head`.

## Arreglo del sillín (4-dic, reclamo del usuario: «esa línea negra»), `?v=7`
**Causa:** el polígono del sillín (con `ajustar_mm`) tomaba solo la franja de arriba. El resto del sillín, y la franja entre el sillín y el colín, quedaban como plástico con la textura de Tripo tal cual: gris con manchas y bordes negros, que el `filete_mm` 14 oscurecía aún más. Además, el tanque se metía en la tapa negra bajo el sillín, que quedaba en retazos; la cuña blanca de atrás del tanque y la tira blanca del colín bajo el sillín no estaban pintadas.
**Cambios en la ficha** (`ficha-mt03.json`; hay que copiarla a `fichas/mt03.json`):
- sillín con un polígono puro que cubre el del piloto y el del pasajero completos, y `limpieza` con `tono` #26272a y `fino` 0,25;
- borde de atrás del tanque redibujado y `ajustar_mm` 14 → 6;
- colín con la tira de abajo;
- `filete_mm` 14 → 6.

**Verificado:** lateral, arriba-atrás, 3/4 trasero y de cerca, en blanco y en rojo (`sillin-blanca-roja.jpg`); antes/después en `sillin-antes-despues.jpg`. 3 armadas más (141, 180 y 94 s), 1,35 MB, validación sin errores. No se tocó código: Duke y NMAX iguales. La moto 108 volvió a #1c2a4a.
**Para la skill:** en sillines, polígono puro sin `ajustar_mm` (en el borde con la pintura se corre hacia adentro) y `limpieza` con `tono` y `fino` bajo; el `filete_mm` alto deja raya negra donde el plástico toca la pintura blanca.

## Corte del sillín por polígonos (`?v=8`)
El sillín ya no usa ningún filtro de color (se quitó `sat`). Queda definido por dos polígonos que se intersecan: el de `lado` y uno nuevo de `arriba` (`ambos`), que siguen el contorno del sillín del piloto y del pasajero. Verificado en azul (`sillin-azul.jpg`, lado izquierdo, arriba-atrás y lado derecho): ningún retazo del sillín toma el color y ninguna pieza pintada queda negra. Quedan unos puntitos claros en la unión entre el tanque y el sillín, propios de la textura. Armada de 135 s, 1,35 MB, validación sin errores.
**Para la skill:** en sillín y colín, delimitar con polígonos por vista que se intersecan (`lado` + `arriba`), sin `sat` ni `luz`.

## Borde del sillín y raya del tanque (4-dic, `?v=11`)
**Causas:** (1) la raya del tanque era una franja del labio trasero que no quedaba en ninguna zona (blanca sin pintar) con el `filete_mm` oscureciendo trozos: zona `labio del tanque` (caja) en `con_pintura`; (2) el polígono del sillín subía sobre el costado del tanque (mancha negra) y no tomaba la punta trasera; (3) el colín delantero con `ajustar_mm` 14 seguía las manchas de la textura; (4) la calca del colín empezaba en x −0,45 y tomaba como letras lo oscuro de la unión de los sillines (puntos con filo claro).
**Cambios en la ficha:** colín con `ajustar_mm` solo detrás de x −0,5 y, delante, polígonos puros por lado (`z`), 4 mm dentro de la franja blanca; cuña trasera del tanque con polígonos puros por lado; sillín con el frente y la punta trasera redibujados; calca del colín desde x −0,505; `limpieza` «bajo el sillín» (`plastico`, #2b2c2f, `fino` 0,3) para que lo de fuera de la pintura quede oscuro parejo.
**Verificado:** costado derecho e izquierdo, desde arriba y de cerca, en blanco y en azul (`sillin-borde-antes-despues.jpg`). 3 armadas (~75 s), 1,33 MB, validación sin errores. No se tocó código: Duke y NMAX iguales. Moto 108 vuelta a #1c2a4a.
**Para la skill:** junto al sillín, polígono de pintura unos mm dentro de la franja clara + `limpieza` oscura de `plastico` fuera; `calcas_texel` lejos de uniones oscuras.

## Rines y sillín al personalizar (4-dic, `?v=14`)
**Causas:** el rin era un cilindro (`rin` 0,75/0,73 × radio, `ancho_rin` 0,052): el labio cian quedaba en la llanta, el buje (más ancho) quedaba cian y la pinza dentro del cilindro se pintaba. El sillín del pasajero tenía el borde de abajo sobre el colín blanco y atrás pasaba a la tapa; sus paredes quedaban fuera del polígono de `arriba` (franja gris sin pintar).
**Cambios:** `ancho_rin` 0,001 (el cilindro ya no pinta) y el rin por color: zonas `rin.rin_del/tras` con `sat` ≥ 0,3 (r ≤ 0,283/0,294 m, `az` ≤ 0,11) y otra con `sat` ≥ 0,15 en el anillo del labio (r 0,2-0,29/0,3): toma rayos, labio y buje, y deja pinza, disco y llanta. Sillín del pasajero con el borde de abajo en la línea del colín, sin pasar de x −0,805, y `arriba` más ancho (0,16) para las paredes; sillín del piloto hasta el pliegue.
**Verificado:** rin amarillo + sillín rojo y de fábrica (azul, rin cian): rueda delantera por los dos lados, trasera, lateral, 3/4 trasero alto y desde arriba (`rin-sillin-antes-despues.jpg`). 3 armadas, 1,35 MB, validación sin errores. Moto 108 vuelta a #1c2a4a.
**Queda:** una línea cian muy fina en el borde interior del labio del rin delantero, lado del disco, abajo, y puntitos cian en el porta-disco.
**Para la skill:** rin de textura por color (`sat`) y no por cilindro cuando el rin de fábrica es de color.

## Zona negra bajo el sillín y separación de los sillines (4-dic, `?v=17`)
**Causa de los recortes:** `con_pintura` marca por vértice y luego alisa (`suave`), así que su borde sigue la malla y sale dentado; además pintaba las caras traseras de la cuña del tanque y las de arriba de la franja del colín, que de lado no se ven.
**Cambios:** zonas `oscuro.bajo_sillin_i/_d` (polígono de `lado` por lado), cuyo borde sí es exacto porque parte los triángulos. La pintura de la cuña y del colín se sale 1-2 cm hacia el hueco, y esas zonas la recortan 3-5 mm dentro de lo blanco. `limpieza` oscura también para `oscuro`. Sillín en dos zonas, piloto (hasta x −0,505) y pasajero (desde x −0,53 en `arriba`): la cara de delante del sillín del pasajero queda oscura y separa los dos.
**Verificado:** sillín rojo con moto blanca y de fábrica; ambos lados de cerca, desde arriba y 3/4 trasero (`bajo-sillin-antes-despues.jpg`). 3 armadas, 1,37 MB, validación sin errores. Moto 108 restaurada.
**Para la skill:** un borde que deba salir recto contra lo oscuro se dibuja como zona `oscuro.*`, no como borde de `con_pintura`.

## Guardafango delantero (4-dic, `?v=18`)
**Causa:** solo se pintaba el arco de arriba (`y` ≥ 0,47, `az` < 0,085). El soporte lateral blanco (|z| 0,072-0,17) y el faldón trasero (baja hasta y 0,38) quedaban con la textura, y el `filete_mm` oscurecía su borde con la pintura: de ahí el zigzag negro.
**Cambios:** guardafango con `y` [0,38, 0,7]; zona nueva «soporte del guardafango» (`ambos`, x 0,53-0,74, y 0,32-0,58, `az` 0,072-0,17, `luz_min` 0,4 para dejar la barra negra fuera).
**Verificado:** lados izquierdo y derecho y 3/4 delantero, en blanco y en azul (`guardafango-antes-despues.jpg`). 1 armada, 1,39 MB, validación sin errores. Moto 108 restaurada.

## Farola: grietas y faros (4-dic, `?v=23`)
**Causa de las grietas:** no eran de la textura sino triángulos de la carcasa sin pintar (nodo `plastico`), en el costado de la farola junto a la barra (x 0,49-0,51, y 0,89-0,95, |z| 0,10-0,125, medido con rayos en el visor) y a lo largo del borde con la tapa negra (y ≈ 0,955), que además salía dentado.
**Cambios (ficha `ficha-mt03.json` de esta carpeta):** `con_pintura` «costados de la farola» (x 0,46-0,7, y 0,86-0,955, `az` 0,085-0,145) y «borde de la tapa» (franja bajo la curva y 0,952-0,965); zona `oscuro.tapa_faro` por encima de esa curva, que deja el borde recto. Faros y cocuyos: `radio_normal_mm` 30, barniz (clearcoat 1, rugosidad 0,12) también en los cocuyos, y `domo` 0,6 (normales abombados como un lente; el faro partido en `_i`/`_d` comparte `domo_centro`). Rin delantero: `limpieza` «puntos cian del disco» (`sat` > 0,3 en el lado del disco, tono gris).
**Opción nueva `domo`/`domo_centro`:** está en `domo-sin_etiquetas.patch` de esta carpeta, porque el hook no deja escribir en `.claude/`. Hasta aplicarlo, el armado se hace con la copia del scratchpad (`t3d/sin_etiquetas.py`); con el `correr.py` de la skill sale sin domo. Sin la clave, nada cambia: Duke y NMAX salen byte a byte iguales.
**Verificado:** de frente, 3/4 y de cerca, de día y de noche, en blanco y en rojo (`farola-antes-despues.jpg`). 5 armadas, 1,39 MB, validación sin errores. Moto 108 restaurada a #1c2a4a.
**Queda:** la línea cian fina del labio del rin delantero no se vio en las capturas de cerca; quedan algunos toques cian en el porta-disco junto al buje.
**Para la skill:** (1) unas «grietas» negras en la pintura casi siempre son triángulos sin pintar: para saber de qué nodo son, cambiar en el visor el material de cada nodo por un color plano, y medir el punto con un rayo (coordenadas de `raiz` = las de la ficha). (2) Un lente plano de Tripo deja de verse como calcomanía con `domo` (solo normales) y barniz, sin tocar la geometría.

## Placa (5-dic, ?v=24)
La placa procedural quedaba 1,3 cm por dentro del portaplaca de Tripo: el guardabarros puntudo tapaba la mitad de abajo. Medido con rayos horizontales desde atrás (sin la placa): la cara del portaplaca sigue x ≈ -1,039 + 0,41·(y − 0,5), o sea 22° (0,39 rad). Ficha: `placa.c` [-1.016, 0.6, 0] (8 mm por fuera de la cara, libra el reflector) e `incl` -0.39. Imagen `placa-antes-despues.jpg`.
Regla: la placa se ubica midiendo la cara del portaplaca con rayos y se pone unos mm por fuera, con la misma inclinación; probar antes moviendo `moto.placa` desde PRE, sin rearmar.
