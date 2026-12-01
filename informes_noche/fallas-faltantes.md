# Fallas propias de las líneas que no tenían (29-nov-2026)

Las 34 líneas ya tenían archivo; 14 no tenían ninguna falla «del modelo». Ahora 6 la tienen (16 fallas) y 8 siguen sin respaldo. `garaje.tests_fallas` (8) en verde; suite rápida: 1137 OK (al cerrar, Django falló borrando `default_1.sqlite3`, que ya no estaba; salida 1). Sin commit.

## Agregado
| Línea | Fallas nuevas (alcance «modelo») | Respaldo (dueños) | Fuente |
|---|---|---|---|
| Honda Wave 110S | batería que dura poco; arranque en frío; frenos cortos | ~12; 4; ~11. Argentina, carburador | [motos0km](https://motos0km.com.ar/fichas-tecnicas/honda/wave-110-s/) |
| Hero Hunk 150 | caja dura; vibración; se apaga | ~11; 6; 4. Argentina, carburador | [motos0km](https://motos0km.com.ar/fichas-tecnicas/hero/hunk-150/) |
| Yamaha FZ 25 | caja/clutch; vibración o ruido; freno esponjoso | 12; 8; 6. India | [BikeWale](https://www.bikewale.com/yamaha-bikes/fz25/reviews/), [Rushlane](https://www.rushlane.com/yamaha-fz25-review-by-owner-25000-kms-12282448.html) |
| TVS Apache RTR 160 4V | freno con ruido o poca mordida; calentamiento; vibración | 11; 6; 4. India | [BikeWale](https://www.bikewale.com/tvs-bikes/apache-rtr-160-4v/reviews/) |
| Hero Hunk 125R | fuga de aceite; cambios duros | 3 y ~7 (reforzada; la fuga sigue siendo modesta). India, como Xtreme 125R | [BikeWale](https://www.bikewale.com/hero-bikes/xtreme-125r/reviews/), [equivalencia](https://mundomotor.bike/novedades/hero-hunk125r-extreme-la-125-que-esta-cambiando-las-reglas-del-juego/) |
| Hero Eco Deluxe 100 | cuesta prender o se apaga; vibración | ~5 y ~7 (reforzada). India, como HF Deluxe | [BikeWale](https://www.bikewale.com/hero-bikes/hf-deluxe/reviews/) |

## Refuerzo de Hunk 125R y Eco Deluxe (29-nov, segunda ronda)
Las cuatro fallas se confirmaron con más dueños y se mantienen. Todo el respaldo es de un solo sitio (BikeWale, India); BikeDekho y ZigWheels no abrieron.

Dueños por página de BikeWale (`/reviews/…`):
- Hunk 125R, fuga: 763609, 1000631, page/11 (Ranjith C). No se contó un reporte de «baja el aceite» sin fuga explícita.
- Hunk 125R, caja: 674649, 645115, page/5, page/8, page/9 y dos vistos en la barra lateral de 616663.
- Eco Deluxe, arranque o apagado: 178880, 122400, page/3, page/4, 1192376.
- Eco Deluxe, vibración: 122400, 279503, page/3, page/5, page/6 (dos), page/7.

## Siguen sin falla propia
| Línea | Qué se halló |
|---|---|
| AKT NKD 125 | solo videos y un blog de repuestos |
| Bajaj Boxer CT 100 | casos sueltos (arranque, vibración, freno: uno cada uno) |
| Bajaj Boxer CT 125 | nada (la CT 125X es otra variante) |
| Yamaha Crypton FI 115 | solo Jupiter Z1, sin equivalencia confirmada |
| Suzuki Best 125 | nada |
| AKT CR4 125, TT 125 DS, Dynamic Pro 125 | nada |

Segunda ronda (29-nov): búsqueda en español de foros y talleres colombianos, videos de mecánicos y equivalencias en otros mercados, sin ninguna falla repetida y verificable en las 8. Los grupos de Facebook no son accesibles desde aquí y de YouTube solo se ven títulos y resúmenes. La vía realista: que el usuario o un taller aliado cuente qué les llega, o revisar a mano esos grupos.

## Límites
- No hay fuentes colombianas. La versión que se vende aquí puede diferir (Wave y Hunk 150 de carburador; FZ 25 y Apache 4V de la India); cada archivo lo dice en `nota`.
- Las páginas se leyeron con un lector automático (subagentes), no a ojo; las cifras de dueños son aproximadas. Conviene abrir los enlaces antes de publicar.
- Revisión mecánica: criterios de la skill `mecanico` aplicados al escribir (avisos de frenos, gasolina, motor caliente, batería); sin revisión por una segunda sesión.
- Se esperó a que `revision-mecanica.md` tuviera «Dudas aplicadas» antes de tocar FZ 25 y Apache 4V.
- `informes_noche/fallas-frecuentes.md` remite aquí.
