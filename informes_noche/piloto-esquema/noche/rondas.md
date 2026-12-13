# Rondas de la skill `hacer-lamina` (encargo nocturno)

## Ronda 5 (después de la lámina 1: freno Crypton FI 115, fig. 25)

Sin commit. `M` = `informes_noche/piloto-esquema/motor`.

### 1. Extractor Yamaha Colombia (bilingüe)
- `M/catalogo/extraer_catalogo.py` detecta la cabecera «DESCRIPCION / DESCRIPTION». En cada fila, el renglón de arriba va a `descripcion` (español) y el de abajo a `descripcion_en` (inglés). Antes juntaba los dos: «PLACA ACCESORIA PLATE, FITTING».
- Se agregó `--moto`. Antes el campo `moto` del archivo decía «nmax-bbe4» aunque el catálogo fuera de otra moto.
- `M/catalogo/crypton-bf24.json` se regeneró: 39 figuras, 630 filas, ninguna descripción vacía. El arreglo a mano de la fig. 25 (el inglés en `descripcion` y el español en `es`) queda reemplazado por los campos estándar, los mismos de Honda y Boxer, que ya leen `esqueleto_v2.py`, `plantillas_ficha.py` y `claves_es.py`.
- El validador compara el nombre de la ficha contra el español y contra el inglés, y mira los lados (RIGHT/LEFT) y los nombres de catálogo en la prosa sobre `descripcion_en`. `crypton-freno` sigue con 0 errores.
- La NMAX salió idéntica byte a byte (`regresion.py`). El Crypton bilingüe entró a la regresión del extractor, con su referencia guardada.

### 2. Receta 3b: `M/remapear_hermana.py` (nuevo)
- Uso: `remapear_hermana.py <lamina> --desde <hermana> --mapa '{…}' --arte --escribir`.
- Cambia los números una sola vez y todos a la vez, así que 3→1 y 1→3 no se pisan. Abarca:
  - piezas, incluidas las de sufijo («5a»→«3a»);
  - pasos, fichas (claves, `conecta` y `efectos`) y enlaces `[[n|…]]`;
  - **ids de las cadenas**;
  - `sujeta`, `ocultas`, `carcasas`, `ordenChips`, `nombres`, `kits`, `refsFigura`, `contexto` y `v2` (grupos, `torn`, `con3d` y `toqueExtra`).
- **Idempotente:** anota `hermana` y `remapeo` en el JSON. Si se corre otra vez con el mismo mapa, no hace nada. Con otro mapa se niega y explica por qué. Se niega también si un número viejo sin mapa choca con uno nuevo.
- `--arte` copia el arte de la hermana y lista sus funciones y rótulos de texto con su línea. También avisa de las funciones que ninguna pieza usa. Así no hace falta leer el arte ni los textos de la hermana.
- **Control nuevo en `--rapido`** (`mas_controles.revisar_rastros`, cuando hay `hermana` y `remapeo`): error si un enlace o un eslabón de «Si falla» copiado de la hermana no tiene el número remapeado, sea porque quedó el viejo o porque se remapeó dos veces. Las cadenas con refs que no existen ya daban error en el validador (`validar_esquema.py`).
- **Prueba** con la fig. 22 remapeada:
  - remapeada bien: 0 errores;
  - remapeada dos veces: 10 errores;
  - cadenas de la hermana sin remapear: 7 errores.

### 3. Validador
- **Falsos positivos quitados** (probados sobre `crypton-freno`):
  - la marca propia: «Yamaha» en una lámina Yamaha, detectada por el catálogo y su PDF;
  - «sin ABS» o «no tiene ABS» ya no cuentan como mención de ABS;
  - «junta» como verbo («la grasa junta polvo»): solo cuenta como sinónimo de empaque si va con artículo («una junta nueva» sí avisa).
- **Rastros en `cabeza.cinta` y en los rótulos del arte:**
  - con `hermana` en el JSON, nombrar la figura de la hermana es error. La cinta «TallerYa · lámina 22» ahora se atrapa;
  - una «fig./lámina N» igual a la de una hermana de otro catálogo da aviso («verifícala»). Esto cubre «(lámina 18/26)» copiado al arte.
- Se agregó «Crypton/BF24» a las marcas.

### 4. Tokens de creación (~175 mil)
**Medición en la transcripción de la lámina 1:**
- La sesión además escribió fichas de NMAX: unos 15 mil caracteres de otra tarea.
- De la lámina en sí:
  - unos 95 mil caracteres en resultados de herramientas y 4 imágenes;
  - unos 72 mil caracteres que escribió el modelo, de ellos 23 mil en el script de armado.
- **Lo más grande que dependía de la skill:**
  - **Manual de taller: unos 12 mil caracteres.** Volcaba el texto entero de 24 páginas (88-112) para buscar el procedimiento. Ahora `M/buscar_manual.py`:
    - `--indice` da las secciones con su página del PDF y la impresa en ~1,8 mil caracteres;
    - las palabras salen en una línea por hallazgo, con tope de 12 (≈ 1,2 mil).
    - SKILL.md manda usarlo y prohíbe `get_text()` de páginas enteras.
  - **Pasos, «Cómo funciona» y fichas de la hermana: unos 9 mil caracteres. Arte de la hermana por rangos: unos 13 mil.** Ahora `remapear_hermana.py --arte` copia todo y lista solo funciones y rótulos (~1,5 mil caracteres).
  - **Páginas del manual en el informe de la revisora:** dice «págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1])» con la página impresa real. Antes decía «impresa ?» en el manual de taller y la revisora corría el índice en uno. Al final trae la línea de `buscar_manual.py` para buscar más.
- **Lo que no se puede recortar desde la skill:**
  - el script de armado, que es el trabajo en sí;
  - las 4 imágenes;
  - la carga de la skill (unos 26 mil caracteres más los anexos que se leen).
- Ahorro estimado en una lámina con hermana de otra numeración: 25-30 mil caracteres (~8-10 mil tokens) de resultados. Como cada resultado se vuelve a pagar en los turnos siguientes, el ahorro de contexto es mayor.

### Archivos
- **Nuevos:** `M/remapear_hermana.py` y `M/buscar_manual.py`.
- **Cambiados:**
  - `M/catalogo/extraer_catalogo.py` y `M/catalogo/crypton-bf24.json` (regenerado);
  - `M/mas_controles.py`;
  - `M/informe_revision.py`, que toma `MANUALES` de `buscar_manual.py` (una sola lista, ya con el Crypton);
  - `M/regresion.py` (Crypton en el extractor) y `M/regresion/ref/ext-crypton.json`;
  - SKILL.md: paso 1 (`--moto` y bilingüe), «leer poco» (manuales con `buscar_manual.py`), receta 3b con `remapear_hermana.py` y `"hermana"` también con la misma numeración, y la lista del motor. Quedó en 26.268 caracteres (antes 26.310);
  - `anexo-autocontrol.md`: controles de rastros y Crypton en la regresión.

### Verificación
- `regresion.py`:
  - validador en las 16 láminas: 0 errores;
  - extractor y esqueleto idénticos;
  - `crypton-freno` en el navegador sin bloqueantes.
- El motor de dibujo (JS/CSS) no se tocó, así que las firmas no cambian.
- Pruebas puntuales de los falsos positivos, del remapeo (idempotencia, rechazo con otro mapa y control de enlaces y cadenas) y de `--arte`.

## Ronda 6 (después de la lámina 2: rueda trasera y transmisión AKT NKD 125, fig. F-8, sin hermana)

Sin commit. `M` = `informes_noche/piloto-esquema/motor`.

### 1. Validador (`M/mas_controles.py`)
- **`v2.grupos[].torn`:** es error si no es una lista de objetos `{nombre, corto, ids:[…], cant}`. Ahora pide también `corto`. Un `torn` malo no corta el grupo: se sigue revisando con la tornillería que sí tiene formato.
- **Cada grupo en su propio `try`:** si un grupo falla, sale como error con el nombre del grupo y siguen los demás. Prueba con `torn:["1","2"]` en un grupo y un id inexistente en otro: salen los 3 errores (el formato, el id y la pieza sin grupo). Antes no salía ninguno.
- **Cada control de `revisar()` en su propio `try`:** una excepción sale como «`control` no terminó (…)» y los demás controles corren igual. Prueba con `cuando: 5`: 12 errores reportados y ningún corte.
- **Pasos desde 250 caracteres:** el aviso de pasos largos salta desde 250 (antes 300) y ahora incluye «Cómo funciona».

### 2. `M/esqueleto_v2.py` y `M/catalogo/claves_es.py`
- **Kits repetidos:** «20A» junto a «20», los dos kit o juego, es el mismo repuesto en otra versión. El repetido no lleva ficha, dibujo ni grupo: va en `kits` (`{"20A":["20"]}`) y en el `cat` de la 20 («también en el kit ref. 20A (…, código)»). El validador ya acepta ese formato.
  - «Kit Tornillos Sprocket» queda como tornillería del grupo.
  - Un kit de arrastre se marca como `cadena`, con una línea que dice cómo partirlo (cadena + piñón y corona, en un solo grupo).
- **«Jgo Caucho Campana»:** pasa a ser amortiguador de la campana (`DAMPER, HUB`), no un caucho de montaje ni tornillería. Tiene una plantilla de ficha propia, `caucho-campana`: el tirón de la cadena, el juego al acelerar, cuándo mirarlo.
- **Figuras de rueda** (título con RUEDA o WHEEL): se agrupan por eje, freno, arrastre y rueda. Las piezas sin lugar propio (buje, balinera, retén, arandela) van con la de antes, salvo que digan «rueda».
  - La F-8 da 4 grupos (antes 10): eje 1, 2, 23 + tuerca 24 · freno 3-9 · rueda 10-14, 25, 26 · arrastre 15-20, 22 + kit de tornillos 21.
  - Coincide con lo que dejó la creadora, salvo el buje 22, que ella movió al eje.
- **Aviso de CBS o ABS:** si el modelo del catálogo los trae («AKT NKD 125 CBS»), el esqueleto avisa que es parte del nombre de la moto y que no se nombre como sistema de la figura.
- **Nombres de llantas:** quedan limpios («Neumatico», «Llanta»; antes «Llanta 3.-»).
- La F-8 entró a la regresión del esqueleto (`esq-akt-rueda`). Las otras referencias siguen idénticas byte a byte.

### 3. Paso 9: el resumen de la revisora nunca queda viejo
- `informe_revision.py` escribe la huella del JSON en la primera línea de `revision/<lamina>.md`.
- `autocontrol.py` rehace el resumen:
  - siempre con `--final`;
  - con cualquier corrida (también `--rapido`) si el JSON cambió desde el anterior.
  - Lo dice en una línea: «INFORME: … rehecho».
- Si el validador tiene errores, `--informe` avisa que no se lance todavía la revisora.
- Ya no depende de la memoria de la sesión: después de la última corrección, cualquier `autocontrol` lo deja al día.

### 4. `M/aplicar_hallazgos.py`
- Un reemplazo que deja un paso (`pasos.N.t` o `funciona.pasos.N.t`) en más de 250 caracteres visibles no se aplica. Va «a mano», con el largo que tendría.
- Si el texto ya pasaba de 250, se aplica siempre que no lo alargue.
- Probado con `--probar`: uno largo rechazado (347) y uno corto aplicado.

### 5. Biblioteca (`M/piezas-comunes.js`): rueda y transmisión final
- **Formas nuevas, de frente, con 2D y 3D** (la cadena solo 2D):
  - `rin`: radios cruzados, o `tipo:"aleacion"` con brazos;
  - `llanta`: con tacos;
  - `pinon`: dientes, huecos de aligerado y pernos; sirve para piñón y corona;
  - `cadena`: un tramo por puntos, o la vuelta a dos piñones con `c1, r1, c2, r2`, que calcula las tangentes;
  - `eje`: cabeza hexagonal; el vástago solo se ve desarmado;
  - `tensor`: placa con ranura, marcas, perno y tuerca.
- Están registradas en el validador (`COMUNES`) y en el esqueleto (reconoce rin, llanta, piñón o corona, cadena o kit de arrastre, eje y tensor, con medidas por omisión). Las medidas están en `anexo-formato.md`.
- **Cobertura en la F-8:** de 11 a **16 de 26 piezas (62 %)** salen de la biblioteca desde el esqueleto. Quedan propias: portabandas, leva, eje abrebandas, indicador, bandas, campana, radios sueltos, cauchos, porta sprocket y neumático.
- **Verificación:**
  - una página de prueba con las seis formas juntas, revisada con una captura y borrada;
  - `regresion.py` del motor: firmas iguales en la CVT, la culata y la transmisión de AKT, y navegador sin bloqueantes;
  - `regresion.py --todas`: 14 de 14 láminas sin bloqueantes (107 s).
- La firma de la culata oscilaba 1 px de redondeo entre corridas. Ahora `regresion.py` tolera ±1 px y lo informa aparte.
- **Meta de 10 min (no se cambió):**
  - En la lámina 2, dibujo + contenido tomó 7 min contra 4, con 15 piezas de arte propio.
  - Con 62 % de biblioteca quedan unas 10 piezas propias.
  - Estimo que dibujo + contenido baja a 5,5-6 min y una lámina sin hermana queda en unos **11-12 min con revisión**, todavía sobre la meta.
  - Lo que falta para llegar a 10 son las fichas desde cero (26 en la F-8). La palanca siguiente serían plantillas por sistema (rueda, freno de tambor), no solo por tipo de pieza.

### Archivos
- **Cambiados:**
  - `M/mas_controles.py`, `M/esqueleto_v2.py`, `M/catalogo/claves_es.py` y `M/plantillas_ficha.py` (`caucho-campana`);
  - `M/informe_revision.py` y `M/autocontrol.py`;
  - `M/aplicar_hallazgos.py`;
  - `M/piezas-comunes.js`;
  - `M/regresion.py` (F-8 en el esqueleto y tolerancia de ±1 px) y `M/regresion/ref/` (referencias nuevas).
- **Skill:**
  - SKILL.md: grupos de rueda, kits y CBS en el paso 2, biblioteca de ruedas en el plan, resumen automático en el paso 9 y aviso de 250. Quedó en 26.243 caracteres (antes 26.268).
  - `anexo-formato.md`: tabla de las seis formas.

## Ronda 7 (después de la lámina 3: horquilla y dirección NMAX, fig. 18, hermana `cb125f-horquilla`)

Sin commit. `M` = `informes_noche/piloto-esquema/motor`.

### 1. `M/remapear_hermana.py`
- **Mapa con identidad:** `"8":"8"` ya no da «queda sin mapa y choca». Un número del mapa no cuenta como «sin mapa» aunque vaya a sí mismo.
- **`--espejo X --mapa-lado '{…}'`, para el lado repetido.** Duplica, reflejado en x = X:
  - las piezas: anclas, `et`, las de biblioteca con `p.x` y sus puntos, y las de arte propio con `tr`, una transformación que el motor ahora acepta;
  - las fichas, los nombres, los enlaces, los movimientos de los pasos, `sujeta`, `ocultas`, chips y carcasas;
  - los grupos: si todo el grupo es de un lado, crea un grupo gemelo `<id>-2`; si está mezclado, las copias entran al mismo grupo.
  - En la copia se cambia «izquierda» por «derecha» (si no hay lado, el nombre lleva «(otro lado)»).
- **«Heredado sin respaldo»:** al terminar, contra el catálogo nuevo (`--catalogo`/`--figura`, o los del `.esqueleto.json`), lista:
  - las fichas cuyo nombre empieza por una pieza que su descripción no dice («O-ring» donde dice GASKET, «Asiento» donde dice CYLINDER COMP.);
  - el equipo que la figura nueva no trae («tija de arriba», ABS, CBS, carburador, cadena o correa, tambor…).
  - Probado con la horquilla Honda contra la fig. 18: salen el asiento, la arandela→GASKET y el o-ring→GASKET, los mismos graves de la revisora.

### 2. Falso positivo de «¿remapeado dos veces?» (`M/mas_controles.py`)
- Ya no se comparan enlaces ni cadenas de fichas nuevas ni de piezas sin equivalente en el mapa (el lado espejado, los «seguro» o «tapón» propios). Solo se comparan los que vienen de una pieza mapeada y van a otra mapeada.
- `nmax-horquilla`: 0 errores (antes más de 10). Las pruebas de remapeo doble y de cadenas sin remapear siguen atrapándolos: 10 y 7 errores.

### 3. Rastros de la hermana también en `visor` y `pie`
- Ahora se revisan `visor.titulo`, `visor.sub` y `pie`. Además «Fig.» con mayúscula ya cuenta como referencia a figura; antes solo «fig.».
- Probado: «Fig. F-8 · 19 números» da error (es la figura de la hermana) y «horquilla CB 125F» da el rastro de otra moto.

### 4. Plano sin grilla: lo genera `M/esqueleto_v2.py`
- Imprime «plano: <ruta>»: la grilla de `despiece_local/grillas/` si existe. Si no, genera con pymupdf la página del plano (entre la página de la tabla y la anterior, la de menos palabras), a 900 px.
- La imagen va a la **carpeta temporal del sistema** (`%TEMP%/tallerya-grillas/`), fuera del repo. Escribir en `despiece_local/` me lo bloqueó el permiso de la sesión: es la carpeta de fuentes, y ahí no escribí nada.
- Probado con la fig. 25 del Crypton: sale el plano completo con la tabla. Y con la F-8 de AKT. El PDF solo se lee.
- SKILL.md («Para ver la lámina») ahora dice que se mire la imagen de «plano:».

### 5. `anexo-desarme.md`: reglas por tipo de moto
- Sección nueva antes de los sistemas, con cuatro tipos:
  - scooter: el gato central levanta solo la trasera; la delantera, con calzo o elevador; carenajes;
  - cub o semiautomática: cubrecadena cerrado;
  - calle sin gato central;
  - con CBS o ABS: el orden de ajuste y purga.
- Control nuevo `revisar_gato` (aviso): un paso que pone la rueda delantera en el aire con el gato central, sin calzo ni elevador.
  - **Ya avisa en 4 láminas hechas**, que heredan el mismo paso 0 de la fig. 22: `nmax-fig22`, `crypton-freno`, `cb125f-freno` y `cb125f-horquilla`. **Quedan para corregir:** es contenido y no lo toqué.

### 6. `M/aplicar_hallazgos.py`: varios hallazgos sobre el mismo campo
- Se ubican todos en el texto original y se aplican juntos, de atrás hacia adelante («en cadena: N hallazgos sobre …»).
- Si dos se enciman, el segundo va a mano y el aviso dice con cuál. Si juntos pasan los 250 caracteres, van a mano diciendo el largo.
- Probado: dos que no se enciman se aplican, y el que se encima va a mano con el motivo.

### 7. Motor: «Desarmar» a la vista al entrar a un grupo (`M/esquema.js`)
- Al entrar y al salir de un grupo, el motor vuelve a calcular el alto del dibujo, porque la fila de controles cambia («‹ Vista general»).
- Con la medición completa de `nmax-horquilla`, «Desarmar» queda a la vista en los 6 anchos (antes «no» a 1024 y 1280).
- A 1280×800 queda con poco margen: termina en 796 de 800.

### 8. Motor: toque mínimo sin `toqueExtra`
- **Diagnóstico** en el navegador, a 360: las piezas 6, 10 y 26 sí tenían círculo de toque, pero los tapaban vecinas pintadas después (pz-4, pz-5, pz-17, pz-20), que en el desarme quedan a menos de 24 px.
- **Dos cambios:**
  - dentro del grupo, las piezas con círculo se pintan encima de las demás, de mayor a menor (la más chica arriba), y al salir vuelven a su orden, así que la vista general no cambia;
  - los círculos que se enciman, los puestos a mano y los automáticos, se separan entre sí sin que su centro salga de la caja de la pieza.
- **Medición de `nmax-horquilla`:** piezas con 24 px o más a 360, de 37 a **39 de 40**; queda la 50, con 23 px. Criterio 6 en 4,5 y **medible de 4,57 a 4,73**, sin bloqueantes.
- Cuando dos piezas quedan demasiado juntas en el desarme, el motor solo puede repartir el espacio: hace falta separarlas más en los pasos de la lámina.

### Verificación
- `regresion.py` del motor: firmas iguales en la CVT, la culata y la horquilla NMAX (referencia nueva para esta última, que no tenía).
- `regresion.py --todas`: 15 de 15 láminas sin bloqueantes (114 s).
- Validador: 18 láminas con 0 errores. Extractor y esqueleto idénticos byte a byte.

### Archivos
- **Cambiados:**
  - `M/remapear_hermana.py`, `M/mas_controles.py`, `M/esqueleto_v2.py` y `M/aplicar_hallazgos.py`;
  - `M/esquema.js`: soporte de `tr`, subir las piezas chicas dentro del grupo, separar los círculos encimados y recalcular el alto al entrar y salir del grupo;
  - `M/regresion/ref/` (firmas).
- **Skill:**
  - SKILL.md: plano desde el esqueleto, identidad, `--espejo` y lo heredado en la receta 3b, y desarme por tipo de moto. Quedó en 26.232 caracteres (antes 26.243).
  - `anexo-desarme.md`: la sección nueva por tipo de moto.

## Ronda 8 (después de la lámina 4: carburador Boxer CT100, fig. 16, compleja y sin hermana)

Sin commit. `M` = `informes_noche/piloto-esquema/motor`. No toqué el motor de dibujo (esquema.js y la biblioteca).

### 1. Extractor (`M/catalogo/extraer_catalogo.py`, `figura_generica`)
- **El título acepta un paréntesis de letras:** «FIGURA Nº 16 : CARBURADOR (TEC-S1D)».
- **«16A» y «16B» son otras figuras:** pedir la 16 ya no toma las páginas 44-46.
- Probado:
  - `--figura 16` da la página 43 sola, con 21 piezas en la columna TEC;
  - las referencias de Boxer y AKT siguen idénticas byte a byte.

### 2. Plano: la página de la tabla (`M/esqueleto_v2.py`)
- **Comprobado en los cinco formatos:** Yamaha NMAX, Yamaha Colombia, Auteco/Bajaj, AKT y Honda. En todos, el plano va en la **misma página que la tabla**; la regla «la página de antes» estaba mal.
- Ahora «plano:» usa siempre esa página.
  - Revisado a ojo: el Crypton fig. 25 y la Honda F-10 salen con su plano.
  - La AKT F-8 tenía antes la página de la F-7.
- **Borré los planos generados con la regla vieja** en `%TEMP%/tallerya-grillas` (AKT, Boxer y Honda); se vuelven a generar solos.

### 3. Un número en dos grupos (`M/mas_controles.py`, `revisar_n_dos_grupos`)
- **Error** si el mismo `n` está en dos grupos del mismo lado: tocarlo cambia de grupo y rompe el toque a 1024/1280. Lo da `--rapido`, y por lo tanto también `--previa`, antes de medir.
- **Aviso, no error,** si el catálogo trae esa pieza con cantidad ≥ 2 (las dos barras de la horquilla Honda).
- Probado: forzando la 16 en dos grupos sale el error; la horquilla Honda queda en aviso y el carburador, limpio.

### 4. Piezas internas que se ven armadas (`M/chequeo_rapido.py`, en `--previa`)
- No lo puse en el motor. Las «ocultas» de la CVT de referencia se ven bien sin la clase porque otras piezas las tapan, así que ocultarlas a la fuerza habría cambiado láminas ya aprobadas.
- **Lo mide la previa**, en el armado a 1280: el área visible de cada pieza de `ocultas` que no esté escondida.
  - **Desde 600 px² bloquea:** «pon class="esq-oculto-arm" en el <g> de su arte».
  - **Menos de 600 px²:** aviso de que asoma.
- Probado con una copia del carburador sin la clase: bloquea por el 12 (2.259 px²) y el 21 (810). La lámina real sale limpia.
- **En las láminas hechas** solo salen avisos: `crypton-freno` 11 (135), `nmax-fig24` 10 (135) y `nmax-fig11` 18 (477).

### 5. Mensaje de `encuadreArmado` (`M/validar_esquema.py`)
- Ahora dice el formato `[x, y, ancho, alto]` con ancho:alto = 900:700.
- Si parece `[x0, y0, x1, y1]` (la resta sí da 9:7), da la conversión: «como [x, y, ancho, alto] sería [100, 50, 450, 350]».

### 6. Revisora: solo ids que existen
- `guia-revision-rapida.md`: un hallazgo de dibujo o de grupos nombra solo ids que existen; hay que mirar la lista antes de sugerir uno («1-taza» cuando ya estaba `1t`).
- El resumen (`informe_revision.py`) lista los grupos como «nombre (id)», con la tornillería y sus ids. Ejemplo: «Cuerpo del carburador (1), Cuerpo del carburador (1t)».

### 7. Láminas complejas sin hermana
- **«Cómo funciona» por sistema:** `anexo-funciona.md` (nuevo) tiene 8 sistemas: carburador, inyección, freno de disco, freno de tambor, clutch, suspensión, transmisión final y culata. Para cada uno:
  - el corte o la transparencia que conviene;
  - el indicador;
  - 5-6 pasos con lo que cambia a la vista y estados sugeridos.
  - La creadora lee solo la sección de su sistema. SKILL.md lo enlaza en el paso 4.
- **Fichas por sistema** (`M/plantillas_ficha.py`): 17 plantillas que mandan sobre las de tipo cuando la descripción nombra la pieza, en inglés o en español.
  - Carburador: chiclé de alta y de baja, aguja de la cortina, cortina, flota, aguja de corte, cuba, tornillo de mezcla, tornillo de ralentí, ahogador y aislador.
  - Freno de tambor: bandas y leva.
  - Rueda y transmisión: cadena, piñón o corona, rin y llanta.
  - Las de gasolina llevan el aviso de motor frío y sin chispas.
  - En el carburador Boxer acierta en 6 de 19 fichas (aislador, cortina, aguja de la cortina, boquerel de baja, aguja de corte, flota). El catálogo Bajaj dice «Difusor» o «Tornillo Carburador» para el chiclé y los tornillos de ajuste; esos no los adivino.
- **Estimación (la meta de 10 min no se cambió):** en la lámina 4 se perdieron unos 4 min en 2 mediciones por el número en dos grupos, una imagen por el plano equivocado y el tiempo de inventar la animación y 19 fichas.
  - Con el error del número antes de medir, el plano correcto, el esqueleto de «Cómo funciona» y las fichas del sistema, estimo que una lámina compleja sin hermana baja de 23 a **unos 15-17 min**.
  - Sigue lejos de 10. El resto es dibujar 15 funciones de arte propias.
  - La palanca siguiente sería una biblioteca de carburación (cuerpo, cortina, aguja, chiclé, flota) en `piezas-comunes.js`, que es el motor y por eso no la toqué en esta ronda.

### Verificación
- `regresion.py --todas`: 19 de 19 láminas sin bloqueantes (122 s). Los avisos nuevos son los de piezas que asoman.
- El validador da 0 errores en las 19 láminas. Extractor y esqueleto idénticos.
- Firmas guardadas para la lámina nueva del carburador.

### Archivos
- **Cambiados:**
  - `M/catalogo/extraer_catalogo.py` y `M/esqueleto_v2.py`;
  - `M/mas_controles.py` y `M/validar_esquema.py`;
  - `M/chequeo_rapido.py`, `M/informe_revision.py` y `M/plantillas_ficha.py`;
  - `guia-revision-rapida.md`;
  - `M/regresion/ref/`.
- **Skill:**
  - `anexo-funciona.md` (nuevo);
  - SKILL.md: enlace al anexo y plantillas por sistema. Quedó en 26.211 caracteres (antes 26.232).
- **Nota:** el árbol de trabajo usa CRLF (`core.autocrlf=true`). Los tamaños de SKILL.md están medidos con LF, como en las rondas anteriores.

## Ronda 9 (después de la lámina 5: suspensión trasera CB 125F, fig. F-22-1, sin hermana)

Sin commit. `M` = `informes_noche/piloto-esquema/motor`.

### 1. Extractor Honda (`M/catalogo/extraer_catalogo.py`)
- **Tres arreglos:**
  - acepta códigos sin sufijo («92812-20000», «94101-08000») y sufijos de 5 letras («52200-KPN-A00ZA»), con `COD_HONDA` = `\d{5}-[A-Z0-9]{3,5}(-[A-Z0-9]{2,5})?`;
  - lee la descripción que sigue en la misma línea del código (ref. 7, la tijera);
  - quita el color de la segunda línea («*NH303M* MAT AXIS GRAY METALLIC»).
- **F-22-1:** de 9 a **14 de 14 refs**, iguales a las que la creadora puso a mano.
- **F10, E-1-2, E6, E6-1 y F8:** idénticas a la salida anterior; solo cambia el campo `moto`, que sale del nombre del archivo.
- La F-22-1 entró a la regresión del extractor (`ext-honda-f22`).

### 2. `M/buscar_manual.py` sin lista fija
- **Carpeta de la moto:** `carpeta(catalogo)` busca en `manual_despiece/` la carpeta que tiene el PDF fuente del catálogo, o un catálogo con el código de la versión en el nombre. `MANUALES` ya no existe, y `informe_revision.py` usa la misma función.
- **Tipo de manual:** `tipo(pdf)` dice «servicio» (taller) o «propietario», por el nombre o, si no, por las 3 primeras páginas.
  - `manual-cb125f.pdf` sale como propietario.
  - Con el índice de un manual del propietario avisa «sin torques de chasis ni motor».
  - El resumen de la revisora también dice el tipo de cada manual.
- Probado en las 5 motos de la noche: todas encuentran su carpeta. Solo el Crypton tiene manual de servicio.

### 3. `anexo-funciona.md`: los sistemas que faltaban
- **Suspensión trasera (tijera y amortiguadores):** la tijera gira sobre el pivote, el amortiguador se acorta, la cadena se tensa, el rebote y los bujes gastados.
- **También, en corto:** dirección, arranque eléctrico, encendido (CDI o ECU, bobina y bujía), escape, y tanque y bomba de combustible.
- «Suspensión» quedó como «Suspensión delantera (horquilla)». Ahora son 14 sistemas.

### 4. `--previa`: roce de las marcas de grupo (`M/chequeo_rapido.py`)
- Mide lo mismo que la medición final, en cada lado y en cada ancho (360, 390 y 1280):
  - el centro de la píldora que no recibe su toque;
  - la vecina a ±9 px;
  - las píldoras encimadas.
- Bloquea con «sepáralas (v2.grupos[].marca)».
- Probado:
  - con las 4 marcas en el mismo punto, bloquea a 360;
  - con marcas solo cercanas, el motor ya las separa y no bloquea;
  - las 20 láminas hechas salen sin roces.

### 5. Motor: «Seguir con» solo después de elegir algo (`M/esquema.js`)
- «Seguir con: …» venía de la última pieza guardada en una visita anterior, y salía apenas cargaba la página. Ahora solo aparece si en esta visita ya se eligió una pieza o se entró a un grupo.
- Probado en el navegador, con una pieza guardada de antes: al cargar no sale; después de elegir una pieza y volver, sí («Seguir con: Guardacadena»).

### Verificación
- `regresion.py --todas`: 17 de 17 láminas en el navegador sin bloqueantes (360 s).
- Validador: 20 láminas con 0 errores.
- Firmas iguales en la CVT, la culata y la suspensión trasera (referencia nueva para esta última; 1 capa con ±1 px de redondeo).
- Extractor y esqueleto idénticos, con la F-22-1 agregada.

### Archivos
- **Cambiados:**
  - `M/catalogo/extraer_catalogo.py`, `M/buscar_manual.py` e `M/informe_revision.py`;
  - `M/chequeo_rapido.py` y `M/esquema.js`;
  - `M/regresion.py` y `M/regresion/ref/`.
- **Skill:** `anexo-funciona.md`. SKILL.md no cambió en esta ronda: sigue en 26.211 caracteres.

---

## Resumen de la noche: 5 láminas

| # | lámina | hermana | tiempo con revisión | mediciones | tokens creación / revisora | medible | revisora (mec. / UX, antes de corregir) | graves |
|---|---|---|---|---|---|---|---|---|
| 1 | Crypton FI 115 · freno delantero (fig. 25) | `nmax-fig22` (otra numeración) | 13 min | 1 | ~175 k / 104 k | 4,80 | 3,9 / 3,6 | 3 (de 7) |
| 2 | AKT NKD 125 · rueda trasera y transmisión (F-8) | no | 14 min | 2 | ~98 k / 91 k | 4,88 | 4,0 / 4,0 | 4 (de 13) |
| 3 | NMAX · horquilla y dirección (fig. 18) | `cb125f-horquilla` (otra marca) | 13 min de fases (16 de reloj) | 1 | ~98 k / 108 k | 4,57 → 4,73* | 3,5 / 3,9 | 9 (de 15) |
| 4 | Boxer CT100 · carburador (fig. 16) | no (compleja) | 23 min | 4 | ~128 k / 91 k | 4,82 | 4,0 / 4,3 | 5 (de 15) |
| 5 | CB 125F · suspensión trasera (F-22-1) | no | 13 min | 2 | ~140 k / 96 k | 4,88 | 4,0 / 4,3 | 3 (de 15) |

\* 4,73: la medición de la lámina 3 repetida con el motor de la ronda 7.

**Lectura:**
- La meta de 10 min no se alcanzó en ninguna. Las que tienen hermana o un sistema conocido quedaron en 13-14 min; la compleja sin hermana, en 23.
- Las notas de la revisora quedaron entre 3,5 y 4,3 antes de corregir. No hubo segunda revisión, así que la nota después de corregir no está medida.
- Los graves bajaron de «restos de la hermana» (láminas 1 y 3) a errores de contenido sin manual de servicio (láminas 4 y 5).
- Las mediciones de más vinieron de defectos que ahora atrapan `--rapido` y `--previa`: `torn` mal formado, un número en dos grupos y marcas que se rozan.

**Rondas de la skill (una línea cada una):**
- **Ronda 5:** extractor Yamaha bilingüe; `remapear_hermana.py` (una sola vez, cadenas incluidas); validador sin falsos positivos y con rastros en la cinta y el arte; `buscar_manual.py` para no volcar el manual.
- **Ronda 6:** validador que no se corta y `torn` con formato; esqueleto con kits, cauchos y grupos de rueda; informe con huella que se rehace solo; tope de 250 en los hallazgos; biblioteca de ruedas (rin, llanta, piñón, cadena, eje, tensor).
- **Ronda 7:** remapeo con identidad, espejo y lista de lo heredado; rastros en `visor` y `pie`; plano automático; desarme por tipo de moto con control del gato central; hallazgos en cadena; motor con «Desarmar» visible y toque mínimo sin `toqueExtra`.
- **Ronda 8:** extractor con títulos entre paréntesis; plano desde la página de la tabla; error de un número en dos grupos; piezas internas visibles en la previa; mensaje de `encuadreArmado`; revisora con ids que existen; `anexo-funciona.md` y fichas por sistema.
- **Ronda 9:** extractor Honda con 14 de 14 refs; `buscar_manual.py` sin lista fija y con el tipo de manual; 6 sistemas más en `anexo-funciona.md`; roce de las marcas en la previa; «Seguir con» solo después de elegir algo.
- **Ronda 10** (tras NKD freno y Apache clutch, la primera TVS): extractor TVS y error claro (sin escribir) si no reconoce la tabla; `remapear_hermana.py` con % de cobertura, cifras heredadas sin respaldo (dientes, mm, balineras, «cuatro resortes») y `--arte-extra`; plantillas aro-retén, bomba de freno, manigueta, interruptor y cable del CBS; el control del líquido ya no pide 2 años a manigueta, tornillos ni piezas que solo están «en el kit»; pregunta del camino de la fuerza en la guía de la revisora y en el autocontrol. `regresion.py --todas`: 22 láminas con 0 errores y sin bloqueantes.


---

## Noche del 28-nov: tabla de la mañana

| lámina | qué se hizo | revisora (mec. / UX) | medición | pendientes |
|---|---|---|---|---|
| CB 125F · culata (E-1-2) | 2.ª revisión y 14 hallazgos aplicados; validador 0 errores | 4,0 / 4,2 (antes 3 / 2) | sin repetir (solo textos) | torques de culata, portalevas y admisión: no hay manual de servicio de la CB 125F (solo el del propietario) |
| Crypton FI 115 · horquilla delantera (fig. 21) | nueva, desde `cb125f-horquilla` (71 %) + tija de `nmax-horquilla`; datos del manual de taller. **2.ª sesión:** arreglado el criterio 6 (ver abajo) | 4 / 4 antes de corregir; 9 hallazgos aplicados (el grave: pernos de la tija 7 N·m arriba y 53 abajo, no 53 los cuatro) | **APRUEBA, 4,88** (antes 4,63 sin aprobar) | tija y pista (16, 17) se desarman con la dirección (fig. 20); hallazgos de la revisora sin 2.ª revisión |
| Crypton FI 115 · rueda trasera (fig. 26) | terminada: 41 números, hermana `nkd-transmision` (56 %) + rin de aleación y 18 piezas de la biblioteca + barra de torsión propia; datos del manual de taller (eje 60 N·m, barra 19 N·m, leva 7 N·m, forro 2,0 mm, cadena 30–40 mm) | 4 / 4 antes de corregir; 11 hallazgos aplicados (graves: la rueda no salía en el desarme; espaciador 24 sin paso ni lugar seguro) | **APRUEBA, 4,88**, sin bloqueantes | torques de corona y barra del lado del basculante (16 y 30 N·m sin pieza clara); límite del tambor (la traducción dice 131 mm); cuál tuerca del tensor (33/34) es la contratuerca; lugar del espaciador 24 |

**Tiempos (2.ª sesión):** rueda trasera 16 min de fases (dibujo y contenido 10: 41 fichas propias, la NKD no servía para la rueda de aleación); arreglo de la horquilla ~15 min (3 mediciones y una depuración en el navegador).
**Causa de 3 y 4 en la horquilla (resuelta):** `medir_lamina.py` toca las piezas del grupo en orden y la 8b iba antes que 3 y 4; la 8b comparte número con la 8a (grupo «Barra»), así que tocarla saltaba al grupo izquierdo y el medidor medía el desarme del grupo equivocado. Arreglo: la 8b pasó al grupo «Barra» con su propio paso («La otra barra») y «Botella y retén derechos» quedó con 2, 3 y 4 en otro paso. Regla para Auxiliares: **una pieza repetida (mismo número) en dos grupos rompe la medición del grupo que la tenga primero; ponlas en el mismo grupo.**
**Localhost:** `esquemas_activo` está apagado en la base local (no hay fila `Ajuste`; `/despiece/…/esquema/…` da 404). No lo prendí. El índice ya publica `rueda-trasera` (`garaje/static/garaje/esquemas/indice.json`). Verificadas con la página propia de cada lámina y la medición completa.
**Tiempos:** la horquilla tardó 33 min (5 en catálogo y 22 en verificación: cinco mediciones buscando por qué no se seleccionaban 2, 3 y 4).
**Hallazgos del motor para Auxiliares (no se tocó el motor):**
1. Un número en dos grupos (8a en «Barra», 8b en «Barra derecha»): tocar 8b selecciona las dos y salta al grupo de la izquierda; `medir_lamina.py` prueba entonces las piezas siguientes del grupo en la vista equivocada. Se esquiva poniendo 8b al final del orden de dibujo. El validador ya avisa («el número 8 está en dos grupos»).
2. Un paso de un grupo que mueve piezas de otro grupo (la tija en el paso de la barra derecha) parece sacar el encuadre del grupo; se separó en su propio paso.
3. ~~Sigue sin causa~~ (resuelto en la 2.ª sesión, ver «Causa de 3 y 4»): 3 y 4 (copias reflejadas de 6 y 7, que sí pasan) no se seleccionan en la medición del grupo «Barra derecha», ni con biblioteca ni con arte propio.

### 3.ª sesión (28-nov, noche): hallazgos de la auditoría externa y embrague del Crypton

| lámina | qué se corrigió (auditoría del 28-nov) | medición `--final` | queda |
|---|---|---|---|
| CB 125F · suspensión trasera | **orden:** el brazo y la varilla del freno salen antes que la rueda; la cadena después. «Cuándo»: 500 km del manual como «Seguro» (antes 600 citando 500) | APRUEBA 4,88 | — |
| NKD · freno | **orden:** cáliper → pastillas → (solo si cambias manguera o cáliper) unión y manguera; cambiar pastillas ya no obliga a purgar. Sin cable CBS en «Cómo funciona»; rótulos «DOT 3/4» → «líquido»/«DOT»; cáliper: los sellos no se venden aparte | APRUEBA 4,88 | rótulos de contexto a 375 px |
| CB 125F · freno | **2 pasadores y 2 tapones** dibujados (9b, 10b) y pasos «los dos» | APRUEBA 4,88 | — |
| CB 125F · culata | tapa de la culata y PMS antes de pedir las marcas; piñón de levas suelto antes del portalevas | APRUEBA 4,88 (antes NO APRUEBA) | torques de culata: sin manual de servicio |
| CB 125F · clutch | arandela 13 entre campana y placa (dibujo y despiece; la guía sale detrás de la campana); orden de discos del plano E-6-1 (tipo B en los extremos, aprox.) | APRUEBA 4,88 (antes NO APRUEBA) | — |
| CB 125F · horquilla | sin «barra cerrada»: tapón con la tijera de abajo apretada; allen frenando el asiento (resorte y tapón un momento o herramienta); paso 7 bajo 250 | APRUEBA 4,88 | — |
| NMAX · horquilla | allen sin «barra cerrada»; «del amortiguador del amortiguador» corregido (fichas 10 y 26) | APRUEBA 4,73 | 53 números (pesa) |
| Boxer · carburador | «Cuándo»: filtro y bujía dicen que son de la CT 100 de India (otra versión), con limpieza de bujía cada 10.000 | APRUEBA 4,82 | — |
| Apache · clutch | resorte y asiento «antibrinco» aclarados: no son el slipper (el antirrebote son las rampas) | APRUEBA 4,88 | — |
| **Crypton · embrague (fig. 12) — NUEVA** | 27 números: centrífugo del cigüeñal (tambor, zapatas, unidireccional con jaula, rodillos y resortes) + multidisco (de `cb125f-clutch`, 50 %); «Cómo funciona» nuevo (zapatas y rpm, pedal de cambio que suelta los discos, freno de motor); datos del manual de taller (6/50/70 N·m, discos 2,30–2,50 límite 2,20, alabeo 0,10, resortes 33,50 mín. 31,50, tambor 105/106, forro 1,0/0,1, varilla 0,30) | **APRUEBA 4,80** sin bloqueantes (sin notas a ojo) | **falta la revisora integrada** (paso 9) y anotar notas; qué tuerca es 70 y cuál 50 N·m (asignado por orden de la p. 4-51) |

**Reglas endurecidas (auditoría: revisión blanda):** `guia-revision-rapida.md` punto 2 (simular el desarme con la lista de lo que sigue puesto; contradicción = grave y mecánica ≤ 3,5), punto 5 («Seguro» con el mismo valor de la fuente; otra versión dicha), punto 8 nuevo (mirar el plano: cantidades dibujadas) y **compuerta** (NO APRUEBA o pendiente que es defecto → ≤ 3,5 y no se cierra). `anexo-desarme.md`: casos reales al final. SKILL.md, paso 3 y paso 9, una línea cada uno. Skill copiada a `~/.claude/skills_respaldo/tallerya`; `M/regresion.py` no dio salida en 100 s: correrlo en la próxima sesión.
**Para Auxiliares (motor, no tocado):** propuesta 2 de la auditoría (mostrar completos los pasos «(heredado)» en `autocontrol.py`) y 5 (validador: «Seguro» prohibido si el valor difiere de la fuente; avisar palabras repetidas). Las correcciones están en `informes_noche/relevos/ajustes_auditoria_28nov.py` (idempotente: si una lámina se regenera, volver a correrlo).
**Auditoría:** cuando cierre `crypton-rueda-trasera`, `metricas.py auditoria crypton-rueda-trasera ajustar` (ver la auditoría). No lo corrí.

### Relevo 3 (28-nov, 3.ª sesión, contexto ~280 mil)
- **Embrague Crypton:** script `informes_noche/relevos/armar_crypton-embrague.py` (parte de `datos/crypton-embrague.remap.json` y el `.esqueleto.json`); arte con `informes_noche/relevos/arte_crypton-embrague/arte_embrague.py` (correr desde `motor/`; parte de la copia de la CB o de sí mismo). Página `motor/crypton-embrague.html`. Medición final: APRUEBA 4,80. Falta: revisora integrada (paso 9) con la guía nueva, aplicar hallazgos, `armar_un_archivo.py`, métricas (`dibujo_contenido` ya cerrado; tokens y notas sin anotar) y nota en `cambios.md`.
- Después, en este orden: Crypton bomba de freno (fig. 28; hermana `crypton-freno`/`nmax-fig22`), Crypton admisión e inyección (fig. 6; hermana `nmax-fig8`).
- `esquemas_activo` sigue apagado en `db.sqlite3` (no se prendió: verificación con la página propia de cada lámina). Sin commit.

### Relevo 2 (28-nov, 2.ª sesión, contexto ~270 mil)
- Hecho: `crypton-rueda-trasera` terminada (script `informes_noche/relevos/armar_crypton-rueda-trasera.py`, parte de `datos/crypton-rueda-trasera.remap.json`) y horquilla del Crypton aprobada (script `informes_noche/relevos/armar_crypton-horquilla.py`). Las dos con `prueba-*.html` rehecho y registradas en `auditoria-pendiente.md`.
- **Seguir con láminas nuevas** en este orden: Crypton embrague (fig. 12: centrífugo 1-11 + multidisco 12-27; hermana parcial `cb125f-clutch`), Crypton bomba de freno (fig. 28; hermana `crypton-freno`/`nmax-fig22`), Crypton admisión e inyección (fig. 6; hermana `nmax-fig8`).
- Trampas nuevas: (1) `remapear_hermana.py` deja `moto`, `figura`, `catalogo` e `intervalos` de la hermana: el script de armado debe copiarlos del `.esqueleto.json`. (2) Si el catálogo numera al revés que la hermana (llanta/neumático), corrige también `remapeo.mapa` o el validador da «¿remapeado dos veces?». (3) Nunca un mismo número en dos grupos (ver arriba).
- Auditoría externa pendiente: 13 láminas (brief en `auditoria-pendiente.md`). Sin commit.

### Relevo (contexto al tope, ~265 mil)
- **Seguir con `crypton-rueda-trasera`** (fig. 26, 41 refs): ya están `motor/datos/crypton-rueda-trasera.esqueleto.json`, el JSON remapeado y su copia limpia `crypton-rueda-trasera.remap.json` (la base del script de armado: nunca su propia salida) y `crypton-rueda-trasera-arte.js` (de la NKD). Mapa usado NKD→Crypton: 1→27, 2→31, 3→7, 4→11, 5→13, 6→12, 7→14, 8→8, 9→9, 10→3, 14→1, 15→6, 16→17, 17→16, 18→19, 19→18, 20→20 (20b = cadena: pasarla a 35), 21→22, 22→30, 23→32, 24→28, 25→25, 26→26; 11, 12 y 13 (retén, campana y radios de la NKD) → x11/x12/x13, quitarlos: la rueda del Crypton es de aleación (1 = rin con campana). Faltan sin dibujo: 2, 4, 5, 10, 15, 21, 23, 24, 29, 33-41 (barra tensora 36 con 37-41, tirador 32 en los dos lados). Corregir lo heredado: «dos bandas», «15/38 dientes» (la corona es de 41 T; cadena RK 420SBZ1 de 106 eslabones), rótulos del arte que dicen «NKD 125» y «Tijera (fig. F-14)». Datos: manual de taller Crypton (págs. ~95-110, «Rueda trasera»; buscar con `buscar_manual.py crypton-bf24 "… " --cual taller --paginas 95-111`).
- Después, en este orden: Crypton embrague (fig. 12: centrífugo en el cigüeñal 1-11 + multidisco 12-27; hermana parcial `cb125f-clutch`), Crypton bomba de freno (fig. 28; hermana `crypton-freno`/`nmax-fig22`), Crypton admisión e inyección (fig. 6; hermana `nmax-fig8`).
- Auditoría externa pendiente (13 láminas): brief en `auditoria-pendiente.md`.
- Sin commit. Script de armado de la horquilla: `informes_noche/relevos/armar_crypton-horquilla.py` (parte de `datos/crypton-horquilla.remap.json`); para cambiar la lámina, editarlo y volver a correrlo.

### 4.ª sesión (28-nov, noche): embrague revisado, bomba de freno y admisión del Crypton

| lámina | qué se hizo | revisora (mec. / UX) | medición `--final` | pendientes |
|---|---|---|---|---|
| Crypton · embrague (fig. 12) | revisora integrada y 23 hallazgos aplicados. **Grave:** los torques estaban invertidos (la 3.ª sesión los asignó por orden); el dibujo de la p. 4-51 pone **centrífugo 50 N·m y cubo 70 N·m**. «Cómo funciona» 4 ya no nombra el lado del desembrague | 1.ª 3,0 / 4,2 → 2.ª **4,3 / 4,5** sin graves | APRUEBA 4,80 (sin repetir: solo textos) | lado del mecanismo de desembrague; píldoras de Discos, Unidireccional y Zapatas apuntan a piezas ocultas |
| Crypton · bomba de freno (fig. 28) — NUEVA | 17 números (ref. 4 = kit completo, sin dibujo). Hermana `nmax-fig26` (100 %) sin bomba trasera ni ABS; manguera directa al cáliper. Datos: manual de taller (unión 26, abrazadera 11 y marca «UP», manigueta 7, tapa 2 N·m; DOT 4) y propietario (líquido y kit cada 2 años, manguera cada 4, nivel antes de salir) | **4,2 / 4,3** sin graves; 15 menores aplicados (2 y 7 N·m confirmados en el dibujo de la p. 6-33) | **APRUEBA 4,88** | cubiertas del manubrio (otra lámina) |
| Crypton · admisión e inyección (fig. 6) — NUEVA | 29 números. Hermana `nmax-fig8` (86 %) sin motor de ralentí (la Crypton usa tornillo de ralentí), respiradero ni soporte; 19, 24, 26, 29 nuevos. Datos: inyector 10 N·m (taller p. 5-26); filtro cada 15.000 km y tubo de drenaje en cada servicio (propietario p. 41) | 1.ª 3,0 / 3,5 (10 graves: tapa 5 tornillos + filtro 2; 25/26 son cauchos de apoyo, no ductos; rastros NMAX; manguera del tanque) → corregidos; 2.ª **4,3 / 4,5** sin graves, 11 menores aplicados | **APRUEBA 4,88** (tras corregir el área tocable de los sellos 18/19) | torques de pernos del múltiple y del cuerpo (no están en las páginas de admisión); qué sujeta la presilla 29; unión (17) dibujada lisa, la real es corrugada |

**Localhost:** prender `esquemas_activo` en `db.sqlite3` (vía `manage.py shell`) lo **negó el clasificador de permisos**; no se intentó por otra vía. Verificado con la página propia de cada lámina (`motor/crypton-bomba-freno.html`, `motor/crypton-admision.html`) y la medición completa. El usuario puede prenderlo en la consola (Configuración › «Esquemas interactivos del despiece»).
**Scripts:** `informes_noche/relevos/armar_crypton-bomba-freno.py` y `armar_crypton-admision.py` (parten de `datos/<lámina>.remap.json`, del `.esqueleto.json` y de `relevos/arte_<lámina>.base.js`; los hallazgos se reaplican solos). El de embrague se corrigió en su sitio.
**Tiempos:** bomba 14 min de reloj (catálogo 5 por buscar la hermana; verificación 5); admisión ~20 min con la 2.ª ronda de dibujo.

### Relevo 4 (28-nov, 4.ª sesión, contexto ~290 mil)
- **Siguiente:** Crypton culata (fig. 1): ya están `motor/datos/crypton-culata.json` y `.esqueleto.json` (fase `catalogo` cerrada). La fig. 1 trae culata + tapa de culata (7-10) + cilindro (16, 17): la hermana `cb125f-culata` cubre ~50 % (culata, guías, seguro, empaque, bujía, espárragos, tuercas, pasadores); tapa y cilindro van con arte propio. Bujía NGK CR6HSA (catálogo); tareas `bujia,valvulas`.
- Después, por valor: rueda delantera (fig. 24), brazo trasero y suspensión (fig. 19; hermana `cb125f-suspension-trasera`).
- Auditoría externa pendiente (ver `auditoria-pendiente.md`). Sin commit.

### 5.ª sesión (29-nov, madrugada): culata y rueda delantera del Crypton

| lámina | qué se hizo | revisora (mec. / UX) | medición `--final` | pendientes |
|---|---|---|---|---|
| Crypton · culata y cilindro (fig. 1) — NUEVA | 17 números: culata, tapa (7-10), tuercas y allen, cilindro y empaques. Hermana `cb125f-culata` (50 %) + tapa, cilindro y empaques propios. Datos: bujía NGK CR6HSA 0,6–0,7 mm y 12,5 N·m (propietario p. 47); guías (holgura y culata a 100 °C, taller 4-22), asiento 1,6 mm (4-24), juego pistón-cilindro 0,020–0,035 mm, límite 0,15 (4-31) | 1.ª 3,5 / 4,3 (graves: escape y admisión antes de la culata; tensor antes del piñón; cat de la ref. 10) → 2.ª **4,4 / 4,3** sin graves, 5 menores aplicados | **APRUEBA 4,88** | dibujo con el cilindro parado (en la Crypton va acostado: inclinar ~80°); torques de culata, allen y tapa (el manual de la carpeta empieza en 4-18); qué cierra el tapón 4; holgura de válvulas en mm |
| Crypton · rueda delantera (fig. 24) — NUEVA | 11 números. Hermana `crypton-rueda-trasera` (100 % de las refs) con eje, caja del velocímetro y horquilla propios; «Cómo funciona» nuevo (corte por el eje: lo quieto y lo que gira, separador, velocímetro con aguja en km/h, retén). Datos: tuerca 39 N·m tras bombear la horquilla, tope de la caja contra la barra, descentramiento 1,0 mm, eje 0,25 mm (taller 6-3 a 6-8); 29 psi y dibujo 1,0 mm (propietario) | 1.ª 3,5 / 4,0 (grave: la rueda sale con el cáliper puesto, manual p. 6-2) → corregido; 2.ª **4,6 / 4,6** sin graves, 13 menores aplicados (cojinetes a los 3.000/5.000/7.000/9.000 km, rin de lado 0,5 mm, balanceo con el disco) | **APRUEBA 4,88** | píldoras Rueda y Rodamientos amontonadas en el cubo; de qué lado van la caja del velocímetro y la tuerca (la flecha FWD del plano sugiere la izquierda) |

**Tiempos:** culata 15 min de reloj (dibujo y contenido 8: tapa, cilindro y 17 fichas propias); rueda ~12 min.
**Localhost:** `esquemas_activo` sigue apagado (no se intentó). Verificadas con su página propia y la medición completa. Sin commit.
**Scripts:** `informes_noche/relevos/armar_crypton-culata.py` y `armar_crypton-rueda-delantera.py` (parten de `datos/<lámina>.remap.json` y del `.esqueleto.json`; reaplican los hallazgos solos). Arte: `relevos/arte_crypton-culata/` y `relevos/arte_crypton-rueda-delantera/` (se concatenan: ver el comando al final de este relevo).

### Relevo 5 (29-nov, 5.ª sesión, contexto ~285 mil)
- **Rueda delantera:** terminada (2.ª revisión aplicada). Queda confirmar el lado de la caja del velocímetro y la tuerca (fichas 3, 7, 8, 9 y 11) y mover las píldoras de grupo.
- **Siguiente lámina:** brazo trasero y suspensión del Crypton (fig. 19; hermana `cb125f-suspension-trasera`). No empezada.
- **Culata:** inclinar el dibujo (pendiente de la revisora); el arte se arma con `cat cabeza.js funciona.js` + `return …` (ver `relevos/arte_crypton-culata/`).
- Trampa nueva: el esqueleto a veces mete en `cat` el inglés de la fila vecina (refs 10 de la fig. 1; 2, 6 y 7 de la fig. 24): revisar `cat` antes de la revisora. `oculto:true` no vale para piezas con `arte`: poner `esq-oculto-arm` en su `<g>`.
- Auditoría externa pendiente (18 láminas, `auditoria-pendiente.md`). Sin commit.

### 6.ª sesión (29-nov): brazo trasero del Crypton y pendientes del relevo 5

| lámina | qué se hizo | revisora (mec. / UX) | medición `--final` | pendientes |
|---|---|---|---|---|
| Crypton · brazo trasero y amortiguadores (fig. 19) — NUEVA | 12 números. Hermana `cb125f-suspension-trasera` (50 %: brazo, protector, eje, tuerca, caja y tornillos) con el amortiguador como pieza propia (antes era contexto), bujes, arandelas y tornillos de la biblioteca; «Cómo funciona» heredado y adaptado (recorrido trasero 78 mm, cadena 30-40 mm). Datos del taller (6-60 a 6-66): orden, juego lateral 1 mm, eje que no cojee, grasa de litio, 57 N·m el eje, 32 N·m los amortiguadores, 4 N·m la caja, cadena abierta por el eslabón maestro; propietario: holgura 30-40 mm (7-22), engrase cada 12.000 km (7-5, 7-26), amortiguadores (7-6) | 1.ª 3,5 / 4,3 (grave: el brazo no sale sin abrir la cadena, heredado de la hermana) → 2.ª **4,5 / 4,4** sin graves, 11 menores aplicados | **APRUEBA 4,88** | amortiguador derecho sin dibujar (queda detrás); 3D solo del brazo |
| Crypton · culata y cilindro (fig. 1) — corregida | Conjunto girado −80° (cilindro casi acostado, culata hacia adelante, como en la moto): el script gira las anclas, `et`, copias, movimientos, `comun.atras` y pone `tr` al arte; encuadre ajustado. Validador 0/0 | — (corrección de dibujo pedida por la revisora) | **APRUEBA 4,88** | los de antes (torques de culata, tapón 4, holgura de válvulas en mm) |
| Crypton · rueda delantera (fig. 24) — corregida | Píldoras de grupo separadas (`marca` de Rodamientos sobre el cubo y de Rueda en la llanta) | — | **APRUEBA 4,88** | lado de la caja del velocímetro y la tuerca: el manual (6-2, 6-7, 6-8) no dice el lado |

**Tiempos:** fig. 19 en 12 min de reloj (9 contados; catálogo y verificación +0,5 cada una).
**Localhost:** `esquemas_activo` sigue apagado; todo se verificó con la página propia y la medición. Sin commit.
**Script:** `informes_noche/relevos/armar_crypton-suspension-trasera.py` (parte de `datos/<lámina>.remap.json` y `.esqueleto.json`; reaplica los hallazgos). El arte se edita directamente en `datos/crypton-suspension-trasera-arte.js`.
**Trampa:** con `hermana`, un enlace `[[1|brazo]]` da error de rastro si en la hermana «brazo» era otra pieza (el brazo del freno). Se arregla cambiando el texto del enlace: `[[1|brazo trasero]]`.

### Relevo 6 (29-nov, 6.ª sesión)
- Hecho todo el orden del relevo 5: fig. 19 nueva, culata girada y píldoras de la rueda delantera.
- **Siguientes por valor, con hermana:** bomba de aceite (fig. 5, hermana `nmax-fig7`) y cárter (fig. 8, hermana `nmax-fig10`). Sin hermana: cigüeñal y pistón (fig. 2), árbol de levas y cadena (fig. 4).
- Lado de la caja del velocímetro de la rueda delantera: hace falta otra fuente (foto o plano de la fig. 24).
- Auditoría externa pendiente (19 láminas, `auditoria-pendiente.md`). Sin commit.

### 7.ª sesión (29-nov): hallazgos de la auditoría externa del 29-nov (veredicto AJUSTAR)

| lámina | hallazgo (auditoría) | corrección | medición `--final` | revisora (mec. / UX) |
|---|---|---|---|---|
| Crypton · rueda delantera (fig. 24) | **grave:** lados al revés; el disco no salía antes de los rodamientos; píldora «Rodamientos» sin pieza visible | vista **desde la derecha** (lado del disco, según foto y plano): cabeza del eje, collar, retén y disco a la derecha; caja del velocímetro, arandela y tuerca a la izquierda (fichas 3, 7, 8, 9, 11, `laminaAria`, `textoArmado`, `fuentes`); pendiente de lado borrado; paso 3 «quita el disco (fig. 25)»; retén 3 visible armado; cable del velocímetro primero en el paso 1 | APRUEBA 4,88 | **4,6 / 4,4** sin graves; 6 de 8 menores aplicados (tubo «Neumático», nombres del catálogo) |
| CB 125F · culata (E-1-2) | **grave de orden:** tuercas del portalevas antes de soltar la distribución | paso 3 «Distribución y tuercas» (tapa, PMS, tensor, piñón y cadena amarrada; luego las 4 tuercas en cruz) y paso 4 «Portalevas»; portalevas en tono acero. Script nuevo e idempotente: `relevos/ajustes_auditoria_29nov.py` (el de 28-nov ya no pisa estos pasos) | APRUEBA 4,88 | **4,3 / 4,4** (antes 4,0 / 4,2) sin graves; 5 menores aplicados |
| Crypton · embrague (fig. 12) | Zapatas, Unidireccional y Discos/Varillas con píldoras sin pieza visible; medición sin `--ojo` | grupos fusionados por lo que los tapa: «Centrífugo» (tambor + unidireccional + zapatas), «Discos, cubo y su tuerca», «Plato de presión, resortes y varillas»; pendiente borrado; plurales del catálogo; medición con `--ojo` | APRUEBA **4,88** (antes 4,80) | **4,4 / 4,3** sin graves; 2 de 4 menores aplicados |
| Crypton · culata (fig. 1) | culata y cilindro poco distinguibles; cadena «Holgura» con la tapa como causa | cilindro oscuro (`hcHierro`) con 4 aletas anchas y culata clara; cadena: válvula sin juego → asiento quemado → compresión que se escapa del cilindro | APRUEBA 4,88 | **4,4 / 4,2** sin graves; 4 de 5 menores aplicados |
| Crypton · rueda trasera (fig. 26) | «Cómo funciona» 5 no reapretaba las contratuercas; faltaban torques de corona; rótulo «(fig. 19)» tapado | contratuercas reapretadas tras el eje (60 N·m); del dibujo p. 6-15: **corona 30 N·m** (paso 5) y **barra del lado del basculante 16 N·m** (paso 3), con fuente; rótulo bajo el brazo; plato (7) y barra (36) con número armado (sus píldoras flotaban) | APRUEBA 4,88 | 3,5 / 3,5 (2 graves heredados: el espaciador 24 es la platina bajo los tornillos de la corona y sale con ella, no antes del porta sprocket) → 8 hallazgos aplicados; **falta 2.ª revisión** |
| Crypton · bomba de freno (fig. 28) | el manual (p. 6-33) pide quitar carenado, faro e instrumentos | paso 1 corregido (241 caracteres) | APRUEBA 4,88 | **4,6 / 4,6** sin graves; 3 menores (2 aplicados: purgar con la bomba montada; página impresa en «Cuándo») |
| Crypton · admisión (fig. 6) y horquilla (fig. 21) | sin hallazgos | sin cambios: valen su medición y revisión anteriores | APRUEBA 4,88 (anterior) | 4,3 / 4,5 y 4 / 4 (anteriores) |

**Reglas nuevas (se repetían en varias láminas):** píldora de grupo sobre piezas que no se ven = error, nunca pendiente (rueda delantera, rueda trasera, embrague) → SKILL.md paso 3 y `guia-revision-rapida.md` (UX 1 y compuerta); lados con foto de la moto además del plano, y torques del dibujo siguiendo la línea de la cifra → guía, punto 8, y SKILL.md; culatas: bloques con forma y tono propios → SKILL.md y guía («¿se reconoce sin leer los rótulos?»); lo que se afloja en «Cómo funciona» se vuelve a apretar → `anexo-funciona.md`. Skill copiada a `~/.claude/skills_respaldo/tallerya`. Motor sin tocar: las propuestas 1 y 3 de la auditoría (compuerta en `metricas.py`, aviso de píldora → error en el validador) quedan para Auxiliares.
**Localhost:** `esquemas_activo` sigue apagado; todo verificado con la página propia y la medición. Sin commit.

### Relevo 7 (29-nov, 7.ª sesión, contexto ~260 mil)
- **Hecho:** los hallazgos de la auditoría del 29-nov en las 8 láminas (tabla de arriba). Scripts: `relevos/armar_crypton-<lámina>.py` (rueda delantera, rueda trasera, embrague, culata: los cambios están en el script o en `datos/<lámina>.hallazgos.json`, que se reaplica solo); CB culata en `relevos/ajustes_auditoria_29nov.py`; arte de la culata Crypton desde `relevos/arte_crypton-culata/cabeza.js` + `funciona.js`; rueda trasera y CB culata: arte editado en `datos/`.
- **Siguiente: bomba de aceite del Crypton (fig. 5), a medias.** Ya están `datos/crypton-bomba-aceite.esqueleto.json`, el JSON remapeado desde `nmax-fig7` (40 %; solo lectura de la NMAX) y su copia limpia `crypton-bomba-aceite.remap.json`, el arte copiado (`datos/crypton-bomba-aceite-arte.js` y la base `relevos/arte_crypton-bomba-aceite.base.js`) y `plantillas_ficha.py --hermana` corrido. Fases `catalogo` y `dibujo_contenido` cerradas en métricas (la 2.ª sin trabajo: se cortó por contexto; ábrela de nuevo). Falta el script `relevos/armar_crypton-bomba-aceite.py` y la página `motor/crypton-bomba-aceite.html`.
  - Plan: grupos **drenaje** (3 tornillo de drenaje + 4 junta plana; quitar la `x5` resorte y el tamiz cilíndrico de la NMAX), **filtro** (8 tapa redonda con 3 orejas, 11 o-ring, 6 cartucho de papel oculto; tornillería 9 ×2 y 10 largo ×1) y **bomba** (1 cuerpo sin piñón, 7 piñón con `comun:"pinon"`, 5 colador plano oculto bajo la bomba; tornillos allen 2 ×2). Pasos: drenaje → tapa del filtro → cartucho → (taller: tapa derecha y embrague, fig. 12) piñón → colador y bomba.
  - Datos: drenaje 20 N·m con junta nueva y tapa del filtro 10 N·m (propietario p. 49 = 7-12; el texto sale cortado: «…aceite: 10 Nm» y «…tor: 20 Nm», y el dibujo de taller 4-53 da 20 N·m al tapón); bomba 7 N·m, rotores con aceite de motor, pasador en la ranura del rotor, que gire suave, colador con disolvente y si está roto nuevo, bomba con grietas → conjunto (taller 4-53 a 4-55); aceite SAE 10W-40, 0,80 L en el cambio y 0,85 L con cartucho (p. 49); cambio a los 1.000 km y cada 2.000, cartucho a los 1.000, 5.000 y 9.000 (cuadro, fila 20, y `garaje/intervalos/yamaha_crypton_fi_115.json`); a los 1.000 km también limpiar el colador (p. 35 = 5-4). Pendiente: qué perno se afloja para comprobar la presión de aceite (p. 49).
  - Heredado a corregir: «20 N·m» y «0,90 L» de la NMAX, tapón «B» y perno «A» (lámina 10) en fichas, pasos, «Cómo funciona» (pasos 6-7: cada 2.000 km; el SVG dice «Tamiz» y «Tapón B»: «Colador» y «Drenaje») y `arteCarter` («Cárter (fig. 8)», sin perno A).
- Después: cárter (fig. 8, hermana `nmax-fig10`), cigüeñal y pistón (fig. 2) y árbol de levas y cadena (fig. 4), sin hermana.
- Auditoría externa pendiente para las láminas posteriores (`auditoria-pendiente.md`). Sin commit.
- **Quedan de la revisora (menores, a mano):** «Qué arrastra si falla» vacío en 12 fichas del embrague y 9 de la culata Crypton; pendiente de rodamientos de la rueda delantera ya resuelto por «Cuándo» (borrarlo) y su píldora «Rodamientos» mejor sobre el cubo; lado del desembrague (la varilla 25 cruza el eje: empuja del lado izquierdo); rueda trasera: **2.ª revisión** tras corregir el espaciador 24 (1.ª dio 3,5 / 3,5 por ese grave heredado); bomba de freno: ficha de contexto del líquido sin «cuando». No se repitió `--final` tras los hallazgos (solo textos y pendientes; validador 0 errores en las 6).

### 8.ª sesión (29-nov): rueda trasera (2.ª y 3.ª revisión) y bomba de aceite del Crypton

| lámina | qué se hizo | revisora (mec. / UX) | medición `--final` | pendientes |
|---|---|---|---|---|
| Crypton · rueda trasera (fig. 26) — 2.ª y 3.ª revisión | 2.ª: 3,5/3,5 por las arandelas 21 (son de seguro: bajo las cabezas de los tornillos 22 sobre el espaciador 24, «Nuevo» en p. 6-15, enderezar antes de aflojar); 33 = contratuerca y 34 = tuerca de ajuste (orden del plano); caja inferior de la cadena en el paso 2; tambor 131 mm (p. 6-21); `cat` de 2 y 27 corregidos en el script; rótulo «Basculante» movido. 3.ª: todo comprobado, 8 menores aplicados | 3,5/3,5 → **4,4 / 4,3** sin graves | APRUEBA 4,88 (tras la 2.ª y otra vez tras la 3.ª) | resorte y pasador de la leva (p. 6-17) sin ubicar en ficha |
| Crypton · bomba de aceite (fig. 5) — NUEVA | 11 números. Hermana `nmax-fig7` (40 %) + tapa del filtro, cartucho, colador plano y bomba sin piñón propios; piñón 7 de la biblioteca (con 3D). Grupos drenaje / filtro / bomba-piñón-colador. Orden del taller p. 4-53: embrague → colador → piñón → bomba. Datos: drenaje 20 N·m con junta nueva, tapa 10 N·m, 0,80 L / 0,85 L con cartucho, comprobación de presión tras el cambio (propietario p. 7-12); bomba 7 N·m, rotores con aceite, colador con disolvente (4-53 a 4-55); cartucho a 1.000/5.000/9.000 km (p. 7-6); colador en el rodaje (usuario p. 5-4). «Cómo funciona» heredado con cartucho nuevo en el camino y color del aceite por 2.000 km | 1.ª **3,5 / 4,3** (graves: piñón 7 es el impulsor; faltaba comprobar presión); 2.ª **3,5 / 4,4** (graves: silenciador y reposapiés antes de la tapa derecha, p. 4-44; volver a apretar el perno de comprobación) → todos aplicados, validador 0/0 | 4,72 (toque del o-ring 11 de 21 px) → g 3→5 y **APRUEBA 4,88** | qué perno es el de comprobación de presión (ver la imagen de la p. 7-12); colador sin malla visible armado; vacío en el lienzo (acercar piezas o subir escala); cartucho sin tarea en `garaje/intervalos` |

**Scripts:** `relevos/armar_crypton-bomba-aceite.py` (parte de `.remap.json` y `.esqueleto.json`; reaplica hallazgos). Arte editado en `datos/crypton-bomba-aceite-arte.js` (script de edición en el scratchpad, ya aplicado). Rueda trasera: `relevos/armar_crypton-rueda-trasera.py` corrige ahora los `cat` 2 y 27 tras armar las fichas.
**Trampa:** `aplicar_hallazgos --reaplicar` no pisa un `cat` que el script vuelve a tomar del esqueleto: corregir el `cat` en el script.
**Localhost:** `esquemas_activo` sigue apagado. Sin commit.

### Relevo 8 (29-nov, 8.ª sesión, contexto ~250 mil)
- **Bomba de aceite:** falta la **3.ª revisión** (la 1.ª y la 2.ª dieron 3,5 por graves de texto, ya corregidos; solo textos tras la última `--final`, que dio 4,88). Antes, si se puede, ubicar el perno de comprobación de presión en la imagen de la p. 7-12 y acercar las piezas del dibujo (`encuadreArmado` y anclas en el script).
- **Siguiente: cárter (fig. 8), preparado.** Hechos: `datos/crypton-carter.esqueleto.json`, el remapeo desde `nmax-fig10` (78 %; mapa 1→1, 29→2 respiradero, 30→3 tubo, 31→4 presilla, 6→6 y 26→9 pasadores, 8→7 pernos largos ×4, 7→8 pernos ×8; las demás de la NMAX a `x…`, hay que quitarlas) y el arte copiado. Fase `catalogo` cerrada. Falta: `plantillas_ficha.py --hermana nmax-fig10 --escribir`, el script `relevos/armar_crypton-carter.py` y la página.
  - **El arte y el «Cómo funciona» de la NMAX no sirven** (cárter de scooter y «dos aceites» con varilla): cárter propio de la Crypton (dos mitades izquierda/derecha unidas, vista desde la derecha: cabezas de los pernos 8 hacia el lector, boca del cilindro adelante con los 4 espárragos 10 horizontales, respiradero 2 arriba con tubo 3 y presilla 4, boquilla 5 y pasadores 6/9 ocultos). «Cómo funciona» sugerido: el respiradero (el pistón baja → presión en el cárter → gases por el respiradero y el tubo a la caja del filtro → tubo tapado empuja aceite por retenes y empaques).
  - Datos del taller (PDF 44-49): separar con la herramienta 90890-01135, aflojar cada perno ¼ de vuelta en cruz y en orden numérico decreciente (4-62); al armar, superficies limpias, sellador Yamaha Bond n.º 1215 (90890-85505), pasadores, pernos del cárter 10 N·m por etapas y en cruz, y comprobar que cigüeñal y caja giran suave (4-66). Antes: motor fuera, culata y cilindro (fig. 1), embrague (fig. 12), bomba (fig. 5), generador y cambios: todo «taller».
- Después: cigüeñal y pistón (fig. 2) y árbol de levas y cadena (fig. 4), sin hermana.
- Auditoría externa pendiente (`auditoria-pendiente.md`). Sin commit.

### 9.ª sesión (29-nov): bomba de aceite (3.ª revisión), cárter y cigüeñal y pistón del Crypton

| lámina | qué se hizo | revisora (mec. / UX) | medición `--final` | pendientes |
|---|---|---|---|---|
| Crypton · bomba de aceite (fig. 5) — 3.ª revisión | 6 menores aplicados (comprobación de presión: apagar si a los minutos no sale aceite; bomba atornillada al cárter; cartucho cada 4.000 km aprox. tras los 9.000; síntoma del tornillo flojo). El perno de comprobación no se nombra en el texto del manual: la ficha del aceite remite al taller | **4,5 / 4,5** sin graves (aprueba) | 4,88 (de la 8.ª; después solo textos) | perno de comprobación sin ubicar (solo en la imagen de la p. 7-12) |
| Crypton · cárter (fig. 8) — NUEVA | 10 números. Arte y «Cómo funciona» propios (`datos/crypton-carter-arte.js`, se reescribió entero: el de la NMAX no servía): cárter de dos mitades visto desde la derecha, boca del cilindro con espárragos 10 y pasadores 9, respiradero 2 con tubo 3 y presilla 4, boquilla 5. «Cómo funciona» = el respiradero (pistón baja/sube, soplado, tubo tapado, unión mal sellada). Datos de taller p. 4-61/62/66 | 1.ª **4,0 / 4,1** sin graves → 12 menores; 2.ª **4,3 / 4,4** sin graves (orden con guía de la cadena y soporte del cable del sensor; solo 2 pernos largos a la vista) → aplicados | APRUEBA 4,88 (tras la 2.ª, solape revisado sin problemas) | función de la boquilla 5; tubo del respiradero sin tarea en intervalos |
| Crypton · cigüeñal y pistón (fig. 2) — NUEVA, sin hermana | 11 números. Vista con el eje del cigüeñal hacia el lector; arte propio (`datos/crypton-ciguenal-arte.js`) y «Cómo funciona» de 4 tiempos con ángulo del cigüeñal animado. Datos de taller p. 4-29 a 4-34 y 4-62 a 4-65; sobremedidas 0,50 y 1,00 mm del catálogo | 1.ª **3,5 / 4,2**: grave de dato (con juego lateral de la biela el manual, p. 4-64, deja cambiar biela, agujas o muñón con prensa; el conjunto solo por descentramiento o ancho), rodamiento 6 = el derecho (el izquierdo viene con el cigüeñal), extractor 90890-01304, seguros nuevos (p. 4-34) → los 15 aplicados, validador 0/0 | APRUEBA 4,88 (antes de la revisión; después solo textos) | **falta la 2.ª revisión**; medidas de falda y cilindro solo en el manual |

**Scripts:** `relevos/armar_crypton-carter.py` (parte de `datos/crypton-carter.remap.json`, solo estructura, y del `.esqueleto.json`) y `relevos/armar_crypton-ciguenal.py` (del `.esqueleto.json`). Ambos reaplican `datos/<lámina>.hallazgos.json`.
**Trampa:** el validador cuenta palabras en plural contra el catálogo («las contrapesas» con la ref. 5 = 1 pieza → aviso): decir «las dos mitades».

### Relevo 9 (29-nov, 9.ª sesión, contexto ~250 mil)
- **Primero: 2.ª revisión del cigüeñal y pistón** (la 1.ª dio 3,5 por graves de dato ya corregidos; solo textos tras la `--final`). Resumen: `motor/revision/crypton-ciguenal.md` (rehacerlo con `--informe`). Cárter y bomba de aceite: cerrados.
- **Siguiente: árbol de levas y cadena (fig. 4), sin hermana.** 14 refs (árbol con o-ring, rodamiento, placa y perno, piñón de levas, cadena, guías 1 y 2, tensor con tapón, empaque y pernos). Empezar con `esqueleto_v2.py crypton-bf24 4 crypton-levas …` (el catálogo se llama `crypton-bf24`, no `crypton`). Estilo del arte: copiar los degradados de `datos/crypton-ciguenal-arte.js`.
- Auditoría externa pendiente (`auditoria-pendiente.md`). Sin commit. `esquemas_activo` apagado.

### 10.ª sesión (29-nov): cigüeñal y pistón (2.ª a 4.ª revisión) y árbol de levas y cadena del Crypton

| lámina | qué se hizo | revisora (mec. / UX) | medición `--final` | pendientes |
|---|---|---|---|---|
| Crypton · cigüeñal y pistón (fig. 2) — 2.ª a 4.ª revisión | 2.ª 3,5/4,3 y 3.ª 3,5/4,3: el grave repetido fue la ficha del muñón (ref. 2). Lectura correcta de la p. 4-64: el «muñón del cigüeñal» que pide cigüeñal nuevo es el de bancada; el pasador de manivela (ref. 2), la biela y las agujas se cambian con prensa si el juego lateral sale de 0,11–0,41 mm (la ficha 2 ya lo aclara). Además: chaveta y cadena salen antes del cigüeñal, descentramiento = cabeceo, cascabeleo ≠ pistón flojo | 4.ª **4,5 / 4,5** sin graves (aprueba) | 4,88 (de la 9.ª; después solo textos) | medidas de falda y cilindro solo en el manual |
| Crypton · árbol de levas y cadena (fig. 4) — NUEVA, sin hermana | 14 números. Vista desde la izquierda con el cilindro casi acostado: árbol adelante (dibujado en diagonal hacia atrás del piñón para que se vean las levas), piñón del cigüeñal atrás (contexto), guía 9 de admisión arriba (tramo flojo, gira en el perno 14), guía 8 del escape abajo, tensor arriba con tapón y empaque. «Cómo funciona» propio: 2:1 con marcas, tensor, cadena estirada, tensor al tope, salto de diente. Desarme: PMS y tapa del piñón → aflojar el tornillo del piñón con la cadena tensa → tensor → piñón (amarrar la cadena, no girar) → árbol en el banco sin ejes ni balancines (perno de 8 mm en la rosca) → guía del escape con el cilindro → guía de admisión y cadena antes de separar el cárter (perno 10 N·m) | 1.ª 3,0/3,5 (orden del tornillo del piñón, lados del árbol, cadena de «Si falla») → 12 aplicados; 2.ª 3,5/4,4 (balancines antes del árbol) → 8 aplicados; 3.ª **4,5/4,5 sin graves (aprueba)** → 3 menores aplicados | APRUEBA 4,88 (antes de la 1.ª revisión; después solo textos y el aviso) | torques del tensor, del tapón y del tornillo del piñón (el manual disponible no trae culata ni distribución); función de la placa 4 deducida del plano; medidas de lóbulos |

**Scripts:** `relevos/armar_crypton-levas.py` (del `.esqueleto.json`; reaplica `datos/crypton-levas.hallazgos.json`). El manual de taller del Crypton disponible es parcial: de 4-18 en adelante (sin culata, tensor ni holgura de válvulas del cap. 3).
**Trampa:** las revisoras citan campos del resumen («desarme.3», «sifalla.X», «biela (4)»); para `aplicar_hallazgos.py` hay que pasarlos a campos del JSON (`pasos.2.t`, `cadenas.N.p.M.1`, `[[4|biela]]`).

### Relevo 10 (29-nov, 10.ª sesión, contexto ~260 mil)
- Cigüeñal y pistón y árbol de levas: **cerrados** (aprueban 4,5/4,5).
- **Siguiente: válvulas (fig. 3), preparada.** Hechos: `datos/crypton-valvulas.esqueleto.json`, remapeo desde `nmax-fig3` (92 %; mapa 1-7 iguales, 9→10 tornillo de ajuste, 10→9 tuerca, 16→12 eje; 11, 12, 13, 14, 15, 17, 18, 19 de la NMAX a `x…`: quitarlos) y el arte copiado (`datos/crypton-valvulas-arte.js`). Fase `catalogo` cerrada. Falta: script `relevos/armar_crypton-valvulas.py` y la página.
  - **Lo de la NMAX que no sirve:** 4 válvulas (la Crypton tiene 1 de admisión y 1 de escape: corregir cantidades en las fichas, el remapeo listó 10 «heredado sin respaldo»), VVA (balancín doble, paso 4 de «Cómo funciona», fila «VVA» y `fn3-alta`/`fn3-pin`/`fn3-luz` del SVG), placa y plaquita de los ejes (x12, x17, x18, x19). En la Crypton el balancín 8 es el mismo para admisión y escape (×2): dibujar los dos con `brazo(…,false)` en una sola pieza 8; tornillo 10 y tuerca 9 con `copias [[0,0],[360,0]]`; collar 11 nuevo (×2, «casquillo del balancín», lubricado con aceite de disulfuro de molibdeno, p. 4-19): `buje` en las puntas de los ejes, solo en el despiece.
  - Desarme (encaja con la fig. 4): culata fuera (fig. 1), en el banco: placa del árbol, ejes 12 con sus collares 11 y balancines 8 (marcar admisión/escape) y luego el árbol (fig. 4); válvulas con el compresor 90890-04019 + accesorio 90890-04108: seguros 5, platillo 6, resorte 4, retén 3, asiento 7, válvula (p. 4-21). Antes, prueba de sellado con solvente en los puertos (p. 4-21).
  - Datos (p. 4-18 a 4-27): holgura balancín-eje 0,019–0,034 mm, límite 0,080; eje 9,966–9,976 mm, límite 9,936; juego vástago-guía admisión 0,010–0,037 (límite 0,080) y escape 0,025–0,052 (límite 0,100); ancho del asiento 0,90–1,20 mm, límite 1,6; resorte libre 33,75 mm, límite 32,10, inclinación ≤ 1,5 mm; al armar: vástago y retén con aceite de disulfuro de molibdeno, resorte con el paso mayor hacia arriba, punta del vástago desbarbada con piedra de aceite (p. 4-27). Holgura de válvulas: a los 5.000 km y cada 4.000, en frío y en taller (el cap. 3 no está: el valor va «manual de servicio»).
- Auditoría externa pendiente (`auditoria-pendiente.md`). Sin commit. `esquemas_activo` apagado. No se tocó nada de la NMAX.

### 11.ª sesión (29-nov): válvulas y transmisión del Crypton

| lámina | qué se hizo | revisora (mec. / UX) | medición `--final` | pendientes |
|---|---|---|---|---|
| Crypton · válvulas (fig. 3) — NUEVA | Remapeo de `nmax-fig3` con el arte adaptado: una válvula por lado, sin VVA, balancines 8 ×2 en una sola pieza (`arteBalancines`, con rodillo: el manual p. 4-19 nombra el rodamiento de agujas), tornillo 10 y tuerca 9 con copias, collares 11 (`buje`, solo despiece), leva del contexto con lóbulo. «Cómo funciona»: cerrada, abre, máximo, sin holgura, demasiada holgura (fila «Holgura» en lugar del VVA). Datos p. 4-18 a 4-27 | 1.ª 3,5/4,0 (grave: juego vástago-guía fuera → se cambia la **guía**, p. 4-22) → 12 aplicados; 2.ª **4,5/4,5 (aprueba)** → 8 menores aplicados | APRUEBA 4,93 (tras la 1.ª revisión; después solo textos y la leva del contexto) | valor de la holgura y torque de la tuerca (cap. 3 no está) |
| Crypton · transmisión (fig. 13) — NUEVA, sin hermana | 27 números. Arte propio (`datos/crypton-transmision-arte.js`): caja de lado, secundario arriba y primario abajo, parejas 1.ª-4.ª-3.ª-2.ª en columnas, piezas comunes con `eje:"horizontal"`. «Cómo funciona» con la pareja que trabaja en cada marcha y relación (34:12, 23:17, 23:22). Datos p. 4-67 a 4-71 (placa 7 N·m con traba roscas, soporte del piñón 10 N·m, ejes ≤ 0,08 mm, seguros nuevos, neutro antes de cerrar) | 1.ª 3,5/4,0 (graves: cómo entran 2.ª, 3.ª y 4.ª: el piñón 2 traba 6 o 3; la rueda 16 traba 18 o 17) → 14 aplicados, validador 0/0 | APRUEBA 4,63 (antes de la revisión; después solo textos) | **falta la 2.ª revisión**; dientes laterales del 2 y el 16 sin dibujar (revisora: no se distinguen los que se deslizan); a 360 «Desarmar» no aparece dentro del grupo; confirmar horquillas con la fig. 14 |

**Scripts:** `relevos/armar_crypton-valvulas.py` (de `datos/crypton-valvulas.remap.json` + `.esqueleto.json`) y `relevos/armar_crypton-transmision.py` (del `.esqueleto.json`; corrige los `cat` 2, 7 y 19 que el extractor pegó con la fila anterior). Ambos reaplican sus hallazgos.
**Trampas:** (1) `medir_lamina.py` falló una vez con `KeyError: 'grupos'` porque a 1440 la página se midió como v1 (carga lenta con la CPU ocupada): repetir la medición, no es la lámina. (2) Con `eje:"horizontal"` las `copias` se suman antes de girar: para correr la copia +60 en y, poner `[-60, 0]`. (3) Los números de la transmisión necesitan ≥ 50 unidades entre sí (el encuadre de 770 da 0,4 px por unidad a 360).
**Celular:** las dos pasan la medición a 360/390 (hoja inferior, toques, «Cómo funciona» sin etiquetas montadas tras mover las de la transmisión arriba de y=300); no se alcanzó a mirar a mano en el navegador el dibujo fijo y la barra de pasos.

### Relevo 11 (29-nov, 11.ª sesión, contexto ~285 mil)
- **Primero: 2.ª revisión de la transmisión** (`motor/revision/crypton-transmision.md`, rehacer con `--informe`). Antes, dibujar los dientes laterales (perros) más visibles o un tono distinto en el piñón 2 y la rueda 16 (`eng(...,true)` en el arte) y, si se puede, una flecha ↔. Luego `--final`.
- Mirar a mano a 375 px las dos (válvulas y transmisión): dibujo fijo arriba y barra de pasos, con la preview `estatico` (`/informes_noche/piloto-esquema/motor/crypton-<lámina>.html`).
- **Siguiente lámina:** leva de cambio y horquillas (fig. 14, 12 refs, encaja con la transmisión: horquilla L y R, tambor, palanca selectora; manual p. 4-58/59 y 4-67 a 4-71). Después: eje de cambio y pedal (fig. 15), escape (fig. 7), embrague del arranque (fig. 11), generador (fig. 31).
- Auditoría externa pendiente (`auditoria-pendiente.md`). Sin commit. No se tocó nada de otras motos.

### 12.ª sesión (29-nov): transmisión (2.ª revisión) y leva de cambio y horquillas del Crypton

| lámina | qué se hizo | revisora (mec. / UX) | medición `--final` | pendientes |
|---|---|---|---|---|
| Crypton · transmisión (fig. 13) — 2.ª revisión | Dientes laterales del piñón 2 y la rueda 16 en naranja con flecha ↔ (`eng(...,true)`), y huecos naranja en las caras de 6, 3, 18 y 17 (`eng(...,false,±1)`); fichas 2 y 16 lo nombran. 14 menores aplicados; paso 1: los ejes salen sin quitar la placa (la placa 11 y sus pernos solo para cambiar el cojinete 9) | 2.ª **4,5 / 4,5 sin graves (aprueba)** | APRUEBA 4,85 (tras aplicar todo) | horquillas L/R: ver fig. 14 |
| Crypton · leva de cambio y horquillas (fig. 14) — NUEVA, sin hermana | 12 números. Arte propio (`datos/crypton-cambio-arte.js`), vista de lado como la fig. 13: tambor con dos ranuras abajo, barra guía con las horquillas subiendo hasta los engranajes que se deslizan (contexto punteado de los ejes), segmento en estrella achatada con la palanca de tope y su rodillo a la izquierda, contacto de neutro a la derecha. «Cómo funciona»: tambor desenrollado que sube un paso por marcha, horquillas que se corren, luz N y tope. Desarme: palanca de tope (seguro, arandela, soporte) y segmento por la derecha sin separar el cárter (p. 4-59); barra, horquillas y tambor con el cárter separado (p. 4-67). Datos: tornillo del segmento 12 N·m con traba roscas (p. 4-57/4-60), revisiones p. 4-60 y 4-69 | 1.ª 3,5/4,0 (graves: **la Crypton tiene embrague centrífugo**, nada de «soltar el embrague»; torque del segmento sí estaba en el manual) → 15 aplicados + segmento en estrella y encuadre; 2.ª 4,3/4,4 sin graves → 12 aplicados; 3.ª **4,6/4,5 sin graves (aprueba)** → 2 menores aplicados | APRUEBA 4,93 (tras la 1.ª revisión; después solo textos) | qué horquilla (ref. 11/12 = L/R del manual) va en cada eje: en el dibujo la 11 en el secundario y la 12 en el primario (aproximado declarado) |

**Scripts:** `relevos/armar_crypton-cambio.py` (del `.esqueleto.json`, que ya trae las fichas de `plantillas_ficha.py`; reaplica `datos/crypton-cambio.hallazgos.json`). En `armar_crypton-transmision.py` se cambió «sin soltar el embrague» por «acelerado o de un pisotón» (también vale para la fig. 13).
**Trampas:** (1) Con la CPU al 100 % por otras sesiones, `autocontrol.py --final` corta a los 400 s y `medir_lamina.py` falla con `KeyError: 'grupos'` o deja la captura en negro: correr `medir_lamina.py <pagina> --ojo … --captura … --final` directo y repetir. (2) En celular el panel de «Cómo funciona» (`#fnCorte`) baja a y≈302: el dibujo de la izquierda tiene que quedar por encima de y=290. (3) Etiquetas que se mueven con un `transform` (las marchas del tambor) cuentan como montadas aunque estén recortadas por un `clipPath`: ocultar con `display:none` las que salen de la ventana.

### Relevo 12 (29-nov, 12.ª sesión, contexto ~170 mil)
- Transmisión (fig. 13) y leva de cambio y horquillas (fig. 14): **cerradas** (aprueban). Válvulas, levas, cigüeñal, cárter y bomba de aceite: cerradas antes.
- **Siguiente: eje de cambio y pedal (fig. 15)**, sin hermana; encaja con la fig. 14 (el eje de cambio empuja el segmento; la palanca de tope y su soporte ya están en la 14). Manual p. 4-57 a 4-60 (orden: barra guía, arandela y resorte de la guía de cambio; eje de cambio con su resorte y palanca; trinquete, guía y pasador; sello de aceite; pedal 12 N·m y 23 N·m según la tabla de p. 4-57; comprobar eje de cambio doblado y resorte). Empezar con `esqueleto_v2.py crypton-bf24 15 crypton-eje-cambio --intervalos yamaha_crypton_fi_115`. Recordar: **embrague centrífugo** (el pedal se pisa sin manigueta).
- Después: escape (fig. 7), embrague del arranque (fig. 11), generador (fig. 31).
- Auditoría externa pendiente (`auditoria-pendiente.md`). Sin commit. No se tocó nada de otras motos.

### 13.ª sesión (30-nov, ~01:15-01:55): eje de cambio y pedal del Crypton (fig. 15) — CERRADA
- Hecho: `datos/crypton-eje-cambio.json`, `-arte.js`, página `crypton-eje-cambio.html`; script `relevos/armar_crypton-eje-cambio.py` (del `.esqueleto.json`; reaplica `datos/crypton-eje-cambio.hallazgos.json`, 19 hallazgos). 25 números, 6 grupos, 6 pasos según el manual (p. 4-56 a 4-60), desembrague p. 4-50 (16 = brazo de desembrague, 17 = tornillo de ajuste de la liberación del embrague).
- Medición final (3.ª): **APRUEBA 4,8**, sin bloqueantes. Queda el aviso «Desarmar fuera de pantalla al entrar a un grupo (1024/1280)», que es del motor.
- Revisiones: 1.ª 3,8/4,2 (sin graves, aplicada); 2.ª 3,5/3,4 (solo por la compuerta: la medición decía NO APRUEBA por la marca «Anillo y tuerca» a 390, ya corregida; textos aplicados).
- **Falta:** la 3.ª revisión se lanzó y no alcanzó a volver (límite de uso). La coordinadora: volver a lanzar la revisora con `motor/revision/crypton-eje-cambio.md`, aplicar con `aplicar_hallazgos.py crypton-eje-cambio integrada <json>`, `--rapido` y, si da ≥ 4,5/4,5 sin graves, cerrar (`armar_un_archivo.py`, métricas e informe, nota en `cambios.md`).
- **Para la fig. 14 (aparte):** su ref. 7 es SHIFT LEVER ASSY en el catálogo, pero la lámina la llama «palanca de tope»; la palanca de tope real es la ref. 7 de la fig. 15. Corregir el nombre en la fig. 14.
- Pendientes en el JSON: ajuste del desembrague (cap. 3, falta en la copia del manual); torques del tope del resorte y de la contratuerca sin dato. Sin commit.
- **Cierre (30-nov, tras el límite):** 3.ª revisión **4,6/4,5 sin graves**, 5 hallazgos aplicados y nota de los dos órdenes del manual en «Fuentes»; `--rapido` 0 errores; archivo único `prueba-crypton-eje-cambio.html`; métricas, informe y nota en `cambios.md`. Queda menor: encuadre con vacío abajo a 1280 (no se tocó para no repetir la medición).
- **Fig. 14 ref. 7 — NO se renombró, a propósito:** no es solo el nombre. En la fig. 14 la ficha, el paso 1, «Cómo funciona» (paso 4), la cadena 3 y la certeza CTOP (p. 4-60) describen una palanca de tope con rodillo; si solo se cambia a «Palanca de cambio» (SHIFT LEVER ASSY + resorte de torsión, que según la tabla p. 4-57 sale junto al eje), el texto contradice el nombre. Hace falta una ronda propia de la fig. 14: decidir con el manual qué hace la palanca de cambio (la que el eje mueve, p. 4-58 paso 4-5), reescribir ficha 7/8, paso 1, «Cómo funciona» y cadena, y pasar revisora. La palanca de tope con rodillo es la ref. 7 de la fig. 15.

### 14.ª sesión (12-dic): eje de cambio y pedal (fig. 15) — 4.ª y 5.ª revisión
- 4.ª revisión 4,7/4,6 (7 menores aplicados: condición de aceite y tapa al paso 3, ficha 16, cinta en el estriado, dos eslabones, ficha 9); 5.ª 4,7/4,7 sin graves, sus 3 menores aplicados (guía antes que su pasador, drenar antes del paso 2, empuje axial del cojinete 11), que según la revisora eran lo único entre 4,7 y 4,8. `--rapido` 0 errores; `prueba-crypton-eje-cambio.html` rehecho; explicación en métricas. Corregido también «eje de cambio (1)» → enlace en la ficha 16 (JSON y `.hallazgos.json`).
- Queda menor (a mano, del motor): la captura vieja decía «7 pasos» y el desarme tiene 6; comprobar el contador en la próxima medición. La fig. 14 ref. 7 sigue pendiente de su ronda propia (ver arriba). Sin commit.
