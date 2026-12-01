<!-- json 401f88b2c374 -->
# Revisión rápida · libero-freno

Freno delantero · Libero 125 · catálogo libero-1bv3 fig. 26 · página `motor/libero-freno.html` · hermana `crypton-freno` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 5 avisos.
  - aviso: armado transparente: 11·11 y 14·14a muy juntos (2.0 px de radio); solo se ven al tocar la pieza
  - aviso: fuentes.seguro[1]: «Crypton» es de otra moto (¿rastro de la lámina hermana?)
  - aviso: fuentes.aproximado[0]: «Crypton» es de otra moto (¿rastro de la lámina hermana?)
  - aviso: arte: «fig./lámina 22» está igual en la hermana (crypton-freno, otro catálogo): verifícala en el catálogo de esta moto
  - aviso: ficha barra.porque: «retenedor», pero las fichas usan «sellos»: ¿la misma pieza con otro nombre?
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 4.5 · 8: 5.0 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.85

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Disco de freno ×1 · 2 Tornillos del disco ×5 · 3 Cáliper (cuerpo) ×1 · 4 Pistón del cáliper ×1 · 5 Sellos del pistón (juego) ×1 · 6 Pastillas de freno (juego) ×1 · 7 Purgador ×1 · 8 Soporte del cáliper ×1 · 9 Funda del segundo pasador ×1 · 10 Guía de las pastillas ×1 · 11 Soporte de las pastillas ×1 · 12 Funda del cáliper ×1 · 13 Pasador de las pastillas ×1 · 14 Grapas del pasador ×2 · 15 Tornillos del soporte del cáliper ×2

## Grupos (nombre (id); tornillería aparte)
- **Disco** [disco]: Disco de freno (1) · Tornillos del disco (2)
- **Cáliper** [cáliper]: Cáliper (cuerpo) (3), Pistón del cáliper (4), Sellos del pistón (juego) (5a), Sellos del pistón (juego) (5b), Funda del cáliper (12), Funda del segundo pasador (9), Purgador (7), Soporte del cáliper (8) · Tornillos del soporte (15)
- **Pastillas** [pastillas]: Pastillas de freno (juego) (6a), Pastillas de freno (juego) (6b), Soporte de las pastillas (11), Pasador de las pastillas (13), Grapas del pasador (14a), Grapas del pasador (14b), Guía de las pastillas (10)

## Desarme
1. (heredado)
2. (heredado)
3. (heredado)
4. (heredado)
5. Pastillas. Salen las dos. Si la ranura casi desapareció, cambia el juego completo y revisa el soporte de las pastillas (11) y la guía (10).
6. Soporte y guía de las pastillas. Si están oxidados, van nuevos. Fin del cambio de pastillas. Al armar: limpia y empuja el pistón (vigila el depósito), aprieta los tornillos (15) al torque del manual de servicio y bombea la manigueta hasta que quede firme.
7. (heredado)
8. Fundas de los pasadores. Son cauchos que protegen los pasadores del agua y del polvo. Si están rotos, el pasador se oxida.
9. Pistón. Con el purgador puesto y cerrado, sácalo con aire comprimido a poca presión por la entrada del líquido, con un trapo delante. Nunca con los dedos delante del pistón.
10. Sellos del pistón. Saca el sello y el guardapolvo de las ranuras del cilindro con un palillo de plástico, sin rayarlas. Se cambian siempre los dos, nunca se reutilizan.
11. (heredado)
12. Tornillos del disco. Con la rueda desmontada (otra lámina), afloja en estrella los cinco tornillos del disco. Llevan fijador de rosca.
13. Disco. Al armar: tornillos con fijador, en estrella y al torque del manual de servicio, igual que el cáliper y el purgador; líquido DOT 4 nuevo y purgar hasta que la manigueta quede firme. Antes de rodar, prueba el freno con la moto quieta.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Disco de freno** · cambia · taller · DISCO DE FRENO (DERECHO) · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: Una placa redonda de acero, atornillada al cubo de la rueda con cinco tornillos (2). Gira siempre con la rueda.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Mide el grosor y mira si está torcido en cada cambio de pastillas (6). Cámbialo si baja del espesor mínimo grabado en el disco o si está torcido (límite en el manual de servicio).
  - fallas: (heredado); (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 2, 6, 3, rueda · efectos: 0
- **2 · Tornillos del disco** · cambia · taller · TORNILLO · 5 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: Los cinco tornillos que unen el disco (1) al cubo de la rueda.
  - sirve: (heredado)
  - porque: Si están barridos van nuevos. Al armar: fijador de rosca, en estrella y al torque del manual de servicio.
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 1, rueda · efectos: 0
- **3 · Cáliper (cuerpo)** · repara · taller · CALIBRE COMPLETO (DERECHO) · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: La «pinza» del freno: un cuerpo de aluminio con un cilindro adentro. En la Libero es flotante y de un solo pistón, del lado derecho.
  - sirve: (heredado)
  - porque: El cuerpo se limpia y se le cambian los sellos (5) y el líquido. Solo se cambia entero si el cilindro está picado.
  - cuando: Límpialo y revísalo en cada cambio de pastillas. Los sellos de adentro se renuevan cada 2 años con el líquido (manual del propietario de la YBR125ED, p. 6-7), o antes si hay fuga o el freno queda pegado.
  - fallas: (heredado); edad: Los sellos se endurecen con los años y el calor: aparecen fugas o el pistón no regresa.; (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 4, 5, 7, 6, 8, 10, 11, 13, 12, 9, manguera · efectos: 0
- **4 · Pistón del cáliper** · cambia · taller · PISTON COMPLETO PINZA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Revísalo cada vez que abras el cáliper: cada 2 años, al cambiar los sellos junto con el líquido (manual del propietario de la YBR125ED, p. 6-7), o antes si hay problemas. Antes de meterlo para poner pastillas nuevas, límpiale la parte que queda afuera y mételo con el purgador abierto y una manguera a un frasco (manual de servicio).
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3, 5, 6 · efectos: 0
- **5 · Sellos del pistón (juego)** · cambia · taller · JUEGO DE RETENES DE PINZA · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Cámbialos cada 2 años, junto con el líquido (liquido), y siempre que abras el cáliper (manual del propietario de la YBR125ED, p. 6-7), o antes si hay fuga o el freno queda pegado.
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 4, 3 · efectos: 0
- **6 · Pastillas de freno (juego)** · cambia · taller · JUEGO DE COJIN DE FRENO · 1 pieza · aprox.: sirve, fallas
  - que: (heredado)
  - sirve: (heredado)
  - porque: Se cambia el juego completo, las dos pastillas a la vez. Si el soporte de las pastillas (11) o la guía (10) están oxidados o flojos, van nuevos también.
  - cuando: Míralas en cada servicio del cuadro de mantenimiento del manual del propietario de la YBR125ED, página 6-4. Cámbialas cuando la ranura casi desaparezca.
  - fallas: (heredado); (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 1, 4, 13, 11 · efectos: 0
- **7 · Purgador** · cambia · taller · CJTO TORNILLO DE PURGA · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Se usa en cada cambio de líquido: cada 2 años (manual del propietario de la YBR125ED, p. 6-7). Al cerrarlo, no lo aprietes de más: es fácil barrer la rosca.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3, manguera · efectos: 0
- **8 · Soporte del cáliper** · repara · taller · MENSULA DE SOPORTE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: humedad: Los pasadores se oxidan si las fundas están rotas.; (heredado); (heredado)
  - sintomas: El cáliper no se desliza.; (heredado); El freno roza aunque los sellos sean nuevos.
  - arrastra: (heredado)
  - conecta: 3, 15, 12, 9, barra · efectos: 0
- **9 · Funda del segundo pasador** · cambia · taller · FUNDA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: Igual que la otra funda (12): mantiene limpio y seco el pasador para que el cáliper flote.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: El caucho está roto.; El freno queda rozando.; (heredado)
  - arrastra: (heredado)
  - conecta: 8, 3 · efectos: 0
- **10 · Guía de las pastillas** · cambia · taller · PRESILLA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Si está oxidada o floja, va nueva junto con las pastillas (6) y su soporte de las pastillas (11).
  - cuando: (heredado)
  - fallas: edad: Se oxida y pierde tensión.; (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 6, 8 · efectos: 0
- **11 · Soporte de las pastillas** · cambia · taller · SOPORTE DE PASTILLAS · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Si está oxidado o flojo, va nuevo con las pastillas. Fíjate que quede puesto como estaba.
  - cuando: (heredado)
  - fallas: edad: Pierde tensión.; humedad: Se oxida.; (heredado)
  - sintomas: (heredado); Chillido.; (heredado)
  - arrastra: (heredado)
  - conecta: 6, 3 · efectos: 0
- **12 · Funda del cáliper** · cambia · taller · FUNDA DE CALIBRE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 8, 3 · efectos: 0
- **13 · Pasador de las pastillas** · cambia · taller · PASADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Límpialo en cada cambio de pastillas y úntale muy poca grasa de silicona (manual de servicio), sin que toque las pastillas.
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); Ruido metálico.; Se le ven surcos.
  - arrastra: (heredado)
  - conecta: 6, 14, 3 · efectos: 0
- **14 · Grapas del pasador** · cambia · taller · PRESILLA · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 13 · efectos: 0
- **15 · Tornillos del soporte del cáliper** · cambia · taller · TORNILLO · 2 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Si están barridos o dudosos, van nuevos. Al armar: al torque del manual de servicio.
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: Golpe o clic al frenar.; (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 8, barra · efectos: 0
- **barra · Barra derecha de la suspensión** · repara · taller · Fig. 22 (horquilla delantera) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Si hay aceite, se cambia el retenedor de la barra y se limpia el disco; si el aceite tocó las pastillas, van pastillas nuevas.
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 8, 15 · efectos: 0
- **rueda · Rueda delantera** ·  ·  · Fig. 25
  - que: (heredado)
  - sirve: — falta
  - porque: — falta
  - cuando: — falta
  - fallas: — falta
  - sintomas: — falta
  - arrastra: — falta
  - conecta: 1, 2 · efectos: 0
- **liquido · Líquido de frenos DOT 4** · cambia · taller · Fig. 29 · plan de TallerYa · aprox.: sirve, sintomas, porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: Es DOT 4 (lo que diga la tapa del depósito) y se cambia por tiempo, no por kilómetros.
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3, 7, manguera · efectos: 0
- **manguera · Manguera del freno** · cambia · taller · Fig. 29 · manguera de la bomba al cáliper, con pernos de unión y arandelas · aprox.: sirve, sintomas, fallas
  - que: (heredado)
  - sirve: (heredado)
  - porque: El caucho no se repara: si está agrietada o inflada, se cambia, con arandelas nuevas en los pernos de unión (torque del manual de servicio). Después hay que purgar.
  - cuando: Revísala en cada servicio y cámbiala cada 4 años, como pide el manual del propietario de la YBR125ED en la página 6-7.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3, 7 · efectos: 0
- fichas con los textos principales heredados: 8, 12, 14

## Cómo funciona
1. (heredado)
2. (heredado)
3. (heredado)
4. (heredado)
5. (heredado)
6. (heredado)
7. (heredado)

## Si falla
- **Líquido y sellos de más de 2 años**: Líquido de frenos DOT 4: Absorbió agua y hierve antes. → Pistón del cáliper: El agua oxida el pistón por dentro. → Sellos del pistón (juego): Los sellos, que el manual del propietario de la YBR manda cambiar junto con el líquido cada 2 años, se endurecen y ya no regresan el pistón. → Pastillas de freno (juego): La pastilla queda rozando, se calienta y se cristaliza.
- **Funda rota**: Funda del cáliper: El caucho se raja y entra agua. → Soporte del cáliper: El pasador del soporte se oxida y se traba. → Cáliper (cuerpo): El cáliper deja de flotar. → Pastillas de freno (juego): Solo trabaja la pastilla del pistón y se gasta sola. → Disco de freno: El disco se recalienta de un lado y se puede torcer.
- **Tornillos sin apretar después de montar la rueda**: Tornillos del soporte del cáliper: Quedan flojos. → Soporte del cáliper: El soporte se mueve y golpea al frenar. → Disco de freno: El cáliper muerde el disco: es lo más peligroso de la lámina.

## Cuándo
- Pastillas del freno delantero: revisar: Cada 6.000 km o 1 año. Cambia las dos cuando la ranura casi desaparezca. · Manual del propietario Yamaha YBR125ED (2010, España: otra moto de la misma familia; no hay manual local de la Libero), cuadro de mantenimiento (cap. 6). Aproximado
- Líquido de frenos: cambiar: Cada 2 años, aunque la moto ruede poco; la manguera, cada 4 años. · Manual del propietario Yamaha YBR125ED (2010, España: otra moto de la misma familia; no hay manual local de la Libero), nota del cuadro de mantenimiento (aprox.: práctica Yamaha; confirmar con el manual de la Libero). Aproximado

## Fuentes y certezas
- Seguro: Números, nombres y cantidad de piezas: catálogo de partes Libero 125 (1BV3, 2013, Colombia), fig. 26 «Calibre freno delantera».
- Seguro: Cáliper flotante de un pistón, del lado derecho, con soporte, dos fundas de pasador y disco de cinco tornillos (catálogo, fig. 26); es la misma familia de cáliper (códigos 4S5) que la Crypton.
- Aprox.: Dibujo propio de TallerYa, adaptado del freno de la Crypton (mismo tipo de cáliper): proporciones aproximadas.
- Aprox.: Intervalos del manual de la YBR125ED europea, otra moto de la misma familia.
- Aprox.: Torques, espesor mínimo del disco y límite de las pastillas: sin manual de servicio de la Libero («manual de servicio»).

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `ybr125ed-2010-europa-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 82 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 36 (impresa 6-4, 4 piezas), 54 (impresa 6-22, 4 piezas), 66 (impresa 6-34, 5 piezas), 73 (impresa 7-3, 3 piezas), 76 (impresa 8-2, 4 piezas), 79 (impresa 6-11, 4 piezas)
  claves buscadas: barra, cáliper, disco, freno, funda, grapas, libero, líquido, manguera, pasador, pastillas, pistón, purgador, rueda, sellos, soporte, tornillos · para más: `buscar_manual.py libero-1bv3 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques, espesor mínimo del disco y límite de las pastillas (sin manual de servicio de la Libero).
- Confirmar el tipo de líquido y el intervalo del líquido con el manual de la Libero; no hay tarea de líquido en garaje/intervalos/yamaha_libero_125.json.
