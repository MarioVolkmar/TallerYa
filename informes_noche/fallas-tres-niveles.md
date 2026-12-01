# Fallas en tres niveles (29-nov-2026)

Toda línea muestra algo con su nivel a la vista: 29 con fallas del modelo, 1 con las de su motor y 14 con las de su tipo. Sin commit.

## Qué ve el motero
| Nivel | Cuándo | Título de la sección | Etiqueta de cada tarjeta |
|---|---|---|---|
| 1 | la línea tiene fallas «modelo» | Lo que más les pasa a las [modelo] | De este modelo (las de relleno: De este tipo de moto) |
| 2 | no las tiene y hay parentesco documentado | Típicas de motos con este motor (X), y aparte «Además, comunes en motos de este tipo» | De motor emparentado |
| 3 | ninguna de las dos | Comunes en motos de este tipo | De este tipo de moto |
| 4 (futuro) | apagado: `fallas.de_talleres()` devuelve `[]` y la plantilla tiene el hueco | — | De talleres de TallerYa |

## Parentesco de motor (`garaje/fallas_frecuentes/_familias.json`)
Confirmado con fuente: **Boxer CT 125 → Discover 125**.
- Los dos son catálogos de partes de Auteco (Boxer CT125 revisado en agosto de 2020; Discover 125 UG CBS 2020) y traen el mismo cigüeñal JH531007, anillos 36JH0032 y empaque de cilindro JH521007.
- Se hereda solo «vibra al subir de velocidad». La cadena ruidosa no: no es del motor.
- Límites: cilindro completo y biela tienen referencias distintas, así que es parte baja compartida, no un motor idéntico. Una de las dos fuentes de la vibración (xBhp) es de la variante Discover 125 ST.

De las 10 motos nuevas no se sumó ninguna familia:
- **Libero 125 → XTZ 125:** el parentesco propuesto es plausible, pero la única falla propia de la XTZ 125 es de batería y arranque con el botón: no es del motor, no hay nada que heredar. La Libero queda en «tipo».
- **AKT Special 110 → Wave 110S:** solo un indicio por repuestos que cruzan; sin documento. Además las fallas de la Wave son de batería, arranque en frío y frenos.
- **FZ 3.0:** ya tiene falla propia (nivel 1). **CB 110, TVS Sport 100, Victory One, BWS 125, Pulsar 180:** sin hermano documentado. **NS 160 y Hunk 160R 4V:** ya tienen fallas propias.
- NKD 125, CR4 125, TT 125 DS, Dynamic Pro 125, Boxer CT 100, Best 125 y Crypton FI 115: sin parentesco documentado con una línea que tenga fallas de motor.

## Nivel de cada línea
Columnas finales: cuántas tarjetas ve de cada nivel.

| Línea | Tipo | Nivel | Modelo | Motor | Tipo |
|---|---|---|---|---|---|
| AKT CR4 125 | calle | 3 · de su tipo | 0 | 0 | 3 |
| AKT Dynamic Pro 125 | scooter | 3 · de su tipo | 0 | 0 | 3 |
| AKT NKD 125 | calle | 3 · de su tipo | 0 | 0 | 3 |
| AKT Special 110 | semi | 3 · de su tipo | 0 | 0 | 3 |
| AKT TT 125 DS | enduro | 3 · de su tipo | 0 | 0 | 3 |
| Auteco Bajaj Boxer CT 100 | calle | 3 · de su tipo | 0 | 0 | 4 |
| Auteco Bajaj Boxer CT 125 | calle | 2 · de su motor (Bajaj Discover 125) | 0 | 1 | 3 |
| Auteco Bajaj Discover 125 | calle | 1 · del modelo | 2 | 0 | 2 |
| Auteco Bajaj Pulsar 180 | calle | 3 · de su tipo | 0 | 0 | 3 |
| Auteco Bajaj Pulsar NS 160 | calle | 1 · del modelo | 2 | 0 | 3 |
| Auteco Bajaj Pulsar NS 200 | calle | 1 · del modelo | 2 | 0 | 1 |
| Auteco Bajaj Pulsar RS 200 | sport | 1 · del modelo | 2 | 0 | 4 |
| Hero Eco Deluxe 100 | calle | 1 · del modelo | 2 | 0 | 3 |
| Hero Hunk 125R | calle | 1 · del modelo | 2 | 0 | 3 |
| Hero Hunk 150 | calle | 1 · del modelo | 3 | 0 | 3 |
| Hero Hunk 160R 4V | calle | 1 · del modelo | 1 | 0 | 3 |
| Honda CB 110 | calle | 3 · de su tipo | 0 | 0 | 3 |
| Honda CB 125F | calle | 1 · del modelo | 1 | 0 | 3 |
| Honda Dio 110 | scooter | 1 · del modelo | 1 | 0 | 4 |
| Honda Wave 110S | semi | 1 · del modelo | 3 | 0 | 3 |
| Honda XR 150L | enduro | 1 · del modelo | 1 | 0 | 4 |
| Honda XR 190L | enduro | 1 · del modelo | 1 | 0 | 2 |
| KTM Duke 200 | calle | 1 · del modelo | 2 | 0 | 4 |
| KTM RC 200 | sport | 1 · del modelo | 1 | 0 | 3 |
| Suzuki Best 125 | semi | 3 · de su tipo | 0 | 0 | 3 |
| Suzuki DR 150 | enduro | 1 · del modelo | 1 | 0 | 4 |
| Suzuki GN 125 | calle | 1 · del modelo | 1 | 0 | 2 |
| Suzuki Gixxer 150 | calle | 1 · del modelo | 1 | 0 | 3 |
| TVS Apache RTR 160 | calle | 1 · del modelo | 1 | 0 | 3 |
| TVS Apache RTR 160 4V | calle | 1 · del modelo | 3 | 0 | 3 |
| TVS Raider 125 | calle | 1 · del modelo | 2 | 0 | 3 |
| TVS Sport 100 | calle | 3 · de su tipo | 0 | 0 | 3 |
| Victory One | semi | 3 · de su tipo | 0 | 0 | 3 |
| Yamaha Aerox 155 | scooter | 1 · del modelo | 2 | 0 | 4 |
| Yamaha BWS 125 | scooter | 3 · de su tipo | 0 | 0 | 4 |
| Yamaha Crypton FI 115 | semi | 3 · de su tipo | 0 | 0 | 3 |
| Yamaha FZ 2.0 | calle | 1 · del modelo | 1 | 0 | 3 |
| Yamaha FZ 25 | calle | 1 · del modelo | 3 | 0 | 3 |
| Yamaha FZ 3.0 | calle | 1 · del modelo | 1 | 0 | 3 |
| Yamaha Libero 125 | calle | 3 · de su tipo | 0 | 0 | 3 |
| Yamaha MT-03 | calle | 1 · del modelo | 1 | 0 | 3 |
| Yamaha NMAX 155 | scooter | 1 · del modelo | 2 | 0 | 2 |
| Yamaha XTZ 125 | enduro | 1 · del modelo | 1 | 0 | 4 |
| Yamaha XTZ 150 | enduro | 1 · del modelo | 1 | 0 | 3 |

## Archivos
`garaje/fallas.py` (`por_niveles`, `de_talleres`), `_fallas_frecuentes.html`, `_falla_tarjeta.html` (nueva), `fallas.css`, `generales.json` (fallas por tipo, reutilizando textos de las líneas; nuevo tipo `sport`; `calle` sirve a urbanas y semiautomáticas), `_familias.json`, `tests_fallas.py`. No se tocaron los JSON de cada línea. Las fallas generales de `generales.json` solo salen en una línea sin archivo o sin ítems «tipo» (hoy ninguna del catálogo).

## Revisiones
- Mecánico (criterios de la skill, hecha por la misma sesión): textos nuevos con aviso en frenos y recalentamiento, sin cifras inventadas; las generales no citan holguras ni kilometrajes de otro modelo.
- UX a 1280 y 375 px, garaje (Boxer CT 125, NKD 125, NMAX) y /motos/: sin desbordes ni bloqueantes propios. Previo, no tocado: los enlaces de cada tarjeta del garaje son subrayados sueltos de 30 px de alto en celular.
- Pruebas: suite rápida 1195, 1 falla ajena: `tests_colores_fabrica` (las 10 líneas nuevas no tienen colores). `tests_fallas` y `tests_motos_publico`: 23 OK. En paralelo la suite se cae al reportar la falla; usar `--parallel 1`.

## Páginas públicas `/motos/`
Mismos niveles que el garaje: título por nivel en la página de la moto, etiqueta en cada falla (lista, detalle, mantenimiento y kilometraje), la descripción para Google solo dice «reportan sus dueños» en el nivel 1, y la falla heredada muestra sus fuentes y las del parentesco.

## Pendientes
- Colores de las 10 líneas nuevas en `garaje/colores_fabrica.py` (no es de este encargo).
- Suite completa antes de desplegar (hay migraciones de otras sesiones).

## Relevo
Encargo terminado, sin commit. Además de los archivos de arriba: `garaje/motos_publico.py`, las plantillas de `garaje/templates/garaje/motos_publico/` (moto, falla, mantenimiento, kilometraje) y `tests_motos_publico.py`.
