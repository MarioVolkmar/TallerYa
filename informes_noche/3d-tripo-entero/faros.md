# Faros de las motos de Tripo entero: HECHOS (30-nov-2026, madrugada)

**30-nov:** DR 150 y Duke 200 rehechas y las 9 que faltaban armadas con el `recorte` (una moto por llamada de Blender).
Las 11 dan `luces {'faro': 2, 'stop': 1, 'direccional': 4}` (tira + reflector) y el faro enciende en el visor (vista de
frente con luces de las 11 revisada). `revisar_tanda.py`: 0 fallas corregibles; solo ruedas (geometría de Tripo o falso
positivo de rin de rayos), sin fallas nuevas. `?v=` subido en `glb.js` línea 11 (las 11 a v=2, Raider a v=4).
Ojo: al subir `?v=` se rompió la línea 11 con `sed e` y se rehízo desde HEAD reponiendo las versiones ya subidas
(CB 3, Best 2, Crypton 2, Dio 2, Apache 3); el resto del archivo (cambios de otra sesión: `adelantarGlb`) quedó intacto.

## Historial (29-nov, en pausa)

El usuario pausó la tarea porque el PC estaba muy lento: se cerró Blender y se detuvo la tanda. Sin commit.

## Qué se cambió
- Antes, en las 15 motos, faro, stop y 4 direccionales ya eran piezas propias que encienden (revisión automática:
  `luces {'faro': 1, 'stop': 1, 'direccional': 4}`). El problema era el faro: una mica plana blanca.
- **Arreglo (sin mover vértices ni tocar el carenado):** `recorte` del faro con `{"contra": [], "conservar": true, "tira": 0.02}`.
  La malla del faro de Tripo se parte en una tira LED arriba (`luz`, sin cono) y un reflector debajo (`luz_reflector`, con
  cono). El contorno es el de Tripo.
- `armar.py`: dos opciones nuevas en `recorte`:
  - `conservar`: lo que queda por encima de la recta pasa a la tira, no a pintura ni a plástico.
  - `contra: "auto"`: elige solas las partes vecinas.
- **Descartado:** el `recorte` clásico (`contra` con el carenado, sin foto de frente). En la CB 125F dejaba el borde serrado,
  porque 326 triángulos del carenado pasaban a la mica. Además, solo la CB tiene `farola.jpg` para el `contorno`.
- Stop y direccionales: en la CB se ven bien separados, así que no se tocaron. Pendientes de mirar (ya anotados en
  `revision.md`): stop de 20 cm de la Hunk 125R y direccional delantera derecha de la Crypton de 1 cm de grosor.
  Son zonas que se corrigen en la página de etiquetas.

## Estado por moto
| Moto | Estado | Revisión automática |
|---|---|---|
| CB 125F | Hecha. Primer plano revisado: contorno limpio, tira arriba y reflector. `?v=3` | Sin fallas nuevas |
| Apache 160 | Armada con recorte. `?v=3` | Solo las fallas de ruedas de antes (geometría de Tripo) |
| Best 125 | Armada con recorte. `?v=2` | Solo las fallas de rines de antes |
| Crypton 115 | Armada con recorte. `?v=2` | Solo las fallas de ruedas de antes |
| Dio 110 | Armada con recorte. `?v=2`. Primer plano interrumpido | Solo la falla de rueda trasera de antes |
| DR 150 | Hecha 30-nov. `?v=2` | Solo ruedas de antes (1 geometría, 2 falso rin) |
| Duke 200 | Hecha 30-nov. `?v=2` | Solo rines de antes (falso positivo) |
| FZ 2.0, Gixxer 150, GN 125, Hunk 125R, Hunk 150, RC 200, Raider 125, Wave 110S, XR 150L | Hechas 30-nov. `?v=2` (Raider `?v=4`) | Solo fallas de ruedas de antes (geometría de Tripo o falso positivo) |

Pendiente menor (no bloquea): en todas menos la CB, mirar de cerca el primer plano de las luces y la imagen-resumen (`correr.py`). Tampoco se pasó la
hoja del visor de `revisar-3d`.
**Hecho el 30-nov (`revision-30nov.md`):** primer plano y hoja del visor de las 16. Solo la GN 125 (faro redondo) tenía la tira rara:
se le quitó el `recorte` (`?v=3`). Las otras 14 quedaron como estaban.

## Para seguir (una moto por llamada, con el PC desocupado)
1. Por moto, desde la raíz: en la ficha, al faro agregarle `"recorte": {"contra": [], "conservar": true, "tira": 0.02}`
   (DR 150 y Duke 200 ya lo tienen). Luego:
   `venv/Scripts/python.exe -I .claude/skills/moto-3d-blender/scripts/correr.py .claude/skills/moto-3d-blender/fichas/<moto>.json informes_noche/3d-tripo-entero/<moto>`
   (arma, revisa y saca el resumen).
2. Subir `?v=` de esa moto en `MODELOS_TRIPO` (`garaje/static/garaje/js/moto3d/glb.js`, línea 11; solo esa línea).
3. Al final: `revisar_tanda.py` y la hoja del visor (`revisar-3d`), y completar esta tabla.
4. Si una farola de Tripo tiene el borde de arriba curvo y la tira se ve rara, bajar `tira` (0.012) o quitar el `recorte`
   de esa moto.
