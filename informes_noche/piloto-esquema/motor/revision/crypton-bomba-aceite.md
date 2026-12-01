<!-- json 8f48b00bb14e -->
# Revisión rápida · crypton-bomba-aceite

Bomba de aceite, filtro y drenaje · catálogo crypton-bf24 fig. 5 · página `motor/crypton-bomba-aceite.html` · hermana `nmax-fig7` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 0 avisos.
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Bomba de aceite ×1 · 2 Tornillos de la bomba ×2 · 3 Tornillo de drenaje ×1 · 4 Junta del drenaje ×1 · 5 Colador de aceite ×1 · 6 Cartucho del filtro ×1 · 7 Piñón de la bomba ×1 · 8 Tapa del filtro ×1 · 9 Tornillos cortos de la tapa ×2 · 10 Tornillo largo de la tapa ×1 · 11 O-ring de la tapa ×1

## Grupos (nombre (id); tornillería aparte)
- **Tornillo de drenaje y junta** [drenaje]: Tornillo de drenaje (3), Junta del drenaje (4)
- **Filtro de aceite** [filtro]: Tapa del filtro (8), O-ring de la tapa (11), Cartucho del filtro (6) · Tornillos de la tapa (9, 10)
- **Bomba, piñón y colador** [bomba]: Bomba de aceite (1), Piñón de la bomba (7), Colador de aceite (5) · Tornillos de la bomba (2)

## Desarme
1. Drenaje. Motor tibio y apagado, moto en el gato central y bandeja debajo. Quita el tapón de llenado y saca el tornillo de drenaje (3) con su junta (4). Cuidado: el aceite quema. Al armar: junta nueva · 20 N·m.
2. Tapa del filtro. Con el aceite ya drenado, quita los dos tornillos cortos (9) y el largo (10), y saca la tapa (8) con su o-ring (11). Fíjate dónde iba el tornillo largo.
3. Cartucho. Saca el cartucho (6) y limpia el asiento. Al armar: cartucho y o-ring nuevos aceitados, tapa a 10 N·m, 0,85 L. Afloja el perno de comprobación y prende en ralentí: si a los minutos no sale aceite, apaga; si sale, apriétalo. Mira fugas y nivel.
4. Colador y piñón (taller). Quita el silenciador, el reposapiés derecho, el pedal de arranque, la tapa derecha (fig. 9) y el embrague (fig. 12). Saca el colador (5) y lávalo con disolvente: roto, va nuevo. Saca el piñón (7) de la bomba.
5. Bomba. Quita los dos tornillos (2) y saca la bomba (1). Con grietas o rotores gastados, va completa. Al armar: rotores con aceite de motor, tornillos a 7 N·m y que gire suave.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Bomba de aceite** · cambia · taller · BOMBA DE ACEITE COMPLETA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La bomba de rotores atornillada al cárter, debajo de la tapa derecha del motor y detrás del embrague; la mueve el piñón (7).
  - sirve: Chupa el aceite del fondo del cárter por el colador (5) y lo manda a presión por el filtro (6) al cigüeñal, la biela y la culata.
  - porque: No se repara por partes: con grietas, daños o rotores gastados va completa (manual, p. 4-54). Llegar a ella es trabajo de taller.
  - cuando: No tiene mantenimiento propio: dura si cambias el aceite y el cartucho a tiempo.
  - fallas: desgaste: Se gasta por dentro si el aceite está sucio o el colador (5) tapado.; maluso: Con poco aceite chupa aire y trabaja en seco.
  - sintomas: Suena un golpeteo metálico en la culata al arrancar en frío.; (heredado); (heredado)
  - arrastra: Bomba gastada → llega poco aceite → se gastan la biela y el árbol de levas.
  - conecta: 7, 2, 5, aceite · efectos: 0
- **2 · Tornillos de la bomba** · reutiliza · taller · TORNILLO ALLEN · 2 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: Los dos tornillos allen que sujetan la bomba (1) al cárter.
  - sirve: Mantienen la bomba firme y bien sellada contra el cárter.
  - porque: Se vuelven a poner si la cabeza y la rosca están sanas, a 7 N·m (manual, p. 4-53).
  - cuando: Solo cuando se desarma la bomba.
  - fallas: maluso: Apretados de más barren la rosca del cárter.
  - sintomas: La bomba floja chupa aire: baja la presión y el motor suena seco.
  - arrastra: Tornillo flojo → la bomba se mueve → entra aire y baja la presión.
  - conecta: 1 · efectos: 0
- **3 · Tornillo de drenaje** · reutiliza · facil · TORNILLO DE DRENAJE · 1 pieza · aprox.: sirve, sintomas, fallas
  - que: El tornillo de cabeza hexagonal del fondo del cárter, por donde sale el aceite viejo.
  - sirve: Cierra el orificio de drenaje; con su junta (4) no deja gotear.
  - porque: Se vuelve a poner si la rosca está sana, siempre con junta (4) nueva y a 20 N·m (manual del propietario, p. 7-12). Con la cabeza o la rosca dañadas, va nuevo.
  - cuando: Se quita en cada cambio de aceite: a los 1.000 km y luego cada 2.000 km (manual del propietario, cuadro).
  - fallas: (heredado); edad: Con la junta (4) vieja, gotea.
  - sintomas: Gotea aceite por debajo del motor.; (heredado)
  - arrastra: Tornillo barrido → fuga de aceite → el nivel baja y el motor se daña.
  - conecta: 4, aceite · efectos: 0
- **4 · Junta del drenaje** · cambia · facil · JUNTA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela de sello que va bajo la cabeza del tornillo de drenaje (3).
  - sirve: Se aplasta al apretar el tornillo y sella el orificio de drenaje.
  - porque: Es barata y de un solo uso: va nueva en cada cambio de aceite.
  - cuando: (heredado)
  - fallas: edad: Ya aplastada no vuelve a sellar.
  - sintomas: Gotea aceite por el tornillo de drenaje aunque esté apretado.
  - arrastra: Junta vieja → gotea el drenaje → el nivel baja sin que lo notes.
  - conecta: 3 · efectos: 0
- **5 · Colador de aceite** · repara · taller · FILTRO DE ACEITE (STRAINER) · 1 pieza · aprox.: sirve, sintomas, fallas
  - que: La placa de malla metida en la boca de aspiración del cárter, junto a la bomba (1); queda detrás del embrague.
  - sirve: Atrapa las limaduras y la mugre gruesa antes de que lleguen a la bomba.
  - porque: Se lava con disolvente; si la malla está rota, va nuevo (manual, p. 4-55).
  - cuando: El manual pide limpiarlo en el servicio de los 1.000 km (rodaje) y, como práctica de taller, cada vez que se abre la tapa derecha.
  - fallas: desgaste: Con aceite sin cambiar se tapa.; golpe: Al limpiarlo con fuerza se rompe la malla.
  - sintomas: La presión baja y el motor suena más seco.; Al desarmar, la malla sale llena de mugre o rota.
  - arrastra: Colador tapado → la bomba chupa poco → el motor se lubrica mal.
  - conecta: 1, aceite · efectos: 0
- **6 · Cartucho del filtro** · cambia · media · ELEMENTO FILTRO DE ACEITE · 1 pieza · aprox.: sirve, sintomas, fallas
  - que: El cartucho de papel plegado que va dentro de la tapa del filtro (8), en la tapa derecha del motor.
  - sirve: Filtra lo fino del aceite que sale de la bomba antes de que llegue al cigüeñal y a la culata.
  - porque: No se lava: va nuevo, con el o-ring (11) nuevo y aceitado.
  - cuando: Cámbialo a los 1.000, 5.000 y 9.000 km y luego cada 4.000 km, aprox. (el cuadro repite el ciclo), como pide el cuadro del manual del propietario (p. 7-6).
  - fallas: edad: Se llena de mugre con los km.; maluso: Un cartucho genérico mal medido deja pasar aceite sin filtrar.
  - sintomas: El aceite se oscurece rápido después del cambio.; Se pasó el km del cambio de cartucho.
  - arrastra: Cartucho vencido → pasa mugre fina → se gastan la biela y el árbol de levas.
  - conecta: 8, 11, 1, aceite · efectos: 0
- **7 · Piñón de la bomba** · cambia · taller · ENGRANAJE TRACC. DE BOMBA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El engranaje impulsor de la bomba (1): va detrás del embrague, gira con el motor y mueve el engranaje conducido que trae la bomba.
  - sirve: Le da giro a la bomba siempre que el motor esté prendido.
  - porque: Con dientes gastados o partidos va nuevo; revisa también el engranaje conducido de la bomba, que engrana con él.
  - cuando: Revísalo cuando se desarme el embrague.
  - fallas: desgaste: Con aceite sucio se le gastan los dientes.
  - sintomas: Golpeteo en la tapa derecha.; Sin presión de aceite: el motor se calienta y suena.
  - arrastra: Piñón partido → la bomba se para → el motor se queda sin aceite.
  - conecta: 1 · efectos: 0
- **8 · Tapa del filtro** · reutiliza · media · TAPA DEL ELEMENTO · 1 pieza · aprox.: sirve, sintomas, fallas
  - que: La tapa redonda de aluminio con tres orejas, en la tapa derecha del motor.
  - sirve: Cierra el alojamiento del cartucho (6) y lo mantiene en su sitio; sella con el o-ring (11).
  - porque: Se vuelve a poner si no está torcida ni rajada; los tornillos van a 10 N·m (manual del propietario, p. 7-12).
  - cuando: Se quita en cada cambio de cartucho.
  - fallas: maluso: Tornillos apretados de más la tuercen o barren la rosca.
  - sintomas: Gotea aceite alrededor de la tapa.
  - arrastra: Tapa mal sellada → gotea aceite → baja el nivel.
  - conecta: 9, 10, 11, 6 · efectos: 0
- **9 · Tornillos cortos de la tapa** · reutiliza · media · CERROJO, REBORDE HUECO PROFUND · 2 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: Los dos tornillos cortos con brida que sujetan la tapa del filtro (8).
  - sirve: Aprietan parejo la tapa contra el o-ring (11).
  - porque: Se vuelven a poner a 10 N·m. No los cambies de sitio con el largo (10).
  - cuando: Se quitan en cada cambio de cartucho.
  - fallas: maluso: Apretados de más barren la rosca de la tapa derecha.
  - sintomas: La tapa gotea por un lado.
  - arrastra: Tornillo barrido → la tapa no aprieta → gotea aceite.
  - conecta: 8, 10 · efectos: 0
- **10 · Tornillo largo de la tapa** · reutiliza · media · CERROJO, REBORDE HUECO PROFUND · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El tornillo largo con brida de la tapa del filtro (8); tiene un hueco propio en la tapa, distinto al de los cortos.
  - sirve: Sujeta la tapa junto con los dos tornillos cortos (9).
  - porque: Se vuelve a poner en su mismo hueco, a 10 N·m.
  - cuando: Se quita en cada cambio de cartucho.
  - fallas: maluso: Puesto en el hueco de uno corto, toca fondo y no aprieta la tapa.
  - sintomas: La tapa gotea o el tornillo no agarra.
  - arrastra: Tornillo en el hueco equivocado → la tapa queda floja → gotea aceite.
  - conecta: 8, 9 · efectos: 0
- **11 · O-ring de la tapa** · cambia · media · ANILLO O · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El anillo de caucho que va en la tapa del filtro (8).
  - sirve: Sella la tapa para que el aceite a presión no se salga.
  - porque: Va nuevo en cada cambio de cartucho, untado con aceite de motor.
  - cuando: Nuevo en cada cambio de cartucho.
  - fallas: edad: Se endurece y se aplasta con el calor.
  - sintomas: Gotea aceite por el borde de la tapa del filtro.
  - arrastra: O-ring viejo → gotea la tapa → el nivel baja.
  - conecta: 8, 6 · efectos: 0
- **aceite · Aceite de motor** · cambia · facil · Consumible (no está en la lámina) · aprox.: sirve, sintomas, fallas
  - que: Aceite SAE 10W-40, API SG o superior, norma JASO MA. En el cambio lleva 0,80 L; con cambio de cartucho, 0,85 L.
  - sirve: Lubrica, enfría y limpia el motor. Lo mueve la bomba (1) y lo limpian el colador (5) y el cartucho (6).
  - porque: Se cambia completo a los 1.000 km y luego cada 2.000 km (manual del propietario, cuadro). Tras el cambio, el manual pide comprobar la presión aflojando un perno de comprobación; si no lo ubicas, que lo haga el taller.
  - cuando: A los 1.000 km y cada 2.000 km; mira el nivel antes de cada salida larga.
  - fallas: (heredado); maluso: Un aceite de carro (sin JASO MA) hace patinar el embrague.
  - sintomas: En la varilla, el nivel está por debajo de la marca baja.; Sale negro y espeso al drenar.
  - arrastra: Aceite vencido → se tapan colador y cartucho → el motor se lubrica mal.
  - conecta: 1, 3, 5, 6 · efectos: 0

## Cómo funciona
1. 1 · Moto apagada. El aceite está quieto en el fondo del cárter. La bomba no gira y el reloj del dibujo marca 0 bar. Aceite nuevo: color miel, 0 km.
2. 2 · Arrancas. El piñón (7) hace girar la bomba (1). Sus dos rotores giran descentrados: del lado de entrada el hueco crece y chupa aceite por el colador (5); del de salida se achica y lo empuja. Ralentí: 1 bar, aprox.
3. 3 · A presión. El aceite pasa por el cartucho (6), sube al cigüeñal y la biela, y por un ducto a las levas. Después baja solo al cárter. Con más rpm la presión sube (unos 3 bar, aprox.).
4. 4 · Se ensucia con los km. El aceite arrastra hollín y limaduras: se oscurece; el colador atrapa lo grueso y el cartucho lo fino. A mitad del intervalo ya no es color miel.
5. 5 · Colador y cartucho tapados. Con la malla tapada la bomba chupa poco y el papel lleno frena el paso: baja la presión y al cigüeñal, la biela y las levas llega poco aceite. Se calientan y se gastan rápido.
6. 6 · Cambio de aceite. Tibio y apagado, sacas el tornillo de drenaje (3). Quema: usa guantes. Junta nueva, 20 N·m y 0,80 L de SAE 10W-40 (0,85 L si cambias el cartucho). A los 1.000 km y luego cada 2.000 km.
7. 7 · Aceite nuevo. Con aceite nuevo y el cartucho al día, la bomba vuelve a dar presión normal y el aceite llega a todas partes. El color vuelve a ser miel: así arranca otra vez la cuenta.

## Si falla
- **Aceite sin cambiar**: Aceite de motor: Se ensucia y pierde viscosidad. → Cartucho del filtro: El cartucho se llena de mugre y frena el paso del aceite. → Bomba de aceite: Empuja contra el filtro tapado y llega poco aceite al cigüeñal y la culata: el motor se gasta.
- **Junta del drenaje reutilizada**: Junta del drenaje: Aplastada, ya no sella. → Tornillo de drenaje: El tornillo de drenaje gotea. → Aceite de motor: El nivel baja sin que lo notes.
- **Tornillos de la tapa trocados**: Tornillo largo de la tapa: El tornillo largo va en el hueco de uno corto. → Tapa del filtro: La tapa queda floja sobre el o-ring. → O-ring de la tapa: El o-ring no sella: gotea aceite a presión.

## Cuándo
- Aceite: A los 1.000 km y cada 2.000 km. 0,80 L de SAE 10W-40 (0,85 L con cartucho). · Manual del propietario Yamaha Crypton FI (T115FL-5, códigos BF2), copia entregada por el usuario, cuadro de mantenimiento (cap. 7; columnas 1.000 km o 1 mes, 3.000 o 4, 5.000 o 7, 7.000 o 10, 9.000 o 13; después se repite el ciclo cada 2.000 km), fila 20 'Aceite de motor: cambiar. En los primeros 1000 km y cada 2000 km'; consultado el 14-nov-2026 Seguro
- Cartucho del filtro: Cambiar a los 1.000, 5.000 y 9.000 km (cuadro del manual; después sigue el ciclo). · manual del propietario Crypton FI (T115FL-5), cuadro de mantenimiento, fila 21 «Filtro de aceite del motor» (p. 7-6) Seguro
- Colador de aceite: Limpiar en el servicio de los 1.000 km (rodaje). · manual de usuario Crypton FI (otra edición de Yamaha Colombia), «Rodaje del motor» (p. 5-4) y cuadro de mantenimiento (p. 6-4) Seguro

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha Crypton FI 115 (BF24, Colombia), fig. 5 «Bomba de aceite».
- Seguro: Orden (embrague, colador, piñón, bomba), tornillos de la bomba 7 N·m, rotores con aceite, colador con disolvente, bomba completa si tiene grietas: manual de taller Crypton FI 115, «Bomba de aceite» (p. 4-53 a 4-55).
- Seguro: Drenaje 20 N·m con junta nueva, tapa del filtro 10 N·m, o-ring nuevo, SAE 10W-40 JASO MA, 0,80 L y 0,85 L con cartucho, intervalos del aceite y el cartucho: manual del propietario Crypton FI (T115FL-5) (p. 7-6, 7-12 y especificaciones); limpieza del colador en el rodaje: manual de usuario Crypton FI (otra edición de Yamaha Colombia) (p. 5-4).
- Aprox.: Dibujo: proporciones de la lámina, vista desde el lado derecho; la bomba se dibuja como si la tapa derecha fuera transparente.
- Aprox.: Presiones del «Cómo funciona» (1 y 3 bar): aproximadas, para mostrar la idea.
- Aprox.: Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-propietario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 97 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 42 (impresa 7-5, 3 piezas), 48 (impresa 5-7, 3 piezas), 49 (impresa 7-12, 3 piezas), 50 (impresa 7-13, 3 piezas), 82 (impresa 8-3, 2 piezas), 91 (impresa 13-7, 2 piezas)
- `manual-taller-crypton-fi-115.pdf` (manual de servicio; 199 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 38 (impresa 4-55, 5 piezas), 57 (impresa 5-1, 3 piezas), 147 (impresa 6-68, 3 piezas), 191 (impresa -, 3 piezas), 192 (impresa 8-2, 3 piezas), 194 (impresa 8-4, 3 piezas)
- `manual-usuario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 101 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 35 (impresa 5-4, 4 piezas), 41 (impresa 6-3, 3 piezas), 48 (impresa 6-10, 5 piezas), 49 (impresa 6-11, 5 piezas), 50 (impresa 6-12, 3 piezas), 75 (impresa 7-3, 3 piezas)
  claves buscadas: aceite, bomba, cartucho, colador, drenaje, filtro, junta, piñón, tornillo, tornillos · para más: `buscar_manual.py crypton-bf24 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Cuál es el perno de comprobación de la presión de aceite (propietario, p. 7-12): el texto sale cortado; el paso 3 lo nombra sin ubicarlo.
- El cambio del cartucho no tiene tarea propia en garaje/intervalos (va solo en «Cuándo»).
