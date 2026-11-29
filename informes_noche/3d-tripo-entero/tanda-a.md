# Tanda A: 3D «modelo completo» desde Tripo de una malla (28-nov-2026)

Método de `metodo.md` (piloto CB 125F). Las 5 motos existen en el catálogo, quedaron en el visor (`MODELOS_TRIPO` de
`glb.js`, `?v=1`) y pre-etiquetadas en `/garaje/etiquetar-3d/modelo-3d-despiece-<moto>/` (las 5 responden 200 con staff).
Se hizo una ronda por moto (de 2 posibles). No hay commit. Las pruebas del garaje sin las lentas pasan (293).
Imagen-resumen de cada una: `informes_noche/3d-tripo-entero/<moto>/resumen.png`.

## Tabla para decidir

| Moto | Partes | Peso | Revisión | Qué quedó bien | Qué vale la pena mejorar | ¿Mejorar? |
|---|---|---|---|---|---|---|
| Suzuki Best 125 (`best125`) | 37 | 0,90 MB | 2 fallas | Silueta fiel, llantas redondas (5 mm), luces (faro ancho en la cubierta del manubrio, stop con direccionales a los lados), escape cromado, guardabarros delantero | Los rines de rayos no son de revolución: Tripo dejó un hueco de 15° en el aro delantero (giran igual). Las direccionales delanteras salieron de las esquinas de la cubierta y conviene mirarlas con la foto. Faltan las calcas naranja. | Baja: solo etiquetas |
| Yamaha Crypton FI 115 (`crypton115`) | 36 | 0,95 MB | 7 fallas | Carrocería y luces bien. Tripo la entregó girada 33° en planta y se enderezó | **Ruedas**: las dos llantas traen un tramo aplanado bajo el guardabarros, y Tripo dejó las ruedas torcidas entre sí (la delantera unos 2-3° en planta, la trasera inclinada), así que cabecean al girar. Con un giro de toda la moto no se arregla, y enderezar cada rueda cambiaría la geometría (lo prohíbe la regla). Tampoco salió una mordaza separada. | **Alta**: regenerar en Tripo o autorizar enderezar las ruedas |
| Honda Dio 110 (`dio110`) | 30 | 0,83 MB | 3 fallas | Escudo, faro en la «V» del escudo, cola con stop y direccionales, piso, motor y CVT, escape | Las ruedas vienen torcidas unos 2° (delantera) y 3,6° (trasera), y la trasera está 14 mm fuera de redondo: cabecean un poco. Sin amortiguador separado. | Media |
| Suzuki DR 150 (`dr150`) | 33 | 0,95 MB | 3 fallas | Tripo la dejó inclinada 8,6° (apoyada en el gato) y corrida 15 cm: se enderezó y centró con un giro rígido de todo el modelo. Ruedas planas, máscara, tanque, aletas y luces bien | Los rines de rayos no son de revolución. La llanta trasera está 26 mm fuera de redondo (le falta tramo arriba). **No hay un silenciador reconocible**: el tubo queda dentro del motor y el chasis. Motor negro forzado (`@oscuro`) como en las fotos. Faltan las calcas doradas. | Media |
| KTM Duke 200 (`duke200`) | 33 | 0,93 MB | 2 fallas | Llantas redondas (6 mm), discos que giran (delantero a la izquierda, trasero a la derecha), máscara y faro, cola, brazo del portaplaca con direccionales | Tripo la paró sobre dos placas planas (una bajo cada rueda): quedaron como parte aparte pre-etiquetada «basura» y el usuario decide. Los rines no tienen aro, solo brazos (falla de revolución; giran igual). El naranja de rines, chasis y basculante no existe como material del visor: hay que pintarlo en etiquetas o agregar el acabado. | Media (el color) |

**Orden sugerido para revisar**: Crypton (las ruedas se notan al girar), DR 150 (escape), Dio, Duke (color) y Best.

## Archivos (sin commit)
- Copias de Tripo: `FOTOS_MODELADO_TRIPO/<carpeta>/modelo-3d-*.glb` y fotos en `referencia/` (`lateral_der.png`
  se espejó cuando la foto miraba a la izquierda, `tres_cuartos.png`).
- Fichas de corte: `.claude/skills/moto-3d-tripo/scripts/fichas/{best125,crypton115,dio110,dr150,duke200}.py`.
- Despiezados (solo local): `privado/tripo/<moto>/modelo-3d-despiece-<moto>.glb`. Pre-etiquetas: `garaje/etiquetas_3d/modelo-3d-despiece-<moto>.json`.
- Fichas de armado: `.claude/skills/moto-3d-blender/fichas/<moto>.json` (+ `.armado.json`). GLB: `garaje/static/garaje/modelos/<moto>_tripo1.glb`.
- `glb.js`: claves `best[ _-]*125`, `crypton`, `dio[ _-]*110`, `dr[ _-]*150`, `duke[ _-]*200` (comprobado que no chocan con RC 200 ni CB 125F).

## Trampas nuevas para el método (sumar a `metodo.md` si se adoptan)
- **Tripo no siempre deja la moto derecha.** Pasó con la Crypton (girada 33° en planta: `preparar.py` con el giro sacado
  de las huellas, 56,63), con la DR 150 (inclinada 8,6° y corrida en z: se centró en z y se giró en x, una rotación
  rígida de todo el modelo, `herramientas_tanda_a/nivelar.py`) y con la Duke 200 (placas bajo las ruedas que corren el centro
  de las huellas: `preparar.py` con 1,218 para que los ejes queden a 1,367).
  Conviene revisar después de `preparar.py` el centro en z por altura y la normal de cada llanta.
- Si las dos ruedas están torcidas en sentidos distintos, ningún giro de toda la moto las endereza. Queda como falla de
  la revisión, salvo que el usuario autorice enderezar cada rueda.
- Rines de rayos o sin aro: la prueba «de revolución» del rin falla aunque la rueda esté bien. Es la misma falla en la
  Best, la DR y la Duke, y no se nota al girar.
- Para no tener que llevar a mano los números de parte del armado: `herramientas_tanda_a/armar_json.py` arma la ficha de
  `moto-3d-blender` leyendo el log de `despiezar.py`. Ahí también están `prep.sh`, `perfil.py` (radios de llanta y rin),
  `zona.py` (caja de una selección) y `sectores.py`. Se podrían pasar a la skill; las rutas del scratchpad hay que ajustarlas.
- Ojo: volver a correr `despiezar.py` SOBREESCRIBE las etiquetas que el usuario haya corregido.
