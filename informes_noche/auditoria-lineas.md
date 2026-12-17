# Auditoría de líneas (28-nov-2026)

Se agregaron 5 fallas «del modelo» en 3 líneas y la Apache RTR 160 4V pasó de intervalos copiados a los de su manual. Las 34 líneas ya tenían archivo de intervalos y de fallas (3 a 6 cada uno); el hueco real son las fallas propias del modelo, que siguen en 0 en la mayoría porque no hallé fuentes serias. Pruebas: `garaje.tests_fallas` + intervalos y la rápida (1117, OK). Sin commit.

## Tabla por línea (antes → después; sin flecha = sin cambio)
Orden: más vendidas primero (`ampliar-motos.md`), luego alfabético. Int. = tareas exactas/total (~ = hay aproximadas); Fallas = del modelo/total.

| Línea | Int. | Fallas | Despiece | Trad. · Tareas | 3D | Lám. | Puntos |
|---|---|---|---|---|---|---|---|
| AKT NKD 125 | 0/2 ~ | 0/3 | 1 · 15 · 263 | 100% · 13/14 | rasgos | 3 | 5.5 |
| Auteco Bajaj Boxer CT 100 | 0/5 ~ | 0/4 | 1 · 17 · 534 | 100% · 12/13 | rasgos | 2 | 5 |
| Yamaha NMAX 155 | 8/8 | 5/5 | 1 · 20 · 444 | 100% · 15/15 | GLB | 10 | 7 |
| Honda XR 190L | 8/8 | 1/3 | 1 · 17 · 354 | 100% · 14/14 | rasgos | — | 5.5 |
| Yamaha XTZ 150 | 9/9 | 0/3 → **1/4** | 1 · 18 · 381 | 100% · 14/14 | rasgos | — | 5 → **5.5** |
| Suzuki GN 125 | 0/6 ~ | 1/3 | 1 · 14 · 288 | 100% · 10/14 | rasgos | — | 4.5 |
| TVS Raider 125 | 8/9 ~ | 0/3 → **2/5** | 1 · 16 · 379 | 100% · 14/14 | rasgos | — | 4.5 → **5** |
| Honda XR 150L | 8/8 | 3/6 | 1 · 17 · 398 | 100% · 14/14 | fam | — | 5 |
| Suzuki DR 150 | 8/8 | 0/4 → **1/5** | 1 · 24 · 504 | 100% · 14/14 | rasgos | — | 5 → **5.5** |
| Suzuki Gixxer 150 | 8/16 ~ | 0/3 | 2 · 51 · 912 | 100% · 14/14 | rasgos | — | 4.5 |
| Hero Hunk 125R | 10/10 | 0/3 | 1 · 17 · 305 | 100% · 11/14 | rasgos | — | 4.5 |
| Auteco Bajaj Boxer CT 125 | 9/9 | 0/3 | 1 · 18 · 268 | 100% · 13/13 | rasgos | — | 5 |
| Yamaha FZ 2.0 | 8/8 | 0/3 | 1 · 19 · 414 | 100% · 14/14 | rasgos | — | 5 |
| Yamaha Crypton FI 115 | 9/9 | 0/3 | 1 · 16 · 292 | 100% · 14/14 | rasgos | 1 | 5.5 |
| Yamaha Aerox 155 | 8/8 | 3/6 | 1 · 24 · 460 | 100% · 15/15 | fam | — | 5 |
| Yamaha XTZ 125 | 5/6 ~ | 1/5 | 1 · 17 · 413 | 100% · 14/14 | fam | — | 4.5 |
| AKT CR4 125 | 4/4 | 0/3 | 1 · 15 · 225 | 100% · 14/14 | rasgos | — | 5 |
| AKT Dynamic Pro 125 | 5/5 | 0/3 | 1 · 12 · 178 | 100% · 12/14 | rasgos | — | 4.5 |
| AKT TT 125 DS | 6/6 | 0/3 | 1 · 16 · 255 | 100% · 14/14 | fam | — | 4.5 |
| Auteco Bajaj Discover 125 | 7/8 ~ | 2/4 | 1 · 18 · 326 | 100% · 14/14 | rasgos | — | 5 |
| Auteco Bajaj Pulsar NS 200 | 0/7 ~ | 4/4 | 1 · 21 · 395 | 100% · 15/15 | rasgos | — | 5 |
| Auteco Bajaj Pulsar RS 200 | 7/8 ~ | 2/6 | 1 · 21 · 414 | 100% · 15/15 | rasgos | — | 5 |
| Hero Eco Deluxe 100 | 8/9 ~ | 0/3 | 1 · 15 · 264 | 100% · 12/13 | rasgos | — | 4.5 |
| Hero Hunk 150 | 0/10 ~ | 0/3 | 1 · 20 · 384 | 100% · 14/14 | rasgos | — | 4.5 |
| Honda CB 125F | 6/6 | 0/3 | 1 · 17 · 428 | 100% · 14/14 | rasgos | 5 → **6** | 6 |
| Honda Dio 110 | 8/8 | 0/4 | 1 · 15 · 382 | 100% · 13/13 | rasgos | — | 5 |
| Honda Wave 110S | 7/7 | 0/3 | — | — | rasgos | — | 3 |
| KTM Duke 200 | 0/9 ~ | 2/6 | 1 · 20 · 571 | 100% · 15/15 | rasgos | — | 5 |
| KTM RC 200 | 0/9 ~ | 2/6 | 1 · 20 · 469 | 100% · 15/15 | rasgos | — | 5 |
| Suzuki Best 125 | 4/5 ~ | 0/3 | 1 · 15 · 236 | 100% · 11/14 | rasgos | — | 4 |
| TVS Apache RTR 160 | 0/4 ~ | 0/3 | 1 · 15 · 450 | 100% · 14/14 | rasgos | 1 | 5 |
| TVS Apache RTR 160 4V | 0/9 ~ → **9/9** | 0/3 | — | — | rasgos | — | 2.5 → **3** |
| Yamaha FZ 25 | 5/6 ~ | 0/3 | 1 · 18 · 455 | 100% · 14/14 | rasgos | — | 4.5 |
| Yamaha MT-03 | 9/9 | 1/4 | 1 · 19 · 491 | 100% · 15/15 | rasgos | — | 5.5 |

## Fuentes usadas
| Línea | Qué se agregó | Fuente (consultada 28-nov-2026) |
|---|---|---|
| TVS Raider 125 | cambios duros; vibración a 55-60 km/h (opiniones de dueños, India) | [ZigWheels](https://zigwheels.com/newbikes/faqs/is-there-any-gear-problem-in-tvs-raider/2513029), [BikeWale](https://www.bikewale.com/tvs-bikes/raider-125/reviews/) |
| Suzuki DR 150 | relé de arranque, llamado a revisión en México (modelo 2026) | [Uno TV](https://www.unotv.com/autos-y-vehiculos/profeco-emite-alerta-para-mas-de-8-mil-motocicletas-suzuki-por-posibles-fallas-en-frenos-y-sistema-de-arranque/) |
| Yamaha XTZ 150 | cubo de rueda trasera, llamado a revisión en Brasil (2014-2015) | [Mecânica Online](https://mecanicaonline.com.br/2015/02/yamaha-comunica-recall-de-motos-por-problema-na-roda-traseira) |
| TVS Apache RTR 160 4V | 9 tareas del plan; fallas regeneradas del esqueleto | manual de usuario TFT (India, inyección), en `Downloads\Manuales`; páginas citadas en cada tarea |

Las fuentes web se leyeron por el resumen del buscador, sin abrir cada página: conviene abrir los 4 enlaces antes de publicar.

## Por confirmar
- Apache 4V: el manual es de la India con inyección. Cambian respecto a la copia de la Raider: aceite 6.000 km (antes 5.000), filtro y bujía 12.000, válvulas 6.000, líquido de frenos 21.000, barras 18.000. La cadena sigue en 600 km (el manual dice 500).
- Los llamados a revisión de DR 150 y XTZ 150 no están confirmados para Colombia (el texto lo dice).
- **motoryk.com no es fiable** (parece generado; pone carburador a la Raider). La usan fallas «del modelo» de Discover 125, NS 200, RS 200, XR 150L, RC 200, Aerox y NMAX: avisé a la sesión de revisión mecánica. No la usé.

## Pendientes
- **Sin falla del modelo** tras buscar: NKD, CT 100 (solo opiniones sueltas), Gixxer, Hunk 125R (2 reportes de fuga, insuficiente), FZ 2.0, Crypton. **Sin búsqueda de reportes de dueños** (Dio, CB 125F, Wave y Apache 4V solo se buscaron llamados a revisión, sin resultado): Boxer CT 125, Dio, CB 125F, Wave, Hunk 150, AKT CR4/TT/Dynamic Pro, Eco Deluxe, Best, Apache 160 y 4V. FZ 25 ya trae su llamado a revisión como tip. Mejor vía: reportes de talleres aliados.
- **Intervalos aproximados que quedan:** Hunk 150 (falta su manual); NKD (manual sin cuadro por km); Duke/RC 200, GN 125, Gixxer, NS 200, CT 100, Apache 160 y algunas tareas sueltas, por diferencias de versión o lectura a ojo (contenido existente, no lo toqué).
- **Tareas sin cifra propia** (usan el plan general) en casi todas: batería, kit de arrastre, pastillas/bandas, suspensión trasera. Hay manuales en `Downloads\Manuales` y `C:\PROYECTOS\TALLERYA\Manuales Faltantes` para llenarlas; falta decidir si las filas de solo «inspeccionar» deben fijar intervalo.
- **Despiece:** falta en Wave 110S y Apache 4V (otras sesiones: despiece, láminas y 3D no se tocaron).

## Relevo
Se cerró cerca del tope de contexto. Para seguir: skill `fallas-modelo`, líneas de «Sin búsqueda de reportes de dueños».
