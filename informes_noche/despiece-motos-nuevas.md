# Despiece de las motos nuevas del catálogo (29-nov)

Paso 4 de `agregar-moto` (anexo-despiece) con `manage.py importar_despiece`. Sin commit. Referencia: `despiece-wave-apache.md`.

## Resultado
| Línea | Catálogo (local, `manual_despiece/`) | Mapa (`garaje/despiece_mapas/`) | Láminas · partes | Tareas |
|---|---|---|---|---|
| Yamaha FZ 3.0 | `yamaha-fz-3-0/fz15-3-0-bgk5-2026-colombia-catalogo-partes.pdf` (BGK5 2026) | `yamaha_fz30_bgk5.json` | 21 · 459 | 14/14 |
| Yamaha Libero 125 | `yamaha-libero-125/libero-125-1bv3-2013-colombia-catalogo-partes.pdf` (YBR125ED 1BV3) | `yamaha_libero125_1bv3.json` | 19 · 380 | 14/14 |
| Yamaha BWS 125 | `yamaha-bws-125/bws125-yw125fi-ba54-2018-colombia-catalogo-partes.pdf` (BWS FI BA54) | `yamaha_bws125_ba54.json` | 17 · 415 | 13/14 en auditar.py (ver avisos) |
| TVS Sport 100 | `tvs-sport-100/tvs-sport-100-els-kls-2026-colombia-catalogo-partes.pdf` (Auteco, nov. 2026) | `tvs_sport100_2026.json` | 16 · 448 | todas |
| Victory One | `victory-one/victory-one-mp-2026-colombia-catalogo-partes.pdf` (ONE MP, Auteco, nov. 2026) | `victory_one_mp_2026.json` | 21 · 380 | todas |

Traducción: 100 % en las Yamaha (auditar.py); las Auteco vienen en español (nombre = descripción del catálogo, como indica el anexo).

**Saltadas:** AKT Special 110, Pulsar NS 160, Pulsar 180 y Hunk 160R 4V (sin catálogo de partes; los dos PDF de la Hunk son fichas comerciales). **Honda CB 110:** el único PDF es de la **CBF110 Twister 2011-14 (Bolivia)**; ninguna fuente confirma que sea la CB 110 de Colombia (Honda Colombia las lista como modelos distintos), así que no se importó para no cargar piezas de otra moto.

## Cambios en código (compartido)
- `garaje/management/commands/importar_despiece.py`:
  - Lector Yamaha: páginas con `/Rotate` (Libero 1BV3) se leen girando las palabras (`_palabras_derechas`) y el encabezado admite el número de página delante («1 FIG. 1 …»). El dibujo de esas páginas (CCITT) salía en negativo al extraerlo: ahora se renderiza su zona.
  - Lector Auteco: la subreferencia «14A 20021972 BATERÍA…» ya no se toma como código (cierra el pendiente «25A/25B» de la Apache; los despieces ya importados no cambian hasta reimportarlos).
- `garaje/management/commands/traducir_despiece.py`: ya no borra el nombre que no está en el glosario (ver «Verificación en el localhost»).
- `garaje/despiece_glosario.py`: «BRAKE SHOE KIT» → Bandas de freno (juego); «JOINT, CHAIN» → Unión de cadena.
- `garaje/tests.py` (`DespieceTests`): `test_auteco_subreferencia_no_es_el_codigo` y `test_yamaha_pagina_girada`.

## Decisiones por moto
- **FZ 3.0:** catálogo solo en español. «CORONA (14T)» de la fig. 12 es el piñón de salida (corregido en `descripciones`); «Juego de cojín de freno» → «Pastillas de freno (juego)» y «Neumático» → «Llanta». Aceite: arandela del drenaje, malla, elemento del filtro y la junta de su tapa. Líquido de frenos delantero en la tapa del depósito (la fig. 29 no vende el diafragma; pieza representativa, como en la FZ 2.0).
- **Libero 125:** mismo criterio que la XTZ 125 (motor hermano). Disco adelante, tambor atrás.
- **BWS 125:** CVT con correa, rodillos y filtro de la caja de la correa (`correa-cvt`); aceite de la transmisión final en la arandela del tornillo de drenaje (fig. 8). La BWS X (BA45 2020) comparte motor, frenos y CVT: no se importó aparte.
- **TVS Sport 100:** versión ELS (rines de aspas, figs. 28 y 30); la KLS de radios usa las mismas bandas, llantas y sprocket. El aceite cae en la malla y su o-ring (el tapón de la malla queda sin tarea).
- **Victory One:** rines de aspas (figs. 29 y 32). En este catálogo «NEUMÁTICO» es el **neumático interior** y «LLANTA» la llanta: la tarea va a la llanta. Aceite en el tapón de drenaje (el catálogo no vende su arandela) y la malla; líquido de frenos en la bomba (no vende el diafragma). «Pastas» → «Pastillas».

## Verificación
- `auditar_tareas_despiece` (su `auditar()` limitado a las 5 líneas): **0 sistemas que abren en otra pieza y 0 tareas sin pieza**. Para la BWS usa las especificaciones del despiece (disco atrás), así que no pide bandas.
- `auditar.py`: FZ 3.0 14/14, Libero 14/14, BWS 13/14, Sport 100 13/13, One 14/14; Trad. 100 % en todas.
- Pruebas: focalizadas (`DespieceTests`, `LectoresDespieceTests`, `SistemasDespieceTests`, `tests_despiece_publico`) 24 OK; **suite rápida 1201 OK**.
- `traducir_despiece` (por el glosario) borró nombres; arreglado y restaurado (ver abajo). En consola Windows hay que correrlo con `PYTHONIOENCODING=utf-8`, o se cae al imprimir la lista de textos sin traducir. `precalentar_despiece --max-segundos 0`: **faltan 0** (40 despieces en caché).
## Verificación en el localhost (segunda ronda, pedida por Ejecutivo)
- **Páginas públicas** `/despiece/{tvs-sport-100,victory-one,yamaha-bws-125,yamaha-fz-30,yamaha-libero-125}/`: 200, con sus sistemas y dibujos propios (preview `tallerya`, 8001).
- **Visor del garaje** (buscador y tareas): el panel del navegador tenía abierta una sesión de taller, que no se tocó. Por eso se revisó con el cliente de Django (`force_login` de `usuario@prueba.com`) sobre 5 motos de prueba (pk 91-95, «PRUEBA despiece», 15.000 km). `/garaje/<pk>/` responde 200 y trae el buscador (`#buscar-pieza`). `/garaje/<pk>/despiece.json` da 200, todas las láminas con dibujo propio, 13-14 tareas enlazadas, y cada sistema vencido abre en su pieza con tarea. **Las motos de prueba se borraron al final.**
- **Corregido tras verlo:**
  - TVS Sport 100: la rueda delantera usaba el dibujo `rueda_tambor` (rueda trasera con sprocket). Salían dos «Rueda trasera» y dos «Kit de arrastre»; ahora usa `freno_tambor`, como la Boxer.
  - Nombres en el visor: «Cadena l» (TVS) → «Cadena de arrastre»; «Elementofiltro de aire» (FZ 3.0) → «Elemento filtro de aire»; la llanta trasera de la Victory salía «delantera» porque la medida 2.75 se lee como delantera (ahora dice «trasera» en la descripción).
  - **`traducir_despiece` borraba nombres** (grave, en todas las motos): solo usa el glosario, así que dejaba sin nombre en español las piezas que lo traían del catálogo bilingüe o del traductor por palabras, y el visor mostraba «Weight» o «Puller, chain». Lo corrí en la primera ronda, así que el daño fue mío. Hecho:
    - (a) `garaje/management/commands/traducir_despiece.py` conserva el nombre si el glosario no tiene entrada.
    - (b) Se restauraron **4.846 nombres** releyendo cada catálogo con su lector (solo se rellenaron vacíos, sin tocar tareas ni marcas): 9 Yamaha, 5 Honda, 5 Suzuki (incluida la GN por fichas) y 3 Hero.
    - Tras reenlazar y precalentar (40 armados, faltan 0), el visor de las 5 ya no muestra nombres en inglés; las focalizadas vuelven a dar 24 OK. La suite rápida no se repitió: el único código nuevo de esta ronda es el cambio de 3 líneas en `traducir_despiece`.
    - Quedan vacíos los de los catálogos solo en español (Auteco, AKT, Aerox, FZ 3.0, Hunk 125R/150), que muestran su descripción (diseño del anexo), y unos 40 sueltos con `descripciones` corregidas (Wave 12, DR 150 20…).
- Imágenes: las 19 láminas de la Libero revisadas (fondo blanco, derechas) tras el arreglo del render.

## Revisión `mecanico` (10 piezas con tarea por moto)
Enlaces correctos en las 5 (regla de la primera palabra, empaque y no tapón, kit de arrastre completo, tensores con `cadena-lubricar`). Lo corregido fueron **nombres** (cojín, pastas, neumático por llanta, zapata, piñón mal rotulado) y dos enlaces: la junta de la tapa del filtro de la FZ 3.0 (faltaba) y el tapón de la malla de la Sport 100 (sobraba).

## Avisos y pendientes
- **BWS 125, freno trasero:** la ficha (migración 0045) y `garaje/intervalos/yamaha_bws_125.json` dicen **tambor** (manual YW125 de otro mercado), pero los dos catálogos colombianos (BA54 2018 y BA45 2020) traen **disco atrás** (fig. 21: disco, caliper y pastillas; fig. 23: dos bombas), igual que la [ficha peruana de la BWS FI 2018](https://somosmoto.pe/yamaha/scooter/bws-fi-2018/Gnd/print). Por eso el plan pide `bandas-tras` y el despiece no la tiene (13/14). El mapa ya fija `freno_trasero: disco` en `especificaciones`. **Falta** (otra sesión, decide el coordinador): ficha → disco y, en los intervalos, `bandas-tras` → `pastillas-tras` (+ `liquido-frenos`).
- Producción: datos de piezas solo en la base local y planos en `media/` (paso 8 del anexo, decisión del usuario).
- Dibujos: se usaron claves existentes de `garaje/diagramas.py`; ninguna lámina quedó sin dibujo apropiado.
