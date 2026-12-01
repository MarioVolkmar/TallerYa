<!-- json 401dd6aa170a -->
# Revisión rápida · bws-freno

Freno delantero · BWS 125 · catálogo bws-ba54 fig. 20 · página `motor/bws-freno.html` · hermana `cb125f-freno` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 9 avisos.
  - aviso: armado transparente: 10·10 y 4·4a muy juntos (7.6 px de radio); solo se ven al tocar la pieza
  - aviso: pasos[1]: «los pistones», pero el catálogo trae 1
  - aviso: pasos[3]: «los pistones», pero el catálogo trae 1
  - aviso: cadena «Pastillas que llegan al metal» (4): «Los pistones», pero el catálogo trae 1
  - aviso: cadena «Líquido de más de 2 años» (4): «los pistones», pero el catálogo trae 1
  - aviso: funciona[2]: «dos pistones», pero el catálogo trae 1
  - aviso: funciona[3]: «Los pistones», pero el catálogo trae 1
  - aviso: ficha 3.que: «dos pistones», pero el catálogo trae 1
  - aviso: fuentes.seguro[0]: «Yamaha» es de otra moto (¿rastro de la lámina hermana?)
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.93

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Disco de freno ×1 · 2 Tornillos del disco ×5 · 3 Cáliper (completo) ×1 · 4 Pistón del cáliper ×1 · 5 Sellos del pistón (juego) ×1 · 6 Purgador ×1 · 7 Pastillas de freno (juego) ×1 · 8 Pasador de abajo del soporte ×1 · 9 Guardapolvo del pasador ×1 · 10 Lámina de soporte de las pastillas ×1 · 11 Grapa de soporte de las pastillas ×1 · 12 Tornillos del soporte ×2

## Grupos (nombre (id); tornillería aparte)
- **Disco** [disco]: Disco de freno (1) · Tornillos del disco (2)
- **Cáliper** [caliper]: Cáliper (completo) (3), Cáliper (completo) (3b), Guardapolvo del pasador (9), Pasador de abajo del soporte (8), Purgador (6), Pistón del cáliper (4a), Pistón del cáliper (4b), Sellos del pistón (juego) (5a), Sellos del pistón (juego) (5b) · Tornillos del soporte (12)
- **Pastillas** [pastillas]: Pastillas de freno (juego) (7a), Pastillas de freno (juego) (7b), Lámina de soporte de las pastillas (10), Grapa de soporte de las pastillas (11)

## Desarme
1. Tornillos del soporte. Moto firme en su gato central y freno frío. Cubre pintura y plásticos: el líquido de frenos los daña. Afloja los dos tornillos del soporte del cáliper en la barra izquierda.
2. Sacar el cáliper. Sale con su soporte, fuera del disco. Para cambiar pastillas no sueltes la manguera: déjala colgando sin estirarla. No aprietes la manigueta con el cáliper fuera: los pistones se salen.
3. Separar el cuerpo del soporte. Desliza el cuerpo del cáliper fuera del soporte: las pastillas quedan colgadas del soporte. Sin drenar ni soltar la manguera.
4. Pastillas. Salen las dos del soporte. Mira la ranura de desgaste: si una llegó al límite, cambia las dos (manual del propietario). Al armar: limpia los pistones antes de empujarlos, despacio y vigilando el depósito.
5. Lámina y grapa de soporte. Las pastillas se apoyan en ellas para no traquetear. Al armar, cada una va en la misma posición; si perdieron tensión o están oxidadas, van nuevas.
6. Pasador de abajo y guardapolvo. Con el cuerpo ya fuera, saca del soporte el pasador de abajo con su caucho y el guardapolvo del agujero de arriba. Rajados o duros, van nuevos. Al armar: grasa de silicona para frenos.
7. Pistones. Antes drena el líquido y suelta el tornillo de unión de la manguera. Con el purgador puesto y cerrado, sácalos con aire a poca presión por la entrada del líquido, trapo grueso delante, gafas y nunca los dedos: salen con fuerza.
8. Sellos. Sácalos con un palillo de plástico, sin rayar la ranura. Van siempre nuevos. Al armar: líquido DOT 4 de envase sellado, purgar y probar la manigueta antes de rodar.
9. Purgador. Desenróscalo con cuidado: es de acero y el cáliper de aluminio. Si está pegado, no lo fuerces. Al armar: ciérralo antes de llenar el líquido y purga por él.
10. Tornillos del disco. Con la rueda desmontada (otra lámina), afloja en cruz los cinco tornillos del disco. Llevan fijador de rosca.
11. Disco. Al armar: tornillos con fijador, en cruz y al torque del manual de servicio; pastillas nuevas si cambiaste el disco; líquido DOT 4 nuevo y purgar hasta que la manigueta quede firme. Antes de rodar, prueba el freno con la moto quieta.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Disco de freno** · cambia · taller · DISCO DE FRENO (IZQUIERDO) · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: El disco de acero perforado que va atornillado al lado izquierdo del cubo de la rueda delantera con cinco tornillos (2). Trae grabado su espesor mínimo.
  - sirve: Gira con la rueda; las pastillas (7) lo prensan y convierten el movimiento en calor.
  - porque: Por debajo del espesor mínimo grabado, torcido o con rayas profundas va nuevo, y con pastillas nuevas. No se rectifica a mano.
  - cuando: Míralo cada vez que revises las pastillas: cada 6.000 km o cada año.
  - fallas: desgaste: Las pastillas lo adelgazan con los años; con pastillas al metal se raya en pocos días.; calor: Una bajada larga frenando o un freno pegado lo tuercen.; maluso: Aceite o grasa en la cara lo dejan sin agarre.
  - sintomas: Vibra o pulsa la manigueta al frenar.; Rayas profundas o un escalón en el borde.; Color azulado por calor.
  - arrastra: Disco torcido → pulsa la manigueta → las pastillas se gastan disparejo.
  - conecta: 2, 7, 3 · efectos: 0
- **2 · Tornillos del disco** · cambia · taller · TORNILLO DE REGLAJE · 5 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los cinco tornillos que sujetan el disco (1) al cubo de la rueda.
  - sirve: Pasan toda la fuerza de la frenada del disco a la rueda. Son de seguridad.
  - porque: Barridos o dudosos, van nuevos. Se arman con fijador de rosca, en cruz y al torque del manual de servicio.
  - cuando: Revísalos cuando saques la rueda o cambies el disco.
  - fallas: vibracion: Se aflojan si se armaron sin fijador o sin apriete.; maluso: La cabeza se barre con una llave que no calza.
  - sintomas: Clic al frenar o al empujar la moto.; El disco se mueve con la mano.
  - arrastra: Tornillo flojo → el disco golpea → el freno vibra y el agujero se ovala.
  - conecta: 1 · efectos: 0
- **3 · Cáliper (completo)** · repara · taller · CALIBRE COMPLETO (IZQUIERDO) · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: La «pinza» del freno: un cuerpo de aluminio con dos pistones adentro y su soporte, que se atornilla a la barra izquierda. En la BWS 125 es flotante: el cuerpo se desliza sobre dos pasadores: el largo del cuerpo, que entra en el soporte, y el pasador de abajo del soporte (8). El catálogo lo vende completo (número 3).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 4, 5, 6, 7, 8, 9, 10, 11, 12 · efectos: 0
- **4 · Pistón del cáliper** · cambia · taller · PISTON COMPLETO PINZA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Revísalos cada vez que abras el cáliper o cambies el líquido (cada 2 años). Antes de meterlos para poner pastillas nuevas, límpiales la parte que queda afuera.
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3, 5, 7 · efectos: 0
- **5 · Sellos del pistón (juego)** · cambia · taller · JUEGO DE RETENES DE PINZA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos juegos de cauchos, uno por pistón (4): el sello va en la ranura del cáliper y el guardapolvo afuera. En el dibujo, cada número 5 es el par de su pistón.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Van nuevos cada vez que abras el cáliper, y cada 2 años con el líquido (el manual pide cambiar los componentes internos de la pinza cada dos años), o antes si hay fuga.
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 4, 3 · efectos: 0
- **6 · Purgador** · cambia · taller · CJTO TORNILLO DE PURGA · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: Un tornillo hueco en la parte alta del cáliper (3), con una tapita de caucho (el catálogo los vende juntos).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Se usa en cada cambio de líquido: cada 2 años, con DOT 4 (manual del propietario).
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3 · efectos: 0
- **7 · Pastillas de freno (juego)** · cambia · taller · JUEGO DE COJIN DE FRENO · 1 pieza · aprox.: sirve, fallas, porque
  - que: Dos placas de acero con un bloque de material de fricción pegado. Tienen una ranura que avisa el desgaste.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 4, 8, 10, 11 · efectos: 0
- **8 · Pasador de abajo del soporte** · cambia · taller · CAJA DE CONTROL · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Un pasador de acero con cabeza hexagonal y un caucho que, según el plano, va en el agujero de abajo del soporte del cáliper (3); no atraviesa las pastillas (7). El catálogo lo llama «spring, support» (caja de control).
  - sirve: Es una de las dos guías sobre las que se desliza (flota) el cuerpo del cáliper; las pastillas las sostienen la grapa (11) y la lámina (10).
  - porque: (heredado)
  - cuando: Límpialo y engrásalo con grasa de silicona para frenos cada vez que separes el cuerpo del soporte.
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); El cuerpo no se desliza con la mano.; Ruido metálico al frenar.
  - arrastra: Pasador oxidado → el cuerpo no flota → frena una sola pastilla (7) y se recalienta.
  - conecta: 9, 3 · efectos: 0
- **9 · Guardapolvo del pasador** · cambia · taller · FUNDA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un fuelle de caucho en el agujero de arriba del soporte, donde entra el pasador largo del cuerpo del cáliper (3).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: Guardapolvo roto → entra agua, el pasador del soporte del cáliper (3) se oxida y el cáliper deja de flotar.
  - conecta: 3 · efectos: 0
- **10 · Lámina de soporte de las pastillas** · cambia · taller · SOPORTE DE PASTILLAS · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una lámina de acero doblada que va bajo las pastillas (7), dentro del cáliper (3).
  - sirve: Las empuja contra su apoyo para que no traqueteen ni vibren.
  - porque: Si perdió tensión o está oxidada, cámbiala; es barata.
  - cuando: Revísala en cada cambio de pastillas.
  - fallas: edad: Pierde tensión.; humedad: Se oxida.; (heredado)
  - sintomas: (heredado); Chillido.; (heredado)
  - arrastra: Lámina floja → las pastillas (7) traquetean y se gastan en cuña.
  - conecta: 7, 3, 11 · efectos: 0
- **11 · Grapa de soporte de las pastillas** · cambia · taller · SOPORTE DE PASTILLAS · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una grapa pequeña de acero que va en el soporte del cáliper (3), donde se apoya la oreja de las pastillas (7). El catálogo trae dos piezas con el mismo nombre: esta y la lámina bajo las pastillas (10).
  - sirve: Da a las pastillas una superficie lisa para deslizarse y las mantiene firmes, sin traqueteo.
  - porque: Si está oxidada, deformada o perdió tensión, va nueva; es barata.
  - cuando: Límpiala y revísala en cada cambio de pastillas.
  - fallas: humedad: Se oxida y las pastillas dejan de deslizarse.; perdida: Se cae al cambiar pastillas y se arma sin ella.
  - sintomas: Traqueteo en el empedrado.; Chillido al frenar.; Las pastillas se trancan y no se despegan.
  - arrastra: Grapa oxidada → la pastilla no se despega → el freno roza y se calienta.
  - conecta: 7, 3, 10 · efectos: 0
- **12 · Tornillos del soporte** · cambia · taller · TORNILLO · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos tornillos que fijan el soporte del cáliper (3) a las orejas de la barra izquierda.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: Golpe o clic al frenar.; (heredado); (heredado)
  - arrastra: Tornillo flojo → el soporte del cáliper (3) golpea al frenar y el cáliper puede morder el disco.
  - conecta: 3 · efectos: 0

## Cómo funciona
1. (heredado)
2. (heredado)
3. (heredado)
4. (heredado)
5. (heredado)
6. (heredado)
7. (heredado)

## Si falla
- **Pasador del soporte seco**: Guardapolvo del pasador: El guardapolvo roto deja entrar agua y polvo. → Cáliper (completo): El pasador del soporte se oxida y el cáliper deja de flotar. → Pastillas de freno (juego): Frena una sola pastilla: se gasta dispareja y la moto frena menos.

## Cuándo
- Pastillas del freno delantero: revisar: Cada 6.000 km o 1 año. Cambia las dos cuando una llegue a la línea límite de la ranura de desgaste. · Manual del propietario Yamaha YW125 (1CE, otro mercado; la BWS colombiana es otra versión), cuadro de mantenimiento (págs. 6-3 a 6-5) y págs. 6-18 y 6-19: pastillas. Aproximado
- Líquido de frenos y componentes internos del cáliper: cambiar: Cada 2 años (manual de la YW125 de otro mercado), con DOT 4 de envase sellado, y siempre que abras el cáliper o sueltes la manguera. La manguera, cada 4 años. Revisa el nivel antes de rodar: no debe bajar de la marca de nivel mínimo. · Manual del propietario Yamaha YW125 (1CE, otro mercado; la BWS colombiana es otra versión), nota del cuadro de mantenimiento (pág. 41 del PDF), págs. 6-19 y 6-20 y especificaciones (pág. 8-2: DOT 4). Seguro

## Fuentes y certezas
- Seguro: Números, nombres y cantidad de piezas: catálogo de partes Yamaha BWS 125 (YW125FI, BA54, 2018, Colombia), figura 20 «Calibre freno delantera».
- Seguro: Cáliper flotante de dos pistones (el catálogo los vende como un solo conjunto, cantidad 1), del lado izquierdo, con disco de cinco tornillos (catálogo y plano).
- Seguro: Líquido DOT 4, cambio del líquido y de los componentes internos cada 2 años y manguera cada 4: manual del propietario YW125, pág. 41 del PDF y págs. 6-19, 6-20 y 8-2.
- Aprox.: Dibujo propio de TallerYa, adaptado del cáliper de dos pistones de otra lámina del esquema: vista de lado, proporciones aproximadas.
- Aprox.: El soporte del cáliper no tiene número propio: viene con el cáliper completo (3).
- Aprox.: La pieza 8 es el pasador de abajo del soporte, como en el plano; el catálogo la llama «spring, support». Este cáliper no tiene pasador de pastillas: cuelgan del soporte.
- Aprox.: Los avisos «los pistones, pero el catálogo trae 1» no aplican: el plano dibuja dos pistones y el número 4 es el juego.
- Aprox.: Torques: no tenemos el manual de servicio («manual de servicio»).

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `yw125-1ce-otro-mercado-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 80 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 39 (impresa 6-4, 3 piezas), 53 (impresa 6-18, 3 piezas), 55 (impresa 6-20, 2 piezas), 67 (impresa 7-3, 2 piezas), 71 (impresa 8-2, 2 piezas), 74 (impresa 6-11, 2 piezas)
  claves buscadas: cáliper, disco, freno, grapa, guardapolvo, lámina, pasador, pastillas, pistón, purgador, sellos, tornillos · para más: `buscar_manual.py bws-ba54 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques de los tornillos del soporte y del disco (sin manual de servicio).
- Confirmar la pieza 8 («spring, support» en el catálogo, pasador de abajo del soporte en el plano).
- El cambio del líquido de frenos no tiene tarea en garaje/intervalos/yamaha_bws_125.json.
