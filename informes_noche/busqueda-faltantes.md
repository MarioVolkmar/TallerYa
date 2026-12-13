# Búsqueda de documentos faltantes (12-dic-2026)

**Descargados 28 PDF** en `manual_despiece/` (13-dic), autorizados por Mario. Solo en local (fuera de git). Sin cuentas, sin pagos, sin captcha, sin commit, nada importado. La sección 00 es la lista completa con tamaño y fuente; la 0 da las páginas de mantenimiento; las 1 a 4 son la búsqueda original (lo que allí dice «no descargado» queda reemplazado por esta lista).

## Ronda 4 (13-dic): búsqueda, carga y lo que sigue sin fuente
Sin commit. PDF nuevos solo en local. Regla del usuario aplicada: si no está la referencia exacta, sirve otra de la misma línea, marcada como aproximada. No se tocaron la NMAX (intervalos) ni la Pulsar 180.

### Para decidir (Mario)
1. **Cinco PDF de todomecanica** (NKD, TT, Boxer 100, Dio, FZ16): salieron por enlaces directos sin captcha, pero las páginas del sitio piden reCAPTCHA antes de descargar. No se ha cargado nada de ellos; si no los quieres, bórralos.
2. **XTZ 150 (manual del propietario Yamaha Brasil 2025, Crosser S/Z Flex):** bajado a la carpeta temporal; el modo automático bloqueó copiarlo. Comando:
```powershell
Copy-Item "C:\Users\volkm\AppData\Local\Temp\claude\s\189717538213\scratchpad\xtz\c.pdf" "C:\dev\TallerYa\manual_despiece\yamaha-xtz150\xtz150-crosser-s-z-2025-brasil-manual-propietario.pdf"
```
3. La ficha de la BWS dice freno trasero de tambor y el catálogo BA54 trae disco. La de la Hunk 160R 4V dice refrigeración por aire y el folleto dice aceite.

### Por moto
| Moto | Encontrado | Cargado | Sigue sin fuente |
|---|---|---|---|
| Apache RTR 160 4V | propietario Auteco Colombia | intervalos (ya nada aproximado) | manual de servicio; DOT y cc de horquilla siguen de India |
| Libero 125 | propietario YBR125Z Argentina 2022-24; taller YBR125ED 2005 | intervalos con la YBR125Z (aproximados) | propietario de Colombia |
| BWS 125 | propietario Zuma 125 2020 EE. UU. | intervalos (aproximados); el filtro de aire se queda en 6.000 km (la Zuma dice 20.000) | propietario de Colombia; servicio |
| Hunk 160R 4V | — (catálogo 2V ya en disco) | despiece 2V: 28 láminas, 474 partes, aproximado; sin culata, levas, válvulas, cigüeñal ni horquilla | catálogo 4V; 29 partes sin nombre en español |
| Hunk 125R | catálogo completo (Bolivia 2025) | freno delantero (del catálogo propio), batería y bomba de aceite (Bolivia 2025) | — |
| Eco Deluxe 100 | catálogo i3S Latam 2022 | culata y bujía (i3S, aproximada) | servicio |
| GN 125 | servicio 1990 (inglés) | pieza representativa de llanta delantera | bandas, llanta y amortiguador traseros en el catálogo |
| NKD 125, Boxer CT 100, Dynamic Pro, Best 125 | NKD y Boxer: manuales de taller antiguos (todomecanica) | piezas representativas (batería, llantas); Dynamic Pro: suspensión delantera | bujía de la Best 125 |
| TT 125 DS, Dio 110, FZ 2.0, XR 150L | manuales de taller de versiones anteriores | nada (ver punto 1; XR: es un anexo) | — |
| XTZ 150 | propietario Brasil (punto 2) | nada | servicio |
| Victory One | — | — | manual de servicio (solo Scribd) |
| NMAX 155 | — | — | servicio (manualslib con anti-robot: GPD150 2015) |
| TVS Sport 100, Raider 125, Apache 160 | — | — | servicio |
| Discover, Pulsar NS/RS, XTZ 125 | listados en todomecanica tras captcha | — | servicio |
| CR4 125, Wave 110S, Hunk 150, KTM Duke/RC 200, CB 125F | — (Wave 2015 fechado, sin bajar: http://www.heropostventa.com.bo/Catalogos/WAVE_110_S_2015_ACTUAL.pdf) | — | servicio |

**Fallas frecuentes:** 14 líneas sin falla propia revisadas (2 búsquedas cada una); ninguna fuente propia suficiente. Se corrigieron datos desfasados y textos de seguridad en sus JSON. Pulsar 180 sin tocar.

Al importar en producción hay que correr también los mapas nuevos (Hunk 160R 2V, Hunk 125R Bolivia, Eco i3S).

### Archivos nuevos en `manual_despiece/`
tvs-apache-rtr-160 (4V Colombia) · yamaha-libero-125 (YBR125Z AR; YBR125ED taller) · yamaha-bws-125 (Zuma 2020) · suzuki-gn-125 (servicio 1990) · hero-hunk-125r (catálogo Bolivia 2025) · hero-eco-deluxe-100 (catálogo i3S) · akt-nkd-125, akt-tt-125, auteco-bajaj-boxer-ct-100, honda-dio-110, yamaha-fz-2-0, honda-xr-150l (taller).

## Ronda 3 (13-dic): lo que faltaba
Libre, sin cuentas, pagos ni captchas. Sin importar ni commit. Si algo de abajo contradice las secciones antiguas, vale esto.

### Descargados (en `manual_despiece/`)
| Ruta | MB | Fuente | Tipo | Páginas útiles |
|---|---|---|---|---|
| `akt-special-110/akt_manual-garantias-colombia.pdf` | 16.1 | https://aktmotos.com/docs/manual-de-garantias-motos-akt.pdf | oficial AKT | 15-33: cupones de revisión por km (500-1.000, 3.000-3.500, 5.500-6.000…) con rejilla Ajustar/Verificar/Limpiar/Cambiar (p. 16 y siguientes, rotada). **Es la tabla que faltaba**; es general para AKT, sirve también para NKD, CR4, TT y Dynamic |
| `akt-special-110/akt_special-110-2025-colombia-manual-propietario.pdf` | 12.9 | https://aktmotos.com/wp-content/uploads/2026/09/Manual-Usuario-AK-110-Ajustes-Agosto-2025-Curvas.pdf | oficial AKT (110 Special X) | escaneado; 46 remite al manual de garantía |
| `akt-special-110/akt_special-110x-2026-colombia-manual-propietario.pdf` | 29.8 | https://aktmotos.com/wp-content/uploads/2026/11/Manual-Usuario-Special-110X-Baja.pdf | oficial AKT | 39-42, 49, 52 |
| `yamaha-nmax-155/nmax-155-bbe-2024-colombia-manual-propietario.pdf` | 3.5 | https://www.incolmotos-yamaha.com.co/wp-content/uploads/2025/05/3409.pdf | oficial Incolmotos (BBE-F8199-S0) | 76, 133, 138 (mantenimiento); torques sueltos 86-96, 110. No es manual de servicio |
| `honda-cb-125f/cbf125m-2009-shop-manual-archive-tercero.pdf` | 22.8 | https://archive.org/details/honda-cbf-125-m-9-shop-manual | tercero; shop manual Honda | 109 págs. con torques (404 en total; desde la 11-18). **Es la CBF125M 2009**, no la CB 125F colombiana: contrastar antes de usar un valor |
| `honda-cb-125f/cbf125-chassis-torques-archive-tercero.pdf` | 0.05 | mismo ítem de archive.org | tercero | 1 pág. de torques de chasis |

**Para borrar a mano:** en `akt-special-110/` quedaron tres archivos de 4,5 KB que son páginas de error 403, no PDF (`akt-manual-garantias-colombia.pdf`, `special-110-2025-…`, `special-110x-2026-…`, los que NO empiezan por `akt_`). El borrado me fue denegado. En Descargas hay además copias de los tres `akt_*.pdf`.

### Comprobados con OCR (prioridad 4)
| Archivo | Resultado |
|---|---|
| `pulsar-ns200-as200-mexico-manual-propietario.pdf` | Sí es Pulsar NS200/AS200 (199,5 cc), Rev. 00 de mayo 2015. Mantenimiento: págs. 28, 35-36, 50 |
| `hunk-160r-4v-guatemala-manual-propietario.pdf` | Sí es Hunk 160R 4V (163,24 cc). Mantenimiento: págs. 47, 49-50, 55; torques: 49-74 |

### Ya estaba en disco
- **Crypton:** `yamaha-crypton-fi-115/manual-taller-crypton-fi-115.pdf` (199 p.; 48 con torques, desde la 9, 19-28). No hay que buscar más.

### Sigue sin hallarse
| Qué | Dónde se buscó ahora | Enlace pendiente |
|---|---|---|
| Catálogo de partes Hunk 160R 4V | Google (es/en, Latinoamérica y «Xtreme 160R 4V»), Hero Colombia (su «catálogo» es la ficha de 1 p.), heropostventa.com.bo (ya carga por http: tiene Hunk 160 2V, 150, 200R y 125 2025, no 4V), Mundimotos (vende repuestos, sin catálogo) | Scribd 913859599 (cuenta) |
| Manual de servicio Victory One | Google, Auteco (solo propietario y partes), vbook.pub | Scribd 408202586 (cuenta); https://vbook.pub/documents/01-manual-de-servicio-victory-onepdf-42m8pyv078o1 (se quedó en «Redirecting…», sitio dudoso) |
| Propietario BWS 125 Colombia | Selector de Incolmotos (ya no lista BWS), Google, códigos F8199, SlideShare (es la 1CE que ya está) | manualslib.es/manual/498650 (verificación anti-robot); Scribd 702209489 |
| Propietario Libero 125 Colombia | Selector y ficha de Incolmotos (solo catálogo de partes, ya en disco), Google | Scribd 374767056 (cuenta) |
| Servicio NMAX | Google, archive.org (solo tablas DTC y eléctrico) | https://www.manualslib.com/manual/2549615/Yamaha-N-Max-Gpd150-A-2015.html y /4649544/Yamaha-Nmax-2022.html (verificación anti-robot); toromotos.net (visor incrustado, sin descarga comprobada) |
| Servicio XTZ 150 | Google, archive.org (solo DTC y eléctrico) | nada libre |
| Servicio TVS Sport 100 | Google | Studocu (cuenta) |

### Encontrado y no bajado
Catálogos de partes oficiales de Incolmotos de otras versiones BWS: `…/uploads/2018/08/BWS-125_2013.pdf` (58P4), `…/2018/03/YW125X-FI-BA44_2018.pdf`, `…/2018/08/YW125X_2013.pdf` (2DU1), bajo https://www.incolmotos-yamaha.com.co/wp-content.

## 00. Archivos descargados
«Comprobado» = archivo PDF que abre y cuyo texto corresponde al modelo, salvo lo anotado. No se revisaron las tablas a ojo.

### De la marca o de su distribuidor (22)
| Ruta (en `manual_despiece/`) | MB | Fuente | Nota |
|---|---|---|---|
| `auteco-bajaj-boxer-ct-100/boxer-ct100-es-cbs-2026-colombia-manual-propietario.pdf` | 14.6 | https://grupouma.com/colombia/wp-content/uploads/sites/2/2026/04/MU-BOXER-CT-100-ES-CBS-2026.pdf |  |
| `auteco-bajaj-discover-125/discover-2026-colombia-manual-propietario.pdf` | 27.8 | https://grupouma.com/colombia/wp-content/uploads/sites/2/2026/04/MU-DISCOVER-2026.pdf |  |
| `auteco-bajaj-pulsar-180/pulsar-180-neon-fi-colombia-manual-propietario.pdf` | 7.4 | https://grupouma.com/colombia/wp-content/uploads/sites/2/2022/03/Manual-de-Usuario-y-Garantia-PULSAR-180-Neon-FI.pdf |  |
| `auteco-bajaj-pulsar-ns-160/pulsar-ns160-fi-abs-2026-colombia-manual-propietario.pdf` | 5.0 | https://grupouma.com/docs/manual/pulsar-ns160-fi-abs-2026.pdf |  |
| `auteco-bajaj-pulsar-ns-200/ns200-fi-abs-2022-colombia-manual-propietario.pdf` | 7.9 | https://grupouma.com/colombia/wp-content/uploads/sites/2/2022/06/MU-Pulsar-200-NS-FI-ABS-2022.2.pdf |  |
| `auteco-bajaj-pulsar-ns-200/ns200-fi-abs-sc-colombia-manual-propietario.pdf` | 3.7 | https://grupouma.com/docs/manual/manual-pulsar-ns200-fi-abs-sc.pdf |  |
| `auteco-bajaj-pulsar-ns-200/ns200-fi-abs-ug-colombia-manual-propietario.pdf` | 24.3 | https://grupouma.com/docs/manual/pulsar-ns200-fi-abs-ug.pdf |  |
| `auteco-bajaj-pulsar-ns-200/ns200-fi-abs-ug2-2026-colombia-manual-propietario.pdf` | 8.6 | https://grupouma.com/colombia/wp-content/uploads/sites/2/2025/03/MU-Pulsar-200-NS-FI-ABS-2026.pdf |  |
| `auteco-bajaj-pulsar-ns-200/pulsar-ns200-as200-mexico-manual-propietario.pdf` | 9.7 | https://cdn.globalbajaj.com/-/media/Mexico/Documents/Owners-manual/manual-bajaj-pulsar-ns200-y-as200-png.pdf | sin texto: modelo no comprobado; es de México |
| `auteco-bajaj-pulsar-rs-200/rs200-fi-2022-colombia-manual-propietario.pdf` | 16.5 | https://grupouma.com/colombia/wp-content/uploads/sites/2/2022/06/MU-Pulsar-RS200-FI-2022.2.pdf |  |
| `bajaj-boxer-ct125/boxer-ct125-sport-cbs-2026-colombia-manual-propietario.pdf` | 6.9 | https://grupouma.com/colombia/wp-content/uploads/sites/2/2026/04/MU-BOXER-CT-125-SPORT-CBS-2026.pdf |  |
| `hero-eco-deluxe-100/eco-100-colombia-manual-propietario.pdf` | 16.1 | https://heromotos.com.co/wp-content/uploads/2023/09/manual-ECO-100.pdf |  |
| `hero-eco-deluxe-100/eco-deluxe-colombia-manual-propietario.pdf` | 3.1 | https://heromotos.com.co/wp-content/uploads/2023/09/Manual-Eco-Deluxe.pdf |  |
| `hero-hunk-150/hunk150-peru-manual-propietario.pdf` | 6.9 | https://heromotos.com.pe/wp-content/uploads/2022/12/ManualUsuario_Hunk150.pdf |  |
| `hero-hunk-150/hunk150-xtec-colombia-manual-propietario.pdf` | 14.4 | https://heromotos.com.co/wp-content/uploads/2024/11/manualHunk150Xtec.pdf |  |
| `hero-hunk-160r-4v/hunk-160r-2v-fi-2020-bolivia-catalogo-partes-otra-version.pdf` | 8.3 | http://www.accesoparts.com.bo/Catalogos/Catalogo_de_Partes_de_Hunk_160_Apr_2020.pdf | motor de 2 válvulas: **no importar** como 160R 4V |
| `hero-hunk-160r-4v/hunk-160r-4v-guatemala-manual-propietario.pdf` | 5.1 | https://heromotos.com.gt/wp-content/uploads/2024/05/ManualUsuario-Hunk160R4V.pdf | texto ilegible: modelo no comprobado |
| `ktm-duke-200/duke200-2023-colombia-manual-propietario.pdf` | 3.7 | https://media.autecomobility.com/recursos/pdf/manuales/KTM/56002912_MANUAL_GARANTIA_200_DUKE_L.pdf |  |
| `ktm-duke-200/duke200-my22-colombia-manual-propietario.pdf` | 34.0 | https://media.autecomobility.com/recursos/pdf/manuales/KTM/56002474_MANUAL_GARANTIA_200_DUKE_NG_MY22.pdf |  |
| `ktm-rc-200/rc200-my22-colombia-manual-propietario.pdf` | 32.8 | https://media.autecomobility.com/recursos/pdf/manuales/KTM/56002476_MANUAL_GARANTIA_DGTAL_KTM_RC_200_MY22.pdf |  |
| `tvs-apache-rtr-160/apache-rtr160-2v-colombia-manual-propietario.pdf` | 3.3 | https://media.autecomobility.com/recursos/pdf/manuales/tvs/56002839_MANUAL_GARANTIA_DTAL_APACHE_160_2V_%20V2_RG_OK.pdf |  |
| `yamaha-fz-3-0/fz-3-0-bgk-colombia-manual-propietario.pdf` | 3.4 | https://www.incolmotos-yamaha.com.co/wp-content/uploads/2024/02/FZ15-ABS-Version-3.pdf |  |

### De terceros: tiendas y repositorios (6)
upmotos.com es una tienda de repuestos Bajaj (los catálogos traen el texto de Auteco/Bajaj, pero no es la web de la marca). Los otros dos son copias subidas por terceros.

| Ruta (en `manual_despiece/`) | MB | Fuente | Nota |
|---|---|---|---|
| `auteco-bajaj-pulsar-180/pulsar-180-gt-2014-2018-colombia-catalogo-partes.pdf` | 14.9 | https://upmotos.com/wp-content/uploads/2026/09/Manual-PULSAR-180-2014-2018-UG-GT.pdf |  |
| `auteco-bajaj-pulsar-180/pulsar-180-neon-2021-colombia-catalogo-partes.pdf` | 22.4 | https://upmotos.com/wp-content/uploads/2026/09/Manual-PULSAR-180-2021-NEON.pdf |  |
| `auteco-bajaj-pulsar-ns-160/pulsar-ns160-carburada-2017-2021-colombia-catalogo-partes.pdf` | 33.4 | https://upmotos.com/wp-content/uploads/2026/09/Manual-PULSAR-NS160-2017-2021-CARBURADA.pdf |  |
| `auteco-bajaj-pulsar-ns-160/pulsar-ns160-fi-2019-2025-colombia-catalogo-partes.pdf` | 12.9 | https://upmotos.com/wp-content/uploads/2026/09/Manual-PULSAR-NS160-2019-2025-FI-NO-ABS-FRENO-DISCO-TRASERO.pdf |  |
| `honda-cb-110/cb110-manual-todomecanica-tercero.pdf` | 1.5 | https://www.todomecanica.com/component/k2/download/7273_8fb02033e4b3c27e21200fc1b9abcf03.html | dice «Honda CB 110, manual del propietario, 2010»; mantenimiento en págs. 47 y 50 |
| `yamaha-libero-125/ybr125-custom-manual-servicio-archive-tercero.pdf` | 15.8 | https://archive.org/download/manual-de-servicio-ybr-125-custom/MANUAL_DE_SERVICIO_YBR_125_CUSTOM.pdf | manual de servicio YBR125 2008 (otra carrocería); mantenimiento en págs. 61 y 64-65 |

### No bajado
- **Con cuenta:** Scribd y Studocu (incluye catálogo Hunk 160R 4V y servicio Victory One).
- **Con captcha:** manuales de taller de todomecanica (YW125 2016 y 2009, YBR125ED 2005).
- **Falló:** manual YBR125ED de motomundohn.com (sin respuesta, 3 intentos).
- manualslib (CB 110): solo lectura en línea; ya no hace falta.

## 0. Descargado y verificado
Páginas = número de página del PDF donde se menciona mantenimiento periódico (búsqueda automática de texto, para ubicar la tabla; no revisadas a ojo).

| Carpeta / archivo | Págs. | Mantenimiento en |
|---|---|---|
| `auteco-bajaj-pulsar-180/pulsar-180-neon-2021-colombia-catalogo-partes.pdf` | 78 | catálogo |
| `auteco-bajaj-pulsar-180/pulsar-180-gt-2014-2018-colombia-catalogo-partes.pdf` | 108 | catálogo (GT y UG) |
| `auteco-bajaj-pulsar-180/pulsar-180-neon-fi-colombia-manual-propietario.pdf` | 61 | 23-24, 32-34, 43 |
| `auteco-bajaj-pulsar-ns-160/pulsar-ns160-fi-2019-2025-colombia-catalogo-partes.pdf` | 83 | catálogo |
| `auteco-bajaj-pulsar-ns-160/pulsar-ns160-carburada-2017-2021-colombia-catalogo-partes.pdf` | 99 | catálogo |
| `auteco-bajaj-pulsar-ns-160/pulsar-ns160-fi-abs-2026-colombia-manual-propietario.pdf` | 70 | 34, 37-38, 46 |
| `ktm-duke-200/duke200-my22-colombia-manual-propietario.pdf` | 313 | 103-106 |
| `ktm-duke-200/duke200-2023-colombia-manual-propietario.pdf` | 175 | 68-71 |
| `ktm-rc-200/rc200-my22-colombia-manual-propietario.pdf` | 321 | 99-102 |
| `yamaha-fz-3-0/fz-3-0-bgk-colombia-manual-propietario.pdf` | 100 | 42-43, 51-68 |
| `auteco-bajaj-boxer-ct-100/boxer-ct100-es-cbs-2026-colombia-manual-propietario.pdf` | 59 | 22-23, 31, 41 |
| `bajaj-boxer-ct125/boxer-ct125-sport-cbs-2026-colombia-manual-propietario.pdf` | 62 | 22-23, 31, 44 |
| `auteco-bajaj-discover-125/discover-2026-colombia-manual-propietario.pdf` | 52 | 22-23, 30, 39 |
| `auteco-bajaj-pulsar-ns-200/ns200-fi-abs-ug2-2026-colombia-manual-propietario.pdf` | 79 | 36, 38-39, 49 |
| `auteco-bajaj-pulsar-ns-200/ns200-fi-abs-2022-colombia-manual-propietario.pdf` | 68 | 27-29, 40 |
| `auteco-bajaj-pulsar-ns-200/ns200-fi-abs-ug-colombia-manual-propietario.pdf` | 72 | 29-31, 42 |
| `auteco-bajaj-pulsar-ns-200/ns200-fi-abs-sc-colombia-manual-propietario.pdf` | 79 | 36, 38-39, 49 |
| `auteco-bajaj-pulsar-rs-200/rs200-fi-2022-colombia-manual-propietario.pdf` | 69 | 27-30, 40-42 |
| `hero-hunk-150/hunk150-xtec-colombia-manual-propietario.pdf` | 85 | 40, 43-44, 49 |
| `hero-hunk-150/hunk150-peru-manual-propietario.pdf` | 71 | 32-34, 39 |
| `hero-eco-deluxe-100/eco-deluxe-colombia-manual-propietario.pdf` | 62 | 29-31, 39 |
| `hero-eco-deluxe-100/eco-100-colombia-manual-propietario.pdf` | 72 | 30, 41, 56-57 |
| `tvs-apache-rtr-160/apache-rtr160-2v-colombia-manual-propietario.pdf` | 81 | 31-33, 37 |
| `hero-hunk-160r-4v/hunk-160r-4v-guatemala-manual-propietario.pdf` | 94 | el texto sale ilegible al extraerlo: leer como imagen |

## Ojo antes de descargar
- **Hunk 160R 4V:** los dos `*-catalogo-partes.pdf` de `manual_despiece/hero-hunk-160r-4v/` son fichas comerciales de 1 página. No importarlos.
- **NS 160:** el manual Colombia 2022 **ya está en disco** (`manual_despiece/auteco-bajaj-pulsar-ns-160/pulsar-ns160-fi-2022-colombia-manual-propietario.pdf`; mencionan el plan de mantenimiento las págs. PDF 4, 28, 37-40, 49 y 65). Los intervalos actuales citan el manual de India: se pueden rehacer con este sin descargar nada.
- Pulsar 180, NS 160 y NS 200 tienen varias versiones: escoger la que coincida con la ficha (frenos, carburada o FI, año).

## 1. Catálogos de partes (despiece)
| Moto | Qué es | Enlace (fuente) | Guardar como (en `manual_despiece/`) |
|---|---|---|---|
| Pulsar 180 | Partes, Neon 2021 (Colombia, UMA) | https://upmotos.com/wp-content/uploads/2026/09/Manual-PULSAR-180-2021-NEON.pdf | `auteco-bajaj-pulsar-180/pulsar-180-neon-2021-colombia-catalogo-partes.pdf` |
| Pulsar 180 | Partes, UG GT 2014-2018 | https://upmotos.com/wp-content/uploads/2026/09/Manual-PULSAR-180-2014-2018-UG-GT.pdf | `auteco-bajaj-pulsar-180/pulsar-180-gt-2014-2018-colombia-catalogo-partes.pdf` |
| NS 160 | Partes, FI 2019-2025 sin ABS, disco trasero | https://upmotos.com/wp-content/uploads/2026/09/Manual-PULSAR-NS160-2019-2025-FI-NO-ABS-FRENO-DISCO-TRASERO.pdf | `auteco-bajaj-pulsar-ns-160/pulsar-ns160-fi-2019-2025-colombia-catalogo-partes.pdf` |
| NS 160 | Partes, carburada 2017-2021 | https://upmotos.com/wp-content/uploads/2026/09/Manual-PULSAR-NS160-2017-2021-CARBURADA.pdf | `auteco-bajaj-pulsar-ns-160/pulsar-ns160-carburada-2017-2021-colombia-catalogo-partes.pdf` |
| Hunk 160R **4V** | Catálogo de repuestos Colombia «HUNK 160 4V ACRB (Pre-Release)», 247 p. Es el que se necesita | https://es.scribd.com/document/913859599/CATALOGO-DE-REPUESTOS-HUNK-160-4V | **Requiere cuenta de Scribd**: lo tendría que bajar Mario |
| Hunk 160R **2V** | Catálogo FI BSVI abr-2020 (distribuidor Hero Bolivia). Otra moto (2 válvulas): solo de respaldo | http://www.accesoparts.com.bo/Catalogos/Catalogo_de_Partes_de_Hunk_160_Apr_2020.pdf | no recomendado |

## 2. Manuales con tabla de mantenimiento
| Moto | Qué es | Enlace (fuente) | Guardar en |
|---|---|---|---|
| Duke 200 | Manual y garantía en español, MY22 (Auteco) | https://media.autecomobility.com/recursos/pdf/manuales/KTM/56002474_MANUAL_GARANTIA_200_DUKE_NG_MY22.pdf | `ktm-duke-200/` |
| Duke 200 | Otra edición, 2023 | https://media.autecomobility.com/recursos/pdf/manuales/KTM/56002912_MANUAL_GARANTIA_200_DUKE_L.pdf | `ktm-duke-200/` |
| RC 200 | Manual y garantía MY22 (Auteco) | https://media.autecomobility.com/recursos/pdf/manuales/KTM/56002476_MANUAL_GARANTIA_DGTAL_KTM_RC_200_MY22.pdf | `ktm-rc-200/` |
| FZ 3.0 | Manual del propietario BGK-F8199-S0 (Incolmotos) | https://www.incolmotos-yamaha.com.co/wp-content/uploads/2024/02/FZ15-ABS-Version-3.pdf | `yamaha-fz-3-0/` |
| Libero 125 | Manual YBR125ED 4P2-F8199-S3 (distribuidor Yamaha Honduras; no es Colombia) | https://www.motomundohn.com/assets/taller/Manuales%20de%20Usuario/_250cc/4P2-F8199-S3%20YBR125ED%20MANUAL%20DE%20USUARIO.pdf | `yamaha-libero-125/` |
| Boxer CT 100 | Manual y garantía ES CBS 2026 (UMA Colombia) | https://grupouma.com/colombia/wp-content/uploads/sites/2/2026/04/MU-BOXER-CT-100-ES-CBS-2026.pdf | `auteco-bajaj-boxer-ct-100/` |
| NS 200 | Manual FI ABS UG2 2026 (UMA) | https://grupouma.com/colombia/wp-content/uploads/sites/2/2025/03/MU-Pulsar-200-NS-FI-ABS-2026.pdf | `auteco-bajaj-pulsar-ns-200/` |
| NS 200 | Manual FI ABS 2022 / UG / SC | https://grupouma.com/colombia/wp-content/uploads/sites/2/2022/06/MU-Pulsar-200-NS-FI-ABS-2022.2.pdf · https://grupouma.com/docs/manual/pulsar-ns200-fi-abs-ug.pdf · https://grupouma.com/docs/manual/manual-pulsar-ns200-fi-abs-sc.pdf | ídem |
| Hunk 150 | Manual Hunk 150 Xtec (Hero Colombia) | https://heromotos.com.co/wp-content/uploads/2024/11/manualHunk150Xtec.pdf | `hero-hunk-150/` |
| Hunk 150 | Manual Hunk 150 (Hero Perú) | https://heromotos.com.pe/wp-content/uploads/2022/12/ManualUsuario_Hunk150.pdf | `hero-hunk-150/` |
| NS 160 | Manual FI ABS 2026 (UMA), más nuevo que el que hay | https://grupouma.com/docs/manual/pulsar-ns160-fi-abs-2026.pdf | `auteco-bajaj-pulsar-ns-160/` |
| Pulsar 180 (extra) | Manual 180 Neon FI Colombia | https://grupouma.com/colombia/wp-content/uploads/sites/2/2022/03/Manual-de-Usuario-y-Garantia-PULSAR-180-Neon-FI.pdf | `auteco-bajaj-pulsar-180/` |
| CB 110 | Manual Honda CB 110 (tercero; edición sin verificar) | https://www.todomecanica.com/component/k2/download/7273_8fb02033e4b3c27e21200fc1b9abcf03.html | `honda-cb-110/` |

CB 110, otras copias (con cuenta): https://es.scribd.com/document/398148629/Manual-Del-Propietario-Honda-CB-110 · https://www.studocu.com/co/document/universidad-de-medellin/fisica-i-mecanica-y-calor/anexo-ar-manual-de-motocicleta/101681102 (2010).

## 3. Victory One, manual de servicio del motor
| Qué | Enlace | Estado |
|---|---|---|
| «Manual de Servicio Victory One 100»: su índice trae clutch y volante (cap. 5) y clutch semiautomático y transmisión (cap. 6) | https://es.scribd.com/document/408202586/01-Manual-de-Servicio-Victory-One-pdf | **Requiere cuenta de Scribd**; torques sin verificar |

No se halló otra copia fuera de Scribd (solo publicaciones sueltas de Facebook).

## No encontrado
| Qué | Dónde se buscó |
|---|---|
| Catálogo Hunk 160R 4V de descarga libre | Google (es/en, Perú, Guatemala, Honduras, Bolivia), heromotos.com.co, herorepuestos.com, heromotocorp.com (solo manuales del dueño), Raznova. heropostventa.com.bo/idxCatalogos.aspx no cargó en Chrome: quedó sin revisar |
| Manual del propietario BWS 125 de Colombia | Google, incolmotos-yamaha.com.co/manuales (lo que aparece como `YW125*` y `BWS-125_2013.pdf` parece catálogo de partes, sin verificar), blucru. Solo hay copias en Scribd/SlideShare: https://es.scribd.com/document/702209489/BWS-125 · https://es.slideshare.net/slideshow/bwsyw125-manual-del-propietariopdf/256184690 |
| Manual Libero 125 de Colombia | Google e Incolmotos; solo copia en Scribd: https://es.scribd.com/document/374767056/Manual-Libero-125-2013-pdf |
| Manual oficial CB 110 (Honda Colombia) | Google; motos.honda.com.co/mi-moto-honda/mantenimiento no incluye la CB 110 en su selector |

## 4. Segunda ronda (noche del 12-dic)

### Hallazgos nuevos
| Moto | Qué es | Enlace | Nota |
|---|---|---|---|
| CB 110 | Manual del propietario en español, 93 p. «Programa de mantenimiento» desde la **pág. 50**, legible en línea sin cuenta | https://www.manualslib.com/manual/541445/Honda-Cb110.html?page=50 | Lo mejor para quitar el plan prestado de la CB 125F. Se puede leer sin bajar nada; la tabla aún no se transcribió. Falta confirmar año y mercado |
| CB 110 | Owner's manual CB Twister (misma familia, India, inglés/hindi) | https://www.manualslib.com/manual/541444/Honda-Cb-Twister.html · https://www.scribd.com/document/887476520/Honda-Cb-Twister-110-Owners-Manuel-English-Hindi | Respaldo |
| Apache RTR 160 **2V** | Manual y garantía oficial Auteco (hoy se usa el de la 4V) | https://media.autecomobility.com/recursos/pdf/manuales/tvs/56002839_MANUAL_GARANTIA_DTAL_APACHE_160_2V_%20V2_RG_OK.pdf | Guardar en `tvs-apache-rtr-160/` |
| Eco Deluxe 100 | Manuales Hero Colombia | https://heromotos.com.co/wp-content/uploads/2023/09/Manual-Eco-Deluxe.pdf · https://heromotos.com.co/wp-content/uploads/2023/09/manual-ECO-100.pdf | `hero-eco-deluxe-100/` |
| Boxer CT 125 | Manual Sport CBS 2026 (UMA) | https://grupouma.com/colombia/wp-content/uploads/sites/2/2026/04/MU-BOXER-CT-125-SPORT-CBS-2026.pdf | `bajaj-boxer-ct125/` |
| Discover 125 | Manual 2026 (UMA) | https://grupouma.com/colombia/wp-content/uploads/sites/2/2026/04/MU-DISCOVER-2026.pdf | `auteco-bajaj-discover-125/` |
| RS 200 | Manual FI 2022 (UMA) | https://grupouma.com/colombia/wp-content/uploads/sites/2/2022/06/MU-Pulsar-RS200-FI-2022.2.pdf | `auteco-bajaj-pulsar-rs-200/` |
| BWS 125 | Manual de taller YW125 2016 (tercero, descarga anunciada como gratis, 34,6 MB; no probada) | https://www.todomecanica.com/manuales/23879-yamaha-manual-de-taller-yamaha-yw-125-2016.html | También hay YW125CB 2009 (11 MB) en la misma web: https://www.todomecanica.com/manuales/23710-yamaha-manual-de-taller-yamaha-yw-125cb-2009.html |
| Libero 125 | Manual de taller YBR125ED 2005 (tercero, 10 MB) | https://www.todomecanica.com/manuales/24182-yamaha-manual-de-taller-yamaha-ybr-125ed-2005.html | |
| Libero 125 | Manual de servicio YBR125 Custom (archive.org, sin cuenta) | https://archive.org/details/manual-de-servicio-ybr-125-custom | Otra carrocería |
| Hunk 160R 4V | Manual Hero Guatemala (versión etanol) | https://heromotos.com.gt/wp-content/uploads/2024/05/ManualUsuario-Hunk160R4V.pdf | Solo de contraste: ya está el de Colombia |

### Ya en el computador, fuera del proyecto
`C:\Users\volkm\Downloads\Manuales y Catalogos Faltantes\manual-usuario-garantia-AK-110.pdf`: manual de la **AKT Special 110**, hoy con plan prestado de la Wave 110S. No se copió (copiarlo ya había sido negado antes). Se puede leer desde ahí.

### Sigue sin hallarse
- **Catálogo Hunk 160R 4V libre:** solo Scribd (913859599).
- **Manual de servicio Victory One:** solo Scribd (408202586). Se buscó además en SlideShare, archive.org y Google sin Scribd.
- **Manual del propietario colombiano de BWS 125 y Libero 125:** Incolmotos, Yamaha Perú/Argentina/Brasil vía Google, motomundohn (tiene YBR125ED y catálogos, no BWS propietario en lo visto).
- manualslib pidió verificación anti-robot en su página de listado; no se tocó (el manual CB 110 sí abrió).

## Relevo: qué falta
1. **Mario:** si quiere los dos de Scribd (catálogo Hunk 160R 4V y servicio Victory One), bajarlos con su cuenta.
2. Sin descargar nada: rehacer la NS 160 con el manual colombiano en disco, la Special 110 con el de Descargas y la CB 110 leyendo manualslib pp. 50-51.
3. Antes de importar: escoger la versión de Pulsar 180, NS 160 y NS 200 que coincida con la ficha, y revisar a ojo las tablas de mantenimiento.
4. Por buscar si aún interesa: heropostventa.com.bo/idxCatalogos.aspx (no cargó); manual BWS de Colombia preguntando a Incolmotos o a un concesionario.

## Relevo (13-dic, cierre)
Búsqueda y descargas terminadas; la sesión pasó el tope de contexto. Falta, en sesiones nuevas: importar despiece de Pulsar 180 y NS 160 (escoger versión según la ficha), rehacer intervalos con los manuales colombianos (incluida CB 110 con el de 2010 y Special 110 con el de `Descargas`), y decidir sobre los dos documentos de Scribd. Nada de pruebas: no se tocó código.
