<!-- json 90acb3510814 -->
# Revisión rápida · crypton-carter

Cárter · catálogo crypton-bf24 fig. 8 · página `motor/crypton-carter.html` · hermana `nmax-fig10` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 0 avisos.
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Cárter ×1 · 2 Respiradero del cárter ×1 · 3 Tubo del respiradero ×1 · 4 Presilla del tubo ×1 · 5 Boquilla del cárter ×1 · 6 Pasadores de las mitades ×2 · 7 Pernos largos del cárter ×4 · 8 Pernos del cárter ×8 · 9 Pasadores guía del cilindro ×2 · 10 Espárragos del cilindro ×4

## Grupos (nombre (id); tornillería aparte)
- **Respiradero y su tubo** [respiradero]: Respiradero del cárter (2), Tubo del respiradero (3) · Presilla del tubo (4)
- **Boca del cilindro** [boca]: Espárragos del cilindro (10) · Pasadores guía (9)
- **Cárter y sus pernos** [carter]: Cárter (1), Boquilla del cárter (5) · Pernos del cárter (8, 7) · Pasadores de las mitades (6)

## Desarme
1. Respiradero. Abre la presilla (4) y saca el tubo (3) del respiradero (2). Mira que el tubo no esté tapado, doblado ni rajado. Al armar: tubo bien metido y presilla firme.
2. Boca del cilindro (taller). Con el motor fuera y la culata y el cilindro quitados (fig. 1), saca los pasadores guía (9). Los espárragos (10) solo salen si la rosca está dañada: con dos tuercas trabadas.
3. Pernos (taller). Antes: embrague (fig. 12), bomba (fig. 5), generador, cambios, sensor de marcha, guía y cadena de distribución (fig. 4). Afloja pernos (8) y largos (7) ¼ de vuelta a la vez, en cruz, del número grabado más alto al 1, y sácalos.
4. Separar las mitades (taller). Con la herramienta 90890-01135 centrada, separa el cárter derecho parejo. Golpea solo en las partes reforzadas, con mazo de cara blanda. Saca los pasadores (6).
5. Cárter. Revisa grietas y roscas y limpia la boquilla (5). Al armar: caras limpias, sellador Yamaha Bond 1215 sin tocar la galería de aceite, pasadores, pernos a 10 N·m por etapas en cruz; que cigüeñal y caja giren suave.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Cárter** · repara · taller · CARTER COMPLETO · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La caja de aluminio del motor, partida en dos mitades (izquierda y derecha) que se unen con pernos y sellador.
  - sirve: Sostiene el cigüeñal, la caja de cambios y la bomba de aceite, guarda el aceite del motor y recibe el cilindro en su boca de adelante.
  - porque: Una rosca barrida se repara con un inserto; un cárter rajado casi siempre va nuevo. Las mitades se piden juntas: vienen pareadas.
  - cuando: No tiene mantenimiento propio: mira si hay aceite en la unión en cada cambio de aceite.
  - fallas: golpe: Se raja en una caída o al pegar el fondo contra un andén.; maluso: Un perno apretado de más le barre la rosca.
  - sintomas: Aceite en la unión de las dos mitades.; Una rosca que no aprieta.; Un rodamiento que gira flojo en su alojamiento del cárter.
  - arrastra: Unión mal sellada → gotea aceite → baja el nivel → el motor se lubrica mal.
  - conecta: 8, 7, 6, 10, 2 · efectos: 0
- **2 · Respiradero del cárter** · repara · media · RESPIRADERO · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El codo de metal que sale por arriba del cárter izquierdo; de ahí parte el tubo (3).
  - sirve: Deja salir los vapores y la presión del cárter hacia la caja del filtro, para que el aceite no se salga por retenes y empaques.
  - porque: Si está tapado se limpia; si está partido o flojo en el cárter, que lo cambie el taller.
  - cuando: Míralo junto con el tubo (3) cuando cambies el aceite (aprox.).
  - fallas: edad: Se tapa con barro de aceite.; golpe: Se dobla o se parte al mover el motor.
  - sintomas: Aceite en la caja del filtro de aire.; Goteras en retenes y empaques sin causa a la vista.
  - arrastra: Respiradero tapado → sube la presión del cárter → gotea aceite por retenes.
  - conecta: 3, 4, 1 · efectos: 0
- **3 · Tubo del respiradero** · cambia · facil · TUBO RESPIRADERO 1 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La manguera de caucho que va del respiradero (2) a la caja del filtro de aire.
  - sirve: Lleva los vapores del cárter a la caja del filtro, donde el motor los vuelve a quemar en vez de soltarlos al aire.
  - porque: Rajado o duro va nuevo; no lo selles con cinta.
  - cuando: Míralo cuando cambies el aceite o limpies el filtro de aire (aprox.).
  - fallas: edad: El caucho se endurece y se raja con el calor.; maluso: Mal pasado queda doblado y se tapa.
  - sintomas: Tubo rajado, aplastado o suelto.; Aceite en la caja del filtro.
  - arrastra: Tubo doblado → el cárter no respira → el aceite busca salida por los retenes.
  - conecta: 2, 4 · efectos: 0
- **4 · Presilla del tubo** · cambia · facil · PRESILLA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La presilla de resorte que aprieta el tubo (3) sobre el respiradero (2).
  - sirve: Sujeta el tubo para que no se suelte con la vibración.
  - porque: Si ya no aprieta, va nueva: es barata.
  - cuando: Revísala cuando muevas el tubo.
  - fallas: edad: Pierde fuerza con el calor y los años.
  - sintomas: El tubo se zafa del respiradero.
  - arrastra: Presilla floja → el tubo se suelta → los vapores salen al aire.
  - conecta: 3, 2 · efectos: 0
- **5 · Boquilla del cárter** · repara · taller · BOQUILLA 3 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una boquilla pequeña metida en el cárter izquierdo; va abajo, junto a la cara de unión.
  - sirve: Calibra el paso del aceite en un ducto del cárter (aprox.: el manual no explica su función).
  - porque: Se limpia con disolvente y aire, sin agrandar el orificio; dañada, va nueva.
  - cuando: Revísala cuando se abra el cárter.
  - fallas: desgaste: Con aceite viejo se tapa su orificio.
  - sintomas: Al desarmar, sale tapada con mugre.
  - arrastra: Boquilla tapada → no pasa aceite por ese ducto → la pieza que lubrica se gasta.
  - conecta: 1 · efectos: 0
- **6 · Pasadores de las mitades** · reutiliza · taller · PASADOR DE CLAVIJA · 2 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: Los dos pasadores huecos que quedan entre las dos mitades del cárter (1).
  - sirve: Centran una mitad sobre la otra para que los ejes queden alineados.
  - porque: Se vuelven a poner si no están aplastados; van siempre al armar (manual, p. 4-66).
  - cuando: Solo cuando se separa el cárter.
  - fallas: maluso: Se pierden o se aplastan al separar el cárter.
  - sintomas: Las mitades no cierran parejo al armar.
  - arrastra: Pasador perdido → las mitades quedan corridas → los ejes se frenan.
  - conecta: 1, 8 · efectos: 0
- **7 · Pernos largos del cárter** · reutiliza · taller · CERROJO, REBORDE HUECO PROFUND · 4 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: Los cuatro pernos largos con brida que unen las dos mitades del cárter (1); dos entran por cada lado.
  - sirve: Aprietan las mitades junto con los pernos cortos (8).
  - porque: Se vuelven a poner en su mismo hueco (también lleva número grabado), a 10 N·m, por etapas y en cruz (manual, p. 4-66).
  - cuando: Solo cuando se separa el cárter.
  - fallas: maluso: Puestos en el hueco de uno corto no aprietan o rompen la rosca.
  - sintomas: Aceite en la unión cerca del perno.
  - arrastra: Perno en el hueco equivocado → la unión queda floja → gotea aceite.
  - conecta: 1, 8 · efectos: 0
- **8 · Pernos del cárter** · reutiliza · taller · CERROJO, REBORDE HUECO PROFUND · 8 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: Los ocho pernos con brida que unen las dos mitades del cárter (1); cada hueco lleva un número grabado. Al sacarlos sale también el soporte del cable del sensor de marcha.
  - sirve: Aprietan parejo las mitades sobre el sellador.
  - porque: Se vuelven a poner a 10 N·m, por etapas y en cruz. Se aflojan ¼ de vuelta cada uno, del número más alto al 1 (manual, p. 4-62 y 4-66).
  - cuando: Solo cuando se separa el cárter.
  - fallas: maluso: Apretados de golpe o sin orden, tuercen la unión.
  - sintomas: Aceite en la unión de las mitades.
  - arrastra: Pernos sin orden → la unión se tuerce → gotea aceite.
  - conecta: 1, 7 · efectos: 0
- **9 · Pasadores guía del cilindro** · reutiliza · taller · PASADOR DE CLAVIJA · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos pasadores huecos que van en la boca del cilindro, en la base de dos espárragos (10).
  - sirve: Centran el cilindro sobre el cárter.
  - porque: Se vuelven a poner si no están aplastados; son iguales a los pasadores de las mitades (6) (mismo código).
  - cuando: Cuando se quita el cilindro.
  - fallas: maluso: Se quedan pegados al cilindro y se pierden al desarmar.
  - sintomas: El cilindro no asienta parejo.
  - arrastra: Pasador perdido → el cilindro asienta corrido → fuga por el empaque.
  - conecta: 10, 1 · efectos: 0
- **10 · Espárragos del cilindro** · reutiliza · taller · ESPARRAGO · 4 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Las cuatro varillas roscadas que salen de la boca del cárter (1), adelante.
  - sirve: Sujetan el cilindro y la culata contra el cárter con sus tuercas.
  - porque: No se sacan si están sanos. Estirados o con la rosca dañada, van nuevos, con dos tuercas trabadas para sacarlos.
  - cuando: Revísalos cuando se quite la culata.
  - fallas: maluso: Apretados de más se estiran o barren la rosca del cárter.
  - sintomas: Una tuerca de la culata no aprieta.; Fuga de compresión por el empaque.
  - arrastra: Espárrago estirado → la culata queda floja → se sopla el empaque.
  - conecta: 9, 1 · efectos: 0

## Cómo funciona
1. 1 · Motor apagado. El aire del cárter (1) está a la misma presión que afuera. El aceite reposa abajo y por el respiradero (2) no pasa nada.
2. 2 · El pistón baja. Al bajar, achica el espacio bajo el pistón y empuja el aire y los vapores del cárter: salen por el respiradero (2) y el tubo (3) a la caja del filtro.
3. 3 · El pistón sube. Ahora el espacio bajo el pistón crece y el cárter respira hacia adentro por el mismo tubo, con aire ya filtrado. Así la presión se queda cerca de la de afuera.
4. 4 · Anillos gastados. Pasan gases de la combustión al cárter (soplado). Sale más vapor por el respiradero y deja aceite en la caja del filtro: señal de que el motor pide revisión.
5. 5 · Tubo tapado o doblado. Los vapores no tienen salida: la presión sube y empuja el aceite por los retenes y los empaques. Aparecen goteras.
6. 6 · Unión mal sellada. Si las mitades se armaron sin sellador o con los pernos sin orden, el aceite sale por la unión aunque el respiradero esté bien. Va con sellador y pernos a 10 N·m en cruz.

## Si falla
- **Tubo del respiradero tapado**: Tubo del respiradero: Doblado o lleno de barro de aceite, ya no deja pasar los vapores. → Respiradero del cárter: El respiradero ya no deja salir la presión. → Cárter: La presión sube con cada bajada del pistón y empuja el aceite por retenes y empaques: el nivel baja.
- **Pernos apretados sin orden**: Pernos del cárter: Apretados de golpe y sin cruz. → Pernos largos del cárter: Apretados al final, ya no enderezan la unión: queda firme de un lado y floja del otro. → Cárter: La unión se tuerce y gotea aceite aunque tenga sellador.
- **Presilla floja**: Presilla del tubo: Ya no aprieta el tubo. → Tubo del respiradero: El tubo se zafa del respiradero. → Respiradero del cárter: Los vapores salen al aire y entra polvo al cárter.

## Cuándo
- Aceite del motor: A los 1.000 km y cada 2.000 km. 0,80 L de SAE 10W-40. · Manual del propietario Yamaha Crypton FI (T115FL-5, códigos BF2), copia entregada por el usuario, cuadro de mantenimiento (cap. 7; columnas 1.000 km o 1 mes, 3.000 o 4, 5.000 o 7, 7.000 o 10, 9.000 o 13; después se repite el ciclo cada 2.000 km), fila 20 'Aceite de motor: cambiar. En los primeros 1000 km y cada 2000 km'; consultado el 14-nov-2026 Seguro
- Tubo del respiradero: Míralo en cada cambio de aceite: que no esté rajado, doblado ni suelto. · Práctica de taller; el cuadro del manual no lo trae Práctica de taller

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha Crypton FI 115 (BF24, Colombia), fig. 8 «Cárter».
- Seguro: Separar el cárter (herramienta 90890-01135, ¼ de vuelta en cruz y en orden decreciente, mazo de cara blanda en partes reforzadas) y armarlo (caras limpias, Yamaha Bond n.º 1215 fuera de la galería de aceite, pasadores, pernos a 10 N·m por etapas y en cruz, cigüeñal y caja que giren suave): manual de taller Crypton FI 115, «Separando el cárter» y «Montaje del cárter» (p. 4-61, 4-62 y 4-66; orden numerado de los pernos en la ilustración de la p. 4-66).
- Seguro: Aceite SAE 10W-40, 0,80 L, a los 1.000 km y cada 2.000 km: manual del propietario Crypton FI (T115FL-5).
- Aprox.: Dibujo: vista desde el lado derecho, simplificada; la posición de cada perno es aproximada. Según el plano, dos de los pernos largos entran por el lado izquierdo (el del respiradero) y no se ven en esta vista.
- Aprox.: Pasadores 9 en la boca del cilindro: ubicados por el plano.
- Aprox.: Función de la boquilla 5: aproximada; el manual no la explica.
- Aprox.: Presiones del «Cómo funciona»: cualitativas, para mostrar la idea.
- Aprox.: Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-propietario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 97 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 42 (impresa 7-5, 1 piezas), 48 (impresa 5-7, 1 piezas), 49 (impresa 7-12, 1 piezas), 74 (impresa 8-1, 2 piezas), 78 (impresa 9-1, 1 piezas), 81 (impresa 10-1, 1 piezas)
- `manual-taller-crypton-fi-115.pdf` (manual de servicio; 199 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 13 (impresa -, 3 piezas), 17 (impresa -, 2 piezas), 20 (impresa 4-37, 2 piezas), 45 (impresa 4-62, 2 piezas), 49 (impresa -, 3 piezas), 191 (impresa -, 1 piezas)
- `manual-usuario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 101 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 49 (impresa 6-11, 1 piezas), 65 (impresa 6-27, 1 piezas), 66 (impresa 6-28, 1 piezas), 73 (impresa 7-1, 2 piezas), 77 (impresa 8-1, 1 piezas), 81 (impresa 9-2, 1 piezas)
  claves buscadas: boquilla, cárter, espárragos, pasadores, pernos, presilla, respiradero · para más: `buscar_manual.py crypton-bf24 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Función exacta de la boquilla 5 (el manual no la nombra).
- Las píldoras de «Cómo funciona» miden 25 px de alto (< 44): es del motor del esquema, no de la lámina.
- El tubo del respiradero no tiene tarea en garaje/intervalos (va solo en «Cuándo», como práctica de taller).
