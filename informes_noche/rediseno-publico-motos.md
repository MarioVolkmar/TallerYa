# Rediseño de las páginas públicas de motos (29-nov-2026)

Sin commit. Capturas en `rediseno-publico-motos/` (antes-*/despues-*, 1280 y 375 px).

## 1. Láminas pedagógicas (`/despiece/<moto>/esquema/<lamina>/`)
**Diagnóstico:** el sitio **ya cargaba el motor completo** (armado/desarme paso a paso, Números, Transparente, zoom, Cómo funciona, Si falla, Cuándo): es el mismo motor que `piloto-esquema/motor/`, más nuevo que `integrado-v3.html` (el demo del freno es del 15-nov). Lo que hacía que se viera «peor que el demo»:
- Al desarmar salía un **recuadro oscuro** (el fondo `gFondo` del dibujo quedaba del tamaño del armado). Arreglado: fondo en el lienzo, recuadro transparente.
- **Pie de prototipo** visible: «TallerYa · piloto de esquema CVT · 16-nov-2026 · solo local». `esquemas._limpiar` ya no publica pies de piloto (republicadas las 42).
- En el celular el dibujo empezaba a 485 px y Chispa lo tapaba. Ahora: título repetido del motor oculto, aviso de origen movido al pie en letra chica, h1 más chico, Chispa oculta en la lámina en el celular → el dibujo entra en la primera pantalla (382 px).
- «Más esquemas» agrupados por sistema (Motor, Transmisión, Frenos…), y en el despiece los grupos de «Aprende cómo funciona» son plegables (cerrados en el celular salvo el primero): ya no ocupan más de una pantalla.
- «Volver» lleva a «Esquemas de la <moto>» o a la página de la que vienes.

| Antes | Después (desarmando) |
|---|---|
| ![](rediseno-publico-motos/antes-lamina-1280.jpg) | ![](rediseno-publico-motos/despues-lamina-1280.jpg) |
| ![](rediseno-publico-motos/antes-lamina-375.jpg) | ![](rediseno-publico-motos/despues-lamina-375.jpg) |

**Para decidir:** si lo que no convence es el *diseño* del demo v3 (lista de fichas numeradas bajo el dibujo y ficha a la derecha) frente al del motor (grupos a la derecha), eso es un cambio del motor y va a la sesión de láminas.

## 2. Guía por kilometraje (`/motos/<moto>/kilometraje/`)
- **01 Cada cuánto** (abierta): un renglón por trabajo con su intervalo y la marca «Aproximado».
- **02 Por kilometraje** (plegada en el celular): línea de tiempo, un renglón por kilometraje con fichas cortas («Filtro de aire», «Bujía») y una línea «Muy seguido» para aceite, cadena, etc.
- **03 Fallas que conviene vigilar** (plegada). La entrada a los esquemas, los precios y las acciones siguen al final.
- 375 px: de 4.834 a ~2.100 px de contenido (sin el pie).

| Antes | Después |
|---|---|
| ![](rediseno-publico-motos/antes-km-375.jpg) | ![](rediseno-publico-motos/despues-km-375.jpg) |

## 3. Índice `/motos/`
Tarjeta de un renglón (56 px): silueta chica, nombre, «125 cc · Urbana» y solo un ícono si tiene 3D. 2 por fila en el celular (sin silueta) y 5 en escritorio (antes 4). Buscador y filtro iguales; en el celular el filtro es una fila deslizable.

| Antes | Después |
|---|---|
| ![](rediseno-publico-motos/antes-indice-1280.jpg) | ![](rediseno-publico-motos/despues-indice-1280.jpg) |
| ![](rediseno-publico-motos/antes-indice-375.jpg) | ![](rediseno-publico-motos/despues-indice-375.jpg) |

## 4. Despiece pieza por pieza
- **Navegación:** el chip de volver ya no va a «Todas las motos»: va a la página de la moto (o a la página del sitio de la que vienes, por el Referer). `menu.js`: si el destino de «volver» es la página anterior, hace `history.back()`, así el botón y Atrás hacen lo mismo. Probado con Chrome: moto → despiece → volver → moto; adelante/atrás correctos.
- Migas (JSON-LD): Motos › <moto> › Despiece.
- **Primera vista:** antes, una sección por sistema con 1 o 2 dibujos cada una (mucho vacío). Ahora un mosaico con todos los dibujos y fichas de filtro por sistema (sin JS se ven todos); cada dibujo dice su sistema.

| Antes | Después (filtro «Caja de cambios y clutch») |
|---|---|
| ![](rediseno-publico-motos/antes-despiece-1280.jpg) | ![](rediseno-publico-motos/despues-despiece-1280.jpg) |

## 5. «Hacer el diagnóstico» en la falla
Abre una ventana (hoja inferior en el celular) con: semáforo «¿Puedo seguir rodando?» (por la gravedad: Molestia / Cuidado / Peligro), la lámina de la pieza si existe, qué revisar y la causa usual, hasta 3 talleres que trabajan la marca (verificados primero) con «Ver los N talleres», y abajo **Describe la falla** (al diagnóstico, en «Describe la falla») y **Diagnóstico completo**. Sin JS, el botón sigue llevando al diagnóstico.

| Escritorio | Celular |
|---|---|
| ![](rediseno-publico-motos/despues-falla-1280.jpg) | ![](rediseno-publico-motos/despues-falla-375.jpg) |

## Verificación
- revisar-ux (script, 1280 y 375) en índice, guía, despiece AKT y NMAX, lámina y falla: **sin scroll horizontal ni hallazgos propios**; solo el ruido previo (enlaces del pie < 44 px, «¿Te varaste?» fuera de paleta, número del `{% pleg %}` a 4,3:1, que es del componente).
- Velocidad (servidor local, 2.ª carga): índice 14 ms / 65 KB; guía 48 ms / 43 KB; despiece 73 ms / 42 KB; lámina 57 ms / 36 KB; falla 60 ms / 39 KB. JS nuevo: `despiece-filtro.js` y `dx-falla.js` (<1 KB cada uno, `defer`). Medición completa abajo.
- Pruebas: `tests_motos_publico` + `tests_despiece_publico` + `tests_esquemas` 39 OK (2 nuevas: ventana de diagnóstico y volver por origen). Suite rápida: **1223 OK**.
- El panel del navegador no abre localhost: todo se revisó con Chrome sin ventana (Playwright) sobre el servidor del 8001.

## Archivos
`garaje/{esquemas,despiece_publico,motos_publico,guias_publico,tests_motos_publico}.py` · plantillas `motos_publico/{kilometraje,indice,falla,_dx_falla}.html`, `despiece_publico/{moto,esquema}.html` · `garaje/static/garaje/js/{esquema_sitio,despiece-filtro,dx-falla}.js` · `talleres/static/talleres/js/menu.js` · `secciones/garaje.css` (bloques al final) · `tw.css` recompilado · `garaje/static/garaje/esquemas/` republicado · preferencias 20-24 en `revisar-ux/preferencias-usuario.md` (+ respaldo) y memoria `preferencias-ux.md`.

## Velocidad (optimizar-velocidad, 29-nov tarde)
Servidor 8024 sin autorrecarga, Chrome sin ventana, celular de referencia (375 px, CPU ×4, 4G), carga fría, 8 corridas. **La máquina estaba muy cargada por otras sesiones**: el TTFB saltó de 0,24 a 1,8 s con el servidor respondiendo en 10 a 90 ms, y hubo corridas sin FCP o con FCP de 41 s (descartadas). Valores = mediana de las corridas válidas de la última ronda (3).

| Página | Servidor | HTML gzip | FCP | LCP | Meta / tope |
|---|---|---|---|---|---|
| Índice `/motos/` | 10 ms · 1 consulta | 10,6 KB | 2,6 s | 2,6 s | 1,8–2,5 / 3,0–4,0 |
| Guía por km | 71 ms · 3 | 8,8 KB | 3,0 s | 3,4 s | ″ |
| Despiece AKT | 73 ms · 2 | 9,4 KB | 3,8 s | 4,1 s (dibujo) | ″ |
| Lámina NMAX | 91 ms · 2 | 8,2 KB | 3,1 s | 4,0 s | ″ |
| Falla + ventana | 66 ms · 5 | 9,2 KB | 2,7 s | 2,8 s | ″ |

- **Sin «antes» medible:** las plantillas son nuevas (sin seguimiento en git) y se sobrescribieron, así que no hay versión anterior que servir. Lo comparable: todas están en el rango de la portada (2,8 s) y los tiempos de servidor están dentro de la meta (≤ 150 ms). La guía y el índice tienen menos nodos que antes (renglones en vez de tarjetas y bloques repetidos). La ventana de diagnóstico no pide nada a la red (es HTML que ya viene en la página) y suma una consulta (talleres de la marca).
- **Corregido:** el despiece cargaba de inmediato los dibujos de los dos primeros sistemas (3 SVG de 44 KB que el servidor genera). Ahora son solo los 2 primeros, y el primero con `fetchpriority="high"`: es el LCP de esa página.
- **Previo, no tocado (afecta a todo el sitio):** el CSS que bloquea el primer pintado pasa el tope (108 KB br: `tallerya.css` 52 KB y `secciones/garaje.css` 22 KB, de los que este cambio suma ~1,5 KB br). `controles.js` fuerza el primer layout al evaluarse (1 a 3,6 s bajo carga en la traza). La lámina carga `esquema.css` y `esquema-v3.css` dentro del body.
- Una medición con la máquina libre daría números más finos; con esta carga no se puede atribuir ninguna regresión a este cambio.

## Pendiente
- CSS común sobre el tope y `controles.js` (de todo el sitio): conviene una sesión de velocidad aparte.
- Decidir si se quiere el diseño de lista del demo v3 dentro del motor de láminas (sesión de láminas).

## 2.ª ronda del usuario (29-nov noche) — hecha, sin commit
Capturas `rediseno-publico-motos/antes2-*` y `despues2-*` (indice, moto, sistema, km, despiece; 1280 y 375) y `despues2-sistema-activo-*` (pieza elegida).

1. **`/motos/`**: cada marca es un desplegable cerrado (`seccion-pleg`) con «N motos». Al buscar o filtrar se abren solo las marcas con coincidencias y el número pasa a las que coinciden; al limpiar se cierran. 375 px: de 3.902 a 2.271 px.
2. **Página de la moto**: índice corto con chips (Fallas · Mantenimiento · Cómo funciona y despiece · Talleres) y 4 secciones `{% pleg %}` numeradas (solo las que tienen datos; números en `motos_publico.moto`). Fallas con su subtítulo de nivel (no se quita: dice de dónde sale la falla) y «Consejos» plegados. Mantenimiento en renglones `km-tabla` (plegada en el celular), botón «Guía por kilometraje» y precios. Sin la leyenda de arriba.
3. **Despiece**: tarjeta «Despiece · Piezas y referencias» junto a «Cómo funciona · Esquemas paso a paso», sin la leyenda repetida.
4. **Leyendas** más cortas en índice, moto, precios, «Cómo funciona», despiece (índice y moto), conjunto y guía.
5. **Conjunto** (`/despiece/<moto>/<sistema>/`): dibujo fijo y lista compacta lado a lado (en el celular el dibujo queda fijo arriba al 40 % del alto y la lista corre debajo). Números y líneas guía sobre el dibujo (salen de `x, y, ancla` de cada pieza; antes la leyenda decía «los números corresponden a la lista», pero el dibujo no tenía números). Una ficha abierta a la vez (qué hace, cada cuánto, si falla, dificultad, «Ver más»); la pieza elegida se resalta con su número en lava, su línea y un anillo que late. Tocar un número abre su ficha. Tornillería y empaques aparte, plegados. «Cómo funciona» destacado arriba si hay lámina. 1280: de 5.334 a 2.103 px.
6. **Propuesta aplicada**: A (guía por km) completa: «¿Cuántos km tiene?» con atajos 5.000 · 10.000 · 20.000 (se guarda en el navegador), tarjeta «Próximo mantenimiento» con «Después: …» y carril deslizable de kilometrajes; «Cada cuánto» (con precios) y «Fallas a vigilar» plegados. B (índice de esquemas): «Cómo funciona» sin nota, tarjetas por sistema (2 por fila en el celular) con «N esquemas», una abierta a la vez y ocupando la fila; sin «N piezas». C (lámina), parte segura: cabecera sin etiqueta ni «¿Varado?» (pasa al pie) y «Más esquemas» como las tarjetas de B. **Falta de C**: barra fija «◀ Paso 3 de 15 ▶», pestañas en chips, menú «Ver» y piezas en la hoja inferior: tocan la disposición del motor de láminas (`esquema.js`/`esquema-v3.*`, publicado desde `piloto-esquema/motor/`). Va a la sesión de láminas (`opus`/`medium`).

**revisar-ux** (script en Chrome sin ventana, 6 páginas × 1280 y 375): sin scroll horizontal ni tapados; solo el ruido previo (pie < 44 px, «¿Te varaste?», número del `pleg` a 4,3:1) y los números del dibujo del conjunto (24/20 px, a propósito: van apretados y el objetivo de toque es la lista de 44 px; anotado en `anexo-guia.md`). Componentes nuevos anotados en `anexo-guia.md` (+ respaldo).

**Velocidad** (8024 sin autorrecarga, celular 375/4G/CPU×4, fría; máquina cargada, corridas de 1,9 a 3,8 s para la misma página): sin «antes» propio (las plantillas no tienen git); comparado con la tabla anterior:

| Página | Servidor | HTML gzip (antes → ahora) | FCP fría | LCP fría |
|---|---|---|---|---|
| Índice | 31 ms · 1 | 10,6 → 10,6 KB | 2,5–3,5 s | 3,0–3,8 s |
| Moto | 145 ms · 3 | — → 8,9 KB | 1,9–3,8 s | 2,6–5,1 s |
| Guía km | 107 ms · 3 | 8,8 → 9,4 KB | 3,0 s | 3,0 s |
| Despiece | 97 ms · 2 | 9,4 → 10,5 KB | 3,7 s | 3,7 s |
| Conjunto | 157 ms · 1 | — → 13,3 KB | 2,5 s | 2,5 s (tibia 1,7 s, IMG) |

JS nuevo: `despiece-conjunto.js` (~2 KB) y `guia-km.js` (~1,5 KB), `defer`. CSS sumado a `secciones/garaje.css`: ~3 KB br. Nada que atribuir a este cambio con esta carga; la tarea larga de 0,7–2 s en frío es `controles.js` (previo, de todo el sitio).

**Pruebas**: 3 pruebas ajustadas a los textos nuevos (`tests_despiece_publico`, `tests_esquemas`); focalizadas 39 OK; suite rápida **1223 OK**.

**Archivos**: `garaje/{motos_publico,despiece_publico,guias_publico,tests_despiece_publico,tests_esquemas}.py` · plantillas `motos_publico/{indice,moto,kilometraje,_aprende,_costos}.html`, `despiece_publico/{moto,indice,sistema,esquema,_pieza}.html` (`_pieza` nueva) · JS `garaje/js/{motos-indice,despiece-conjunto,guia-km}.js` · `secciones/garaje.css` (bloques al final) · `revisar-ux/anexo-guia.md`. La caché del despiece público cambió de clave (`despiece_publico2:`): la primera visita a cada moto lo vuelve a armar.

## Lámina en el celular (29-nov noche, 3.ª tanda) — hecha, sin commit
Pedido del coordinador: terminar la parte C de la propuesta tocando el motor (ya no hay sesión de láminas en él).
- **Motor** (`informes_noche/piloto-esquema/motor/esquema.js` y `esquema.css`, republicado con `publicar_esquemas`, 42 láminas): a ≤ 700 px el dibujo queda **fijo arriba** (42 % del alto, antes ~236 px; ahora 311 a 360 px) y debajo una **barra de pasos fija**: «Desarmar todo», «Ver», ◀ ▶ y el texto «Paso N de M» en 2 líneas (tocarlo lo despliega). La lista corre por detrás, así la animación se ve mientras se lee. «Ver» abre Números, Transparente y el zoom (abajo quedaban tapados por el dibujo fijo). En escritorio no cambia nada: los botones vuelven a su sitio (`matchMedia`).
- Sitio: `--esq-tope: 65px` (cabecera fija) en `secciones/garaje.css`. Las tarjetas por sistema (índice y «Más esquemas») ya estaban de la tanda anterior.
- **medir_lamina** (`--final`), antes → después: `crypton-carter` 4,88 → **4,93**; `nmax-fig13` 4,88 → **4,93**. Sin bloqueantes; «Desarmar» a la vista en todos los anchos (en un intento intermedio se salió a 360 px con el texto encima: corregido poniendo los botones en la primera fila). `cvt.html` se colgó a 1024 por la carga de la máquina, antes del cambio; se midió `nmax-fig13` en su lugar.
- **revisar-ux** 375/1280: sin scroll horizontal; solo marca como «tapada» la lista que pasa por detrás del dibujo fijo (intencional). Capturas `despues3-lamina-375.jpg` (desarmando, paso 6 de 11), `despues3-lamina-ver-375.jpg`, `despues3-lamina-1280.jpg`.
- Suite rápida **1223 OK**.
- Pendiente opcional: las pestañas como chips bajo el dibujo (C3) no se hicieron: arriba ya miden 44 px y caben.

## (Histórico) Relevo de la 2.ª ronda — ya hecho, ver arriba
Esta sesión llegó a su tope de contexto. Ya está anotado en las preferencias (reglas 25-28 de `revisar-ux/preferencias-usuario.md`, con respaldo, y en la memoria `preferencias-ux.md`). Falta hacer los cambios, con capturas de antes y después y revisar-ux a 1280 y 375 px:
1. `/motos/`: cada marca como `<details>` cerrado con «N motos»; `motos-indice.js` abre las marcas con coincidencias al buscar o filtrar y las cierra al limpiar. Plantilla `motos_publico/indice.html` (fragmento en caché: cambiar la versión de `{% cache … "compactas2" %}`); CSS `.mi-*` en `secciones/garaje.css`.
2. `/motos/<moto>/` (`motos_publico/moto.html`, vista `motos_publico.moto`): secciones numeradas con `{% pleg %}`: Resumen, Fallas, Mantenimiento (enlace a la guía por km), Cómo funciona (`_aprende.html`), Despiece y Talleres. Índice corto arriba con anclas (el pleg abre por `#`).
3. Botón del despiece con texto corto («Despiece»), dentro de su sección.
4. Acortar leyendas: `dp-texto` de la moto, `_aprende.html`, intro del despiece, la guía y el índice.
5. Despiece de un conjunto: `/despiece/<moto>/<sistema>/` (plantilla `despiece_publico/sistema.html`, vista `despiece_publico.sistema`, JS `garaje/static/garaje/js/despiece.js`, compartido con el garaje: ojo). Dibujo y lista lado a lado, lista compacta, ficha una a la vez, lámina destacada si `esquemas` tiene una para ese sistema y resaltado o zoom de la pieza elegida. Es lo más grande: sesión `opus`/`medium` o `sonnet`/`high`.
- Capturas: el panel del navegador no abre localhost; usar Playwright con `channel="chrome"`. El script está en el scratchpad de esta sesión (`cap.py`) y se rehace en 30 líneas. Para medir, reiniciar el 8024 tras cambiar plantillas (guarda la caché de plantillas).

## Propuesta: nueva estructura de la pedagogía y de la guía por kilometraje (29-nov, sin aplicar)
Meta: escaneable en 5 s, una sola acción principal por pantalla, todo alcanzable con el pulgar a 375 px, lo largo plegado.

### A. Guía por kilometraje (`/motos/<moto>/kilometraje/`)
1. **Cabecera de una línea:** «Mantenimiento de la <moto>», sin párrafo de ayuda.
2. **«¿Cuántos km tiene?»**: un campo numérico grande con botones rápidos (5.000 · 10.000 · 20.000), sin enviar formulario (JS local; sin JS se ve la tabla). Recuerda el valor en `localStorage`.
3. **Tarjeta «Próximo mantenimiento»** (protagonista): «A los 12.000 km» y 2-4 fichas grandes de lo que toca, cada una con su enlace. Debajo, una línea tenue: «Después: 13.000 km · Líquido de frenos, suspensión».
4. **Línea de tiempo horizontal deslizable** (carrusel con `overflow-x`): puntos 3.000 … 36.000 km, el próximo resaltado. Al tocar un punto se cambia la tarjeta del paso 3. Reemplaza «Por kilometraje» a la vista.
5. **Plegables cerrados:** «Cada cuánto (tabla)», con los renglones actuales; «Muy seguido» (aceite, cadena), y «Fallas a vigilar».
6. Pie: «Agregar mi moto» (lava) y «Talleres <marca>» (secundario). Sin los precios a la vista: van dentro de «Cada cuánto».
- Sin el campo de km (primer uso), la tarjeta muestra el primer hito. Datos: ya salen de `guias_publico.tabla_km`; el JS solo elige el hito.

### B. Pedagogía: índice de esquemas de una moto (sección «Aprende cómo funciona» del despiece)
1. **Título corto** «Cómo funciona», sin nota debajo.
2. **4 a 6 tarjetas grandes por sistema** (Motor, Transmisión, Frenos, Suspensión y ruedas, Eléctrico), cada una con un ícono o la miniatura de su primera lámina y «N esquemas». Cuadrícula de 2 en el celular y de 4-6 en escritorio.
3. **Al tocar una tarjeta** se abre debajo (acordeón, uno a la vez) la lista de sus láminas como renglones de 48 px: nombre › (sin «N piezas»).
4. Los «Dibujos y piezas» del catálogo quedan después, como sección aparte con su filtro (ya hecho).

### C. Pedagogía: la lámina
1. **Pantalla completa en el celular:** el dibujo ocupa el ancho y ~60 % del alto; arriba solo «‹ Volver» y el título corto. Sin etiqueta ni «¿Varado?» en la cabecera (pasa al menú ⋯ o al pie).
2. **Modo «Paso a paso» como entrada principal:** un botón lava «Desarmar paso a paso» y una barra inferior fija con «◀ Paso 3 de 15 ▶» y el texto del paso en 2 líneas (plegable para leer más). Es el motor actual (`esquema.js`), solo cambia la disposición.
3. **Las pestañas** (Piezas · Cómo funciona · Si falla · Cuándo) pasan a una barra de chips deslizable bajo el dibujo; «Números», «Transparente» y el zoom van a un menú «Ver» (un botón).
4. **La lista de piezas y la ficha** van en la hoja inferior que ya existe (`esq-hoja2`), una pieza a la vez. En escritorio quedan a la derecha.
5. «Más esquemas» al final, como tarjetas por sistema (igual que B).
- Riesgo: el motor lo genera `informes_noche/piloto-esquema/motor/` y se publica con `publicar_esquemas`. Los cambios de disposición van en CSS o JS del sitio (`esquema_sitio.js`, `.dp-esq`) para no tocar el motor; si hace falta tocarlo, coordinar con la sesión de láminas.

### Orden sugerido para la sesión nueva
A (guía, `sonnet`/`medium`, ~1 h) → B (índice de esquemas, `sonnet`/`medium`) → C (lámina, `opus`/`medium`: toca la disposición del motor) → 2.ª ronda pendiente (relevo de arriba). Cada paso con capturas de antes y después y revisar-ux a 1280 y 375 px; registrar en `preferencias-usuario.md` lo que el usuario corrija.
