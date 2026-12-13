<!-- json e889784eab0e -->
# Revisión rápida · crypton-eje-cambio

Eje de cambio y pedal · catálogo crypton-bf24 fig. 15 · página `motor/crypton-eje-cambio.html`

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 1 avisos.
  - aviso: armado transparente: 14·14 y 12·12 muy juntos (1.6 px de radio); solo se ven al tocar la pieza
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 4.3 · 10: 5.0 · 11: 4.7 · 12: 4.8  → promedio 4.8

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Eje de cambio ×1 · 2 Guía del trinquete ×1 · 3 Guía de cambio ×1 · 4 Soporte del trinquete ×1 · 5 Sello del eje de cambio ×1 · 6 Pasador de la guía ×1 · 7 Palanca de tope ×1 · 8 Resorte de la palanca de tope ×1 · 9 Tope del resorte del eje ×1 · 10 Arandelas del cojinete ×2 · 11 Cojinete de empuje ×1 · 12 Pasador del eje de cambio ×1 · 13 Resorte de la guía de cambio ×1 · 14 Arandela de la guía de cambio ×1 · 15 Pasador de cambio ×1 · 16 Brazo de desembrague ×1 · 17 Tornillo de ajuste del desembrague ×1 · 18 Anillo O del tornillo de ajuste ×1 · 19 Contratuerca del tornillo de ajuste ×1 · 20 Seguro de la palanca de tope ×1 · 21 Arandela de la palanca de tope ×1 · 22 Soporte de la palanca de tope ×1 · 23 Pedal de cambio ×1 · 24 Funda del pedal ×1 · 25 Perno del pedal ×1

## Grupos (nombre (id); tornillería aparte)
- **Pedal de cambio** [pedal]: Pedal de cambio (23), Funda del pedal (24) · Perno del pedal (25)
- **Brazo y tornillo de desembrague** [desembrague]: Brazo de desembrague (16), Tornillo de ajuste del desembrague (17) · Anillo O y contratuerca (18, 19)
- **Guía de cambio** [guia]: Guía de cambio (3), Pasador de cambio (15), Resorte de la guía de cambio (13) · Arandela de la guía (14)
- **Trinquete y cojinete** [trinquete]: Soporte del trinquete (4), Guía del trinquete (2), Cojinete de empuje (11) · Arandelas y pasador (10, 6)
- **Palanca de tope** [tope]: Palanca de tope (7), Resorte de la palanca de tope (8), Soporte de la palanca de tope (22) · Seguro y arandela (20, 21)
- **Eje de cambio y sello** [eje]: Eje de cambio (1), Sello del eje de cambio (5), Tope del resorte del eje (9) · Pasador del eje (12)

## Desarme
1. Pedal. Marca la posición del pedal (23) en el estriado, saca el perno (25) y retíralo con su funda (24). Al armar: en la misma marca; apriete del perno a 23 N·m (manual de taller, p. 4-56).
2. Desembrague (si lo revisas). Con aceite drenado y la tapa derecha fuera (fig. 12), afloja la contratuerca (19) y saca el tornillo de ajuste (17), su anillo O (18) y el brazo de desembrague (16). Al armar: anillo O nuevo y ajustar el desembrague.
3. Guía de cambio. Con aceite drenado, tapa derecha y embrague fuera (fig. 12), saca la arandela (14), el resorte (13), la guía de cambio (3) con el pasador de cambio (15), el soporte del trinquete (4), la guía (2) y su pasador (6). Al armar: trinquetes en su ventana.
4. Cojinete. Retira las arandelas (10) y el cojinete de empuje (11) de la punta del tambor. Al armar: el cojinete entre sus dos arandelas, con grasa de litio (LS en el dibujo, p. 4-56).
5. Palanca de tope. Saca el seguro (20), la arandela (21), el soporte (22) y la palanca de tope (7) con su resorte (8). Al armar: seguro nuevo, puntas del resorte en la palanca y en el saliente del cárter; rodillo asentado en el segmento.
6. Eje de cambio. Saca el eje (1) por el lado del embrague, con la palanca de cambio (fig. 14), y luego el tope de su resorte (9); revisa el pasador (12) y el sello (5). Al armar: resorte en su tope; sello que gotea, nuevo, con grasa en el labio y cinta en el estriado.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Eje de cambio** · cambia · taller · EJE SELECTOR COMPLETO · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La barra de acero que atraviesa el motor: en una punta lleva el estriado del pedal (23) y en la otra el brazo que mueve la guía de cambio (3), con su resorte de regreso.
  - sirve: Lleva el movimiento de tu pie hasta el tambor del cambio y, al soltar, su resorte devuelve el pedal al centro.
  - porque: Doblado, dañado o gastado, va nuevo, igual que su resorte (manual de taller); no se endereza.
  - cuando: Revísalo cuando saques el embrague.
  - fallas: maluso: Un golpe en el pedal (caída) dobla el eje.; desgaste: Con los años se vence el resorte de regreso.
  - sintomas: Pedal que no regresa.; Pedal flojo o con juego.; Cambios que no entran.
  - arrastra: Eje doblado → roza en el cárter → el pedal queda abajo y no entra el siguiente cambio.
  - conecta: 23, 3, 9, 5 · efectos: 0
- **2 · Guía del trinquete** · cambia · taller · GUIA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La placa curva que va detrás del soporte del trinquete (4), sobre el cojinete de empuje (11), ubicada con su pasador (6).
  - sirve: Abre y cierra los trinquetes en el momento justo para que empujen el segmento un solo paso.
  - porque: Doblada o dañada, va nueva (manual de taller).
  - cuando: Revísalo cuando saques el embrague.
  - fallas: desgaste: Se gasta donde rozan los trinquetes.
  - sintomas: Se salta marchas.; Cambios que no entran.
  - arrastra: Guía gastada → el trinquete empuja de más → se salta una marcha.
  - conecta: 4, 3, 6 · efectos: 0
- **3 · Guía de cambio** · cambia · taller · GUIA DE CAMBIO · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La placa con una ventana por donde trabajan los trinquetes; la mueve el brazo del eje de cambio (1).
  - sirve: Al pisar el pedal se corre y arrastra el soporte del trinquete (4) para que gire el tambor.
  - porque: Doblada o dañada, va nueva; su resorte (13) gastado, también (manual de taller).
  - cuando: Revísalo cuando saques el embrague.
  - fallas: desgaste: Con aceite viejo se gasta la ventana.; maluso: Cambios a la brava la doblan.
  - sintomas: Cambios duros o que no entran.; Pedal que no regresa.
  - arrastra: Guía doblada → el trinquete no engancha → no entra la marcha.
  - conecta: 1, 4, 13, 15 · efectos: 0
- **4 · Soporte del trinquete** · cambia · taller · SOSTEN DE SUJETADOR · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El disco que va en la punta del tambor con los dos trinquetes (uñas) que muerden el segmento.
  - sirve: Cada vez que pisas, sus trinquetes empujan el tambor un paso, hacia arriba o hacia abajo.
  - porque: Doblado o dañado, va nuevo (manual de taller).
  - cuando: Revísalo cuando saques el embrague.
  - fallas: desgaste: Se redondean las uñas de los trinquetes.
  - sintomas: Se salta marchas.; Pedal que baja sin cambiar.
  - arrastra: Trinquete redondeado → resbala en el segmento → el pedal baja y la marcha no cambia.
  - conecta: 3, 2, 15 · efectos: 0
- **5 · Sello del eje de cambio** · cambia · taller · SELLO ACEITE · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El sello de caucho del cárter por donde sale el eje de cambio (1) hacia el pedal, del lado izquierdo.
  - sirve: Deja girar el eje sin que se salga el aceite del motor.
  - porque: Dañado o gastado, va nuevo (manual de taller); si gotea, revisa también que el eje no esté doblado.
  - cuando: Revísalo cuando veas aceite detrás del pedal.
  - fallas: desgaste: El caucho se endurece con los años.; maluso: Un eje doblado lo rompe.
  - sintomas: Goteo de aceite detrás del pedal.; Mancha de aceite en el piso, lado izquierdo.
  - arrastra: Sello gastado → se sale el aceite → baja el nivel y sufre el motor.
  - conecta: 1 · efectos: 0
- **6 · Pasador de la guía** · reutiliza · taller · PASADOR DE CLAVIJA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El pasador corto que ubica la guía del trinquete (2) en su sitio.
  - sirve: Mantiene la guía quieta y en la posición justa.
  - porque: Sano se vuelve a poner; si se pierde, nuevo.
  - cuando: Revísalo cuando saques el embrague.
  - fallas: maluso: Se pierde al desarmar.
  - sintomas: Cambios que se saltan o no entran.
  - arrastra: Pasador perdido → la guía se corre → los cambios se descuadran.
  - conecta: 2, 4 · efectos: 0
- **7 · Palanca de tope** · cambia · taller · PALANCA DE TOPE COMPLETA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La palanca con un rodillo en la punta que se apoya en el segmento del tambor; gira en su soporte (22) jalada por un resorte (8).
  - sirve: Cae en el hueco de cada marcha y deja quieto el tambor, para que el cambio no se mueva solo.
  - porque: Doblada, dañada o con el rodillo áspero, va nueva (manual, p. 4-60).
  - cuando: Revísalo cuando saques el embrague.
  - fallas: desgaste: El rodillo se pone áspero.; maluso: Golpes de cambio la doblan.
  - sintomas: La moto se sale de cambio.; Cambios sin el «clic» de siempre.; Se salta marchas.
  - arrastra: Tope sin fuerza → el tambor queda entre dos marchas → se sale el cambio.
  - conecta: 8, 22, 4 · efectos: 0
- **8 · Resorte de la palanca de tope** · cambia · taller · RESORTE · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El resorte que aprieta la palanca de tope (7) contra el segmento; una punta va en la palanca y la otra en un saliente del cárter.
  - sirve: Le da la fuerza para que el tope sostenga cada marcha.
  - porque: Dañado o gastado, va nuevo (manual, p. 4-60).
  - cuando: Revísalo cuando saques el embrague.
  - fallas: desgaste: Pierde fuerza con los años.
  - sintomas: Cambios flojos, sin «clic».; Se sale de cambio.
  - arrastra: Resorte vencido → el tope no sostiene → la marcha se suelta.
  - conecta: 7 · efectos: 0
- **9 · Tope del resorte del eje** · reutiliza · taller · GANCHO DE RESORTE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tope fijo en el cárter donde se apoya la punta del resorte del eje de cambio (1).
  - sirve: Da el punto de apoyo para que el resorte devuelva el pedal al centro.
  - porque: Sano se vuelve a poner y se aprieta firme (el dibujo del manual, p. 4-56, no le da torque).
  - cuando: Revísalo cuando saques el embrague.
  - fallas: maluso: Se olvida enganchar el resorte al armar.; maluso: Se afloja con la vibración.
  - sintomas: Pedal que no regresa o queda flojo.
  - arrastra: Resorte fuera de su tope → el eje no regresa → el pedal queda abajo.
  - conecta: 1 · efectos: 0
- **10 · Arandelas del cojinete** · reutiliza · taller · ARANDELA PLANA · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Las dos arandelas planas que van a cada lado del cojinete de empuje (11).
  - sirve: Dan una cara lisa y dura para que el cojinete ruede.
  - porque: Lisas y sin marcas se vuelven a poner; marcadas, nuevas con el cojinete.
  - cuando: Revísalo cuando saques el embrague.
  - fallas: desgaste: Se marcan con los años.
  - sintomas: Ruido en el lado del embrague.
  - arrastra: Arandela marcada → el cojinete se traba → el mecanismo se pone duro.
  - conecta: 11 · efectos: 0
- **11 · Cojinete de empuje** · cambia · taller · COJINETES CON RODAMIENTOS · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El cojinete plano de agujas que va entre sus dos arandelas (10), en la punta del tambor.
  - sirve: Deja que el mecanismo del cambio gire suave aunque lo empujen en el sentido del tambor.
  - porque: Con agujas picadas, flojas o que giran áspero, va nuevo junto con sus arandelas.
  - cuando: Revísalo cuando saques el embrague.
  - fallas: desgaste: Con aceite viejo se pican las agujas.
  - sintomas: Cambios duros.; Ruido en el lado del embrague.
  - arrastra: Cojinete picado → el mecanismo frena → los cambios se ponen duros.
  - conecta: 10, 2 · efectos: 0
- **12 · Pasador del eje de cambio** · reutiliza · taller · PASADOR DE CLAVIJA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El pasador corto del brazo del eje de cambio (1).
  - sirve: Ubica el brazo y su resorte en la posición justa sobre el eje.
  - porque: Sano se vuelve a poner; si se pierde, nuevo.
  - cuando: Revísalo cuando saques el embrague.
  - fallas: maluso: Se pierde al desarmar.
  - sintomas: Pedal con juego.; Cambios que no completan el paso.
  - arrastra: Pasador perdido → el brazo queda corrido → el cambio no completa el paso.
  - conecta: 1 · efectos: 0
- **13 · Resorte de la guía de cambio** · cambia · taller · RESORTE DE COMPRESION · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El resorte pequeño que va entre la arandela (14) y la guía de cambio (3).
  - sirve: Aprieta la guía contra el trinquete para que trabaje sin juego.
  - porque: Dañado o gastado, va nuevo (manual, p. 4-60).
  - cuando: Revísalo cuando saques el embrague.
  - fallas: desgaste: Pierde fuerza con los años.
  - sintomas: Cambios imprecisos.; Se salta marchas.
  - arrastra: Resorte vencido → la guía baila → el trinquete empuja mal.
  - conecta: 3, 14 · efectos: 0
- **14 · Arandela de la guía de cambio** · reutiliza · taller · ARANDELA PLANA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela plana de afuera, sobre el resorte de la guía de cambio (13).
  - sirve: Le da apoyo al resorte.
  - porque: Sana se vuelve a poner.
  - cuando: Revísalo cuando saques el embrague.
  - fallas: maluso: Se pierde al desarmar.
  - sintomas: Ninguno propio: se nota en el resorte.
  - arrastra: Arandela perdida → el resorte no apoya → la guía queda floja.
  - conecta: 13 · efectos: 0
- **15 · Pasador de cambio** · reutiliza · taller · PASADOR CAMBIO · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El pasador largo que une la guía de cambio (3) con el soporte del trinquete (4).
  - sirve: Hace que la guía arrastre el trinquete cuando pisas.
  - porque: Recto y sin marcas se vuelve a poner; gastado, nuevo.
  - cuando: Revísalo cuando saques el embrague.
  - fallas: desgaste: Se marca donde roza.
  - sintomas: Cambios que no entran.
  - arrastra: Pasador gastado → la guía no arrastra el trinquete → la marcha no entra.
  - conecta: 3, 4 · efectos: 0
- **16 · Brazo de desembrague** · cambia · taller · BRAZO, DE CAMBIO 3 · 1 pieza · aprox.: sintomas, fallas, cuando
  - que: La palanca de la tapa derecha que, movida por la punta del eje de cambio (1) al pisar el pedal, empuja la varilla del embrague (fig. 12) y separa los discos.
  - sirve: Suelta el embrague mientras cambias, para que la marcha entre sin manigueta (el embrague es automático: zapatas centrífugas y discos).
  - porque: Dañado o gastado, va nuevo (manual de taller).
  - cuando: Revísalo cuando saques el embrague.
  - fallas: desgaste: Se gasta donde empuja.
  - sintomas: Cambios que entran con golpe.; La moto se arrastra o se apaga al cambiar.
  - arrastra: Brazo gastado → el embrague no se suelta del todo → cambios con golpe.
  - conecta: 17, 1 · efectos: 0
- **17 · Tornillo de ajuste del desembrague** · reutiliza · taller · TORNILLO DE AJUSTE · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El tornillo con su contratuerca (19) en la tapa derecha que gradúa cuánto empuja el brazo de desembrague (16).
  - sirve: Con él se ajusta el desembrague: muy apretado, el embrague patina; muy flojo, los cambios entran con golpe.
  - porque: Sano se vuelve a poner y se ajusta según el manual de taller (cap. 3); gastado, nuevo.
  - cuando: Revísalo cuando saques el embrague.
  - fallas: maluso: Moverlo sin el procedimiento descuadra el desembrague.; desgaste: Se gasta la punta.
  - sintomas: Embrague que patina.; Cambios con golpe o que arrastran.
  - arrastra: Tornillo muy apretado → el embrague queda medio suelto → patina y se quema.
  - conecta: 16, 18, 19 · efectos: 0
- **18 · Anillo O del tornillo de ajuste** · cambia · taller · ANILLO O · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de caucho del tornillo de ajuste (17).
  - sirve: Sella el tornillo para que no salga aceite por la tapa.
  - porque: Cada vez que se saque el tornillo, va nuevo.
  - cuando: Revísalo cuando saques el embrague.
  - fallas: desgaste: Se endurece con los años.
  - sintomas: Goteo de aceite en el tornillo de la tapa derecha.
  - arrastra: Anillo duro → gotea aceite → baja el nivel.
  - conecta: 17 · efectos: 0
- **19 · Contratuerca del tornillo de ajuste** · reutiliza · taller · TUERCA DE BRIDA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tuerca con pestaña que traba el tornillo de ajuste (17).
  - sirve: Deja el ajuste fijo para que no se corra con la vibración.
  - porque: Con la rosca sana se vuelve a poner; apriétala al terminar el ajuste del desembrague (manual de taller, cap. 3).
  - cuando: Revísalo cuando saques el embrague.
  - fallas: maluso: Se olvida apretarla tras ajustar.
  - sintomas: Desembrague que se desajusta solo.
  - arrastra: Tuerca floja → el tornillo gira → el embrague patina o arrastra.
  - conecta: 17 · efectos: 0
- **20 · Seguro de la palanca de tope** · cambia · taller · PRESILLA REDONDA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo elástico que sujeta la arandela (21) y el soporte de la palanca de tope (22).
  - sirve: Evita que la palanca se salga de su soporte.
  - porque: Al desarmar, va nuevo.
  - cuando: Revísalo cuando saques el embrague.
  - fallas: maluso: Se abre al sacarlo.
  - sintomas: Cambios que se salen.
  - arrastra: Seguro abierto → la palanca se sale → el tambor queda suelto.
  - conecta: 21, 22 · efectos: 0
- **21 · Arandela de la palanca de tope** · reutiliza · taller · ARANDELA PLANA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela plana entre el seguro (20) y el soporte (22).
  - sirve: Da apoyo al seguro.
  - porque: Sana se vuelve a poner.
  - cuando: Revísalo cuando saques el embrague.
  - fallas: maluso: Se pierde al desarmar.
  - sintomas: Ninguno propio.
  - arrastra: Arandela perdida → el seguro no apoya → la palanca baila.
  - conecta: 20, 22 · efectos: 0
- **22 · Soporte de la palanca de tope** · cambia · taller · COPA 1 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El buje corto sobre el que gira la palanca de tope (7).
  - sirve: Deja girar la palanca suave y en su sitio.
  - porque: Ovalado o con juego, va nuevo con la palanca.
  - cuando: Revísalo cuando saques el embrague.
  - fallas: desgaste: Se ovala con los años.
  - sintomas: Cambios sin «clic».; Tope que se traba.
  - arrastra: Soporte ovalado → la palanca se ladea → el tope no cae en su hueco.
  - conecta: 7, 20 · efectos: 0
- **23 · Pedal de cambio** · reutiliza · casa · PEDAL DE CAMBIO COMPLETO · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: El pedal de punta y talón del lado izquierdo, apretado al estriado del eje de cambio (1) con un perno (25).
  - sirve: Con la punta subes de marcha y con el talón bajas; la caja tiene 4 marchas.
  - porque: Derecho y con el estriado sano se vuelve a poner en su marca; doblado, nuevo.
  - cuando: Revísalo si sientes juego o tras una caída.
  - fallas: maluso: Caídas lo doblan; llevar el pie apoyado en el pedal suelta a medias el embrague y lo hace patinar.; desgaste: Perno flojo gasta el estriado.
  - sintomas: Pedal flojo o que baja de lado.; Pedal doblado que roza el motor.
  - arrastra: Perno flojo → el pedal baila en el estriado → se gasta y se suelta.
  - conecta: 1, 24, 25 · efectos: 0
- **24 · Funda del pedal** · cambia · casa · FUNDA DEL PEDAL DEL CAMBIO · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El caucho estriado en la punta del pedal (23).
  - sirve: Agarra el zapato para que no resbale al subir de marcha.
  - porque: Roto o liso, va nuevo.
  - cuando: Revísalo cuando lo veas roto.
  - fallas: desgaste: El sol y el uso lo rompen.
  - sintomas: Pie que resbala del pedal.; Caucho roto o suelto.
  - arrastra: Caucho liso → el pie resbala → cambio a medias.
  - conecta: 23 · efectos: 0
- **25 · Perno del pedal** · reutiliza · casa · PERNO · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El perno que aprieta el pedal (23) al estriado del eje.
  - sirve: Mantiene el pedal firme sobre el eje.
  - porque: Con la rosca sana se vuelve a poner; apriétalo a 23 N·m (manual de taller, p. 4-56).
  - cuando: Revísalo si sientes el pedal flojo.
  - fallas: desgaste: Se afloja con la vibración.
  - sintomas: Pedal flojo.
  - arrastra: Perno flojo → el pedal baila → se gasta el estriado.
  - conecta: 23, 1 · efectos: 0

## Cómo funciona
1. 1 · En reposo. El resorte del eje de cambio (1) tiene el pedal (23) en el centro y la palanca de tope (7) sostiene el tambor en neutro.
2. 2 · Pisas la punta. El eje gira y el brazo de desembrague (16) suelta el embrague. Enseguida la guía de cambio (3) corre el trinquete (4), que empuja el segmento.
3. 3 · Entra la 1.ª. El segmento gira un paso y la palanca de tope (7) cae en el hueco siguiente: el tambor queda quieto en la nueva marcha.
4. 4 · Sueltas el pedal. El resorte devuelve el eje y el pedal al centro; el trinquete vuelve sin mover el tambor y el embrague pega otra vez.
5. 5 · El pedal no regresa. Con el resorte del eje vencido o el eje doblado por una caída, el pedal se queda abajo y el siguiente cambio no entra (taller).

## Si falla
- **Caída sobre el lado izquierdo**: Pedal de cambio: El pedal se dobla y el golpe pasa al eje por el estriado. → Eje de cambio: El eje se dobla y roza en el cárter. → Sello del eje de cambio: El sello se rompe y gotea aceite.
- **Contratuerca floja**: Contratuerca del tornillo de ajuste: La vibración afloja la contratuerca. → Tornillo de ajuste del desembrague: El tornillo gira y se corre el ajuste. → Brazo de desembrague: El brazo empuja de más: el embrague queda medio suelto, patina en las subidas y se quema.
- **Aceite vencido**: Guía de cambio: Con aceite vencido se gasta la ventana de la guía de cambio. → Soporte del trinquete: El trinquete engancha a medias y se redondean sus uñas. → Palanca de tope: El tambor queda a medio paso; el tope lo empuja al hueco más cercano y la marcha se sale o cae en neutro.

## Cuándo
- Aceite del motor (también lubrica el mecanismo del cambio): A los 1.000 km y luego cada 2.000 km. También lubrica la caja. · Manual del propietario Yamaha Crypton FI (T115FL-5, códigos BF2), copia entregada por el usuario, cuadro de mantenimiento (cap. 7; columnas 1.000 km o 1 mes, 3.000 o 4, 5.000 o 7, 7.000 o 10, 9.000 o 13; después se repite el ciclo cada 2.000 km), fila 20 'Aceite de motor: cambiar. En los primeros 1000 km y cada 2000 km'; consultado el 14-nov-2026 Seguro

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 15.
- Seguro: Orden de desarme, revisión del eje, la palanca del cambio, los resortes, la guía de cambio, el soporte del trinquete, la guía, la palanca de tope y el sello; puntas de los resortes al armar: manual de taller Crypton FI 115, «Eje de cambio» (p. 4-56 a 4-60).
- Seguro: Brazo de desembrague y tornillo de ajuste de la liberación del embrague; ajuste del desembrague tras armar: manual de taller Crypton FI 115, «Embrague» (p. 4-50 y 4-52).
- Seguro: Pedal al lado izquierdo, punta para subir y talón para bajar, 4 marchas: manual del propietario Crypton FI (T115FL-5), «Pedal de cambio» (p. 4-5).
- Seguro: Aceite a los 1.000 km y cada 2.000: manual del propietario Crypton FI (T115FL-5), cuadro, fila 20.
- Aprox.: Dibujo: vista desde arriba con el eje atravesado, sin escala; forma de las guías, del trinquete y del pedal de un cambio Yamaha de 4 marchas.
- Aprox.: Orden de desarme: el manual trae dos; la lámina sigue la tabla (p. 4-56/4-57), que saca la palanca de tope antes que el eje; los pasos escritos (p. 4-58/4-59) sacan el eje primero. Los dos sirven.
- Aprox.: Dónde va cada pasador (ref. 6 en la guía y ref. 12 en el brazo del eje) y el soporte de la palanca de tope: deducido del plano y del orden del manual.
- Aprox.: «Cómo funciona»: el segmento con 5 lóbulos y un paso de 72° es un esquema.
- Aprox.: Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-propietario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 97 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 33 (impresa 5-2, 4 piezas), 34 (impresa 6-1, 4 piezas), 42 (impresa 7-5, 4 piezas), 70 (impresa 7-33, 5 piezas), 71 (impresa 7-34, 5 piezas), 92 (impresa 13-8, 3 piezas)
- `manual-taller-crypton-fi-115.pdf` (manual de servicio; 199 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 41 (impresa 4-58, 9 piezas), 42 (impresa 4-59, 7 piezas), 43 (impresa 4-60, 7 piezas), 96 (impresa 6-17, 7 piezas), 101 (impresa 6-22, 7 piezas), 195 (impresa 8-5, 7 piezas)
- `manual-usuario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 101 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 31 (impresa 4-3, 5 piezas), 33 (impresa 5-2, 4 piezas), 41 (impresa 6-3, 4 piezas), 69 (impresa 6-31, 4 piezas), 70 (impresa 6-32, 6 piezas), 85 (impresa 10-2, 4 piezas)
  claves buscadas: anillo, arandela, arandelas, brazo, cambio, cojinete, contratuerca, funda, palanca, pasador, pedal, perno, resorte, seguro, sello, soporte, tornillo, trinquete · para más: `buscar_manual.py crypton-bf24 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques: el de 23 N·m se asignó al perno del pedal siguiendo su línea en el dibujo del manual (p. 4-56); el tope del resorte no tiene torque en el dibujo y la contratuerca va con el ajuste del cap. 3.
- Ajuste del desembrague (manual de taller, cap. 3): la copia disponible empieza en la p. 4-18; falta el procedimiento.
- La fig. 14 llama «palanca de tope» a su ref. 7, que el catálogo lista como SHIFT LEVER ASSY; la palanca de tope del catálogo es la ref. 7 de esta figura: revisar la fig. 14.
- Catálogo: 9 min (meta 1,5) por leer el manual traducido a máquina para ubicar el desembrague.
- Sin 3D: las piezas se entienden en el dibujo.
