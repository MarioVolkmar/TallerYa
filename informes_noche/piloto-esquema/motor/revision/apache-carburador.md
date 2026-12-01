<!-- json e5c5febb1f40 -->
# Revisión rápida · apache-carburador

Carburador · TVS Apache RTR 160 4V · catálogo tvs-apache160-4v fig. 14 · página `motor/apache-carburador.html` · hermana `sport100-carburador` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 3 avisos.
  - aviso: ficha 1A: no dice que se vende en el kit 1 (ponlo en «cat»: «… · también en el kit ref. 1»)
  - aviso: armado transparente: 38·38 y 21·21 muy juntos (4.3 px de radio); solo se ven al tocar la pieza
  - aviso: v2.grupos[cuerpo]: «Desarmar» no mueve 1A
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 4.3 · 10: 5.0 · 11: 4.7 · 12: 4.8  → promedio 4.75

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 CARBURADOR (VERSIÓN HASTA 2020) ×1 · 1A Cuerpo del carburador ×1 · 2 Tornillos de la tapa ×2 · 3 Tapa del diafragma ×1 · 4 Resorte del diafragma ×1 · 5 Tornillos de la platina ×2 · 6 Platina de la aguja ×1 · 7 Resorte de la aguja ×1 · 8 Arandela plástica de la aguja ×1 · 9 Pin de la aguja ×1 · 11 Aguja del carburador ×1 · 12 Diafragma ×1 · 13 Campana ×1 · 14 Anillo de la campana ×1 · 15 Pin de seguridad ×1 · 16 Empaque ×1 · 17 O-rings del cuerpo ×2 · 19 O-ring de la aguja de aire ×1 · 20 Arandela de la aguja de aire ×1 · 21 Resorte de la aguja de aire ×1 · 22 Aguja de aire ×1 · 23 Pulverizador ×1 · 24 O-ring del pulverizador ×1 · 26 Boquerel de alta ×1 · 27 Boquerel de baja ×1 · 28 Resorte del tornillo del ralentí ×1 · 29 Arandela plástica del ralentí ×1 · 30 Tornillo del ralentí ×1 · 31 Aguja del flotador ×1 · 32 Flotador ×1 · 33 Tornillo del flotador ×1 · 34 Pasador del flotador ×1 · 35 Empaque de la taza ×1 · 36 Taza del carburador ×1 · 37 Tornillo de drenaje ×1 · 38 Tornillos de la taza ×2 · 39 Manguera de drenaje ×1 · 40 Manguera de ventilación ×1 · 41 Tornillo del boquerel ×1 · 50 Tornillos de la mariposa ×2 · 51 Platina de seguridad ×1

## Grupos (nombre (id); tornillería aparte)
- **Tapa y resorte** [tapa]: Tapa del diafragma (3), Tornillos de la tapa (2), Resorte del diafragma (4)
- **Diafragma, campana y aguja** [campana]: Diafragma (12), Campana (13), Anillo de la campana (14), Aguja del carburador (11), Tornillos de la platina (5), Platina de la aguja (6), Resorte de la aguja (7), Arandela plástica de la aguja (8), Pin de la aguja (9)
- **Cuerpo y mangueras** [cuerpo]: Cuerpo del carburador (1A), Manguera de ventilación (40), Platina de seguridad (51), Pin de seguridad (15), Empaque (16), O-rings del cuerpo (17), Tornillos de la mariposa (50)
- **Boquereles y pulverizador** [chicles]: Boquerel de alta (26), Boquerel de baja (27), Pulverizador (23), O-ring del pulverizador (24), Tornillo del boquerel (41)
- **Tornillos de ajuste** [ajuste]: Aguja de aire (22), Resorte de la aguja de aire (21), Arandela de la aguja de aire (20), O-ring de la aguja de aire (19), Tornillo del ralentí (30), Resorte del tornillo del ralentí (28), Arandela plástica del ralentí (29)
- **Taza, flotador y drenaje** [taza]: Taza del carburador (36), Empaque de la taza (35), Tornillos de la taza (38), Tornillo de drenaje (37), Manguera de drenaje (39), Flotador (32), Aguja del flotador (31), Pasador del flotador (34), Tornillo del flotador (33)

## Desarme
1. Fuera de la moto. Suelta cable y abrazaderas. Motor frío, llave cerrada, sin chispas: vacía la taza por el drenaje (37) y su manguera (39). Suelta la manguera de gasolina sobre un trapo y el respiradero (40). Al armar: que no gotee.
2. Tapa. Quita los dos tornillos (2) sujetando la tapa (3) con el dedo: el resorte (4) la empuja. Levántala derecha. Al armar: el resorte centrado en la campana y los tornillos parejos, sin pasarte.
3. Diafragma y campana. Saca la campana (13) tomándola del cilindro, nunca del diafragma (12): se rasga. Míralo contra la luz; con un poro, va nuevo. Saca el anillo (14) del borde del cuerpo. Al armar: la pestaña del diafragma en su muesca.
4. Aguja. Dentro de la campana, quita los tornillos (5) y la platina (6); saca el resorte (7) y la aguja (11) con su pin (9) y su arandela (8). Al armar: el pin en la misma ranura y la aguja recta.
5. Taza. Motor frío, sin chispas, trapo debajo: quita los tornillos (38) y baja la taza (36) con su empaque (35); el drenaje (37) y su manguera (39) salen solo si gotean. Al armar: empaque nuevo y que no gotee antes de prender.
6. Flotador. Afloja el tornillo (33) que traba el pasador (34), sácalo y levanta el flotador (32) con su aguja (31) colgada. Mira la punta: con un escalón o rayas no sella y la taza rebosa.
7. Boquereles. Desenrosca el boquerel de alta (26) y el de baja (27); saca el pulverizador (23) con su o-ring (24); el tornillo del boquerel (41), solo a fondo. Límpialos con limpiador y aire, nunca con alambre: agranda el orificio.
8. Ajuste. Cierra suave la aguja de aire (22) contando las vueltas; sácala con resorte (21), arandela (20) y o-ring (19), y el tornillo del ralentí (30) con resorte (28) y arandela (29). Al armar: mismas vueltas.
9. Cuerpo. Con gafas, sopla los pasos con limpiador y aire. Los tornillos (50) de la mariposa, la platina (51), el pin (15), el empaque (16) y los o-rings (17) salen solo si cambias su pieza. Al armar: o-rings nuevos.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **2 · Tornillos de la tapa** · reutiliza · media · TORNILLO TAPA DIAFRAGMA · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos tornillos que sujetan la tapa (3) del diafragma al cuerpo.
  - sirve: Aprietan la tapa contra el borde del diafragma (12) para que la cámara no pierda vacío.
  - porque: Se vuelven a usar si la cabeza y la rosca están sanas.
  - cuando: Revísalos cada vez que destapes el carburador.
  - fallas: maluso: Se aprietan de más y se barre la rosca del cuerpo.
  - sintomas: Tapa floja: la campana sube a medias y la moto no pasa de media.
  - arrastra: Tornillo flojo → la cámara pierde vacío → la moto no acelera.
  - conecta: 3, 12 · efectos: 0
- **3 · Tapa del diafragma** · reutiliza · media · TAPA DIA FRAGMA DE CARBURADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tapa redonda de arriba del carburador, con dos tornillos (2): cierra la cámara del diafragma (12).
  - sirve: Encierra el vacío encima del diafragma y le da apoyo al resorte (4) que empuja la campana (13) hacia abajo.
  - porque: Sana se vuelve a usar; rajada o torcida, va nueva.
  - cuando: Revísala cada vez que la quites: el borde debe asentar parejo.
  - fallas: golpe: Una caída la raja y la cámara pierde vacío.
  - sintomas: La moto no pasa de media aceleración.; Grieta o golpe en la tapa.
  - arrastra: Tapa rajada → la campana no sube → la moto se queda sin fuerza arriba.
  - conecta: 2, 4, 12 · efectos: 0
- **4 · Resorte del diafragma** · reutiliza · media · RESORTE DIAFRAGMA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El resorte largo entre la tapa (3) y la campana (13).
  - sirve: Empuja la campana hacia abajo: así solo sube cuando hay vacío suficiente, y baja sola al soltar el acelerador.
  - porque: Se cambia solo si está corto, torcido o cortado.
  - cuando: Revísalo cuando saques la campana.
  - fallas: fatiga: Con los años pierde fuerza, o alguien lo cortó.
  - sintomas: La moto se ahoga al abrir rápido el acelerador.; Responde lento al soltar.
  - arrastra: Resorte vencido → la campana sube de golpe → la moto se ahoga al acelerar.
  - conecta: 3, 13 · efectos: 0
- **5 · Tornillos de la platina** · reutiliza · media · TORNILLO PLACA DE AGUJA · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos tornillos pequeños dentro de la campana (13) que sujetan la platina (6) de la aguja.
  - sirve: Mantienen la aguja (11) en su sitio dentro de la campana.
  - porque: Sanos se vuelven a usar; barridos, van nuevos.
  - cuando: Revísalos cuando cambies la aguja.
  - fallas: maluso: Se barren con un destornillador que no es justo.
  - sintomas: La aguja baila o se sale de la campana.
  - arrastra: Tornillo flojo → la aguja se corre → mezcla rica o pobre.
  - conecta: 6, 11 · efectos: 0
- **6 · Platina de la aguja** · reutiliza · media · PLATINA SOP. AGUJA CORT. · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La platina que tapa la aguja por dentro de la campana (13), con dos tornillos (5).
  - sirve: Sujeta la aguja (11) y su resorte (7) para que suban y bajen con la campana.
  - porque: Plana se vuelve a usar; doblada, va nueva.
  - cuando: Revísala cuando cambies la aguja.
  - fallas: desgaste: Se dobla al armar a la fuerza.
  - sintomas: Mezcla rica o pobre aunque los boquereles estén limpios.
  - arrastra: Platina doblada → la aguja queda alta → mezcla rica.
  - conecta: 5, 7, 11 · efectos: 0
- **7 · Resorte de la aguja** · reutiliza · media · RESORTE AGUJA CORTINA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El resorte pequeño encima de la aguja (11), debajo de la platina (6).
  - sirve: Aprieta la aguja hacia abajo para que no vibre dentro de la campana.
  - porque: Se vuelve a usar; si se pierde, va nuevo.
  - cuando: Cuídalo cuando saques la aguja.
  - fallas: perdida: Se pierde al desarmar: es pequeño.
  - sintomas: Aceleración irregular a media marcha.
  - arrastra: Sin resorte → la aguja vibra y se gasta → mezcla irregular.
  - conecta: 11, 6 · efectos: 0
- **8 · Arandela plástica de la aguja** · cambia · media · ARANDELA PLASTICA AGUJA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela plástica de la aguja (11), junto a su pin (9).
  - sirve: Apoya la aguja en el fondo de la campana y la deja centrar.
  - porque: Es barata: aplastada o rajada, va nueva.
  - cuando: Revísala cuando cambies la aguja.
  - fallas: desgaste: Se aplasta o se raja con los años.
  - sintomas: Aguja con juego dentro de la campana.
  - arrastra: Arandela rota → la aguja queda torcida → gasta el pulverizador.
  - conecta: 11, 9 · efectos: 0
- **9 · Pin de la aguja** · reutiliza · media · PIN AGUJA CORTINA CARBURADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: Fija la altura de la aguja: en una ranura más alta o más baja cambia la mezcla a media aceleración.
  - porque: Se vuelve a usar en la misma ranura; la ranura de fábrica va en el manual de servicio.
  - cuando: Anota su ranura antes de sacarlo.
  - fallas: mal ajuste: Se cambia de ranura al armar sin anotar dónde estaba.
  - sintomas: Mezcla rica o pobre a media aceleración después de una limpieza.
  - arrastra: Pin en otra ranura → mezcla rica → bujía negra y más consumo.
  - conecta: 11, 8 · efectos: 0
- **11 · Aguja del carburador** · cambia · media · AGUJA CARBURADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La aguja cónica que cuelga de la campana (13) y entra en el pulverizador (23).
  - sirve: Sube con la campana y, como es cónica, destapa más el pulverizador: dosifica la gasolina a media aceleración.
  - porque: Gastada no se repara: va nueva, y revisa el pulverizador.
  - cuando: Revísala cuando limpies el carburador.
  - fallas: desgaste: La punta se gasta de un lado por el roce con el pulverizador.
  - sintomas: Mezcla rica: humo negro y bujía con hollín.; Tirones a media marcha.
  - arrastra: Aguja gastada → mezcla rica a media marcha → más consumo.
  - conecta: 13, 23, 9, 6 · efectos: 0
- **12 · Diafragma** · cambia · media · DIAFRAGMA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La membrana de caucho pegada arriba de la campana (13); su borde queda apretado entre la tapa (3) y el cuerpo.
  - sirve: Separa la cámara de arriba, con vacío, de la de abajo, con aire a presión normal: esa diferencia sube la campana.
  - porque: Un poro ya deja escapar el vacío: no se parcha, va nuevo.
  - cuando: Míralo contra la luz cada vez que destapes el carburador.
  - fallas: edad: El caucho se reseca y se raja con la gasolina vieja.; maluso: Se rasga al sacar la campana jalando del caucho.
  - sintomas: La moto va bien despacio, pero no pasa de media.; Se ahoga al acelerar a fondo.
  - arrastra: Diafragma roto → la campana no sube → la moto se queda sin fuerza arriba.
  - conecta: 13, 3, 4 · efectos: 0
- **13 · Campana** · repara · media · CAMPANA DE CARBURADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El cilindro que sube y baja dentro del cuerpo, bajo la tapa (3), con el diafragma (12) arriba y la aguja (11) abajo. No va colgada del cable.
  - sirve: Abre más o menos el paso del aire según el vacío del motor: el acelerador mueve la mariposa y la campana la sigue sola.
  - porque: Pegada se limpia; rayada o con juego, va nueva.
  - cuando: Revísala si la moto ya no sube de vueltas como antes.
  - fallas: mugre: Barniz de gasolina vieja que la frena en la torre.; (heredado)
  - sintomas: La moto no pasa de media aceleración.; Tirones al acelerar.
  - arrastra: Campana pegada → no sube → la moto se queda sin fuerza arriba.
  - conecta: 12, 4, 11 · efectos: 0
- **14 · Anillo de la campana** · cambia · media · ANILLO CORTINA CARBURADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El anillo que el catálogo llama «anillo cortina»; en el plano va entre la campana (13) y el cuerpo.
  - sirve: Sella el borde de arriba del cuerpo, alrededor de la campana, para que no se escape el vacío; su función exacta va en el manual de servicio.
  - porque: Es barato: duro o deformado, va nuevo.
  - cuando: Revísalo cuando saques la campana.
  - fallas: edad: Se endurece o se deforma con los años.
  - sintomas: La campana sube a medias.
  - arrastra: Anillo deformado → escape de vacío → la campana no sube del todo.
  - conecta: 13, 12 · efectos: 0
- **15 · Pin de seguridad** · reutiliza · taller · PIN SEGURIDAD · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un pin pequeño del cuerpo; en el plano del catálogo va arriba a la izquierda, junto al empaque (16).
  - sirve: Traba una pieza del cuerpo para que no gire ni se salga; el catálogo no dice cuál.
  - porque: Se vuelve a usar; si se pierde, va nuevo.
  - cuando: Solo sale si cambias la pieza que traba.
  - fallas: perdida: Se pierde al desarmar.
  - sintomas: Una pieza del cuerpo con juego.
  - arrastra: Sin pin → la pieza gira → escape o mal ajuste.
  - conecta: 16, 1A · efectos: 0
- **16 · Empaque** · cambia · taller · EMAPAQUE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un empaque pequeño del cuerpo; en el plano del catálogo va arriba a la izquierda, junto al pin de seguridad (15).
  - sirve: Sella esa unión para que no entre aire ni salga gasolina.
  - porque: Cuando sale, va nuevo.
  - cuando: Cámbialo si gotea o cada vez que lo saques.
  - fallas: edad: Se aplasta y se endurece.
  - sintomas: Humedad de gasolina en esa unión.
  - arrastra: Empaque duro → escape → mezcla pobre o goteo.
  - conecta: 15, 17, 1A · efectos: 0
- **17 · O-rings del cuerpo** · cambia · taller · ORING · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos o-rings del cuerpo; en el plano del catálogo, uno va junto al empaque (16) y el otro en el eje de la mariposa.
  - sirve: Sellan esas uniones contra el aire y la gasolina.
  - porque: Van nuevos cada vez que salen.
  - cuando: Cámbialos si sacas su pieza.
  - fallas: edad: El caucho se endurece con la gasolina y el calor.
  - sintomas: Ralentí que sube y baja.; Humedad de gasolina en el cuerpo.
  - arrastra: O-ring duro → entra aire → ralentí inestable.
  - conecta: 16, 50, 1A · efectos: 0
- **19 · O-ring de la aguja de aire** · cambia · taller · ORING AGUJA AIRE CARBURADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El o-ring pequeño en la punta de la aguja de aire (22).
  - sirve: Sella la aguja para que no entre aire por la rosca.
  - porque: Es barato: va nuevo cada vez que sacas la aguja de aire.
  - cuando: Cámbialo cuando saques la aguja de aire.
  - fallas: edad: Se endurece o se queda pegado en el fondo del hueco.
  - sintomas: El ralentí no se deja ajustar.
  - arrastra: O-ring perdido → entra aire → el ralentí no se estabiliza.
  - conecta: 22, 20 · efectos: 0
- **1A · Cuerpo del carburador** · repara · taller · CARBURADOR (VERSIÓN ACTUAL) · 1 pieza · la versión hasta 2020 es la ref. 1 (N9042580) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El cuerpo de aluminio con el paso del aire, la mariposa, la mitad de abajo de la cámara del diafragma y los pasos de los boquereles. Es la versión actual.
  - sirve: Mezcla el aire con la gasolina: por dentro lleva los pasos finos que alimentan los boquereles.
  - porque: Se limpia con limpiador y aire; con una rosca o la cámara dañada, va el carburador completo.
  - cuando: Límpialo si prende mal o se apaga después de que la moto estuvo parada.
  - fallas: mugre: La gasolina vieja deja barniz que tapa los pasos finos.; golpe: Una oreja o una rosca rota por apretar de más.
  - sintomas: Prende mal o se apaga en ralentí aunque limpiaste los boquereles.; Huele a gasolina o gotea por una unión.
  - arrastra: Pasos tapados → ralentí que se cae → la moto se apaga en los semáforos.
  - conecta: 36, 13, 26, 22 · efectos: 0
- **20 · Arandela de la aguja de aire** · reutiliza · taller · ARANDELA AGUJA AIRE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela entre el resorte (21) y el o-ring (19) de la aguja de aire.
  - sirve: Apoya el resorte y empuja el o-ring contra su asiento.
  - porque: Se vuelve a usar; si se queda adentro, sácala antes de armar.
  - cuando: Revisa que salga con la aguja de aire.
  - fallas: perdida: Se queda en el fondo del hueco al sacar la aguja.
  - sintomas: El o-ring no sella.
  - arrastra: Arandela olvidada adentro → la aguja no asienta → ralentí inestable.
  - conecta: 22, 19, 21 · efectos: 0
- **21 · Resorte de la aguja de aire** · reutiliza · taller · RESORTE AGUJA AIRE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El resorte en el vástago de la aguja de aire (22).
  - sirve: Frena la aguja para que no gire con la vibración.
  - porque: Se cambia si está corto o roto.
  - cuando: Revísalo cuando saques la aguja de aire.
  - fallas: fatiga: Pierde tensión con los años.
  - sintomas: El ajuste del ralentí se pierde solo.
  - arrastra: Resorte flojo → la aguja gira sola → el ralentí cambia.
  - conecta: 22, 20 · efectos: 0
- **22 · Aguja de aire** · reutiliza · taller · AGUJA DE AIRE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tornillo con punta del costado del cuerpo, con su resorte (21), su arandela (20) y su o-ring (19): regula la mezcla del circuito de baja.
  - sirve: Al cerrarla o abrirla cambias qué tan rica queda la mezcla en ralentí y casi sin acelerar.
  - porque: Sana se vuelve a usar; las vueltas de fábrica van en el manual de servicio.
  - cuando: Ajústala solo si el ralentí queda mal después de limpiar.
  - fallas: mal ajuste: Alguien la movió sin contar vueltas.; golpe: Apretarla a fondo daña la punta y su asiento.
  - sintomas: (heredado); (heredado)
  - arrastra: Mal ajustada → el ralentí se cae o el motor queda rico.
  - conecta: 21, 20, 19, 27 · efectos: 0
- **23 · Pulverizador** · repara · taller · PULVERIZADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tubo de bronce con agujeros encima del boquerel de alta (26); por él entra la aguja (11).
  - sirve: Mezcla la gasolina con un poco de aire antes de soltarla al paso del aire.
  - porque: Tapado se limpia; ovalado, va nuevo junto con la aguja.
  - cuando: Revísalo cuando cambies la aguja.
  - fallas: desgaste: La aguja lo ovala con el roce.; mugre: Agujeros tapados por barniz.
  - sintomas: Mezcla rica a media marcha.; Tirones al acelerar.
  - arrastra: Pulverizador ovalado → mezcla rica → bujía negra.
  - conecta: 26, 24, 11 · efectos: 0
- **24 · O-ring del pulverizador** · cambia · taller · ORING PULVERIZADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El o-ring que sella el pulverizador (23) en su hueco del cuerpo.
  - sirve: Evita que pase gasolina por fuera del pulverizador.
  - porque: Va nuevo cada vez que sale el pulverizador.
  - cuando: Cámbialo al sacar el pulverizador.
  - fallas: edad: Se endurece y deja pasar.
  - sintomas: Mezcla rica que no cede con los boquereles limpios.
  - arrastra: O-ring duro → pasa gasolina de más → mezcla rica.
  - conecta: 23 · efectos: 0
- **26 · Boquerel de alta** · repara · taller · BOQUEREL DE ALTA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El chiclé de bronce que se enrosca debajo del pulverizador (23), dentro de la taza.
  - sirve: Su orificio calibrado limita cuánta gasolina pasa con el acelerador abierto.
  - porque: Tapado se limpia con limpiador y aire; agrandado, va nuevo del mismo número (el número va en el manual de servicio).
  - cuando: Límpialo si la moto se apaga al acelerar.
  - fallas: mugre: Agua o mugre de la taza lo tapa.; maluso: Limpiarlo con alambre agranda el orificio.
  - sintomas: La moto se apaga o tironea al acelerar a fondo.; Falta de fuerza arriba.
  - arrastra: Boquerel tapado → mezcla pobre arriba → el motor se calienta.
  - conecta: 23, 36 · efectos: 0
- **27 · Boquerel de baja** · repara · taller · BOQUEREL DE BAJA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El chiclé delgado que alimenta el ralentí; se ve al bajar la taza (36).
  - sirve: Deja pasar la poca gasolina del ralentí y del primer toque del acelerador.
  - porque: Tapado se limpia; si sigue tapado, va nuevo.
  - cuando: Límpialo si la moto estuvo parada más de un mes.
  - fallas: mugre: Es el orificio más fino: lo tapa primero la gasolina vieja.
  - sintomas: La moto no se sostiene en ralentí.; Prende solo con el choke puesto.
  - arrastra: Boquerel tapado → el ralentí se cae → la moto se apaga en los semáforos.
  - conecta: 22, 36 · efectos: 0
- **28 · Resorte del tornillo del ralentí** · reutiliza · media · RESORTE TORNILLO MÍNIMA(RALENTÍ) · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El resorte en el vástago del tornillo del ralentí (30).
  - sirve: Frena el tornillo para que no gire con la vibración.
  - porque: Se cambia si está corto o roto.
  - cuando: Revísalo cuando saques el tornillo.
  - fallas: fatiga: Pierde tensión con los años.
  - sintomas: El ralentí cambia solo con los días.
  - arrastra: Resorte flojo → el tornillo gira → el ralentí sube o baja.
  - conecta: 30, 29 · efectos: 0
- **29 · Arandela plástica del ralentí** · cambia · media · ARANDELA PLÁSTICA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela plástica del tornillo del ralentí (30).
  - sirve: Apoya el resorte (28) contra el cuerpo.
  - porque: Es barata: rajada, va nueva.
  - cuando: Revísala cuando saques el tornillo.
  - fallas: desgaste: Se raja con el calor.
  - sintomas: El resorte roza y el tornillo se traba.
  - arrastra: Arandela rota → el resorte se clava → el ajuste se pierde.
  - conecta: 30, 28 · efectos: 0
- **30 · Tornillo del ralentí** · reutiliza · media · TORNILLO DE MÍNIMO(RALENTÍ) · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tornillo grande con resorte del costado: es el tope de la mariposa.
  - sirve: Fija cuánto queda abierta la mariposa con el acelerador suelto, y así las vueltas del ralentí.
  - porque: Se ajusta; las rpm del ralentí van en el manual de servicio.
  - cuando: Ajústalo con el motor caliente, después de limpiar.
  - fallas: mal ajuste: Se sube para tapar otra falla, como el boquerel de baja tapado.
  - sintomas: Ralentí alto que no baja.; (heredado)
  - arrastra: Tope muy abierto → ralentí alto → la moto jala al meter el cambio.
  - conecta: 28, 29, 22 · efectos: 0
- **31 · Aguja del flotador** · cambia · taller · AGUJA DE FLOTADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La aguja con punta de caucho que cuelga del flotador (32).
  - sirve: Cierra la entrada de gasolina cuando la taza se llena.
  - porque: Con escalón o rayas no sella: va nueva.
  - cuando: Revísala si la taza rebosa o gotea.
  - fallas: (heredado); (heredado)
  - sintomas: Gotea por la manguera de drenaje.; Huele a gasolina y la bujía se ahoga.
  - arrastra: Aguja que no sella → la taza rebosa → gasolina sobre el motor caliente.
  - conecta: 32, 34 · efectos: 0
- **32 · Flotador** · cambia · taller · FLOTADOR DE CARBURADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El flotador de plástico dentro de la taza (36), con su pasador (34).
  - sirve: Sube con la gasolina y empuja la aguja (31) contra su asiento: mantiene el nivel siempre igual.
  - porque: Rajado o pesado no se repara: va nuevo.
  - cuando: Revísalo cuando bajes la taza.
  - fallas: golpe: Se raja, le entra gasolina y ya no flota.; desgaste: El pasador ovala su oreja.
  - sintomas: La taza rebosa.; Se ahoga y la bujía sale negra.
  - arrastra: Flotador pesado → nivel alto → mezcla rica y goteo.
  - conecta: 31, 34, 36 · efectos: 0
- **33 · Tornillo del flotador** · reutiliza · taller · TORNILLO FLOTADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tornillo pequeño que traba el pasador (34) del flotador.
  - sirve: Evita que el pasador se salga con la vibración.
  - porque: Sano se vuelve a usar; barrido, va nuevo.
  - cuando: Revísalo cuando saques el flotador.
  - fallas: maluso: Se barre la cabeza con un destornillador que no es justo.
  - sintomas: El flotador se suelta dentro de la taza.
  - arrastra: Tornillo flojo → el pasador se sale → la taza rebosa.
  - conecta: 34, 32 · efectos: 0
- **34 · Pasador del flotador** · reutiliza · taller · PIN DE FLOTADOR(PASADOR) · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El pasador en el que gira el flotador (32).
  - sirve: Es el eje del flotador: debe girar libre y sin juego.
  - porque: Recto y liso se vuelve a usar.
  - cuando: Revísalo cuando saques el flotador.
  - fallas: desgaste: Se ovala o se tuerce y el flotador cae torcido.
  - sintomas: El flotador se traba y la taza rebosa o se vacía.
  - arrastra: Pasador torcido → el flotador se traba → rebose.
  - conecta: 32, 33 · efectos: 0
- **35 · Empaque de la taza** · cambia · taller · EMPAQUE CUBA CARBURADOR(TAZA) · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El empaque entre la taza (36) y el cuerpo.
  - sirve: Sella la taza para que no gotee.
  - porque: Va nuevo cada vez que bajas la taza.
  - cuando: Cámbialo cada vez que abras la taza.
  - fallas: edad: Se endurece y se encoge con la gasolina.
  - sintomas: Gotea por el borde de la taza.
  - arrastra: Empaque duro → gotera → gasolina sobre el motor caliente.
  - conecta: 36, 38 · efectos: 0
- **36 · Taza del carburador** · repara · taller · FLOTADOR DE CARBURADOR · 1 pieza · por el plano es la taza (cuba): la tabla le repite el nombre y el código M1040340 del flotador (32) · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La taza (cuba) de abajo, donde se guarda la gasolina con el flotador (32). El catálogo le repite por error el nombre y el código del flotador.
  - sirve: Guarda un nivel fijo de gasolina para los boquereles.
  - porque: Sucia se limpia; rajada, va nueva: pídela con el plano, no por el código repetido.
  - cuando: Vacíala y límpiala si la moto estuvo parada o se apaga.
  - fallas: mugre: Agua y sedimento se asientan en el fondo.; golpe: Una rosca barrida por apretar de más.
  - sintomas: Gotea por el borde o por el drenaje.; Mugre o agua en el fondo.
  - arrastra: Agua en la taza → tapa el boquerel de baja → la moto se apaga.
  - conecta: 35, 38, 37, 32 · efectos: 0
- **37 · Tornillo de drenaje** · reutiliza · facil · TORNILLO DRENAJE CARBURADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tornillo del fondo de la taza (36), con su manguera (39).
  - sirve: Al aflojarlo vacías la taza sin desarmar.
  - porque: Se vuelve a usar; si su asiento gotea, va nuevo.
  - cuando: Úsalo para vaciar la taza antes de guardar la moto o de desarmar.
  - fallas: maluso: Apretarlo de más daña su asiento.
  - sintomas: Gotea por la manguera con la moto quieta.
  - arrastra: Drenaje flojo → gotera → gasolina sobre el motor caliente.
  - conecta: 36, 39 · efectos: 0
- **38 · Tornillos de la taza** · reutiliza · taller · TORNILLO DE CUBA CARBURADOR(TAZA) · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos tornillos que sujetan la taza (36) al cuerpo.
  - sirve: Aprietan la taza parejo contra su empaque (35).
  - porque: Sanos se vuelven a usar; barridos, van nuevos.
  - cuando: Apriétalos parejo, sin pasarte, cada vez que cierres la taza.
  - fallas: maluso: Se barren o se pasan de apriete.
  - sintomas: Gotea por una esquina de la taza.
  - arrastra: Tornillo flojo → gotera → gasolina sobre el motor caliente.
  - conecta: 36, 35 · efectos: 0
- **39 · Manguera de drenaje** · reutiliza · facil · MANGUERA DRENAJE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La manguera delgada que baja del drenaje (37).
  - sirve: Lleva la gasolina que drenas, o la que rebosa, lejos del motor caliente.
  - porque: Sana se vuelve a usar; rajada, va nueva.
  - cuando: Revísala cuando laves la moto.
  - fallas: edad: Se reseca y se raja.
  - sintomas: Gotea por la punta con la moto quieta: la aguja del flotador no sella.
  - arrastra: Manguera rajada → la gasolina cae sobre el motor → riesgo de incendio.
  - conecta: 37, 36 · efectos: 0
- **40 · Manguera de ventilación** · reutiliza · facil · MANGUERA DE VENTILACIÓN · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La manguera que sale del cuerpo y deja respirar la taza.
  - sirve: Iguala la presión de la taza con la de afuera para que la gasolina baje pareja.
  - porque: Sana se vuelve a usar; rajada, va nueva.
  - cuando: Revisa que no quede doblada cada vez que montes el carburador.
  - fallas: maluso: Queda doblada o pellizcada al montar el carburador.
  - sintomas: La moto se ahoga o se apaga si la manguera queda doblada o tapada.
  - arrastra: Manguera tapada → la taza no respira → la moto se ahoga.
  - conecta: 36, 1A · efectos: 0
- **41 · Tornillo del boquerel** · reutiliza · taller · TORNILLO BOQUEREL · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Un tornillo de bronce del costado del cuerpo que el catálogo llama «tornillo boquerel».
  - sirve: Cierra el acceso a un paso de gasolina del cuerpo; su función exacta va en el manual de servicio.
  - porque: Se vuelve a usar si la cabeza y la rosca están sanas.
  - cuando: Solo sale para limpiar el cuerpo a fondo.
  - fallas: maluso: Se barre la cabeza con un destornillador que no es justo.
  - sintomas: Humedad de gasolina en el costado del carburador.
  - arrastra: Tornillo flojo → escape → olor a gasolina.
  - conecta: 1A, 26 · efectos: 0
- **50 · Tornillos de la mariposa** · reutiliza · taller · TORNILLO · 2 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Dos tornillos pequeños que sujetan la mariposa a su eje, dentro del paso del aire.
  - sirve: Mantienen firme la mariposa, la tapa que abre el acelerador.
  - porque: No se tocan al limpiar; si los sacas, van con fijador de roscas.
  - cuando: Solo salen si cambias la mariposa o su eje.
  - fallas: perdida: Un tornillo flojo puede caer al motor.
  - sintomas: Ralentí que no baja.; Ruido metálico en el carburador.
  - arrastra: Tornillo flojo → cae al motor → daña una válvula o el pistón.
  - conecta: 1A, 17 · efectos: 0
- **51 · Platina de seguridad** · reutiliza · taller · PLATINA SEGURIDAD · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Una platina pequeña de afuera del cuerpo.
  - sirve: Traba una pieza del cuerpo para que no se afloje; el catálogo no dice cuál.
  - porque: Plana se vuelve a usar; doblada, va nueva.
  - cuando: Revísala cuando desmontes el carburador.
  - fallas: golpe: Se dobla con un golpe.
  - sintomas: Una pieza del cuerpo con juego.
  - arrastra: Platina doblada → la pieza se afloja → escape o mal ajuste.
  - conecta: 1A · efectos: 0

## Cómo funciona
1. 1 · Abres la llave. La gasolina baja del tanque y entra por la aguja del flotador (31), abierta porque el flotador (32) está abajo. La taza se va llenando.
2. 2 · Taza llena. El flotador sube con la gasolina y empuja la aguja contra su asiento: cierra la entrada. Así el nivel queda siempre igual.
3. 3 · Ralentí. La mariposa está casi cerrada y la campana (13) abajo. El aire que pasa junto a la mariposa chupa gasolina por el boquerel de baja (27): poca, la del ralentí, que se afina con la aguja de aire (22).
4. 4 · Aceleras. El cable abre la mariposa, no la campana. Entra más aire por debajo de la campana, va más rápido y su presión baja: ahí nace el vacío.
5. 5 · El vacío sube la campana. Por el agujero de la campana el vacío llega encima del diafragma (12); abajo hay aire a presión normal y lo empuja: la campana sube contra el resorte (4) y la aguja (11) destapa el pulverizador (23).
6. 6 · A fondo. Con la mariposa toda abierta y la campana arriba, manda el boquerel de alta (26). El nivel baja un poco y la aguja del flotador abre para reponer.
7. 7 · Diafragma roto. El vacío se escapa por la raja y la campana casi no sube aunque abras todo: la moto va bien despacio, pero no pasa de media y se ahoga a fondo.

## Si falla
- **Diafragma rajado**: Diafragma: Un poro o una raja en el caucho deja escapar el vacío de la cámara. → Campana: La campana ya no sube, o sube a medias, aunque abras el acelerador. → Aguja del carburador: La aguja se queda tapando el pulverizador: la moto va bien despacio, pero no pasa de media y se ahoga a fondo.
- **Aguja del flotador rayada**: Aguja del flotador: La punta se marca con los años y deja de sellar. → Flotador: Aunque el flotador suba y empuje, la aguja rayada no sella: la taza rebosa. → Manguera de drenaje: La gasolina que sobra sale por la manguera (39) de drenaje y puede caer sobre el motor caliente: riesgo de incendio.
- **Agua en la gasolina**: Taza del carburador: El agua, más pesada que la gasolina, se asienta en el fondo de la taza. → Boquerel de baja: Tapa primero el boquerel de baja, el más fino: el ralentí se cae. → Boquerel de alta: Si sigue, llega al boquerel de alta: la moto se apaga al acelerar.

## Cuándo
- Cambiar el filtro de aire: Cada 12.000 km. Con polvo, antes: un filtro tapado deja la mezcla rica. · Manual de usuario TVS Apache RTR 160 4V TFT (TVS Motor Company, India, en inglés; versión de inyección), copia entregada por el usuario; 'Periodic Maintenance Schedule' (págs. 91-94 del PDF; servicios a 500-750, 5.000-6.000, 11.500-12.000 km y luego cada 6.000 km o 6 meses), fila 'Air cleaner element' y pág. 87 (reemplazar cada 12.000 km); consultado el 28-nov-2026 Seguro
- Cambiar la bujía: Cada 12.000 km o 1 año. Mírala antes: negra de hollín avisa mezcla rica. · Manual de usuario TVS Apache RTR 160 4V TFT (TVS Motor Company, India, en inglés; versión de inyección), copia entregada por el usuario; 'Periodic Maintenance Schedule' (págs. 91-94 del PDF; servicios a 500-750, 5.000-6.000, 11.500-12.000 km y luego cada 6.000 km o 6 meses), fila 'Spark plug' y pág. 101 (reemplazar cada 12.000 km o 1 año); referencia en la pág. 133; consultado el 28-nov-2026 Seguro
- Limpiar el carburador: Si prende mal o se apaga. También tras más de un mes parada. Es trabajo de taller. · Práctica de taller: el manual de usuario que tenemos es de la versión de inyección y no trae el carburador. Aprox.

## Fuentes y certezas
- Seguro: Números, nombres, códigos y cantidades de las piezas: catálogo de partes TVS Apache RTR 160 4V (Colombia, 2026), fig. 14 «Carburador» (pp. 19-20 del catálogo; 35-36 del PDF), versión actual 1A; la ref. 36 se lee como la taza por el plano.
- Seguro: Filtro de aire cada 12.000 km y bujía cada 12.000 km o 1 año: manual de usuario (India), cronograma (pp. 91-94 del PDF).
- Aprox.: Vista, proporciones y lugar de cada pieza dentro del cuerpo: deducidos del plano; el arte parte del carburador de otra lámina TallerYa y el diafragma y la campana son dibujos propios.
- Aprox.: Para qué sirven el pin de seguridad (15), el empaque (16), los o-rings (17), el tornillo del boquerel (41) y la platina de seguridad (51): el catálogo solo los nombra.
- Aprox.: Números de los boquereles, ranura del pin de la aguja, vueltas de la aguja de aire y rpm del ralentí: el manual de usuario que tenemos es de la versión de inyección y no los trae («manual de servicio»).

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `owners-manual-apache-rtr160-4v.pdf` (manual de propietario, sin torques de chasis ni motor; 138 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 130 (impresa -, 1 piezas), 131 (impresa -, 1 piezas), 132 (impresa -, 1 piezas), 133 (impresa 90-17, 1 piezas), 134 (impresa -, 1 piezas), 135 (impresa -, 1 piezas)
  claves buscadas: aguja, anillo, apache, arandela, boquerel, campana, carburador, cuerpo, diafragma, empaque, flotador, manguera, pasador, platina, pulverizador, resorte, rings, seguridad, tornillo, tornillos · para más: `buscar_manual.py tvs-apache160-4v "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Números de los boquereles de alta y baja, ranura del pin de la aguja, vueltas de la aguja de aire y rpm del ralentí: falta el manual de servicio de la versión con carburador.
- La ref. 36 del catálogo repite el nombre y el código del flotador (M1040340); por el plano es la taza: confirmar el código real con TVS.
- Función exacta del pin de seguridad (15), el empaque (16), los o-rings (17), el tornillo del boquerel (41) y la platina de seguridad (51).
- Fila de «Cuándo» para limpiar el carburador sin plazo del manual: el de usuario es de la versión de inyección.
- Las refs. 25 y 52 del plano no tienen fila en la tabla del catálogo.
