<!-- json 402df700827e -->
# Revisión rápida · cb125f-freno

Freno delantero · Honda CB 125F · catálogo honda-cb125f fig. F10 · página `motor/cb125f-freno.html`

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 3 avisos.
  - aviso: armado transparente: 1·1b y 10·10b muy juntos (2.9 px de radio); solo se ven al tocar la pieza
  - aviso: funciona[1]: «un pistón», pero el catálogo trae 2 o más (¿«uno de los…» o plural?)
  - aviso: fuentes.seguro[1]: «(catálogo)» suena a nota interna: di cuál («manual del propietario, pág. N») o déjalo en Fuentes
- Medición: Bloqueantes: ninguno · Medible APRUEBA (faltan las notas a ojo 1-5 y 7: --ojo) · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Sellos del pistón (juego) ×2 · 2 Pastillas de freno (juego) ×1 · 3 Purgador ×1 · 4 Tapa del purgador ×1 · 5 Pistón del cáliper ×2 · 6 Resorte de las pastillas ×1 · 7 Buje del pasador ×1 · 8 Guardapolvo del pasador ×1 · 9 Tapón del pasador ×2 · 10 Pasador de las pastillas ×2 · 11 Cáliper (cuerpo) ×1 · 12 Soporte del cáliper ×1 · 13 Tornillos del soporte ×2

## Grupos (nombre (id); tornillería aparte)
- **Cáliper** [caliper]: Cáliper (cuerpo) (11), Soporte del cáliper (12), Guardapolvo del pasador (8), Buje del pasador (7), Purgador (3), Tapa del purgador (4), Pistón del cáliper (5a), Pistón del cáliper (5b), Sellos del pistón (juego) (1a), Sellos del pistón (juego) (1b) · Tornillos del soporte (13)
- **Pastillas** [pastillas]: Pastillas de freno (juego) (2a), Pastillas de freno (juego) (2b), Resorte de las pastillas (6), Pasador de las pastillas (10), Tapón del pasador (9), Pasador de las pastillas (10b), Tapón del pasador (9b)

## Desarme
1. Tornillos del soporte. Rueda delantera al aire con elevador o soporte bajo el chasis (el gato central no la levanta) y freno frío. Cubre pintura y plásticos: el líquido de frenos los daña. Afloja los dos tornillos que sujetan el soporte a la barra.
2. Sacar el cáliper. Sale con su soporte, deslizándolo fuera del disco. Para cambiar pastillas no sueltes la manguera: déjala colgando sin estirarla. No aprietes la manigueta con el cáliper afuera: los pistones se salen.
3. Tapones de los pasadores. Desenrosca los dos con la herramienta que calce en su cabeza. Guárdalos donde no se pierdan.
4. Pasadores de las pastillas. Saca los dos: sostienen las pastillas y, al salir el segundo, caen. Si alguno está oxidado o doblado, va nuevo.
5. Pastillas. Salen las dos. Mira el indicador de desgaste: si una llegó a él, cambia las dos (manual del propietario). Al armar: limpia los pistones antes de empujarlos, despacio y vigilando el depósito: el líquido daña la pintura.
6. Resorte de las pastillas. Las mantiene firmes para que no traqueteen. Al armar, va en la misma posición.
7. Separar el cuerpo del soporte. El cuerpo del cáliper se desliza fuera de los pasadores del soporte. Para desarmar los pistones, antes drena el líquido en un recipiente (no se reutiliza) y suelta el racor.
8. Guardapolvo y buje. Protegen el pasador del soporte para que el cáliper flote. Si el caucho está roto o duro, va nuevo. Al armar: grasa de silicona en el pasador.
9. Purgador. Quita la tapa y desenróscalo con cuidado: es de acero y el cáliper de aluminio. Si está pegado, no lo fuerces.
10. Pistones. Sácalos con aire comprimido a poca presión por la entrada del líquido, cáliper sujeto, trapo grueso delante y gafas. Nunca los dedos: salen con fuerza. Si están picados o rayados, van nuevos.
11. Sellos. Sácalos con un palillo de plástico, sin rayar la ranura. Van siempre nuevos. Al armar: líquido DOT3 o DOT4 de envase sellado, purgar y probar la manigueta antes de rodar.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Sellos del pistón (juego)** · cambia · taller · SEAL SET, PISTON · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos juegos de cauchos, uno por pistón (5): el sello va en la ranura del cáliper y el guardapolvo afuera.
  - sirve: El sello no deja salir el líquido y, al soltar el freno, jala el pistón (5) de vuelta: se tuerce un poquito al frenar y regresa. El guardapolvo no deja entrar agua ni mugre.
  - porque: El caucho no se repara. Se cambian siempre los dos, nunca se reutilizan.
  - cuando: Van nuevos cada vez que abras el cáliper. Revísalos al cambiar el líquido, cada 2 años (manual del propietario), o antes si hay fuga o el freno no suelta.
  - fallas: edad: Se endurecen con los años y el calor: pierden elasticidad y ya no regresan el pistón.; maluso: Se hinchan y se dañan con un líquido equivocado (DOT 5, aceite, gasolina usada para «lavar»).; humedad: Si el guardapolvo se rompe, entra agua y el pistón se oxida.
  - sintomas: El freno queda pegado o la rueda se calienta.; Fuga de líquido en el cáliper.; La manigueta se va al fondo (entró aire).
  - arrastra: Sello endurecido → el pistón (5) no regresa y las pastillas rozan el disco.
  - conecta: 5, 11 · efectos: 0
- **2 · Pastillas de freno (juego)** · cambia · taller · PAD SET, FR. · 1 pieza · aprox.: sirve, fallas, porque
  - que: Dos placas de acero con un bloque de material de fricción pegado. Tienen una ranura en el centro que avisa el desgaste.
  - sirve: Son las que rozan el disco. Se gastan a propósito para que el disco dure.
  - porque: Se cambia el juego completo, siempre, cuando la ranura casi desaparece.
  - cuando: Revísalas antes de rodar y en cada servicio (manual del propietario). Cámbialas cuando una llegue al indicador de desgaste, siempre el juego completo.
  - fallas: desgaste: Cada frenada las gasta. En Medellín se gastan más rápido por las lomas, el trancón y frenar solo con el delantero.; calor: Con calor sostenido se cristalizan: la cara queda brillante, chillan y frenan menos.; maluso: Aceite, grasa o líquido de frenos las contaminan. Una pastilla untada no se recupera.; desgaste: Si llegan al metal, el acero raya el disco.
  - sintomas: La ranura del centro ya casi no se ve.; Chillido metálico o raspado al frenar.; Frena menos y tienes que apretar más.; El nivel del depósito baja poco a poco.
  - arrastra: Pastillas al metal → rayan el disco.; Pastillas untadas → frenas menos y toca cambiarlas.
  - conecta: 5, 10, 6 · efectos: 0
- **3 · Purgador** · cambia · taller · SCREW, BLEEDER · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: Un tornillo hueco en la parte alta del cáliper (11), con una tapita de caucho.
  - sirve: Por ahí sale el aire y el líquido viejo cuando cambias el líquido o purgas.
  - porque: Si está pegado, barrido o tapado, va uno nuevo.
  - cuando: Se usa en cada cambio de líquido: cada 2 años, con DOT3 o DOT4 (manual del propietario Honda).
  - fallas: maluso: Se parte o barre la rosca del cáliper si lo aprietas de más.; humedad: Sin tapita entran agua y mugre, el agujero se tapa y el purgador se pega por óxido.
  - sintomas: Gotas de líquido en el purgador.; No deja purgar (está tapado).; La manigueta sigue esponjosa después de purgar.
  - arrastra: Purgador tapado → no sale el aire y la manigueta queda esponjosa.
  - conecta: 11 · efectos: 0
- **4 · Tapa del purgador** · cambia · facil · CAP, BLEEDER · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El capuchón de caucho que tapa la punta del purgador (3).
  - sirve: Evita que entren agua y mugre por el agujero del purgador; si se tapa, no podrás purgar.
  - porque: Cuesta poco: si está partido o falta, va uno nuevo.
  - cuando: Míralo cada vez que purgues el freno.
  - fallas: sol: El sol y el calor lo resecan y se parte.; perdida: Se pierde al purgar y nadie lo vuelve a poner.
  - sintomas: Purgador oxidado o tapado.; Cuesta purgar el freno.
  - arrastra: Sin tapa → el purgador (3) se oxida y se pega.
  - conecta: 3 · efectos: 0
- **5 · Pistón del cáliper** · cambia · taller · PISTON · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un cilindro metálico, hueco por delante, que vive dentro del cáliper (11). Este cáliper lleva dos, uno al lado del otro.
  - sirve: El líquido los empuja por detrás y ellos empujan la pastilla (2). Juntos tienen mucha más área que el pistón de la bomba: así multiplican la fuerza de tu mano.
  - porque: Si está picado o rayado no sella y va uno nuevo.
  - cuando: Revísalos cada vez que abras el cáliper o cambies el líquido (cada 2 años, manual). Antes de meterlos para poner pastillas nuevas, límpiales la parte que queda afuera.
  - fallas: humedad: El agua del líquido viejo lo pica por dentro (corrosión).; desgaste: Con pastillas muy gastadas sale de más y se le pega mugre. Al meterlo para poner pastillas nuevas, esa parte sucia raya el sello (1).; calor: El calor de un freno pegado lo dilata y empeora el problema.
  - sintomas: El freno no suelta del todo.; Fuga de líquido detrás de la pastilla.; La pastilla del lado del pistón se gasta más.
  - arrastra: Pistón sucio o picado → rompe el sello (1) y el cáliper bota líquido.
  - conecta: 11, 1, 2 · efectos: 0
- **6 · Resorte de las pastillas** · cambia · taller · SPRING, PAD · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una lámina de acero doblada que hace de resorte sobre las pastillas (2).
  - sirve: Las mantiene firmes contra el pasador para que no traqueteen ni vibren.
  - porque: Si perdió tensión o está oxidado, cámbialo; es barato.
  - cuando: En cada cambio de pastillas.
  - fallas: edad: Pierde tensión.; humedad: Se oxida.; maluso: Se monta al revés al cambiar pastillas.
  - sintomas: Traqueteo en los huecos o en el empedrado.; Chillido.; Pastillas gastadas en cuña.
  - arrastra: Resorte flojo → las pastillas (2) traquetean y se gastan en cuña.
  - conecta: 2, 11 · efectos: 0
- **7 · Buje del pasador** · reutiliza · taller · BUSH B · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un buje que va dentro del guardapolvo (8), sobre el pasador del soporte (12).
  - sirve: Deja que el cáliper (11) se deslice suave y sin juego sobre el pasador.
  - porque: Si está liso y sin juego se reutiliza con grasa de silicona; si está gastado o trabado, va nuevo.
  - cuando: Revísalo cada vez que separes el cáliper del soporte.
  - fallas: oxido: Sin grasa y con agua, se oxida y se traba.
  - sintomas: El cáliper traquetea.; Una pastilla se gasta más que la otra.
  - arrastra: Buje trabado → el cáliper no flota y frena una sola pastilla (2).
  - conecta: 8, 12, 11 · efectos: 0
- **8 · Guardapolvo del pasador** · cambia · taller · BOOT B, BUSH · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un fuelle de caucho entre el cuerpo del cáliper (11) y uno de los pasadores del soporte (12).
  - sirve: Protege el pasador para que el cáliper siga deslizándose (flotando) sin oxidarse.
  - porque: Si está rajado o suelto, cámbialo; con el caucho roto el pasador se oxida.
  - cuando: Míralo en cada cambio de pastillas.
  - fallas: edad: El caucho se reseca y se raja.; calor: El calor del freno lo endurece.; maluso: Se hincha con grasa común (no de frenos) o se sale de su sitio si lo montas mal.
  - sintomas: El caucho está rajado o fuera de su sitio.; Con el cáliper desmontado, el pasador del soporte no se mueve con la mano.; Las pastillas se gastan disparejo.
  - arrastra: Guardapolvo roto → entra agua, el pasador del soporte (12) se oxida y el cáliper deja de flotar.
  - conecta: 12, 11 · efectos: 0
- **9 · Tapón del pasador** · reutiliza · facil · PLUG, PIN · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un tapón roscado que cierra la punta del pasador (10) de las pastillas.
  - sirve: Evita que el pasador se salga y le entre mugre.
  - porque: Se reutiliza si la ranura está sana; si falta o está barrido, va uno nuevo.
  - cuando: Cada vez que cambies pastillas.
  - fallas: perdida: Se pierde al cambiar pastillas.; rosca: Se barre la ranura si se usa el destornillador equivocado.
  - sintomas: Falta el tapón.; El pasador está sucio u oxidado.
  - arrastra: Sin tapón → el pasador (10) se oxida y las pastillas (2) no se deslizan.
  - conecta: 10 · efectos: 0
- **10 · Pasador de las pastillas** · cambia · taller · PIN, HANGER · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una varilla de acero que atraviesa el cáliper (11) y las orejas de las pastillas (2).
  - sirve: Sostiene las pastillas y las deja deslizarse hacia el disco y de regreso.
  - porque: Si está oxidado, doblado o con surcos, cámbialo.
  - cuando: Límpialo en cada cambio de pastillas. Déjalo sin grasa o con muy poca grasa especial: la grasa común junta polvo.
  - fallas: humedad: Se oxida y las pastillas no deslizan.; desgaste: Las orejas de las pastillas le hacen surcos con la vibración.; golpe: Se dobla si lo sacas a golpes.
  - sintomas: Una pastilla no se despega del disco.; Ruido metálico.; Se le ven surcos.
  - arrastra: Pasador oxidado → una pastilla queda pegada al disco y se calienta.
  - conecta: 2, 9, 11 · efectos: 0
- **11 · Cáliper (cuerpo)** · repara · taller · CALIPER SUB ASSY., R. FR. · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: La «pinza» del freno: un cuerpo de aluminio con dos cilindros adentro. En la CB 125F es flotante y de dos pistones, uno al lado del otro.
  - sirve: Convierte la presión del líquido en fuerza sobre las pastillas (2). Los pistones (5) empujan una pastilla y el cuerpo se corre en sus pasadores para jalar la otra.
  - porque: El cuerpo se limpia y se le cambian los sellos (1) y el líquido. Solo se cambia entero si el cilindro está picado.
  - cuando: Límpialo y revísalo en cada cambio de pastillas. Los sellos de adentro se renuevan cada 2 años con el líquido (manual del propietario), o antes si hay fuga o el freno queda pegado.
  - fallas: humedad: El líquido viejo trae agua: oxida el cilindro y el pistón por dentro y el pistón se pega.; edad: Los sellos se endurecen con los años y el calor: aparecen fugas o el pistón no regresa.; humedad: Si los pasadores se oxidan, el cuerpo deja de flotar y solo trabaja una pastilla.; maluso: La rosca del purgador se daña si lo aprietas de más. La hidrolavadora a presión directa también lo daña.
  - sintomas: La rueda queda frenada o caliente después de rodar.; Olor a quemado después de frenar.; Una pastilla se gasta mucho más que la otra.; Manchas de líquido alrededor, o el nivel del depósito baja sin que las pastillas estén gastadas.
  - arrastra: Cáliper que no flota → una sola pastilla se gasta y el disco se recalienta de un lado.; Cilindro oxidado → el pistón (5) se pega y el freno queda arrastrando.
  - conecta: 5, 1, 3, 2, 10, 12, 8 · efectos: 0
- **12 · Soporte del cáliper** · repara · taller · BRACKET SUB ASSY., R. FR. · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una pieza fundida que se atornilla a la barra. En sus dos pasadores se desliza el cuerpo del cáliper (11).
  - sirve: Aguanta la fuerza del frenado y deja flotar el cáliper para que las dos pastillas aprieten parejo.
  - porque: Si los pasadores solo están sucios, se limpian y engrasan. Si está doblado o los pasadores están picados, se cambia.
  - cuando: Revisa los pasadores en cada cambio de pastillas: límpialos y engrásalos con grasa de silicona para frenos.
  - fallas: humedad: Los pasadores se oxidan si el guardapolvo está roto.; golpe: Se dobla en una caída o con un golpe en la rueda.; maluso: Las roscas se dañan si aprietas de más los tornillos (13).
  - sintomas: El cáliper no se desliza.; Pastillas gastadas en cuña.; El freno roza aunque los sellos sean nuevos.
  - arrastra: Pasadores oxidados → el cáliper (11) deja de flotar y una sola pastilla trabaja.
  - conecta: 11, 13, 8 · efectos: 0
- **13 · Tornillos del soporte** · cambia · taller · BOLT, FLANGE, 8X25 · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos tornillos que fijan el soporte (12) a las orejas de la barra.
  - sirve: Aguantan toda la fuerza del frenado de la rueda delantera. Son de seguridad.
  - porque: Si están barridos o dudosos, van nuevos, con el torque y el fijador que indique el manual de servicio.
  - cuando: Revisa el apriete después de cualquier trabajo en la rueda o en los frenos.
  - fallas: maluso: Quedan flojos si después de montar la rueda no los aprietas con torquímetro.; maluso: Se barren si aprietas de más; sin fijador se aflojan con la vibración.
  - sintomas: Golpe o clic al frenar.; El cáliper se mueve con la mano.; Marcas del cáliper en el rin o en el disco.
  - arrastra: Tornillo flojo → el soporte (12) golpea al frenar y el cáliper puede morder el disco.
  - conecta: 12 · efectos: 0

## Cómo funciona
1. 1 · En reposo. La rueda gira y el disco gira con ella. Las pastillas quedan casi tocando el disco, a una fracción de milímetro (aquí el espacio está exagerado para que se vea).
2. 2 · Aprietas la manigueta derecha. La manigueta es una palanca: con poco esfuerzo empuja un pistón pequeño dentro de la bomba, en el manubrio.
3. 3 · La presión viaja por el líquido. El líquido no se comprime: la presión llega al cáliper al instante, y sus dos pistones, con mucha más área que el de la bomba, multiplican tu fuerza (aprox.).
4. 4 · Los pistones empujan una pastilla. La presión saca los dos pistones (en el corte ves uno) y pegan la pastilla de su lado contra el disco. Cada sello se tuerce un poquito: eso servirá al soltar.
5. 5 · El cáliper flota y jala la otra. El cuerpo del cáliper se desliza sobre pasadores: al empujar, se corre al otro lado y trae la otra pastilla, y el disco queda prensado por los dos lados. Si los pasadores están oxidados, frena una sola pastilla.
6. 6 · Fricción: el movimiento se vuelve calor. Las pastillas frenan el disco y la rueda. En una bajada larga el disco se calienta tanto que no se puede tocar. El líquido viejo, con agua, hierve antes y la manigueta se vuelve esponjosa.
7. 7 · Sueltas. La presión cae. El sello, que estaba torcido, regresa el pistón y las pastillas se despegan apenas del disco. Si el sello está viejo o el pistón sucio, el pistón no regresa: el freno queda pegado y se calienta solo.

## Si falla
- **Pastillas que llegan al metal**: Pastillas de freno (juego): Se gastan y nadie mira el indicador de desgaste. → Pastillas de freno (juego): La placa de acero raya el disco: ahora toca cambiar disco y pastillas. → Pistón del cáliper: Los pistones salieron de más para alcanzar el disco y se les pegó mugre. → Sellos del pistón (juego): Al meterlos para poner pastillas nuevas, la parte sucia raya el sello y aparece una fuga. Por eso se limpian antes de empujarlos.
- **Líquido de más de 2 años**: Pistón del cáliper: El líquido viejo tiene agua y pica los pistones. → Sellos del pistón (juego): El pistón picado rompe el sello: fuga y freno que no suelta. → Pastillas de freno (juego): La pastilla queda rozando, se recalienta y se cristaliza: frena menos.
- **Pasador del soporte seco**: Guardapolvo del pasador: El guardapolvo roto deja entrar agua y polvo. → Buje del pasador: El buje se oxida y el cáliper deja de flotar. → Pastillas de freno (juego): Frena una sola pastilla: se gasta dispareja y la moto frena menos.

## Cuándo
- Líquido de frenos: cambiar: Cada 2 años, aunque la moto ruede poco: el líquido absorbe agua. Usa DOT3 o DOT4 de envase sellado. Si no tienes experiencia purgando, hazlo en el taller (el manual lo pide así). · Manual del propietario Honda CB125F (español), cuadro de mantenimiento (págs. impresas 35-36), fila «Líquido de frenos»: 2 años; pág. 55: DOT3 o DOT4. Seguro
- Pastillas y nivel del líquido: revisar: Antes de rodar y en cada servicio. Cambia las dos pastillas del cáliper cuando una llegue al indicador de desgaste; si el nivel baja de la marca LOWER, revísalas. · Manual del propietario Honda CB125F (español), págs. impresas 40, 64 y 65: inspección previa, nivel del líquido y pastillas delanteras. Seguro

## Fuentes y certezas
- Seguro: Números, nombres y cantidad de piezas: catálogo de partes Honda CB 125F, figura F-10 «Front brake caliper», columna GLH125SH (versión con disco; sin las piezas Nissin).
- Seguro: Cáliper flotante de dos pistones, con soporte, un guardapolvo y un buje de pasador (catálogo).
- Seguro: Líquido DOT3 o DOT4, cambio cada 2 años, nivel sobre la marca LOWER y pastillas hasta el indicador de desgaste: manual del propietario, págs. impresas 40, 55, 64 y 65.
- Aprox.: Dibujo propio de TallerYa, adaptado del cáliper de otra lámina del esquema: vista de lado, proporciones aproximadas.
- Aprox.: Se dibujan uno de los dos pasadores y uno de los dos tapones; el catálogo trae 2 de cada uno.
- Aprox.: El disco y la barra son contexto (el disco está en la fig. F-11-3 de la rueda).
- Aprox.: Torques: el manual que tenemos es el del propietario y no los trae («manual de servicio»).

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-cb125f.pdf` (manual de propietario, sin torques de chasis ni motor; 122 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 3 (impresa -, 3 piezas), 24 (impresa -, 3 piezas), 99 (impresa -, 2 piezas), 100 (impresa -, 2 piezas), 107 (impresa -, 2 piezas), 117 (impresa -, 2 piezas)
- `manual-usuario-cb125f.pdf` (manual de propietario, sin torques de chasis ni motor; 123 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 94 (impresa -, 2 piezas), 96 (impresa -, 2 piezas), 98 (impresa -, 2 piezas), 99 (impresa -, 2 piezas), 106 (impresa -, 2 piezas), 116 (impresa -, 2 piezas)
  claves buscadas: cáliper, freno, guardapolvo, pasador, pastillas, pistón, purgador, resorte, sellos, soporte, tapón, tornillos · para más: `buscar_manual.py honda-cb125f "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques de los tornillos del soporte, del purgador y del tapón: falta el manual de servicio Honda (el PDF «manual-cb125f» es el del propietario).
- Fila «Pastillas y nivel» sin tarea en garaje/intervalos/honda_cb_125f.json.
- Sin 3D propio (con3d vacío): el cáliper de dos pistones no se modeló.
- Catálogo Honda extraído a mano con un script: extraer_catalogo.py no lee el formato Honda.
- Revisión UX: en transparente, 6 y 9 quedan a 3,9 px (solo al tocar la pieza).
- Revisión UX: el «cat» muestra el nombre del catálogo en inglés (así en todas las láminas).
