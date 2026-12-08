# XTZ 125 con textura (7-dic-2026)

Camino B, ficha `ficha-xtz125.json` (copia en `fichas/xtz125.json`). Publicada en `xtz125_textura1.glb?v=1&meshopt=1` (clave `xtz[ _-]*125`), 1,36 MB, validate sin errores. Sin commit.

- Dos tonos: azul pintable y tapas laterales blancas de la textura. La pintura va **por color** (`pintura.sat` [0,42, 2], `luz` [0,08, 2]) y sin `con_pintura`: así el blanco, las letras oscuras y el gris del sillín quedan de la textura. Truco nuevo para motos de dos tonos donde el segundo tono es plástico fijo.
- La cinta azul de las tapas blancas queda azul al repintar (manchas pequeñas, `area_min_cm2` 40).
- Rines de radios marcados como anillo plateado (`luz` > 0,3); sillín gris (`tono` #5a5c60).
- Hoja: `colores.jpg`.

Queda: la franja roja del gráfico del tanque se repinta con la carrocería (es saturada como el azul).

## Velocidad (7-dic, moto 56, 375 px/4G fría, CPU al 75 % por otras sesiones)
| | 3D listo | LCP | red (KB) |
|---|---|---|---|
| antes (`?modelo3d=tripo`) | 17,7 s | 4,2 s | 3.538 |
| textura | 18,0 s | 4,8 s | 3.558 |
| MT-03 con textura (control) | 20,5 s | 5,4 s | 3.652 |
Sin regresión: GLB de 1,36 MB contra 1,37 MB. Una primera corrida dio 25,6 s contra 13,7 s; al repetir intercalado se igualó (era la carga de la CPU).
