# Esquemas interactivos visibles (29-nov-2026)

Sin commit. Todo depende del módulo «Esquemas interactivos del despiece»; apagado no sale nada.

## URL para revisar
- NMAX: http://127.0.0.1:8001/despiece/yamaha-nmax-155/#como-funciona (18)
- Crypton: http://127.0.0.1:8001/despiece/yamaha-crypton-fi-115/#como-funciona (13)
- Pieza: http://127.0.0.1:8001/despiece/yamaha-nmax-155/pieza/disco-de-freno/
- Falla: http://127.0.0.1:8001/motos/yamaha-nmax-155/fallas/cvt-tiembla/
- Garaje: la ficha de una NMAX o Crypton propia → «Piezas y repuestos».

## Sin registro (ajuste del usuario)
- Con el módulo prendido todo se ve sin sesión: despiece, las 31 láminas de NMAX y Crypton (200), fallas con lámina, y la tarjeta «Aprende cómo funciona tu moto» en la página de la moto y en su guía (llevan a la sección completa del despiece, no repiten las 18 tarjetas).
- Para Google: sin `noindex` y las 42 láminas publicadas entran al sitemap del despiece (0 con el módulo apagado).
- http://127.0.0.1:8001/motos/yamaha-nmax-155/ · http://127.0.0.1:8001/motos/yamaha-nmax-155/kilometraje/

## Qué cambió
- Despiece de la moto: sección «Aprende cómo funciona tu moto» arriba, con tarjetas Motor, Transmisión, Frenos y Suspensión y ruedas. Los dibujos quedan bajo «Dibujos y piezas».
- Garaje: tarjeta «Cómo funciona tu <modelo>» al comienzo de «Piezas y repuestos»; en el visor, el enlace bajo el título es ahora el botón «Ver cómo funciona».
- «Ver cómo funciona» en la ficha pública de pieza (163 de 185 en la NMAX, 120 de 153 en la Crypton), en la página del sistema, en la falla pública y en la tarjeta de falla del garaje.
- Falla → lámina: tabla `LAMINAS_DE_TAREA` en `garaje/esquemas.py`. «Batería» no tiene lámina y no muestra enlace.
- Archivos: `garaje/{esquemas,despiece_publico,motos_publico,fallas,views,tests_esquemas}.py`, plantillas `despiece_publico/{moto,pieza,sistema}.html`, `motos_publico/falla.html`, `moto.html`, `_falla_tarjeta.html`, `diagnostico.html` (versión del JS), `despiece.js`, `secciones/garaje.css`, `guias_publico.py`, `motos_publico/{moto,kilometraje,_aprende}.html`, `config/sitemaps.py`.

## Ojo
- **No son solo NMAX y Crypton:** ya hay láminas publicadas de AKT NKD 125 (3), Honda CB 125F (5), Bajaj Boxer CT 100 (2) y TVS Apache 160 (1). Con el módulo prendido, esas motos también muestran la sección. No se ocultaron: decidir si se publican.
- En celular, las 18 tarjetas de la NMAX ocupan más de una pantalla antes de los dibujos.

## Verificación
- Datos reales, prendido y apagado (sin guardar el cambio): garaje, visor, despiece, pieza y falla; apagado, cero enlaces.
- `tests_esquemas` + `tests_despiece_publico` + `tests_motos_publico` + `config`: 66 OK (incluyen los dos estados).
- revisar-ux a 1280 y 375 px: sin desborde ni hallazgos propios. «Ver cómo funciona» en la tarjeta de falla del garaje usa el estilo de enlace de sus vecinos (menor de 44 px, previo).
- El panel del navegador no dejó abrir localhost; se revisó con Chrome sin ventana (Playwright) en un servidor propio, ya cerrado, con cuentas de prueba locales.
- Suite rápida: 1218 OK con `--parallel 1` (arrancó antes del ajuste «sin registro», cubierto por las 66 de arriba). En paralelo no termina: falla una prueba sensible a la carga (consultas o milisegundos de más) y el corredor se cae con `cannot pickle 'traceback' object`.

## Capturas
![Despiece 1280](esquemas-visibles/moto-nmax-1280.jpg)
![Garaje 1280](esquemas-visibles/garaje-nmax-1280.jpg)
![Despiece 375](esquemas-visibles/moto-nmax-375.jpg)
![Garaje 375](esquemas-visibles/garaje-nmax-375.jpg)
![Falla 375](esquemas-visibles/falla-375.jpg)
![Moto sin sesión 375](esquemas-visibles/motos-nmax-375.jpg)
![Guía sin sesión 375](esquemas-visibles/guia-nmax-375.jpg)
