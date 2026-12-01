<!-- json 48a17e2c9179 -->
# Revisión rápida · crypton-levas

Árbol de levas y cadena · catálogo crypton-bf24 fig. 4 · página `motor/crypton-levas.html`

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 0 avisos.
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Árbol de levas ×1 · 2 Anillo O del árbol ×1 · 3 Cojinete del árbol ×1 · 4 Placa de tope del árbol ×1 · 5 Tornillo del piñón del árbol ×1 · 6 Piñón del árbol de levas ×1 · 7 Cadena de distribución ×1 · 8 Guía del lado del escape ×1 · 9 Guía del lado de admisión ×1 · 10 Tensor de la cadena ×1 · 11 Tapón del tensor ×1 · 12 Empaque del tensor ×1 · 13 Tornillos del tensor ×2 · 14 Perno de la guía ×1

## Grupos (nombre (id); tornillería aparte)
- **Tensor de la cadena** [tensor]: Tensor de la cadena (10), Tapón del tensor (11), Empaque del tensor (12) · Tornillos del tensor (13)
- **Piñón del árbol** [pinon]: Piñón del árbol de levas (6) · Tornillo del piñón (5)
- **Árbol de levas** [arbol]: Árbol de levas (1), Anillo O del árbol (2), Cojinete del árbol (3), Placa de tope del árbol (4)
- **Cadena y guías** [cadena]: Cadena de distribución (7), Guía del lado del escape (8), Guía del lado de admisión (9) · Perno de la guía (14)

## Desarme
1. Tensor. Motor frío, sin la tapa del piñón en la culata y en PMS de compresión: marcas del rotor y del piñón (6) alineadas. Sujeta el rotor y afloja el tornillo del piñón sin sacarlo. Quita el tapón (11), recoge el émbolo y saca los tornillos (13) y el tensor (10).
2. Piñón del árbol. Saca el tornillo (5) y el piñón (6). Amarra la cadena (7) para que no caiga al cárter y no gires el cigüeñal así. Al armar: marcas alineadas, tensor recogido con empaque nuevo, suelta el émbolo, pon el tapón (11) y aprieta el tornillo.
3. Árbol de levas (taller). Con la culata fuera (fig. 1), en el banco: quita la placa (4), los ejes y los balancines y saca el árbol (1) con un perno de 8 mm en la rosca del piñón. Al armar: anillo O (2) nuevo y aceite de disulfuro de molibdeno.
4. Guía del escape (taller). Con el cilindro fuera, saca la guía del lado del escape (8). Al armar, la cadena y esta guía pasan por el túnel del cilindro antes de bajarlo.
5. Guía de admisión y cadena (taller). Sin el generador, quita el perno (14), la guía (9) y la cadena (7) antes de separar el cárter (fig. 8). Al armar: perno a 10 N·m.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Árbol de levas** · cambia · taller · ARBOL DE LEVAS COMPLETO 1 · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El eje de acero que va dentro de la culata, con dos levas: una para la válvula de admisión y otra para la de escape. En la punta izquierda, la de la cadena, lleva el piñón (6).
  - sirve: Abre las válvulas en el momento justo: cada leva empuja su balancín. Gira a la mitad de vueltas que el cigüeñal.
  - porque: Si un lóbulo está gastado, rayado o azulado, va nuevo (manual, p. 4-18): no se rectifica. Revisa también los balancines, que se gastan con él.
  - cuando: Revísalo cuando se abra la culata; la holgura de válvulas va a los 5.000 km y luego cada 4.000.
  - fallas: desgaste: Con aceite viejo o poco aceite se gastan las levas.; maluso: Acelerar duro en frío las castiga.
  - sintomas: Tic-tic en la culata que no se quita al ajustar las válvulas.; Pierde fuerza arriba.; Holgura de válvulas que se descuadra rápido.
  - arrastra: Leva gastada → la válvula abre poco → el motor pierde fuerza.
  - conecta: 6, 3, 4 · efectos: 0
- **2 · Anillo O del árbol** · cambia · taller · ANILLO O · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de caucho del extremo derecho (el contrario al piñón) del árbol (1).
  - sirve: Sella ese extremo para que el aceite de la culata no salga.
  - porque: Cuesta poco: va nuevo cada vez que salga el árbol.
  - cuando: Nuevo cuando se saque el árbol.
  - fallas: desgaste: Con el calor se endurece y deja de sellar.
  - sintomas: Mancha de aceite junto a la culata, del lado derecho.
  - arrastra: Anillo duro → gotea aceite → se ensucia el motor.
  - conecta: 1 · efectos: 0
- **3 · Cojinete del árbol** · cambia · taller · COJINETE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El cojinete de bolas del extremo derecho (el contrario al piñón) del árbol (1), metido en la culata.
  - sirve: Sostiene el árbol y lo deja girar suave.
  - porque: Con aspereza o juego, va nuevo y aceitado con aceite de motor (manual, p. 4-19).
  - cuando: Gíralo con la mano cuando salga el árbol.
  - fallas: desgaste: Se gasta con los km y con aceite sucio.
  - sintomas: Ronquido en la culata.; Aspereza o juego al girarlo con la mano.
  - arrastra: Cojinete gastado → el árbol cabecea → se gastan las levas.
  - conecta: 1 · efectos: 0
- **4 · Placa de tope del árbol** · reutiliza · taller · PLACA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La placa de acero que tranca el árbol (1) en la culata.
  - sirve: No deja que el árbol se corra hacia los lados.
  - porque: Si está plana y sin marcas, se vuelve a poner; doblada o gastada, va nueva.
  - cuando: Revísala cuando salga el árbol.
  - fallas: maluso: Si queda floja, el árbol se corre.
  - sintomas: Tic-tic en la culata.; Desgaste raro en el piñón o la cadena.
  - arrastra: Placa floja → el árbol se corre → la cadena trabaja torcida.
  - conecta: 1 · efectos: 0
- **5 · Tornillo del piñón del árbol** · reutiliza · taller · TORNILLO · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tornillo con brida que sujeta el piñón (6) a la punta del árbol (1).
  - sirve: Mantiene el piñón firme sobre el árbol para que no pierda el tiempo.
  - porque: Si la rosca está sana, se vuelve a poner, al torque del manual de servicio.
  - cuando: Cada vez que se saque el piñón.
  - fallas: maluso: Mal apretado, se afloja con la vibración.
  - sintomas: Tic-tic en la culata.; Motor que pierde fuerza o se apaga si el piñón se corre.
  - arrastra: Tornillo flojo → el piñón se corre → las válvulas quedan fuera de tiempo.
  - conecta: 6, 1 · efectos: 0
- **6 · Piñón del árbol de levas** · cambia · taller · CATALINA DE CADENA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La rueda dentada grande de la punta izquierda del árbol (1); tiene una marca para poner el tiempo.
  - sirve: Recibe el giro de la cadena (7) y lo pasa al árbol. Tiene el doble de dientes que el piñón del cigüeñal: por eso el árbol da media vuelta por cada vuelta del motor.
  - porque: Si la cadena está dañada o rígida, cadena y piñón se cambian juntos (manual, p. 4-63).
  - cuando: Cada vez que se cambie la cadena.
  - fallas: desgaste: Se gasta con la cadena estirada.
  - sintomas: Ruido de cadena en la culata.; Dientes en punta o picados.
  - arrastra: Piñón gastado → la cadena patina → puede saltar un diente.
  - conecta: 7, 5, 1 · efectos: 0
- **7 · Cadena de distribución** · cambia · taller · CADENA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La cadena de rodillos cerrada que va del piñón del cigüeñal al piñón del árbol (6), por un túnel del lado izquierdo del cilindro.
  - sirve: Lleva el giro del cigüeñal al árbol de levas para que las válvulas abran a tiempo.
  - porque: Dañada o rígida, va nueva junto con el piñón del árbol (manual, p. 4-63). No se corta ni se le quitan eslabones.
  - cuando: Revísala si suena o si el tensor ya no tiene recorrido.
  - fallas: desgaste: Con los km se estira.; maluso: Con aceite viejo se estira más rápido.
  - sintomas: Tic-tic o cascabel metálico del lado izquierdo del cilindro, más fuerte en frío.; Si saltó un diente: arranca mal y pierde fuerza.
  - arrastra: Cadena estirada → el tensor llega al tope → golpea las guías → puede saltar un diente.
  - conecta: 6, 10, 8, 9 · efectos: 0
- **8 · Guía del lado del escape** · cambia · taller · TOPE DE GUIA 1 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La guía larga de plástico duro que va fija debajo de la cadena (7), del lado del escape, metida en el cilindro.
  - sirve: Guía el tramo tenso de la cadena para que no roce el aluminio.
  - porque: Con surcos hondos o partida, va nueva.
  - cuando: Revísala cuando se baje el cilindro.
  - fallas: desgaste: La cadena la va comiendo con los km.
  - sintomas: Tic-tic de cadena.; Pedazos de plástico en el colador del aceite.
  - arrastra: Guía gastada → la cadena roza el aluminio → limaduras en el aceite.
  - conecta: 7 · efectos: 0
- **9 · Guía del lado de admisión** · cambia · taller · TOPE DE GUIA 2 · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La guía curva de arriba, del lado de admisión: gira en el perno (14) de atrás y el tensor (10) la empuja contra la cadena.
  - sirve: Recibe el empuje del tensor y lo reparte en el tramo flojo de la cadena para que no golpee.
  - porque: Con surcos hondos o partida, va nueva (manual, p. 4-63).
  - cuando: Revísala cuando se abra el cárter.
  - fallas: desgaste: La cadena la va comiendo con los km.
  - sintomas: Tic-tic de cadena.; Pedazos de plástico en el colador del aceite.
  - arrastra: Guía gastada → el tensor no alcanza → la cadena golpea.
  - conecta: 7, 10, 14 · efectos: 0
- **10 · Tensor de la cadena** · cambia · media · TENSOR CADENA DE LEVA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tensor automático: un cuerpo con brida que se atornilla arriba del cilindro, con un émbolo y un resorte adentro.
  - sirve: Empuja la guía (9) contra la cadena y la mantiene tensa a medida que se estira; un trinquete (seguro de dientes) no deja que el émbolo se devuelva.
  - porque: Si el émbolo se devuelve o no sale suave, va nuevo: no se repara.
  - cuando: Revísalo si la cadena suena.
  - fallas: desgaste: Se gasta el trinquete.; maluso: Montarlo sin recoger el émbolo deja la cadena demasiado tensa: se gastan cadena y guías.
  - sintomas: Tic-tic de cadena que no se quita.; Émbolo pegado o que se devuelve con la mano.
  - arrastra: Tensor pegado → la cadena queda floja → golpea y salta un diente.
  - conecta: 9, 7, 11, 12 · efectos: 0
- **11 · Tapón del tensor** · reutiliza · media · TAPON · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tapa roscada de la parte de arriba del tensor (10).
  - sirve: Tapa el resorte del tensor y deja meter el destornillador para recoger el émbolo.
  - porque: Si la rosca está sana, se vuelve a poner.
  - cuando: Cada vez que se saque el tensor.
  - fallas: maluso: Pasada de apriete, se daña la rosca.
  - sintomas: Gota de aceite en la tapa.
  - arrastra: Tapón flojo → gotea aceite.
  - conecta: 10 · efectos: 0
- **12 · Empaque del tensor** · cambia · media · EMPAQUE DE CAJA TENSOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El empaque plano entre la brida del tensor (10) y el cilindro.
  - sirve: Sella la unión para que el aceite no salga.
  - porque: Va nuevo cada vez que se saque el tensor.
  - cuando: Nuevo cada vez que se saque el tensor.
  - fallas: desgaste: Una vez apretada se aplasta y no vuelve a sellar.
  - sintomas: Aceite alrededor de la base del tensor.
  - arrastra: Empaque viejo → gotea aceite.
  - conecta: 10 · efectos: 0
- **13 · Tornillos del tensor** · reutiliza · media · CERROJO, REBORDE HUECO PROFUND · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos tornillos con brida que sujetan el tensor (10) al cilindro.
  - sirve: Mantienen el tensor firme sobre su empaque (12).
  - porque: Con la rosca sana se vuelven a poner, parejos y al torque del manual de servicio.
  - cuando: Cada vez que se saque el tensor.
  - fallas: maluso: Pasados de apriete, se dañan las roscas del cilindro.
  - sintomas: Aceite en la base del tensor.
  - arrastra: Tornillo flojo → gotea aceite → el tensor se mueve.
  - conecta: 10, 12 · efectos: 0
- **14 · Perno de la guía** · reutiliza · taller · PERNO · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El perno de atrás, junto al cigüeñal, en el que gira la guía del lado de admisión (9).
  - sirve: Sostiene la guía y la deja girar cuando el tensor la empuja.
  - porque: Si la rosca está sana, se vuelve a poner a 10 N·m (manual, p. 4-66).
  - cuando: Cuando se abra el cárter.
  - fallas: maluso: Mal apretado, la guía baila.
  - sintomas: Tic-tic de cadena.
  - arrastra: Perno flojo → la guía baila → la cadena golpea.
  - conecta: 9 · efectos: 0

## Cómo funciona
1. 1 · Media vuelta. El cigüeñal gira y la cadena (7) lleva el giro al piñón del árbol (6), que tiene el doble de dientes: cuando el cigüeñal da una vuelta (360°), el árbol (1) da media (180°).
2. 2 · Las marcas. Con dos vueltas del cigüeñal (720°) el árbol da una y las marcas vuelven a quedar alineadas: es el PMS de compresión (pistón arriba con las dos válvulas cerradas), el punto para soltar o montar la cadena.
3. 3 · El tensor. El tramo de arriba es el flojo. El tensor (10) empuja la guía (9) contra él y la cadena no golpea. El trinquete no deja que el émbolo se devuelva.
4. 4 · Cadena estirada. Con los km la cadena se alarga. El tensor sale más para recogerla: aguanta, pero se le acaba el recorrido.
5. 5 · Tensor al tope. Ya no puede tensar más: la cadena golpea la guía de admisión (9) y la del escape (8) (tac tac, sobre todo en frío) y las va comiendo. Toca cadena, piñón y guías.
6. 6 · Salta un diente. La cadena floja se brinca un diente del piñón: las válvulas abren a destiempo, el motor arranca mal y pierde fuerza. Si salta más, una válvula puede tocar el pistón.

## Si falla
- **Aceite vencido**: Cadena de distribución: La cadena se estira más rápido. → Tensor de la cadena: El tensor llega al tope de su recorrido. → Guía del lado de admisión: La cadena golpea y come la guía.
- **Tensor pegado**: Tensor de la cadena: El émbolo no sale o se devuelve. → Cadena de distribución: La cadena queda floja y golpea. → Piñón del árbol de levas: Salta un diente: válvulas a destiempo.
- **Leva gastada**: Árbol de levas: La leva pierde altura. → Cojinete del árbol: Las limaduras de la leva van al aceite y gastan el cojinete. → Piñón del árbol de levas: Con el cojinete flojo el árbol cabecea: el piñón trabaja torcido y la cadena suena.

## Cuándo
- Holgura de válvulas (las mueve el árbol de levas): A los 5.000 km y luego cada 4.000 km, en frío y en taller. · Manual del propietario Yamaha Crypton FI (T115FL-5, códigos BF2), copia entregada por el usuario, cuadro de mantenimiento (cap. 7; columnas 1.000 km o 1 mes, 3.000 o 4, 5.000 o 7, 7.000 o 10, 9.000 o 13; después se repite el ciclo cada 2.000 km), fila 3 'Válvulas: comprobar y ajustar la holgura' (a los 5.000 y 9.000 km); consultado el 14-nov-2026 Seguro

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 4.
- Seguro: Lóbulo gastado → árbol nuevo; perno de 8 mm en la punta para montarlo; aceite de disulfuro de molibdeno en el árbol: manual de taller Crypton FI 115, «Árbol de levas» (p. 4-18 y 4-19).
- Seguro: Cadena y guía del lado del escape por el túnel del cilindro: manual de taller Crypton FI 115, «Cilindro» (p. 4-35).
- Seguro: Guía de admisión y cadena antes de separar el cárter, cadena dañada → cadena y piñón juntos, perno de la guía 10 N·m: manual de taller Crypton FI 115, «Cárter» (p. 4-62, 4-63 y 4-66).
- Seguro: Holgura de válvulas a los 5.000 km y cada 4.000: manual del propietario Crypton FI (T115FL-5), cuadro, fila 3.
- Aprox.: Dibujo: vista desde la izquierda con el cilindro casi acostado; el árbol se dibuja saliendo en diagonal hacia atrás del piñón para que se vean las levas. Proporciones aproximadas.
- Aprox.: Función de la placa 4 y del tornillo 5 (que sujeta el piñón): deducidas del plano y del perno de 8 mm que el manual enrosca en la punta del árbol.
- Aprox.: Quitar la tapa del piñón, aflojar su tornillo con la cadena aún tensa sujetando el rotor, recoger el émbolo del tensor y soltarlo al final del armado: práctica de taller (el manual de taller disponible no trae esas páginas).
- Aprox.: «Cómo funciona»: esquema de la distribución; recorrido del tensor en mm solo para mostrar la idea.
- Aprox.: Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-propietario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 97 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 33 (impresa 5-2, 4 piezas), 42 (impresa 7-5, 5 piezas), 70 (impresa 7-33, 3 piezas), 71 (impresa 7-34, 2 piezas), 75 (impresa 8-2, 2 piezas), 82 (impresa 8-3, 2 piezas)
- `manual-taller-crypton-fi-115.pdf` (manual de servicio; 199 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 2 (impresa 4-19, 6 piezas), 46 (impresa -, 5 piezas), 98 (impresa 6-19, 4 piezas), 101 (impresa 6-22, 6 piezas), 144 (impresa 6-65, 4 piezas), 145 (impresa 6-66, 4 piezas)
- `manual-usuario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 101 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 31 (impresa 4-3, 4 piezas), 41 (impresa 6-3, 5 piezas), 48 (impresa 6-10, 4 piezas), 69 (impresa 6-31, 3 piezas), 70 (impresa 6-32, 3 piezas), 73 (impresa 7-1, 3 piezas)
  claves buscadas: admisión, anillo, cadena, cojinete, empaque, escape, levas, perno, piñón, placa, tapón, tensor, tornillo, tornillos, árbol · para más: `buscar_manual.py crypton-bf24 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques del tornillo del piñón, del tensor y del tapón: el manual de taller disponible no trae la sección de culata y distribución (van «manual de servicio»).
- Función exacta de la placa 4 sin confirmar en el manual (se deduce del plano).
- Medidas de los lóbulos del árbol: no están en las páginas disponibles.
