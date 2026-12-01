<!-- json 29026784bf5a -->
# Revisión rápida · xtz150-bomba-freno

Bomba del freno delantero · XTZ 150 · catálogo xtz150-bbl1 fig. 29 · página `motor/xtz150-bomba-freno.html` · hermana `crypton-bomba-freno` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 2 avisos.
  - aviso: armado transparente: 2·2 y 23·23 muy juntos (3.9 px de radio); solo se ven al tocar la pieza
  - aviso: regresión: «nuev» aparecía 22 vez(es) antes de la corrección y ahora 21; revisa que no se perdiera un aviso o un paso
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 4.3 · 10: 5.0 · 11: 4.7 · 12: 4.8  → promedio 4.8

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 CILINDRO MAESTRO COMPLETO ×1 · 2 Bomba del freno ×1 · 3 Kit de reparación de la bomba ×1 · 4 Separador del depósito ×1 · 5 Seguro del separador ×1 · 6 Tapa del depósito ×1 · 7 Placa del diafragma ×1 · 8 Diafragma del depósito ×1 · 9 Tornillos de la tapa ×2 · 10 Manigueta del freno ×1 · 11 Perno de la manigueta ×1 · 12 Tuerca de la manigueta ×1 · 13 Abrazadera de la bomba ×1 · 14 Tornillos de la abrazadera ×2 · 15 Interruptor de la luz de freno ×1 · 16 Tornillo del interruptor ×1 · 17 Manguera del freno ×1 · 18 Pernos de unión ×2 · 19 Arandelas de cobre ×4 · 20 Soporte de abajo de la manguera ×1 · 21 Soporte de arriba de la manguera ×1 · 22 Tornillo del soporte de abajo ×1 · 23 Perno del soporte de arriba ×1

## Grupos (nombre (id); tornillería aparte)
- **Bomba** [bomba]: Bomba del freno (2), Kit de reparación de la bomba (3), Separador del depósito (4), Seguro del separador (5), Tapa del depósito (6), Placa del diafragma (7), Diafragma del depósito (8), Abrazadera de la bomba (13) · Tornillos de la tapa (9) · Tornillos de la abrazadera (14)
- **Manigueta e interruptor** [manigueta]: Manigueta del freno (10), Interruptor de la luz de freno (15) · Eje y tuerca de la manigueta (11, 12) · Tornillo del interruptor (16)
- **Manguera al cáliper** [manguera]: Manguera del freno (17), Soporte de arriba de la manguera (21), Soporte de abajo de la manguera (20) · Unión en la bomba (18a, 19a) · Unión en el cáliper (18b, 19b) · Perno y tornillo de los soportes (23, 22)

## Desarme
1. Manigueta. Primero la tuerca de abajo, después el perno, y la manigueta sale hacia adelante. Al armar: grasa en el perno, tuerca autoblocante nueva y torque del manual de servicio.
2. (heredado)
3. Tapa del depósito. Dejas el manubrio recto, con el depósito nivelado; trapo sobre la pintura: el líquido la mancha. Salen dos tornillos, tapa, placa y diafragma; sacas el líquido del depósito con jeringa.
4. Unión de la manguera. Con el depósito vacío y un trapo debajo, sueltas el perno hueco: salen el perno y sus dos arandelas de cobre. Tapa la punta de la manguera con una bolsa. Al armar: arandelas nuevas y torque del manual de servicio.
5. Abrazadera y bomba. Sueltas los dos tornillos de la abrazadera y la bomba sale del manubrio. Al montarla: la abrazadera como estaba, primero el tornillo de arriba y torque del manual de servicio.
6. Kit de adentro. En el banco: quitas el guardapolvo y, empujando el pistón, el seguro con alicate de seguros; salen pistón, copas y resorte. Kit completo y nuevo, untado con líquido nuevo. Al terminar, con la bomba montada: llenar y purgar.
7. Separador del depósito. En el banco y con el depósito limpio: sacas el seguro con pinzas de punta y sale el separador del fondo. Míralo solo si hay mugre o un trozo de copa en el depósito.
8. Soportes de la manguera. Sueltas el perno del soporte de arriba y el tornillo del de abajo, y abres los dos soportes. Así la manguera queda libre para salir sin doblarla.
9. Manguera al cáliper. Sueltas la unión en el cáliper (lámina del freno delantero, fig. 26) y la manguera sale. Tapa las puntas para que no entre mugre. Al armar: arandelas nuevas, torque del manual de servicio y purgar.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **2 · Bomba del freno** · repara · taller · CILINDRO MAESTRO SUB COMPLET 2 · 1 pieza · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 3, 10, 13, 17, liquido · efectos: 0
- **3 · Kit de reparación de la bomba** · cambia · taller · JUEGO DE CILINDRO MAESTRO · 1 pieza · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00) · aprox.: porque, cuando
  - que: Las piezas de adentro de la bomba (2): pistón, copas de caucho, resorte, seguro y guardapolvo.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: No tiene cambio fijo: al cambiar el líquido (liquido) cada 2 años, mira si sale sucio o con trozos de caucho. Cámbialo si la manigueta se hunde o la bomba gotea.
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 2, 10 · efectos: 0
- **4 · Separador del depósito** · cambia · taller · SEPARADOR · 1 pieza · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una pieza pequeña que va en el fondo del depósito de la bomba (2), sobre el paso hacia el cilindro. La retiene su seguro (5).
  - sirve: Separa el depósito del cilindro: calma el líquido que regresa cuando sueltas la manigueta para que no salpique ni arrastre burbujas.
  - porque: No se repara: si está roto o falta, va nuevo; si solo está sucio, se lava con líquido de frenos nuevo.
  - cuando: Míralo cuando abras la bomba para cambiar el kit de adentro (3).
  - fallas: desgaste: Se tapa con mugre o con restos de líquido viejo.; maluso: Se pierde o se daña al limpiar el depósito con herramientas.
  - sintomas: Con el depósito abierto, el líquido salta al bombear la manigueta.; Hay trozos sueltos en el fondo del depósito.
  - arrastra: Separador tapado → el líquido no vuelve bien al depósito → el freno puede quedar pegado.
  - conecta: 2, 5 · efectos: 0
- **5 · Seguro del separador** · cambia · taller · PRECILLA REDONDA · 1 pieza · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de resorte que retiene el separador (4) en el fondo del depósito.
  - sirve: No deja que el separador se suelte con el movimiento del líquido.
  - porque: Si quedó flojo o abierto, va nuevo: es barato.
  - cuando: Míralo cuando saques el separador (4).
  - fallas: maluso: Se deforma o se pierde al sacarlo sin pinzas.
  - sintomas: El separador está suelto en el depósito.
  - arrastra: Seguro flojo → el separador se suelta dentro del depósito.
  - conecta: 4, 2 · efectos: 0
- **6 · Tapa del depósito** · cambia · facil · TAPA DE TANQUE DE RESERVA · 1 pieza · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: golpe: Se raja en una caída.; (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 9, 7, 8 · efectos: 0
- **7 · Placa del diafragma** · cambia · facil · PLACA, DIAFRAGMA · 1 pieza · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00) · aprox.: porque, cuando
  - que: Una placa delgada entre la tapa (6) y el diafragma (8).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 6, 8 · efectos: 0
- **8 · Diafragma del depósito** · cambia · facil · EMPAQUE,DIAFRAGMA · 1 pieza · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 6, 7, liquido · efectos: 0
- **9 · Tornillos de la tapa** · reutiliza · facil · TORNILLO DE CABEZA PLANA · 2 piezas · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Revísalos cada vez que abras el depósito. Al armar: suaves, con el torque del manual de servicio; la rosca es pequeña.
  - fallas: (heredado); humedad: Se pegan por el óxido.
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 6 · efectos: 0
- **10 · Manigueta del freno** · cambia · facil · PALANCA 2 · 1 pieza · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 11, 12, 3, 15 · efectos: 0
- **11 · Perno de la manigueta** · reutiliza · facil · PERNO · 1 pieza · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); Chirría al frenar.
  - arrastra: (heredado)
  - conecta: 10, 12 · efectos: 0
- **12 · Tuerca de la manigueta** · cambia · facil · TUERCA AUTOBLOCANTE · 1 pieza · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Cámbiala cada vez que desarmes la manigueta: el anillo de nailon pierde agarre. Torque: manual de servicio.
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 11 · efectos: 0
- **13 · Abrazadera de la bomba** · cambia · taller · SOPORTE DE CILINDRO MAESTRO · 1 pieza · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00) · aprox.: sirve, porque, cuando
  - que: (heredado)
  - sirve: Fija la bomba al manubrio con sus dos tornillos (14). Si trae una marca de posición, va como estaba.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); golpe: Se dobla en una caída.
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 14, 2 · efectos: 0
- **14 · Tornillos de la abrazadera** · reutiliza · taller · TORNILLO · 2 piezas · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Al armar: primero el de arriba y luego el de abajo, con el torque del manual de servicio; la abrazadera como estaba.
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 13 · efectos: 0
- **15 · Interruptor de la luz de freno** · cambia · facil · INTERRUP. DE PARADA DELANTERO · 1 pieza · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 10, 16 · efectos: 0
- **16 · Tornillo del interruptor** · reutiliza · facil · TORNILLO CON RONDONA · 1 pieza · también en el kit ref. 1 (bomba completa con manigueta, abrazadera e interruptor, B0L-F583T-00) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Si está barrido, cámbialo.
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 15 · efectos: 0
- **17 · Manguera del freno** · cambia · taller · MANGUERA DE FRENO 1 · 1 pieza · aprox.: porque, cuando
  - que: La manguera de caucho reforzado que lleva el líquido de la bomba al cáliper delantero, a la izquierda. La guían dos soportes: el de arriba (21) y el de abajo (20).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); Gotea en las puntas.
  - arrastra: (heredado); Fuga en la punta → baja el nivel y entra aire → la manigueta (10) queda blanda.
  - conecta: 18, 19, 2 · efectos: 0
- **18 · Pernos de unión** · reutiliza · taller · PERNO DE UNION · 2 piezas · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Al armar: arandelas de cobre nuevas y el torque del manual de servicio.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 19, 17, 2 · efectos: 0
- **19 · Arandelas de cobre** · cambia · taller · ARANDELA PLANA · 4 piezas · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 18, 17 · efectos: 0
- **20 · Soporte de abajo de la manguera** · cambia · facil · SOPORTE DE MANGUERA FRENO · 1 pieza · aprox.: porque, cuando
  - que: La grapa que sujeta la manguera (17) en el tramo de abajo, antes del cáliper. Va con su tornillo (22).
  - sirve: Mantiene la manguera lejos de la llanta y del guardabarros cuando la suspensión trabaja.
  - porque: Si está rota o floja, va nueva.
  - cuando: Revísalo en cada servicio, hundiendo la suspensión delantera.
  - fallas: desgaste: Se cuartea o se afloja con la vibración.; maluso: Se rompe si se tira de la manguera sin abrirla.
  - sintomas: La manguera toca la llanta o el guardabarros al hundir la suspensión.
  - arrastra: Soporte suelto → la manguera toca la llanta → se corta.
  - conecta: 17, 22 · efectos: 0
- **21 · Soporte de arriba de la manguera** · cambia · facil · SOPORTE DE MANGUERA FRENO 1 · 1 pieza · aprox.: porque, cuando
  - que: La grapa que sujeta la manguera (17) arriba, cerca de la dirección. Va con su perno (23).
  - sirve: Guía la manguera para que no roce ni se doble al girar el manubrio.
  - porque: Si está rota o floja, va nueva: una manguera que roza termina rota.
  - cuando: Revísalo en cada servicio, girando el manubrio de lado a lado.
  - fallas: desgaste: El caucho de la grapa se cuartea con el sol.; maluso: Se rompe si se tira de la manguera sin abrirla.
  - sintomas: La manguera roza el guardabarros o la dirección al girar.; La manguera baila y suena en el destapado.
  - arrastra: Soporte roto → la manguera roza → se pela y puede reventar al frenar.
  - conecta: 17, 23 · efectos: 0
- **22 · Tornillo del soporte de abajo** · reutiliza · facil · TORNILLO DE REBORDE · 1 pieza · aprox.: porque, cuando
  - que: El tornillo de brida que fija el soporte de abajo (20) de la manguera.
  - sirve: Fija el soporte en su sitio.
  - porque: Si está barrido, va nuevo. Al armar: firme, sin pasarse (torque del manual de servicio).
  - cuando: Revísalo cuando sueltes el soporte.
  - fallas: (heredado)
  - sintomas: La manguera baila o toca la llanta al hundir la suspensión.
  - arrastra: Tornillo flojo → el soporte se suelta → la manguera roza la llanta y se corta.
  - conecta: 20 · efectos: 0
- **23 · Perno del soporte de arriba** · reutiliza · facil · PERNO, DE BRIDA · 1 pieza · aprox.: porque, cuando
  - que: El perno de brida que fija el soporte de arriba (21) de la manguera.
  - sirve: Fija el soporte en su sitio.
  - porque: Si está barrido, va nuevo. Al armar: firme, sin pasarse (torque del manual de servicio).
  - cuando: Revísalo cuando sueltes el soporte.
  - fallas: (heredado); desgaste: Se oxida y cuesta sacarlo sin barrer la rosca.
  - sintomas: El soporte de arriba está flojo y la manguera baila.; La manguera roza el guardabarros al girar el manubrio.
  - arrastra: Perno flojo → el soporte se suelta → la manguera roza y se pela.
  - conecta: 21 · efectos: 0
- **liquido · Líquido de frenos** · cambia · taller · Se compra aparte (no tiene número en la lámina) · aprox.: sirve
  - que: (heredado)
  - sirve: (heredado)
  - porque: No se repara ni se rellena encima de líquido viejo: se cambia todo y se purga.
  - cuando: Cámbialo cada 2 años aunque ruedes poco (manual del propietario). Mira el nivel del depósito antes de salir.
  - fallas: desgaste: Chupa humedad del aire con el tiempo y hierve antes en una bajada larga.; maluso: Se mezcla con otro tipo o se rellena con un frasco abierto hace meses.
  - sintomas: La manigueta se siente blanda o llega cerca del puño.; El líquido se ve oscuro en el depósito.
  - arrastra: Líquido viejo → hierve al frenar mucho → la manigueta se va al fondo.
  - conecta: 2, 17 · efectos: 0
- fichas con los textos principales heredados: 2, 6, 8, 10, 11, 15, 19

## Cómo funciona
1. (heredado)
2. (heredado)
3. (heredado)
4. 4 · El cáliper aprieta. La presión llega al cáliper por la manguera. Sus dos pistones suman mucha más área que el de la bomba, así que tu fuerza se multiplica varias veces (aprox.) y las pastillas pellizcan el disco.
5. (heredado)
6. 6 · Las pastillas se gastan. Con pastillas delgadas, los pistones del cáliper salen más y guardan más líquido del depósito: el nivel y el diafragma bajan juntos, sin dejar entrar aire. No rellenes hasta arriba con pastillas gastadas.
7. (heredado)

## Si falla
- **Líquido viejo**: Líquido de frenos: El líquido pasa de 2 años y ya chupó agua. → Kit de reparación de la bomba: El agua hincha las copas y oxida el cilindro. → Bomba del freno: El óxido raya el cilindro y las copas se cortan al pasar. → Manigueta del freno: Las copas ya no sellan: la manigueta se hunde y el freno pierde fuerza.

## Cuándo
- Cambiar líquido de frenos: Cada 2 años. Aunque ruedes poco. · Manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6, fila 9. Seguro
- Cambiar la manguera del freno: Cada 4 años. · Manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6 (tubo del freno). Seguro

## Fuentes y certezas
- Seguro: Catálogo de partes XTZ150 BBL1 (Colombia, 2019), fig. 29 «Cilindro maestro delantero» (p. 35): números, nombres, cantidades y códigos.
- Seguro: Líquido de frenos cada 2 años y manguera cada 4 años: manual del propietario XTZ150 (Incolmotos, rev. may-2025), cuadro general de mantenimiento pp. 6-4 a 6-6.
- Seguro: Cáliper de dos pistones: plano de la fig. 26 (dos pistones y cuatro retenes en el conjunto 4).
- Aprox.: Proporciones del dibujo: adaptadas de otra lámina de bomba de freno de TallerYa; no se midió una pieza real.
- Aprox.: Función del separador y de los soportes: práctica de taller, por su lugar en el plano.
- Aprox.: Torques: sin dato (no hay manual de servicio de la XTZ150 en texto).

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `XTZ150.pdf` (manual de propietario, sin torques de chasis ni motor; 102 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 93 (impresa 13-4, 1 piezas), 94 (impresa 13-5, 1 piezas), 95 (impresa 13-6, 2 piezas), 96 (impresa 13-7, 2 piezas), 97 (impresa 13-8, 1 piezas), 100 (impresa 14-1, 1 piezas)
  claves buscadas: abrazadera, arandelas, bomba, depósito, diafragma, freno, interruptor, líquido, manguera, manigueta, perno, pernos, placa, reparación, seguro, separador, soporte, tornillo, tornillos, tuerca · para más: `buscar_manual.py xtz150-bbl1 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques (pernos de unión, abrazadera, manigueta, tapa y soportes): manual de servicio XTZ150.
- Tipo de líquido (DOT 3 o DOT 4): confirmar en la tapa del depósito.
- Cambio de manguera cada 4 años: sin tarea en garaje/intervalos/yamaha_xtz_150.json (solo en la nota de liquido-frenos).
