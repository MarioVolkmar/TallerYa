<!-- json c84a86811a62 -->
# Revisión rápida · discover-freno

Freno delantero · Discover 125 · catálogo discover125 fig. 34 · página `motor/discover-freno.html` · hermana `libero-freno` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 3 avisos.
  - aviso: armado transparente: 6·6b y 9·9a muy juntos (6.2 px de radio); solo se ven al tocar la pieza
  - aviso: ficha 5: dificultad «facil», pero para llegar hay que drenar aceite o quitar una tapa (paso ≤ 8): «taller»
  - aviso: ficha barra.porque: «retenedor», pero las fichas usan «sellos»: ¿la misma pieza con otro nombre?
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Caliper Delantero ×1 · 2 Tornillos del soporte del cáliper ×2 · 3 Resorte de las pastillas ×1 · 4 Purgador ×1 · 5 Capuchón del purgador ×1 · 6 Pastillas de freno (juego) ×1 · 7 Guardapolvo del pasador ×1 · 8 Guardapolvo del segundo pasador ×1 · 9 Sellos del pistón (juego) ×1 · 10 Kit Empaquetadura ×1 · 11 Soporte del cáliper ×1 · 12 Cáliper (cuerpo) ×1

## Grupos (nombre (id); tornillería aparte)
- **Cáliper y pastillas** [cáliper]: Cáliper (cuerpo) (12), Sellos del pistón (juego) (9a), Sellos del pistón (juego) (9b), Cáliper (cuerpo) (12p), Guardapolvo del pasador (7), Guardapolvo del segundo pasador (8), Purgador (4), Capuchón del purgador (5), Soporte del cáliper (11), Pastillas de freno (juego) (6a), Pastillas de freno (juego) (6b), Resorte de las pastillas (3) · Tornillos del soporte (2)

## Desarme
1. Tornillos del soporte. Con la moto firme en el gato central, saca los dos tornillos que sujetan el soporte a la barra.
2. (heredado)
3. Pastillas. Saca los dos pasadores que las cruzan (vienen con el cáliper ref. 1) y saca las pastillas. Si la ranura casi desapareció, cambia el juego. Al armar: limpia el pistón, mételo y bombea hasta que la manigueta quede firme.
4. Resorte. Saca el resorte (3) de las pastillas; las mantiene firmes para que no traqueteen. Hasta aquí llega un cambio de pastillas normal. Al armar: tornillos del soporte al torque del manual de servicio.
5. (heredado)
6. Guardapolvos de los pasadores del soporte. Son cauchos que los protegen del agua y del polvo. Si están rotos, el pasador se oxida.
7. Pistón y sellos. Con el purgador cerrado, saca el pistón con aire a poca presión por la entrada de la manguera, con un trapo delante y sin los dedos enfrente. Saca los sellos (9) con un palillo de plástico: van nuevos.
8. Purgador. Quita el capuchón (5) y desenrosca el purgador (4) con cuidado: es de acero y el cáliper es de aluminio, así que la rosca se daña fácil si aprietas de más. Al armar: DOT 3 o DOT 4 sellado, purga y prueba el freno quieto.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **2 · Tornillos del soporte del cáliper** · cambia · taller · Tornillo 8x30 · 2 piezas · también en el kit ref. 1 (Caliper delantero completo, DG151089) · aprox.: sirve, sintomas, fallas, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: Golpe o clic al frenar.; (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 11, barra · efectos: 0
- **3 · Resorte de las pastillas** · cambia · taller · Resorte Pasta Freno · 1 pieza · también en el kit ref. 1 (Caliper delantero completo, DG151089) · también en el kit ref. 10 (Kit empaquetadura, DJ191023) · aprox.: sirve, sintomas, fallas, cuando
  - que: Una lámina de acero doblada que hace de resorte sobre las pastillas (6); viene también en el kit ref. 10.
  - sirve: Las mantiene firmes contra los dos pasadores que las cruzan para que no traqueteen ni vibren.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: edad: Pierde tensión.; humedad: Se oxida.; (heredado)
  - sintomas: (heredado); Chillido.; (heredado)
  - arrastra: (heredado)
  - conecta: 6, 12 · efectos: 0
- **4 · Purgador** · cambia · taller · Tornillo de Sangrado · 1 pieza · también en el kit ref. 1 (Caliper delantero completo, DG151089) · también en el kit ref. 10 (Kit empaquetadura, DJ191023) · aprox.: sirve, sintomas, fallas, porque
  - que: Un tornillo hueco en la parte alta del cáliper (12), tapado con el capuchón (5).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Se usa en cada cambio de líquido (30.000 km o cada 2 años) y en cada purga. Al cerrarlo, no lo aprietes de más.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 12, manguera · efectos: 0
- **5 · Capuchón del purgador** · cambia · facil · Capuchón Tornillo de Sangrado · 1 pieza · también en el kit ref. 1 (Caliper delantero completo, DG151089) · también en el kit ref. 10 (Kit empaquetadura, DJ191023) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tapita de caucho que cubre la punta del purgador (4).
  - sirve: Que no entren agua ni mugre al purgador.
  - porque: Es barata; sin ella el purgador se tapa y se oxida.
  - cuando: Mírala en cada cambio de pastillas.
  - fallas: perdida: Se cae al purgar y nadie la vuelve a poner.
  - sintomas: Falta y la punta del purgador está oxidada.; El purgador no abre.
  - arrastra: — falta
- **6 · Pastillas de freno (juego)** · cambia · taller · Pastas Freno Delantero · 1 pieza · también en el kit ref. 1 (Caliper delantero completo, DG151089) · aprox.: sirve, fallas
  - que: El juego trae dos pastillas: placas de acero con un bloque de fricción pegado y ranuras que avisan el desgaste.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Míralas en cada servicio; el manual las cambia a los 15.000 km, o antes si la ranura casi desapareció.
  - fallas: (heredado); (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 3 · efectos: 0
- **7 · Guardapolvo del pasador** · cambia · taller · Guardapolvo · 1 pieza · también en el kit ref. 1 (Caliper delantero completo, DG151089) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: Roto, entra agua: el pasador se oxida y el cáliper deja de flotar.
  - conecta: 11, 12 · efectos: 0
- **8 · Guardapolvo del segundo pasador** · cambia · taller · Guardapolvo · 1 pieza · también en el kit ref. 1 (Caliper delantero completo, DG151089) · también en el kit ref. 10 (Kit empaquetadura, DJ191023) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El fuelle de caucho del otro pasador deslizante del soporte (11); también viene en el kit ref. 10.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: El caucho está roto.; El freno queda rozando.; (heredado)
  - arrastra: Si falta, el pasador se traba y la pastilla del pistón se gasta sola.
  - conecta: 11, 12 · efectos: 0
- **9 · Sellos del pistón (juego)** · cambia · taller · Kit Retenes Caliper · 1 pieza · también en el kit ref. 1 (Caliper delantero completo, DG151089) · aprox.: sirve, sintomas, fallas, porque
  - que: Dos anillos de caucho: el sello del pistón (adentro) y el guardapolvo del pistón (afuera). El catálogo los vende juntos como un solo juego.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Cámbialos siempre que abras el cáliper y junto con el líquido: a los 30.000 km o cada 2 años, lo que llegue primero (lo que pide el manual para el líquido, p. 25).
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 12 · efectos: 0
- **11 · Soporte del cáliper** · repara · taller · Soporte Caliper · 1 pieza · también en el kit ref. 1 (Caliper delantero completo, DG151089) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una pieza fundida que se atornilla a la barra con dos tornillos (2). En sus dos pasadores se desliza el cuerpo del cáliper (12) y en ella se apoyan las pastillas (6).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: El cáliper no se desliza.; (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 12, 2, 7, 8, barra · efectos: 0
- **12 · Cáliper (cuerpo)** · repara · taller · Caliper · 1 pieza · también en el kit ref. 1 (Caliper delantero completo, DG151089) · aprox.: sirve, sintomas, fallas, porque
  - que: La «pinza» del freno: un cuerpo de aluminio con un cilindro adentro. Es flotante y de un solo pistón; el pistón (en el despiece sale aparte con este mismo número) viene en el kit ref. 10, y los dos pasadores de las pastillas, con el cáliper completo ref. 1.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Límpialo y revísalo en cada cambio de pastillas. Los sellos se cambian siempre que lo abras y cuando cambies el líquido (30.000 km o cada 2 años).
  - fallas: (heredado); (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 9, 4, 6, 11, 3, 7, 8, manguera · efectos: 0
- **barra · Barra derecha de la suspensión** · repara · taller · Fig. 22 (horquilla delantera) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: edad: Si el retenedor de la barra (su sello de aceite) bota aceite, el aceite baja por la barra y puede caer en el disco y las pastillas (6).
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 11, 2 · efectos: 0
- **rueda · Rueda delantera** ·  ·  · Fig. 25
  - que: El rin donde va atornillado el disco (fig. 32).
  - sirve: — falta
  - porque: — falta
  - cuando: — falta
  - fallas: — falta
  - sintomas: — falta
  - arrastra: — falta
- **liquido · Líquido de frenos DOT 3 o DOT 4** · cambia · taller · Fig. 29 · plan de TallerYa · aprox.: sirve, sintomas, porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: Es DOT 3 o DOT 4 (lo que diga la tapa del depósito) y se cambia por tiempo además de por kilómetros, porque absorbe agua aunque la moto no ruede.
  - cuando: Revisa el nivel en la mirilla (sobre MIN); cámbialo a los 30.000 km o cada 2 años, lo que llegue primero (manual, p. 25). No mezcles tipos y rellena solo de envase sellado.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 12, 4, manguera · efectos: 0
- **manguera · Manguera del freno** · cambia · taller · Fig. 29 · manguera de la bomba al cáliper, con pernos de unión y arandelas · aprox.: sirve, sintomas, fallas
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Revísala en cada servicio (fig. 33): sin grietas, sin bombas y sin fugas en los pernos de unión.
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 12, 4 · efectos: 0
- fichas con los textos principales heredados: 2, 7, barra

## Cómo funciona
1. (heredado)
2. (heredado)
3. (heredado)
4. (heredado)
5. (heredado)
6. (heredado)
7. (heredado)

## Si falla
- **Pastillas que llegan al metal**: Pastillas de freno (juego): Se gastan y nadie revisa la ranura. → Rueda delantera: La placa de acero raya el disco (fig. 32): ahora toca cambiar disco y pastillas. → Cáliper (cuerpo): Dentro del cáliper, el pistón sale de más y se le pega mugre. → Sellos del pistón (juego): Al meter el pistón para poner pastillas nuevas, la parte sucia raya el sello y aparece una fuga. Por eso se limpia antes de empujarlo.
- **Líquido y empaques de más de 2 años**: Líquido de frenos DOT 3 o DOT 4: Absorbió agua y hierve antes. → Cáliper (cuerpo): El agua oxida por dentro el pistón del cáliper. → Sellos del pistón (juego): Los sellos, que conviene cambiar junto con el líquido, se endurecen y ya no regresan el pistón. → Pastillas de freno (juego): La pastilla queda rozando, se calienta y se cristaliza.
- **Guardapolvo roto**: Guardapolvo del pasador: El caucho se raja y entra agua. → Soporte del cáliper: El pasador del soporte se oxida y se traba. → Cáliper (cuerpo): El cáliper deja de flotar. → Pastillas de freno (juego): Solo trabaja la pastilla del pistón y se gasta sola. → Rueda delantera: El disco se recalienta de un lado y se puede torcer.
- **Tornillos sin apretar después de montar la rueda**: Tornillos del soporte del cáliper: Quedan flojos. → Soporte del cáliper: El soporte se mueve y golpea al frenar. → Rueda delantera: El cáliper muerde el disco: es lo más peligroso de la lámina.

## Cuándo
- Pastillas del freno delantero: Míralas en cada servicio (cada 5.000 km); cámbialas a los 15.000 km o antes si la ranura casi desaparece. · Owner's Manual Bajaj Discover 125 (versión india), copia entregada por el usuario, cuadro 'Periodic Maintenance & Lubrication Chart' pp. 30-31 del PDF, fila 22 'Brake lining or pad' (reemplazar en los servicios de 15.000 y 30.000 km); consultado el 29-nov-2026 Seguro
- Líquido de frenos: Nivel sobre MIN en cada servicio; cámbialo a los 30.000 km o cada 2 años, lo que llegue primero (DOT 3 o DOT 4). · Owner's Manual Bajaj Discover 125 (versión india), copia entregada por el usuario, cuadro 'Periodic Maintenance & Lubrication Chart' (1.er servicio 500–750 km, 2.º 4.500–5.000, 3.º 9.500–10.000 y luego cada 5.000 km), fila 23 'Brake fluid' (R a los 30.000 km); consultado el 14-nov-2026 Seguro

## Fuentes y certezas
- Seguro: Números, nombres, códigos y cantidades: catálogo de partes Discover 125 UG (Auteco, 2020), fig. 34 «Caliper delantero» (p. 50). Contenido de los kits 9 (sello y guardapolvo del pistón) y 10 (aislante, guardapolvo, capuchón, pistón, purgador y resorte): recuadros del plano.
- Seguro: Líquido DOT 3 o DOT 4 de envase sellado, nivel sobre la marca MIN de la mirilla (p. 25); pastillas: cambiar a los 15.000 km; líquido: cambiar a los 30.000 km (cuadro de mantenimiento, pp. 30-31): Owner's Manual Discover 125 (versión india, no la colombiana).
- Aprox.: Dibujo propio de TallerYa, adaptado de otro cáliper flotante de un pistón del piloto: proporciones aproximadas.
- Aprox.: Las pastillas van colgadas de dos pasadores que cruzan el cuerpo del cáliper: el plano de la fig. 34 los dibuja sin número (vienen con el cáliper completo, ref. 1). No hay grapas.
- Aprox.: Torques, espesor mínimo del disco y límite de las pastillas: no están en el manual del propietario («manual de servicio»).

## Páginas del manual que aplican (para la mecánica: lee solo estas)
  claves buscadas: barra, capuchón, cáliper, discover, freno, guardapolvo, líquido, manguera, pastillas, purgador, resorte, rueda, sellos, soporte, tornillos · para más: `buscar_manual.py discover125 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques del soporte, del purgador y espesor mínimo de pastillas y disco: manual de servicio de la marca (no está en la carpeta).
- CBS: confirmar si el pedal trasero también aplica este freno; si sí, una línea en «Cómo funciona» paso 2.
