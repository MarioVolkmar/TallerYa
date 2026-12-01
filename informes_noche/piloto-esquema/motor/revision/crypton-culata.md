<!-- json a1528f14337c -->
# Revisión rápida · crypton-culata

Culata y cilindro · Yamaha Crypton FI 115 · catálogo crypton-bf24 fig. 1 · página `motor/crypton-culata.html` · hermana `cb125f-culata` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 0 avisos.
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Culata ×1 · 2 Guía de válvula ×2 · 3 Seguro de la guía ×2 · 4 Tapón de la culata ×1 · 5 Junta del tapón ×1 · 6 Espárrago del escape ×2 · 7 Tapa de la culata ×1 · 8 Tornillo de la tapa ×2 · 9 Arandela sello ×2 · 10 Empaque de la tapa ×1 · 11 Tuerca de la culata ×4 · 12 Bujía ×1 · 13 Empaque de la culata ×1 · 14 Pasador guía ×2 · 15 Tornillo allen de la culata ×2 · 16 Cilindro ×1 · 17 Empaque de la base del cilindro ×1

## Grupos (nombre (id); tornillería aparte)
- **Bujía** [bujia]: Bujía (12)
- **Tapa de la culata** [tapa]: Tapa de la culata (7), Empaque de la tapa (10) · Tornillos de la tapa (8) · Arandelas sello (9)
- **Culata** [culata]: Culata (1), Empaque de la culata (13), Pasador guía (14), Guía de válvula (2), Seguro de la guía (3), Junta del tapón (5) · Tuercas de la culata (11) · Tornillos allen (15) · Espárragos del escape (6) · Tapón de la culata (4)
- **Cilindro** [cilindro]: Cilindro (16), Empaque de la base del cilindro (17)

## Desarme
1. Bujía. Con el motor frío, quita el capuchón y saca la bujía (12) con la llave de bujías. Al armar: NGK CR6HSA · 0,6–0,7 mm · rosca a mano y 12,5 N·m.
2. Tapa de la culata. En frío, quita los dos tornillos (8) con sus arandelas sello (9) y levanta la tapa (7). Al armar: empaque (10) y arandelas sanos (si están duros o aplastados, nuevos) y tornillos al torque del manual de servicio.
3. Tuercas de la culata. Pon el PMS de compresión (marca del volante por su mirilla y la del piñón, alineadas), saca el tensor, suelta el piñón y amarra la cadena (fig. 4). Afloja los 2 tornillos allen (15) y luego las 4 tuercas (11) en cruz, en 2-3 pasadas.
4. Culata. Quita el escape (fig. 7) y la admisión; saca la culata (1) derecha por los espárragos, sin palanca en las aletas, pasando la cadena por su túnel; tapa la boca del cilindro con un trapo. El empaque (13) va nuevo siempre; guarda los dos pasadores (14).
5. En el banco. Solo en el taller: primero salen el árbol de levas, los balancines y las válvulas (fig. 3 y 4); las guías (2) se sacan con extractor y la culata calentada a 100 °C. El tapón (4) sale solo si gotea, y lleva junta (5) nueva.
6. Cilindro. Con el pistón al fondo, saca el cilindro (16) por los espárragos sujetando el pistón; guarda sus 2 pasadores (fig. del cárter) y tapa el cárter con un trapo. Al armar: empaque de la base (17) nuevo, puntas de los aros repartidas y aceite en la pared.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Culata** · repara · taller · CULATA DE CILINDRO COMPLETA · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: El bloque de aluminio con aletas que cierra el cilindro (16) por la punta (en la Crypton el cilindro va casi acostado, mirando hacia adelante): abajo forma la cámara donde se quema la mezcla y adentro lleva las válvulas, el árbol de levas y los balancines.
  - sirve: (heredado)
  - porque: Una cara torcida se rectifica y una rosca de bujía dañada lleva inserto; si un asiento está picado o la culata rajada, va nueva (el manual de taller, p. 4-24, la pide nueva si el ancho del asiento pasa de 1,6 mm). Abrirla es trabajo de taller.
  - cuando: Holgura de válvulas a los 5.000 km y luego cada 4.000 km, en frío y en el taller.
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 16, 13, 12, 7 · efectos: 0
- **2 · Guía de válvula** · cambia · taller · GUIA DE VALVULA 1 · 2 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: Uno de los dos tubitos metidos a presión en la culata (1), uno por válvula: por dentro corre el vástago.
  - sirve: Centra la válvula para que asiente derecha y, con el sello del vástago (fig. 3), no deja pasar aceite hacia la cámara.
  - porque: Se mide la holgura con el vástago: admisión 0,010–0,037 mm (límite 0,080) y escape 0,025–0,052 mm (límite 0,100). Si pasa, guía nueva con extractor y la culata a 100 °C; después se repasa el asiento.
  - cuando: Se revisa cuando se abre la culata por humo o por pérdida de compresión.
  - fallas: desgaste: Con los km se agranda por dentro: la válvula baila y no asienta bien.; (heredado)
  - sintomas: Humo azul al arrancar o al soltar el acelerador.; Bujía con aceite.; Ruido de válvulas.
  - arrastra: Guía gastada → la válvula baila → no asienta → pierde compresión.
  - conecta: 1, 3 · efectos: 0
- **3 · Seguro de la guía** · cambia · taller · SEGURO · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo de presión que lleva cada guía (2) por fuera.
  - sirve: Hace de tope: la guía entra hasta el seguro y queda a la altura correcta en la culata (1).
  - porque: Va nuevo con cada guía nueva; es barato y un seguro abierto deja la guía mal puesta.
  - cuando: (heredado)
  - fallas: maluso: Se deforma si se saca la guía sin el extractor.
  - sintomas: No da síntomas propios: se ve al cambiar las guías.
  - arrastra: — falta
  - conecta: 2, 1 · efectos: 0
- **4 · Tapón de la culata** · reutiliza · media · CERROJO, REBORDE HUECO PROFUND · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un tornillo de cabeza con brida que cierra un agujero roscado de la culata (1), cerca de la bujía.
  - sirve: Tapa ese agujero para que no salga aceite ni entre mugre.
  - porque: El tapón se reutiliza si la rosca está sana; lo que se cambia es la junta. Apriétalo con la mano y un toque de llave, sin pasarte.
  - cuando: Solo si gotea o cuando se abre la culata.
  - fallas: maluso: Apretarlo de más daña la rosca de aluminio.; edad: La junta (5) se endurece y deja sudar aceite.
  - sintomas: Mancha de aceite en la culata, junto al tapón.
  - arrastra: — falta
  - conecta: 1, 5 · efectos: 0
- **5 · Junta del tapón** · cambia · media · JUNTA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La junta plana que va debajo del tapón (4) de la culata.
  - sirve: Sella el tapón contra la culata (1).
  - porque: Va nueva cada vez que se saca el tapón: una junta aplastada ya no sella.
  - cuando: Cada vez que se saca el tapón.
  - fallas: edad: Se aplasta y se endurece con el calor.
  - sintomas: Aceite alrededor del tapón.
  - arrastra: — falta
  - conecta: 4 · efectos: 0
- **6 · Espárrago del escape** · reutiliza · media · PERNO DE PUNTAL · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos tornillos sin cabeza enroscados en la culata (1), abajo, en la boca del escape.
  - sirve: Sostienen el tubo de escape con sus tuercas (fig. 7).
  - porque: Se dejan puestos si están sanos. Si uno se revienta, se saca con extractor y va nuevo; con penetrante y paciencia, para no dañar la rosca de la culata.
  - cuando: Se revisan cuando se quita el escape.
  - fallas: calor: El calor del escape los oxida y se pegan.; maluso: Apretar las tuercas de más los revienta.
  - sintomas: Ruido de tiros por la unión del escape.; Escape flojo que vibra.
  - arrastra: Espárrago reventado → el escape queda flojo → tiros y ruido.
  - conecta: 1 · efectos: 0
- **7 · Tapa de la culata** · reutiliza · media · TAPA CULATA DE CILINDRO 1 · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: La tapa de aluminio que cierra la culata (1) por delante, encima de los balancines y de las tuercas; va con dos tornillos (8).
  - sirve: Guarda el aceite que lubrica las levas y los balancines y deja revisar la holgura de válvulas al quitarla.
  - porque: La tapa dura toda la vida si no se golpea; lo que se cambia es el empaque o las arandelas sello. Al armar, superficies limpias y sin silicona de más.
  - cuando: Se quita para revisar la holgura de válvulas: a los 5.000 km y luego cada 4.000 km.
  - fallas: edad: El empaque (10) se endurece y deja salir aceite.; maluso: Tornillos apretados de más tuercen la tapa.
  - sintomas: Aceite por el borde de la tapa.; Aceite en los tornillos.
  - arrastra: Tapa mal apretada → empaque que no sella → aceite por fuera del motor.
  - conecta: 1, 8, 10 · efectos: 0
- **8 · Tornillo de la tapa** · reutiliza · media · CERROJO, REBORDE HUECO PROFUND · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos tornillos que sujetan la tapa (7) de la culata, cada uno con su arandela sello (9).
  - sirve: Aprietan la tapa contra la culata.
  - porque: Se reutilizan si la rosca está sana. Al armar: torque del manual de servicio, parejo en los dos.
  - cuando: Cada vez que se quita la tapa.
  - fallas: maluso: Si se aprietan de más, barren la rosca de la culata o aplastan la arandela.
  - sintomas: Aceite en la cabeza de los tornillos.
  - arrastra: — falta
  - conecta: 7, 9 · efectos: 0
- **9 · Arandela sello** · cambia · media · ARANDELA SELLO · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela con caucho que va debajo de cada tornillo (8) de la tapa.
  - sirve: Sella el paso del tornillo para que no salga aceite.
  - porque: Si está dura, rajada o aplastada, va nueva; son baratas y se cambian con el empaque.
  - cuando: Cuando se quita la tapa, si está dura o aplastada.
  - fallas: edad: El caucho se endurece con el calor y deja de sellar.
  - sintomas: Aceite alrededor de los tornillos de la tapa.
  - arrastra: — falta
  - conecta: 8, 7 · efectos: 0
- **10 · Empaque de la tapa** · cambia · media · EMPAQUE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El cordón de caucho con la forma del borde de la tapa (7).
  - sirve: Sella la tapa contra la culata (1).
  - porque: Si está duro, roto o aplastado, va nuevo. Al armar, bien metido en su ranura.
  - cuando: Cada vez que se quita la tapa, se revisa.
  - fallas: edad: Con el calor se endurece y se encoge.; maluso: Mal puesto en la ranura, queda pellizcado y gotea.
  - sintomas: Aceite por el borde de la tapa.
  - arrastra: — falta
  - conecta: 7, 1 · efectos: 0
- **11 · Tuerca de la culata** · reutiliza · taller · TUERCA · 4 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una de las cuatro tuercas que aprietan la culata (1) contra el cilindro (16), en los espárragos que salen del cárter; quedan debajo de la tapa (7).
  - sirve: Aprietan la culata, el empaque (13) y el cilindro contra el cárter.
  - porque: Se reutilizan si la rosca está sana. Al armar: en cruz, en dos o tres pasadas, en frío y con el torque del manual de servicio.
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 1, 16, 15 · efectos: 0
- **12 · Bujía** · cambia · facil · BUJIA (NGK CR6HSA) · 1 pieza · aprox.: sirve, sintomas, fallas
  - que: (heredado)
  - sirve: (heredado)
  - porque: Se limpia y se calibra en cada servicio desde los 3.000 km y va nueva cada 6.000 km: NGK CR6HSA, 0,6–0,7 mm, 12,5 N·m. Ponla y sácala con el motor frío.
  - cuando: Limpiar y calibrar en cada servicio; cambiar cada 6.000 km.
  - fallas: desgaste: Los electrodos se gastan y la separación pasa de 0,7 mm.; (heredado)
  - sintomas: Prende mal en frío.; Tironea al acelerar.; Gasta más gasolina.
  - arrastra: (heredado)
  - conecta: 1 · efectos: 0
- **13 · Empaque de la culata** · cambia · taller · JUNTA, DE CULATA 1 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La lámina metálica que va entre la culata (1) y el cilindro (16).
  - sirve: Sella la cámara de combustión y los pasos de aceite entre las dos piezas.
  - porque: Va nueva cada vez que se abre la culata: una usada ya quedó aplastada y no vuelve a sellar.
  - cuando: Cada vez que se abre la culata.
  - fallas: (heredado); maluso: Tuercas sin orden o reutilizarla la dejan sin sellar.
  - sintomas: Pierde compresión y fuerza.; Aceite o tiros por la unión de la culata.
  - arrastra: Empaque quemado → pierde compresión → cuesta prender.
  - conecta: 1, 16, 14 · efectos: 0
- **14 · Pasador guía** · reutiliza · taller · PASADOR DE CLAVIJA · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos casquillos huecos que entran a la vez en el cilindro (16) y en la culata (1).
  - sirve: Centran la culata sobre el cilindro para que el empaque (13) quede parejo.
  - porque: Se reutilizan; no se arma sin ellos. Si uno se pega en la culata, sale con alicate y penetrante, sin rayar la cara.
  - cuando: Se revisan cada vez que se abre la culata.
  - fallas: maluso: Se pierden al desarmar o caen al cárter.
  - sintomas: No da síntomas propios: si falta uno, la culata queda corrida y el empaque se sopla.
  - arrastra: — falta
  - conecta: 1, 16, 13 · efectos: 0
- **15 · Tornillo allen de la culata** · reutiliza · taller · TORNILLO ALLEN · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los dos tornillos allen que unen la culata (1) y el cilindro (16) con el cárter, aparte de las cuatro tuercas.
  - sirve: Completan el apriete del lado donde no llegan las tuercas (11).
  - porque: Se reutilizan si la rosca y el allen están sanos. Al desarmar salen antes que las tuercas; al armar van después, con el torque del manual de servicio.
  - cuando: (heredado)
  - fallas: maluso: Apretarlos antes que las tuercas tuerce la culata.
  - sintomas: Aceite por la unión de la culata de ese lado.
  - arrastra: — falta
  - conecta: 1, 16, 11 · efectos: 0
- **16 · Cilindro** · repara · taller · CILINDRO · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El bloque de aluminio con aletas donde va y viene el pistón (en la Crypton va casi acostado); al lado lleva el túnel de la cadena de distribución.
  - sirve: Guía al pistón y sus aros, aguanta la presión de la explosión y pasa el calor al aire por sus aletas.
  - porque: Se mide con el pistón: juego de 0,020–0,035 mm y límite de 0,15 mm. Si pasa el límite, el taller cambia el pistón o rectifica con pistón de sobremedida (otra figura del catálogo).
  - cuando: Se abre por humo azul, gasto de aceite o pérdida de compresión.
  - fallas: desgaste: La pared se gasta con los km y queda ovalada.; maluso: Sin aceite o con filtro de aire roto, se raya.; calor: Un recalentamiento pega el pistón y raya la pared.
  - sintomas: Humo azul y gasto de aceite.; Pierde fuerza y le cuesta prender.; Golpeteo del pistón en frío.
  - arrastra: Filtro de aire roto → polvo en la pared → humo azul y gasto de aceite.
  - conecta: 1, 13, 17 · efectos: 0
- **17 · Empaque de la base del cilindro** · cambia · taller · JUNTA, DE CILINDRO · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El empaque de papel que va entre el cilindro (16) y el cárter.
  - sirve: Sella la base del cilindro para que no salga aceite.
  - porque: Va nuevo cada vez que se saca el cilindro; las caras se limpian sin rayarlas.
  - cuando: Cada vez que se saca el cilindro.
  - fallas: edad: Se endurece y se rompe con el calor.; maluso: Reutilizarlo, o tuercas sin orden, lo dejan sin sellar.
  - sintomas: Aceite en la base del cilindro.
  - arrastra: — falta
  - conecta: 16 · efectos: 0

## Cómo funciona
1. 1 · Admisión (0–180°, ideal). El pistón baja. La leva empuja su balancín y este abre la válvula de admisión: entra al cilindro (16) el aire con la gasolina del inyector.
2. (heredado)
3. (heredado)
4. (heredado)
5. (heredado)
6. 6 · Enfriamiento por aire. Las aletas de la culata (1) y del cilindro (16) pasan el calor al aire que llega al andar. Con la moto quieta y prendida mucho rato, o con las aletas tapadas de barro, se recalienta.

## Si falla
- **Bujía vieja**: Bujía: Los electrodos se gastan y la separación pasa de 0,7 mm: la chispa sale débil. → Culata: La mezcla mal quemada deja hollín en la cámara; el hollín se pone al rojo y el motor cascabelea. → Empaque de la culata: El cascabeleo sube la presión y el calor, y el empaque se puede quemar.
- **Recalentamiento**: Cilindro: Aletas tapadas de barro o aceite bajo: el motor se enfría peor. → Culata: La culata se recalienta y se tuerce. → Empaque de la culata: El empaque deja de sellar: pierde compresión y sale aceite.
- **Holgura de válvulas sin revisar**: Tapa de la culata: Nadie quita la tapa a revisar la holgura: la válvula se va quedando sin juego. → Culata: La válvula ya no cierra del todo: el asiento se quema y pierde compresión. → Cilindro: La compresión se escapa del cilindro por la válvula: cuesta prender y la moto pierde fuerza.

## Cuándo
- Bujía: Limpiar y calibrar en cada servicio desde los 3.000 km; cambiar cada 6.000 km. · manual del propietario Crypton FI (T115FL-5), cuadro de mantenimiento (p. 40) y bujía (p. 47, impresa 7-10): NGK CR6HSA, 0,6–0,7 mm, 12,5 N·m Seguro
- Holgura de válvulas: A los 5.000 km y luego cada 4.000 km, en frío y en el taller. · manual del propietario Crypton FI (T115FL-5), cuadro de mantenimiento (p. 40), fila «Comprobar holgura de las válvulas» Seguro

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha Crypton FI 115 (BF24, Colombia), fig. 1 «Culata de cilindro».
- Seguro: Bujía NGK CR6HSA, 0,6–0,7 mm y 12,5 N·m; bujía cada 6.000 km y holgura de válvulas a los 5.000 y luego cada 4.000 km: manual del propietario Crypton FI (T115FL-5) (p. 40 y 47).
- Seguro: Holgura vástago-guía (admisión 0,010–0,037 mm, límite 0,080; escape 0,025–0,052 mm, límite 0,100) y culata a 100 °C para cambiar guías: manual de taller Crypton FI 115, p. 4-22. Juego pistón-cilindro 0,020–0,035 mm, límite 0,15 mm: p. 4-31.
- Aprox.: Dibujo simplificado de tres cuartos, girado ~80° como va en la moto (cilindro casi acostado, culata hacia adelante); las piezas comunes se ven de frente. La tapa, las tuercas y el empaque de la tapa van encima de la culata; armadas, las tuercas no se ven.
- Aprox.: Qué agujero cierra el tapón (4) y dónde van los tornillos allen (15): por el plano, sin confirmar en el manual.
- Aprox.: Fallas, síntomas y decisiones: práctica de taller. Torques de la culata, los allen y la tapa: sin dato (no están en las páginas del manual de taller de la carpeta).

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-propietario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 97 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 40 (impresa -, 3 piezas), 48 (impresa 5-7, 3 piezas), 70 (impresa 7-33, 3 piezas), 71 (impresa 7-34, 3 piezas), 76 (impresa 8-3, 3 piezas), 78 (impresa 9-1, 3 piezas)
- `manual-taller-crypton-fi-115.pdf` (manual de servicio; 199 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 12 (impresa 4-29, 4 piezas), 101 (impresa 6-22, 3 piezas), 191 (impresa -, 5 piezas), 192 (impresa 8-2, 5 piezas), 194 (impresa 8-4, 3 piezas), 195 (impresa 8-5, 3 piezas)
- `manual-usuario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 101 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 49 (impresa 6-11, 3 piezas), 50 (impresa 6-12, 3 piezas), 52 (impresa 6-14, 3 piezas), 58 (impresa 6-20, 3 piezas), 70 (impresa 6-32, 4 piezas), 75 (impresa 7-3, 4 piezas)
  claves buscadas: arandela, bujía, cilindro, crypton, culata, empaque, espárrago, junta, pasador, seguro, tapón, tornillo, tuerca, válvula · para más: `buscar_manual.py crypton-bf24 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques de las tuercas de la culata (11), los tornillos allen (15) y los de la tapa (8): el extracto del manual de taller empieza en 4-18 y no trae «Culata».
- Qué agujero cierra el tapón (4) de la culata: el catálogo no lo dice.
- Holgura de válvulas en mm: no está en las páginas del manual de la carpeta.
- Cadenas «arrastra» de las fichas 10 y 14 (empaque duro → aceite bajo; pasador que falta → empaque soplado).
