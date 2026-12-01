# Catálogo: las 10 motos ★ (29-nov-2026)

Hecho: ficha, intervalos y fallas. Sin despiece, láminas ni 3D. Sin commit.

## Estado de pruebas
- Focalizadas (`garaje.tests_fallas`, `ArchivosIntervalosTests`): **14 OK**.
- Rápida (`--exclude-tag=lenta --parallel 1`): 1.191 pruebas, **1 falla**: `garaje.tests_colores_fabrica.ColoresFabricaTests.test_todas_las_lineas_del_catalogo_tienen_colores`. Las 10 líneas nuevas no tienen colores en `garaje/colores_fabrica.py` (**pendiente**; no estaba en el encargo, no se inventaron y otra sesión tiene ese archivo modificado).
- En paralelo, la suite se cae con `TypeError: cannot pickle 'traceback' object` cuando hay una falla (oculta cuál es): usar `--parallel 1`.
- Suite completa (con `lenta`): **no se corrió**; hace falta porque hay migración.

## Migración
`garaje/migrations/0045_diez_lineas_mas_vendidas.py` (depende de `0044_plan_que_aprende`, de otra sesión). Ya aplicada en la base local. Fuentes de cada ficha en su docstring.

## Moto por moto
| Línea (slug) | Ficha | Intervalos | Fallas | Motor hermano probable |
|---|---|---|---|---|
| AKT Special 110 (`akt_special_110`) | manual (copia de terceros) | 3 del manual (aceite, cadena, líquido) + 7 de la Wave 110S; todo aprox. | solo tipo | Familia horizontal 1P52FMH / Honda C100-C110 → Wave 110S. **Indicio débil**: repuestos que cruzan ([culata 1p52fmh y carburador Wave C100/AKT 110](https://es.made-in-china.com/co_myparts/product_Akt110-Motorcycle-Spare-Part-Engine-Parts-Complete-Gasket-Cylinder-Gasket_ysosoeeoyy.html)); ninguna fuente lo afirma |
| TVS Sport 100 (`tvs_sport_100`) | manual Auteco | **manual** (10) | solo tipo | Ninguno en el catálogo (no se halló fuente) |
| Victory One (`victory_one`) | manual Auteco ONE MP, 97 cc | **manual** (11) | solo tipo | Sin fuente; no asignar |
| Honda CB 110 (`honda_cb_110`) | **parcial**: [Digimotos](https://www.digimotosdecolombia.com/comprar/cb-110-std) | **todo aprox.** de la CB 125F (no hay manual) | solo tipo | Sin fuente. La CB 125F se usó solo por marca y cilindraje cercano |
| Pulsar NS 160 (`auteco_bajaj_pulsar_ns_160`) | manual Bajaj India | manual India, **aprox.** (9) | 2 del modelo (fuga de aceite, cadena) | Sin fuente de motor; chasis familia NS (NS 200, que es líquida: no heredar motor) |
| Yamaha BWS 125 (`yamaha_bws_125`) | manual YW125 | YW125 otro mercado, **aprox.** (9) | solo tipo | Ninguno confirmado |
| Hunk 160R 4V (`hero_hunk_160r_4v`) | manual Hero Colombia | **manual** (11) | 1 del modelo (vibración) | Ninguno en el catálogo |
| Yamaha FZ 3.0 (`yamaha_fz_30`) | manual FZ-S V3 (Argentina) | manual Argentina, **aprox.** (9) | 1 del modelo (vibración) | FZ 2.0 (FZN150, 149 cc): inferencia por código, sin fuente consultada |
| Yamaha Libero 125 (`yamaha_libero_125`) | manual YBR125ED 2010 | YBR125ED europea, **aprox.** (9); aceite bajado a 3.000 (manual: 6.000) | solo tipo | **XTZ 125** (mismo motor 124 cc 54×54, [Wikipedia XT125R](https://en.wikipedia.org/wiki/Yamaha_XT125R) lo dice de la YBR125; [Yamaha XTZ125](https://global.yamaha-motor.com/business/omdo/products/xtz125e/)) |
| Pulsar 180 (`auteco_bajaj_pulsar_180`) | manual de exportación | exportación, **aprox.** (8) | solo tipo | Sin fuente |

Las 10 tienen archivo de fallas porque una prueba lo exige; las «solo tipo» salen de `esqueleto_fallas` (nada inventado). Si la sesión de «motor hermano / tipo» cambia esa regla, se pueden borrar.

## Por confirmar
- Ficha: doble amortiguador de CB 110 (sin fuente directa); freno trasero de Pulsar 180 (tambor en el manual; la 180 Neon FI colombiana trae disco); CB 110 con disco delantero en algunas versiones; mono de NS 160 y BWS 125 (no literal en el manual); años en Colombia (no investigados salvo Victory One desde 2017 y CB 110 desde 2009; FZ 3.0 «2019 aprox.» sin fuente y [Yamaha la presentó en 2024](https://global.yamaha-motor.com/revsplus/news/202404/incolmotos_colombia.html): confirmar).
- Fallas del modelo: vienen de opiniones de dueños en India, pocas (FZ 3.0 y Hunk con 2 fuentes cada una). No pasaron por revisión de `mecanico`.
- Intervalos: no pasaron por revisión de `mecanico`. La NS 160: cifras leídas del cuadro en imagen; revisar bujía (cambio) y filtro. Manuales con paginación tomada del PDF: verificar páginas si se citan.

## Descargas para el usuario (catálogos de partes y manuales)
- TVS Sport 100: https://blog.auteco.com.co/wp-content/uploads/2026/11/CATALOGO-DE-PARTES-100-SPORT-ELS-KLS-11.26.pdf
- Victory One MP: https://blog.auteco.com.co/wp-content/uploads/2026/11/CATALOGO_ONE_MP_-5-11-2026.pdf (otras versiones en https://www.auteco.com.co/blog/post/manuales-de-partes-de-vehiculos-y-propietarios)
- AKT Special 110: https://aktmotos.com/catalogo-de-partes/ y https://aktmotos.com/manuales/ (bloquean la lectura automática)
- BWS 125 y Libero: https://motoblu.co/catalogo-de-partes/ («YW125 BWS», «YBR125E Libero»)
- Pulsar NS 160, manual Colombia (>10 MB, no se pudo leer): https://grupouma.com/colombia/wp-content/uploads/sites/2/2022/06/MU-Pulsar-NS-160-FI-2022.2.pdf ; catálogo: https://auteco.com.co/referencia-catalogo-pdf/pulsar-ns-160-fi
- Hunk 160R 4V (catálogo Perú): https://heromotos.com.pe/wp-content/uploads/2024/08/catalogo-HUNK160R-4VALVULAS-082024.pdf
- CB 110, FZ 3.0 y Pulsar 180: sin catálogo oficial hallado.

## Documentos y fotos reunidos (29-nov, 2.ª ronda)

Reemplaza la lista «Descargas para el usuario» de arriba. PDF en `manual_despiece/<carpeta>/` (carpeta con guiones); fotos en `FOTOS_MODELADO_TRIPO/<slug>/` (fuentes en `FUENTES.csv`). Solo local. Manual de servicio: no se halló ninguno oficial para las 10 (búsqueda corta).

| Moto (carpeta) | Catálogo de partes | Manual del dueño | Servicio | Fotos lat. / 3-4 / frente / atrás |
|---|---|---|---|---|
| `akt-special-110` | **Falta** (bloqueado, ver abajo) | **Falta** (bloqueado) | No hallado | ✔ ✔ ✔ ✔ (Special 110 X) |
| `tvs-sport-100` | ✔ Auteco 2026, 83 p | ✔ Auteco (ELS), 93 p | No hallado | ✔ ✔ ✔ ✔ (versión KLS, rines de radios) |
| `victory-one` | ✔ Auteco ONE MP 2026, 90 p | ✔ Auteco, 79 p | No hallado | ✔ ✔ ✔ ✔ (MP TK facelift; 3/4 izquierdo) |
| `honda-cb-110` | Parcial: **CBF110 Twister 2011-14** (accesoparts, Bolivia), 131 p; confirmar que sea la misma moto | **Falta** | No hallado | 474 px (+ CB Twister 630 y 711 px) / ✔ en calle (750 px); 3/4 trasero Twister 697 px / parcial (video) / **sin vista recta** |
| `auteco-bajaj-pulsar-ns-160` | **Falta** | ✔ Colombia 2022 (grupouma), 67 p; India BS6, 60 p | No hallado | ✔ ✔ ✔ ✔ (Colombia, FI ABS UG roja) |
| `yamaha-bws-125` | ✔ Motoblu: BWS FI BA54 2018 y X FI BA45 2020 | Otro mercado (YW125 1CE), 80 p | No hallado | fondo negro o con texto (700 px) / ✔ (y 947 px) / estudio parcial 500x600 / estudio recto 400x300 |
| `hero-hunk-160r-4v` | **Falta** (los 2 «catálogos» son fichas comerciales de 1 p) | ✔ Hero Colombia, 93 p | No hallado | ✔ ✔ ✔ ✔ |
| `yamaha-fz-3-0` | ✔ Motoblu BGK2 2024 y BGK5 2026 (FZN150-A) | **Falta** (enlace del argentino abajo) | No hallado | ✔ ✔ ✔ ✔ (Colombia, azul; lat./frente/atrás son render del visor 3D, 800 px) |
| `yamaha-libero-125` | ✔ Motoblu 1BV3 2013 | Europa YBR125ED 2010, 82 p (de clubybr.es, no es distribuidor) | No hallado | ✔ limpia YBR125E 694 px / 540 px / entera, en picado (YBR 125 ED 2012) / ✔ entera (ED 2011 y Diversion) |
| `auteco-bajaj-pulsar-180` | **Falta** | ✔ exportación (globalbajaj), 16 p | No hallado | ✔ ✔ ✔ ✔ (Colombia, 180 Neon FI negra, 942-1000 px) |

### Pendiente para el usuario
- **AKT Special 110** (la terminal recibe 403 y el panel del navegador no guarda el archivo; descargar a mano en `manual_despiece/akt-special-110/`; tamaños sin medir):
  - Catálogo (elegir «Colombia» y «Special» en https://aktmotos.com/catalogo-de-partes/): https://aktmotos.com/catalogos/110SpecialX-110NVX%20CBS%20-2024-2026.pdf ; anteriores: https://aktmotos.com/catalogos/AK%20110NVX%202017%20CATALOGO%20DE%20PARTES.pdf y https://aktmotos.com/catalogos/AK%20110NV%202012-2016%20CATALOGO%20DE%20PARTES.pdf
  - Manuales: https://aktmotos.com/wp-content/uploads/2026/11/Manual-Usuario-Special-110X-Baja.pdf y https://aktmotos.com/wp-content/uploads/2026/09/Manual-Usuario-AK-110-Ajustes-Agosto-2025-Curvas.pdf
  - Decidir qué versión es la línea (la ficha dice disco/tambor).
- **NS 160**: https://auteco.com.co/referencia-catalogo-pdf/pulsar-ns-160-fi tiene el certificado vencido (no se forzó). Resto: copias en Scribd (registro).
- **Pulsar 180 y Hunk 160R 4V**: sin catálogo de partes oficial; Pulsar 180 solo en Scribd; para Hunk pedirlo a Hero o a un distribuidor.
- **FZ 3.0, manual** (Yamaha Argentina, oficial; descarga negada por permisos, tamaño sin medir): https://www.yamaha-motor.com.ar/modelo/descargar-manual-de-servicio/fz-s-fi-v3-0, → `manual_despiece/yamaha-fz-3-0/`.
- **Libero 125, manual**: `ybr125ed-2010-europa-manual-propietario.pdf` salió de un club de dueños (clubybr.es), fuera del criterio «marca o distribuidor»; no se pudo mover (permiso negado). Decidir si se borra.
- **CB 110, fotos** (2.º intento, 29-nov): nuevas en `referencia/`: dos laterales y un 3/4 trasero de la **CB Twister India** (maxabout; se ve igual salvo detalles, confirmar). **No se halló vista recta de atrás ni frente entero** en buena calidad. Anteriores: lateral Zigwheels (474 px), 3/4 de Wikimedia Commons (CC BY-SA 3.0, autor Glesce), frente parcial de video. Confirmar versión disco/tambor.
- **Renombrar** (el comando fue negado por el clasificador de permisos y se dejó así): en `hero-hunk-160r-4v/`, `*-colombia-catalogo-partes.pdf` y `*-peru-catalogo-partes.pdf` no son catálogos de partes sino fichas comerciales. **No importarlos como despiece.**
- **Fotos para Tripo (2.º intento):** BWS 125: frente y atrás de estudio de la FI (ficha oficial archivada en Wayback; `frente_fi_estudio.jpg` solo carenado, `atras_fi_estudio.jpg` pequeña y sin rueda) y 3/4 947 px; **no hay lateral limpio sin texto ni frente/atrás enteros ≥800 px**. Libero: `referencia/lateral_der_limpia_ybr125e.jpg` (gráficos distintos), atrás entero ×2 y frente en picado de Wikimedia Commons (fondos reales); sin 3/4 >540 px nuevo (sirve `tres_cuartos_estudio.jpg`, 1280 px). No se reemplazaron `1_lateral`/`2_tres_cuartos`: usar las de `referencia/` al generar. En este intento no se revisaron videos nuevos de YouTube. CB 110 y BWS: convienen fotos propias.
- Las fotos reemplazadas quedaron en `<moto>/referencia/anterior/` (no se borró nada).
- **`FUENTES.csv` revisado (29-nov):** 249 filas, ninguna apunta a un archivo inexistente (se quitó la del recorte de XTZ 125). 190 archivos coinciden por imagen con su URL; 3 de otras 4 con error de certificado coinciden en peso exacto (la 4.ª, lateral de Libero, está reducida); la 3/4 de XTZ 125 es recorte declarado. Se agregaron 28 filas de PNG que son copia de `1_lateral`/`2_tres_cuartos` y 10 fotos nuevas. **Sin fuente registrada:** `referencia/lateral_der.png` de Hunk 125R, Dio, Crypton y FZ 2.0. **Sin URL verificable:** 3 fotos de Galgo de Boxer CT 100 (solo nombre de archivo). Renders/videos (Sketchfab, YouTube) no se comparan por imagen. `aerox/giro360/` y `mt_03/extra/` tienen una fila por carpeta.
- Las fotos tienen derechos del fabricante (galgo.com, Incolmotos) o del autor del video (YouTube), salvo las de Wikimedia; solo referencia local.

## Notas
- (1.ª ronda) Los PDF se leyeron con la herramienta de lectura web, que guarda una copia temporal fuera del repo; no se guardó nada en `manual_despiece/` ni en el proyecto.
- `esqueleto_fallas` pone una fecha fija (18-nov) en `revisado`; en las 3 editadas se cambió a 29-nov.

## Colores de fábrica y suite completa (29-nov, sesión posterior)
Agregados en `garaje/colores_fabrica.py` (reemplaza lo «pendiente» de arriba). El primero es el color por defecto; el orden no refleja ventas y los tonos hex son aproximados (las fuentes solo dan nombres).

| Línea | Colores | Fuente | Solidez |
|---|---|---|---|
| AKT Special 110 | Azul, Gris, Negro, Verde | [Galgo 110X](https://www.galgo.com/co/motos/CO938-akt-motos-special-110x), [Galgo 110](https://www.galgo.com/co/motos/CO3808-akt-motos-special-110) | distribuidor |
| TVS Sport 100 | Negro, Azul, Gris | [Galgo](https://www.galgo.com/co/motos/CO2748-tvs-sport-100-els-2025) | distribuidor |
| Victory One | Negro, Azul, Blanco, Rojo | [El Carro Colombiano 2017](https://elcarrocolombiano.com/motos/victory-one-auteco-la-moto-popular-desarrollada-en-colombia/) | prensa, lanzamiento |
| Honda CB 110 | Rojo, Azul, Gris | [Digimotos](https://www.digimotosdecolombia.com/comprar/cb-110-std) | débil: nombres de archivo de las fotos |
| Pulsar NS 160 | Negro, Azul, Gris, Rojo | [Galgo](https://www.galgo.com/co/motos/CO1049-bajaj-pulsar-ns-160-fi-abs) | distribuidor |
| BWS 125 | Negro, Azul, Rojo, Amarillo, Naranja | [Tecnoautos 2013](https://tecnoautos.com/motos/yamaha/yamaha-bws-125-2013-colombia/) | portal de fichas, 2013 |
| Hunk 160R 4V | Negro, Gris, Rojo | [Galgo](https://www.galgo.com/co/motos/CO1996-hero-hunk-160r-4v) (negro); [Soymotero](https://soymotero.net/co/novedades/noticias/hero-hunk-estrena-ediciones-especiales-en-colombia/) | gris y rojo: de la familia Hunk, no explícitos para la 160R |
| FZ 3.0 | Azul, Gris, Negro | [Galgo](https://www.galgo.com/co/motos/CO1547-yamaha-fz-version-3.0-2025) | distribuidor |
| Libero 125 | Negro, Azul, Rojo, Blanco | fichas 2013: [Tecnoautos RV](https://tecnoautos.com/motos/yamaha/nueva-yamaha-libero-125-rv-2013/) y [Libero 2013](https://tecnoautos.com/motos/yamaha/nueva-yamaha-libero-125-2013/) | portal; leído en resumen de búsqueda |
| Pulsar 180 | Negro, Rojo | [Bajaj Ecuador](https://www.bajajauto.com/es-ec/bikes/pulsar-180) | **otro país**: no hubo fuente colombiana |

- Suite completa (`manage.py test --parallel 1 -v 1`): **1246 pruebas OK** (346 s).
- Después se cambió la prueba que exigía un archivo de fallas por línea (`garaje.tests_fallas`): ahora una línea sin archivo debe mostrar nivel motor o tipo. Se repitieron solo `tests_fallas` y `tests_colores_fabrica`. Los archivos de fallas existentes no se tocaron. Sin commit.

### Refuerzo de colores flojos (29-nov; reemplaza esas 3 filas de la tabla)
No se obtuvo ninguna lista de colores de la marca o el importador (Honda redirige, Hero no cargó los colores, no se halló Pulsar en Auteco). Fuentes colombianas de terceros:

| Línea | Colores | Fuente | Quitado |
|---|---|---|---|
| Honda CB 110 | Negro, Rojo, Azul, Verde | [TecnoAutos 2011](https://tecnoautos.com/motos/honda/honda-cb-110/), [TecniMotos 2016](https://tecnimotos.com/motos/honda/ficha-tecnica-honda-cb-110-tipo-sport/) | Gris |
| Hunk 160R 4V | Negro, Negro y rojo, Negro y lima | [Mundo Hero](https://mundohero.com/producto/hunk-160-r-4v/) (concesionario, 2026); negro: [Galgo](https://www.galgo.com/co/motos/CO1996-hero-hunk-160r-4v) | Gris y Rojo solos |
| Pulsar 180 | Negro, Rojo, Azul, Plata | [DeMotos](https://www.demotos.com.co/ediciones-anteriores-de-motos/auteco-pulsar-180/) (reseña de 2003: generaciones viejas); negro: [Galgo](https://www.galgo.com/co/motos/CO1050-bajaj-pulsar-180-neon-fi) | ninguno (Ecuador ya no es la fuente) |

- Prueba de colores corrida de nuevo tras el cambio. Sin commit.
