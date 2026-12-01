<!-- json be474973fddb -->
# Revisión rápida · crypton-cambio

Leva de cambio y horquillas · catálogo crypton-bf24 fig. 14 · página `motor/crypton-cambio.html`

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 0 avisos.

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Tambor del cambio ×1 · 2 Segmento del tambor ×1 · 3 Tornillo del segmento ×1 · 4 Pasadores guía del segmento ×2 · 5 Contacto de neutro ×1 · 6 Resorte del contacto de neutro ×1 · 7 Palanca de tope ×1 · 8 Resorte de la palanca de tope ×1 · 9 Barra guía de las horquillas ×1 · 10 Resortes de la barra guía ×2 · 11 Horquilla del secundario ×1 · 12 Horquilla del primario ×1

## Grupos (nombre (id); tornillería aparte)
- **Palanca de tope** [tope]: Palanca de tope (7), Resorte de la palanca de tope (8)
- **Segmento del tambor** [segmento]: Segmento del tambor (2) · Tornillo del segmento (3) · Pasadores guía (4)
- **Horquillas y barra guía** [horquillas]: Horquilla del secundario (11), Horquilla del primario (12), Barra guía de las horquillas (9), Resortes de la barra guía (10)
- **Tambor y contacto de neutro** [tambor]: Tambor del cambio (1), Contacto de neutro (5), Resorte del contacto de neutro (6)

## Desarme
1. Palanca de tope. Con la tapa derecha, el embrague (fig. 12) y el eje de cambio (fig. 15) fuera, saca el seguro, la arandela, el soporte y la palanca de tope (7) con su resorte (8). Al armar: el rodillo asentado en un hueco del segmento.
2. Segmento. Saca el tornillo (3), el segmento (2) y los dos pasadores (4) de la punta del tambor. Al armar: pasadores en sus agujeros y traba roscas en el tornillo y 12 N·m (p. 4-60).
3. Horquillas (taller). Con el cárter separado (fig. 8), saca la barra guía (9) con sus resortes (10) y luego las horquillas del secundario (11) y del primario (12); márcalas. Al armar: cada seguidor en su ranura.
4. Tambor (taller). Saca el tambor (1); del extremo caen el contacto de neutro (5) y su resorte (6): que no se pierdan. Al armar: caja en neutro y, antes de cerrar, gira el tambor y revisa que entren todas las marchas.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Tambor del cambio** · cambia · taller · LEVA DEL CAMBIO COMPLETA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El cilindro de acero con dos ranuras que serpentean por su superficie; va abajo de la caja, entre las dos mitades del cárter.
  - sirve: Cada vez que pisas el pedal gira un paso, y sus ranuras corren las horquillas a un lado o al otro para trabar la marcha que toca.
  - porque: Si las ranuras, el segmento o el cojinete del tambor tienen daños o desgaste, va el conjunto del tambor nuevo (manual, p. 4-69).
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con aceite viejo se gastan las ranuras.; maluso: Cambiar a la brava, sin soltar el acelerador, castiga las ranuras.
  - sintomas: Cambios duros o que no entran.; La moto se sale de cambio.; Se salta marchas.
  - arrastra: Ranura gastada → la horquilla no llega al fondo → la marcha se sale.
  - conecta: 11, 12, 2, 5 · efectos: 0
- **2 · Segmento del tambor** · reutiliza · taller · SEGMENTO DE RETENCION · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La estrella de acero atornillada en la punta del tambor (1), del lado del embrague, con un hueco por cada posición (neutro y las 4 marchas).
  - sirve: Recibe el empujón del eje de cambio y gira el tambor un paso; en sus huecos se asienta la palanca de tope (7).
  - porque: Si los huecos y los dientes están sanos se vuelve a poner; dañado o gastado, el manual pide el conjunto del tambor nuevo (p. 4-69).
  - cuando: Revísalo cuando saques el embrague.
  - fallas: desgaste: Con los años se redondean los huecos.; maluso: Tornillo sin traba roscas se afloja.
  - sintomas: Cambios que no quedan en su sitio.; Pedal que no devuelve o se traba.
  - arrastra: Hueco redondeado → el tope no sostiene el paso → la marcha queda a medias.
  - conecta: 1, 3, 4, 7 · efectos: 0
- **3 · Tornillo del segmento** · reutiliza · taller · TORNILLO DE REGLAJE · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El tornillo que sujeta el segmento (2) a la punta del tambor (1).
  - sirve: Mantiene firme el segmento contra el tambor.
  - porque: Con la rosca sana se vuelve a poner, con traba roscas y apretado a 12 N·m (manual, p. 4-60).
  - cuando: Cada vez que se saque el segmento.
  - fallas: maluso: Sin traba roscas se afloja con la vibración.
  - sintomas: Cambios que se descuadran.
  - arrastra: Tornillo flojo → el segmento baila → los cambios se descuadran.
  - conecta: 2, 1 · efectos: 0
- **4 · Pasadores guía del segmento** · reutiliza · taller · PASADOR DE CLAVIJA · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos pasadores cortos que unen el segmento (2) con el tambor (1).
  - sirve: Hacen que el segmento y el tambor giren juntos, en la posición justa.
  - porque: Sanos se vuelven a poner en sus agujeros; si se pierden, nuevos.
  - cuando: Cada vez que se saque el segmento.
  - fallas: maluso: Se pierden al desarmar.
  - sintomas: Cambios descuadrados.
  - arrastra: Pasador perdido → el segmento queda corrido → la marcha no entra completa.
  - conecta: 2, 1 · efectos: 0
- **5 · Contacto de neutro** · cambia · taller · PUNTO MUERTO · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El pasador de bronce con punta redonda que sale del extremo del tambor (1), del lado de la cadena.
  - sirve: En neutro toca el interruptor del cárter y enciende la luz N del tablero.
  - porque: Gastado o trabado, va nuevo junto con su resorte (6); antes, revisa el interruptor y su cable.
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Se gasta la punta.; maluso: Se traba con mugre del aceite viejo.
  - sintomas: Luz N que no prende o prende en otra marcha.
  - arrastra: Contacto gastado → la luz N no prende → no sabes si quedó en neutro al prender.
  - conecta: 1, 6 · efectos: 0
- **6 · Resorte del contacto de neutro** · cambia · taller · RESORTE DE COMPRESION · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El resorte pequeño que empuja el contacto de neutro (5) contra el interruptor.
  - sirve: Mantiene el contacto apoyado para que la luz N prenda.
  - porque: Vencido o roto, va nuevo junto con el contacto.
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Pierde fuerza con los años.
  - sintomas: Luz N que titila o no prende.
  - arrastra: Resorte débil → el contacto no toca → la luz N falla.
  - conecta: 5, 1 · efectos: 0
- **7 · Palanca de tope** · cambia · taller · PALANCA DE SELECTOR COMPLETO · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La palanca con un rodillo en la punta que se apoya en el segmento (2); gira sobre su soporte, sujeta con un seguro y una arandela, empujada por un resorte (8).
  - sirve: Cae en el hueco de cada marcha y sostiene el tambor quieto: así el cambio no se mueve solo.
  - porque: Doblada, dañada o con el rodillo áspero, va nueva (manual, p. 4-60).
  - cuando: Revísala cuando saques el embrague.
  - fallas: desgaste: El rodillo se pone áspero.; maluso: Golpes de cambio la doblan.
  - sintomas: La moto se sale de cambio.; Cambios sin el «clic» de siempre.; Se salta marchas.
  - arrastra: Tope sin fuerza → el tambor queda entre dos marchas → se sale el cambio.
  - conecta: 2, 8 · efectos: 0
- **8 · Resorte de la palanca de tope** · cambia · taller · RESORTE DE TORSION · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El resorte de torsión que aprieta la palanca de tope (7) contra el segmento; un extremo va en la palanca y el otro en un saliente del cárter (p. 4-60).
  - sirve: Le da la fuerza para que el tope sostenga cada marcha.
  - porque: Dañado o gastado, va nuevo (manual, p. 4-60).
  - cuando: Revísalo cuando saques el embrague.
  - fallas: desgaste: Pierde fuerza con los años.
  - sintomas: Cambios flojos, sin «clic».; Se sale de cambio.
  - arrastra: Resorte vencido → el tope no sostiene → la marcha se suelta.
  - conecta: 7 · efectos: 0
- **9 · Barra guía de las horquillas** · cambia · taller · BARRA GUIA HORQ. CAMBIO 1 · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La barra de acero sobre la que se deslizan las dos horquillas.
  - sirve: Guía las horquillas en línea recta para que corran los engranajes sin trabarse.
  - porque: Ruédala sobre una superficie plana: si está curva va nueva, sin enderezarla; si las horquillas no corren suave, cambia barra y horquillas juntas (manual de taller).
  - cuando: Revísala cuando se abra el cárter.
  - fallas: maluso: Un golpe de cambio fuerte la puede curvar.
  - sintomas: Cambios duros.; Horquillas que se traban.
  - arrastra: Barra curva → las horquillas se traban → cambios duros.
  - conecta: 11, 12, 10 · efectos: 0
- **10 · Resortes de la barra guía** · cambia · taller · RESORTE DE COMPRESION · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos resortes que van en la barra guía (9), junto a las horquillas.
  - sirve: Empujan las horquillas para que asienten en su sitio sin juego.
  - porque: Vencidos o rotos, van nuevos.
  - cuando: Revísalos cuando se abra el cárter.
  - fallas: desgaste: Pierden fuerza con los años.
  - sintomas: Ruido de horquillas.; Cambios imprecisos.
  - arrastra: Resorte vencido → la horquilla baila → la marcha queda a medias.
  - conecta: 9, 11, 12 · efectos: 0
- **11 · Horquilla del secundario** · cambia · taller · HORQUILLA DEL CAMBIO 1 · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La horquilla que abraza el cuello de la rueda de 4.ª del secundario (traba la 1.ª o la 3.ª, fig. 13); abajo lleva el seguidor que corre por la ranura del tambor (1).
  - sirve: Cuando el tambor gira, su ranura la corre a un lado y ella desliza el engranaje para que sus dientes laterales traben la marcha.
  - porque: Con dobleces, rayaduras o desgaste en los dedos o el seguidor, va nueva (manual de taller).
  - cuando: Revísala cuando se abra el cárter.
  - fallas: desgaste: Con aceite viejo se gastan los dedos y el seguidor.; maluso: Cambiar sin soltar el acelerador o de un pisotón la dobla.
  - sintomas: La moto se sale de cambio.; Cambios duros o que no entran.; Chillido de la horquilla al rozar.
  - arrastra: Horquilla gastada → el engranaje no llega al fondo → se redondean los dientes laterales → se sale el cambio.
  - conecta: 1, 9, 12 · efectos: 0
- **12 · Horquilla del primario** · cambia · taller · HORQUILLA DEL CAMBIO 2 · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La horquilla que abraza el cuello del piñón de 3.ª del primario (traba la 2.ª o la 4.ª, fig. 13); abajo lleva el seguidor que corre por la ranura del tambor (1).
  - sirve: Cuando el tambor gira, su ranura la corre a un lado y ella desliza el engranaje para que sus dientes laterales traben la marcha.
  - porque: Con dobleces, rayaduras o desgaste en los dedos o el seguidor, va nueva (manual de taller).
  - cuando: Revísala cuando se abra el cárter.
  - fallas: desgaste: Con aceite viejo se gastan los dedos y el seguidor.; maluso: Cambiar sin soltar el acelerador o de un pisotón la dobla.
  - sintomas: La moto se sale de cambio.; Cambios duros o que no entran.; Chillido de la horquilla al rozar.
  - arrastra: Horquilla gastada → el engranaje no llega al fondo → se redondean los dientes laterales → se sale el cambio.
  - conecta: 1, 9, 11 · efectos: 0

## Cómo funciona
1. 1 · Neutro. Las dos horquillas están al centro: ningún engranaje queda trabado. El contacto de neutro (5) toca el interruptor y se prende la luz N.
2. 2 · Primera. Pisas el pedal: el eje de cambio gira el segmento (2) y el tambor (1) da un paso. Su ranura corre la horquilla del secundario (11) y el engranaje traba la 1.ª. La luz N se apaga.
3. 3 · Segunda. Otro paso del tambor: la horquilla del secundario (11) vuelve al centro y la del primario (12) corre su engranaje. Cada marcha la traba una sola horquilla.
4. 4 · El tope sostiene. En cada paso la palanca de tope (7) cae en el hueco siguiente del segmento y deja quieto el tambor: por eso el cambio no se mueve solo.
5. 5 · Se sale el cambio. Con una horquilla (11) doblada o el resorte del tope (8) vencido, el engranaje queda a medias y la marcha se suelta con la carga. Toca abrir el cárter (taller).

## Si falla
- **Cambiar acelerado o de un pisotón**: Horquilla del secundario: Los dedos de la horquilla se doblan. → Tambor del cambio: El seguidor gasta la ranura del tambor. → Horquilla del secundario: La horquilla ya no llega al fondo: el engranaje queda a medias y la moto se sale de cambio.
- **Aceite vencido**: Barra guía de las horquillas: Las horquillas ya no corren suave en la barra. → Horquilla del primario: Se gastan los dedos de la horquilla. → Tambor del cambio: Los cambios entran duros.
- **Resorte del tope vencido**: Resorte de la palanca de tope: La palanca empuja con menos fuerza. → Palanca de tope: El rodillo no se asienta en el hueco del segmento. → Tambor del cambio: El tambor queda entre dos marchas: se salta o se sale el cambio.

## Cuándo
- Aceite del motor (también lubrica el cambio): A los 1.000 km y luego cada 2.000 km. · Manual del propietario Yamaha Crypton FI (T115FL-5, códigos BF2), copia entregada por el usuario, cuadro de mantenimiento (cap. 7; columnas 1.000 km o 1 mes, 3.000 o 4, 5.000 o 7, 7.000 o 10, 9.000 o 13; después se repite el ciclo cada 2.000 km), fila 20 'Aceite de motor: cambiar. En los primeros 1000 km y cada 2000 km'; consultado el 14-nov-2026 Seguro

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 14.
- Seguro: Desarme de la palanca de tope y del segmento, tornillo del segmento a 12 N·m con traba roscas, revisión de la palanca, del rodillo y de su resorte: manual de taller Crypton FI 115, «Eje de cambio» (p. 4-57 a 4-60), p. 4-59 y 4-60.
- Seguro: Orden con el cárter separado (barra guía y resortes, horquillas, tambor); revisión de horquillas, barra y ranuras del tambor: manual de taller Crypton FI 115, «Transmisión» (p. 4-67 a 4-69), p. 4-67 a 4-69.
- Seguro: Aceite a los 1.000 km y cada 2.000: manual del propietario Crypton FI (T115FL-5), cuadro, fila 20.
- Aprox.: Dibujo: vista de lado con el cárter abierto, como la fig. 13; forma de las ranuras, de las horquillas y del segmento de un cambio Yamaha de 4 marchas, sin escala.
- Aprox.: Qué horquilla va en cada eje (catálogo: horquilla 1 = ref. 11, horquilla 2 = ref. 12): en el dibujo la 1 en el secundario y la 2 en el primario; confirmar en el motor.
- Aprox.: Dónde van los resortes de la barra guía: deducido del plano.
- Aprox.: Función del contacto de neutro y de su resorte: práctica de taller.
- Aprox.: Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-propietario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 97 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 64 (impresa 7-27, 3 piezas), 69 (impresa 7-32, 2 piezas), 74 (impresa 8-1, 2 piezas), 79 (impresa 90-17, 2 piezas), 82 (impresa 8-3, 2 piezas), 92 (impresa 13-8, 2 piezas)
- `manual-taller-crypton-fi-115.pdf` (manual de servicio; 199 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 42 (impresa 4-59, 6 piezas), 43 (impresa 4-60, 6 piezas), 50 (impresa 4-67, 5 piezas), 52 (impresa -, 6 piezas), 54 (impresa 4-71, 7 piezas), 193 (impresa 8-3, 7 piezas)
- `manual-usuario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 101 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 11 (impresa 3-6, 3 piezas), 70 (impresa 6-32, 2 piezas), 73 (impresa 7-1, 2 piezas), 75 (impresa 7-3, 3 piezas), 78 (impresa 8-2, 2 piezas), 85 (impresa 10-2, 3 piezas)
  claves buscadas: barra, cambio, contacto, horquilla, horquillas, palanca, pasadores, resorte, resortes, segmento, tambor, tornillo · para más: `buscar_manual.py crypton-bf24 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Confirmar en el motor qué horquilla (ref. 11 o 12) mueve cada engranaje.
- Sin 3D: las piezas se entienden en el dibujo.
