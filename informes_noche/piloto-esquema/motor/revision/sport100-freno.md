<!-- json abc8318f8146 -->
# Revisión rápida · sport100-freno

Rueda y freno delantero · TVS Sport 100 · catálogo tvs-sport100 fig. 28 · página `motor/sport100-freno.html` · hermana `crypton-rueda-trasera` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 2 avisos.
  - aviso: armado transparente: 19·19 y 20·20 muy juntos (1.1 px de radio); solo se ven al tocar la pieza
  - aviso: v2.grupos[eje]: el paso 0 no mueve ninguna pieza del grupo
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 4.3 · 10: 5.0 · 11: 4.7 · 12: 4.8  → promedio 4.8

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Tuerca del eje ×1 · 2 Arandelas del eje ×2 · 3 Buje derecho de la rueda ×1 · 4 Rodamientos de la rueda ×2 · 5 Buje separador ×1 · 6 Llanta delantera ×1 · 8 Rin delantero ×1 · 10 Arandela del plato ×1 · 11 Bandas del freno ×1 · 12 Retén del portabandas ×1 · 13 Piñón del velocímetro ×1 · 14 Arandela del piñón ×1 · 15A Portabandas (plato del freno) ×1 · 16 Arandela del pin (5 mm) ×1 · 17 Pin del velocímetro ×1 · 18 Arandela del pin (6 mm) ×1 · 19 Buje del velocímetro ×1 · 20 Retén del velocímetro ×1 · 21 Eje de la rueda ×1 · 22 Tornillo del buje del velocímetro ×1 · 23 Tuerca de la leva ×1 · 24 Arandela de presión de la leva ×1 · 25 Leva del freno (SBT) ×1 · 26 Arandela de la leva interna ×1 · 27 O-ring de la leva interna ×1 · 28 Tornillo de la leva ×1 · 29 Leva interna ×1

## Grupos (nombre (id); tornillería aparte)
- **Eje, tuerca y buje** [eje]: Eje de la rueda (21), Buje derecho de la rueda (3) · Tuerca y arandelas del eje (1, 2a, 2b)
- **Plato del freno, bandas, levas y velocímetro** [freno]: Portabandas (plato del freno) (15A), Bandas del freno (11), Leva interna (29), Leva del freno (SBT) (25), Arandela del plato (10), Arandela de la leva interna (26), O-ring de la leva interna (27), Retén del portabandas (12), Piñón del velocímetro (13), Arandela del piñón (14), Pin del velocímetro (17), Arandela del pin (5 mm) (16), Arandela del pin (6 mm) (18), Buje del velocímetro (19), Retén del velocímetro (20) · Tornillo, arandela y tuerca de la leva (28, 24, 23) · Tornillo del buje del velocímetro (22)
- **Rin, llanta y rodamientos** [rueda]: Rin delantero (8), Llanta delantera (6), Rodamientos de la rueda (4a), Rodamientos de la rueda (4b), Buje separador (5)

## Desarme
1. Cables. Moto en el gato central y un soporte bajo el motor: la rueda en el aire. Desenrosca la tuerca «I» y saca el cable del freno de la leva (25); suelta también el del SBT (su tuerca, junto a la ranura «S») y el del velocímetro del buje (19).
2. Eje. Quita la tuerca (1) y su arandela (2), saca el eje (21) con la otra arandela y baja la rueda. El buje (3) del lado derecho sale suelto. Al armar: el plato encajado en su tope de la barra y ajusta el juego (15-20 mm) y el SBT y prueba el freno antes de rodar.
3. Plato. Saca el portabandas (15A) del tambor del rin (8) con todo lo que lleva y la arandela (10). Limpia el polvo con un trapo húmedo, sin soplarlo. Mira el tambor: rayado u ovalado, frena a saltos.
4. Bandas. Ábrelas en V desde la leva interna (29) y sácalas con sus resortes. Forro gastado, roto o con grasa: van nuevas y en juego. Al armar: un toque de grasa en la leva y el pivote, nada en el forro.
5. Levas. Marca la leva (25) y la leva interna (29). Quita tuerca (23), arandela (24) y tornillo (28); saca la leva, la arandela (26), el o-ring (27) y la leva interna por dentro. Al armar: marcas alineadas, o-ring nuevo.
6. Velocímetro. Saca el retén (12), la arandela (14) y el piñón (13). Quita el tornillo (22) y saca el buje (19) con el pin (17), sus arandelas (de 5 (16) y de 6 mm (18)) y el retén (20). Al armar: grasa en los dientes, retenes nuevos.
7. Rodamientos. Saca uno de los rodamientos (4) con extractor, el buje (5) separador y el otro. Cambiar la llanta (6) es trabajo de desmontadora. Al armar: rodamientos nuevos, empujados por la pista de afuera.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Tuerca del eje** · reutiliza · basico · Tuerca M12X1.25 · 1 pieza
  - que: La tuerca que cierra el eje (21) del lado derecho, contra su arandela (2).
  - sirve: Aprieta el eje y deja la rueda firme en la barra.
  - porque: Se reutiliza si la rosca está sana; rosca barrida, va nueva.
  - cuando: Revísala cuando bajes la rueda; torque: manual de servicio.
  - fallas: floja: Sin el torque, el eje se mueve y gasta los rodamientos.
  - sintomas: La rueda se siente suelta o golpea al frenar.
  - arrastra: Tuerca floja → el eje (21) juega → los rodamientos (4) se gastan.
  - conecta: 2, 21 · efectos: 0
- **2 · Arandelas del eje** · reutiliza · basico · Arandela Eje 12X22X2 · 2 piezas
  - que: Las dos arandelas planas del eje (21): una bajo la tuerca (1) y otra bajo la cabeza del eje.
  - sirve: Reparten el apriete del eje.
  - porque: Se reutilizan si están planas.
  - cuando: Míralas cada vez que saques el eje.
  - fallas: deformada: Apretada de más se dobla y deja de asentar.
  - sintomas: Marcas en la barra o en el buje.
  - arrastra: — falta
  - conecta: 1, 21 · efectos: 0
- **3 · Buje derecho de la rueda** · reutiliza · basico · Buje Rueda Del Der · 1 pieza
  - que: El buje que va entre la barra derecha y el rodamiento del rin.
  - sirve: Mantiene la rueda centrada y no deja que la barra apriete el rodamiento.
  - porque: Se reutiliza; solo cambia si está rayado o doblado.
  - cuando: Revísalo cuando bajes la rueda.
  - fallas: olvidado: Si no se pone al armar, la rueda queda descentrada.
  - sintomas: La rueda roza a un lado o el freno queda corrido.
  - arrastra: Sin el buje → la rueda se corre → el plato del freno roza.
  - conecta: 4, 21 · efectos: 0
- **4 · Rodamientos de la rueda** · cambia · taller · Balinera 12X37X12 · 2 piezas
  - que: Los dos rodamientos del centro del rin (8), uno a cada lado del buje separador (5).
  - sirve: Dejan girar la rueda suave sobre el eje (21).
  - porque: No se reparan: si suenan o juegan, van nuevos, los dos.
  - cuando: Revisa el juego de la rueda en cada mantenimiento.
  - fallas: desgaste: Agua y barro secan la grasa.; golpe: Huecos fuertes los marcan.
  - sintomas: (heredado); La rueda juega de lado con la moto en el aire.
  - arrastra: Rodamiento gastado → la rueda juega → el freno (11) trabaja torcido y se gasta disparejo.
  - conecta: 5, 8, 21 · efectos: 0
- **5 · Buje separador** · reutiliza · taller · Buje Rin Delantero · 1 pieza
  - que: El tubo que va dentro del centro del rin (8), entre los dos rodamientos (4).
  - sirve: Aguanta el apriete del eje entre los dos rodamientos.
  - porque: Se reutiliza si no está doblado.
  - cuando: Revísalo cuando cambies rodamientos.
  - fallas: olvidado: Sin él, el apriete carga los rodamientos de lado.
  - sintomas: Rodamientos nuevos que suenan pronto.
  - arrastra: Sin el buje → la tuerca aprieta los rodamientos → se dañan en pocos km.
  - conecta: 4, 21 · efectos: 0
- **6 · Llanta delantera** · cambia · taller · Llanta 2.75-17 4PR Rib 41P TVS (con neumático) · 1 pieza
  - que: La llanta 2.75-17 con su neumático (el tubo), montada en el rin (8).
  - sirve: Agarra el piso y amortigua los golpes pequeños.
  - porque: Cuando el labrado llega al indicador o tiene cortes, va nueva; el neumático se parcha o se cambia.
  - cuando: Calibra a 25 psi en frío cada semana.
  - fallas: presion: Baja de aire se gasta por los bordes y se calienta.; pinchazo: Un clavo pincha el neumático.
  - sintomas: La moto se va de lado o vibra.; Se desinfla seguido.
  - arrastra: Llanta baja → un hueco aprieta el neumático contra el rin → se pincha.
  - conecta: 8 · efectos: 0
- **8 · Rin delantero** · cambia · taller · Rin Aleac. Del. 1.85X17 · 1 pieza
  - que: El rin de aleación de 1.85 × 17 con aspas; por dentro del centro está el tambor del freno, de 130 mm.
  - sirve: Sostiene la llanta y lleva el tambor del freno.
  - porque: Un rin doblado o rajado no se endereza: va nuevo.
  - cuando: Míralo cuando bajes la rueda.
  - fallas: golpe: Un hueco fuerte dobla la pestaña.; tambor: Bandas gastadas hasta el metal rayan el tambor.
  - sintomas: Vibración que no se quita al balancear.; Freno que pulsa: tambor ovalado.
  - arrastra: Tambor rayado → las bandas nuevas se gastan rápido → el freno pierde fuerza.
  - conecta: 4, 6, 11 · efectos: 0
- **10 · Arandela del plato** · reutiliza · basico · Arandela · 1 pieza
  - que: Una arandela plana en el centro del portabandas (15A), donde pasa el eje (21).
  - sirve: Deja un apoyo plano entre el plato y la barra.
  - porque: Se reutiliza si está plana.
  - cuando: Ponla cada vez que armes el plato.
  - fallas: perdida: Se cae al bajar la rueda y se olvida.
  - sintomas: El plato queda con juego en el eje.
  - arrastra: — falta
  - conecta: 15A, 21 · efectos: 0
- **11 · Bandas del freno** · cambia · media · Juego Bandas Freno · 1 pieza
  - que: El juego de dos bandas con forro y sus dos resortes, montado en el portabandas (15A).
  - sirve: Rozan el tambor del rin (8) y frenan la rueda.
  - porque: Se cambian en juego cuando el forro está gastado, roto o con grasa.
  - cuando: Revisa las bandas cada 5.000 km.
  - fallas: desgaste: El forro se gasta con el uso.; grasa: Con grasa o mojadas, resbalan.
  - sintomas: El freno delantero no agarra o hay que apretar mucho.; (heredado)
  - arrastra: Bandas gastadas → la leva interna (29) gira de más → el freno pierde fuerza.
  - conecta: 15A, 29, 8 · efectos: 0
- **12 · Retén del portabandas** · cambia · media · Reten Portabandas · 1 pieza
  - que: El retén del centro del portabandas (15A), delante del piñón del velocímetro (13).
  - sirve: No deja entrar agua ni polvo al freno.
  - porque: Al abrir el plato, va nuevo.
  - cuando: Cámbialo cuando desarmes el plato.
  - fallas: reseco: Se endurece y deja pasar agua.
  - sintomas: Óxido o barro dentro del tambor.
  - arrastra: Retén vencido → entra agua → las bandas (11) resbalan.
  - conecta: 13, 15A · efectos: 0
- **13 · Piñón del velocímetro** · cambia · media · Piñón Velocímetro · 1 pieza
  - que: El engranaje del centro del portabandas (15A) que gira con la rueda y mueve el pin (17).
  - sirve: Toma el giro de la rueda y lo pasa al pin del velocímetro (17).
  - porque: Con dientes comidos, va nuevo.
  - cuando: Engrásalo cada vez que abras el plato.
  - fallas: dientes: Sin grasa, los dientes se comen.
  - sintomas: El velocímetro no marca o la aguja salta.
  - arrastra: Piñón gastado → el velocímetro no marca → no ves la velocidad.
  - conecta: 14, 17 · efectos: 0
- **14 · Arandela del piñón** · reutiliza · media · Arandela Piñón Velocímetro · 1 pieza
  - que: La arandela que va entre el retén (12) y el piñón del velocímetro (13), del lado de la rueda.
  - sirve: Deja girar el piñón sin rozar.
  - porque: Se reutiliza si no está gastada.
  - cuando: Revísala cuando saques el piñón.
  - fallas: gastada: Se gasta con el giro.
  - sintomas: Chillido del velocímetro al rodar.
  - arrastra: — falta
  - conecta: 13 · efectos: 0
- **16 · Arandela del pin (5 mm)** · reutiliza · media · Arandela 5X9X0.4 · 1 pieza
  - que: Una arandela delgada de 5 mm en el pin del velocímetro (17).
  - sirve: Ajusta el juego del pin.
  - porque: Se reutiliza si no está gastada.
  - cuando: Revísala cuando saques el pin.
  - fallas: perdida: Es tan pequeña que se pierde.
  - sintomas: Ruido del velocímetro.
  - arrastra: — falta
  - conecta: 17 · efectos: 0
- **17 · Pin del velocímetro** · cambia · media · Pin Velocímetro · 1 pieza
  - que: El eje con engranaje que gira con el piñón (13) y mueve el cable del velocímetro, dentro del buje (19).
  - sirve: Pasa el giro al cable del velocímetro.
  - porque: Con dientes comidos, va nuevo con el piñón.
  - cuando: Engrásalo cuando abras el plato.
  - fallas: dientes: Sin grasa, se comen sus dientes.
  - sintomas: El velocímetro no marca.
  - arrastra: Pin gastado → el cable no gira → el velocímetro no marca.
  - conecta: 13, 19 · efectos: 0
- **18 · Arandela del pin (6 mm)** · reutiliza · media · Arandela 6X10X0.4 · 1 pieza
  - que: La otra arandela del pin del velocímetro (17), de 6 mm.
  - sirve: Ajusta el juego del pin.
  - porque: Se reutiliza si no está gastada.
  - cuando: Revísala cuando saques el pin.
  - fallas: perdida: Se pierde al desarmar.
  - sintomas: Ruido del velocímetro.
  - arrastra: — falta
  - conecta: 17, 19 · efectos: 0
- **19 · Buje del velocímetro** · cambia · media · Buje Velocímetro · 1 pieza
  - que: El buje del portabandas (15A) donde gira el pin (17) y entra el cable del velocímetro.
  - sirve: Guía el pin y recibe el cable del velocímetro.
  - porque: Ovalado, va nuevo.
  - cuando: Revísalo cuando cambies el cable del velocímetro.
  - fallas: desgaste: Se ovala y el pin cabecea.
  - sintomas: El cable se sale o el velocímetro marca a saltos.
  - arrastra: — falta
  - conecta: 17, 20, 22 · efectos: 0
- **20 · Retén del velocímetro** · cambia · media · Reten Velocímetro 4.8X14.5X4 · 1 pieza
  - que: El retén pequeño del buje del velocímetro (19).
  - sirve: Sella el buje del velocímetro.
  - porque: Al sacarlo, va nuevo.
  - cuando: Cámbialo cuando desarmes el buje.
  - fallas: reseco: Se endurece con el tiempo.
  - sintomas: Agua dentro del buje: el velocímetro marca a saltos.
  - arrastra: — falta
  - conecta: 19 · efectos: 0
- **21 · Eje de la rueda** · reutiliza · basico · Eje Rueda Del.12X221 · 1 pieza
  - que: El eje de 12 mm que atraviesa la barra, el plato (15A), el rin (8) y el buje (3).
  - sirve: Sostiene la rueda en la barra.
  - porque: Se reutiliza engrasado; torcido, va nuevo: no se endereza.
  - cuando: Engrásalo cuando bajes la rueda.
  - fallas: torcido: Un golpe fuerte lo dobla.; oxido: Sin grasa se pega dentro del buje.
  - sintomas: La rueda juega o la tuerca no aprieta.
  - arrastra: Eje torcido → los rodamientos (4) trabajan torcidos → se dañan.
  - conecta: 1, 2, 3, 15A · efectos: 0
- **22 · Tornillo del buje del velocímetro** · reutiliza · media · Tornillo M5X16 · 1 pieza
  - que: El tornillo M5 que asegura el buje del velocímetro (19) al plato (15A).
  - sirve: Sujeta el buje del velocímetro.
  - porque: Se reutiliza si la rosca está sana.
  - cuando: Revísalo cuando cambies el cable del velocímetro.
  - fallas: flojo: La vibración lo afloja.
  - sintomas: El buje se sale con el cable.
  - arrastra: — falta
  - conecta: 19 · efectos: 0
- **23 · Tuerca de la leva** · reutiliza · media · Tuerca M6 · 1 pieza
  - que: La tuerca M6 del tornillo (28) que aprieta la leva (25) sobre la leva interna (29).
  - sirve: Aprieta la leva sobre la leva interna.
  - porque: Se reutiliza con su arandela de presión.
  - cuando: Revisa el apriete al ajustar el freno.
  - fallas: floja: Floja, la leva patina en las estrías.
  - sintomas: La leva se corre y el freno se pone largo.
  - arrastra: — falta
  - conecta: 24, 28 · efectos: 0
- **24 · Arandela de presión de la leva** · cambia · media · Arandela Presión 6.6 · 1 pieza
  - que: La arandela de presión bajo la tuerca de la leva (23).
  - sirve: Evita que la tuerca se afloje.
  - porque: Aplastada, va nueva.
  - cuando: Revísala al soltar la leva.
  - fallas: vencida: Aplastada, ya no frena la tuerca.
  - sintomas: La tuerca de la leva se afloja sola.
  - arrastra: — falta
  - conecta: 23 · efectos: 0
- **25 · Leva del freno (SBT)** · reutiliza · media · Leva Portabandas Del.(Freno Sbt) · 1 pieza
  - que: El brazo de afuera del plato (15A) donde llegan el cable del freno y el del SBT; gira la leva interna (29).
  - sirve: Gira la leva interna (29) cuando tiran los cables.
  - porque: Se reutiliza; si las estrías están comidas, va nueva.
  - cuando: Revisa el juego libre en cada mantenimiento.
  - fallas: marca: Mal puesta en las estrías, queda corrida.; seca: Sin grasa, se pega.
  - sintomas: Freno largo aunque ajustes la tuerca.; La leva no vuelve sola.
  - arrastra: Leva corrida en las estrías → la leva interna no abre del todo → el freno no agarra.
  - conecta: 29, 28, 26, 15A · efectos: 0
- **26 · Arandela de la leva interna** · reutiliza · media · Arandela 14X22X1.6 · 1 pieza
  - que: La arandela de 14 mm entre la leva (25) y el plato (15A).
  - sirve: Deja girar la leva sin rozar el plato.
  - porque: Se reutiliza si está plana.
  - cuando: Revísala al soltar la leva.
  - fallas: gastada: Se gasta con el giro.
  - sintomas: La leva roza o chilla.
  - arrastra: — falta
  - conecta: 25, 29 · efectos: 0
- **27 · O-ring de la leva interna** · cambia · media · Oring Eje · 1 pieza
  - que: El o-ring que sella la leva interna (29) en el plato (15A).
  - sirve: Sella la leva interna en el plato.
  - porque: Al sacar la leva, va nuevo.
  - cuando: Cámbialo cuando saques la leva interna.
  - fallas: reseco: Se endurece y deja pasar agua.
  - sintomas: La leva se pega por óxido.
  - arrastra: O-ring vencido → entra agua → la leva se oxida y no vuelve.
  - conecta: 29 · efectos: 0
- **28 · Tornillo de la leva** · reutiliza · media · Tornillo Campana M6X33 · 1 pieza
  - que: El tornillo M6 que cierra la leva (25) sobre la leva interna (29).
  - sirve: Aprieta la leva sobre la leva interna.
  - porque: Se reutiliza si la rosca está sana.
  - cuando: Revisa el apriete al ajustar el freno.
  - fallas: flojo: Flojo, la leva patina.
  - sintomas: La leva se corre.
  - arrastra: — falta
  - conecta: 23, 25 · efectos: 0
- **29 · Leva interna** · reutiliza · media · Leva Interna Portabandas · 1 pieza
  - que: La leva que va adentro del plato (15A), entre las puntas de las bandas (11); afuera la gira la leva (25).
  - sirve: Abre las bandas (11) contra el tambor.
  - porque: Se reutiliza con grasa; gastada, va nueva.
  - cuando: Engrásala cuando cambies bandas.
  - fallas: gastada: Su punta se gasta y abre menos.; seca: Sin grasa se pega.
  - sintomas: Freno duro o que no vuelve.; Freno que no agarra con bandas nuevas.
  - arrastra: Leva interna seca → las bandas no cierran → el freno queda pegado y se calienta.
  - conecta: 11, 25, 27 · efectos: 0
- **15A · Portabandas (plato del freno)** · reutiliza · media · Portabandas Del.(Freno Sbt Negro) · 1 pieza
  - que: El plato del freno delantero, del lado izquierdo; lleva las bandas (11), las levas y el piñón del velocímetro.
  - sirve: Sostiene el freno; su ranura encaja en el tope de la barra para que no gire.
  - porque: Se reutiliza; si está rajado, va nuevo.
  - cuando: Límpialo cada vez que cambies bandas.
  - fallas: tope: Si no encaja en su tope, gira al frenar y tuerce el cable.; polvo: El polvo del forro se acumula adentro.
  - sintomas: Ruido metálico al frenar.; El plato gira o se corre.
  - arrastra: Plato fuera del tope → gira al frenar → revienta el cable del freno.
  - conecta: 11, 25, 29, 13, 19 · efectos: 0

## Cómo funciona
1. 1 · En reposo. Los resortes tienen las bandas (11) cerradas contra la leva interna (29) y el pivote: la rueda gira libre dentro del tambor del rin (8).
2. 2 · Juego libre. Los primeros 15 a 20 mm de la manigueta solo templan el cable: la leva (25) casi no gira. Ese juego evita que el freno quede pegado.
3. 3 · Frenas. El cable tira de la leva (25), que gira la leva interna (29): su punta abre las bandas (11) contra el tambor y el roce frena la rueda (y la calienta).
4. 4 · Pisas el pedal. Con el SBT, el pedal de atrás también tira de la leva (25) delantera por su propio cable: frenan las dos ruedas aunque no toques la manigueta.
5. 5 · Sueltas. Los resortes cierran las bandas (11) y devuelven la leva interna (29): la rueda queda libre otra vez.
6. 6 · Bandas gastadas. Con el forro delgado, la leva gira más para tocar el tambor y la manigueta llega más lejos: ajusta la tuerca «I»; si no alcanza, bandas nuevas.

## Si falla
- **Bandas sin revisar**: Bandas del freno: El forro se gasta hasta el metal de las bandas. → Rin delantero: El metal raya el tambor del rin. → Leva interna: Con el forro gastado y el tambor rayado, la leva interna gira de más. → Leva del freno (SBT): La manigueta llega al puño y el freno ya no agarra.
- **Agua en el plato**: Retén del portabandas: El retén del plato se reseca y deja pasar agua. → Bandas del freno: Las bandas mojadas resbalan: frenas menos. → Leva interna: La leva interna se oxida y no vuelve sola. → Portabandas (plato del freno): El freno queda pegado y la rueda se calienta.
- **Plato fuera del tope**: Portabandas (plato del freno): Al armar, la ranura del plato no queda en su tope de la barra. → Leva del freno (SBT): Al frenar, el plato gira y la leva tira del cable. → Buje del velocímetro: El cable del velocímetro se tuerce en su buje. → Pin del velocímetro: El pin se daña y el velocímetro deja de marcar.

## Cuándo
- Bandas del freno delantero: Revísalas cada 5.000 km; el cronograma pide cambiarlas cada 10.000 km si hace falta. · Manual de usuario TVS Sport 100 ELS, Auteco (V3, 15-ago-2025), https://media.autecomobility.com/recursos/pdf/manuales/tvs/despues_agosto/Manual%20de%20Usuario%20TVS%20Sport%20100%20ELS.pdf, cronograma de mantenimiento periódico (p. 36); consultado el 29-nov-2026 Seguro
- Juego libre de la manigueta: Entre 15 y 20 mm; ajústalo con la tuerca «I» de la rueda y revisa que el tope del SBT no tenga holgura en la ranura «S». · manual del propietario TVS Sport 100 ELS (Auteco), «Frenos», p. 45 Seguro
- Presión de la llanta: 25 psi en frío. · manual del propietario TVS Sport 100 ELS (Auteco), especificaciones, p. 15 Seguro
- Rodamientos de la rueda: Revisa el juego con la rueda en el aire en cada mantenimiento. · Práctica de taller Aproximado

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos de las 27 referencias: catálogo de partes TVS Sport 100 ELS/KLS 2026 (Auteco), fig. 28 «Rueda delantera (versión aspas)» (págs. 49-50 del PDF); versión con freno SBT (portabandas 15A y leva 25 K6111330).
- Seguro: Juego libre de la manigueta 15-20 mm y ajuste de las tuercas «I» y «S»: manual del propietario TVS Sport 100 ELS (Auteco), p. 45; bandas cada 5.000 km: p. 36; llanta 2.75-17 a 25 psi: p. 15; freno combinado SBT: p. 2.
- Aprox.: Vista desde el lado derecho, en caballera: el plato del freno queda detrás de la rueda; el arte parte de otra rueda trasera del piloto, adaptada a esta figura.
- Aprox.: Lado del freno (izquierdo) por el catálogo, que llama «derecho» al buje 3 del otro lado.
- Aprox.: Orden del desarme, fallas y síntomas: práctica de taller (el manual del propietario no trae el desmontaje).
- Aprox.: Lugar de la arandela 10 y función del tornillo 22: por el plano de la fig. 28.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `tvs-sport-100-els-colombia-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 93 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 10 (impresa -, 4 piezas), 16 (impresa -, 4 piezas), 37 (impresa -, 4 piezas), 58 (impresa -, 4 piezas), 66 (impresa -, 5 piezas), 90 (impresa -, 3 piezas)
  claves buscadas: arandela, arandelas, bandas, derecho, freno, interna, llanta, piñón, portabandas, retén, rodamientos, rueda, separador, sport, tornillo, tuerca, velocímetro · para más: `buscar_manual.py tvs-sport100 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques del eje y de la leva: no están en el manual del propietario (manual de servicio).
- Espesor mínimo del forro de las bandas: sin dato.
- Confirmar en una moto el lado del freno y la función del tornillo 22 y la arandela 10.
- El tubo (7 en el plano) no tiene fila propia: viene con la llanta 6 «con neumático».
- Con la página a 1024 y 1280 px, al entrar a un grupo «Desarmar» queda fuera de la pantalla: es del motor (avisado, no se toca).
