# Índice /motos/ en tarjetas (29-nov, sin commit)

![/motos/ a 1280 px](indice-motos.png)

## Qué cambió
- 44 tarjetas en grilla (2 columnas a 375 px, 4 a 1280), agrupadas por marca: ícono por tipo, modelo, cc y tipo, y marcas
  «Guía por km», «Fallas», «Despiece», «3D». No hay miniaturas de moto, así que van íconos SVG propios.
- Buscador por nombre («nkd125» = «NKD 125») y filtro por tipo (incluye «Semiautomática», que también existe).
  Sin JavaScript se ocultan y salen todas las motos; los enlaces siguen en el HTML, con las mismas URL y datos para Google.
- «3D» se lee de `MODELOS_TRIPO` en `moto3d/glb.js` (única lista).
- Archivos: `garaje/motos_publico.py`, `motos_publico/indice.html`, `motos_publico/_iconos_tipo.html` (nuevo),
  `static/garaje/js/motos-indice.js` (nuevo), `css/secciones/garaje.css` (bloque `.mi-*`), `tests_motos_publico.py` (+2).

## Velocidad (/motos/, 375 px, 4G, CPU ×4, carga fría)
| Medida | Antes | Después |
|---|---|---|
| Servidor | 18 ms, 1 consulta | 57–70 ms, 3 consultas |
| HTML (gzip) | 8,2 KB | 10,5 KB |
| CSS br | 79 KB | 79 KB (ya pasaba el tope de 60 antes) |
| JS br | 14 KB | 15 KB |
| FCP / LCP, 2 corridas antes y 4 después | 2,4–3,9 / 2,4–5,2 s | 2,6–3,9 / 2,7–3,9 s (descartada una de 12 s) |

Los tiempos varían más de 30 % entre corridas (máquina compartida): no se puede afirmar diferencia en FCP/LCP.

## Revisión
- revisar-ux (script en Chrome sin ventana, 1280 y 375): sin scroll horizontal ni desbordes; los hallazgos son de la
  barra, el pie y la barra inferior, ya existentes. Buscador, filtro y estado vacío probados en ambos anchos.
- Pruebas: focalizadas 15/15; suite rápida 1218 OK.

## Pendientes (fuera del encargo)
- En celular la lista sigue larga (~6.700 px); el buscador y el filtro lo compensan.
- En `glb.js` el patrón «mt[ _-]*0?3(?!\d)» pierde la barra dentro de la cadena de JavaScript (queda `(?!d)`); hoy no afecta.
- El 3D se ve en el garaje, no en la página pública de la moto.

## Caché del servidor (29-nov, segunda ronda, sin commit)
| /motos/ en el servidor | Antes | Después |
|---|---|---|
| `servidor.py` (mejor de 3) | 30–70 ms, 3 consultas (0 repetidas) | 7–14 ms, 1 consulta |
| Mediana de 60 pedidos | ~24 ms (solo con datos en caché ~21 ms) | 12–15 ms |
| HTML | 62,3 KB (10,5 gzip) | igual |

- Se guardan los datos de las tarjetas y su HTML (1 h). La llave cambia con: fecha y número de los JSON de intervalos y
  fallas, `glb.js`, `diagramas.py`, `motos_publico.py`, el interruptor de fallas, los despieces («generacion» que ya
  existía) y marca, línea o tarea de mantenimiento (señales en `garaje/apps.py`). La única consulta lee esas dos marcas.
- Cada visita solo mira las fechas de los archivos (~1 ms), sin abrirlos.
- Los cambios con `queryset.update` no avisan: salen al vencer la hora. Cambiar solo la plantilla de las tarjetas con
  Redis pide vaciar la caché o esperar la hora.
- El primer pedido tras un cambio arma todo (en frío, ~1 s con la carga del proceso).
- Pruebas: focalizadas 16/16 (incluye invalidación); suite rápida 1221 OK antes de guardar el HTML (después, solo las focalizadas).
