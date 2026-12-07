# Trampas de moto-3d-textura (Aerox 155, 30-nov-2026)

## Lo que trae Tripo
- Solo color: sin normal ni rugosidad. El acabado lo pone el visor según el material del nodo.
- Textura de baja resolución (Aerox: 1 parte a 1024 px, la mayoría a 64–256) y con la luz de la foto horneada: un lado salió blanco con vetas y el otro negro. Pedir la mayor resolución y, si se puede, fotos con luz pareja.
- Mismas partes que el despiezado etiquetado, pero con otra orientación y otro orden de vértices: por eso se hereda por cercanía (error medio 2,7 mm; los bordes entre piezas pueden correrse unos milímetros).

## Máscara (R = pintura, G = claroscuro / 2)
- Ensancharla fuera de las islas de UV, o asoman vetas en las costuras.
- Una pieza pintada con mucho blanco es brillo horneado, no calca: se pinta entera y sin claroscuro (ahí se pierde el logo que tenga encima).
- Calca = color vivo, o claro y delgado. Una zona clara ancha es pintura.
- El claroscuro es local (luminancia entre su promedio alrededor): así un panel horneado en blanco y otro en negro pintan igual.
- Con moto negra casi no hay claroscuro que conservar.

## Malla
- Con el simplificado fuerte el borde rin-llanta sale en dientes de sierra (islas de UV muy pequeñas): por eso las ruedas van de la malla fina (`--fino`, `--partes-finas`).
- `armar_textura.py` carga `mascara_regla.py` de su misma carpeta: si se mueven, van juntas.
- Escala uniforme por nodo, como en todos los GLB del visor.
- `correr.py` reprodujo la Aerox con 80 bytes de diferencia frente al publicado (no es idéntico byte a byte; no se comparó a fondo).

## Visor (`moto3d/glb.js`)
- `materialTextura`: pintura con máscara; `tinteTextura` para sillín (`asiento.*`) y rines (`rin.*` con `extras.rin`): de fábrica la textura tal cual; con color elegido, ese color por la luminancia del texel entre la media de la pieza. `moto3d.js` marca `M.asiento/M.rin.userData.elegido`.
- `acabadoTextura`: «brillante» es el acabado suave del GLB; los demás se mueven desde ahí sin llegar al espejo (el espejo marca cada arruga de Tripo).
- El sillín sale algo más claro que la muestra elegida, por las luces de la textura.
- Ruedas: NO giran en ningún lado del sitio (ni en el inicio del motero ni en la página de la moto) y no hace falta probarlo; `extras.rueda` solo agrupa la pieza y deja pintar el rin. La llanta queda con la textura tal cual (decisión del usuario). Micas y visor quedan opacos (Tripo los pinta).
- Un salto de línea escapado dentro de una cadena JS, escrito desde un heredoc de Python, quedó como salto real y rompió `glb.js` dos veces: revisar siempre con `node --check` sobre una copia `.mjs` (con `.js` no avisa).
- El servidor del 8001 es compartido: un error de sintaxis tumba el visor de las otras sesiones.

## Sin verificar todavía
Parpadeo de direccionales, estilos de dos tonos y velocidad con red de celular. (Moto clara y Rayos X: NMAX, camino B.)
