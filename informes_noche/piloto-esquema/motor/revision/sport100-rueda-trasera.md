<!-- json d48353677788 -->
# Revisión rápida · sport100-rueda-trasera

Rueda trasera y corona · TVS Sport 100 · catálogo tvs-sport100 fig. 30 · página `motor/sport100-rueda-trasera.html` · hermana `crypton-rueda-trasera` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 2 avisos.
  - aviso: armado transparente: 15·15 y 20·20 muy juntos (0.4 px de radio); solo se ven al tocar la pieza
  - aviso: v2.grupos[eje]: el paso 0 no mueve ninguna pieza del grupo
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 4.3 · 10: 5.0 · 11: 4.7 · 12: 4.8  → promedio 4.8

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Tuerca del eje ×1 · 2 Arandela del eje ×1 · 3 Tornillo de la leva ×1 · 4 Leva del freno ×1 · 5 Arandela de la tuerca de la leva ×1 · 6 Arandela de la leva interna ×1 · 7 O-ring de la leva interna ×1 · 8 Buje del eje (lado del freno) ×1 · 9 Portabandas (plato del freno) ×1 · 10 Tuerca de la leva ×1 · 11 Leva interna ×1 · 12 Bandas del freno ×1 · 13 Rodamientos de la rueda ×2 · 14 Buje separador ×1 · 15 Retenedor del cubo ×1 · 17 Llanta trasera ×1 · 19 Rin trasero ×1 · 20 Buje largo del porta sprocket ×1 · 21 Cauchos del cubo ×1 · 23 Porta sprocket ×1 · 24 Corona (sprocket) ×1 · 25 Arandelas de seguro de la corona ×2 · 26 Tuercas de la corona ×4 · 27 Rodamiento del porta sprocket ×1 · 28 Buje del porta sprocket ×1 · 29 Arandela de la tuerca grande ×1 · 30 Tuerca grande del porta sprocket ×1 · 31 Eje de la rueda ×1

## Grupos (nombre (id); tornillería aparte)
- **Eje, tuerca y buje** [eje]: Eje de la rueda (31), Buje del eje (lado del freno) (8) · Tuerca y arandela del eje (1, 2)
- **Porta sprocket, corona y cauchos** [arrastre]: Porta sprocket (23), Corona (sprocket) (24), Cauchos del cubo (21), Retenedor del cubo (15), Buje largo del porta sprocket (20), Buje del porta sprocket (28), Rodamiento del porta sprocket (27) · Tuercas y arandelas de la corona (26, 25) · Tuerca grande y arandela del porta sprocket (30, 29)
- **Freno de tambor** [freno]: Portabandas (plato del freno) (9), Bandas del freno (12), Leva del freno (4), Leva interna (11), Arandela de la leva interna (6), O-ring de la leva interna (7) · Tornillo, arandela y tuerca de la leva (3, 5, 10)
- **Rin, llanta y rodamientos** [rueda]: Rin trasero (19), Llanta trasera (17), Rodamientos de la rueda (13), Rodamientos de la rueda (13b), Buje separador (14)

## Desarme
1. Varilla. Motor apagado, en neutro y en el gato central. Quita la tuerca de ajuste de la varilla del freno y pisa el pedal para sacar la varilla de la leva (4).
2. Eje. Quita la tuerca (1) y la arandela (2) del lado del freno y saca el eje (31) por el lado de la cadena; recoge el buje del eje (8) del lado del freno. Saca la rueda hacia el freno: el cubo se separa de las uñas del porta sprocket (23). Al armar: el plato en su tope.
3. Freno de tambor. Saca el plato (9); limpia el polvo con trapo húmedo, sin soplarlo. Quita las bandas (12). Marca leva (4) y leva interna (11); suelta tuerca (10), arandela (5) y tornillo (3) y saca las levas y la arandela (6). Al armar: marcas alineadas y o-ring (7) nuevo.
4. Porta sprocket. Afloja la tuerca (30) grande y los tensores y saca la cadena de la corona (24). Quita la tuerca y su arandela (29) y saca el porta sprocket (23) con la corona, el buje corto (28) y el buje largo (20).
5. Corona y rodamiento. Endereza las arandelas (25) y quita en cruz las tuercas (26): sale la corona. Saca el buje largo (20) y bota el rodamiento (27) con botador. Revisa el retenedor (15) y los cauchos (21). Al armar: rodamiento nuevo y tuercas en cruz.
6. Rodamientos. Saca uno de los rodamientos (13) con extractor, el separador (14) y el otro. Cambiar la llanta (17) es trabajo de desmontadora. Al armar: rodamientos nuevos, empujados por la pista de afuera.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Tuerca del eje** · reutiliza · basico · Tuerca Eje Tras M12 · 1 pieza
  - que: La tuerca que cierra el eje (31) del lado del freno, contra su arandela (2).
  - sirve: Aprieta el eje y deja la rueda firme.
  - porque: Se reutiliza si la rosca está sana.
  - cuando: Apriétala cada vez que ajustes la cadena; torque: manual de servicio.
  - fallas: floja: Sin el torque, el eje se corre y la cadena se afloja.
  - sintomas: La rueda se siente suelta o la cadena se destiempla sola.
  - arrastra: Tuerca floja → el eje (31) se corre → la cadena se destiempla y salta.
  - conecta: 2, 31 · efectos: 0
- **2 · Arandela del eje** · reutiliza · basico · Arandela 12.5X30X3.2 · 1 pieza
  - que: (heredado)
  - sirve: Reparte el apriete de la tuerca.
  - porque: Se reutiliza si está plana.
  - cuando: Mírala cada vez que saques el eje.
  - fallas: deformada: Apretada de más se dobla.
  - sintomas: Marcas en el basculante.
  - arrastra: — falta
  - conecta: 1, 31 · efectos: 0
- **3 · Tornillo de la leva** · reutiliza · media · Tornillo Campana M6X33 · 1 pieza
  - que: El tornillo M6 que cierra la leva (4) sobre la leva interna (11).
  - sirve: Aprieta la leva sobre la leva interna.
  - porque: Se reutiliza si la rosca está sana.
  - cuando: Revisa el apriete al ajustar el freno.
  - fallas: flojo: Flojo, la leva patina.
  - sintomas: La leva se corre y el pedal se pone largo.
  - arrastra: — falta
  - conecta: 4, 10 · efectos: 0
- **4 · Leva del freno** · reutiliza · media · Leva Portabandas · 1 pieza
  - que: El brazo de afuera del plato (9) donde llega la varilla del pedal; gira la leva interna (11).
  - sirve: Gira la leva interna (11) cuando pisas el pedal.
  - porque: Se reutiliza; con las estrías comidas, va nueva.
  - cuando: Revisa el juego libre del pedal en cada mantenimiento.
  - fallas: marca: Mal puesta en las estrías, queda corrida.; seca: Sin grasa, se pega.
  - sintomas: Pedal largo aunque ajustes la tuerca.; La leva no vuelve sola.
  - arrastra: Leva corrida → la leva interna no abre del todo → el freno no agarra.
  - conecta: 11, 3, 6, 9 · efectos: 0
- **5 · Arandela de la tuerca de la leva** · reutiliza · media · Arandela 6.5X13X1 · 1 pieza
  - que: La arandela de 6,5 mm bajo la tuerca de la leva (10).
  - sirve: Reparte el apriete de la tuerca.
  - porque: Se reutiliza si está plana.
  - cuando: Revísala al soltar la leva.
  - fallas: perdida: Se pierde al desarmar.
  - sintomas: La tuerca se afloja.
  - arrastra: — falta
  - conecta: 10, 3 · efectos: 0
- **6 · Arandela de la leva interna** · reutiliza · media · Arandela 14.5X22X1.6 · 1 pieza
  - que: La arandela de 14,5 mm entre la leva (4) y el plato (9).
  - sirve: Deja girar la leva sin rozar.
  - porque: Se reutiliza si está plana.
  - cuando: Revísala al soltar la leva.
  - fallas: gastada: Se gasta con el giro.
  - sintomas: La leva roza o chilla.
  - arrastra: — falta
  - conecta: 4, 11 · efectos: 0
- **7 · O-ring de la leva interna** · cambia · media · Oring Eje · 1 pieza
  - que: El o-ring que sella la leva interna (11) en el plato (9).
  - sirve: Sella la leva interna.
  - porque: Al sacar la leva, va nuevo.
  - cuando: Cámbialo cuando saques la leva interna.
  - fallas: reseco: Se endurece y deja pasar agua.
  - sintomas: La leva se pega por óxido.
  - arrastra: O-ring vencido → entra agua → la leva se oxida y no vuelve.
  - conecta: 11 · efectos: 0
- **8 · Buje del eje (lado del freno)** · reutiliza · basico · Buje Rueda Trasera · 1 pieza
  - que: El buje que va en el eje (31) del lado del freno, entre el plato (9) y el basculante.
  - sirve: Mantiene la rueda centrada.
  - porque: Se reutiliza si no está rayado.
  - cuando: Revísalo cuando saques el eje.
  - fallas: olvidado: Sin él, la rueda queda descentrada.
  - sintomas: La rueda juega de lado o el plato del freno roza.
  - arrastra: Sin el buje → el eje no aprieta parejo → la rueda y el plato quedan flojos de lado.
  - conecta: 31, 13 · efectos: 0
- **9 · Portabandas (plato del freno)** · reutiliza · media · Portabandas Trasero · 1 pieza
  - que: El plato del freno trasero, del lado derecho; lleva las bandas (12) y las levas.
  - sirve: Sostiene el freno; encaja en su tope del basculante para no girar.
  - porque: Se reutiliza; si está rajado, va nuevo.
  - cuando: Límpialo cada vez que cambies bandas.
  - fallas: tope: Fuera de su tope, gira al frenar.; polvo: El polvo del forro se acumula adentro.
  - sintomas: Ruido metálico al frenar.; El plato gira y la varilla se tuerce.
  - arrastra: Plato fuera del tope → gira al frenar → dobla la varilla del pedal.
  - conecta: 12, 4, 11 · efectos: 0
- **10 · Tuerca de la leva** · reutiliza · media · Tuerca M6 · 1 pieza
  - que: La tuerca M6 del tornillo (3) que aprieta la leva (4).
  - sirve: Aprieta la leva.
  - porque: Se reutiliza si la rosca está sana.
  - cuando: Revisa el apriete al ajustar el freno.
  - fallas: floja: Floja, la leva patina.
  - sintomas: La leva se corre.
  - arrastra: — falta
  - conecta: 3, 5 · efectos: 0
- **11 · Leva interna** · reutiliza · media · Leva Interna Portabandas · 1 pieza
  - que: La leva que va adentro del plato (9), entre las puntas de las bandas (12); afuera la gira la leva (4).
  - sirve: Abre las bandas (12) contra el tambor.
  - porque: Se reutiliza con grasa; gastada, va nueva.
  - cuando: Engrásala cuando cambies bandas.
  - fallas: gastada: Su punta se gasta y abre menos.; seca: Sin grasa se pega.
  - sintomas: Freno duro o que no vuelve.; Freno que no agarra con bandas nuevas.
  - arrastra: Leva interna seca → las bandas no cierran → el freno queda pegado y se calienta.
  - conecta: 12, 4, 7 · efectos: 0
- **12 · Bandas del freno** · cambia · media · Juego Bandas Freno · 1 pieza
  - que: El juego de dos bandas con forro y sus dos resortes, montado en el portabandas (9).
  - sirve: Rozan el tambor del rin (19) y frenan la rueda.
  - porque: Se cambian en juego cuando el indicador de desgaste sale de su rango.
  - cuando: Revísalas cada 5.000 km: al frenar, el indicador debe quedar dentro de su rango.
  - fallas: desgaste: El forro se gasta con el uso.; grasa: Con grasa o mojadas, resbalan.
  - sintomas: El freno trasero no agarra o el pedal baja mucho.; (heredado)
  - arrastra: Bandas gastadas → la leva interna (11) gira de más → el freno pierde fuerza.
  - conecta: 9, 11, 19 · efectos: 0
- **13 · Rodamientos de la rueda** · cambia · taller · Balinera 12X37X12 · 2 piezas
  - que: Los dos rodamientos del centro del rin (19), uno a cada lado del buje separador (14).
  - sirve: Dejan girar la rueda sobre el eje (31).
  - porque: No se reparan: si suenan o juegan, van nuevos, los dos.
  - cuando: Revisa el juego de la rueda en cada mantenimiento.
  - fallas: desgaste: Agua y barro secan la grasa.
  - sintomas: (heredado); La rueda juega de lado.
  - arrastra: Rodamiento gastado → la rueda juega → la cadena trabaja torcida.
  - conecta: 14, 19, 31 · efectos: 0
- **14 · Buje separador** · reutiliza · taller · Buje Rueda Trasera · 1 pieza
  - que: El tubo dentro del centro del rin (19), entre los dos rodamientos (13).
  - sirve: Aguanta el apriete del eje entre los rodamientos.
  - porque: Se reutiliza si no está doblado.
  - cuando: Revísalo cuando cambies rodamientos.
  - fallas: olvidado: Sin él, el apriete carga los rodamientos.
  - sintomas: Rodamientos nuevos que suenan pronto.
  - arrastra: Sin el buje → la tuerca aprieta los rodamientos → se dañan en pocos km.
  - conecta: 13, 31 · efectos: 0
- **15 · Retenedor del cubo** · cambia · media · Retenedor · 1 pieza
  - que: El anillo que va en el cubo del rin (19), junto a los cauchos (21), del lado de la corona.
  - sirve: Sella el cubo del lado de la corona.
  - porque: Si está duro o roto, va nuevo.
  - cuando: Revísalo cuando cambies los cauchos.
  - fallas: reseco: Se endurece y deja pasar agua.
  - sintomas: Agua o barro dentro del cubo.
  - arrastra: Anillo del cubo vencido → entra agua → los cauchos (21) y el rodamiento (27) se dañan antes.
  - conecta: 21, 23 · efectos: 0
- **17 · Llanta trasera** · cambia · taller · Llanta Trasera 3.00X17 · 1 pieza
  - que: La llanta 3.00-17 con su neumático (el tubo), montada en el rin (19).
  - sirve: Agarra el piso y lleva la fuerza al suelo.
  - porque: Con el labrado en el indicador o con cortes, va nueva; el neumático se parcha o se cambia.
  - cuando: Calibra a 28 psi solo o 32 psi con acompañante, en frío.
  - fallas: presion: Baja de aire se gasta y se calienta.; pinchazo: Un clavo pincha el neumático.
  - sintomas: La moto patina al frenar.; Se desinfla seguido.
  - arrastra: Llanta baja → un hueco aprieta el neumático contra el rin → se pincha.
  - conecta: 19 · efectos: 0
- **19 · Rin trasero** · cambia · taller · Rin Aleacion Trasero 1.60X17 · 1 pieza
  - que: El rin de aleación de 1.60 × 17 con aspas; por dentro está el tambor del freno de 110 mm y del otro lado el cubo de los cauchos (21).
  - sirve: Sostiene la llanta y lleva el tambor y el cubo.
  - porque: Un rin doblado o rajado no se endereza: va nuevo.
  - cuando: Míralo cuando bajes la rueda.
  - fallas: golpe: Un hueco fuerte dobla la pestaña.; tambor: Bandas hasta el metal rayan el tambor.
  - sintomas: Vibración que no se quita.; Freno que pulsa: tambor ovalado.
  - arrastra: Tambor rayado → las bandas nuevas se gastan rápido → el freno pierde fuerza.
  - conecta: 13, 17, 12, 21 · efectos: 0
- **20 · Buje largo del porta sprocket** · reutiliza · taller · Buje Portasprocket · 1 pieza
  - que: El buje que atraviesa el rodamiento (27) del porta sprocket (23); por dentro pasa el eje (31).
  - sirve: Guía el porta sprocket sobre el eje.
  - porque: Se reutiliza si no está rayado.
  - cuando: Revísalo cuando cambies el rodamiento del porta sprocket.
  - fallas: desgaste: Rayado, el rodamiento gira flojo.
  - sintomas: La corona cabecea.
  - arrastra: Buje rayado → el rodamiento (27) gira flojo → la corona (24) cabecea.
  - conecta: 23, 27, 31 · efectos: 0
- **21 · Cauchos del cubo** · cambia · media · Caucho Campana X Unidad · 1 pieza
  - que: Los tacos de caucho del cubo del rin (19) donde entran las uñas del porta sprocket (23).
  - sirve: Suavizan los tirones entre la corona y la rueda.
  - porque: Gastados o partidos, van nuevos todos.
  - cuando: Revísalos cada 5.000 km y cámbialos cada 10.000 km.
  - fallas: gastados: Se aplastan y se parten con los tirones.
  - sintomas: «Tac» al soltar y acelerar.; La corona se mueve sin que gire la rueda.
  - arrastra: Cauchos gastados → la corona golpea en cada tirón → la cadena da latigazos y se estira.
  - conecta: 23, 19, 15 · efectos: 0
- **23 · Porta sprocket** · reutiliza · taller · Portasprocket · 1 pieza
  - que: La pieza que lleva la corona (24) y entra en el cubo sobre los cauchos (21); gira en su rodamiento (27).
  - sirve: Lleva la corona y pasa la fuerza a la rueda.
  - porque: Se reutiliza; si está rajado o con las uñas gastadas, va nuevo.
  - cuando: Revísalo cuando cambies la corona.
  - fallas: rodamiento: Su rodamiento seco hace juego.
  - sintomas: La corona cabecea.; Ruido del lado de la cadena.
  - arrastra: Porta sprocket con juego → la corona (24) cabecea → la cadena se gasta de lado y salta.
  - conecta: 24, 21, 27, 20 · efectos: 0
- **24 · Corona (sprocket)** · cambia · taller · Sprocket 4.28X39D · 1 pieza
  - que: La corona de 39 dientes atornillada al porta sprocket (23).
  - sirve: Recibe la cadena y hace girar la rueda.
  - porque: Se cambia junto con la cadena y el piñón: es el kit de arrastre.
  - cuando: Mírala cada vez que ajustes la cadena.
  - fallas: desgaste: Con la cadena estirada, los dientes se afilan.
  - sintomas: La cadena salta o hace ruido.; Dientes afilados como aletas de tiburón.
  - arrastra: Corona gastada → la cadena nueva se estira rápido → salta.
  - conecta: 23, 25, 26 · efectos: 0
- **25 · Arandelas de seguro de la corona** · cambia · taller · Arandela Pinadora Sprocket · 2 piezas
  - que: Las dos platinas de seguro que se doblan contra las tuercas (26) de la corona (24).
  - sirve: Traban las tuercas de la corona.
  - porque: Van nuevas cada vez que sueltes la corona.
  - cuando: Cámbialas al cambiar la corona.
  - fallas: fatiga: Dobladas varias veces, se parten.
  - sintomas: Tuercas de la corona flojas.
  - arrastra: Sin seguro → las tuercas se aflojan → la corona cabecea y daña la cadena.
  - conecta: 26, 24 · efectos: 0
- **26 · Tuercas de la corona** · reutiliza · taller · Tuerca Camp M8 · 4 piezas
  - que: Las cuatro tuercas M8 que sujetan la corona (24) al porta sprocket (23).
  - sirve: Sujetan la corona.
  - porque: Se reutilizan si la rosca está sana; se aprietan en cruz.
  - cuando: Revísalas al ajustar la cadena; torque: manual de servicio.
  - fallas: floja: Sin su seguro, se aflojan.
  - sintomas: La corona cabecea.
  - arrastra: Tuercas flojas → la corona (24) golpea en cada tirón → se rompen los espárragos del porta sprocket.
  - conecta: 25, 24 · efectos: 0
- **27 · Rodamiento del porta sprocket** · cambia · taller · Balinera 20X42X12 · 1 pieza
  - que: El rodamiento del centro del porta sprocket (23), sobre el buje largo (20).
  - sirve: Deja girar el porta sprocket.
  - porque: Si suena o juega, va nuevo.
  - cuando: Revisa el juego de la corona al cambiar la cadena.
  - fallas: desgaste: Agua y barro secan la grasa.
  - sintomas: (heredado); La corona juega de lado.
  - arrastra: Rodamiento gastado → la corona cabecea → la cadena se gasta de lado.
  - conecta: 23, 20, 28 · efectos: 0
- **28 · Buje del porta sprocket** · reutiliza · taller · Buje Rueda Trasera · 1 pieza
  - que: El buje corto del lado de la cadena, entre el rodamiento (27) y el basculante; por fuera del basculante van la arandela (29) y la tuerca grande.
  - sirve: Separa el rodamiento del basculante.
  - porque: Se reutiliza si no está rayado.
  - cuando: Revísalo cuando saques el porta sprocket.
  - fallas: olvidado: Sin él, el porta sprocket queda corrido.
  - sintomas: La corona roza el basculante.
  - arrastra: — falta
  - conecta: 27, 29 · efectos: 0
- **29 · Arandela de la tuerca grande** · reutiliza · taller · Arandela 18.5X32X3.2 · 1 pieza
  - que: La arandela de 18,5 mm bajo la tuerca grande (30) del lado de la cadena.
  - sirve: Reparte el apriete de la tuerca grande.
  - porque: Se reutiliza si está plana.
  - cuando: Mírala al soltar la tuerca grande.
  - fallas: deformada: Apretada de más se dobla.
  - sintomas: Marcas en el basculante.
  - arrastra: — falta
  - conecta: 30, 28 · efectos: 0
- **30 · Tuerca grande del porta sprocket** · reutiliza · taller · Tuerca M18 · 1 pieza
  - que: La tuerca M18 del lado de la cadena que cierra el buje largo (20) y el porta sprocket (23).
  - sirve: Sujeta el porta sprocket.
  - porque: Se reutiliza si la rosca está sana; torque: manual de servicio.
  - cuando: Aflójala para ajustar la cadena y reapriétala después.
  - fallas: floja: Floja, el porta sprocket juega.
  - sintomas: La corona cabecea o se corre.
  - arrastra: Tuerca floja → el porta sprocket (23) juega → la corona (24) cabecea y gasta la cadena.
  - conecta: 29, 20 · efectos: 0
- **31 · Eje de la rueda** · reutiliza · basico · Eje Rued Tras/Tijera · 1 pieza
  - que: El eje que atraviesa el basculante, el buje largo (20), el rin (19), el plato (9) y el buje del eje (8).
  - sirve: Sostiene la rueda en el basculante.
  - porque: Se reutiliza engrasado; torcido, va nuevo: no se endereza.
  - cuando: Engrásalo cuando bajes la rueda.
  - fallas: torcido: Un golpe lo dobla.; oxido: Sin grasa se pega.
  - sintomas: La rueda juega o la tuerca no aprieta.
  - arrastra: Eje torcido → los rodamientos (13) trabajan torcidos → se dañan.
  - conecta: 1, 8, 20, 9 · efectos: 0

## Cómo funciona
1. (heredado)
2. 2 · Arrancas en primera. El piñón del motor jala la cadena por el tramo de arriba, que se tensa; la corona (24) de 39 dientes gira más despacio y con más fuerza. Los cauchos (21) se aprietan y suavizan el tirón.
3. 3 · Andando con buen juego. Con 20–30 mm de juego y las marcas de los dos tensores iguales, la cadena entra derecha en la corona y se gasta poco.
4. 4 · Cadena floja y cauchos gastados. Al soltar y acelerar, la cadena da latigazos; con los cauchos (21) gastados se siente un «tac». Si sigue así, la cadena salta de la corona.
5. 5 · Ajustas con los tensores. Moto apagada, en neutro: aflojas la tuerca del eje y la grande del porta sprocket y giras igual los dos tensores hasta 20–30 mm de juego y marcas iguales. Aprietas las dos tuercas y reajustas el pedal (15–20 mm).

## Si falla
- **Cadena sin lubricar**: Corona (sprocket): La cadena seca se estira y su juego pasa de 30 mm; la corona se gasta con ella. → Cauchos del cubo: Los tirones de la cadena floja aplastan los cauchos. → Porta sprocket: El porta sprocket golpea en cada tirón y su rodamiento se gasta. → Corona (sprocket): Con los dientes afilados, la cadena salta de la corona.
- **Bandas sin revisar**: Bandas del freno: El forro se gasta hasta el metal de las bandas. → Rin trasero: El metal raya el tambor del rin. → Leva interna: Con el forro gastado y el tambor rayado, la leva interna gira de más. → Leva del freno: El pedal baja hasta el fondo y el freno ya no agarra.
- **Rueda corrida**: Buje del eje (lado del freno): Al armar se olvida el buje del eje o se aprietan disparejos los tensores. → Eje de la rueda: El eje queda cruzado en el basculante, fuera de línea con la cadena. → Corona (sprocket): La cadena entra de lado en la corona y gasta los dientes de un costado. → Rodamiento del porta sprocket: El rodamiento del porta sprocket trabaja cargado y se daña.

## Cuándo
- Bandas del freno trasero: Revísalas cada 5.000 km; el cronograma pide cambiarlas cada 10.000 km si hace falta. · Manual de usuario TVS Sport 100 ELS, Auteco (V3, 15-ago-2025), https://media.autecomobility.com/recursos/pdf/manuales/tvs/despues_agosto/Manual%20de%20Usuario%20TVS%20Sport%20100%20ELS.pdf, cronograma de mantenimiento periódico (p. 36); consultado el 29-nov-2026 Seguro
- Limpiar y lubricar la cadena: Cada 600 km. · Manual de usuario TVS Sport 100 ELS, Auteco (V3, 15-ago-2025), https://media.autecomobility.com/recursos/pdf/manuales/tvs/despues_agosto/Manual%20de%20Usuario%20TVS%20Sport%20100%20ELS.pdf, cronograma de mantenimiento periódico (p. 36); consultado el 29-nov-2026; TallerYa unifica la lubricación de la cadena a 600 km para todas las líneas (decisión del 15-nov-2026) Aproximado
- Holgura de la cadena: Entre 20 y 30 mm, moviéndola con el dedo; si pasa, ajústala o llévala al taller. · manual del propietario TVS Sport 100 ELS (Auteco), «Cadena», p. 49 Seguro
- Juego libre del pedal del freno: Entre 15 y 20 mm; ajústalo con la tuerca de la varilla en la rueda. · manual del propietario TVS Sport 100 ELS (Auteco), «Freno trasero», p. 46 Seguro
- Cauchos del cubo: Revísalos cada 5.000 km y cámbialos cada 10.000 km. · manual del propietario TVS Sport 100 ELS (Auteco), cronograma, p. 37 Seguro
- Presión de la llanta: 28 psi solo o 32 psi con acompañante, en frío. · manual del propietario TVS Sport 100 ELS (Auteco), especificaciones, p. 15 Seguro

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos de las 28 referencias: catálogo de partes TVS Sport 100 ELS/KLS 2026 (Auteco), fig. 30 «Rueda trasera (versión aspas)» (págs. 53-54 del PDF); corona de 39 dientes (paso 428), rodamientos 12 × 37 × 12 y 20 × 42 × 12, llanta 3.00-17 y rin 1.60 × 17.
- Seguro: Juego libre del pedal 15-20 mm e indicador de desgaste (p. 46), holgura de la cadena 20-30 mm (p. 49), bandas y cauchos del sprocket (cronograma, pp. 36-37), llanta, presiones y tambor de 110 mm (p. 15), kit de arrastre (p. 66): manual del propietario TVS Sport 100 ELS (Auteco).
- Aprox.: Vista desde el lado izquierdo (el de la cadena), en caballera: el freno queda detrás de la rueda; el arte parte de otra rueda trasera del piloto, adaptada a esta figura.
- Aprox.: Orden del desarme, fallas y síntomas: práctica de taller (el manual del propietario no trae el desmontaje).
- Aprox.: Lugar y función de los bujes 8, 20 y 28, del retenedor 15 y de la tuerca grande 30: por el plano de la fig. 30.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `tvs-sport-100-els-colombia-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 93 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 10 (impresa -, 6 piezas), 37 (impresa -, 6 piezas), 66 (impresa -, 8 piezas), 82 (impresa -, 4 piezas), 86 (impresa -, 4 piezas), 90 (impresa -, 4 piezas)
  claves buscadas: arandela, arandelas, bandas, cauchos, corona, freno, interna, largo, llanta, porta, portabandas, retenedor, rodamiento, rodamientos, rueda, separador, sport, tornillo, trasera, tuerca, tuercas · para más: `buscar_manual.py tvs-sport100 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques del eje, de la tuerca grande 30 y de las tuercas de la corona: no están en el manual del propietario (manual de servicio).
- Confirmar en una moto el orden del lado de la cadena (bujes 8, 20 y 28 y tuerca grande 30); por el plano, el eje entra con la cabeza del lado de la cadena y el buje 8 va del lado del freno.
- 16, 18 y 22 del plano (¿tubo, espárragos?) no tienen fila en el catálogo; el tubo viene con la llanta 17.
- Con la página a 1024 y 1280 px, al entrar a un grupo «Desarmar» queda fuera de la pantalla: es del motor (avisado, no se toca).
