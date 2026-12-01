# Guía de revisión rápida (cualquier lámina del esquema)

**Revisión integrada (paso 9 de la skill, desde la ronda 3):** una sola revisora hace en una pasada las dos listas de abajo, Mecánica y UX, sin repetir en UX lo que ya dijo en Mecánica. Devuelve solo `{"nota":{"mecanica":x,"ux":y},"hallazgos":[…]}`: máximo 15, graves primero, con `campo`/`reemplazar`/`por` exactos cuando es texto (formato en `motor/aplicar_hallazgos.py`). Un hallazgo de dibujo o de grupos nombra **solo ids que existen** (los de «Grupos» del resumen, entre paréntesis): mira esa lista antes de sugerir uno; no inventes otro para una pieza que ya tiene id («1-taza» cuando ya está `1t`). No hay archivo de salida: la creadora lo aplica con `aplicar_hallazgos.py`. Una revisión externa o de auditoría usa la sección «Salida» de abajo.

## Antes de empezar (1 min)
1. `venv/Scripts/python.exe informes_noche/piloto-esquema/motor/autocontrol.py <lamina> --informe` → `motor/revision/<lamina>.md`. Trae los textos de desarme, fichas, «Cómo funciona», cadenas y «Cuándo», además de las certezas, los pendientes, el validador, la última medición y las capturas.
2. **Revisa sobre ese resumen y las capturas que ya hay.** Abre la página solo para lo que pide el ojo (punto 3 de UX) y no vuelvas a medir: la medición ya está en el resumen.
3. Si el resumen dice «Medición: todavía no hay», devuélvelo: la lámina no está lista para revisión.

## Lo que ya mide la máquina (no lo revises a mano)
Validador y `mas_controles`:
- números, nombres, códigos y cantidades contra el catálogo; kits;
- que lo que sujeta salga antes;
- cifras y torques sin fuente; certeza (catálogo = Seguro);
- intervalos de «Cuándo»;
- estilo v2 (sin «(N)», enlaces) y largo de los pasos;
- palabras de seguridad que se pierden al corregir (regresión);
- estructura de grupos, y píldoras que apuntan a piezas que no se ven.

`chequeo_rapido` y `medir_lamina`:
- etiquetas montadas y letra mínima;
- pasos sin cambio visible e indicador;
- toques hasta la ficha, marcas (centro, ±9 px, alto) y áreas tocables;
- solape del desarme;
- protagonismo del dibujo, primer pantallazo, espacio muerto, proximidad y ritmo;
- errores de consola y el 3D.

## Mecánica (≤ 10 min): solo lo que la máquina no puede saber
Responde ✔ / ✘ con una línea por cada ✘ (cita la ficha o el paso):
1. **Principio:** «Cómo funciona» explica bien cómo trabaja el sistema, sin piezas inventadas ni fuerzas al revés.
2. **Orden del desarme: simúlalo paso a paso.** Lleva una lista de lo que sigue puesto: cada paso solo usa lo que sigue puesto (no pide «la barra apretada en la tijera» si ya la aflojó, ni «ver las marcas» con la tapa puesta) y nada sale mientras algo lo sujeta (la rueda no sale con el brazo o la varilla del freno puestos). Un cambio de rutina (pastillas, aceite) no debe obligar a un paso de taller (soltar la manguera y purgar): si el orden lo obliga, está mal. Mira también herramienta especial y avisos (motor frío, sujetar, alicate de seguros). **Una contradicción = hallazgo grave (categoría `desarme-orden`) y mecánica ≤ 3,5.** Los pasos marcados «(heredado)» se leen igual de completos.
3. **Cada pieza:** qué es, dónde va fija, qué la sujeta y sobre qué corre, dicho igual en la ficha, el paso y «Cómo funciona».
4. **Fallas y síntomas:** son de moto (no de carro), con su causa; «¿se repara o se cambia?» es lo que haría un taller.
5. **Datos:** lo que dice «Seguro» sale de verdad del manual o del catálogo **con el mismo valor** (600 km citando una fila de 500 km no es «Seguro»), y lo aproximado está marcado; datos de otra versión o país lo dicen en el texto. Los `pendientes` de la creadora: ¿alguno es un error y no una duda? (texto contra dibujo, pieza que «no se puede tocar»): eso es un defecto, no un pendiente.
8. **Plano del catálogo (1 imagen, la que el resumen nombra en «plano»):** cantidades dibujadas (2 pasadores = 2 piezas en el dibujo y «los dos» en el paso), posiciones y piezas repetidas frente a pasos, fichas y dibujo; lo que el plano muestra no va como «solo en el manual de servicio». **Lados (izquierda/derecha):** se comprueban con una foto de la moto (`manual_despiece/<moto>/fotos/`) además del plano: en ruedas, la cabeza del eje, el collar, el retén y el disco o el plato van del mismo lado; la flecha FWD sola no se deja como duda. Un lado sin comprobar es defecto, no pendiente. **Torques del dibujo del manual:** cuando el texto no dice a qué pieza va cada cifra, se sigue la línea de la cifra en el dibujo; «16 y 30 N·m sin pieza clara» no se deja como pendiente.
6. **Cadenas «Si falla»:** cada eslabón sigue de verdad al anterior.
7. **Camino de la fuerza (clutch y frenos):** sigue la fuerza de punta a punta y mira que cierre. En el clutch: resortes → placa → discos → manzana, y los resortes se apoyan en una pieza que no se mueve con la placa. En el freno: manigueta o pedal → líquido o cable → pistón → pastilla → disco. Si se queda encerrada en un conjunto, es grave aunque el texto «suene» bien.

Nota 1-5 y una lista corta de cambios. No reescribas fichas: di qué cambiar.

**Compuerta (las notas no se quedan en ~4 por inercia):** si el resumen dice «Medible NO APRUEBA», o hay un pendiente que es defecto (no se puede tocar, texto contra dibujo, orden contradictorio, lado sin comprobar, píldora que no apunta a nada visible), UX y mecánica ≤ 3,5 y la lámina no se cierra hasta corregirlo. Una lámina sin ✘ en Mecánica puede llevar 4,5-5; una con un grave de orden o de dato, no pasa de 3,5. Usa toda la escala.

## UX (≤ 10 min): solo lo que se juzga a ojo
Con las notas medibles del resumen ya puestas:
1. **Claridad (1) y descubribilidad (2):** en la captura se entiende qué tocar, y se ven las pestañas, «Desarmar» y «Números». ¿Alguien reconoce cada pieza grande sin leer los rótulos (culata, tapa y cilindro no son tres bloques con aletas iguales)? Si no, claridad ≤ 3. ¿Alguna píldora de grupo flota sin pieza visible armada? Es defecto (UX ≤ 3,5), aunque la creadora lo anote como pendiente.
2. **Carga cognitiva (3):** ¿las fichas del resumen se leen en 20 s cada una? ¿Hay jerga sin explicar?
3. **A ojo en la página (un recorrido, no más):**
   - el dibujo es fiel a la forma;
   - «Cómo funciona» se entiende en el celular;
   - el 3D de cada ficha con `con3d` sirve;
   - ninguna píldora apunta a algo que no se ve.
4. **Accesibilidad (4) y consistencia (7):** el orden del foco y el tono de TallerYa.
5. **Rendimiento (5):** el peso de `-arte.js` (≤ ~40 KB).

Notas 1, 2, 3, 4, 5 y 7 (las demás ya las puso la medición) y una lista corta de cambios.

## Salida
Una sola nota por revisión en `informes_noche/piloto-esquema/revision-<tipo>-<lamina>.md`, de ≤ 30 líneas: las notas, los ✘ y los cambios. Después: `metricas.py dato <lamina> notas_mecanica|notas_ux '{…}'`.
