# Fuentes de las fallas frecuentes: salida de motoryk (28-nov-2026)

Ya no queda ninguna cita a motoryk en `garaje/fallas_frecuentes/*.json`. De 21 fallas y 1 tip: **8 confirmadas con otra fuente, 5 bajadas a «tipo», 8 quitadas** (en 5 de ellas entró otra falla confirmada) y el tip se corrigió. Además se sumaron 5 líneas que no tenían falla propia. `garaje.tests_fallas` (8) y la suite rápida (1129) en verde. Sin commit.

## Fallas que se apoyaban en motoryk
En «fuente vieja», *m* es motoryk (entre paréntesis, las otras que tenía). «Quitada» quiere decir que no apareció una segunda fuente creíble, no que la falla no exista.

| Moto | Falla | Fuente vieja | Fuente nueva | Decisión |
|---|---|---|---|---|
| Discover 125 | Se apaga en frío | m | un solo dueño (xBhp) | Quitada; entra **vibración** (2 dueños: MotorcycleValley, xBhp) |
| Discover 125 | Cadena / arrastre | m (manual, diagnóstico) | [MotorcycleValley 1](https://www.motorcyclevalley.com/review/bajaj-discover-125-drum-user-review-100000km-by-hakim-sarkar/), [2](https://www.motorcyclevalley.com/review/bajaj-discover-125-user-review-by-manikuzzaman/), [xBhp](https://www.xbhp.com/talkies/motorcycle-ownership-experiences/19743-bajaj-discover-125-owners-reviews-and-experiences/page18), manual | Confirmada (3 dueños) |
| Pulsar NS 200 | Se calienta en el trancón | m (manual, ZigWheels) | [BikeWale](https://www.bikewale.com/bajaj-bikes/pulsar-ns/reviews/151945/) (4 dueños), manual | Confirmada (ZigWheels no abrió) |
| Pulsar NS 200 | Clutch patina | m (manual) | diagnóstico, manual | Bajada a «tipo» |
| Pulsar NS 200 | Amortiguador trasero con fuga | m | casos sueltos, uno por pedrada | Quitada |
| Pulsar NS 200 | Eléctrico | m | BikeWale, [xBhp](https://www.xbhp.com/talkies/what-bike/24366-problems-with-pulsar-200-ns) (2 dueños, piezas distintas) | Confirmada y reescrita; **la más débil de las confirmadas** |
| Pulsar RS 200 | Frío / mínimo (inyectores) | m | nada sobre inyectores | Quitada; entra **falla de arranque** ([xBhp](https://xbhp.com/talkies/motorcycle-ownership-experiences/27948-bajaj-pulsar-rs-200-owners-review-and-experience/page376) 3 dueños, [BikeWale](https://www.bikewale.com/bajaj-bikes/rs-200/reviews/234404/) 1) |
| Pulsar RS 200 | Golpe en el link trasero | m | nada | Quitada; entra **vibración** (BikeWale, 2 dueños) |
| KTM RC 200 | Estator / no carga | m | un solo dueño | Quitada |
| KTM RC 200 | Sello de la bomba de agua | m | nada | Quitada; la de **calentamiento** pasa de «tipo» a «modelo» (BikeWale [1](https://www.bikewale.com/ktm-bikes/rc-200/reviews/208393/), [2](https://www.bikewale.com/ktm-bikes/rc-200-2020/reviews/156172/)) |
| XR 150L | Tensor de distribución | m | nada | Quitada |
| XR 150L | Carburador / frío | m | [BikerGuides](https://bikerguides.com/honda-xr-150-common-problems/), [foro XR150L](https://www.xr150lforum.com/threads/cold-start-issue-looking-for-suggestions.89/) | Confirmada, reescrita como arranque en frío (el foro no abrió: solo extracto) |
| XR 150L | Válvulas | m (manual, diagnóstico) | manual, diagnóstico | Bajada a «tipo» |
| Aerox 155 | Batería quieta | m | [GridOto](https://www.gridoto.com/read/224171342/terungkap-penyakit-aki-yamaha-aerox-155-connected-soak-ada-di-otaknya), [Suara](https://www.suara.com/otomotif/2026/10/22/171538/fitur-canggih-ini-bikin-aki-yamaha-nmax-rajin-tekor-mending-dicabut-saja) | Confirmada; causa corregida (módulo Y-Connect, versiones Connected) |
| Aerox 155 | Fuga en barras | m | nada | Quitada; entra **sello del cigüeñal con aceite en la CVT** ([taller 1](https://otomotifnet.gridoto.com/read/232949393/murah-kok-sil-kruk-as-yamaha-aerox-155-disarankan-rutin-ganti-biar-enggak-rembes?page=all), [taller 2](https://www.gridoto.com/read/223392816/tarikan-yamaha-aerox-155-terasa-slip-bisa-jadi-komponen-ini-sudah-minta-diganti)) |
| Aerox 155 | Correa gastada | m (manual, diagnóstico) | manual, diagnóstico | Bajada a «tipo» |
| NMAX 155 | Tiembla al salir | m (GridOto) | GridOto [1](https://otomotifnet.gridoto.com/read/232815442/tips-ampuh-mencegah-cvt-yamaha-nmax-gredek-segera-cek-komponen-ini), [2](https://www.gridoto.com/read/222470605/yamaha-nmax-muncul-gejala-gredeg-di-cvt-ini-penyebabnya?page=all) (el mismo taller) | Confirmada; se quitó «es de lo que más reportan los dueños» |
| NMAX 155 | Correa gastada | m (manual, GridOto) | manual, diagnóstico | Bajada a «tipo» |
| NMAX 155 | Frío / mínimo (inyector) | m (manual) | diagnóstico, manual | Bajada a «tipo» |
| NMAX 155 | Batería quieta | m | Suara | Confirmada; causa corregida (antes culpaba a la llave inteligente) |
| NMAX 155 | Fuga en barras | m | casos sueltos | Quitada (quedan 4 fallas) |
| NMAX 155 | Tip: limpieza de la CVT | m (GridOto) | [GridOto servicio](https://www.gridoto.com/read/224261029/bagian-cvt-yamaha-nmax-wajib-servis-secara-berkala-biayanya-murah-sob) | Corregido a «cerca de cada 10.000 km» |

## Líneas que no tenían falla propia
| Moto | Falla nueva | Fuente | Respaldo |
|---|---|---|---|
| Yamaha FZ 2.0 | Arranque eléctrico | [PricesOfIndia](https://compare.pricesofindia.com/problems/yamaha-fz-s-fi-version-2), [xBhp](https://www.xbhp.com/talkies/help-me/30101-self-start-problem-in-yamaha-fzs-fi-version-2-0) | ~15 dueños; fuerte |
| Honda Dio 110 | Arranque y batería | [PricesOfIndia](https://compare.pricesofindia.com/problems/honda-dio-110) | ~7 dueños, un solo sitio |
| TVS Apache RTR 160 | Vibración | [BikeWale](https://www.bikewale.com/tvs-bikes/apache-160/reviews/145542/), [BikeAdvice](https://bikeadvice.in/tvs-apache-rtr-160-ownership-review-dinesh/) | 5 dueños; versión casi nunca indicada |
| Suzuki Gixxer 150 | Cambios duros | [BikeWale](https://www.bikewale.com/suzuki-bikes/gixxer-2014-2018/reviews/160194/) | 2 dueños; débil, generación 2014-2018 |
| Honda CB 125F | Óxido en escape y metales | [Bennetts](https://www.bennetts.co.uk/bikesocial/reviews/bikes/honda/cb125f-2015-review-used-price-spec) | revista que recoge reportes; clima británico, 2015-2020 |

## Límites de lo verificado
- Casi todo es de India, Indonesia o Reino Unido; **no hay fuentes colombianas**. Las versiones pueden diferir (Dio, CB 125F, XR 150L carburada).
- No se hallaron manuales ni boletines del fabricante que confirmen estas fallas; tampoco llamados a revisión en Colombia (una búsqueda).
- Las páginas se leyeron con un lector automático (resumen por subagente), no a ojo. ZigWheels y Team-BHP devolvieron 403 y no se citan.
- Son reseñas de usuarios no verificados. Conviene confirmar con talleres aliados, empezando por NS 200 eléctrico, Gixxer y CB 125F.

## Siguen sin falla propia
- Buscadas ahora, sin respaldo suficiente: NKD (solo blog de repuestos y empresa de peritaje), Boxer CT 100 (un taller, casos sueltos), Crypton FI y Wave 110S (videos o un solo dueño), Hunk 150.
- Sin búsqueda en esta ronda: Boxer CT 125, Hunk 125R, Eco Deluxe, Best 125, Apache 160 4V, FZ 25 y las AKT CR4, TT y Dynamic Pro.

## Pendiente fuera de este encargo
`.claude/skills/fallas-modelo/SKILL.md` todavía recomienda motoryk como fuente (paso 2 y ejemplo de formato) y `garaje/fallas.py` lo usa de ejemplo en su comentario. Mientras no se cambie, una sesión nueva puede volver a usarlo.
