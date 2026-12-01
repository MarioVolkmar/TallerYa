# Despiece de las 5 motos que faltaban (29-nov)

Sigue a `despiece-motos-nuevas.md` (mismo método: anexo-despiece de `agregar-moto`). Sin commit.

## Resultado
| Línea | Catálogo | Mapa (`garaje/despiece_mapas/`) | Láminas · partes | Tareas |
|---|---|---|---|---|
| AKT Special 110 | AKT «110SpecialX-110NVX CBS 2024-2026» (aktmotos.com), 44 p. Lo bajó el usuario a `Descargas/Manuales y Catalogos Faltantes/` | `akt_special110x_nvx_cbs_2024.json` | 22 · 261 | 14/14 |
| Honda CB 110 | `manual_despiece/honda-cb-110/cb110f-twister-2011-2014-bolivia-catalogo-partes.pdf` (Honda CBF110, 2013) | `honda_cb110_cbf110_2013.json` | 23 · 422 | 13/13 (tambor/tambor: no lleva pastillas ni líquido) |
| Pulsar NS 160 | **No conseguido** | — | — | — |
| Pulsar 180 | **No conseguido** | — | — | — |
| Hunk 160R 4V | **No conseguido** | — | — | — |

### CB 110 = CBF110 (confirmado)
La página de modelos del catálogo (p. 9) trae tipos con código de área **«CO Colombia»** (motor JC47E, chasis ME4JC47… de Honda India), y la CB Twister de Honda India [se vende como CB110 en Colombia](https://en.wikipedia.org/wiki/Honda_CB_Twister). Bujía de serie CPR7EA-9. Se usó la versión de tambor adelante y atrás (la de la ficha): figs. F-13, F-14-30 y F-18.

## Decisiones
- **AKT Special 110:** versión 110X/110NVX CBS (disco adelante, tambor atrás, rines de aspas; igual a la ficha). El aceite cae en la **arandela del tornillo de drenaje** («Arandela Conv M12», ref. siguiente al tornillo). La malla de la bomba de aceite («Filtro Bomba Aceite») queda **sin tarea**: al enlazarla, `tarea_al_sello` le pasaba la tarea al empaque de la bomba, que no se cambia en un cambio de aceite. «Neumatico» = neumático interior (sin tarea), «Llanta» = llanta. Nombres corregidos por `descripciones`: «Kit arrast» → «Kit de arrastre …», y las 3 llantas traseras 2.75-17 salían «delantera» en el visor (la medida se lee como delantera, igual que en la Victory): ahora dicen «trasera». La fig. F-27 aparece dos veces en el PDF (batería y chasis): el lector las junta en una lámina con el dibujo de la batería.
- **CB 110:** mismo criterio que la Wave 110S (malla del filtro de aceite y arandela del drenaje con `aceite`; corona, cadena, unión y piñón con `kit-arrastre`).
- `garaje/despiece_glosario.py` (compartido): 11 entradas nuevas («SEAL SET, FR. FORK» → Retenes de la suspensión delantera, plato del freno, porta corona, taza y tapa del carburador, pito, etc.). Algunas sirven también a la Wave 110S.

## Verificación
- `traducir_despiece` (el del error de nombres en inglés): corrido tras el glosario; **vacíos 6.665 → 6.663**, ninguno borrado; 0 nombres en inglés en el visor de las 2 motos.
- `auditar_tareas_despiece`: 0 sistemas que abren en otra pieza; las 5 tareas sin pieza son de otras motos (Hunk 125R y otras), ninguna de estas dos.
- `auditar.py`: Special 110 y CB 110, traducción 100 %, tareas 14/14 y 13/13.
- Revisión `mecanico` (10+ piezas por moto): enlaces correctos (regla de la primera palabra, arandela y no tornillo, kit completo, templadores con `cadena-lubricar`). Corregido lo anotado arriba.
- Visor: páginas públicas `/despiece/akt-special-110/` y `/despiece/honda-cb-110/` dan 200 con dibujos propios; `/garaje/<pk>/` y `despiece.json` de una moto de prueba de cada línea (borradas al final): todas las láminas con dibujo propio, 26 piezas con estado por moto.
- `precalentar_despiece --max-segundos 0`: **faltan 0** (42 despieces; 36 rearmados porque `traducir_despiece` toca todas las motos; ~54 min con la CPU compartida).
- Pruebas: focalizadas (`DespieceTests`, `tests_despiece_publico`) **18 OK**; suite rápida (`--exclude-tag=lenta --parallel 1`) **1.223 OK**.

## Pendiente para el usuario
| Qué | Detalle |
|---|---|
| Copiar el PDF de la AKT a `manual_despiece/akt-special-110/` | El permiso para copiar desde Descargas fue negado; se importó leyendo `Descargas/Manuales y Catalogos Faltantes/110SpecialX-110NVX CBS -2024-2026 CATALOGO.pdf` (también ahí el manual `manual-usuario-garantia-AK-110.pdf`). Para reenlazar luego, usar esa ruta o la nueva |
| Catálogo Pulsar NS 160 y Pulsar 180 | Bajaj ya no está en Auteco (su página de catálogos no lo lista y el enlace viejo de la NS 160 redirige); Grupo UMA (distribuidor actual) no publica catálogos; globalbajaj.com dio 502 y solo tiene manuales del dueño. Hay copias del catálogo oficial de exportación en sitios de terceros (Scribd y pdfcoffee piden registro; [Rouser NS 160 en una tienda](https://d26lpennugtm8s.cloudfront.net/stores/001/069/610/rte/Bajaj%20Rouser%20NS%20160%20(1).pdf) sin dueño identificable; [Pulsar 180 UG4 en motogaadi](https://motogaadi.com/media/binatrix/brandcatalog/pdfs/p/u/pulsar_180_ug4_2017_02_22_.pdf), portal indio). **Decidir** si se usa alguna o se pide a UMA |
| Catálogo Hunk 160R 4V | Hero no lo publica (solo manuales del dueño de la Xtreme 160R 4V, su gemela india). Opción: catálogo web de [Mintwell](https://mintwellautotech.com/en/catalogue/hero/xtreme-160r-acra) (tienda) con formato `fichas`, que el anexo pide aprobar; o pedirlo a Hero Colombia |
| Producción | Como las otras: datos de piezas solo en la base local e imágenes en `media/` |

## Notas
- `curl` a sitios con certificado vencido fue negado por el clasificador (no se forzó). El panel del navegador sirvió para las búsquedas.
- La lectura del catálogo Honda tarda ~100 s (PDF escaneado con OCR); `--reenlazar` también.
