# NKD 125 con textura (7-dic-2026)

Camino B (sin etiquetas), ficha `ficha-nkd.json` (copia en `.claude/skills/moto-3d-textura/fichas/nkd125.json`).
Publicada en `garaje/static/garaje/modelos/nkd125_textura1.glb` con `nkd` en `MODELOS_TEXTURA` (`?v=2&meshopt=1`), 1,18 MB, 54 mil vértices, validate sin errores. Sin commit.

- Fuente: `privado/tripo/nkd125/NKD125-3d-textura4k.glb` (89 mil triángulos, 4K, moto blanca). `ratio` 0,7.
- Pintura: tanque (polígono `lado` con `ajustar_mm` 6) y guardafango delantero (radio de la rueda). Barras de la horquilla blancas de la textura (no se pintan).
- Calca verde y letras oscuras del tanque: `calcas_texel` con `naranja` #cae234 (medido en la textura) y `luz_max` 0,2. Con la zona `calca.tanque` por `sat` la calca se perdía (quedaba pintada).
- Sillín por polígonos `lado` + `arriba`; faro redondo (polígono de frente, domo 0,6); stop gris con `tinte`; direccionales traseras transparentes (y 0,74-0,82).
- Hoja: `colores.jpg` (fábrica blanca, roja con rin dorado y sillín café, azul metalizada).

Queda: la calca del lado izquierdo del tanque sale algo más pequeña que en la foto (es la textura de Tripo).
