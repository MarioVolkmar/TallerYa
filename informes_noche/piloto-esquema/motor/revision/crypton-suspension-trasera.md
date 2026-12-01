<!-- json 1993a020e3ed -->
# Revisión rápida · crypton-suspension-trasera

Suspensión trasera: brazo y amortiguadores · catálogo crypton-bf24 fig. 19 · página `motor/crypton-suspension-trasera.html` · hermana `cb125f-suspension-trasera` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 1 avisos.
  - aviso: armado transparente: 4·4 y 7·7 muy juntos (3.1 px de radio); solo se ven al tocar la pieza
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Brazo trasero ×1 · 2 Bujes del brazo ×2 · 3 Protector de la cadena ×1 · 4 Eje del brazo ×1 · 5 Arandela de empuje ×1 · 6 Arandela de la tuerca ×1 · 7 Tuerca del eje del brazo ×1 · 8 Caja de la cadena ×1 · 9 Tornillos de la caja ×2 · 10 Amortiguadores traseros ×2 · 11 Tornillos de arriba del amortiguador ×2 · 12 Tornillos de abajo del amortiguador ×2

## Grupos (nombre (id); tornillería aparte)
- **Caja de la cadena** [caja]: Caja de la cadena (8) · Tornillos de la caja (9)
- **Amortiguadores** [amort]: Amortiguadores traseros (10) · Tornillos de arriba (11) · Tornillos de abajo (12)
- **Eje del brazo** [eje]: Eje del brazo (4), Arandela de empuje (5) · Tuerca y arandela del eje (7, 6)
- **Brazo, bujes y protector** [brazo]: Brazo trasero (1), Bujes del brazo (2), Protector de la cadena (3)

## Desarme
1. Antes y caja de la cadena. Moto firme en un soporte bajo el motor. Quita las cubiertas laterales, el silenciador y la rueda trasera con su barra de torsión (fig. 26). Saca los dos tornillos (9) y la caja de la cadena (8). Al armar: 4 N·m.
2. Amortiguadores. Sostén el brazo: si no, cae al soltarlos. Quita los tornillos de arriba (11), los de abajo (12) y saca los dos amortiguadores (10). Al armar: 32 N·m arriba y abajo.
3. Brazo trasero. Mueve el brazo trasero (1) de lado: más de 1 mm en la punta es desgaste de bujes o arandela. Abre la cadena (eslabón maestro), quita la tuerca (7) y la arandela (6), saca el eje (4) y el brazo. Al armar: grasa de litio y 57 N·m.
4. Bujes y protector. Lava el eje (4), la arandela de empuje (5) y los bujes (2). Rueda el eje sobre una superficie plana: si cojea, va nuevo. Con juego o rayas, bujes nuevos a prensa. Cambia el protector (3) si la cadena ya lo comió.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Brazo trasero** · repara · taller · BRAZO TRASERO COMPLETO · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El brazo de acero que va del chasis a la rueda trasera: adelante el tubo del eje (4) con sus bujes (2), atrás la ranura del eje de la rueda y la oreja de cada amortiguador (10).
  - sirve: Sostiene la rueda trasera y la deja subir y bajar girando en su eje; los amortiguadores frenan ese movimiento.
  - porque: Bujes y eje se cambian sueltos. Torcido o rajado va nuevo (manual, p. 6-63).
  - cuando: Revisa el juego en los servicios del cuadro y siempre después de una caída.
  - fallas: desgaste: Los bujes gastados le dan juego de lado.; golpe: Una caída o un hueco fuerte lo tuerce o lo raja.
  - sintomas: (heredado); (heredado); La llanta trasera se gasta dispareja.
  - arrastra: Brazo con juego → la rueda se tuerce → la cadena y la llanta se gastan de un lado.
  - conecta: 4, 2, 10, 3 · efectos: 0
- **2 · Bujes del brazo** · cambia · taller · BUJE 1 · 2 piezas · aprox.: sirve, sintomas, fallas, porque
  - que: Los dos bujes metidos a presión en el tubo de adelante del brazo trasero (1), uno a cada lado; el eje (4) pasa por adentro.
  - sirve: Dejan girar el brazo sobre el eje sin juego y sin roce de metal con metal.
  - porque: Gastados no se reparan: van nuevos, a prensa y engrasados.
  - cuando: Engrásalos cada 12.000 km, como pide el manual; revisa el juego en los servicios.
  - fallas: desgaste: Con los km y sin grasa se ovalan.; humedad: El agua del lavado se lleva la grasa y los oxida.
  - sintomas: Golpeteo atrás al pasar huecos.; El brazo se mueve de lado o sube a saltos.; La moto culebrea en curva.
  - arrastra: Bujes secos → se ovalan → el brazo baila en el eje.
  - conecta: 1, 4, 5 · efectos: 0
- **3 · Protector de la cadena** · cambia · facil · SELLO DE GUARDA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La pieza de caucho que va pegada al brazo trasero (1), cerca del eje, donde roza la cadena por arriba.
  - sirve: Protege el brazo del roce de la cadena cuando sube y baja.
  - porque: Es barato: cuando tenga canal profundo, va nuevo.
  - cuando: Míralo cada vez que ajustes la cadena.
  - fallas: desgaste: La cadena lo va cortando con los km.; maluso: Cadena floja de más golpea y lo come rápido.
  - sintomas: La cadena suena a roce cerca del eje.; Se ve el brazo pelado o con canal.
  - arrastra: Protector roto → la cadena roza el brazo → le hace canal al metal.
  - conecta: 1, 8 · efectos: 0
- **4 · Eje del brazo** · cambia · taller · EJE DEL BARCULANTE · 1 pieza · aprox.: sirve, sintomas, fallas
  - que: La barra de acero que atraviesa el chasis y el tubo del brazo trasero (1); se aprieta con la tuerca (7) del lado izquierdo.
  - sirve: Es el pivote: el brazo gira alrededor de él cuando la rueda sube y baja.
  - porque: Doblado no se endereza: va nuevo. Rueda el eje sobre una superficie plana para verlo (manual, p. 6-63).
  - cuando: Engrásalo cada 12.000 km con grasa de litio.
  - fallas: humedad: Sin grasa se oxida y se pega a los bujes.; golpe: Una caída fuerte lo dobla.
  - sintomas: Golpeteo atrás en los huecos.; El brazo se siente duro o sube a saltos.
  - arrastra: Eje oxidado → el brazo no gira libre → la suspensión trasera se pone dura.
  - conecta: 1, 2, 7 · efectos: 0
- **5 · Arandela de empuje** · cambia · taller · ARANDELA PLANA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La arandela plana gruesa que va en el eje (4), junto a los bujes (2).
  - sirve: Recibe el roce de lado del brazo y lo mantiene centrado.
  - porque: El manual pide revisarla si el brazo sube a saltos; gastada, va nueva.
  - cuando: Revísala cada vez que saques el eje.
  - fallas: desgaste: Se adelgaza con el roce.
  - sintomas: Juego de lado en el brazo.; Movimiento a saltos al subir y bajar.
  - arrastra: Arandela gastada → juego de lado → los bujes trabajan torcidos.
  - conecta: 4, 2 · efectos: 0
- **6 · Arandela de la tuerca** · cambia · facil · ARANDELA PLANA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela plana que va bajo la tuerca (7) del eje.
  - sirve: Reparte el apriete de la tuerca sobre el chasis.
  - porque: Si está marcada o doblada, va nueva: cuesta poco.
  - cuando: Revísala cada vez que saques el eje.
  - fallas: maluso: Si se pierde, la tuerca muerde el chasis y pierde apriete.
  - sintomas: Tuerca que se afloja.
  - arrastra: Sin arandela → la tuerca muerde el chasis → pierde apriete.
  - conecta: 7, 4 · efectos: 0
- **7 · Tuerca del eje del brazo** · cambia · taller · TUERCA DE AUTO-CIERRE · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: La tuerca autoblocante del lado izquierdo del eje (4) del brazo.
  - sirve: Aprieta el eje para que el brazo quede firme en el chasis.
  - porque: Pierde el agarre con los usos: si ya gira fácil con la mano, va nueva.
  - cuando: Al armar, a 57 N·m; revisa el apriete en los servicios.
  - fallas: maluso: Reusarla muchas veces o apretarla a ojo la deja floja.
  - sintomas: Golpeteo atrás.; El brazo se siente flojo.
  - arrastra: Tuerca floja → el eje se mueve → los bujes se ovalan.
  - conecta: 4, 6 · efectos: 0
- **8 · Caja de la cadena** · cambia · facil · CABRECADENA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tapa de plástico que cubre la cadena por arriba, atornillada al brazo trasero (1).
  - sirve: Protege la cadena del agua y el barro y evita que la ropa se enrede en ella.
  - porque: Rajada en una oreja se puede pegar un tiempo; partida, va nueva.
  - cuando: (heredado)
  - fallas: golpe: Los latigazos de la cadena floja la rajan.; maluso: Apretar de más sus tornillos parte las orejas.
  - sintomas: Ruido de roce de la cadena.; La tapa vibra o suena.
  - arrastra: Caja rajada → entra barro → la cadena se gasta más rápido.
  - conecta: 9, 1, 3 · efectos: 0
- **9 · Tornillos de la caja** · cambia · facil · TORNILLO CON ARANDELA · 2 piezas · aprox.: sirve, sintomas, fallas, porque
  - que: Los dos tornillos con arandela que sujetan la caja de la cadena (8) al brazo.
  - sirve: Mantienen la caja quieta sin que toque la cadena.
  - porque: Si se pierde uno, ponlo nuevo: la caja suelta termina rajada.
  - cuando: Al armar, a 4 N·m.
  - fallas: maluso: Apretados de más parten el plástico; flojos se pierden.
  - sintomas: La caja vibra o suena.
  - arrastra: Tornillo perdido → la caja vibra → se raja.
  - conecta: 8 · efectos: 0
- **10 · Amortiguadores traseros** · cambia · taller · AMORTIGUADOR TRASERO COMPLETO · 2 piezas · aprox.: sirve, sintomas, fallas, porque
  - que: Los dos amortiguadores, uno a cada lado, entre el chasis y el brazo trasero (1): un resorte por fuera y un cilindro con aceite y pistón por dentro.
  - sirve: El resorte sostiene el peso de la moto y el aceite frena el rebote para que la rueda no salte.
  - porque: Vienen sellados: si botan aceite, rebotan o tienen la varilla doblada, se cambian los dos juntos. Los cauchos de los ojos se cambian sueltos (manual, p. 6-63).
  - cuando: Revisa si funcionan y si botan aceite en los servicios del cuadro de mantenimiento.
  - fallas: desgaste: El retén se gasta y bota el aceite.; maluso: Andar siempre con mucho peso vence el resorte.
  - sintomas: La moto rebota después de un hueco.; Golpea seco atrás al pasar policías acostados.; Aceite en el cuerpo del amortiguador.
  - arrastra: Amortiguador sin aceite → la rueda rebota → se pierde agarre y se gasta la llanta.
  - conecta: 1, 11, 12 · efectos: 0
- **11 · Tornillos de arriba del amortiguador** · cambia · facil · TORNILLO · 2 piezas · aprox.: sirve, sintomas, fallas
  - que: Los dos tornillos con brida que sujetan la parte de arriba de cada amortiguador (10) al chasis.
  - sirve: Fijan el amortiguador arriba y lo dejan girar en su ojo.
  - porque: Doblados, gastados o con la rosca dañada, van nuevos (manual, p. 6-63).
  - cuando: Al armar, a 32 N·m.
  - fallas: maluso: Flojos, el ojo del amortiguador se ovala.
  - sintomas: Golpeteo atrás en los huecos.
  - arrastra: Tornillo flojo → el ojo golpea → el caucho del amortiguador se daña.
  - conecta: 10 · efectos: 0
- **12 · Tornillos de abajo del amortiguador** · cambia · facil · TORNILLO · 2 piezas · aprox.: sirve, sintomas, fallas
  - que: Los dos tornillos con brida que sujetan la parte de abajo de cada amortiguador (10) a la oreja del brazo trasero (1).
  - sirve: Fijan el amortiguador abajo y lo dejan girar en su ojo.
  - porque: Doblados, gastados o con la rosca dañada, van nuevos (manual, p. 6-63).
  - cuando: Al armar, a 32 N·m.
  - fallas: maluso: Flojos, el ojo del amortiguador se ovala.
  - sintomas: Golpeteo atrás en los huecos.
  - arrastra: Tornillo flojo → la oreja del brazo se gasta.
  - conecta: 10, 1 · efectos: 0

## Cómo funciona
1. 1 · Reposo. El resorte de cada amortiguador (10) sostiene el peso de la moto y del piloto. El brazo trasero (1) queda quieto, apoyado en su eje (4).
2. 2 · Bache. La rueda sube y el brazo trasero (1) gira en su eje (4) sobre los bujes (2). El amortiguador se acorta y su resorte se comprime; atrás hay unos 78 mm de recorrido.
3. (heredado)
4. 4 · Rebote. El resorte vuelve a estirar el amortiguador y baja el brazo; el aceite frena el regreso para que la moto no salte.
5. 5 · La cadena cambia con el brazo. Al subir el brazo, la cadena se tensa. Por eso se le deja holgura: 30-40 mm, medida en el gato central. Si va tensa, al pasar un hueco jala el motor y la rueda.
6. 6 · Bujes gastados o amortiguador vencido. El brazo trasero (1) baila en su eje: la rueda se tuerce en las curvas. Si el amortiguador bota aceite, la moto rebota y se siente suelta.

## Si falla
- **Bujes sin grasa**: Bujes del brazo: Sin grasa, los bujes se secan y se ovalan. → Eje del brazo: El eje se queda sin grasa y se raya contra los bujes ovalados. → Brazo trasero: El brazo toma juego de lado: la moto culebrea en las curvas.
- **Amortiguador vencido**: Amortiguadores traseros: El retén se gasta y el amortiguador bota el aceite. → Brazo trasero: El brazo rebota después de cada hueco. → Tornillos de abajo del amortiguador: Sin aceite que frene, cada hueco golpea seco en los ojos: se ovalan y los tornillos se aflojan.
- **Cadena floja y protector roto**: Caja de la cadena: Con la caja rajada entra barro: la cadena se estira y queda floja. → Protector de la cadena: La cadena floja golpea el protector y lo corta. → Brazo trasero: Sin protector, la cadena le hace canal al brazo.

## Cuándo
- Lubricar la cadena: Cada 600 km. · Manual del propietario Yamaha Crypton FI (T115FL-5, códigos BF2), copia entregada por el usuario, cuadro de mantenimiento, fila 12 'Cadena de transmisión'; consultado el 14-nov-2026; TallerYa unifica la lubricación de la cadena a 600 km para todas las líneas (decisión del 15-nov-2026) Seguro
- Holgura de la cadena: En cada lubricación: 30-40 mm, en el gato central. · manual del propietario Crypton FI (T115FL-5), «Juego de la cadena de transmisión» (p. 7-22) Seguro
- Brazo trasero (juego y funcionamiento): Comprobar en los servicios del cuadro; engrasar cada 12.000 km con grasa de litio. · manual del propietario Crypton FI (T115FL-5), cuadro de mantenimiento, fila 11 «Basculante» (p. 7-5) y p. 7-26 Seguro
- Amortiguadores: Comprobar si funcionan y si botan aceite en los servicios del cuadro. · manual del propietario Crypton FI (T115FL-5), cuadro de mantenimiento, fila 19 «Conjuntos amortiguadores» (p. 7-6) Seguro

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha Crypton FI 115 (BF24, Colombia), fig. 19 «Brazo trasero & suspensión».
- Seguro: Orden de desarme, juego lateral del brazo 1 mm, eje que no debe cojear, grasa de litio, tuerca del eje 57 N·m, amortiguadores 32 N·m arriba y abajo, caja de la cadena 4 N·m: manual de taller Crypton FI 115, «Basculante y conjuntos de amortiguadores traseros» (p. 6-60 a 6-64).
- Seguro: Holgura de la cadena 30-40 mm, engrase del basculante cada 12.000 km, revisión de basculante y amortiguadores, recorrido trasero 78 mm: manual del propietario Crypton FI (T115FL-5) (p. 7-5, 7-6, 7-22, 7-26 y especificaciones).
- Aprox.: Dibujo: proporciones del plano, vista desde la izquierda en caballera; el amortiguador derecho queda detrás.
- Aprox.: Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-propietario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 97 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 33 (impresa 5-2, 3 piezas), 56 (impresa 7-19, 3 piezas), 70 (impresa 7-33, 4 piezas), 71 (impresa 7-34, 4 piezas), 92 (impresa 13-8, 3 piezas), 95 (impresa 14-1, 2 piezas)
- `manual-taller-crypton-fi-115.pdf` (manual de servicio; 199 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 85 (impresa -, 4 piezas), 96 (impresa 6-17, 4 piezas), 101 (impresa 6-22, 4 piezas), 140 (impresa 6-61, 5 piezas), 141 (impresa 6-62, 5 piezas), 143 (impresa 6-64, 5 piezas)
- `manual-usuario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 101 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 55 (impresa 6-17, 3 piezas), 58 (impresa 6-20, 3 piezas), 59 (impresa 6-21, 3 piezas), 69 (impresa 6-31, 4 piezas), 70 (impresa 6-32, 4 piezas), 85 (impresa 10-2, 3 piezas)
  claves buscadas: amortiguadores, arandela, brazo, bujes, cadena, protector, suspensión, tornillos, trasera, tuerca · para más: `buscar_manual.py crypton-bf24 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- El amortiguador derecho no se dibuja (queda detrás del izquierdo).
- Sin 3D del amortiguador (solo el brazo).
