<!-- json 7f0d8a2f14fd -->
# Revisión rápida · fz30-freno

Freno delantero · FZ 3.0 · catálogo fz30-bgk5 fig. 25 · página `motor/fz30-freno.html` · hermana `cb125f-freno` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 1 avisos.
  - aviso: armado transparente: 9·9 y 16·16 muy juntos (3.9 px de radio); solo se ven al tocar la pieza
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.93

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Disco de freno ×1 · 2 Tornillos del disco ×5 · 3 Cáliper (completo) ×1 · 4 Pistones del cáliper (juego) ×1 · 5 Sellos del pistón (juego) ×1 · 6 Purgador ×1 · 7 Guardapolvo del cuerpo ×1 · 8 Guardapolvo del soporte ×1 · 9 Resorte de las pastillas ×1 · 10 Pasador del soporte ×1 · 11 Perno del soporte ×1 · 12 Soporte de las pastillas ×1 · 13 Pastillas de freno (juego) ×1 · 14 Pasador de las pastillas ×1 · 15 Presillas del pasador ×2 · 16 Tapón del cuerpo ×1 · 17 Tornillos del soporte ×2 · 18 Sostén del cable ×1

## Grupos (nombre (id); tornillería aparte)
- **Disco** [disco]: Disco de freno (1) · Tornillos del disco (2)
- **Cáliper** [caliper]: Cáliper (completo) (3), Cáliper (completo) (3b), Guardapolvo del soporte (8), Guardapolvo del cuerpo (7), Pasador del soporte (10), Perno del soporte (11), Purgador (6), Tapón del cuerpo (16), Pistones del cáliper (juego) (4a), Pistones del cáliper (juego) (4b), Sellos del pistón (juego) (5a), Sellos del pistón (juego) (5b), Sostén del cable (18) · Tornillos del soporte (17)
- **Pastillas** [pastillas]: Pastillas de freno (juego) (13a), Pastillas de freno (juego) (13b), Soporte de las pastillas (12), Resorte de las pastillas (9), Pasador de las pastillas (14), Presillas del pasador (15a), Presillas del pasador (15b)

## Desarme
1. Tornillos del soporte. Moto firme en su soporte y freno frío. Cubre pintura y plásticos: el líquido de frenos los daña. Saca los dos tornillos del soporte del cáliper en la barra derecha; con ellos sale el sostén del cable.
2. Sacar el cáliper. Sale con su soporte, fuera del disco. Para cambiar pastillas no sueltes la manguera: déjala colgando sin estirarla. No aprietes la manigueta con el cáliper fuera: los pistones se salen.
3. Pasador de las pastillas. Quita las dos presillas del pasador y sácalo: sostiene las pastillas y, al salir, caen. Si está oxidado o doblado, va nuevo. Al armar: no ruedes sin las dos presillas puestas.
4. Pastillas. Salen las dos. Mira el indicador de desgaste: si una llegó a él, cambia las dos. Al armar: limpia los pistones antes de empujarlos, despacio y vigilando el depósito.
5. Resorte y soporte de las pastillas. Los mantienen firmes para que no traqueteen. Al armar, cada uno va en la misma posición; si perdieron tensión o están oxidados, van nuevos.
6. Separar el cuerpo del soporte. El cuerpo se desliza hasta separarse: sale con su pasador y deja el perno atornillado en el soporte. Para cambiar pastillas no hace falta este paso.
7. Pasador, perno y guardapolvos. Desenrosca el pasador del cuerpo y el perno del soporte, y saca los cauchos; rotos o duros, van nuevos. Al armar: grasa de silicona para frenos en los pasadores; el pasador y el perno, al torque del manual de servicio.
8. Pistones. Antes drena el líquido y suelta el tornillo de unión de la manguera. Con el purgador puesto y cerrado, sácalos con aire a poca presión por la entrada del líquido, trapo grueso delante y gafas. Nunca los dedos.
9. Sellos. Sácalos con un palillo de plástico, sin rayar la ranura. Van siempre nuevos. Al armar: arandelas nuevas en la manguera, líquido DOT 4 sellado y purga; con ABS, la purga completa se hace en el taller. Prueba la manigueta antes de rodar.
10. Purgador y tapón. Quita el tapón de arriba del cuerpo. Desenrosca el purgador con cuidado: es de acero y el cáliper de aluminio. Si está pegado, no lo fuerces. Al armar: ciérralo antes de llenar el líquido y purga por él.
11. Tornillos del disco. Con la rueda desmontada (fig. 24), afloja en cruz los cinco tornillos del disco. Llevan fijador de rosca.
12. Disco. Sale del cubo. Al armar: tornillos con fijador, en cruz y al torque del manual de servicio; pastillas nuevas si cambiaste el disco; purga hasta que la manigueta quede firme. Antes de rodar, prueba el freno con la moto quieta.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Disco de freno** · cambia · taller · DISCO DE FRENO (DERECHO) · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El disco de acero perforado que va atornillado al lado derecho del cubo de la rueda delantera con cinco tornillos (2). Trae grabado su espesor mínimo.
  - sirve: Gira con la rueda; las pastillas (13) lo prensan y convierten el movimiento en calor.
  - porque: Por debajo del espesor mínimo grabado, torcido o con rayas profundas va nuevo, y con pastillas nuevas. No se rectifica a mano.
  - cuando: Míralo cada vez que revises las pastillas: cada 3.000 km.
  - fallas: desgaste: Las pastillas lo adelgazan con los años; con pastillas al metal se raya en pocos días.; calor: Una bajada larga frenando o un freno pegado lo tuercen.; maluso: Aceite o grasa en la cara lo dejan sin agarre.
  - sintomas: Vibra o pulsa la manigueta al frenar.; Rayas profundas o un escalón en el borde.; Color azulado por calor.
  - arrastra: Disco torcido → pulsa la manigueta → las pastillas se gastan disparejo.
  - conecta: 2, 13, 3 · efectos: 0
- **2 · Tornillos del disco** · cambia · taller · TORNILLO · 5 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los cinco tornillos que sujetan el disco (1) al cubo de la rueda.
  - sirve: Pasan toda la fuerza de la frenada del disco a la rueda. Son de seguridad.
  - porque: Barridos o dudosos, van nuevos. Se arman con fijador de rosca, en cruz y al torque del manual de servicio.
  - cuando: Revísalos cuando saques la rueda o cambies el disco.
  - fallas: vibracion: Se aflojan si se armaron sin fijador o sin apriete.; maluso: La cabeza se barre con una llave que no calza.
  - sintomas: Clic al frenar o al empujar la moto.; El disco se mueve con la mano.
  - arrastra: Tornillo flojo → el disco golpea → el freno vibra y el agujero se ovala.
  - conecta: 1 · efectos: 0
- **3 · Cáliper (completo)** · repara · taller · CALIBRE COMPLETO (DERECHO) · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: La «pinza» del freno: un cuerpo de aluminio con dos pistones adentro y su soporte, que se atornilla a la barra derecha. Es flotante: el cuerpo se desliza en el soporte sobre el pasador (10) y el perno (11). El catálogo lo vende completo (número 3).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 4, 5, 6, 13, 14, 10, 11, 7, 8, 17 · efectos: 0
- **4 · Pistones del cáliper (juego)** · cambia · taller · PISTON COMPLETO PINZA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Revísalos cada vez que abras el cáliper o cambies el líquido (cada 2 años). Antes de meterlos para poner pastillas nuevas, límpiales la parte que queda afuera.
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3, 5, 13 · efectos: 0
- **5 · Sellos del pistón (juego)** · cambia · taller · JUEGO DE RETENES DE PINZA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Van nuevos cada vez que abras el cáliper. Revísalos al cambiar el líquido, cada 2 años, o antes si hay fuga o el freno no suelta.
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 4, 3 · efectos: 0
- **6 · Purgador** · cambia · taller · CJTO TORNILLO DE PURGA · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: Un tornillo hueco en la parte alta del cáliper (3), con una tapita de caucho (el catálogo los vende juntos).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Se usa en cada cambio de líquido: cada 2 años, con el líquido que dice la tapa del depósito (DOT 4).
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3 · efectos: 0
- **7 · Guardapolvo del cuerpo** · cambia · taller · FUNDA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El fuelle de caucho que va en el cuerpo del cáliper (3) y cubre la parte lisa del perno (11), que está atornillado al soporte.
  - sirve: Protege el perno para que el cáliper siga flotando sin oxidarse.
  - porque: Rajado, duro o suelto, va nuevo.
  - cuando: (heredado)
  - fallas: (heredado); maluso: Se hincha con grasa común (no de frenos).
  - sintomas: (heredado); (heredado)
  - arrastra: Guardapolvo roto → el perno (11) se oxida → el cáliper deja de flotar.
  - conecta: 11, 3 · efectos: 0
- **8 · Guardapolvo del soporte** · cambia · taller · FUNDA DE CALIBRE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El fuelle de caucho que va en el soporte del cáliper (3) y cubre la parte lisa del pasador (10), que sale del cuerpo.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: Guardapolvo roto → entra agua, el pasador del soporte del cáliper (3) se oxida y el cáliper deja de flotar.
  - conecta: 10, 3 · efectos: 0
- **9 · Resorte de las pastillas** · cambia · taller · PRESILLA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una lámina de acero doblada que hace de resorte sobre las pastillas (13), dentro del cuerpo del cáliper (3).
  - sirve: Mantiene las pastillas firmes contra el pasador para que no traqueteen ni vibren.
  - porque: Si está oxidada, deformada o perdió tensión, va nueva; es barata.
  - cuando: Límpiala y revísala en cada cambio de pastillas.
  - fallas: humedad: Se oxida y las pastillas dejan de deslizarse.; perdida: Se cae al cambiar pastillas y se arma sin ella.
  - sintomas: Traqueteo en el empedrado.; Chillido al frenar.; Las pastillas se trancan y no se despegan.
  - arrastra: Resorte oxidado → la pastilla no se despega → el freno roza y se calienta.
  - conecta: 13, 3, 12 · efectos: 0
- **10 · Pasador del soporte** · reutiliza · taller · PASADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El pasador que va atornillado al cuerpo del cáliper (3) y se desliza dentro del soporte, cubierto por el guardapolvo (8) del soporte.
  - sirve: Deja que el cáliper flote para que las dos pastillas aprieten parejo.
  - porque: Si solo está sucio, se limpia y se engrasa con grasa de silicona para frenos; picado o doblado, va nuevo.
  - cuando: Límpialo y engrásalo en cada cambio de pastillas.
  - fallas: humedad: Se oxida si el guardapolvo está roto.; maluso: Sin grasa, o con grasa común, se traba.
  - sintomas: (heredado); El cáliper no se mueve con la mano.
  - arrastra: Pasador trabado → el cáliper no flota → frena una sola pastilla.
  - conecta: 8, 3, 11 · efectos: 0
- **11 · Perno del soporte** · reutiliza · taller · PERNO · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El perno que hace de segundo pasador: se atornilla al soporte y el cuerpo del cáliper (3) se desliza sobre su parte lisa, cubierta por el guardapolvo (7) del cuerpo.
  - sirve: Une el cuerpo al soporte y lo deja flotar.
  - porque: Se limpia y se engrasa con grasa de silicona; con la rosca o la parte lisa dañadas, va nuevo. Se aprieta al torque del manual de servicio.
  - cuando: Revísalo cada vez que separes el cuerpo del soporte.
  - fallas: humedad: Se oxida si el guardapolvo está roto.; vibracion: Se afloja si se armó sin el apriete.
  - sintomas: El cáliper traquetea.; Las pastillas se gastan en cuña.
  - arrastra: Perno flojo → el cuerpo golpea al frenar → las pastillas se gastan en cuña.
  - conecta: 7, 3, 10 · efectos: 0
- **12 · Soporte de las pastillas** · cambia · taller · SOPORTE DE PASTILLAS · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una lámina pequeña de acero que va encajada en el soporte del cáliper (3), donde se apoya la punta de las pastillas (13).
  - sirve: Les da a las pastillas una superficie lisa para deslizarse en el soporte, sin traqueteo.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: edad: Pierde tensión.; humedad: Se oxida.; (heredado)
  - sintomas: (heredado); Chillido.; (heredado)
  - arrastra: Soporte flojo o mal puesto → las pastillas (13) traquetean y se gastan en cuña.
  - conecta: 13, 3 · efectos: 0
- **13 · Pastillas de freno (juego)** · cambia · taller · JUEGO DE COJIN DE FRENO · 1 pieza · aprox.: sirve, fallas, porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 4, 14, 12, 9 · efectos: 0
- **14 · Pasador de las pastillas** · cambia · taller · PASADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); Ruido metálico.; Se le ven surcos.
  - arrastra: (heredado)
  - conecta: 13, 15, 16, 3 · efectos: 0
- **15 · Presillas del pasador** · cambia · taller · PRESILLA · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos presillas de alambre que van con el pasador (14) de las pastillas.
  - sirve: Mantienen el pasador en su sitio para que no se salga con la vibración.
  - porque: Si una está floja, deformada o falta, va nueva: es barata y es de seguridad.
  - cuando: Revísalas en cada cambio de pastillas.
  - fallas: perdida: Se pierden al cambiar pastillas.; edad: Pierden tensión al doblarlas muchas veces.
  - sintomas: El pasador se corre.; Falta una de las presillas.
  - arrastra: Sin presilla → el pasador se sale → las pastillas quedan sueltas en el cáliper.
  - conecta: 14, 13 · efectos: 0
- **16 · Tapón del cuerpo** · reutiliza · facil · TAPON · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un tapón roscado que cierra un agujero en la parte alta del cuerpo del cáliper (3) para que no entren agua ni mugre. No sujeta el pasador (14): a ese lo sujetan las presillas (15).
  - sirve: Tapa ese agujero del cuerpo para que no entren agua ni mugre.
  - porque: (heredado)
  - cuando: Míralo en cada cambio de pastillas: que esté puesto y apretado.
  - fallas: perdida: Se pierde al desarmar.; edad: El caucho o la rosca se dañan con los años.
  - sintomas: Falta el tapón.; Mugre o agua dentro del cuerpo.
  - arrastra: Sin tapón → entra agua al cuerpo del cáliper (3) → óxido por dentro.
  - conecta: 3 · efectos: 0
- **17 · Tornillos del soporte** · cambia · taller · TORNILLO · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos tornillos que fijan el soporte del cáliper (3) y el sostén del cable (18) a las orejas de la barra derecha.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: Golpe o clic al frenar.; (heredado); (heredado)
  - arrastra: Tornillo flojo → el soporte del cáliper (3) golpea al frenar y el cáliper puede morder el disco.
  - conecta: 3, 18 · efectos: 0
- **18 · Sostén del cable** · reutiliza · facil · SOSTEN DE CABLE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La platina que se fija con los dos tornillos del soporte (17) del cáliper y guía el cable del sensor de la rueda (ABS) y la manguera.
  - sirve: Mantiene el cable y la manguera lejos de la rueda y del disco cuando la suspensión trabaja.
  - porque: Se vuelve a poner siempre; si está doblado o partido, va nuevo.
  - cuando: Revísalo cada vez que sueltes el cáliper.
  - fallas: golpe: Se dobla en una caída o al desmontar sin cuidado.; perdida: Se arma sin él y el cable queda colgando.
  - sintomas: El cable roza la llanta o el disco.; Se enciende la luz del ABS después de un trabajo en el freno.
  - arrastra: Sin sostén → el cable del sensor roza la rueda → luz del ABS y cable cortado.
  - conecta: 17, 3 · efectos: 0
- fichas con los textos principales heredados: 13, 14

## Cómo funciona
1. (heredado)
2. (heredado)
3. (heredado)
4. (heredado)
5. (heredado)
6. (heredado)
7. (heredado)

## Si falla
- **Pasador del soporte seco**: Guardapolvo del soporte: El guardapolvo roto deja entrar agua y polvo. → Pasador del soporte: El pasador del soporte se oxida y el cáliper deja de flotar. → Pastillas de freno (juego): Frena una sola pastilla: se gasta dispareja y la moto frena menos.

## Cuándo
- Pastillas del freno delantero: revisar: Cada 3.000 km. Cambia las dos cuando una llegue al indicador de desgaste. · Manual del propietario Yamaha FZ-S FI V3.0 (FZN150, Yamaha Argentina: otra versión), cuadro general, p. 7-3 (según garaje/intervalos; no hay copia local). Aproximado
- Líquido de frenos: cambiar: Cada 2 años, aunque la moto ruede poco: el líquido absorbe agua. Las mangueras, cada 4 años. Con ABS, la purga completa se hace en el taller. · Manual del propietario Yamaha FZ-S FI V3.0 (FZN150, Yamaha Argentina: otra versión), cuadro general, p. 7-3 (según garaje/intervalos; no hay copia local). Aproximado

## Fuentes y certezas
- Seguro: Números, nombres y cantidad de piezas: catálogo de partes FZ15 3.0 (BGK5, 2026, Colombia), figura 25 «Calibre freno delantera».
- Seguro: Cáliper flotante de dos pistones (el catálogo los vende como un solo conjunto, cantidad 1), del lado derecho, con disco de cinco tornillos, pasador y perno en el soporte (catálogo y plano).
- Seguro: Sensor del ABS en la rueda delantera: rotor del sensor en la fig. 24 del mismo catálogo.
- Aprox.: Dibujo propio de TallerYa, adaptado del cáliper de dos pistones de otra lámina del esquema: vista de lado, proporciones aproximadas.
- Aprox.: El soporte del cáliper no tiene número propio: viene con el cáliper completo (3).
- Aprox.: Intervalos del manual del propietario de la versión argentina (FZN150): no hay manual local de la FZ 3.0 colombiana.
- Aprox.: DOT 4 y torques: sin manual de servicio («manual de servicio»).

## Páginas del manual que aplican (para la mecánica: lee solo estas)
  claves buscadas: cáliper, disco, freno, guardapolvo, pasador, pastillas, perno, pistones, presillas, purgador, resorte, sellos, soporte, sostén, tapón, tornillos · para más: `buscar_manual.py fz30-bgk5 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques de los tornillos del soporte, del perno y del disco (sin manual de servicio).
- Confirmar con el manual del propietario colombiano: tipo de líquido (DOT 4) e intervalos.
