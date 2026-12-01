# Piloto: Aerox 155 con la textura de Tripo, pintable (30-nov-2026)

Se ve en `/garaje/<pk>/?modelo3d=textura` (solo Aerox; sin el parámetro nada cambia). Sin commit.

![Foto, visor actual y piloto](comparacion.jpg)
![Blanco, rojo, negro y luces](colores.jpg)

## Qué trae el GLB de Tripo con textura
- `Aerox155-tripo-texturas.glb`, 7,83 MB: 75 mallas (`tripo_part_N`), 281 mil triángulos, UV en todas.
- 75 texturas JPEG **solo de color** (una por parte): 1 de 1024 px, 4 de 512, 15 de 256, 31 de 128 y 24 de 64; 0,70 MB en total. **No trae normal ni rugosidad** (todo `roughness 0.5, metallic 0`).
- Son las **mismas 75 partes y la misma geometría** del despiezado ya etiquetado (`modelo-3d-despiece-aerox155.glb`): solo cambian la orientación y el orden de los vértices. La parte 0 es la base marcada «Quitar».

## Qué se hizo
- `aerox155_textura1.glb`: **1,80 MB** (el actual `aerox155_tripo5.glb` pesa 1,66 MB). 91 mil triángulos en 50 nodos «material.pieza» con UV; atlas de color WebP 2048 px (131 KB) y máscara WebP 1024 px (17 KB). Pasa `gltf-transform validate`.
- Herramienta: `.claude/herramientas/textura3d/armar_textura.py` (+ `mascara_regla.py`). Entrada: el Tripo con textura tras `gltf-transform weld` y `simplify --ratio 0.25 --error 0.002`, y el GLB actual del visor, del que cada triángulo hereda nodo y extras por cercanía (error medio 2,7 mm). ~15 s.
- Máscara: R = pintura (triángulos de nodos «pintura» menos calcas de color vivo y logos claros delgados), G = claroscuro local.
- Visor (`moto3d/glb.js`): lee `TEXCOORD_0` y las imágenes del GLB; en los nodos «pintura» el color de Personalizar reemplaza al de la textura donde la máscara lo dice; las luces usan la textura también como luz emitida.

## Qué quedó bien
- Calcas azules, letras «aerox», rines dorados, faro, stop, direccionales y tablero salen de la textura: se parece bastante más a la foto que el modelo liso.
- Cambia a blanco, rojo y negro sin perder las calcas azules.
- Placa puesta; faros y stop encienden (medido: emisivo 0,03 → 1,57 y 0,95); las 7 lámparas quedan registradas; llantas y rines cuelgan del pivote de cada rueda.
- Prueba focalizada `garaje.tests_visor_secundario`: 2 pruebas, OK.

## Qué no quedó bien (franco)
- **La textura de Tripo es de baja resolución y trae la luz de la foto horneada.** Los paneles del lado derecho vienen blancos con vetas (brillos), y los del izquierdo, negros. Para que pintaran parejo hubo que tratarlos como pintura plana: ahí se pierde el claroscuro y **el logo de Yamaha del panel derecho queda tapado** al pintar.
- Con moto negra casi no hay claroscuro que conservar: lo que se ve es sobre todo la luz del visor.
- Solo se pinta lo etiquetado como «pintura» (4 nodos); el resto queda del color de la textura.
- Las etiquetas se heredaron por cercanía del GLB actual, no de `etiquetas_3d` directamente: los bordes entre piezas pueden quedar corridos unos milímetros.
- Micas y visor quedan opacos (Tripo los pinta); ruedas sin enderezar (el modelo actual sí las endereza).
- **Sin verificar:** giro de ruedas en movimiento, parpadeo de direccionales, Rayos X, y en Personalizar los estilos de dos tonos, color secundario, color de rines y calcas propias (el modelo con textura no ofrece calcas de Personalizar).
- No se midió velocidad (56 llamadas de dibujo, 91 mil triángulos) ni se corrió `revisar-ux` (no cambia nada visible sin el parámetro).
- Durante unos 10 minutos (aprox. 11:38–11:45) dejé `glb.js` con un error de sintaxis y el visor no cargó en el servidor compartido del puerto 8001; ya está corregido. Capturas de otras sesiones en ese rato pudieron fallar.

## ¿Conviene pasar las otras motos?
Sí como **opción por moto, no como reemplazo general todavía**. Vale la pena en motos con calcas y dos tonos; en motos lisas gana poco. Antes de extenderlo: probar una moto de color claro (la negra es el caso más difícil para el claroscuro y el menos exigente para las calcas) y decidir qué hacer con Personalizar (estilos, calcas propias).

Por moto habría que exportar de Tripo:
1. El GLB **con textura y con la misma segmentación** del que ya se etiquetó (aquí coincidió: 75 y 75 partes). Si Tripo vuelve a segmentar, hay que heredar por cercanía, como en este piloto.
2. Textura a la mayor resolución que dé (aquí la parte más grande salió a 1024 px y la mayoría a 64–256 px), y mapas PBR (normal, rugosidad) si la exportación los ofrece.
3. Si se puede, generar la textura desde fotos con luz pareja: los brillos de la foto quedan pintados en la textura.

## Pendiente si se sigue
- Llevar UV dentro de `moto-3d-blender/scripts/armar.py` para heredar etiquetas exactas, micas y ruedas enderezadas.
- Regla para logos claros sobre paneles con brillo horneado; «de serie» que muestre la textura sin repintar.
- Medir velocidad con `optimizar-velocidad` y revisar Personalizar y Rayos X.

## Ajustes del 30-nov por la tarde (pedido del usuario)
- **Las llantas ya no giran en ninguna parte.** La animación del carrusel del motero (`moto3d.js`) cambió: la moto aparece en su sitio con un fundido suave y un giro corto, y sale igual (la primera versión, girando desde cero, fue muy drástica); ya no entra ni sale rodando. Se conservan el destello del faro, la onda del piso y el gato. **Sin ver en la portada** (solo sintaxis y carga del visor).
- **Ruedas del modelo con textura sin capa encima:** rin y llanta usan la textura de Tripo con un solo acabado liso y Personalizar ya no las cambia. Además salen de una malla más fina: el borde rin-llanta salía en dientes de sierra. El GLB quedó en **2,03 MB** (107 mil triángulos), `?v=3`.
- **Carga:** medida dos veces por modelo en este computador (CPU ocupada por otras sesiones): primer cuadro del visor actual 6,9 s y 6,3 s; con textura 6,1 s y 3,8 s. No sale más lento en la medición; las dos texturas ahora se decodifican a la vez. Si se siente lento es la primera visita (descarga de 2 MB sin caché); falta medir con red de celular (`optimizar-velocidad`).
