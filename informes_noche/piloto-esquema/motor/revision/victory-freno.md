<!-- json da91374ae88b -->
# Revisión rápida · victory-freno

Freno delantero · Victory One MP · catálogo victory-one fig. 30 · página `motor/victory-freno.html` · hermana `nkd-freno` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 4 avisos.
  - aviso: funciona[3]: «una pastilla», pero el catálogo trae 2 o más (¿«uno de los…» o plural?)
  - aviso: ficha 2.fallas: «una pastilla», pero el catálogo trae 2 o más (¿«uno de los…» o plural?)
  - aviso: ficha 7.sintomas: «Una pastilla», pero el catálogo trae 2 o más (¿«uno de los…» o plural?)
  - aviso: ficha disco.fallas: «una pastilla», pero el catálogo trae 2 o más (¿«uno de los…» o plural?)
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.93

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Freno delantero completo ×1 · 2 Pastillas de freno (juego) ×2 · 3 Tapones de los pasadores ×2 · 4 Pasadores del cáliper ×2 · 5 Tornillos del cáliper ×2 · 6 Bomba del freno ×1 · 7 Cáliper (completo) ×1 · 8 Manguera del freno ×1 · 9 Manigueta del freno ×1 · 10 Interruptor del freno ×1

## Grupos (nombre (id); tornillería aparte)
- **Bomba, manigueta e interruptor** [mando]: Bomba del freno (6), Manigueta del freno (9), Interruptor del freno (10)
- **Manguera** [manguera]: Manguera del freno (8)
- **Cáliper, pasadores y pastillas** [caliper]: Cáliper (completo) (7), Pasadores del cáliper (4a), Pasadores del cáliper (4b), Tapones de los pasadores (3a), Tapones de los pasadores (3b), Pastillas de freno (juego) (2a), Pastillas de freno (juego) (2b) · Tornillos del cáliper (5a, 5b)

## Desarme
1. Cáliper. Saca los dos tornillos del cáliper (5) que lo sujetan a la barra y sácalo con la manguera puesta, colgando sin estirarla. Con el cáliper fuera no aprietes la manigueta ni pises el pedal (freno combinado): sacarías el pistón.
2. Pastillas. Quita los tapones (3) y saca los pasadores (4): el cuerpo se separa y salen las dos pastillas (2). Por pares; limpia y empuja el pistón. Grasa de frenos en pasadores, nunca en pastillas. Al armar, bombea hasta sentir firme la manigueta.
3. Manguera. Si cambias manguera o bomba. Trapo sobre la pintura; abre el depósito (dos tornillos) y saca el líquido con jeringa. Afloja las uniones de las dos puntas y saca sus arandelas de cobre (van nuevas). Sácala de sus guías sin doblarla.
4. (heredado)
5. Manigueta. Si le llega la guaya del freno combinado, desengánchala; saca el perno del pivote y la manigueta. Al armar: grasa en el pivote y que regrese sola.
6. Bomba. Afloja la abrazadera y saca la bomba. Al armar: depósito nivelado, líquido DOT 3 o DOT 4 nuevo, purgar y probar los frenos con la moto quieta antes de rodar.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **2 · Pastillas de freno (juego)** · cambia · taller · Pastas freno del · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Míralas en cada servicio. Cámbialas cuando desaparezca la ranura indicadora de desgaste (manual del propietario, p. 33).
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 7, disco · efectos: 0
- **3 · Tapones de los pasadores** · reutiliza · facil · Tapon · 2 piezas · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Dos tapones que cubren la cabeza de los pasadores (4) en el cuerpo del cáliper (7).
  - sirve: No dejan entrar agua ni barro a los pasadores, que si se oxidan traban las pastillas.
  - porque: Se reutilizan si no están rotos ni flojos; si se perdió uno, ponlo nuevo: sin él, el pasador se oxida.
  - cuando: Revísalos en cada cambio de pastillas.
  - fallas: desgaste: Se endurecen o se pierden al desarmar.
  - sintomas: Pasadores con óxido o barro al desarmar.; Falta un tapón a la vista.
  - arrastra: Tapón perdido → entra agua → el pasador (4) se oxida → el freno queda pegado.
  - conecta: 4, 7 · efectos: 0
- **4 · Pasadores del cáliper** · reutiliza · facil · Pin · 2 piezas · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Dos pines de acero sobre los que se desliza el cuerpo del cáliper (7).
  - sirve: Dejan que el cáliper flote: al frenar se corre y prensa el disco con las dos pastillas (2).
  - porque: Se reutilizan si están lisos y rectos: límpialos y ponles grasa de frenos (nunca grasa común). Con óxido picado, escalón o torcidos, van nuevos.
  - cuando: Revísalos y engrásalos en cada cambio de pastillas.
  - fallas: desgaste: Se oxidan o se rayan y las pastillas dejan de deslizar.; maluso: Sin grasa de frenos, o con grasa común que se seca.
  - sintomas: El freno queda pegado o suelta despacio.; Las pastillas se gastan disparejas o chillan.
  - arrastra: Pasador oxidado → el cáliper no desliza → frena solo la pastilla del pistón y se gasta dispareja.
  - conecta: 2, 3, 7 · efectos: 0
- **5 · Tornillos del cáliper** · reutiliza · facil · Tornillo 8×25 · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos tornillos con brida que sujetan el cáliper (7) a la barra derecha de la suspensión.
  - sirve: Aguantan todo el esfuerzo de frenado: el cáliper quiere girar con el disco y ellos lo detienen.
  - porque: Se reutilizan si la rosca y la brida están sanas. Al armar: limpios y con el apriete del manual de servicio Auteco (aquí no hay dato); si traían fijador de rosca, ponlo nuevo.
  - cuando: Revísalos cada vez que saques el cáliper o cambies las pastillas.
  - fallas: maluso: Dejarlos flojos o sin el apriete del manual: el cáliper se mueve y puede soltarse.; desgaste: Rosca dañada por apretar y soltar muchas veces.
  - sintomas: Golpeteo o ruido metálico al frenar.; El cáliper se mueve con la mano.
  - arrastra: Tornillo flojo → el cáliper vibra y se tuerce → las pastillas frenan solo de un lado.
  - conecta: 7 · efectos: 0
- **6 · Bomba del freno** · cambia · taller · Bomba freno delantero · 1 pieza · también en el kit ref. 1 (freno delantero completo, XGE56010A0B03) · aprox.: que, sirve, sintomas, fallas, cuando
  - que: El cilindro del freno en el manubrio: un cuerpo de aluminio con su depósito de líquido arriba y un pistón pequeño adentro.
  - sirve: (heredado)
  - porque: El catálogo la vende entera, sin juego de reparación aparte. Si pierde líquido o la manigueta se va al fondo, va completa y después se purga. Pídela con el código del catálogo: hay bombas parecidas que no calzan.
  - cuando: Mira el nivel del depósito en cada servicio. Revisa sus copas con cada cambio del líquido (20.000 km o 2 años), o antes si hay fuga.
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 9, 10, 8, liquido · efectos: 0
- **7 · Cáliper (completo)** · repara · taller · Caliper delantero · 1 pieza · también en el kit ref. 1 (freno delantero completo, XGE56010A0B03) · aprox.: sirve, sintomas, fallas, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); humedad: Si los pasadores se oxidan, el cuerpo deja de deslizarse y trabaja solo la pastilla del pistón.
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 2, 8, 5, disco, barra · efectos: 0
- **8 · Manguera del freno** · cambia · taller · Manguera freno delantero · 1 pieza · también en el kit ref. 1 (freno delantero completo, XGE56010A0B03) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tubo de caucho reforzado que va de la bomba (6) al cáliper (7). Cada punta lleva un ojo con su tornillo de unión y dos arandelas de cobre (vienen con la manguera).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Revísala en cada servicio y con cada cambio del líquido (20.000 km o 2 años); cámbiala cada 4 años (aprox.: práctica de taller).
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 6, 7 · efectos: 0
- **9 · Manigueta del freno** · cambia · facil · Leva freno delantero · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Mírala después de cualquier caída y engrasa el pivote con cada cambio del líquido (20.000 km o 2 años), o antes si la sientes dura.
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 6, 10 · efectos: 0
- **10 · Interruptor del freno** · cambia · facil · Switch freno delantero · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 9, 6 · efectos: 0
- **barra · Barra derecha de la suspensión** · repara · taller · Otra lámina (suspensión delantera) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 7 · efectos: 0
- **disco · Disco de freno** · cambia · taller · Fig. otra figura (rueda delantera) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Si está por debajo de 3 mm de grosor (manual del propietario, p. 34) o torcido, va nuevo, con pastillas nuevas.
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 2, 7 · efectos: 0
- **liquido · Líquido de frenos DOT 3 o DOT 4** · cambia · taller · Otra lámina · líquido del sistema · aprox.: sirve, sintomas, porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: Es DOT 3 o DOT 4 y se cambia cada 20.000 km o cada 2 años, aunque la moto ruede poco.
  - cuando: Cámbialo cada 20.000 km o cada 2 años, lo que llegue primero (manual del propietario, p. 34). No mezcles tipos: rellena con el que dice la tapa.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); El líquido se ve oscuro en el depósito.
  - arrastra: (heredado)
  - conecta: 6, 8, 7 · efectos: 0
- fichas con los textos principales heredados: 7, 10, barra

## Cómo funciona
1. (heredado)
2. 2 · Aprietas la manigueta derecha. Es una palanca: con poco esfuerzo empuja un pistón pequeño dentro de la bomba. El pedal trasero también lo hace, por la guaya del freno combinado.
3. (heredado)
4. (heredado)
5. 5 · El cáliper flota y jala la otra. El cuerpo del cáliper se desliza sobre pasadores: al empujar, se corre al otro lado y trae la otra pastilla, y el disco queda prensado por los dos lados. Con los pasadores oxidados, frena solo la del pistón.
6. (heredado)
7. (heredado)

## Si falla
- **Líquido sin cambiar**: Líquido de frenos DOT 3 o DOT 4: Absorbió agua y hierve antes. → Cáliper (completo): El agua oxida el pistón y los sellos se endurecen: el freno queda pegado. → Pastillas de freno (juego): Las pastillas quedan rozando y se gastan solas. → Disco de freno: El disco se recalienta y se puede torcer.
- **Arandelas de cobre reutilizadas**: Manguera del freno: Las arandelas de cobre de las uniones de la manguera se reutilizan: la unión queda sin sellar. → Manguera del freno: Sale líquido por la punta de la manguera y entra aire. → Bomba del freno: Con aire en el sistema, la bomba empuja burbujas: la manigueta se va al fondo y casi no frena.
- **Tapón perdido**: Tapones de los pasadores: Se pierde un tapón y entra agua. → Pasadores del cáliper: El pasador se oxida y la pastilla ya no desliza. → Pastillas de freno (juego): La pastilla queda rozando y se gasta sola. → Disco de freno: El disco se recalienta y la moto se siente frenada.

## Cuándo
- Pastillas: revisar el desgaste: A los 500 km y luego cada 5.000 km; cámbialas cuando desaparezca la ranura indicadora de desgaste. · Manual de garantía y mantenimiento Victory ONE MP (Auteco, sep. 2025), tabla p. 41; indicador en el manual del propietario p. 33. Seguro
- Líquido de frenos: cambiar: Cada 20.000 km o cada 2 años, lo que llegue primero; solo DOT 3 o DOT 4, sin mezclar marcas. · Manual de garantía y mantenimiento Victory ONE MP (Auteco, sep. 2025), tabla p. 42; tipo de líquido en el manual del propietario p. 34. Seguro
- Disco: revisar el espesor: En cada cambio de pastillas; con menos de 3 mm va nuevo. · Manual del propietario Victory One MP, p. 34. Seguro
- Manguera del freno: revisar: En cada servicio: grietas, abultamientos o humedad en las uniones. · Práctica de taller. Práctica de taller

## Fuentes y certezas
- Seguro: Números, nombres, códigos y cantidades: catálogo de partes Victory One MP 2026 (Auteco), fig. 30 «Bomba de freno - cáliper delantero» (p. 36).
- Seguro: Plazos de pastillas y líquido: Manual de garantía y mantenimiento Victory ONE MP (Auteco, sep. 2025), tabla pp. 41-42.
- Seguro: Líquido DOT 3 o DOT 4, indicador de las pastillas y disco de 3 mm mínimo: manual del propietario Victory One MP, pp. 33-34.
- Seguro: Cáliper en el lado derecho: vista derecha del manual del propietario Victory One MP (p. 18).
- Aprox.: Vista desde el lado derecho (bomba arriba en el manubrio, cáliper abajo en la barra); proporciones a ojo.
- Aprox.: Bomba, cáliper y pastillas adaptados de otra lámina de freno de TallerYa (bomba de manubrio y cáliper flotante).
- Aprox.: Contenido del kit ref. 1: por el plano (la llave abarca bomba, manguera y cáliper).
- Aprox.: Pasadores (4) y tapones (3): el catálogo solo dice «PIN» y «TAPÓN»; su función es por el plano.
- Aprox.: Orden del desarme, fallas y síntomas: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `victory-one-mp-colombia-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 79 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 32 (impresa -, 4 piezas), 34 (impresa -, 4 piezas), 40 (impresa -, 4 piezas), 42 (impresa -, 4 piezas), 56 (impresa -, 4 piezas), 60 (impresa -, 3 piezas)
  claves buscadas: barra, bomba, cáliper, disco, freno, interruptor, líquido, manguera, manigueta, pasadores, pastillas, tapones, tornillos, victory · para más: `buscar_manual.py victory-one "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques de los tornillos del cáliper y de las uniones de la manguera: sin dato; confirmar con el manual de servicio Auteco.
- Contenido exacto del kit ref. 1 y si trae la manigueta y el interruptor: confirmar con Auteco.
- Función exacta de los pines 4 y tapones 3 (pasadores deslizantes, por el plano): confirmar con la pieza.
- La guaya del freno combinado que llega del pedal va en otra figura; su ajuste (manual del propietario p. 35) no se dibuja aquí.
- Sin 3D propio para bomba y cáliper (solo el pasador, de la biblioteca).
