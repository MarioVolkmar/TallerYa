# Despiece: Honda Wave 110S y TVS Apache RTR 160 4V (29-nov)

Paso 4 de `agregar-moto` (anexo-despiece) con `manage.py importar_despiece`. Sin commit.

## Resultado
| Línea | Catálogo (local) | Mapa | Láminas · partes | Trad. · Tareas |
|---|---|---|---|---|
| Honda Wave 110S | `manual_despiece/honda-wave-110s/honda-wave-110s-sin-anio-desconocido-catalogo-partes.pdf` (Honda AFS110 13K92H0, 2019; fuente motorared.netlify.app) | `garaje/despiece_mapas/honda_wave110s_2019.json` (rehecho) | 22 · 470 | 100 % · 13/13 |
| TVS Apache RTR 160 4V | `manual_despiece/tvs-apache-rtr-160/tvs-apache-rtr160-4v-2026-colombia-catalogo-partes.pdf` (Auteco, ed. 08.26) | `garaje/despiece_mapas/tvs_apache_rtr160_4v_2026.json` (nuevo) | 21 · 532 | 100 % · 14/14 |

No hubo que bajar nada: los dos catálogos ya estaban en `manual_despiece/`.

## Qué se hizo
- **Wave** (primera ronda, con tambor; ver «Tercera ronda» para el cambio a disco): al mapa viejo le faltaba `"formato": "honda"` (por eso nunca se importó) y tenía 11 láminas sin dibujo. Ahora tiene 22 láminas con dibujo propio: frenos de tambor F-13/F-18, ruedas de rayos F-14-10/F-19-10, basculante y cadena F-32, transmisión E-17, aceite (E-14 malla, E-15 drenaje, E-6 tapa), filtro F-25, carburador E-22, culata, válvulas, distribución, cilindro, cigüeñal, clutch, suspensiones, batería, magneto y escape.
- **Apache 4V**: mapa nuevo para la línea `Apache RTR 160 4V` (creada ayer, migración 0043), con disco adelante y atrás (figs. 39, 40, 41), filtro de aceite (6), drenaje, malla, piñón y cadena (5), enfriador de aceite (17), carburador (14), clutch con y sin slipper (7, 8), suspensión Showa (35) y el resto del motor. La 2V (línea `Apache RTR 160`) ya tenía su despiece y no se tocó.
- Enlaces corregidos con criterio mecánico (regla de la primera palabra y del empaque): en la Apache 4V, la tarea de aceite pasa del tornillo de drenaje a su **arandela**; se excluyen la válvula de la llanta, el tapón de llenado y la tapa del filtro (que se llevaban la tarea al empaque de la cubierta del clutch). En la Wave, la tarea del drenaje cae en el empaque, sola.

## Verificación
- `auditar.py wave|apache`: las dos con Trad. 100 % y todas las tareas con pieza.
- Localhost (preview compartido en 8001, solo lectura): `/despiece/honda-wave-110s/` y `/despiece/tvs-apache-rtr-160-4v/` cargan con sus láminas y dibujos propios (23 SVG cada una); `/garaje/<pk>/despiece.json` de una moto de prueba de cada línea responde 200 con `dibujo_propio: true` (Apache: 22 láminas contando el kit de arrastre derivado).
- Pruebas focalizadas: `garaje.tests.DespieceTests`, `LectoresDespieceTests`, `SistemasDespieceTests` y `garaje.tests_despiece_publico`: 22 OK. No se cambió código (solo mapas JSON y la base local), así que no hace falta la suite.
- `auditar_tareas_despiece` (su función `auditar()` limitada a los dos despieces nuevos; la corrida de todas las motos pasa de 2 min): 0 sistemas que abren en otra pieza y 0 tareas sin pieza.

## Segunda ronda (pendientes cerrados)
- **Revisión `mecanico`** de 11 piezas con tarea (Wave: empaque de drenaje, malla del filtro, templador, unión de cadena, batería 12M2.5L-C; Apache 4V: arandela de drenaje, o-ring del filtro 13x2, diafragma de la bomba trasera, cadena 138L, retén de suspensión, tensor de cadena): **enlaces correctos** (empaque y no tapón, regla de la primera palabra, diafragma como pieza representativa del líquido de frenos). Lo que salió fueron **nombres** del catálogo Auteco: «Oring», «Reten» sin tilde, «Cadena 138l» y baterías con el código pegado («20021978 bater megabat…»). Se corrigieron con `descripciones` en el mapa de la Apache 4V: «O-ring filtro de aceite», «Retén suspensión», «Cadena de arrastre 138l», «Batería seca MTX9A 12V 9Ah (Megabat…)» y «Batería de gel MTX7L…».
- **«CADENA 138L» resuelto:** es la cadena de arrastre. La cadenilla de distribución viene aparte en el catálogo («CADENILLA DE DISTRIBUCION»); 138 eslabones es probablemente la versión anterior a la del kit 13/44x136L.
- **Arreglo en el importador** (`garaje/management/commands/importar_despiece.py`, `_reenlazar`): con `--reenlazar`, una `descripciones` corregía la descripción pero no el nombre en español de los catálogos que ya vienen en español (al importar por primera vez sí lo hacía). Ahora se comporta igual en los dos casos.
- **Suite rápida** (`manage.py test --exclude-tag=lenta`, por el cambio en el importador): 1162 OK.
- **`precalentar_despiece`**: faltan 0 (35 despieces en caché, incluidos la Wave y la Apache 4V). Con el tope de 15 s por corrida avanzaba muy poco porque la CPU estaba ocupada; el final se hizo con `--max-segundos 0`.

## Tercera ronda: Wave con freno delantero de disco (decidido)
- **Decisión:** la Wave 110S de Colombia es **freno delantero de disco con CBS y tambor trasero**, con rines de lujo. El usuario dejó la elección a la sesión («busca en internet y escoge»).
- **Fuentes:**
  - Catálogo de partes Honda AFS110 13K92H0: el código de mercado **CO** solo aparece en las figuras de la versión de disco (F-5, F-12, F-14-40, F-19-30).
  - [Revista Turbo](https://www.revistaturbo.com/?p=20177) (Colombia): CBS sobre disco delantero y tambor trasero.
  - [Galgo Colombia, CO2952 «Honda Wave 110S CBS»](https://www.galgo.com/co/motos/CO2952-honda-wave-110s-cbs): «Delantero – Disco CBS, Trasero – Tambor».
  - Consultadas el 29-nov-2026. En Perú y Argentina se venden las dos versiones según el año.
- **Variante de tambor:** queda anotada en el mapa (`notas`), sin importar. Para cargarla haría falta un mapa aparte con F-13, F-14-10 y F-19-10.
- **Aplicado:**
  - Mapa: F-13 (tambor) se cambió por F-12 (caliper, pastillas → `pastillas-del`) y F-5 (bomba, diafragma → `liquido-frenos`; la tapa no lleva tarea). F-14-10 pasó a F-14-40 (rueda de lujo con disco) y F-19-10 a F-19-30. Se fijaron `variante` y `especificaciones`.
  - Base local: las 3 láminas de tambor se borraron (el importador guarda F-14-10 y F-14-40 con la misma clave, 214, así que hubo que borrar y reimportar).
  - Ficha de la línea: migración `garaje/migrations/0046_wave_110s_disco.py` (`freno_delantero` = disco). Depende de la 0045 de otra sesión, que tampoco tiene commit.
- **Resultado:** 23 láminas, 495 partes, Trad. 100 %, tareas 14/14 (antes 13/13: entran pastillas y líquido de frenos y sale bandas-del); intervalos 12/12. La auditoría de tareas del despiece da 0 problemas.
- **Pruebas:** suite completa (por la migración) 1246 OK. `precalentar_despiece --max-segundos 0`: faltan 0 (la migración invalidó la caché y se armaron de nuevo 34 despieces).

## Pendientes y avisos
- El lector Auteco toma como código de la batería la referencia «25A/25B» (el código real, 20021978, va pegado a la descripción). No afecta lo que se ve; corregirlo en el lector sería una tarea aparte.
- Producción: los datos de piezas siguen solo en la base local y los planos en `media/` (paso 8 del anexo, decisión del usuario).
- El preview `tallerya` que abrí en 8002 (8001 ocupado por otra sesión) no respondió; lo cerré y verifiqué en 8001.
