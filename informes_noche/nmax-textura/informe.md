# NMAX con textura y sin etiquetas (3-dic-2026, sin commit)
Modelo: `nmax155_textura1.glb` (2,29 MB; el anterior 1,20 MB), por defecto; `?modelo3d=tripo` muestra el anterior. Fuente: `FOTOS_MODELADO_TRIPO/yamaha_nmax_155/nmax-3d-textura.glb` (una sola malla, textura de 512 px).
Verificado: moto 3 carga el modelo, sus 7 luces y los ejes; con la moto de prueba 48: pintura, sillín y rines, luces, placa y Rayos X. Los colores se probaron poniéndolos en el visor, sin guardar desde el cajón Personalizar.

## Peor que con etiquetas
- Las zonas las lee el agente sobre vistas con rejilla (ficha): ~18 zonas, 3-4 rondas; las etiquetas traen todas las piezas.
- Casi todo lo negro (manubrio, escape, motor, tablero, guardafango) queda en un nodo `plastico.piezas`: no se resalta pieza por pieza y tiene un solo acabado.
- La luna del espejo no refleja (queda la textura).
- Textura de 512 px (7 mm por téxel): faro y letras «Yamaha» borrosas; pedir 2K o 4K.
- El stop es gris claro en la textura: encendido se ve rosado, no rojo pleno. Las direccionales prenden ámbar tenue.
- El visor conserva unas abolladuras de Tripo (geometría): se ven en el reflejo.
- La pintura se halla por color: sirve porque es clara sobre plástico negro. En una moto negra el color no separa y habría que dibujar la carrocería por zonas.

## Pendiente
Medir la carga con `optimizar-velocidad` (+1,1 MB) y pasar `revisar-ux`.

# Versión 4K (3-dic, tarde, sin commit): `nmax155_textura2.glb`, por defecto
Fuente `Descargas/Modelos 3D/NMAX-3d-textura4k.glb` (la misma malla que la de 512 px; las zonas coinciden). Ficha `fichas/nmax155_4k.json`. 1,51 MB (antes 2,29). Geometría de Tripo intacta. Comparación: `antes-despues-4k.jpg`.
- **Mejor:** faro, tablero, calca de la cola, óptica de las direccionales, reflectores, tornillos y costuras nítidos; bordes sin motas.
- **Stop:** lente rojo, enciende rojo. El panel bajo el lente pasó de stop a pintura (en la textura es carrocería).
- **Direccionales:** la delantera ya sigue su lente (antes se salía sobre el plástico). Encendidas quedan durazno, parecidas a antes: el lente es casi blanco y un ámbar más fuerte salía salmón.
- **Normal y metal/rugosidad:** no se usan. La normal es casi plana (solo filetes) y la rugosidad casi pareja; no separan luz horneada.
- **Sigue igual:** la calca dice letras inventadas por Tripo y es oscura (se pierde en moto negra); el túnel conserva luz horneada café; abolladuras de la malla junto al visor.
- **Verificado (moto de prueba 48, misma línea):** 4 ángulos, acercamientos, blanca, azul, roja y negra, sillín y rines elegidos, luces, Rayos X. NMAX v1 y Duke salen byte a byte iguales con las herramientas cambiadas.
- **Sin verificar:** moto 3 (es de la cuenta del usuario; sin sesión en el navegador de pruebas), velocidad, celular real (atlas 3072: más memoria de GPU). Colores puestos en el visor, sin guardar desde el cajón.

- **Espejos (3-dic, noche):** dos picos finos que venían de la malla de Tripo, quitados con `quitar` de la ficha (88 triángulos); `?v=2`. Imagen: `espejos-sin-picos.jpg`.
- **Visor (3-dic, noche):** reflejos facetados (abolladuras de la malla de Tripo), puntos grises de la textura y téxeles blancos de la carrocería de detrás. Normales lisas solo en el visor (`radio_normal_mm` 60) y tono parejo (`limpieza`); geometría intacta. `?v=4`. Imagen: `visor-antes-despues.jpg`. Quedan unos dientecitos claros en el borde inferior del visor con la moto blanca.
