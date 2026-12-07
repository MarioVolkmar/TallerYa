# Duke 200 con textura, sin etiquetas (3-dic-2026, sin commit)
`duke200_textura1.glb`, por defecto; `?modelo3d=tripo` = anterior. Capturas aquí: blanca, azul, personalizar-luces, rayos-x.

| | Antes | Ahora |
|---|---|---|
| Armar NMAX en frío | 89 s (110 s en la sesión anterior) | 46 s, GLB byte a byte igual |
| Armar NMAX repitiendo | 89 s | 22 s |
| Armar Duke en frío / otra ficha | – | 20 s / 12 s |
| Ver las zonas | visor, armado completo | hoja de zonas, 10-20 s |
| GLB Duke, método de la NMAX | 1.978 KB (1.424 br) | 947 KB (752 br) |
| NMAX (sin tocar) | 2.288 KB (1.509 br) | – |
| 3D listo, celular 4G, fría (2+2, servidor local sin comprimir) | 11,9 y 14,7 s | 12,7 y 11,3 s |
| Red, carga fría | 3.874 KB | 2.867 KB |

El tiempo de 3D listo es ruidoso (espera del servidor local ~3,6 s, CPU compartida): no demuestra mejora; sí la red (-1 MB).

## No quedó perfecto
- Textura de 512 px (7,8 mm por téxel): manchas en llantas y faro, letras borrosas, rines y guardafango negros (los reales son naranja y blanco): pedir 2K.
- El guardafango, el marco y la cola no toman la pintura; el tanque superior queda de la textura.
- Sin `revisar-ux` (no cambió la interfaz).

## Limpieza (3-dic, tarde)
**Origen de las motas:** la textura de Tripo. Se ven iguales en la fuente sin luz (motas, letras rotas, degradados de luz horneada, sillín y tanque). El armado las ampliaba en dos puntos: el claroscuro de la máscara (manchas sobre la pintura) y los nodos cortados por color (discos, calca). El visor y las normales no las crean (el efecto de «hueco» del deflector es arruga de la malla).
**Qué se hizo:** bloque `limpieza` de la ficha: un tono por material, sin textura horneada, salvo el faro (alisado). `claroscuro: 0` en la pintura. Guardafango delantero pasa a pintura y rines naranjas, como la foto real. Calca con borde recto. 848 KB (antes 947), `?v=4`. Geometría de Tripo intacta.
**Verificado en el visor:** azul, blanca y verde; sillín y rines elegidos, luces y Rayos X. NMAX byte a byte igual. Imagen: `antes-despues.jpg`.
**Sin corregir:** las letras «DUKE/KTM» eran ilegibles en 512 px y se quitaron; el faro no tiene interior; los bordes del subchasis y del resorte se deshilachan un poco de cerca; el subchasis sigue naranja y el marco negro (en la foto, blanco y naranja); superficies sin sombras horneadas ni dibujo en la llanta. Textura 2K de Tripo sería lo único que traería calcas y faro reales. No se midió la velocidad (baja 99 KB).

## Con la textura 8K (3-dic, mediodía)
`duke200_textura2.glb?v=2&meshopt=1`, 1.295 KB (v4: 848), por defecto. Ficha `duke200_8k.json`; fuente en `privado/tripo/duke200/duke200-textura8k.glb` (copia soldada; el original desapareció de Downloads). 2 rondas, ~145 s por armado. La ficha de 512 px sirvió: misma malla. El GLB v4 sigue en `modelos/`.
- Vuelven KTM y DUKE, faro con interior, motor, disco, escape, reflector, KTM del radiador y dibujo de llantas. La luz horneada se quita con `aplana` (divide por la luminancia lisa) o `tono` + `fino`.
- Letras: calca por téxel con filo claro fino; legibles en blanco y azul; en negro se leen por el contorno (tenue).
- Verificado en el visor: azul, blanca y negra, sillín y rines elegidos, luces y Rayos X, sin errores de consola. NMAX 1 y 2 byte a byte iguales.
- Falta: marco negro y subchasis naranja (foto: naranja y blanco); el deflector conserva las arrugas de la malla; no se midió la velocidad (+447 KB) ni se probó en celular.
- En el panel, el service worker mostró «Sin conexión» con el servidor arriba; se quitó su registro en el panel para poder ver. Sin diagnosticar.
