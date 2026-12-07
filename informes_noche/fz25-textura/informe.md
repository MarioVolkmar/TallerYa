# FZ25 «textura pintable» (4-dic-2026)

Fuente: `privado/tripo/fz25/FZ25-3d-texturas4k.glb`. Una malla de 296 mil triángulos y una imagen de 4096 px («black_motorcycle»). Es una FZ25: negra, con rines dorados, calcas rojo y amarillo en las tapas del tanque y stop alargado. Salida: `garaje/static/garaje/modelos/fz25_textura1.glb` (1,25 MB; 1,06 MB en gzip) con su línea `"fz[ _-]*25"` en `MODELOS_TEXTURA` (`?v=2&meshopt=1`). `fz25_tripo.glb` no se tocó: sale con `?modelo3d=tripo`. Ficha: `ficha-fz25.json`, aquí al lado (no se puede escribir en `.claude/`).

## Métricas contra la MT-03
| | MT-03 (3-dic) | FZ25 (hoy) |
|---|---|---|
| Minutos hasta la última armada | 44 en total | 25 (03:24 → 03:49) |
| Minutos hasta las capturas finales | 44 | 29 |
| Armadas | 4 | 2 |
| Hojas de zonas | 9 | 5 (9-101 s; la CPU estaba compartida) |
| Segundos por armada | 176, 327, 110, 121 | 52, 240 (CPU compartida) |
| Peso | 1,39 MB | 1,25 MB |
| Rondas de corrección del usuario | 4 (sillín, rines, guardafango, farola) | 0 por ahora |

Tokens: la herramienta solo da totales por día (12-04: de 156 M a 178 M, sumando todas las sesiones). Esta sesión usó unos 130 mil de contexto.

## Revisión (visor real, `/garaje/ver-3d/18/`)
- `colores.jpg`: roja (rines claros, sillín café, mate), blanca (rines azules, sillín rojo) y negra (rines plateados, sillín gris). Cada una en 4 ángulos, más de cerca sillín y faro; los rines se ven en los 4 ángulos. La pintura cambia pareja en tanque, tapas, tapa lateral, colín y el guardafango entero. Las calcas de las tapas se quedan. En la blanca no quedan grietas ni franjas negras.
- `luces-rayos.jpg`: de noche encienden el faro con su haz, los cocuyos y el stop rojo. Rayos X muestra las piezas internas de `fz25_tripo.glb`.
- `antes-despues.jpg`: arriba el modelo liso anterior, abajo el de textura.
- Duke, NMAX, MT-03, Aerox y `fz25_tripo.glb` salen byte a byte iguales (md5).
- Lo que sigue abierto: la placa amarilla viene horneada en la textura de Tripo. El faro tiene volumen, pero tiene que verlo el usuario.

## Ronda 2: recortes del sillín (pedido del usuario, v=3)
El usuario la aprobó, pero marcó tres fallas en el sillín. `sillin-antes-despues.jpg` compara la v2 con la v3 en azul con sillín gris: los dos lados de cerca y la vista desde atrás.
- **Franja gris bajo el borde del sillín (ambos lados):** el `arriba` llegaba a z 0,25 y se comía el borde de arriba del carenado. Ahora sigue la silueta medida en la hoja: z 0,04 en la punta, 0,12 en x −0,2, 0,162 en x −0,42. El trasero va de 0,185 a 0,09. El `lado` sigue el borde de abajo real (0,762-0,81).
- **Muesca gris bajo el escalón al sillín de atrás:** era una franja sin zona. Se cubre con `con_pintura` «bajo el escalón del sillín» (lado x −0,40…−0,57, y 0,77-0,868). Además, el techo de la tapa lateral sube a y 0,85: `sin_pintura` le devuelve al sillín lo suyo.
- **Parche gris sobre el tanque en la punta del sillín:** el sillín empezaba en x −0,065. Ahora empieza en −0,13/−0,135, y la cuña tanque-sillín pasa a x −0,15…−0,02.
- 1 armada más (1,25 MB). `MODELOS_TEXTURA` queda en `?v=3`. Las otras motos y `fz25_tripo.glb` salen byte a byte iguales (md5). La ficha de aquí al lado ya es la v3.

**Regla nueva (corrige la regla 1 de abajo):** con el sillín repetido en `sin_pintura`, el `arriba` y el borde de abajo del `lado` deben seguir la silueta real del sillín, no ser holgados. Solo puede sobrar el lado que no corta nada (el techo del `lado`). Si el `arriba` es holgado, el sillín se come el carenado. Toda franja entre el sillín y la pintura (el escalón, la punta sobre el tanque) se cubre con `con_pintura` y no se le deja al sillín.

## Ronda 3: flancos del sillín delantero (v=4)
El usuario vio que en la v3 el flanco del cojín, desde la tapa hasta el carenado, salía azul con arrugas. Causa: el `arriba` de la v3 se midió en el borde de la tapa del sillín (z 0,145-0,162). Pero el cojín se abre hacia afuera, y su borde real es el contorno oscuro que se ve desde arriba, unos 3 cm más afuera. El `arriba` del piloto pasó a z 0,055 (punta), 0,10, 0,15, 0,178 y 0,192 (x −0,13…−0,46). El `lado` no cambió: su borde de abajo ya separaba el carenado. `sillin-flancos-antes-despues.jpg` compara v3 y v4 (los dos lados en 3/4 trasero alto y desde atrás): el flanco queda gris hasta el carenado, el carenado sigue azul y la punta sobre el tanque sigue limpia. 1 armada (1,25 MB). Las otras motos salen byte a byte iguales (md5). La ficha de aquí al lado ya es la v4.

**Regla:** el `arriba` del sillín se traza en el contorno exterior del cojín (la línea oscura donde arranca el carenado en la hoja desde arriba), no en el borde de la tapa. Para comprobarlo, en la hoja no debe quedar banda roja entre el verde y ese contorno.

## Ronda 4: borde de abajo del cojín (v=5)
El usuario seguía viendo azul la parte de abajo del flanco del cojín. La hoja ampliada del sillín (`ANCHO=880 RECORTES="der,-0.52,-0.05,0.7,0.9"`) muestra la causa: el cojín baja hasta la costura oscura, en y ≈ 0,72 bajo el centro (0,74 en la punta y 0,835 en el escalón), y el borde de abajo del `lado` estaba en 0,76-0,81. Ahora el `lado` sigue esa costura y el `arriba` llega a z 0,21-0,225, porque el flanco se abre al bajar. La banda en relieve que corre bajo la costura sigue como carenado. `sillin-v5-antes-despues.jpg` compara v4 y v5 (los dos lados y desde atrás). 1 armada (1,25 MB). Las otras motos salen byte a byte iguales (md5). La ficha es la v5.

**Regla:** el borde de abajo del sillín se mide en una hoja ampliada solo del sillín (`RECORTES` en `der`/`izq` con unos 0,5 × 0,2 m), donde se ve la costura entre el cojín y el carenado. En la hoja entera, el flanco del cojín se confunde con el carenado.

## Ronda 5: banda bajo el flanco y agarraderas (v=6)
- **Sillín:** junto al escalón quedaba azul la banda en relieve que corre bajo el flanco. Es parte del cojín, entre las dos líneas oscuras de la hoja ampliada. El borde de abajo baja a la segunda línea: (−0,48; 0,82), (−0,44; 0,79), (−0,40; 0,766), (−0,35; 0,745) y (−0,30; 0,733). Esto contradice la ronda 4, que la dejaba como carenado.
- **Stop:** pintaba como stop las agarraderas de la cola (tiras plateadas en U alrededor del sillín trasero). Según las fotos de fábrica, el stop es solo la lámpara central. Ahora `stop.stop` es una caja x −1,0…−0,75, y 0,85-0,915, |z| < 0,064, con la misma caja en `sin_pintura`. Las agarraderas son `metal.agarraderas` (el mismo polígono de antes, |z| ≥ 0,06, plateado y sin luz).
- `sillin-stop-v6-antes-despues.jpg` compara v5 y v6 de noche con luces; `sillin-v6-dia.png` muestra la v6 de día (los dos lados y desde atrás). 1 armada (1,26 MB). Las otras motos salen byte a byte iguales (md5). La ficha es la v6.

**Reglas:** (1) La lente del stop se mide en la vista `atras` ampliada y en la foto de fábrica desde atrás. Lo plateado o claro que la rodea (agarraderas, molduras) es `metal.*`, no stop: con `luz` alta se confunden. (2) Si hay dos líneas oscuras bajo el flanco del sillín, la de abajo es el borde del cojín.

## Ronda 6: lente del stop y placa de TallerYa (v=7)
- **Stop:** en la v6 la caja (|z| < 0,064, y ≥ 0,85) dejaba un borde blanco de lente alrededor del rojo. Ahora cubre la lente entera, medida en la vista `atras` ampliada: |z| ≤ 0,093, y 0,84-0,918, x < −0,812 (para no comerse el sillín trasero). Va también en `sin_pintura`. Las agarraderas empiezan en |z| ≥ 0,095.
- **Placa:** la placa de Tripo («KTM 34E») sale con `quitar` (caja x −1,03…−0,93, y 0,60-0,725, |z| ≤ 0,125: 707 triángulos), a pedido del usuario. La placa de TallerYa queda en su sitio: `placa.c` [−0,976; 0,67; 0], `incl` −0,33 (la inclinación de la placa de Tripo: de (−0,955; 0,73) a (−0,995; 0,615)).
- `stop-placa-v7-antes-despues.jpg` compara v6 y v7 (desde atrás, 3/4 de la cola y el sillín de día). 1 armada (1,24 MB). Las otras motos salen byte a byte iguales (md5). La ficha es la v7.

**Regla:** si el Tripo trae placa horneada, quitarla con `quitar` y poner `placa` en su centro y con su inclinación, desde la primera ficha. Medirla en `atras` (ancho y alto) e `izq` (inclinación).

## Ronda 7: flanco izquierdo y centro de la agarradera (v=8)
- **Sillín:** el lado izquierdo (+z en la ficha) seguía con una banda azul bajo el flanco. La malla de Tripo no es simétrica: de ese lado el cojín se abre más. Se sumó una zona `asiento` solo para `z` > 0, con el mismo `lado` y el `arriba` hasta z 0,25 (0,09 en la punta). También va en `sin_pintura`.
- **Stop:** desde arriba, el centro de la U de las agarraderas, detrás del sillín trasero, salía rojo. El stop baja a y ≤ 0,902, y se sumó `metal.agarraderas` para el centro (x −0,95…−0,79, y 0,902-0,95, |z| < 0,1, `luz` ≥ 0,45).
- `sillin-stop-v8-antes-despues.jpg` compara v7 y v8 (los dos lados de cerca y la cola desde atrás arriba). 1 armada (1,25 MB). Las otras motos salen byte a byte iguales (md5). La ficha es la v8. Aquí al lado están las copias usadas de `correr.py` (con `FICHA`) y `capturar.py` (con `CORREO` y `QS`).

**Regla:** antes de usar `ambos` en el sillín, revisar los dos lados en la hoja (`izq` y `der` ampliadas): Tripo puede salir asimétrico, y entonces va una zona por lado con `z`.

## Reglas cortas que faltan en la skill (las aplica el coordinador en `sin-etiquetas.md`)
1. **El campo mayor gana, no la última zona.** Pintura y zonas compiten por distancia al borde: la pintura vale hasta 0,02 y un sillín angosto vale menos en sus bordes. Por eso los polígonos del sillín se repiten en `sin_pintura`, para que la pintura no se cuele al alisar. Solo el techo del `lado` va holgado (y = 0,95-1,0); el `arriba` sigue la silueta real (ver la ronda 2: holgado, se come el carenado).
2. **Moto de fábrica negra:** `pintura.luz` [3,4] y todo por polígonos de `con_pintura` (tanque y tapas, tapa lateral, colín, guardafango), igual que la blanca. Sumar `"claroscuro": 0.6`: si no, al repintar de blanco el tanque sale con los reflejos del negro horneados (manchas grises).
3. **Frente de las tapas del tanque junto al faro:** el polígono de `lado` lo corta y deja franjas negras dentadas. Se arregla con una zona aparte `az` ≥ 0,125 (por fuera de las barras de la horquilla) e `y` ≤ 0,89 (por debajo de los tallos de las direccionales).
4. **Cuña entre tanque y sillín:** se cubre con una caja `x` en `con_pintura`. `sin_pintura`, que va después, devuelve al sillín lo que le toca.
5. **Lente del faro y cocuyos:** usar polígonos de `frente` con `ambos`, más `z` para el lado. El faro va abajo y el cocuyo es la franja de arriba de la misma lente. `luz` como filtro en lentes no sirve: dejó retazos.
6. **Leer bien la escala de la hoja** antes de dibujar. En la 1.ª ficha puse el faro en x 0,75 cuando estaba en 0,62-0,72: costó una hoja.
7. **Pedido al código** (`correr.py`): que acepte la ficha por una variable `FICHA=<ruta>`. Las sesiones laterales no pueden escribir en `fichas/`; aquí se usó una copia de `correr.py` en el scratchpad.
8. **Capturas sin moto de prueba de esa línea:** usar la página staff `/garaje/ver-3d/<pk de la línea>/` con `capturar.py`. Hacen falta dos cosas: pasar `ver-3d/18` como pk y una sesión de `admin@prueba.com` (`capturar.py` usa `usuario@prueba.com`, que no es staff). Los colores se cambian por `PRE` con `TallerYa3D.aplicar({color, color_secundario, estilo: {asiento, acabado}, calcas: []})`, sin tocar la base. Para `capturar.py` convendría la variable `CORREO` y `QS` (está en la copia del scratchpad).
