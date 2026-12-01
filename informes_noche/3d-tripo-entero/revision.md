# Revisión de las 15 motos 3D desde Tripo entero (28-nov-2026)

Cómo se miró: `resumen.png` de cada moto (render | foto), una hoja de 6 vistas del visor real con luces y la moto de prueba en
azul vivo (`usuario@prueba.com`: pk 73-82 y 84-88; las 5 de la tanda A se crearon hoy), la caja de cada luz y la revisión
automática en tanda (`revision_auto.md`, skill `revisar-3d`). Sin commit.

**Lo que dice la revisión automática:** ninguna moto tiene fallas corregibles (luces, placa, flotantes, tonos, peso y validación
pasan en las 15). Todas las fallas son de las ruedas que dejó Tripo, o falsas en rines de rayos.

## Tabla

| Moto | Qué se ve mal | ¿Se corrige sin romper la regla? | Prioridad |
|---|---|---|---|
| **CB 125F** | Revisión OK. Faro como mica plana (sin `recorte`). Disco delantero fijo (Tripo lo trae incompleto). Amortiguadores todo rojos (Tripo no separa resorte y cuerpo). | Faro: sí (`recorte`+`contorno` con `farola.jpg`). Lo demás no. | Baja |
| **Best 125** | Rines de rayos: el delantero tiene un hueco de 15° en el aro (gira igual). Faltan calcas naranja. | Calcas: sí (`calcas_fabrica`). Rin: no (Tripo). | Baja |
| **Crypton 115** | **Ruedas**: llantas achatadas (36-37 mm), torcidas 3,8° y 4,2°: cabecean mucho al girar. Rin trasero y llanta trasera con huecos. No hay mordaza separada. Direccional delantera derecha muy fina (5×7×1 cm). | No: es geometría. Opciones: **regenerar en Tripo** (recomendada) o enderezado rígido por rueda (no arregla lo achatado). | **Alta** |
| **Dio 110** | Ruedas torcidas 2,2° y 3,6°; trasera 14 mm fuera de redonda. Faro como bloque blanco plano en el escudo. Sin amortiguador separado. | Ruedas: no (enderezado rígido las dejaría bien: solo están torcidas, no deformes). Faro: sí (`recorte`). | Media |
| **DR 150** | Llanta trasera 26 mm fuera de redonda. **No hay silenciador**: Tripo dejó el tubo dentro del motor. Rines de rayos (falso positivo). Faltan calcas doradas. | Escape y llanta: no (Tripo; no se agregan piezas propias). Calcas: sí. | Media |
| **Duke 200** | **Chasis gris**: el trellis de la foto es naranja (los rines sí salen naranja). Rines sin aro (falso positivo). Paneles del tanque con manchas negras. | El naranja del chasis no existe como acabado del GLB y el chasis de Tripo es una sola parte con el «resto»: decisión del usuario (zona en etiquetas + acabado nuevo). | Media |
| **FZ 2.0** | **Rueda trasera**: achatada arriba y ovalada (30 mm), rin descentrado 11 mm, restos que giran; delantera 15 mm. Ruedas torcidas 1,8-1,9°. Carrocería bien. | No. **Regenerar en Tripo** o dejar las ruedas quietas. | **Alta** |
| **Gixxer 150** | Ruedas torcidas 3,6° y 3,8° (cabecean); trasera 15 mm. | No. Enderezado rígido las dejaría bien (no están deformes). | Media |
| **GN 125** | **Rueda delantera**: Tripo fundió el arco de arriba con el guardabarros; la llanta es una «C» que gira con hueco, rin descentrado 25 mm. Ruedas torcidas 3,4° y 2,4°. | No. **Regenerar en Tripo** o dejar la delantera quieta. | **Alta** |
| **Hunk 125R** | Llantas 13 y 22 mm fuera de redondas, rin trasero corrido 7 mm. El stop es toda la cara trasera del colín (20 cm). | Ruedas: no. Stop: sí, en la página de etiquetas (zona). | Baja |
| **Hunk 150** | Llantas 12 y 9 mm. Disco delantero fijo (incompleto). La mejor de la tanda B. | No hace falta. | Baja |
| **RC 200** | Rines grises (en la foto, naranja). Faltan calcas naranja del carenado. Llantas 16 y 11 mm. Disco trasero fijo. | **Rines: corregido** (`rasgos.js`: `rinColor` naranja, como la Duke). Calcas: sí. | Baja (hecha) |
| **Raider 125** | La agarradera salía del color de la moto (la regla iba detrás del colín y quedaba vacía). Ruedas torcidas 2,9° y 2,3°; delantera 15 mm. | **Agarradera: corregida** (regla antes del colín, parte propia negra; la punta de arriba sigue azul: retocar en etiquetas). Ruedas: no. | Media |
| **Wave 110S** | Rin trasero fijo (a Tripo le falta el aro de 45-120°). Llantas muy redondas. Si se quiere blanca y negra como la foto, falta la zona negra del frente. | Rin: no. Bicolor: en etiquetas. | Baja |
| **XR 150L** | Rines de rayos (falso positivo). Manchas claras en las cachas del tanque (normales de Tripo). Farola y cola: ¿negras o color moto? | Manchas: no (geometría). Colores: decisión del usuario en etiquetas. | Baja |

Común a todas: el faro sale como mica plana blanca (sin `recorte`/`contorno`; ~10 min por moto con la foto de frente) y no hay
calcas de fábrica ni internos para Rayos X.

## Correcciones aplicadas hoy
- **Raider 125**: `moto-3d-tripo/scripts/fichas/raider125.py` (agarradera antes del colín) → re-despiece (las etiquetas no las
  había tocado el usuario) → ficha de armado renumerada (+1 desde la parte 26) → armado y revisión: 4 fallas, todas de ruedas,
  igual que antes. `glb.js` `?v=2`.
- **RC 200**: `garaje/static/garaje/js/moto3d/rasgos.js`, `rinColor: 0xf06a12` en la línea RC 200 (sirve al GLB y a la procedural).
- Fichas de armado de Best, DR, Duke y XR con `rines_rayos` (para que la revisión en tanda separe el falso positivo).
- Revisión automática de las 15 vuelta a correr después: `revision_auto.md`.

## Lo que no se puede corregir sin cambiar la geometría (decide el usuario)
| Moto | Falla | Opción |
|---|---|---|
| Crypton 115 | Ruedas achatadas y torcidas, con huecos | **Regenerar en Tripo** (el enderezado no arregla lo achatado) |
| FZ 2.0 | Rueda trasera ovalada, achatada, con restos | **Regenerar en Tripo**, o dejar las ruedas quietas |
| GN 125 | Llanta delantera fundida con el guardabarros | **Regenerar en Tripo**, o dejar la delantera quieta |
| Dio 110, Gixxer 150, Raider 125 | Ruedas torcidas 2-4° (no deformes) | **Enderezado rígido** de cada rueda (girarla entera sobre su centro hasta que su eje quede en z; no deforma) |
| DR 150 | Sin silenciador | Regenerar en Tripo (no se agregan piezas propias) |
| Hunk 125R, Hunk 150, RC 200 | Llantas 9-22 mm fuera de redondas | Aceptar (casi no se nota) |
| CB 125F, Hunk 150, RC 200, Wave 110S | Disco o rin incompleto: queda fijo | Aceptar |

El enderezado rígido sigue sin decisión del usuario: no se aplicó.
