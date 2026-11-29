# Tanda C: 3D «modelo completo» desde Tripo de una malla (28-nov-2026)

Método: `metodo.md` (piloto CB 125F). Una moto por vez y 2 rondas por moto. Sin commit.
Cada moto tiene: su copia en `FOTOS_MODELADO_TRIPO/<carpeta>/` con `referencia/` (lateral_der y tres_cuartos), la ficha de corte
`moto-3d-tripo/scripts/fichas/<moto>.py`, el despiece local `privado/tripo/<moto>/`, las pre-etiquetas
`garaje/etiquetas_3d/modelo-3d-despiece-<moto>.json` (la página `/garaje/etiquetar-3d/modelo-3d-despiece-<moto>/` responde 200 con staff),
la ficha de armado `moto-3d-blender/fichas/<moto>.json`, el GLB `garaje/static/garaje/modelos/<moto>_tripo1.glb` en `MODELOS_TRIPO` (`?v=1`)
y la imagen-resumen `informes_noche/3d-tripo-entero/<moto>/resumen.png`. Las pruebas del garaje sin las lentas pasan (293).
Para mirarlas en el visor hay motos de `usuario@prueba.com`: pk 79 (RC 200), 80 (Raider 125), 81 (Wave 110S) y 82 (XR 150L).

**TVS Raider 160: no está en el catálogo** (solo existe la Raider 125). Encargada aparte a una sesión nueva: catálogo + 3D (relevo en las notas compartidas, `relevo-raider160.md`).

| Moto | Qué quedó | Revisión automática | Vale la pena mejorar |
|---|---|---|---|
| **KTM RC 200** (`ktmrc200`) | 37 partes, 0,93 MB, 67 mil triángulos. Luces: faro, stop y 4 direccionales (las delanteras son el frente de los espejos, como en la RC 2022+). Carenado frontal y lateral separados. Nariz forzada a negro brillante (en la foto es negra). | 2 fallas: llantas achatadas por Tripo (16 mm adelante, arriba-adelante; 11 mm atrás). El disco trasero queda fijo porque Tripo lo dejó incompleto. | **Sí, en color**: en la foto los rines son naranja y en el modelo salen grises (el visor no tiene color de rin por línea), y faltan las calcas naranja del carenado. La forma está bien. |
| **TVS Raider 125** (`raider125`) | 36 partes, 0,97 MB. Faro, stop y 4 direccionales. Motor forzado a oscuro y escape en metal (silenciador cromado). | 4 fallas, todas de la geometría de Tripo: llantas ladeadas 2-3° respecto a su rin (cabecean un poco al girar), llanta delantera achatada 15 mm y rin delantero que no es de revolución. | **Mirar las ruedas girando**. Si el cabeceo se nota, la salida es regenerar en Tripo, porque la geometría no se toca. La agarradera quedó con el colín (sale del color de la moto, en la foto es negra): corregir en la página de etiquetas. |
| **Honda Wave 110S** (`wave110s`) | 35 partes, 0,85 MB. Faro en el cubre manubrio, direccionales delanteras en el frente y traseras redondas bajo la cola, stop. Escudo y piso forzados a negro brillante y mordaza a rojo (fotos). | 1 falla, esperada: el rin trasero se dejó fijo, fuera de la rueda, porque a Tripo le falta el aro de arriba (45-120°). Girando se veía el hueco dar vueltas. Llantas muy redondas (3 y 5 mm). | **Poco**. Es la mejor de la tanda. Si el usuario la quiere blanca y negra como la foto, falta separar el negro del frente y del carenado: en la página de etiquetas, con dos acabados. |
| **Honda XR 150L** (`xr150l`) | 36 partes, 0,93 MB. Faro, stop y 4 direccionales con tallo, parrilla trasera aparte, rines de rayos. | 2 fallas, esperadas en rines de rayos: el chequeo «de revolución» cuenta los rayos (no tienen hueco). Llantas redondas (6 y 4 mm). | **Poco**. Revisar en la página si la farola y la cola deben ir negras o del color de la moto (en la foto la farola es negra y la cola roja). |

## Notas para quien siga
- `m.rueda` de la ficha usa solo la mitad de abajo de la llanta y Tripo la entrega aplanada abajo: en la RC, la Raider y la Wave daba
  un centro alto o un radio errado. Se puso el centro a mano con un ajuste de la vuelta entera sin los sectores del guardabarros
  (scripts `circulo.py`, `sectores.py`, `perfil3.py`, `rpico.py`, `sect_parte.py` y `normal_llanta.py` copiados a `herramientas/` de esta carpeta).
- El lado de la corona y del disco trasero no se adivina: en la RC la corona está en −z. Se confirma con una vista de cerca de la rueda.
- La regla del rin no debe pasar del ancho del aro (|z| ≤ 0,04-0,05): con más se lleva la cadena o la botella de la horquilla, y deja de ser de revolución.
- Volver a correr `despiezar.py` sobreescribe las etiquetas que el usuario haya corregido: después de que corrija, correr solo el armado
  (`correr.py ... fichas/<moto>.json`).
