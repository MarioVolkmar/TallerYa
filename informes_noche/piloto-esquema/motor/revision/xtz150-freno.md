<!-- json f19f0d4716b3 -->
# Revisión rápida · xtz150-freno

Freno delantero · XTZ 150 · catálogo xtz150-bbl1 fig. 26 · página `motor/xtz150-freno.html` · hermana `crypton-freno` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 2 avisos.
  - aviso: armado transparente: 14·14b y 5·5a muy juntos (6.2 px de radio); solo se ven al tocar la pieza
  - aviso: arte: «fig./lámina 22» está igual en la hermana (crypton-freno, otro catálogo): verifícala en el catálogo de esta moto
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 4 · 8: 5.0 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.77

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Disco de freno ×1 · 2 Tornillos del disco ×6 · 3 Cáliper (cuerpo) ×1 · 4 Pistones del cáliper ×1 · 5 Empaques del cáliper ×1 · 6 Guardapolvo de un pasador del cáliper ×1 · 7 Guardapolvo del segundo pasador ×1 · 8 Purgador ×1 · 9 Resorte de las pastillas ×1 · 10 Pasador de las pastillas ×1 · 11 Tope del pasador ×1 · 12 Soporte del cáliper ×1 · 13 Seguro del soporte ×1 · 14 Pastillas de freno (juego) ×1 · 15 Tornillos del soporte del cáliper ×2

## Grupos (nombre (id); tornillería aparte)
- **Disco** [disco]: Disco de freno (1) · Tornillos del disco (2)
- **Cáliper** [cáliper]: Cáliper (cuerpo) (3), Pistones del cáliper (4a), Pistones del cáliper (4b), Empaques del cáliper (5a), Empaques del cáliper (5b), Guardapolvo de un pasador del cáliper (6), Guardapolvo del segundo pasador (7), Purgador (8), Soporte del cáliper (12), Tope del pasador (11), Seguro del soporte (13) · Tornillos del soporte (15)
- **Pastillas** [pastillas]: Pastillas de freno (juego) (14a), Pastillas de freno (juego) (14b), Resorte de las pastillas (9), Pasador de las pastillas (10)

## Desarme
1. Tornillos del soporte. La XTZ no trae gato central: con la moto firme sobre un banco o un gato bajo el motor y la rueda delantera en el aire, afloja un poco el pasador de las pastillas y quita los dos tornillos del soporte a la barra.
2. (heredado)
3. Pasador de las pastillas. Termina de desenroscarlo: ya lo aflojaste en el paso 1, con el cáliper fijo. Es lo único que sostiene las pastillas.
4. Pastillas. Salen las dos. Si el material llega a la ranura o le queda cerca de 1 mm, cambia el juego completo.
5. Resorte de las pastillas. La lámina que las mantiene firmes. Hasta aquí llega un cambio de pastillas. Al armar: limpia y mete los pistones; tornillos del soporte del cáliper al torque del manual de servicio; bombea la manigueta hasta que quede firme.
6. Separar el cuerpo del soporte. El cuerpo del cáliper se desliza fuera de los pasadores del soporte. Esos pasadores van limpios y con grasa de silicona; el tope del pasador y el seguro del soporte, si están flojos o torcidos, van nuevos.
7. (heredado)
8. Pistones. Sácalos con aire comprimido a poca presión por la entrada del líquido, con un trapo y un taco de madera en el hueco de las pastillas, delante de los dos. Nunca con los dedos delante.
9. Empaques. Saca los sellos y guardapolvos de los dos pistones con un palillo de plástico, sin rayar las ranuras. El juego va siempre nuevo.
10. Purgador. Desenróscalo con cuidado: es de acero y el cáliper es de aluminio, así que la rosca se daña fácil: al armar, ciérralo sin forzar.
11. (heredado)
12. Disco. Sale al quitar sus seis tornillos. Al armar: tornillos con fijador y en cruz, todo al torque del manual de servicio; líquido nuevo del tipo de la tapa del depósito y purgar hasta que la manigueta quede firme.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Disco de freno** · cambia · taller · DISCO DE FRENO (IZQUIERDO) · 1 pieza · aprox.: porque
  - que: Una placa redonda de acero, atornillada al cubo de la rueda por el lado izquierdo. Gira siempre con la rueda.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Mide el grosor y mira si está torcido en cada cambio de pastillas (14). Cámbialo si baja del mínimo grabado en el disco o si está torcido (límite en el manual de servicio).
  - fallas: (heredado); (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 2, 14, 3, rueda · efectos: 0
- **2 · Tornillos del disco** · cambia · taller · TORNILLO · 6 piezas · aprox.: cuando
  - que: Los seis tornillos que unen el disco (1) al cubo de la rueda.
  - sirve: (heredado)
  - porque: Si están barridos van nuevos. Al armar: fijador de rosca, en cruz y con el torque del manual de servicio (aquí no hay dato).
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 1, rueda · efectos: 0
- **3 · Cáliper (cuerpo)** · repara · taller · CALIBRE COMPLETO (IZQUIERDO) · 1 pieza · aprox.: porque
  - que: La «pinza» del freno: un cuerpo de aluminio con dos cilindros adentro. En la XTZ 150 es flotante, va a la izquierda y tiene dos pistones.
  - sirve: Convierte la presión del líquido (liquido) en fuerza sobre las pastillas (14). Los pistones (4) empujan una pastilla y el cuerpo se corre en sus pasadores para jalar la otra.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 4, 5, 8, 14, 12, 11, 9, 10, 6, 7, manguera · efectos: 0
- **4 · Pistones del cáliper** · cambia · taller · PISTON COMPLETO PINZA · 1 pieza · aprox.: porque, cuando
  - que: Los dos cilindros cortos de metal que salen del cáliper y empujan la pastilla de su lado. El catálogo los vende juntos.
  - sirve: El líquido los empuja por detrás y ellos empujan la pastilla (14). Como suman mucha más área que el pistón de la bomba, multiplican la fuerza de tu mano.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); La pastilla del lado de los pistones se gasta más.
  - arrastra: (heredado)
  - conecta: 3, 5, 14 · efectos: 0
- **5 · Empaques del cáliper** · cambia · taller · JUEGO DE RETENES DE PINZA · 1 pieza · aprox.: porque
  - que: El juego de anillos de caucho de los dos pistones: un sello adentro y un guardapolvo afuera en cada uno.
  - sirve: (heredado)
  - porque: El caucho no se repara. Se cambia el juego completo, nunca se reutiliza.
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 4, 3 · efectos: 0
- **6 · Guardapolvo de un pasador del cáliper** · cambia · taller · FUNDA DE CALIBRE · 1 pieza · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 12, 3 · efectos: 0
- **7 · Guardapolvo del segundo pasador** · cambia · taller · FUNDA · 1 pieza · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: El caucho está roto.; El freno queda rozando.; (heredado)
  - arrastra: (heredado)
  - conecta: 12, 3 · efectos: 0
- **8 · Purgador** · cambia · taller · CJTO TORNILLO DE PURGA · 1 pieza · aprox.: porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Se usa en cada cambio de líquido: cada 2 años (manual del propietario). Ciérralo con suavidad y con el torque del manual de servicio: es fácil barrer la rosca.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3, manguera · efectos: 0
- **9 · Resorte de las pastillas** · cambia · taller · SOPORTE DE PASTILLAS · 1 pieza · aprox.: cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Va nuevo si está deformado o flojo; lo usual es cambiarlo con cada juego de pastillas. Fíjate que quede puesto como estaba.
  - cuando: (heredado)
  - fallas: edad: Pierde tensión.; humedad: Se oxida.; (heredado)
  - sintomas: (heredado); Chillido.; (heredado)
  - arrastra: (heredado)
  - conecta: 14, 3 · efectos: 0
- **10 · Pasador de las pastillas** · cambia · taller · PASADOR · 1 pieza · aprox.: porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); Ruido metálico.; Se le ven surcos.
  - arrastra: (heredado)
  - conecta: 14, 3 · efectos: 0
- **11 · Tope del pasador** · cambia · taller · TOPE · 1 pieza · aprox.: cuando
  - que: La pieza pequeña que va sobre un pasador, entre el soporte (12) y el cuerpo del cáliper (3).
  - sirve: Marca el tope del cáliper sobre su pasador para que deslice sin golpear.
  - porque: Si está flojo, deformado u oxidado, va nuevo: es barato.
  - cuando: Revísalo cuando separes el cuerpo del cáliper de su soporte.
  - fallas: desgaste: Se gasta o se oxida con el agua y el polvo.; maluso: Se deforma si se desarma a la fuerza.
  - sintomas: (heredado); (heredado)
  - arrastra: Tope oxidado o deformado → pastilla trabada → roce y calor.
  - conecta: 12, 3 · efectos: 0
- **12 · Soporte del cáliper** · repara · taller · SOPORTE · 1 pieza · aprox.: porque, cuando
  - que: Una pieza fundida que se atornilla a la barra izquierda. Sobre sus pasadores se desliza el cuerpo del cáliper (3).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: El cáliper no se desliza.; (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3, 15, 6, 7, barra · efectos: 0
- **13 · Seguro del soporte** · cambia · taller · RETEN · 1 pieza · aprox.: porque, cuando
  - que: El seguro pequeño que va en el soporte (12) del cáliper y retiene su pasador.
  - sirve: No deja que el pasador del soporte se salga ni vibre.
  - porque: Si quedó flojo o deformado, va nuevo: es barato.
  - cuando: Míralo cuando desarmes el soporte.
  - fallas: maluso: Se pierde o se deforma al desarmar sin cuidado.
  - sintomas: El cáliper suena o se mueve de más en el soporte.
  - arrastra: Seguro perdido → el pasador del soporte (12) se sale o vibra y el cáliper (3) golpea al frenar.
  - conecta: 12, 3 · efectos: 0
- **14 · Pastillas de freno (juego)** · cambia · taller · JUEGO DE COJIN DE FRENO · 1 pieza
  - que: El juego trae dos pastillas: placas de acero con un bloque de fricción pegado y ranuras que avisan el desgaste.
  - sirve: (heredado)
  - porque: Se cambia el juego completo, y conviene poner el resorte (9) nuevo (práctica de taller).
  - cuando: Revísalas cada 3.000 km (manual del propietario). Cámbialas cuando el material llegue a la ranura de desgaste o a cerca de 1 mm.
  - fallas: (heredado); (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 1, 4, 10, 9 · efectos: 0
- **15 · Tornillos del soporte del cáliper** · cambia · taller · TORNILLO · 2 piezas · aprox.: cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Si están barridos o dudosos, van nuevos. Al armar: con el torque del manual de servicio (aquí no hay dato).
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: Golpe o clic al frenar.; (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 12, barra · efectos: 0
- **barra · Barra izquierda de la suspensión** · repara · taller · Fig. 22 (horquilla delantera) · aprox.: porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 12, 15 · efectos: 0
- **rueda · Rueda delantera** ·  ·  · Fig. 25
  - que: (heredado)
  - sirve: — falta
  - porque: — falta
  - cuando: — falta
  - fallas: — falta
  - sintomas: — falta
  - arrastra: — falta
  - conecta: 1, 2 · efectos: 0
- **liquido · Líquido de frenos DOT 3 o DOT 4** · cambia · taller · Lámina 26 · plan de TallerYa · aprox.: porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3, 8, manguera · efectos: 0
- **manguera · Manguera del freno** · cambia · taller · Fig. 29 · HOSE, BRAKE 1 (bomba → cáliper), con dos pernos de unión y cuatro arandelas
  - que: (heredado)
  - sirve: (heredado)
  - porque: El caucho no se repara: si está agrietada o inflada, se cambia, con arandelas nuevas en los pernos de unión y el torque del manual de servicio. Después hay que purgar.
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 3, 8 · efectos: 0
- fichas con los textos principales heredados: 6, 7, 10, barra, liquido

## Cómo funciona
1. (heredado)
2. (heredado)
3. 3 · La presión viaja por el líquido. El líquido no se comprime: la presión llega al cáliper al instante y sus dos pistones, que suman más área que el de la bomba, multiplican tu fuerza (aprox.).
4. 4 · Los pistones empujan una pastilla. La presión saca los dos pistones del cáliper y estos pegan la pastilla de su lado contra el disco. El sello de cada pistón se tuerce un poquito: eso servirá al soltar.
5. (heredado)
6. (heredado)
7. 7 · Sueltas. La presión cae. El sello, que estaba torcido, regresa los pistones y las pastillas se despegan apenas del disco. Si un sello está viejo o un pistón sucio, ese pistón no regresa: el freno queda pegado y se calienta solo.

## Si falla
- **Pastillas que llegan al metal**: Pastillas de freno (juego): Se gastan y nadie revisa la ranura. → Disco de freno: La placa de acero raya el disco: ahora toca cambiar disco y pastillas. → Pistones del cáliper: Los pistones salieron de más para alcanzar el disco y se les pegó mugre. → Empaques del cáliper: Al meter los pistones para poner pastillas nuevas, la parte sucia raya el sello y aparece una fuga. Por eso se limpia antes de empujarlo.
- **Líquido y empaques de más de 2 años**: Líquido de frenos DOT 3 o DOT 4: Absorbió agua y hierve antes. → Pistones del cáliper: El agua oxida el pistón por dentro. → Empaques del cáliper: Los empaques, que conviene renovar al cambiar el líquido, se endurecen y ya no regresan el pistón. → Pastillas de freno (juego): La pastilla queda rozando, se calienta y se cristaliza.
- **Guardapolvo roto**: Guardapolvo de un pasador del cáliper: El caucho se raja y entra agua. → Soporte del cáliper: El pasador del soporte se oxida y se traba. → Cáliper (cuerpo): El cáliper deja de flotar. → Pastillas de freno (juego): Solo trabaja la pastilla de los pistones y se gasta sola. → Disco de freno: El disco se recalienta de un lado y se puede torcer.
- **Tornillos sin apretar después de montar la rueda**: Tornillos del soporte del cáliper: Quedan flojos. → Soporte del cáliper: El soporte se mueve y golpea al frenar. → Disco de freno: El cáliper muerde el disco: es lo más peligroso de la lámina.

## Cuándo
- Revisar pastillas: Cada 3.000 km. · Manual del propietario y garantía XTZ150 (español, Incolmotos Yamaha Colombia, rev. may-2025), 'Cuadro general de mantenimiento y engrase' pp. 6-4 a 6-6, fila 6 'Freno delantero' (comprobar cada 3.000 km); consultado el 29-nov-2026 Seguro
- Cambiar líquido de frenos: Cada 2 años. · Manual del propietario y garantía XTZ150 (español, Incolmotos Yamaha Colombia, rev. may-2025), copia entregada por el usuario, 'Cuadro general de mantenimiento y engrase' pp. 6-4 a 6-6 (columnas 1.000 / 3.000 / 6.000 / 9.000 / 12.000 / 15.000 km; desde los 18.000 km se repite desde la de 3.000), fila 9 'Líquido de freno (freno de disco)': cambiar cada 2 años; consultado el 15-nov-2026 Seguro

## Fuentes y certezas
- Seguro: Números, nombres y cantidad de piezas: catálogo de partes XTZ150 BBL1 (2019, Colombia), fig. 26 «Front brake caliper» (p. 31).
- Seguro: Cáliper izquierdo de dos pistones con soporte, tope y seguro; seis tornillos del disco (catálogo, fig. 26).
- Seguro: Pastillas: revisar cada 3.000 km; líquido de frenos: cada 2 años (manual del propietario XTZ150, cuadro de mantenimiento pp. 6-4 a 6-6).
- Aprox.: Proporciones del dibujo: adaptadas de otra lámina de freno de TallerYa; no se midió una pieza real.
- Aprox.: Torques y límites: sin dato (no hay manual de servicio de la XTZ150 en texto).

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `XTZ150.pdf` (manual de propietario, sin torques de chasis ni motor; 102 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 90 (impresa 13-1, 1 piezas), 94 (impresa 13-5, 2 piezas), 95 (impresa 13-6, 2 piezas), 96 (impresa 13-7, 1 piezas), 97 (impresa 13-8, 1 piezas), 100 (impresa 14-1, 1 piezas)
  claves buscadas: barra, cáliper, disco, empaques, freno, guardapolvo, líquido, manguera, pasador, pastillas, pistones, purgador, resorte, rueda, seguro, soporte, tornillos · para más: `buscar_manual.py xtz150-bbl1 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques (disco, soporte, purgador, pernos de unión) y límites de disco y pastillas: manual de servicio XTZ150.
- Tipo de líquido: el del depósito (DOT 3 o DOT 4); confirmar en la tapa.
