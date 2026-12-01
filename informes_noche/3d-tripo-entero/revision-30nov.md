# Revisión 3D de las 16 motos de Tripo entero, después de los faros (30-nov-2026)

Skill `revisar-3d`. Sin commit. Viene después de `faros.md` (faros rehechos esta madrugada con `recorte`), `ruedas.md` (29-nov)
y `revision.md` (28-nov, primera revisión completa).

**Cómo se miró:**
- Revisión automática en tanda de las 16 (`revision_auto.md`, actualizada hoy).
- Hoja del visor real con luces, una por moto: motos de prueba de `usuario@prueba.com` en azul vivo (pk 73-88). La Apache (83)
  estaba en negro y se pasó a `#1e6fd9`.
- Primer plano del faro (frente y 3/4) de las 15 que faltaban (todas menos la CB 125F).
- Caja de la tira contra la del reflector en cada GLB.

**Resultado de la tanda:** 0 fallas corregibles en las 16. Las 16 tienen luces completas: tira + reflector + stop + 4 direccionales
(la GN, después del arreglo, tiene faro de una pieza). Las fallas que quedan son las de las ruedas de siempre: geometría de Tripo,
o falsos positivos en los rines de rayos. No hay piezas flotando ni placas fuera de sitio en ninguna hoja.

## Tabla por moto

| Moto | Qué se ve mal (hoja del visor + primer plano del faro) | ¿Se corrige sin romper la regla? | Prioridad |
|---|---|---|---|
| **CB 125F** | Nada nuevo. Faro ya revisado de cerca (contorno con `farola.jpg`). Disco delantero fijo y amortiguadores todo rojos. | No hace falta / no (Tripo) | Baja |
| **Apache 160** | Faro bien (tira angosta, de acuerdo con el faro chico de la foto). Llantas 10-13 mm aplanadas bajo los guardabarros. Ruedas ya enderezadas el 29-nov. | Llantas: no (Tripo); casi no se nota | Baja |
| **Best 125** | Faro bien. Rin delantero con un hueco de 15° (falso positivo de rayos). Faltan las calcas naranja. | Calcas: sí (`calcas_fabrica`). Rin: no | Baja |
| **Crypton 115** | Faro bien. **Ruedas con pedazos de llanta que faltan** (37 y 36 mm), ladeadas 2,1° y 1,7°, rines con huecos. La direccional delantera derecha es una placa delgada. | Ruedas: no (enderezar no tapa los arcos rotos). Direccional: zona en la página de etiquetas | **Alta** |
| **Dio 110** | Faro bien (bajo, en el escudo, con las direccionales crema a los lados). Llanta trasera 14 mm fuera de redonda. | No hace falta | Baja |
| **DR 150** | Faro bien. Llanta trasera 26 mm fuera de redonda. **Sin silenciador** (Tripo lo dejó dentro del motor). Faltan las calcas doradas. | Escape: no (regenerar). Calcas: sí | Media |
| **Duke 200** | Faro bien. Chasis gris (en la foto, trellis naranja). Rines naranja bien. | Chasis: decide el usuario (zona en etiquetas + acabado nuevo) | Media |
| **FZ 2.0** | Faro bien (tira arriba, contorno limpio). **Rueda trasera con un sector que falta** (30 mm) y rin descentrado 11 mm; delantera 15 mm; ladeadas 1,7° y 1,6°. | No: regenerar en Tripo o dejar las ruedas quietas | **Alta** |
| **Gixxer 150** | Faro bien (la tira es más gruesa que en las otras, pero se ve bien). Llanta trasera 15 mm aplanada arriba. | No hace falta | Baja |
| **GN 125** | **Faro redondo halógeno con una «tira LED» que era un casquete del círculo: se veía raro. CORREGIDO** (se quitó el `recorte`; ahora el disco entero enciende). **Rueda delantera fundida con el guardabarros** (llanta en «C», rin descentrado 25 mm, 3,6°). | Faro: hecho. Rueda: no (regenerar) | **Alta** (rueda) |
| **Hunk 125R** | Faro bien. El stop es toda la cara trasera del colín (20 cm). Llantas 13 y 22 mm. | Stop: zona en etiquetas. Llantas: no | Baja |
| **Hunk 150** | Faro bien. Llantas 12 y 9 mm. Es la mejor de la tanda. | No hace falta | Baja |
| **RC 200** | Faro bien. Faltan las calcas naranja del carenado. Rines naranja ya corregidos. | Calcas: sí | Baja |
| **Raider 125** | Faro: borde de abajo serrado, con 2-3 islitas blancas sueltas (es el contorno de Tripo, no la tira). Llanta delantera 15 mm. La punta de arriba de la agarradera sigue azul. | Islitas: zona del faro en etiquetas (o `oculta`). Agarradera: zona en etiquetas | Baja |
| **Wave 110S** | Faro bien. Las manchas crema del escudo son las direccionales delanteras, que en la Wave real van ahí. Rin trasero fijo (le falta el aro). | No hace falta / rin: no | Baja |
| **XR 150L** | Faro bien. Manchas claras en las cachas del tanque (normales de Tripo). Rines de rayos (falso positivo). | No | Baja |

Tiras de faro: solo la de la GN se veía rara. En las otras 14, la tira de arriba y el reflector siguen el contorno de Tripo, así que
no hubo que bajar `tira` a 0,012 en ninguna.

## Corregido hoy
- **GN 125:** se quitó el `recorte` del faro en `.claude/skills/moto-3d-blender/fichas/gn125.json` y se rearmó con `correr.py`
  (una moto, Blender sin ventana). Ahora tiene `luces {'faro': 1, 'stop': 1, 'direccional': 4}` y las mismas 5 fallas de la rueda
  delantera de antes. Nada nuevo. `glb.js` línea 11: `gn125_tripo1.glb?v=3`, el único cambio de ese archivo. Se comprobó en el
  visor con un primer plano del faro.
- **Moto de prueba Apache (pk 83):** pasada a azul vivo para la revisión. Es solo un dato de la base local.
- Placa, piezas flotando y ruedas: nada que corregir. Las placas están en su sitio, no hay piezas flotando y las ruedas que se podían
  enderezar (Raider y Apache) ya se enderezaron el 29-nov. Las demás miden ≤ 0,6° o tienen huecos que el enderezado no arregla.

## Para el usuario (qué regenerar en Tripo)
| Moto | Por qué | Prioridad |
|---|---|---|
| **Crypton 115** | Faltan pedazos de las dos llantas y los rines tienen huecos; al girar se ven los arcos rotos | Alta |
| **FZ 2.0** | A la llanta trasera le falta un sector entero y el rin está descentrado | Alta |
| **GN 125** | La llanta delantera está fundida con el guardabarros (una «C» que da vueltas) | Alta |
| **DR 150** | No tiene silenciador (Tripo dejó el tubo dentro del motor) | Media |

Alternativa a regenerar en las tres primeras: dejar esas ruedas quietas, o autorizar expresamente el relleno del sector con una
copia de un sector sano de la misma llanta (ya probado en borrador; ver `ruedas.md`).

**Decisiones del usuario que no son de Tripo (se hacen en la página de etiquetas):** chasis naranja de la Duke, stop de la Hunk 125R,
direccional derecha de la Crypton, punta de la agarradera y las islitas del faro de la Raider, y las calcas de fábrica (Best, DR, RC 200).

## Archivos
- `revision_auto.md` (tanda de hoy, con la GN ya rearmada), `gn125/resumen.png` (rearmada).
- Hojas del visor y primeros planos: solo en el scratchpad de la sesión (no hacen falta para decidir).
