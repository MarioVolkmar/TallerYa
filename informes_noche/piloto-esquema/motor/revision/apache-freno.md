<!-- json 268aa362ab51 -->
# Revisión rápida · apache-freno

Freno delantero · TVS Apache RTR 160 4V · catálogo tvs-apache160-4v fig. 39 · página `motor/apache-freno.html` · hermana `hunk-freno` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 2 avisos.
  - aviso: armado transparente: 20·20 y 22·22b muy juntos (1.2 px de radio); solo se ven al tocar la pieza
  - aviso: ficha 40.que: «pin», pero las fichas usan «seguro»: ¿la misma pieza con otro nombre?
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 4.5 · 8: 4.7 · 9: 4.3 · 10: 5.0 · 11: 4.7 · 12: 4.8  → promedio 4.67

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Pistón de la bomba ×1 · 2 Seguro del pistón ×1 · 3 Guardapolvo del seguro ×1 · 4 Aislante del pistón ×1 · 5 Guardapolvo del pistón ×1 · 6 Resorte del pistón ×1 · 7 Tornillo de la manigueta ×1 · 8 Tornillos de la tapa ×2 · 9 Tapa del depósito ×1 · 10 Diafragma del depósito ×1 · 11 Arandela de sello de la bomba ×1 · 12 Abrazadera de la bomba ×1 · 13 Tornillos de la abrazadera ×2 · 14 Bomba del freno ×1 · 15 Manigueta del freno ×1 · 16 Tuerca de la manigueta ×1 · 17 Interruptor de la luz de freno ×1 · 18 Tornillo del interruptor ×1 · 19 Cable del interruptor ×1 · 20 Manguera del freno ×1 · 21 Arandelas de la unión ×4 · 22 Tornillos de unión ×2 · 23 Platina del diafragma ×1 · 24 Tapones de los pasadores ×2 · 25 Purgador ×1 · 26 Tapa del purgador ×1 · 27 Cáliper (cuerpo) ×1 · 28 Guardapolvo del pasador largo ×1 · 29 CALIPER DELANTERO (COMPLETO) ×1 · 30 Pasador deslizante largo ×1 · 31 Resorte de las pastillas ×1 · 32 Pasadores de las pastillas ×2 · 33 Tuerca deslizadora ×1 · 34 Pastilla interna ×1 · 35 Pastilla externa ×1 · 36 Tornillos del soporte ×2 · 37 Resorte del pasador corto ×1 · 38 Pasador deslizante corto ×1 · 39 Pistones del cáliper ×2 · 40 Guardapolvo del pasador corto ×1 · 41 Soporte del cáliper ×1 · 42 Sellos de los pistones ×2 · 43 Guardapolvos de los pistones ×2

## Grupos (nombre (id); tornillería aparte)
- **Bomba y depósito** [bomba]: Bomba del freno (14), Tapa del depósito (9), Platina del diafragma (23), Diafragma del depósito (10), Arandela de sello de la bomba (11), Pistón de la bomba (1), Seguro del pistón (2), Guardapolvo del seguro (3), Aislante del pistón (4), Guardapolvo del pistón (5), Resorte del pistón (6), Abrazadera de la bomba (12) · Tornillos de la tapa (8) · Tornillos de la abrazadera (13)
- **Manigueta e interruptor** [manigueta]: Manigueta del freno (15), Interruptor de la luz de freno (17), Cable del interruptor (19) · Tornillo y tuerca de la manigueta (7, 16) · Tornillo del interruptor (18)
- **Manguera** [manguera]: Manguera del freno (20) · Unión en la bomba (22a, 21a) · Unión en el cáliper (22b, 21b)
- **Cáliper y soporte** [caliper]: Cáliper (cuerpo) (27), Soporte del cáliper (41), Purgador (25), Tapa del purgador (26), Pistones del cáliper (39a), Pistones del cáliper (39b), Sellos de los pistones (42a), Sellos de los pistones (42b), Guardapolvos de los pistones (43a), Guardapolvos de los pistones (43b), Guardapolvo del pasador largo (28), Pasador deslizante largo (30), Pasador deslizante corto (38), Guardapolvo del pasador corto (40), Resorte del pasador corto (37), Tuerca deslizadora (33) · Tornillos del soporte (36)
- **Pastillas** [pastillas]: Pastilla interna (34), Pastilla externa (35), Resorte de las pastillas (31), Pasadores de las pastillas (32), Tapones de los pasadores (24), Tapones de los pasadores (24b)

## Desarme
1. Tapa del depósito. Manubrio recto y trapo sobre la pintura: el líquido de frenos la daña. Saca los dos tornillos (8), la tapa (9), la platina (23) y el diafragma (10), y vacía el depósito con una jeringa.
2. Unión en la bomba. Con el depósito vacío y un trapo debajo, suelta el tornillo de unión (22): sale con sus dos arandelas (21). Tapa la punta de la manguera (20) para que no entre mugre. Al armar: arandelas nuevas.
3. Manigueta. Primero la tuerca (16) de abajo, después el tornillo (7), y la manigueta (15) sale hacia adelante. Al armar: grasa en el tornillo y tuerca nueva bien apretada; la manigueta debe volver sola.
4. Interruptor de la luz de freno. Desconecta su cable (19), suelta el tornillo (18) y sale el interruptor (17). Al armar, prueba que la luz de freno prenda apenas aprietas la manigueta.
5. Abrazadera y bomba. Suelta los dos tornillos (13) de la abrazadera (12) y la bomba (14) sale del manubrio. Al montarla, aprieta primero el tornillo de arriba y deja la bomba en un ángulo cómodo para la mano.
6. Por dentro de la bomba. En el banco, con alicate de seguros: saca el guardapolvo (3) y el seguro (2), y salen el pistón (1), el aislante (4), el otro guardapolvo (5) y el resorte (6). Van nuevos (kit), con líquido limpio.
7. Tornillos del soporte. Para pastillas empieza aquí, sin soltar la manguera. Moto en su gato y freno frío. Saca los dos tornillos (36) que sujetan el soporte (41) a la barra. Si abrirás el cáliper, afloja antes su tornillo de unión (22).
8. Sacar el cáliper. Sale con su soporte, deslizándolo fuera del disco. Si no vas a desarmarlo, déjalo colgando sin estirar la manguera (20) y no aprietes la manigueta: los pistones se salen.
9. Tapones y pasadores. Quita los dos tapones (24) y saca los dos pasadores de las pastillas (32): al salir, las pastillas quedan sueltas. Si un pasador está oxidado o doblado, va nuevo.
10. Pastillas. Salen la interna (34) y la externa (35). Mira el indicador de desgaste: si una llegó, cambia el juego. Al armar: limpia los pistones, empújalos con la mano sin que rebose el depósito y bombea la manigueta antes de rodar.
11. (heredado)
12. Separar el cuerpo del soporte. Con el cáliper en prensa de mordazas blandas, quita el tornillo de unión (22) con sus dos arandelas (21) (nuevas al armar), saca la manguera (20) y drena el líquido. El cuerpo sale de los pasadores.
13. Pasadores y guardapolvos. Saca los pasadores largo (30) y corto (38) y sus guardapolvos (largo (28), corto (40)), el resorte (37) y la tuerca deslizadora (33). Caucho roto va nuevo. Al armar: grasa de silicona.
14. Pistones. Con el purgador puesto y cerrado, sácalos con aire comprimido a poca presión por la entrada del líquido, un taco de madera frente a los dos, trapo grueso y los dedos lejos. Un pistón rayado o picado va nuevo.
15. Purgador. Sale después de los pistones: el aire necesita el purgador cerrado. Quita la tapa (26) y desenrosca el purgador (25) con cuidado: es de acero y el cáliper de aluminio. Si está pegado, no lo fuerces.
16. Sellos y guardapolvos. Saca los guardapolvos (43) y los sellos (42) con un palillo de plástico, sin rayar la ranura. Van siempre nuevos, untados con líquido limpio. Al armar: líquido DOT 3 o DOT 4 nuevo y purga.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Pistón de la bomba** · cambia · taller · PISTÓN BOMBA FRENO · 1 pieza · mismo código que las refs. 2, 3, 4, 5, 6, 10, 11: se venden juntas · aprox.: porque
  - que: La pieza que empuja el líquido dentro de la bomba, con sus copas de caucho. La manigueta (15) la empuja a través del aislante (4) y el resorte (6) la regresa.
  - sirve: Convierte el apretón de tu mano en presión del líquido, que baja por la manguera (20) hasta los pistones del cáliper (39).
  - porque: Se vende en el kit de reparación con las refs. 2 a 6, 10 y 11 (mismo código); copas hinchadas o rayadas no se reparan.
  - cuando: Al cambiar el líquido (liquido), cada 21.000 km o 2 años (manual de usuario TVS, aprox.), mira si la bomba suda; con fuga o manigueta que se hunde, se abre y lleva el kit nuevo.
  - fallas: edad: El caucho de las copas se endurece con los años y deja de sellar.; humedad: El líquido viejo con agua hincha las copas.; desgaste: Si el cilindro está rayado, las copas se cortan con el roce.
  - sintomas: La manigueta se va hasta el puño; Líquido por el guardapolvo de la bomba; El freno se queda pegado
  - arrastra: Copas sin sellar → la manigueta (15) se hunde y frenas menos.
  - conecta: 15, 6, 2, 14 · efectos: 0
- **2 · Seguro del pistón** · cambia · taller · PIN SEGURIDAD · 1 pieza · mismo código que las refs. 1, 3, 4, 5, 6, 10, 11: se venden juntas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un anillo de acero en forma de C que se aloja en la boca del cilindro de la bomba.
  - sirve: Retiene el pistón (1) y su resorte (6) dentro de la bomba.
  - porque: Viene en el kit de reparación (mismo código que las refs. 1, 3 a 6, 10 y 11); uno abierto o deformado no sujeta.
  - cuando: Al cambiar el líquido, cada 21.000 km o 2 años (manual de usuario TVS, aprox.), mira si la bomba suda; con fuga o manigueta esponjosa se abre y lleva el kit nuevo.
  - fallas: maluso: Se deforma si lo abres de más con el alicate al sacarlo.; humedad: El agua que entra por el guardapolvo lo oxida.
  - sintomas: Pistón que asoma por la boca; Seguro deformado o fuera de su ranura
  - arrastra: Seguro flojo → el pistón se corre y la manigueta pierde recorrido.
  - conecta: 1, 3 · efectos: 0
- **3 · Guardapolvo del seguro** · cambia · taller · GUARDAPOLVO · 1 pieza · mismo código que las refs. 1, 2, 4, 5, 6, 10, 11: se venden juntas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un capuchón de caucho que cubre la boca de la bomba, junto al seguro (2).
  - sirve: No deja entrar agua ni polvo al cilindro de la bomba.
  - porque: Viene en el kit de reparación; roto deja entrar agua que oxida el cilindro.
  - cuando: Al cambiar el líquido, cada 21.000 km o 2 años (manual de usuario TVS, aprox.), mira si la bomba suda; con fuga o manigueta esponjosa se abre y lleva el kit nuevo.
  - fallas: edad: El caucho se reseca y se agrieta con el sol y los años.; maluso: Se rompe si lo sacas con un destornillador.
  - sintomas: Caucho roto o reseco; Óxido o mugre en la boca de la bomba
  - arrastra: Guardapolvo roto → entra agua → el cilindro de la bomba se oxida y las copas se rayan.
  - conecta: 2, 1 · efectos: 0
- **4 · Aislante del pistón** · cambia · taller · AISLANTE · 1 pieza · mismo código que las refs. 1, 2, 3, 5, 6, 10, 11: se venden juntas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una pieza pequeña del kit de la bomba que va con el pistón (1); el catálogo la llama «aislante».
  - sirve: Va entre el pistón y la punta de la manigueta (15) según el plano; se cambia con el kit.
  - porque: Viene en el kit de reparación (mismo código que el pistón).
  - cuando: Al cambiar el líquido, cada 21.000 km o 2 años (manual de usuario TVS, aprox.), mira si la bomba suda; con fuga o manigueta esponjosa se abre y lleva el kit nuevo.
  - fallas: desgaste: La punta de la manigueta la empuja en cada frenada.; edad: Se reseca y se parte con los años.
  - sintomas: Pieza partida o gastada al desarmar
  - arrastra: Aislante gastado → juego en la manigueta antes de que frene.
  - conecta: 1, 15 · efectos: 0
- **5 · Guardapolvo del pistón** · cambia · taller · GUARDAPOLVO · 1 pieza · mismo código que las refs. 1, 2, 3, 4, 6, 10, 11: se venden juntas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El otro guardapolvo de caucho de la bomba, del lado del pistón (1), según el catálogo.
  - sirve: Protege el pistón de la mugre que entra por la boca de la bomba.
  - porque: Viene en el kit de reparación; se cambia con él.
  - cuando: Al cambiar el líquido, cada 21.000 km o 2 años (manual de usuario TVS, aprox.), mira si la bomba suda; con fuga o manigueta esponjosa se abre y lleva el kit nuevo.
  - fallas: edad: El caucho se endurece con los años.; humedad: El agua que pasa lo pudre.
  - sintomas: Caucho roto o reseco; Mugre en el pistón
  - arrastra: Guardapolvo dañado → mugre en el pistón → fuga por la bomba.
  - conecta: 1, 3 · efectos: 0
- **6 · Resorte del pistón** · cambia · taller · RESORTE · 1 pieza · mismo código que las refs. 1, 2, 3, 4, 5, 10, 11: se venden juntas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un resorte de acero dentro del cilindro de la bomba, detrás del pistón (1).
  - sirve: Regresa el pistón y la manigueta (15) cuando sueltas, para que el líquido vuelva al depósito.
  - porque: Viene en el kit de reparación; se cambia con el pistón.
  - cuando: Al cambiar el líquido, cada 21.000 km o 2 años (manual de usuario TVS, aprox.), mira si la bomba suda; con fuga o manigueta esponjosa se abre y lleva el kit nuevo.
  - fallas: edad: Con los años pierde fuerza.; humedad: El óxido lo debilita cuando el líquido tiene agua.
  - sintomas: La manigueta no regresa sola; El freno queda frenando un poco
  - arrastra: Resorte vencido → el pistón no regresa → el freno queda frenando un poco y se calienta.
  - conecta: 1, 15 · efectos: 0
- **7 · Tornillo de la manigueta** · cambia · facil · TORNILLO LEVA FRENO · 1 pieza · aprox.: porque, cuando
  - que: El eje sobre el que gira la manigueta (15).
  - sirve: Deja girar la manigueta suave y sin juego.
  - porque: Si está gastado u oxidado, cámbialo; es barato.
  - cuando: Límpialo y engrásalo con grasa de silicona en cada servicio.
  - fallas: desgaste: Sin grasa se gasta y la manigueta queda con juego.; humedad: Se oxida y la manigueta no regresa sola.
  - sintomas: La manigueta queda dura o regresa despacio.; Chirría al frenar.
  - arrastra: Eje gastado → la manigueta (15) queda con juego.
  - conecta: 15, 16 · efectos: 0
- **8 · Tornillos de la tapa** · cambia · facil · TORNILLO TANQUE BOMBA FRENO · 2 piezas · mismo código que las refs. 9: se venden juntas · aprox.: porque, cuando
  - que: Dos tornillos chiquitos de cabeza plana que sujetan la tapa (9).
  - sirve: Mantienen la tapa cerrada y apretada sobre el diafragma.
  - porque: Son baratos: si la cabeza está dañada, cámbialos.
  - cuando: Revísalos cada vez que abras el depósito. Al armar: torque sin dato (manual de servicio), suaves.
  - fallas: maluso: Se barren con un destornillador que no es el de la medida.; humedad: Se pegan por el óxido.
  - sintomas: La cabeza está barrida y el destornillador no agarra.
  - arrastra: Tornillo barrido → no puedes abrir el depósito para cambiar el líquido.
  - conecta: 9 · efectos: 0
- **9 · Tapa del depósito** · cambia · facil · TAPA TANQUE BOMBA FRENO · 1 pieza · mismo código que las refs. 8: se venden juntas · aprox.: porque, cuando
  - que: La tapa de arriba del depósito de la bomba. Trae marcado el tipo de líquido.
  - sirve: Cierra el depósito para que no entre polvo ni agua. Mira lo que dice antes de completar: así no echas un líquido equivocado.
  - porque: Si se raja, se cambia; no se pega.
  - cuando: Ábrela solo para completar o cambiar el líquido, con el manubrio recto. Límpiala antes y tapa la pintura con un trapo: el líquido de frenos la mancha.
  - fallas: golpe: Se raja en una caída.; maluso: Si aprietas de más los tornillos, la tapa se tuerce y deja de sellar.
  - sintomas: Hay líquido seco o pegajoso alrededor de la tapa.; La tapa está rajada o los tornillos tienen la cabeza dañada.
  - arrastra: Tapa rajada → entra agua y el líquido (liquido) se daña antes de tiempo.
  - conecta: 8, 23, 10 · efectos: 0
- **10 · Diafragma del depósito** · cambia · facil · DIAFRAGMA BOMBA FRENO · 1 pieza · mismo código que las refs. 1, 2, 3, 4, 5, 6, 11: se venden juntas · aprox.: porque, cuando
  - que: Un fuelle de caucho dentro del depósito, debajo de la tapa.
  - sirve: Tapa el líquido sin dejar que toque el aire. Se estira hacia abajo a medida que las pastillas se gastan y el nivel baja.
  - porque: Si está rajado, cámbialo. Si está bien, lávalo y vuelve a ponerlo con el fuelle recogido.
  - cuando: Revísalo cada vez que cambies el líquido (liquido).
  - fallas: edad: El caucho se endurece y se raja con los años.; humedad: El líquido viejo lo hincha.
  - sintomas: Está rajado, duro o hinchado.; El líquido se oscurece rápido.
  - arrastra: Diafragma rajado → el líquido (liquido) chupa humedad y pierde fuerza.
  - conecta: 9, 23, liquido · efectos: 0
- **11 · Arandela de sello de la bomba** · cambia · taller · ARANDELA SELLO BOMBA · 1 pieza · mismo código que las refs. 1, 2, 3, 4, 5, 6, 10: se venden juntas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un anillo de sello de la bomba que el catálogo vende en el mismo código que el pistón y el diafragma.
  - sirve: Sella una unión de la bomba para que no salga líquido.
  - porque: Viene en el kit de reparación y va nueva siempre que abras la bomba.
  - cuando: Al cambiar el líquido, cada 21.000 km o 2 años (manual de usuario TVS, aprox.), mira si la bomba suda; con fuga o manigueta esponjosa se abre y lleva el kit nuevo.
  - fallas: edad: El caucho se endurece y deja de sellar.; maluso: Se corta si se monta seco o torcido.
  - sintomas: Humedad de líquido en el cuerpo de la bomba
  - arrastra: Sello vencido → humedad de líquido en la bomba → el líquido daña la pintura.
  - conecta: 14 · efectos: 0
- **12 · Abrazadera de la bomba** · cambia · taller · ABRAZADERABOMBAFRENO · 1 pieza · mismo código que las refs. 13: se venden juntas · aprox.: sirve, porque, cuando
  - que: La media luna que abraza el manubrio por detrás de la bomba (14).
  - sirve: Fija la bomba al manubrio. Al montarla, la marca «UP» va hacia arriba y sus tornillos (13) a torque sin dato (manual de servicio).
  - porque: Si está rajada, cámbiala; no aguanta el apriete.
  - cuando: Revisa el apriete en cada servicio.
  - fallas: maluso: Se raja si se aprieta de más o en desorden.; golpe: Se dobla en una caída.
  - sintomas: La bomba gira en el manubrio al frenar duro.
  - arrastra: Abrazadera floja → la bomba gira y la manigueta (15) queda en mal ángulo.
  - conecta: 13, 14 · efectos: 0
- **13 · Tornillos de la abrazadera** · cambia · taller · TORNILLO · 2 piezas · mismo código que las refs. 12: se venden juntas · aprox.: porque, cuando
  - que: Los dos tornillos que cierran la abrazadera (12) de la bomba.
  - sirve: Aprietan la abrazadera contra el manubrio.
  - porque: Si la rosca está dañada, cámbialos.
  - cuando: Al armar: la marca «UP» de la abrazadera hacia arriba y torque sin dato (manual de servicio); primero el de arriba y luego el de abajo.
  - fallas: maluso: Se barren si se aprietan de más.
  - sintomas: La bomba se mueve en el manubrio.
  - arrastra: Perno flojo → la bomba se mueve al frenar.
  - conecta: 12 · efectos: 0
- **14 · Bomba del freno** · repara · taller · BOMBA FRENO DELANTERA (COMPLETO) · 1 pieza · el cuerpo no se vende solo: la bomba viene completa · aprox.: porque, cuando
  - que: El cilindro de aluminio con depósito que va en el manubrio, al lado derecho.
  - sirve: Convierte el apretón de tu mano en presión de líquido. Esa presión baja por la manguera (20) y hace que el cáliper apriete el disco.
  - porque: Si el cilindro está liso, basta con cambiar el kit de adentro (1). Si está rayado, oxidado o rajado, va la bomba completa.
  - cuando: Revísala cada vez que cambies el líquido (liquido), cada 2 años: que no gotee, que el líquido se vea claro y que la manigueta quede firme.
  - fallas: desgaste: Si el líquido trae mugre o lleva años sin cambiarse, el cilindro se raya por dentro. Ahí ni las copas nuevas sellan.; humedad: El líquido chupa humedad del aire. Con los años esa agua oxida el cilindro y tapa el orificio que deja volver el líquido.; golpe: En una caída la bomba se puede rajar o doblar donde gira la manigueta.
  - sintomas: La manigueta (15) se hunde hasta el puño o baja despacio con la moto quieta.; Ves gotas o manchas de líquido debajo de la bomba o en el puño.; El freno queda pegado y la rueda se calienta.; El líquido del depósito está oscuro.
  - arrastra: Cilindro rayado → corta las copas del kit nuevo (1) en pocos días.; Bomba sin presión → la manguera (20) y el cáliper no frenan.
  - conecta: 1, 15, 12, 20, liquido · efectos: 0
- **15 · Manigueta del freno** · cambia · facil · LEVA DERECHA · 1 pieza · aprox.: porque, cuando
  - que: La palanca de aluminio delante del puño derecho.
  - sirve: Es lo que aprietas para frenar. Multiplica la fuerza de tu mano y empuja el pistón de la bomba (14).
  - porque: Una manigueta doblada no se endereza: el aluminio se debilita y se puede partir frenando. Al cambiarla, la tuerca (16) va nueva; el tornillo (7) se reutiliza si no está gastado.
  - cuando: Revisa el juego en cada servicio, y después de cualquier caída.
  - fallas: golpe: Se dobla o se parte en una caída.; desgaste: Sin grasa, el agujero del eje se agranda y queda con juego.
  - sintomas: Tiene juego de lado a lado.; Está doblada o con la punta partida.; Queda dura o regresa despacio.
  - arrastra: Manigueta doblada → la luz de freno queda prendida o el freno queda pegado.
  - conecta: 7, 16, 1, 17 · efectos: 0
- **16 · Tuerca de la manigueta** · cambia · facil · TUERCA LEVA FRENO · 1 pieza · sin código propio en el catálogo · aprox.: porque, cuando
  - que: Una tuerca con anillo de nailon, debajo del eje de la manigueta (15).
  - sirve: Asegura el eje para que no se salga con la vibración.
  - porque: Al quitarla pierde el agarre: pon una nueva cada vez.
  - cuando: Cámbiala cada vez que desarmes la manigueta. Al armar: torque sin dato (manual de servicio).
  - fallas: desgaste: El anillo de nailon pierde agarre cada vez que se quita.
  - sintomas: Se suelta con la mano o gira sin frenar.
  - arrastra: Tuerca floja → el eje se sale y la manigueta (15) queda suelta.
  - conecta: 7 · efectos: 0
- **17 · Interruptor de la luz de freno** · cambia · facil · SWICHE STOP · 1 pieza · mismo código que las refs. 18, 19: se venden juntas · aprox.: porque, cuando
  - que: El interruptor de la luz de freno, atornillado debajo de la bomba (14).
  - sirve: Prende la luz de freno cuando aprietas la manigueta (15), para que el de atrás te vea frenar.
  - porque: No se abre: si falla, se cambia completo.
  - cuando: Pruébalo antes de salir: aprieta la manigueta y mira que prenda la luz. Si lo cambias, vuelve a probarlo antes de rodar.
  - fallas: humedad: El agua de las lavadas oxida el contacto.; golpe: Un golpe en la manigueta lo deja hundido.
  - sintomas: La luz de freno no prende al frenar.; La luz queda prendida todo el tiempo.
  - arrastra: Interruptor dañado → la luz de freno no avisa y te pueden chocar por detrás.
  - conecta: 15, 18 · efectos: 0
- **18 · Tornillo del interruptor** · cambia · facil · TORNILLO Y ARANDELA · 1 pieza · mismo código que las refs. 17, 19: se venden juntas · aprox.: porque, cuando
  - que: Un tornillo chiquito con arandela que sujeta el interruptor (17).
  - sirve: Mantiene el interruptor en su sitio, tocando la manigueta.
  - porque: Si está barrido, cámbialo.
  - cuando: Revísalo al cambiar el interruptor.
  - fallas: maluso: Se barre si se aprieta de más.
  - sintomas: El interruptor se mueve y la luz falla a ratos.
  - arrastra: Tornillo flojo → la luz de freno prende a ratos.
  - conecta: 17 · efectos: 0
- **19 · Cable del interruptor** · reutiliza · facil · CABLE SWICHE STOP · 1 pieza · mismo código que las refs. 17, 18: se venden juntas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El cable con su conector que sale del interruptor (17) de la luz de freno hacia la instalación de la moto.
  - sirve: Lleva la señal del interruptor para que la luz de freno prenda.
  - porque: Primero revisa el conector: limpio y bien encajado suele bastar; si el cable está roto, va con el interruptor (mismo código).
  - cuando: Prueba la luz de freno antes de rodar.
  - fallas: humedad: El agua sulfata el conector.; maluso: Se parte si queda templado al girar el manubrio.
  - sintomas: La luz de freno no prende con la manigueta; Conector flojo o sulfatado
  - arrastra: Cable roto o conector sulfatado → la luz de freno no avisa al de atrás.
  - conecta: 17, 18 · efectos: 0
- **20 · Manguera del freno** · cambia · taller · MANGUERA FRENO DELANTERO · 1 pieza · aprox.: porque, cuando
  - que: La manguera de caucho reforzado que lleva el líquido de la bomba al cáliper delantero.
  - sirve: Lleva la presión del líquido sin inflarse. Así la manigueta se siente firme.
  - porque: Si está agrietada, hinchada o con una gota en el casquillo, se cambia. Después hay que purgar el freno.
  - cuando: Cámbiala cada 30.000 km (manual de usuario TVS, aprox.). Revísala en cada servicio, girando el manubrio de lado a lado.
  - fallas: edad: El caucho se agrieta con el sol y los años.; golpe: Se pellizca en una caída o roza con el giro del manubrio.
  - sintomas: Tiene grietas, bombas o partes mojadas.; La manigueta se siente esponjosa.; Gotea en las puntas.
  - arrastra: Manguera inflada → la manigueta (15) se siente esponjosa y frenas menos.; Fuga en la punta → entra aire por la unión (tornillo (22) y arandelas (21)) → la manigueta se hunde.
  - conecta: 22, 21, 14 · efectos: 0
- **21 · Arandelas de la unión** · cambia · taller · ARANDELA · 4 piezas · aprox.: porque, cuando
  - que: Las arandelas que sellan los tornillos de unión (22): dos en cada tornillo, cuatro en total.
  - sirve: Se aplastan al apretar y sellan para que no salga el líquido.
  - porque: Siempre nuevas: una arandela usada ya no sella.
  - cuando: Nuevas cada vez que sueltes un tornillo de unión.
  - fallas: maluso: Ya aplastadas no vuelven a sellar si las reutilizas.
  - sintomas: Gotea la unión de la manguera.
  - arrastra: Arandela reutilizada → gotea la unión y entra aire.
  - conecta: 22, 20 · efectos: 0
- **22 · Tornillos de unión** · reutiliza · taller · TORNILLO · 2 piezas · aprox.: porque, cuando
  - que: El tornillo hueco que fija cada punta de la manguera (20): uno en la bomba y otro en el cáliper.
  - sirve: Deja pasar el líquido por adentro mientras aprieta la punta de la manguera.
  - porque: Si está sano y sin daño en la rosca, se vuelve a usar. Las arandelas (21) van nuevas siempre.
  - cuando: Al armar: arandelas nuevas y torque sin dato (manual de servicio).
  - fallas: maluso: Si se aprieta de más se parte o se barre la rosca.; humedad: Por el hueco pasa líquido viejo y se tapa con óxido.
  - sintomas: Gotea o hay líquido seco en la unión.
  - arrastra: Perno flojo → entra aire y la manigueta (15) se hunde.
  - conecta: 21, 20, 14 · efectos: 0
- **23 · Platina del diafragma** · cambia · facil · PLATINA BOMBA FRENO · 1 pieza · sin código propio en el catálogo · aprox.: porque, cuando
  - que: Una lámina delgada entre la tapa (9) y el diafragma (10).
  - sirve: Reparte el apriete de la tapa sobre el diafragma para que selle parejo.
  - porque: Es barata y no se endereza bien: si está doblada, cámbiala.
  - cuando: Mírala cada vez que abras el depósito.
  - fallas: maluso: Se dobla si la tapa se aprieta torcida.; humedad: Se oxida si el líquido viejo tiene agua.
  - sintomas: Está doblada o tiene óxido.
  - arrastra: Placa doblada → el diafragma (10) no sella y entra humedad.
  - conecta: 9, 10 · efectos: 0
- **24 · Tapones de los pasadores** · cambia · taller · TAPON TORNILLO CALIPER · 2 piezas · sin código propio en el catálogo · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos tapas pequeñas que cubren la cabeza de los pasadores de las pastillas (32).
  - sirve: No dejan entrar agua ni barro a los pasadores, para que salgan fácil en el próximo cambio.
  - porque: Si se pierde uno, ponlo nuevo: sin él, el pasador se oxida.
  - cuando: Revísalos en cada cambio de pastillas.
  - fallas: maluso: Se pierde al cambiar pastillas si no se guarda.; edad: El plástico se reseca y se suelta.
  - sintomas: Tapón perdido; Pasador oxidado y duro de sacar
  - arrastra: Tapón perdido → pasador oxidado → cuesta sacarlo y se puede partir.
  - conecta: 32 · efectos: 0
- **25 · Purgador** · cambia · taller · TORNILLO SANGRADO · 1 pieza · mismo código que las refs. 26: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Se usa en cada cambio de líquido: cada 21.000 km o 2 años, con DOT 3 o DOT 4 (manual de usuario TVS, aprox.).
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 27 · efectos: 0
- **26 · Tapa del purgador** · cambia · facil · TAPÓN TORNILLO SANGRADO · 1 pieza · mismo código que las refs. 25: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: Purgador oxidado o tapado.; Cuesta purgar el freno.
  - arrastra: (heredado)
  - conecta: 25 · efectos: 0
- **27 · Cáliper (cuerpo)** · repara · taller · CALIPER DELANTERO · 1 pieza · sin código propio en el catálogo · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, sintomas, fallas, porque
  - que: La «pinza» del freno: un cuerpo de aluminio con dos cilindros adentro. En la Apache 160 4V es flotante y de dos pistones, uno al lado del otro.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Límpialo y revísalo en cada cambio de pastillas. Al cambiar el líquido, cada 21.000 km o 2 años (manual de usuario TVS, aprox.), mira si hay fuga junto a los pistones; con fuga o freno pegado, se abre y lleva sellos nuevos.
  - fallas: (heredado); (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 39, 42, 25, 34, 32, 41, 28 · efectos: 0
- **28 · Guardapolvo del pasador largo** · cambia · taller · GUARDAPOLVO · 1 pieza · mismo código que las refs. 31, 32, 39, 40, 42, 43: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 41, 27 · efectos: 0
- **30 · Pasador deslizante largo** · reutiliza · taller · PIN · 1 pieza · mismo código que las refs. 33, 37, 38, 41: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un pasador de acero montado en el soporte (41) por donde se desliza el cáliper (27); lo cubre su guardapolvo (28).
  - sirve: Deja que el cáliper flote de lado para que las dos pastillas aprieten el disco por igual.
  - porque: Si solo está seco, se limpia y se engrasa con grasa de silicona para frenos; oxidado o con escalones va nuevo.
  - cuando: Límpialo y engrásalo en cada cambio de pastillas.
  - fallas: humedad: Sin grasa o con el guardapolvo roto se oxida.; desgaste: El roce del cáliper le hace escalones.
  - sintomas: (heredado); El freno queda pegado; Pasador seco u oxidado
  - arrastra: Pasador trabado → el cáliper no flota → una pastilla se gasta más y el freno se calienta.
  - conecta: 28, 41, 27 · efectos: 0
- **31 · Resorte de las pastillas** · cambia · taller · RESORTE PASTA FRENO · 1 pieza · mismo código que las refs. 28, 32, 39, 40, 42, 43: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: edad: Pierde tensión.; humedad: Se oxida.; (heredado)
  - sintomas: (heredado); Chillido.; (heredado)
  - arrastra: (heredado)
  - conecta: 34, 27 · efectos: 0
- **32 · Pasadores de las pastillas** · reutiliza · taller · PIN PASTA FRENO · 2 piezas · mismo código que las refs. 28, 31, 39, 40, 42, 43: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una varilla de acero que atraviesa el cáliper (27) y las orejas de la pastilla interna (34) y la externa (35); su cabeza la cubre un tapón (24).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 34, 27 · efectos: 0
- **33 · Tuerca deslizadora** · reutiliza · taller · TUERCA DESLIZADORA · 1 pieza · mismo código que las refs. 30, 37, 38, 41: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una pieza pequeña del soporte (41) por donde se desliza el cáliper (el catálogo la llama «tuerca deslizadora»).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: El cáliper traquetea.; (heredado)
  - arrastra: Tuerca deslizadora trabada → el cáliper no flota y frena una sola pastilla (34).
  - conecta: 28, 41, 27 · efectos: 0
- **34 · Pastilla interna** · cambia · taller · PASTA DE FRENO INTERNO · 1 pieza · mismo código que las refs. 35: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, fallas, porque
  - que: La pastilla del lado de los pistones (39): una placa de acero con un bloque de material de fricción pegado.
  - sirve: (heredado)
  - porque: Se cambia el juego completo, siempre, cuando una llega al indicador de desgaste.
  - cuando: Revísalas en cada servicio, cada 6.000 km o 6 meses (manual de usuario TVS, aprox.). Cámbialas cuando una llegue al indicador de desgaste, siempre el juego completo.
  - fallas: (heredado); (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 39, 32, 31 · efectos: 0
- **35 · Pastilla externa** · cambia · taller · PASTA DE FRENO EXTERNO · 1 pieza · mismo código que las refs. 34: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, fallas, porque
  - que: La pastilla del lado de afuera, la que el cáliper (27) jala al flotar: placa de acero con material de fricción.
  - sirve: (heredado)
  - porque: Se cambia el juego completo, siempre, cuando una llega al indicador de desgaste.
  - cuando: Revísalas en cada servicio, cada 6.000 km o 6 meses (manual de usuario TVS, aprox.). Cámbialas cuando una llegue al indicador de desgaste, siempre el juego completo.
  - fallas: (heredado); (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 27, 32, 31 · efectos: 0
- **36 · Tornillos del soporte** · cambia · taller · TORNILLO CAMP M8X27 · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: Golpe o clic al frenar.; (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 41 · efectos: 0
- **37 · Resorte del pasador corto** · cambia · taller · RESORTE · 1 pieza · mismo código que las refs. 30, 33, 38, 41: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un resorte pequeño que va con el pasador corto (38), según el catálogo.
  - sirve: Ayuda a que el cáliper no traquetee sobre su pasador.
  - porque: Viene con el soporte y los pasadores (mismo código); si se pierde, va nuevo.
  - cuando: (heredado)
  - fallas: edad: Con los años pierde fuerza.; humedad: El óxido lo debilita.
  - sintomas: Traqueteo del cáliper al pasar huecos
  - arrastra: Resorte vencido o perdido → el cáliper traquetea.
  - conecta: 38 · efectos: 0
- **38 · Pasador deslizante corto** · reutiliza · taller · PIN · 1 pieza · mismo código que las refs. 30, 33, 37, 41: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El otro pasador del soporte (41) donde se desliza el cáliper (27); lo cubre su guardapolvo (40).
  - sirve: Con el pasador largo (30), guía el cáliper para que flote sin trabarse.
  - porque: Seco se limpia y se engrasa con grasa de silicona para frenos; oxidado o con escalones va nuevo.
  - cuando: Límpialo y engrásalo en cada cambio de pastillas.
  - fallas: humedad: Sin grasa o con la goma rota se oxida.; desgaste: El roce le hace escalones.
  - sintomas: (heredado); Pasador seco u oxidado
  - arrastra: Pasador trabado → el cáliper no flota → pastillas disparejas.
  - conecta: 40, 37, 41 · efectos: 0
- **39 · Pistones del cáliper** · cambia · taller · PISTÓN · 2 piezas · mismo código que las refs. 28, 31, 32, 40, 42, 43: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un cilindro metálico, hueco por delante, que vive dentro del cáliper (27). Este cáliper lleva dos, uno al lado del otro.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Revísalos cada vez que abras el cáliper o cambies el líquido (cada 21.000 km o 2 años, manual de usuario TVS, aprox.). Antes de meterlos para poner pastillas nuevas, límpiales la parte que queda afuera.
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 27, 42, 34 · efectos: 0
- **40 · Guardapolvo del pasador corto** · cambia · taller · PIN PISTÓN · 1 pieza · mismo código que las refs. 28, 31, 32, 39, 42, 43: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · por la forma en el plano es la goma del pasador · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una goma que cubre el pasador corto (38) del soporte (el catálogo la llama «pin pistón»).
  - sirve: Guarda la grasa del pasador y no deja entrar agua ni polvo.
  - porque: Viene con los sellos del cáliper (mismo código); rota deja oxidar el pasador.
  - cuando: (heredado)
  - fallas: edad: La goma se endurece y se raja.; calor: El calor del freno la reseca.
  - sintomas: Goma rota, dura o corrida
  - arrastra: Goma rota → el pasador se oxida → el cáliper deja de flotar.
  - conecta: 38, 27 · efectos: 0
- **41 · Soporte del cáliper** · repara · taller · PLATINA CALIPER · 1 pieza · mismo código que las refs. 30, 33, 37, 38: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: El cáliper no se desliza.; (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 27, 36, 28 · efectos: 0
- **42 · Sellos de los pistones** · cambia · taller · SELLO CALIPER · 2 piezas · mismo código que las refs. 28, 31, 32, 39, 40, 43: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos anillos de caucho, uno por pistón (39), en la ranura de cada cilindro del cáliper; por fuera van los guardapolvos (43).
  - sirve: El sello no deja salir el líquido y, al soltar el freno, jala el pistón (39) de vuelta: se tuerce un poquito al frenar y regresa. Los guardapolvos (43) de afuera cuidan que no entre mugre.
  - porque: (heredado)
  - cuando: Van nuevos cada vez que abras el cáliper. Se cambian si hay fuga junto a los pistones o el freno no suelta; mira eso al cambiar el líquido, cada 21.000 km o 2 años (manual de usuario TVS, aprox.).
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 39, 27 · efectos: 0
- **43 · Guardapolvos de los pistones** · cambia · taller · RETENEDOR · 2 piezas · mismo código que las refs. 28, 31, 32, 39, 40, 42: se venden juntas · también en el kit ref. 29 (cáliper completo, N9111930) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos anillos de caucho en la boca de los cilindros del cáliper, por fuera de los sellos (42).
  - sirve: No dejan entrar agua ni polvo a los pistones (39), que se pican si se ensucian.
  - porque: Van siempre nuevos con los sellos (mismo código) cuando se abre el cáliper.
  - cuando: Cuando abras el cáliper por fuga o freno pegado; mira si hay humedad junto a los pistones al cambiar el líquido.
  - fallas: edad: El caucho se endurece y se raja con el calor del freno.; humedad: El agua que pasa oxida el borde del pistón.
  - sintomas: Caucho roto o reseco; Óxido en el borde de los pistones
  - arrastra: Guardapolvo roto → pistón picado → rompe el sello → fuga y freno que no suelta.
  - conecta: 42, 39 · efectos: 0
- **liquido · Líquido de frenos DOT 3 o DOT 4** · — falta decisión ·  · Se compra aparte (no tiene número en la lámina) · aprox.: sirve
  - que: El líquido que llena la bomba, la manguera y el cáliper.
  - sirve: No se deja comprimir, así que lleva la fuerza de la manigueta hasta las pastillas. Chupa humedad del aire: por eso se cambia cada 2 años aunque se vea bien.
  - porque: — falta
  - cuando: — falta
  - fallas: — falta
  - sintomas: — falta
  - arrastra: — falta
- fichas con los textos principales heredados: 26, 28, 31, 36, 41

## Cómo funciona
1. (heredado)
2. (heredado)
3. (heredado)
4. (heredado)
5. (heredado)
6. (heredado)
7. (heredado)

## Si falla
- **Pasador del soporte seco**: Guardapolvo del pasador largo: El guardapolvo roto deja entrar agua y polvo. → Pasador deslizante largo: El pasador largo se oxida y el cáliper deja de flotar. → Pastilla interna: Frena una sola pastilla: se gasta dispareja y la moto frena menos.
- **Orificio de compensación tapado**: Bomba del freno: El orificio de compensación se tapa con mugre u óxido. → Pistón de la bomba: Al soltar, el líquido no puede regresar al depósito. → Manguera del freno: Con el calor el líquido de la manguera se dilata y no tiene a dónde ir. → Líquido de frenos DOT 3 o DOT 4: La presión sigue llegando al cáliper: el freno queda pegado y se calienta.
- **Arandelas reusadas**: Arandelas de la unión: Se ponen las arandelas viejas, ya aplastadas. → Tornillos de unión: El tornillo queda bien apretado pero gotea. → Líquido de frenos DOT 3 o DOT 4: Al soltar la manigueta entra aire por ahí. → Manigueta del freno: La manigueta se siente esponjosa y hay que volver a purgar.

## Cuándo
- Líquido de frenos: cambiar: Cada 21.000 km o 2 años, lo que llegue primero: el líquido absorbe agua. Usa DOT 3 o DOT 4 de envase sellado, sin mezclarlos. Si no tienes experiencia purgando, hazlo en el taller. · Manual de usuario TVS Apache RTR 160 4V TFT (India, en inglés), cuadro de mantenimiento (pp. 91-94 del PDF); líquido «TVS Girling DOT 3 / DOT 3 o DOT 4» (p. 95 del PDF). Aproximado
- Pastillas: revisar: Cada 6.000 km o 6 meses. Cambia el juego cuando el indicador de desgaste pase el límite. · Manual de usuario TVS Apache RTR 160 4V TFT (India, en inglés), cuadro de mantenimiento (pp. 92-93 del PDF) y «Replace the brake pads as a set» (p. 107 del PDF). Aproximado
- Nivel del líquido: revisar: Antes de rodar, por la mirilla de la bomba, con el manubrio recto. Si bajó, revisa las pastillas antes de rellenar. · Manual de usuario TVS Apache RTR 160 4V TFT (India, en inglés), «Brakes»: revisar el nivel por la mirilla de la bomba (p. 105 del PDF). Aproximado

## Fuentes y certezas
- Seguro: Números, nombres y cantidades: Catálogo de partes TVS Apache RTR 160 4V (Colombia, 2026), fig. 39 «Caliper delantero», pp. 54-55 del catálogo (pp. 70-71 del PDF).
- Seguro: Bomba con kit de reparación (refs. 1-6, 10 y 11 con el mismo código), una manguera con dos tornillos de unión y cuatro arandelas, y cáliper flotante de dos pistones con dos pasadores deslizantes y dos pasadores de pastillas con tapones (catálogo, fig. 39).
- Seguro: Líquido «TVS Girling DOT 3 / DOT 3 o DOT 4» (manual de usuario, p. 95 del PDF).
- Aprox.: Dibujo propio de TallerYa, adaptado de la bomba y el cáliper de otras láminas del esquema: bomba vista desde adelante, cáliper de lado, proporciones aproximadas.
- Aprox.: Las piezas 2 a 6 de la bomba y los pasadores 30 y 38 se ubican según el plano chico del catálogo: su función exacta es aproximada.
- Aprox.: El disco y la barra son contexto (van en otras figuras del catálogo).
- Aprox.: Torques: no hay manual de servicio TVS a la mano («sin dato»).
- Aprox.: Intervalos: del manual de usuario de la versión TFT con antibloqueo (India); en el catálogo de Colombia esta figura no trae esa unidad.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `owners-manual-apache-rtr160-4v.pdf` (manual de propietario, sin torques de chasis ni motor; 138 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 82 (impresa -, 2 piezas), 84 (impresa -, 2 piezas), 118 (impresa -, 2 piezas), 133 (impresa 90-17, 1 piezas), 134 (impresa -, 1 piezas), 135 (impresa -, 1 piezas)
  claves buscadas: abrazadera, aislante, apache, arandela, arandelas, bomba, cable, cáliper, depósito, diafragma, freno, guardapolvo, guardapolvos, interruptor, líquido, manguera, manigueta, pasador, pasadores, pastilla, pistones, pistón, platina, purgador, resorte, seguro, sellos, soporte, tapones, tornillo, tornillos, tuerca · para más: `buscar_manual.py tvs-apache160-4v "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques del soporte, tornillos de unión, abrazadera y purgador: sin manual de servicio TVS (sin dato).
- Función exacta de las refs. 2-6 (kit de la bomba) y 37: el plano del catálogo es chico; nombres según el catálogo.
- Versión con antibloqueo: la manguera va partida con su unidad hidráulica (otra figura); esta lámina sigue el catálogo de Colombia.
