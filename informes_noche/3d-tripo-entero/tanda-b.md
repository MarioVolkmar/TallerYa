# Tanda B: 3D «modelo completo» desde Tripo de una malla (28-nov-2026)

Se usó el método de `metodo.md` (piloto CB 125F). Las 5 están en el catálogo y en el visor del localhost
(`MODELOS_TRIPO`, `?v=1`). Tienen pre-etiquetas en `/garaje/etiquetar-3d/modelo-3d-despiece-<moto>/` (las 5 responden 200 con staff).
Las pruebas `garaje` sin las lentas pasan (293). No hay commit.

| Moto | Partes | GLB | Revisión | Qué quedó | Vale la pena mejorar |
|---|---|---|---|---|---|
| **Hero Hunk 150** (`hunk150`) | 37 | 0,98 MB | 2 fallas leves | Es la mejor de la tanda. Llantas 9 y 12 mm fuera de redondas. El disco delantero de Tripo viene incompleto y queda fijo. Hay un guardabarros delantero pegado a la llanta, separado por ancho. | Poco: revisar las etiquetas en la página y listo. |
| **Hero Hunk 125R** (`hunk125r`) | 37 | 0,94 MB | 3 fallas leves | Llantas 13 y 22 mm fuera de redondas y rin trasero corrido 7 mm. El disco delantero queda fijo (incompleto). El stop es toda la cara trasera del colín. | Poco: mirar de cerca el stop y la colita. |
| **Suzuki Gixxer 150** (`gixxer150`) | 37 | 0,97 MB | 3 fallas | Las ruedas giran con el eje inclinado unos 3,7° (cabecean un poco). La llanta trasera se sale 15 mm de redonda. Lo demás está bien. | Medio: si al girar se nota el cabeceo, pedir otra versión de Tripo. |
| **Yamaha FZ 2.0** (`fz20`) | 37 | 0,99 MB | 7 fallas (ruedas) | Tripo la entregó girada 17° (se enderezó entera, sin deformarla). La llanta trasera está achatada arriba y es ovalada, y las dos ruedas vienen torcidas unos 2-3° entre sí. Al girar, la trasera se ve deforme. La carrocería está bien. | **Sí**: la rueda trasera. Pedir a Tripo otra generación o dejar las ruedas quietas. |
| **Suzuki GN 125** (`gn125`) | 36 | 1,00 MB | 6 fallas (rueda delantera) | Venía girada 11° (se enderezó). Tripo fundió la parte de arriba de la llanta delantera con el guardabarros, y esa parte se cortó como guardabarros cromado: la llanta queda como una «C» y gira con un hueco. El bulto del tanque y de las tapas quedó tal cual, como pidió el usuario. Cromos en guardabarros, farola, manubrio, escape, parrilla y amortiguadores. | **Sí**: la rueda delantera (otra generación de Tripo) o aceptarla quieta. |

Comunes a las 5 (como en el piloto):
- Las pre-etiquetas son una pieza por parte. Los colores que pidieron las fotos van con `forzar` en `moto-3d-blender/fichas/<moto>.json`: motor y escape oscuros, mordaza oscura y cromos de la GN.
- Los rines toman su color de Personalizar: el `forzar` no aplica a las ruedas.
- No hay calcas de fábrica ni internos (Rayos X).

## Archivos
- Copias: `FOTOS_MODELADO_TRIPO/<carpeta>/modelo-3d-*.glb`, con fotos en `referencia/` (lateral_der y tres_cuartos).
- Fichas de corte: `.claude/skills/moto-3d-tripo/scripts/fichas/{fz20,gixxer150,gn125,hunk125r,hunk150}.py`.
- Fichas de armado: `.claude/skills/moto-3d-blender/fichas/<moto>.json`.
- Despiezados (solo local): `privado/tripo/<moto>/modelo-3d-despiece-<moto>.glb`. Etiquetas: `garaje/etiquetas_3d/modelo-3d-despiece-<moto>.json`.
- Visor: `garaje/static/garaje/modelos/<moto>_tripo1.glb`. Resumen y captura: `informes_noche/3d-tripo-entero/<moto>/{resumen,visor}.png`.
- Motos de prueba en la base local, de `usuario@prueba.com`: pk 74 (FZ 2.0), 75 (Gixxer), 76 (GN), 77 (Hunk 125R) y 78 (Hunk 150).

## Para quien siga
- **Preparar**: FZ con giro 73.2 y GN con giro 79 (Tripo las entregó giradas en planta); las demás con giro 90.
  Para hallar el giro: con la moto parada, la huella de las dos llantas en el piso debe quedar en z≈0.
- **Guardabarros pegado a la llanta** (Hunk 150): abajo la llanta no pasa de |z| 0,05. Arriba, lo que pasa de ahí es guardabarros.
  Se pone una regla antes de la llanta con `banda(az, 0.052, 0.12)` y `y > eje + 0.05`.
- Si el usuario corrige etiquetas, se corre solo el armado (`correr.py ... fichas/<moto>.json`). Volver a correr `despiezar.py` sobreescribe las etiquetas.
