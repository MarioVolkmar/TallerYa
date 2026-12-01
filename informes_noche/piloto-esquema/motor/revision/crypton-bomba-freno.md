<!-- json 0e3796bf16e8 -->
# Revisión rápida · crypton-bomba-freno

Bomba del freno delantero · Yamaha Crypton FI 115 · catálogo crypton-bf24 fig. 28 · página `motor/crypton-bomba-freno.html` · hermana `nmax-fig26` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 0 avisos.
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Manguera del freno ×1 · 2 Pernos de unión ×2 · 3 Arandelas de cobre ×4 · 4 CILINDRO MAESTRO COMPLETO ×1 · 5 Bomba del freno ×1 · 6 Kit de reparación de la bomba ×1 · 7 Diafragma del depósito ×1 · 8 Tapa del depósito ×1 · 9 Tornillos de la tapa ×2 · 10 Soporte del diafragma ×1 · 11 Abrazadera de la bomba ×1 · 12 Manigueta del freno ×1 · 13 Perno de la manigueta ×1 · 14 Tuerca de la manigueta ×1 · 15 Interruptor de la luz de freno ×1 · 16 Tornillos de la abrazadera ×2 · 17 Tornillo del interruptor ×1

## Grupos (nombre (id); tornillería aparte)
- **Bomba** [bomba]: Bomba del freno (5), Kit de reparación de la bomba (6), Tapa del depósito (8), Soporte del diafragma (10), Diafragma del depósito (7), Abrazadera de la bomba (11) · Tornillos de la tapa (9) · Tornillos de la abrazadera (16)
- **Manigueta e interruptor** [manigueta]: Manigueta del freno (12), Interruptor de la luz de freno (15) · Eje y tuerca de la manigueta (13, 14) · Tornillo del interruptor (17)
- **Manguera al cáliper** [manguera]: Manguera del freno (1) · Unión en la bomba (2a, 3a) · Unión en el cáliper (2b, 3b)

## Desarme
1. Tapa del depósito. Quitas carenado del manubrio, faro e instrumentos (otra lámina) y dejas el manubrio recto; trapo sobre la pintura: el líquido la mancha. Salen dos tornillos, tapa, soporte y diafragma; sacas el líquido con jeringa o purgando.
2. Unión de la manguera. Con el depósito vacío y un trapo debajo, sueltas el perno hueco: salen el perno y sus dos arandelas de cobre. Tapa la punta de la manguera con una bolsa. Al armar: arandelas nuevas y 26 N·m.
3. Manigueta. Primero la tuerca de abajo, después el perno, y la manigueta sale hacia adelante. Al armar: grasa en el perno y tuerca autoblocante nueva a 7 N·m.
4. Interruptor de la luz de freno. Desconectas el cable, sueltas su tornillo y sale. Al armar, prueba que la luz prenda apenas aprietas la manigueta.
5. Abrazadera y bomba. Sueltas los dos tornillos allen de la abrazadera y la bomba sale del manubrio. Al montarla: la marca «UP» de la abrazadera hacia arriba, 11 N·m y primero el tornillo de arriba.
6. Kit de adentro. En el banco: quitas el guardapolvo y el seguro, y salen pistón, copas y resorte. El kit va completo y nuevo, lubricado con líquido de frenos DOT 4 nuevo. Al terminar, con la bomba montada: llenar y purgar.
7. Manguera al cáliper. Sueltas la unión en el cáliper (lámina del freno delantero, fig. 25) y la manguera sale. Tapa las puntas para que no entre mugre. Al armar: arandelas nuevas, 26 N·m y purgar.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Manguera del freno** · cambia · taller · MANGUERA DE FRENO 1 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La manguera de caucho reforzado que lleva el líquido de la bomba al cáliper delantero.
  - sirve: (heredado)
  - porque: Si está agrietada, hinchada o con una gota en el casquillo, se cambia. Después hay que purgar el freno.
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); Gotea en las puntas.
  - arrastra: (heredado); (heredado)
  - conecta: 2, 3, 5 · efectos: 0
- **2 · Pernos de unión** · reutiliza · taller · PERNO DE UNION · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El perno hueco que fija cada punta de la manguera (1): uno en la bomba y otro en el cáliper.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Al armar: arandelas de cobre nuevas y 26 N·m.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 3, 1, 5 · efectos: 0
- **3 · Arandelas de cobre** · cambia · taller · ARANDELA PLANA · 4 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Las arandelas de cobre que sellan los pernos de unión (2): dos en cada perno, cuatro en total.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Nuevas cada vez que sueltes un perno de unión.
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 2, 1 · efectos: 0
- **5 · Bomba del freno** · repara · taller · CILINDRO MAESTRO COMPLETO · 1 pieza · también en el kit ref. 4 (bomba completa con manigueta, abrazadera e interruptor, 1FD-F583T-00) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El cilindro de aluminio con depósito que va en el manubrio, al lado derecho.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Revísala cada vez que cambies el líquido (liquido), cada 2 años: que no gotee, que el líquido se vea claro y que la manigueta quede firme.
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); El líquido del depósito está oscuro.
  - arrastra: (heredado); (heredado)
  - conecta: 6, 12, 11, 1, liquido · efectos: 0
- **6 · Kit de reparación de la bomba** · cambia · taller · JUEGO DE CILINDRO MAESTRO · 1 pieza · también en el kit ref. 4 (bomba completa con manigueta, abrazadera e interruptor, 1FD-F583T-00) · aprox.: sintomas, fallas, porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 5, 12 · efectos: 0
- **7 · Diafragma del depósito** · cambia · facil · EMPAQUE,DIAFRAGMA · 1 pieza · también en el kit ref. 4 (bomba completa con manigueta, abrazadera e interruptor, 1FD-F583T-00) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 8, 10, liquido · efectos: 0
- **8 · Tapa del depósito** · cambia · facil · TAPA DE TANQUE DE RESERVA · 1 pieza · también en el kit ref. 4 (bomba completa con manigueta, abrazadera e interruptor, 1FD-F583T-00) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tapa de arriba del depósito de la bomba. Trae marcado el tipo de líquido.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: golpe: Se raja en una caída.; (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 9, 10, 7 · efectos: 0
- **9 · Tornillos de la tapa** · cambia · facil · TORNILLO · 2 piezas · también en el kit ref. 4 (bomba completa con manigueta, abrazadera e interruptor, 1FD-F583T-00) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Revísalos cada vez que abras el depósito. Al armar: 2 N·m, suaves.
  - fallas: (heredado); humedad: Se pegan por el óxido.
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 8 · efectos: 0
- **10 · Soporte del diafragma** · cambia · facil · BUJE DE DIAFRAGMA · 1 pieza · también en el kit ref. 4 (bomba completa con manigueta, abrazadera e interruptor, 1FD-F583T-00) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 8, 7 · efectos: 0
- **11 · Abrazadera de la bomba** · cambia · taller · SOPORTE DE CILINDRO MAESTRO · 1 pieza · también en el kit ref. 4 (bomba completa con manigueta, abrazadera e interruptor, 1FD-F583T-00) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: Fija la bomba al manubrio. Al montarla, la marca «UP» va hacia arriba y sus tornillos (16) a 11 N·m.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); golpe: Se dobla en una caída.
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 16, 5 · efectos: 0
- **12 · Manigueta del freno** · cambia · facil · PALANCA 2 · 1 pieza · también en el kit ref. 4 (bomba completa con manigueta, abrazadera e interruptor, 1FD-F583T-00) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La palanca de aluminio delante del puño derecho.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 13, 14, 6, 15 · efectos: 0
- **13 · Perno de la manigueta** · cambia · facil · PERNO · 1 pieza · también en el kit ref. 4 (bomba completa con manigueta, abrazadera e interruptor, 1FD-F583T-00) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); Chirría al frenar.
  - arrastra: (heredado)
  - conecta: 12, 14 · efectos: 0
- **14 · Tuerca de la manigueta** · cambia · facil · TUERCA AUTOBLOCANTE · 1 pieza · también en el kit ref. 4 (bomba completa con manigueta, abrazadera e interruptor, 1FD-F583T-00) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Cámbiala cada vez que desarmes la manigueta. Al armar: 7 N·m.
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 13 · efectos: 0
- **15 · Interruptor de la luz de freno** · cambia · facil · INTERRUP. DE PARADA DELANTERO · 1 pieza · también en el kit ref. 4 (bomba completa con manigueta, abrazadera e interruptor, 1FD-F583T-00) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 12, 17 · efectos: 0
- **16 · Tornillos de la abrazadera** · cambia · taller · TORNILLO ALLEN · 2 piezas · también en el kit ref. 4 (bomba completa con manigueta, abrazadera e interruptor, 1FD-F583T-00) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Al armar: la marca «UP» de la abrazadera hacia arriba y 11 N·m; primero el de arriba y luego el de abajo.
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 11 · efectos: 0
- **17 · Tornillo del interruptor** · cambia · facil · TORNILLO CON RONDONA · 1 pieza · también en el kit ref. 4 (bomba completa con manigueta, abrazadera e interruptor, 1FD-F583T-00) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Si está barrido, cámbialo.
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 15 · efectos: 0
- **liquido · Líquido de frenos DOT 4** · — falta decisión ·  · Se compra aparte (no tiene número en la lámina) · aprox.: que, sirve
  - que: El líquido que llena la bomba, la manguera y el cáliper.
  - sirve: (heredado)
  - porque: — falta
  - cuando: — falta
  - fallas: — falta
  - sintomas: — falta
  - arrastra: — falta
- fichas con los textos principales heredados: 6, 7, 10, 13, 15

## Cómo funciona
1. (heredado)
2. (heredado)
3. (heredado)
4. 4 · El cáliper aprieta. La presión llega al cáliper por la manguera. Su pistón es mucho más grande que el de la bomba, así que tu fuerza se multiplica varias veces (aprox.) y las pastillas pellizcan el disco.
5. (heredado)
6. (heredado)
7. (heredado)

## Si falla
- **Líquido viejo**: Líquido de frenos DOT 4: El DOT 4 pasa de 2 años y ya chupó agua. → Kit de reparación de la bomba: El agua hincha las copas y oxida el cilindro. → Bomba del freno: El óxido raya el cilindro y las copas se cortan al pasar. → Manigueta del freno: Las copas ya no sellan: la manigueta se hunde y el freno pierde fuerza.
- **Orificio de compensación tapado**: Bomba del freno: El orificio de compensación se tapa con mugre u óxido. → Kit de reparación de la bomba: Al soltar, el líquido no puede regresar al depósito. → Manguera del freno: Con el calor el líquido de la manguera se dilata y no tiene a dónde ir. → Líquido de frenos DOT 4: La presión sigue llegando al cáliper: el freno queda pegado y se calienta.
- **Abrazadera floja**: Tornillos de la abrazadera: Los tornillos de la abrazadera quedan sin su torque después de mover el manubrio. → Abrazadera de la bomba: La bomba gira en el manubrio cuando frenas fuerte. → Manigueta del freno: La manigueta queda corrida o choca con el puño: frenas tarde.

## Cuándo
- Líquido de frenos DOT 4: cambiar: Cada 2 años, ruede lo que ruede · Manual del propietario Crypton FI, cuadro de mantenimiento (p. 41). Seguro
- Kit de reparación de la bomba: cambiar: Cada 2 años, junto con el líquido, o antes si la manigueta se hunde · Manual del propietario Crypton FI, p. 7-21 (juntas de estanqueidad, cada dos años). Seguro
- Manguera del freno: cambiar: Cada 4 años · Manual del propietario Crypton FI, cuadro de mantenimiento (p. 41). Seguro
- Nivel del líquido en el depósito: mirar: Antes de cada salida, con el manubrio recto · Manual del propietario Crypton FI, p. 57 (marca de nivel mínimo). Seguro

## Fuentes y certezas
- Seguro: Catálogo de partes Yamaha Crypton FI 115 (BF24, Colombia 2019), fig. 28 «Cilindro maestro delantero»: números, nombres, cantidades y códigos.
- Seguro: Torques 26, 11, 7 (tuerca de la manigueta) y 2 N·m (tornillos de la tapa), marca «UP», orden del desarme, DOT 4: manual de taller Crypton FI 115, «Bomba de freno delantero» (PDF p. 112-117, impresas 6-33 a 6-38).
- Seguro: Líquido cada 2 años, kit cada 2 años, manguera cada 4 años y nivel antes de salir: manual del propietario Crypton FI (cuadro de mantenimiento, p. 41, y p. 43 y 57).
- Aprox.: Forma de las piezas: dibujos propios de TallerYa, no a escala (parten de otra bomba Yamaha del mismo tipo).
- Aprox.: Funcionamiento y fallas: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-propietario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 97 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 9 (impresa 1-1, 5 piezas), 33 (impresa 5-2, 9 piezas), 42 (impresa 7-5, 6 piezas), 56 (impresa 7-19, 4 piezas), 70 (impresa 7-33, 4 piezas), 82 (impresa 8-3, 4 piezas)
- `manual-taller-crypton-fi-115.pdf` (manual de servicio; 199 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 110 (impresa 6-31, 7 piezas), 114 (impresa 6-35, 7 piezas), 115 (impresa 6-36, 6 piezas), 116 (impresa 6-37, 9 piezas), 117 (impresa 6-38, 7 piezas), 121 (impresa 6-42, 6 piezas)
- `manual-usuario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 101 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 11 (impresa 3-6, 5 piezas), 31 (impresa 4-3, 9 piezas), 41 (impresa 6-3, 6 piezas), 69 (impresa 6-31, 5 piezas), 70 (impresa 6-32, 4 piezas), 71 (impresa 6-33, 4 piezas)
  claves buscadas: abrazadera, arandelas, bomba, crypton, depósito, diafragma, freno, interruptor, líquido, manguera, manigueta, perno, pernos, reparación, soporte, tornillo, tornillos, tuerca · para más: `buscar_manual.py crypton-bf24 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Las cubiertas del manubrio (se quitan primero) van en otra lámina.
