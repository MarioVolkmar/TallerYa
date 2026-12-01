<!-- json 045fb2d4c50b -->
# Revisión rápida · nmax-fig30

Generador de arranque · Yamaha NMAX 155 · catálogo nmax-bbe4 fig. 30 · página `motor/nmax-fig30.html`

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 0 avisos.
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 4.3 · 10: 5.0 · 11: 4.7 · 12: 4.8  → promedio 4.8

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Rotor del generador ×1 · 2 Estator ×1 · 3 Tornillos del estator ×3 · 4 Arandela del rotor ×1 · 5 Tuerca del rotor ×1

## Grupos (nombre (id); tornillería aparte)
- **Rotor** [rotor]: Rotor del generador (1) · Tuerca y arandela del rotor (5, 4)
- **Estator** [estator]: Estator (2) · Tornillos del estator (3)

## Desarme
1. Rotor (taller). Motor frío, batería desconectada y sin radiador ni ventilador (fig. 6). Con su sujetador, quita tuerca (5) y arandela (4); sácalo con extractor; guarda la chaveta (fig. 2). Al armar: chaveta puesta, cono limpio; torque: manual de servicio.
2. Estator (taller). Suelta el conector del cable del estator (2). Quita los tres tornillos (3) allen y saca el estator con su cable y su pasacables de goma. Al armar: cable por el mismo recorrido, sin pellizcar, y tornillos parejos; torque: manual de servicio.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Rotor del generador** · cambia · taller · ROTOR ASSY · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La campana de acero con imanes por dentro que va en la punta derecha del cigüeñal, sobre su chaveta (fig. 2), con su tuerca (5) y arandela (4). El ventilador del radiador (fig. 6) se atornilla encima.
  - sirve: Gira con el cigüeñal: sus imanes hacen corriente en el estator (2) y, al arrancar, el estator lo empuja a él para mover el motor.
  - porque: Con un imán despegado o el cono marcado va nuevo; sano se vuelve a usar. Guárdalo limpio: los imanes atraen limaduras.
  - cuando: Cuando haya roce o ruido en el lado derecho; si la batería no carga, revisa antes la batería, el conector y el estator.
  - fallas: maluso: Con la tuerca floja, la chaveta se corta y el rotor se corre.; suciedad: Limaduras pegadas a los imanes rozan las bobinas.
  - sintomas: Ruido metálico o roce en el lado derecho del motor.; La batería deja de cargar después de un golpe o de un desarme.; Vibración nueva en el lado derecho.
  - arrastra: Tuerca floja → el rotor se corre → roza el estator → no carga ni arranca.
  - conecta: 2, 4, 5 · efectos: 0
- **2 · Estator** · cambia · taller · STATOR ASSY · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: Las bobinas de cobre fijas, en estrella, atornilladas al cárter con tres tornillos (3), con su cable y conector hacia la unidad de control del arranque y la carga (fig. 37). Armado, el rotor lo tapa: solo asoma el cable.
  - sirve: Genera la corriente que carga la batería y alimenta la moto y, al arrancar, recibe corriente de la batería para mover el rotor (1): la NMAX no tiene motor de arranque aparte.
  - porque: Con una bobina quemada va nuevo, con su cable: no se rebobina en un taller común. Antes de cambiarlo, revisa la batería y el conector; las medidas de las bobinas: manual de servicio.
  - cuando: Cuando la batería no cargue o la moto no arranque con el botón.
  - fallas: calor: Una bobina se recalienta y su barniz se quema.; humedad: El conector se sulfata y deja de pasar corriente.
  - sintomas: La batería se descarga aunque andes.; La moto no arranca con el botón ni después de la parada automática.; Bobinas oscuras u olor a quemado al desarmar.
  - arrastra: Conector sulfatado → no llega la carga → batería descargada → no arranca.
  - conecta: 1, 3 · efectos: 0
- **3 · Tornillos del estator** · reutiliza · taller · BOLT, HEXAGON SOCKET HEAD · 3 piezas · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: Los tres tornillos allen que sujetan el estator (2) al cárter.
  - sirve: Mantienen el estator centrado dentro del rotor.
  - porque: Sanos se vuelven a usar, apretados parejos; torque: manual de servicio.
  - cuando: Cuando saques el estator.
  - fallas: maluso: Flojos, el estator se mueve y roza el rotor.
  - sintomas: Roce o ruido en el lado derecho.
  - arrastra: Tornillo flojo → el estator se mueve → roza el rotor.
  - conecta: 2 · efectos: 0
- **4 · Arandela del rotor** · reutiliza · taller · WASHER, PLATE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela plana que va entre la tuerca (5) y el cubo del rotor (1).
  - sirve: Reparte el apriete de la tuerca sobre el cubo.
  - porque: Sana se vuelve a usar; marcada o doblada, nueva.
  - cuando: Cuando saques el rotor.
  - fallas: maluso: Se olvida al armar y la tuerca no aprieta parejo.
  - sintomas: Rotor flojo.
  - arrastra: Sin arandela → la tuerca no aprieta parejo → el rotor se afloja.
  - conecta: 5, 1 · efectos: 0
- **5 · Tuerca del rotor** · reutiliza · taller · NUT · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La tuerca que aprieta el rotor (1) en la punta derecha del cigüeñal, sobre su arandela (4).
  - sirve: Mantiene el rotor apretado sobre el cono y la chaveta.
  - porque: Sana se vuelve a usar; con la rosca dañada, nueva. Al armar: sostén el rotor con su sujetador, sin meter nada entre los imanes; torque: manual de servicio.
  - cuando: Cuando saques el rotor.
  - fallas: maluso: Mal apretada, el rotor se corre y corta la chaveta.
  - sintomas: Ruido o roce en el lado derecho.; Rotor flojo.
  - arrastra: Tuerca floja → chaveta cortada → el rotor se corre.
  - conecta: 4, 1 · efectos: 0

## Cómo funciona
1. 1 · Imanes y bobinas. El rotor (1) es una campana con imanes por dentro que gira con el cigüeñal alrededor de las bobinas fijas del estator (2).
2. 2 · Arranca. Al oprimir el arranque con un freno apretado, la unidad de control manda corriente de la batería a las bobinas y el mismo generador hace girar el cigüeñal: no hay motor de arranque aparte.
3. 3 · Genera. Ya prendido, los imanes que pasan junto a las bobinas hacen corriente alterna. La unidad de control la vuelve continua para cargar la batería.
4. 4 · Más vueltas. Acelerando, los imanes pasan más rápido y las bobinas hacen más corriente; la unidad la limita para no sobrecargar la batería.
5. 5 · Parada y arranque. Con el sistema activado, el motor se apaga cuando te detienes y, al girar el puño, el generador lo vuelve a arrancar enseguida.

## Si falla
- **Conector sulfatado**: Estator: El conector del estator se moja y se sulfata. → Estator: La corriente de las bobinas no llega a la unidad de control. → Rotor del generador: El rotor gira, pero la batería se descarga y la moto deja de arrancar con el botón.
- **Tuerca del rotor floja**: Tuerca del rotor: La tuerca queda sin el torque del manual. → Rotor del generador: El rotor se corre y corta la chaveta. → Estator: El rotor roza las bobinas: ni carga ni arranca.
- **Bobina quemada**: Estator: Una bobina se recalienta y su barniz se quema. → Estator: El estator hace menos corriente. → Rotor del generador: Andando, la batería no se carga y al final no arranca.

## Cuándo
- Generador: revisar: Si la batería se descarga andando o la moto no arranca con el botón: revisa primero la batería y el conector del estator. · Práctica de taller; no hay tarea del generador en el plan de la NMAX Aproximado
- Tuerca del rotor: Al torque del manual de servicio cada vez que saques el rotor. · Práctica de taller Aproximado

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha NMAX 155 (BBE4, Colombia), fig. 30 «Generator».
- Seguro: El generador también arranca el motor: mismo catálogo, fig. 37 (ref. 1, «Starter gen. cont. unit assy») y sin motor de arranque en ninguna figura.
- Seguro: Parada y arranque automáticos al detenerte y al girar el puño: manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), pág. 4-1.
- Seguro: El arranque se oprime con el freno delantero o trasero apretado: manual del propietario NMAX 155 (B6Y4, 2022: otra versión de la BBE4), pág. 6-10.
- Aprox.: Dibujo simplificado desde la derecha, como el plano; número de bobinas e imanes, aproximado.
- Aprox.: Orden del desarme: práctica de taller (no hay manual de servicio de la NMAX en la carpeta).
- Aprox.: Voltaje de carga y animación de «Cómo funciona»: aproximados, para mostrar la idea.
- Aprox.: Fallas, síntomas y decisiones: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `yamaha-nmax-155-2022-B6Y4-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 112 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 57 (impresa 7-3, 2 piezas), 103 (impresa 10-3, 1 piezas), 104 (impresa 10-4, 1 piezas), 105 (impresa 11-1, 1 piezas), 109 (impresa 13-1, 1 piezas), 110 (impresa 13-2, 1 piezas)
  claves buscadas: arandela, arranque, estator, generador, rotor, tornillos, tuerca · para más: `buscar_manual.py nmax-bbe4 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torque de la tuerca del rotor y de los tornillos del estator, medidas de las bobinas y voltaje de carga: no hay manual de servicio de la NMAX.
- 3D: ninguno (rotor y estator se entienden en el dibujo).
