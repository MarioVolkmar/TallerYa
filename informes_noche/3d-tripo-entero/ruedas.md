# Ruedas torcidas de las motos 3D de Tripo entero (29-nov-2026)

Excepción autorizada por el usuario: enderezar las ruedas, «mientras quede bien». Sin commit ni despliegue.

**Cómo:** `ruedas.<lado>.enderezar: true` en la ficha de armado (`moto-3d-blender/scripts/armar.py`): llanta + rin + disco
giran juntos (giro rígido, sin deformar nada) sobre el centro de la llanta hasta que su eje queda en z del visor. Los restos
de otras piezas pegados a la llanta (guardabarros) no se giran.

**Hallazgo importante: la medida vieja mentía.** `revisar.py` medía la inclinación con el PCA de toda la llanta, y los huecos
de Tripo lo sesgaban: daba 2-4° en ruedas que están rectas (Gixxer, Dio, Raider trasera). Medida nueva
(`eje_rueda.plano_sectores`): plano ajustado a los centros por sector de la llanta, cada sector pesa igual, sin contar los
sectores raros. Se comprobó con giros sintéticos (+4° → mide 4°). `revisar.py` ya usa esta medida y falla desde 1°.

**Comparación:** en el visor, de frente y desde atrás, y de lado, con las ruedas a 0° y a 180° (`ruedas/<moto>_cabeceo.png`:
arriba antes, abajo después; en cada mitad, izquierda 0° y derecha 180°). Resumen de 6 vistas: `ruedas/<moto>/resumen.png`
(en Crypton, FZ, GN y Gixxer es el de la prueba que se descartó).

| Moto | Problema (medida nueva; PCA viejo entre paréntesis) | Corrección | ¿Quedó bien? |
|---|---|---|---|
| **Raider 125** | Delantera ladeada 1,5° (2,9°). Trasera recta: 0,1° (2,3° era falso) | Giro rígido de la delantera → 0,07° | **Sí**: deja de cabecear y no aparece nada nuevo. GLB actualizado, `?v=3` |
| **Apache RTR 160 4V** (no estaba en la tabla) | Delantera 4,2° (Tripo dejó la dirección girada), trasera 1,8° | Giro rígido de las dos → 0,27° y 0,05° | **Sí**: la delantera queda derecha. Siguen los aplanados de 10-13 mm bajo los guardabarros, como antes. GLB actualizado, `?v=2` |
| **Crypton 115** | Ladeadas 2,1° y 1,7° (3,8° y 4,2°). Lo «achatado» son **pedazos de llanta que faltan**: del. 15-45° (hasta 37 mm), tras. 90-135° (hasta 32 mm), con rines con huecos | Con el giro rígido quedan a 0,6° y 0,1°, pero al girar se siguen viendo los arcos rotos | **No**: queda la original. La corrección mínima (rellenar el hueco con una copia girada de un sector sano de la misma llanta) **fue bloqueada por el permiso** (ver abajo) |
| **FZ 2.0** | Ladeadas 1,7° y 1,6° (1,8° y 1,9°). A la trasera le falta un sector entero (75-105°) y tiene huecos en 105-135° y 270-315°; rin trasero descentrado 11 mm | Con el giro rígido quedan a 0,15° y 0,25°; los huecos siguen | **No**: queda la original (igual que la Crypton) |
| **GN 125** | Delantera 3,6° (3,4°) y fundida con el guardabarros: llanta en «C», rin descentrado 26 mm. Trasera recta: 0,4° (2,4° era falso) | Con el giro rígido la delantera queda a 0,09° y se ve mejor de frente, pero la «C» sigue dando vueltas | **No**: queda la original |
| **Gixxer 150** | Rectas: 0,6° y 0,6° (3,6° y 3,8° eran falsos). La trasera tiene un aplanado de 13 mm arriba (75-105°) bajo el guardabarros | Ninguna (no hace falta) | Ya estaba bien (se probó el giro con la medida vieja y quedaba peor: descartado) |
| **Dio 110** | Llantas rectas: 0,2° y 0,2° (2,2° y 3,6° eran falsos). La trasera no es del todo redonda (14 mm). Los rines miden ~4°, con ruido | Ninguna. Girar el rin solo sería corrección propia, fuera del giro conjunto | Ya estaba bien en lo que se ve |
| DR 150, Hunk 125R, Hunk 150, RC 200, CB 125F, Best, Duke, Wave, XR 150L | Rectas (≤ 0,5° en la llanta) | Ninguna | Ya estaban bien |

## Lo que queda (decide el usuario)
- **Crypton, FZ 2.0 y GN 125**: los pedazos de llanta que faltan no se arreglan con un giro. Hay dos opciones:
  1. **Regenerar en Tripo**, la recomendada.
  2. **Rellenar el sector** con una copia girada de un sector sano de la misma llanta (código probado en borrador). El clasificador de
     permisos lo bloqueó por ser un cambio de la geometría de Tripo; si el usuario lo autoriza expresamente, se puede intentar.
  Con eso arreglado, se puede activar además `enderezar` (ya probado: las deja a menos de 0,6°).
- Para la Crypton, la FZ y la GN, `enderezar` solo, sin arreglar los huecos, quita el cabeceo pero no el arco roto. Se puede
  encender por ficha si el usuario lo prefiere así.

## Archivos
- `moto-3d-blender/scripts/armar.py` (`enderezar`), `eje_rueda.py` (nuevo: `plano_sectores`), `revisar.py` (medida nueva, umbral 1°).
- Fichas: `raider125.json` (del.) y `apache160.json` (las dos) con `enderezar: true`.
- GLB: `raider125_tripo1.glb`, `apache160_tripo1.glb`; `glb.js` `?v=` subido en esas dos.
- Revisión en tanda con la medida nueva: `ruedas/revision_auto.md`. Solo la Crypton, la FZ y la GN siguen marcando inclinación.
