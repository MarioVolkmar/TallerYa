<!-- json 4229e54cc6b1 -->
# Revisión rápida · apache-rueda-trasera

Rueda trasera y arrastre · TVS Apache RTR 160 4V · catálogo tvs-apache160-4v fig. 28 · página `motor/apache-rueda-trasera.html` · hermana `cb125f-rueda-trasera` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 3 avisos.
  - aviso: ficha 24: no dice que se vende en el kit 24A (ponlo en «cat»: «… · también en el kit ref. 24A»)
  - aviso: armado transparente: 12·12 y 13·13 muy juntos (0.3 px de radio); solo se ven al tocar la pieza
  - aviso: regresión: «manual de servicio» aparecía 8 vez(es) antes de la corrección y ahora 7; revisa que no se perdiera un aviso o un paso
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 4.3 · 10: 5.0 · 11: 4.7 · 12: 4.8  → promedio 4.8

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Válvula de la llanta ×1 · 2 Tuerca del eje ×1 · 3 Tornillos de ajuste de los tensores ×2 · 4 Bloques tensores de la cadena ×2 · 5 Eje de la rueda trasera ×1 · 6 Buje derecho del eje ×1 · 8 Disco del freno trasero ×1 · 9 Tornillos del disco ×3 · 10 Sprocket ×1 · 11 Tuercas del sprocket ×4 · 12 Retén del porta sprocket ×2 · 13 Rodamiento del porta sprocket ×1 · 14 Porta sprocket ×1 · 15 Tornillos del sprocket ×4 · 16 Buje del porta sprocket ×1 · 17 Caucho del porta sprocket ×1 · 18 Rodamiento de la rueda (lado de la cadena) ×1 · 19 Buje separador de la rueda ×1 · 20 Rodamiento de la rueda (lado del disco) ×1 · 21 Protector del rin ×2 · 22 Buje izquierdo del eje ×1 · 23 Rin trasero ×1 · 24 Llanta trasera ×1 · 24A LLANTA 130X70 R17 62P ATT 455R TUBELESS ×1 · 25 Platinas de los tensores ×2 · 26 Arandelas de los tornillos de ajuste ×2 · 27 Arandela del eje ×1 · 28 Topes de los tensores ×2 · 29 KIT ARRASTRE 13/44X136L ×1 · 30 KIT ARRASTRE - PERNOS SPROKET 8mm ×1

## Grupos (nombre (id); tornillería aparte)
- **Eje, bujes y tensores** [eje]: Eje de la rueda trasera (5), Buje izquierdo del eje (22), Buje derecho del eje (6), Bloques tensores de la cadena (4a), Bloques tensores de la cadena (4b), Platinas de los tensores (25), Topes de los tensores (28) · Tuerca y arandela del eje (2, 27) · Tornillos de ajuste y arandelas (3, 26)
- **Porta sprocket y sprocket** [arrastre]: Porta sprocket (14), Caucho del porta sprocket (17), Buje del porta sprocket (16), Rodamiento del porta sprocket (13), Retén del porta sprocket (12), Sprocket (10) · Tornillos y tuercas del sprocket (15, 11)
- **Rueda, disco y rodamientos** [rueda]: Rin trasero (23), Llanta trasera (24), Válvula de la llanta (1), Protector del rin (21), Disco del freno trasero (8), Rodamiento de la rueda (lado de la cadena) (18), Buje separador de la rueda (19), Rodamiento de la rueda (lado del disco) (20) · Tornillos del disco (9)

## Desarme
1. Moto firme y fría. Motor apagado, en neutro y con la rueda trasera en el aire: en el gato central o, si tu Apache no lo trae, en un caballete de taller. Quita el guardabarro interior trasero (hugger), como pide el manual.
2. Eje y cáliper. Deja quietos los tornillos de ajuste (3). Quita la tuerca (2) y la arandela (27) y saca el eje (5) hasta la mitad. Saca el cáliper del disco y la oreja; cuélgalo del basculante, nunca de la manguera. No pises el pedal.
3. Rueda afuera. Saca el buje derecho (6) y el eje del todo, y recoge el buje izquierdo (22). Sostén el porta sprocket (14), que queda suelto, y cuélgalo con la cadena en el basculante. Baja la rueda con el disco (8), con golpes suaves.
4. Porta sprocket y sprocket. Saca la cadena del porta sprocket (14) y saca del cubo el caucho (17) y revísalo. Para cambiar el sprocket (10), quita en cruz las tuercas (11) y saca los tornillos (15). Cadena, piñón y sprocket: juntos.
5. Rodamiento del porta sprocket. Saca el retén (12) y el buje (16); bota el rodamiento (13) desde adentro con botador. Al armar: rodamiento nuevo empujado por la pista de afuera; retén nuevo con grasa en el labio.
6. Disco. Con la rueda sobre tacos, para no apoyarla en el disco, quita en cruz los tornillos (9) del disco (8). Al armar: disco limpio y sin grasa, tornillos apretados en cruz al torque del manual de servicio.
7. Rueda. Cambiar la llanta (24) sin neumático, la válvula (1) o el protector (21) es trabajo de desmontadora. Saca un rodamiento (18), el buje separador (19) y el otro rodamiento (20) con extractor. Al armar: rodamientos nuevos.
8. Tensores. Solo si los cambias: saca de cada lado el tornillo de ajuste (3) con su arandela (26), el tope (28), la platina (25) y el bloque tensor (4). Limpia el basculante y revisa que el bloque corra libre.
9. Al armar. Porta sprocket con la cadena al cubo, luego la rueda al basculante; ranura del cáliper en la oreja, los dos bujes puestos. Juego 25–30 mm, marcas iguales, tuerca del eje al torque del manual de servicio. Bombea y prueba el freno.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Válvula de la llanta** · cambia · taller · VÁLVULA LLANTA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La válvula de aire de la llanta (24) sin neumático, metida en un hueco del rin (23).
  - sirve: Por ella inflas la llanta y no deja salir el aire.
  - porque: Es barata: cuando cambies la llanta, cámbiala también.
  - cuando: Revísala cuando midas la presión; déjale siempre la tapa.
  - fallas: edad: El caucho se reseca y se raja con el sol y los años.; perdida: El gusanillo se afloja y deja salir aire.
  - sintomas: La llanta pierde aire sin estar pinchada; Burbujas en la válvula con agua y jabón; Caucho de la válvula rajado
  - arrastra: Válvula que pierde → llanta baja → se calienta y se gasta de lado.
  - conecta: 24, 23 · efectos: 0
- **2 · Tuerca del eje** · cambia · media · TUERCA M14X1.5 · 1 pieza · aprox.: sirve, sintomas, fallas, porque
  - que: Tuerca M14 × 1,5 que cierra el eje (5) del lado del disco, con su arandela (27).
  - sirve: Aprieta el eje para que la rueda, los bujes y los tensores queden firmes contra el basculante.
  - porque: Con la rosca dañada o las caras redondeadas, va nueva.
  - cuando: Apriétala al torque del manual de servicio cada vez que saques la rueda o muevas los tensores.
  - fallas: maluso: Se aprieta sin torquímetro: floja, la rueda se corre; pasada, se daña la rosca.
  - sintomas: Rueda con juego de lado; Tensores que se corren solos; Cadena que se afloja rápido
  - arrastra: Tuerca floja → el eje se corre → la cadena se afloja y puede salirse.
  - conecta: 5, 27, 6 · efectos: 0
- **3 · Tornillos de ajuste de los tensores** · cambia · facil · TORNILLO M8X45 · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos tornillos M8 × 45, uno por lado, que corren los bloques tensores (4) en la punta del basculante.
  - sirve: Al girarlos corres la rueda hacia atrás y tensas la cadena; girados igual, la rueda queda derecha.
  - porque: Doblados o con la rosca dañada, nuevos; limpios y con un poco de grasa duran.
  - cuando: Úsalos cada vez que ajustes la cadena: cuenta las vueltas y deja las marcas iguales.
  - fallas: oxido: Se pegan con óxido y barro y se parten al forzarlos.; maluso: Girar uno más que el otro cruza la rueda.
  - sintomas: La cadena no se deja tensar; Tornillo trabado o con la rosca dañada; Marcas de un lado distintas a las del otro
  - arrastra: Tornillos desiguales → rueda cruzada → la cadena y el sprocket se gastan de un lado.
  - conecta: 4, 26, 28, 5 · efectos: 0
- **4 · Bloques tensores de la cadena** · cambia · media · TENSOR DE CADENA · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos bloques, uno en cada punta del basculante; el eje (5) pasa por ellos.
  - sirve: Corren el eje hacia atrás cuando giras los tornillos de ajuste (3); con las marcas de los dos lados iguales, la rueda va derecha.
  - porque: Rajado o con el hueco ovalado, va nuevo.
  - cuando: Límpialos cada vez que saques la rueda: que corran libres.
  - fallas: oxido: Se pega en el basculante con óxido y barro.; desgaste: El hueco del eje se ovala.
  - sintomas: El bloque no corre en el basculante; Eje cruzado aunque los tornillos estén iguales; Bloque rajado
  - arrastra: Bloque pegado → no tensas parejo → cadena floja de un lado.
  - conecta: 3, 5, 25, 28 · efectos: 0
- **5 · Eje de la rueda trasera** · cambia · media · EJE RUEDA TRASERA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Barra de acero que atraviesa bujes, rueda y tensores y cierra con la tuerca (2) M14 del lado del disco. También sostiene el soporte del cáliper trasero.
  - sirve: Es el centro de giro de la rueda y la amarra al basculante.
  - porque: Doblado no se endereza: va nuevo. Si está sano, límpialo y engrásalo antes de meterlo.
  - cuando: Revísalo y engrásalo cada vez que saques la rueda.
  - fallas: oxido: Se pega en los bujes si nunca se engrasa.; golpe: Se dobla en una caída.
  - sintomas: Rueda con juego; Eje que no sale o sale a golpes; Rueda que tambalea (eje doblado)
  - arrastra: Eje seco → se pega → al sacarlo a golpes dañas rodamientos y rosca.
  - conecta: 2, 6, 22, 4, 14 · efectos: 0
- **6 · Buje derecho del eje** · cambia · facil · BUJE RUEDA TRASERA · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: Separador de acero que va en el eje (5) entre la rueda y el basculante, del lado del disco (8).
  - sirve: Centra la rueda para que el disco quede en medio del cáliper. El manual lo nombra al sacar la rueda: no lo olvides al armar.
  - porque: Gastado o rayado, va nuevo.
  - cuando: (heredado)
  - fallas: maluso: Se olvida al armar y el disco queda torcido en el cáliper.; desgaste: Se raya o hace escalón con el uso.
  - sintomas: Disco que roza el cáliper; Rueda corrida hacia un lado; Buje rayado o con escalón
  - arrastra: Sin buje → disco torcido → las pastillas rozan y se gastan.
  - conecta: 5, 20, 8 · efectos: 0
- **8 · Disco del freno trasero** · cambia · media · DISCO DE FRENO TRASERO · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Disco de acero atornillado al cubo del lado derecho con tres tornillos (9) M8; gira con la rueda dentro del cáliper.
  - sirve: Las pastillas del cáliper lo aprietan y frenan la rueda; con el roce se calienta y se gasta poco a poco.
  - porque: Torcido o por debajo del espesor mínimo (manual de servicio), va nuevo.
  - cuando: Revísalo con las pastillas cada 6.000 km o 6 meses: mide el espesor y busca rayas.
  - fallas: desgaste: Se adelgaza con el uso; bajo el espesor mínimo pierde fuerza.; calor: Se tuerce si se calienta mucho y luego se moja.; golpe: Se dobla si la rueda se mete forzándolo en el cáliper.
  - sintomas: Pedal que vibra o late al frenar; Rayas hondas o borde con escalón; Chillido o freno que no agarra (disco con grasa)
  - arrastra: Disco torcido → las pastillas se gastan disparejas → el freno trasero pierde fuerza.
  - conecta: 9, 23, 6 · efectos: 0
- **9 · Tornillos del disco** · cambia · media · TORNILLO DISCO FRENO TRASERO M8 · 3 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Tres tornillos M8 que sujetan el disco (8) al cubo de la rueda.
  - sirve: Mantienen el disco firme y centrado: toda la fuerza del freno pasa por ellos.
  - porque: Con la cabeza o la rosca dañada, nuevos.
  - cuando: Cada vez que quites el disco, apriétalos en cruz al torque del manual de servicio.
  - fallas: maluso: Se aprietan sin torquímetro o sin cruzarlos.
  - sintomas: Golpe al frenar; Disco que se mueve en el cubo; Cabeza redondeada
  - arrastra: Tornillo flojo → el disco golpea → se ovalan sus huecos.
  - conecta: 8, 23 · efectos: 0
- **10 · Sprocket** · cambia · media · SPROCKET · 1 pieza · también en el kit de arrastre ref. 29 (13/44 × 136 eslabones, N9326260) y quizá en el ref. 30 (NF321280, «pernos sprocket 8 mm»: contenido sin confirmar; los tornillos de esta figura son M10) · aprox.: sintomas, fallas, porque, cuando
  - que: La rueda dentada de 44 dientes atornillada al porta sprocket (14); en el taller también le dicen corona.
  - sirve: Recibe la cadena y mueve la rueda: con el piñón de 13 dientes, la rueda gira unas 3,4 veces más despacio que el piñón.
  - porque: Gastado va nuevo, y siempre con cadena y piñón: el kit de arrastre 13/44 × 136 eslabones.
  - cuando: Revisa sus dientes cada vez que ajustes la cadena.
  - fallas: desgaste: Los dientes se afilan con la cadena estirada o seca.; maluso: Cambiado solo, sin cadena ni piñón, se gasta rápido.
  - sintomas: Dientes en punta o en gancho; Cadena que salta o suena; «Clac» al soltar el acelerador
  - arrastra: Sprocket gastado → la cadena nueva se estira rápido → salta.
  - conecta: 14, 15, 11 · efectos: 0
- **11 · Tuercas del sprocket** · cambia · media · TUERCA 10X1.25 · 4 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Cuatro tuercas M10 × 1,25 que aprietan el sprocket (10) contra el porta sprocket (14), en la punta de los tornillos (15).
  - sirve: Mantienen el sprocket firme y centrado.
  - porque: Redondeadas o con la rosca dañada, nuevas.
  - cuando: Cada vez que cambies el sprocket, apriétalas en cruz al torque del manual de servicio.
  - fallas: maluso: Se aprietan de corrido y no en cruz: el sprocket queda torcido.
  - sintomas: Sprocket flojo: «clac» al soltar el acelerador; Tuercas redondeadas
  - arrastra: Tuercas flojas → el sprocket se mueve → se ovalan los huecos del porta sprocket.
  - conecta: 10, 15, 14 · efectos: 0
- **12 · Retén del porta sprocket** · cambia · taller · RETENEDOR · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Retén de caucho a presión en la salida del porta sprocket (14), por fuera del rodamiento (13).
  - sirve: No deja entrar agua ni barro al rodamiento ni salir su grasa.
  - porque: Al sacarlo se daña: va nuevo cada vez.
  - cuando: Cámbialo cuando cambies el rodamiento del porta sprocket.
  - fallas: edad: El labio se endurece.; humedad: Con agua a presión, el agua pasa el labio.
  - sintomas: Grasa por fuera del porta sprocket; Rodamiento oxidado; Labio rajado
  - arrastra: Retén roto → entra agua → el rodamiento se oxida y toma juego.
  - conecta: 13, 16, 14 · efectos: 0
- **13 · Rodamiento del porta sprocket** · cambia · taller · RODAMIENTO 25X52X15RS1C36205 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Rodamiento de bolas de 25 × 52 × 15 mm metido a presión en el porta sprocket (14); por dentro lleva el buje (16).
  - sirve: Deja girar el porta sprocket sobre el eje y aguanta el tirón de la cadena.
  - porque: No se repara: va nuevo, con retén nuevo.
  - cuando: Revisa su juego cada vez que saques la rueda.
  - fallas: desgaste: Toma juego con la cadena muy tensa.; humedad: Se oxida si el retén falla.
  - sintomas: Porta sprocket con juego; Sprocket que bambolea; Ruido seco al girar la rueda con la cadena suelta
  - arrastra: Rodamiento con juego → sprocket torcido → la cadena se gasta de un lado.
  - conecta: 14, 16, 12 · efectos: 0
- **14 · Porta sprocket** · repara · taller · PORTA SPROCKET · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: La pieza que lleva el sprocket (10) atornillado y entra en el cubo del rin (23) sobre el caucho (17).
  - sirve: Pasa el giro de la cadena a la rueda. Al sacar el eje queda suelto: el manual pide sostenerlo con la mano y colgarlo con la cadena en el basculante.
  - porque: Se le cambian rodamiento, retén y caucho; rajado, va nuevo.
  - cuando: (heredado)
  - fallas: desgaste: Se comen los asientos del caucho.; golpe: Se raja si los tornillos del sprocket se aprietan chuecos.
  - sintomas: El sprocket bambolea; Golpe al acelerar; Huecos de los tornillos ovalados
  - arrastra: Porta sprocket con juego → el sprocket se tuerce y la cadena se sale.
  - conecta: 10, 17, 13, 15, 16 · efectos: 0
- **15 · Tornillos del sprocket** · cambia · media · TORNILLO M10X1.25X35 · 4 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Cuatro tornillos M10 × 1,25 × 35 que pasan por el porta sprocket (14) y el sprocket (10); del otro lado cierran las tuercas (11).
  - sirve: Sostienen el sprocket junto con las tuercas: por ellos pasa todo el tirón de la cadena.
  - porque: Doblados o con la rosca dañada, nuevos.
  - cuando: Revísalos cada vez que cambies el sprocket.
  - fallas: maluso: Se doblan al apretar sin cruzar o con el sprocket torcido.
  - sintomas: Tornillo flojo o doblado; Sprocket que se mueve
  - arrastra: Tornillo doblado → sprocket torcido → la cadena salta.
  - conecta: 10, 11, 14 · efectos: 0
- **16 · Buje del porta sprocket** · cambia · taller · BUJE SPROCKET · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Collar de acero que va dentro del rodamiento (13) del porta sprocket (14); por él pasa el eje (5).
  - sirve: Hace que el apriete de la tuerca del eje caiga sobre el buje y no aplaste el rodamiento.
  - porque: Gastado o con escalón, nuevo; si está bien, se vuelve a usar.
  - cuando: (heredado)
  - fallas: desgaste: Se raya o hace escalón si el rodamiento gira con juego.
  - sintomas: Porta sprocket con juego; (heredado)
  - arrastra: Buje gastado → el rodamiento queda flojo → toma juego rápido.
  - conecta: 13, 14, 5 · efectos: 0
- **17 · Caucho del porta sprocket** · cambia · facil · CAUCHO PORTA SPROCKET · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una sola pieza de caucho con tacos, metida en el cubo del rin (23); en ella encaja el porta sprocket (14).
  - sirve: Amortigua los tirones de la cadena al acelerar y al soltar, para que no lleguen secos a la transmisión.
  - porque: Rajado, o si el porta sprocket gira con juego, va nuevo.
  - cuando: Revísalo cada vez que saques la rueda o cambies el kit.
  - fallas: edad: Se endurece y se encoge con los años.; desgaste: Los tirones lo van comiendo.
  - sintomas: «Tac» al acelerar y al soltar; Porta sprocket que gira con juego dentro del cubo; Caucho rajado o desmoronado
  - arrastra: Caucho gastado → golpes secos → se gastan cadena, sprocket y piñón.
  - conecta: 14, 23 · efectos: 0
- **18 · Rodamiento de la rueda (lado de la cadena)** · cambia · taller · RODAMIENTO 15X42X13C36302Z · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Rodamiento de bolas de 15 × 42 × 13 mm, con tapa, metido a presión en el cubo del lado de la cadena.
  - sirve: Deja girar la rueda sobre el eje (5) sin juego ni roce, junto con el otro rodamiento (20).
  - porque: No se engrasa ni se repara. Si uno tiene juego, cambia los dos.
  - cuando: (heredado)
  - fallas: desgaste: Toma juego con los años y el barro.; humedad: Se oxida con agua a presión.
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: Rodamiento con juego → la rueda se mueve → el sprocket y la cadena se desalinean.
  - conecta: 19, 20, 23 · efectos: 0
- **19 · Buje separador de la rueda** · cambia · taller · BUJE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Tubo de acero dentro del cubo, entre los dos rodamientos de la rueda.
  - sirve: (heredado)
  - porque: Casi nunca falla; doblado o corto, va nuevo.
  - cuando: (heredado)
  - fallas: maluso: Se olvida o se arma corrido al cambiar los rodamientos.
  - sintomas: (heredado); (heredado)
  - arrastra: Sin buje → el eje aprieta las bolas → los rodamientos se dañan.
  - conecta: 18, 20, 5 · efectos: 0
- **20 · Rodamiento de la rueda (lado del disco)** · cambia · taller · RODAMIENTO 15X35X11 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Rodamiento de bolas de 15 × 35 × 11 mm metido a presión en el cubo del lado del disco (8).
  - sirve: Deja girar la rueda sobre el eje (5) sin juego, junto con el otro rodamiento (18).
  - porque: No se engrasa ni se repara. Si uno tiene juego, cambia los dos.
  - cuando: (heredado)
  - fallas: desgaste: Toma juego con los años y el barro.; humedad: Se oxida con agua a presión.
  - sintomas: (heredado); Disco que roza el cáliper; (heredado)
  - arrastra: Rodamiento con juego → el disco bambolea en el cáliper → pedal que vibra.
  - conecta: 19, 18, 8 · efectos: 0
- **21 · Protector del rin** · cambia · facil · PROTECTOR RIN · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos franjas que van en el borde del rin (23), una por lado.
  - sirve: Cuidan el borde del rin de rayones y le dan el filo de color.
  - porque: Es estética: despegada, va nueva; no afecta la marcha.
  - cuando: Revísala cuando cambies la llanta.
  - fallas: sol: El sol la reseca y se despega.; maluso: Se rompe al cambiar la llanta con palancas.
  - sintomas: Franja despegada o rota; Borde del rin rayado
  - arrastra: Franja rota → el borde queda sin protección → se raya al desmontar la llanta.
  - conecta: 23, 24 · efectos: 0
- **22 · Buje izquierdo del eje** · cambia · facil · BUJE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Collar de acero que va en el eje (5), entre el retén (12) del porta sprocket y el basculante, del lado de la cadena.
  - sirve: Centra la rueda en el basculante para que el sprocket (10) quede en línea con el piñón del motor.
  - porque: Gastado o rayado, va nuevo: si no, el retén pierde y el sprocket se ladea.
  - cuando: (heredado)
  - fallas: desgaste: Se raya contra el retén.; maluso: Se olvida al armar.
  - sintomas: Sprocket desalineado con el piñón; (heredado); (heredado)
  - arrastra: Buje gastado → retén que pierde → rodamiento oxidado.
  - conecta: 5, 12, 14 · efectos: 0
- **23 · Rin trasero** · cambia · taller · RIN TRASERO17 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Rin de aleación de 17 pulgadas con el cubo en una sola pieza; adentro van los rodamientos (18) y el caucho (17), y a la derecha el disco (8).
  - sirve: Sostiene la llanta sin neumático: el aire queda entre la llanta y el rin, por eso su borde debe estar sano.
  - porque: Rajado o doblado va nuevo: un rin de aleación soldado no es seguro.
  - cuando: Revísalo cada vez que cambies la llanta.
  - fallas: golpe: Se dobla o se raja con un hueco fuerte.; oxido: El borde corroído deja escapar el aire.
  - sintomas: Rueda que tambalea; Llanta que pierde aire por el borde; Golpe o rajadura en el borde
  - arrastra: Rin doblado → la llanta pierde aire y la rueda tambalea.
  - conecta: 24, 1, 8, 17 · efectos: 0
- **24 · Llanta trasera** · cambia · taller · LLANTA 130X70 R17 M/C 62P ACR 3105 TL · 1 pieza · otra opción de fábrica: ref. 24A, 130X70 R17 62P ATT 455R TUBELESS (3MCY5037713R11) · aprox.: sirve, sintomas, fallas, porque
  - que: Llanta 130/70 R17 sin neumático (tubeless). La ref. 24A es otra llanta de fábrica de la misma medida, con otro labrado.
  - sirve: Agarra el piso y guarda el aire; sin neumático, un pinchazo pequeño pierde aire despacio.
  - porque: Gastada al indicador o con chichón, va nueva; un pinchazo pequeño en la banda se repara por dentro en el taller.
  - cuando: Mide la presión cada semana, en frío: 28 psi solo y 32 psi con pasajero.
  - fallas: desgaste: Se gasta en el centro con la presión alta.; maluso: Rodar con poca presión la calienta y la daña por dentro.
  - sintomas: Pierde aire; Labrado gastado hasta el indicador; Grietas a los lados o chichón
  - arrastra: Poca presión → la llanta se calienta → se gasta de lado y se daña.
  - conecta: 23, 1, 21 · efectos: 0
- **25 · Platinas de los tensores** · cambia · facil · PLATINA DE TENSOR CADENA · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos platinas, una por lado, que van con los bloques tensores (4) en la punta del basculante.
  - sirve: Hacen parte del tensor: dan apoyo al bloque y al tornillo de ajuste (3).
  - porque: Doblada, va nueva.
  - cuando: Revísalas cuando saques los tensores.
  - fallas: golpe: Se dobla al forzar el tornillo con la tuerca del eje apretada.
  - sintomas: Platina doblada; Tensor que se corre
  - arrastra: Platina doblada → el tensor no asienta → la rueda se corre.
  - conecta: 4, 3, 28 · efectos: 0
- **26 · Arandelas de los tornillos de ajuste** · cambia · facil · ARANDELA M8 · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos arandelas M8, una en cada tornillo de ajuste (3).
  - sirve: Reparten el apoyo de la cabeza del tornillo para que no marque el tope (28).
  - porque: Perdida o deformada, va nueva.
  - cuando: Revísalas cuando saques los tornillos de ajuste.
  - fallas: perdida: Se pierde al sacar el tornillo.
  - sintomas: Arandela perdida; Tope marcado por la cabeza del tornillo
  - arrastra: Sin arandela → la cabeza muerde el tope → el ajuste se corre.
  - conecta: 3, 28 · efectos: 0
- **27 · Arandela del eje** · cambia · facil · ARANDELA 21.6X32X3 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Arandela de 21,6 × 32 × 3 mm entre la tuerca (2) del eje y el tensor del lado del disco.
  - sirve: Reparte el apriete de la tuerca para que no marque el bloque tensor.
  - porque: Deformada o perdida, va nueva.
  - cuando: Revísala cada vez que saques la rueda.
  - fallas: perdida: Se pierde al sacar la tuerca.
  - sintomas: Arandela marcada o deformada; Tuerca que se afloja
  - arrastra: Sin arandela → la tuerca marca el tensor → el apriete se pierde.
  - conecta: 2, 5, 4 · efectos: 0
- **28 · Topes de los tensores** · cambia · facil · TENSOR DE CADENA · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos piezas, una por lado, en la punta del basculante (el catálogo las llama también tensor de cadena); en ellas apoya el tornillo de ajuste (3).
  - sirve: Dan el punto fijo contra el que trabaja el tornillo para correr el bloque y el eje.
  - porque: Doblado o rajado, va nuevo.
  - cuando: Revísalos cuando saques los tensores.
  - fallas: golpe: Se dobla al forzar el tornillo con la tuerca del eje apretada.
  - sintomas: Tope doblado o rajado; Tornillo de ajuste que no agarra
  - arrastra: Tope doblado → el tornillo no empuja derecho → la rueda se cruza.
  - conecta: 3, 4, 26 · efectos: 0

## Cómo funciona
1. (heredado)
2. 2 · Arrancas en primera. El piñón de 13 dientes jala la cadena por el tramo de arriba, que se tensa; el sprocket de 44 dientes gira más despacio y con más fuerza. El caucho se aprieta y suaviza el tirón.
3. 3 · Andando con buen juego. Con 25–30 mm de juego y las marcas de los dos tensores iguales, la cadena entra derecha en el sprocket y se gasta poco.
4. 4 · Cadena floja y caucho gastado. Al soltar y acelerar, la cadena da latigazos y golpea el basculante; con el caucho gastado se siente un «tac». Si sigue así, la cadena salta del sprocket.
5. 5 · Ajustas con los tensores. Moto apagada y en neutro: aflojas la tuerca del eje y giras igual los tornillos de ajuste hasta 25–30 mm de juego, con las marcas iguales. Aprietas la tuerca al torque del manual de servicio.

## Si falla
- **Cadena sin lubricar**: Bloques tensores de la cadena: La cadena seca se estira y corres los tensores hasta que ya no alcanzan. → Sprocket: Con la cadena estirada, los dientes del sprocket se afilan y la cadena salta. → Caucho del porta sprocket: Los tirones de la cadena floja rompen el caucho.
- **Tensores desiguales**: Bloques tensores de la cadena: Corres un tensor más que el otro. → Eje de la rueda trasera: El eje queda cruzado y la rueda no va en línea con el piñón. → Rodamiento del porta sprocket: El rodamiento del porta sprocket recibe carga de lado y toma juego.
- **Rodamiento de la rueda gastado**: Rodamiento de la rueda (lado del disco): El rodamiento del lado del disco toma juego. → Disco del freno trasero: El disco bambolea dentro del cáliper: el pedal vibra y las pastillas se gastan disparejas. → Llanta trasera: La rueda baila y la llanta se gasta de lado.

## Cuándo
- Cadena: limpiar y lubricar: Cada 500 km; si llueve o la lavas, ese mismo día. · Manual de usuario TVS Apache RTR 160 4V TFT (India, en inglés), cuadro de mantenimiento (pp. 91-94 del PDF) y «Drive chain» (pp. 112-113 del PDF). Seguro
- Revisar el juego de la cadena: Cada vez que la lubricas: 25–30 mm en el centro del tramo de abajo, con la moto quieta y en neutro. · Manual de usuario TVS Apache RTR 160 4V TFT (India, en inglés), «Drive chain» (pp. 112-113 del PDF). Seguro
- Presión de la llanta trasera: Cada semana, en frío: 28 psi (2,00 kg/cm²) solo el piloto y 32 psi (2,25 kg/cm²) con pasajero. · Manual de usuario TVS Apache RTR 160 4V TFT (India, en inglés), «Tyres» (p. 107 del PDF). Seguro
- Revisar pastillas y disco trasero: Cada 6.000 km o 6 meses; cambia las pastillas en juego si el indicador pasa del límite. · Manual de usuario TVS Apache RTR 160 4V TFT (India, en inglés), cuadro de mantenimiento, fila «Brake shoe / pad wear» (pp. 92-93 del PDF) y p. 107 del PDF. Aproximado

## Fuentes y certezas
- Seguro: Medidas de los rodamientos (25 × 52 × 15, 15 × 42 × 13 y 15 × 35 × 11 mm), de la arandela del eje (21,6 × 32 × 3 mm) y roscas (M14 × 1,5, M10 × 1,25 × 35, M8 × 45): descripciones del catálogo, fig. 28.
- Seguro: Números, nombres, medidas y cantidades: catálogo de partes TVS Apache RTR 160 4V (Colombia, 2026), fig. 28 (pp. 37-38 del catálogo; 53-54 del PDF).
- Seguro: Juego de la cadena 25–30 mm, presión 28/32 psi y orden del desmontaje (cáliper en el eje, buje derecho, porta sprocket suelto): manual de usuario (pp. 107, 112-114 del PDF).
- Aprox.: Dibujo propio de TallerYa, adaptado de la rueda trasera de otra lámina del esquema: vista desde el lado de la cadena, proporciones aproximadas.
- Aprox.: La cadena, el piñón y el basculante son contexto, sin número; el cáliper trasero va en otra figura.
- Aprox.: Función exacta de las platinas (25) y los topes (28) del tensor: forma según el plano.
- Aprox.: Torques (eje, disco, sprocket) y espesor mínimo del disco: el manual de usuario no los trae («manual de servicio»).

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `owners-manual-apache-rtr160-4v.pdf` (manual de propietario, sin torques de chasis ni motor; 138 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 13 (impresa -, 2 piezas), 18 (impresa -, 2 piezas), 131 (impresa -, 2 piezas), 133 (impresa 90-17, 1 piezas), 134 (impresa -, 1 piezas), 135 (impresa -, 1 piezas)
  claves buscadas: apache, arandela, arandelas, arrastre, bloques, caucho, derecho, disco, izquierdo, llanta, platinas, porta, protector, retén, rodamiento, rueda, separador, sprocket, topes, tornillos, trasera, tuerca, tuercas, válvula · para más: `buscar_manual.py tvs-apache160-4v "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques de la tuerca del eje, los tornillos del disco y las tuercas del sprocket: el manual de usuario dice «torque especificado» sin cifra; falta el manual de servicio.
- Dónde va el segundo retén (12): el catálogo pide dos y el plano dibuja uno.
- Función exacta de las platinas (25) y los topes (28) del tensor.
- Contenido del kit de arrastre ref. 30 (NF321280).
- Espesor mínimo del disco trasero: manual de servicio.
