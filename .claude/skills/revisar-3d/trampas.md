# revisar-3d: hallazgos típicos y cómo se tratan

## Se corrigen (permitido)
| Hallazgo | Cómo se ve | Arreglo |
|---|---|---|
| Regla tapada en la ficha de corte | Pieza del color de la moto que en la foto es negra (agarradera de la Raider) | Mover la regla antes de la que la tapa en `moto-3d-tripo/scripts/fichas/<moto>.py` y `vuelta.sh` (renumera la ficha de armado) |
| Color de fábrica del rin | Rines grises y en la foto de color (RC 200) | `rinColor` en la línea de `garaje/static/garaje/js/moto3d/rasgos.js` (lo usa el GLB con Personalizar «De fábrica») |
| Color que las etiquetas no dan | Motor, escape o mordaza claros en una moto negra | `forzar` en `moto-3d-blender/fichas/<moto>.json` (`pieza/@oscuro`, `@negro_brillo`, `@rojo`, `@dorado`) |
| Faro como bloque blanco plano | Encendido, rectángulo blanco sin forma | `recorte` + `contorno` de la foto de frente (`moto-3d-blender`, «Faro como la foto»); ~10 min por moto |
| Stop o direccional demasiado grande o chica | Caja de la luz fuera de lo normal (stop de 20 cm, direccional de 1 cm) | Plantilla de la luz en la ficha de corte, o zona en la página de etiquetas |
| Pieza flotando | `revisar.py`: «pieza flotando» | `m.desplazar` en la ficha de corte |
| Basura de Tripo | Placas bajo las ruedas, restos sueltos | Parte propia pre-etiquetada «basura» → `oculta` |
| Dos acabados en una parte | Bicolor de la foto (Wave blanca y negra) | Zonas en `/garaje/etiquetar-3d/` (lo hace el usuario o se le propone) |

## No se corrigen (geometría de Tripo): anotar con su opción
| Hallazgo | Señal en `revisar.py` | Opción |
|---|---|---|
| Llanta achatada u ovalada | «no es redonda» > 20 mm, «no de revolución» en la llanta | Regenerar en Tripo, o dejar la rueda quieta |
| Llanta fundida con el guardabarros | Llanta en «C», rin descentrado, restos que giran | Regenerar en Tripo, o dejar la rueda quieta |
| Disco o aro incompleto | Disco o rin que queda fijo | Aceptar |
| Pieza que Tripo no hizo (silenciador de la DR) | Se ve en la hoja | Regenerar en Tripo (no se agregan piezas propias) |
| Manchas claras en la pintura | Parches más claros (normales ruidosas de Tripo) | Aceptar o regenerar |

## Ruedas ladeadas: se corrigen (excepción del usuario, 29-nov-2026)
- Señal: «eje real inclinado» > 1°. Arreglo: `ruedas.<lado>.enderezar: true` (giro rígido de llanta + rin + disco). Los restos
  pegados a la llanta (guardabarros) no se giran. Hechas: Raider 125 del. y Apache 160 (`informes_noche/3d-tripo-entero/ruedas.md`).
- Comparar girando: de frente y desde atrás, a 0° y a 180°. Si lo que se nota es un pedazo de llanta que falta (Crypton, FZ, GN), el
  giro no basta: se deja la original y se propone regenerar en Tripo.

## Falsos positivos
- «Eje inclinado 2-4°» del PCA viejo en ruedas rectas con huecos (Gixxer, Dio, Raider tras.): `revisar.py` ya usa el plano por sectores.
- Rin de rayos o de brazos: «no de revolución» del rin. Poner `rines_rayos` en la ficha de armado; confirmarlo mirando la rueda.
- Rin dejado fijo a propósito: «falta llanta o rin marcados con extras.rueda».

## Trampas del procedimiento
- `capturar.py` con argumento de vistas vacío falla: pasar siempre un JSON de vistas (o ninguno de los opcionales).
- La moto de prueba copia el color de otra: si es negro, cambiarlo antes de capturar.
- `glb.js` lo pueden estar tocando otras sesiones: cambiar solo el `?v=` de la moto con un reemplazo exacto.
- Re-despiezar sobreescribe las etiquetas: antes comparar fechas del JSON de etiquetas y del GLB despiezado.
- Imágenes = lo más caro: hojas a 960×480, recortes de una vista para mirar de cerca, nunca las 6 vistas a tamaño completo.
