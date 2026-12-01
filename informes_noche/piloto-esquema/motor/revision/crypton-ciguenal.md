<!-- json c6d1136c0e4c -->
# Revisión rápida · crypton-ciguenal

Cigüeñal y pistón · catálogo crypton-bf24 fig. 2 · página `motor/crypton-ciguenal.html`

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 0 avisos.
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Cigüeñal ×1 · 2 Muñón del cigüeñal ×1 · 3 Rodamiento de la biela ×1 · 4 Biela ×1 · 5 Contrapesa derecha ×1 · 6 Rodamiento del cigüeñal ×1 · 7 Chaveta del generador ×1 · 8 Pistón ×1 · 9 Pasador del pistón ×1 · 10 Seguros del pasador ×2 · 11 Juego de anillos ×1

## Grupos (nombre (id); tornillería aparte)
- **Pistón, pasador y anillos** [piston]: Pistón (8), Pasador del pistón (9), Juego de anillos (11) · Seguros del pasador (10)
- **Cigüeñal y biela** [ciguenal]: Cigüeñal (1), Contrapesa derecha (5), Biela (4), Muñón del cigüeñal (2), Rodamiento de la biela (3), Rodamiento del cigüeñal (6) · Chaveta del generador (7)

## Desarme
1. Pasador (taller). Con la culata y el cilindro fuera (fig. 1), tapa la boca del cárter con un trapo limpio. Saca un seguro (10) y empuja el pasador (9) con el dedo; si se pega, desbarba la ranura y, si sigue, usa el extractor 90890-01304. Sin martillo.
2. Pistón y anillos. Saca el pistón (8) y abre los anillos (11) con los dedos, sin rayarlo. Al armar: marcas de los anillos hacia arriba, flecha del pistón al escape, todo con aceite y seguros nuevos.
3. Cigüeñal (taller). Sin rotor, chaveta (7) ni cadena de distribución, con el cárter separado (fig. 8), saca el cigüeñal (1) con el separador 90890-01135. Cabeceo (descentramiento): máx. 0,045 mm. Rodamiento (6) derecho áspero: nuevo. Al armar: instalador.
4. Por dentro. La biela (4) gira en el rodamiento de agujas (3) sobre el muñón (2), metido a presión entre la contrapesa derecha (5) y la izquierda. Con juego lateral fuera de 0,11–0,41 mm se cambian biela, agujas o muñón con prensa, o el conjunto.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Cigüeñal** · cambia · taller · CIGUENAL COMPLETO · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El eje de acero del motor, armado a presión: dos mitades unidas por el muñón (2), con la biela (4) en medio. Del lado izquierdo sale el eje cónico del generador.
  - sirve: Convierte el sube y baja del pistón (8) en giro, que pasa al embrague y a la caja.
  - porque: Se cambia completo si el ancho sale de 40,45–40,50 mm o si se gastan la rueda dentada de la distribución o el rodamiento izquierdo, que viene con él (manual, p. 4-64). Con descentramiento de más de 0,045 mm, el manual pide cigüeñal, rodamiento o ambos (p. 4-63). Si el juego lateral de la biela sale de 0,11–0,41 mm, el manual deja cambiar la biela, las agujas o el muñón (p. 4-64), que vienen sueltos en el catálogo; en el taller se hace con prensa.
  - cuando: No tiene mantenimiento propio: lo cuida el aceite a tiempo.
  - fallas: desgaste: Con aceite viejo o poco aceite se gasta el rodamiento de la biela.; maluso: Pasarse de rpm en frío lo castiga.
  - sintomas: Golpeteo grave desde abajo del motor que sube con las rpm.; Vibración rara en todo el motor.; Limaduras en el aceite.
  - arrastra: Cigüeñal descentrado → vibra y castiga los rodamientos → el motor se daña.
  - conecta: 4, 6, 5, 7 · efectos: 0
- **2 · Muñón del cigüeñal** · cambia · taller · PASADOR MANIVELA 1 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El eje corto, fuera del centro, que une las dos mitades del cigüeñal; sobre él gira la biela (4). El manual lo llama «pasador del cigüeñal»: su «muñón del cigüeñal» es el eje de bancada.
  - sirve: Es el codo del cigüeñal: el punto donde la biela empuja para hacerlo girar.
  - porque: Va metido a presión. Si el juego lateral de la biela sale de 0,11–0,41 mm, el manual pide cambiar las agujas, el muñón o la biela (p. 4-64): en el taller se hace con prensa; si no, va el cigüeñal completo.
  - cuando: Solo cuando se abre el cárter.
  - fallas: desgaste: Con aceite sucio se marca donde corren las agujas.
  - sintomas: Golpeteo grave desde abajo del motor.
  - arrastra: Muñón marcado → la biela golpea → se daña el cigüeñal entero.
  - conecta: 4, 3, 1 · efectos: 0
- **3 · Rodamiento de la biela** · cambia · taller · COJINETE DE RODILLOS · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El rodamiento de agujas que va dentro del ojo grande de la biela (4), sobre el muñón (2).
  - sirve: Deja girar la biela con poco roce, a muchas rpm.
  - porque: Viene armado en el cigüeñal: con juego se cambia con prensa (con la biela o el muñón) o va el conjunto (manual, p. 4-64).
  - cuando: Revísalo cuando se abra el cárter: la biela no debe tener juego hacia arriba y abajo; de lado sí tiene un poco (0,11 a 0,41 mm, manual p. 4-64).
  - fallas: desgaste: Se gasta si el aceite está viejo o el nivel bajo.
  - sintomas: Golpeteo grave que sube con las rpm.; Juego de la biela al moverla hacia arriba y abajo.
  - arrastra: Agujas gastadas → la biela golpea → el muñón se marca.
  - conecta: 4, 2 · efectos: 0
- **4 · Biela** · cambia · taller · BIELA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La barra de acero que une el pistón (8) con el cigüeñal: el ojo chico arriba, en el pasador (9), y el grande abajo, en el muñón (2).
  - sirve: Lleva el empuje del pistón al cigüeñal y lo hace girar.
  - porque: Juego lateral en el ojo grande: 0,11 a 0,41 mm (manual, p. 4-64). Fuera de eso: biela, agujas o muñón nuevos con prensa, o el cigüeñal completo.
  - cuando: Revísala cuando se abra el motor.
  - fallas: desgaste: Con aceite viejo se gastan los dos ojos.; maluso: Si el motor se recalienta o se queda sin aceite, se puede partir.
  - sintomas: Golpeteo desde abajo del motor.; Juego lateral de más al moverla de lado.
  - arrastra: Biela con juego → golpea → puede partirse y romper el cárter.
  - conecta: 2, 3, 9, 8 · efectos: 0
- **5 · Contrapesa derecha** · cambia · taller · MANIVELA 2 · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La mitad derecha del cigüeñal, con el eje que va hacia el embrague.
  - sirve: Hace de contrapeso: equilibra el peso del pistón y la biela para que el motor vibre menos, y saca el giro hacia el embrague.
  - porque: Viene armada a presión en el cigüeñal. El catálogo la vende suelta, pero el manual no la cambia aparte: con daño va el conjunto.
  - cuando: Solo cuando se abre el cárter.
  - fallas: golpe: Un golpe al armar la descentra.
  - sintomas: Vibración rara en el motor.; Estrías gastadas en el eje.
  - arrastra: Contrapesa descentrada → vibra → castiga los rodamientos.
  - conecta: 1, 6 · efectos: 0
- **6 · Rodamiento del cigüeñal** · cambia · taller · COJINETE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El rodamiento de bolas grande del lado derecho (embrague), junto a la contrapesa derecha (5); el del lado izquierdo viene con el cigüeñal y no se vende suelto.
  - sirve: Sostiene el cigüeñal centrado y lo deja girar suave.
  - porque: Con aspereza o juego va nuevo, montado a presión y aceitado (manual, p. 4-65).
  - cuando: Gíralo con la mano cuando se abra el cárter.
  - fallas: desgaste: Se gasta con los km y con aceite sucio.
  - sintomas: Ronquido desde abajo del motor que sube con las rpm.; Aspereza o juego al girarlo con la mano.
  - arrastra: Rodamiento gastado → el cigüeñal se descentra → golpea y vibra.
  - conecta: 1, 5 · efectos: 0
- **7 · Chaveta del generador** · cambia · taller · CUNA WOODRUFF · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La chaveta de media luna del eje cónico del cigüeñal, lado izquierdo.
  - sirve: Pone en su sitio el rotor del generador para que el encendido quede a tiempo.
  - porque: Cortada o marcada, va nueva: es barata.
  - cuando: Revísala cuando se quite el generador.
  - fallas: maluso: Si la tuerca del rotor queda floja, la chaveta se corta.
  - sintomas: Encendido fuera de tiempo: arranca mal o pierde fuerza.; Chaveta cortada al quitar el rotor.
  - arrastra: Chaveta cortada → el rotor se corre → la chispa sale a destiempo.
  - conecta: 1 · efectos: 0
- **8 · Pistón** · cambia · taller · PISTON (NORMA) · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El pistón de aluminio que sube y baja dentro del cilindro, con tres ranuras para los anillos (11) y una flecha en la cabeza que va hacia el escape.
  - sirve: Recibe la explosión y empuja la biela (4); con los anillos, sella la cámara.
  - porque: Juego con el cilindro: 0,020 a 0,035 mm, límite 0,15 mm (manual, p. 4-31). Fuera de eso: cilindro rectificado y pistón y anillos de sobremedida (0,50 o 1,00 mm), o cilindro nuevo, siempre con pistón y anillos nuevos en conjunto.
  - cuando: Revísalo cuando se baje el cilindro.
  - fallas: desgaste: Se gasta la falda contra el cilindro.; maluso: Si el motor se recalienta, se pega o se raya.
  - sintomas: Humo azul y consumo de aceite.; Golpeteo metálico en frío que se calma al calentar.; Pierde fuerza y compresión.
  - arrastra: Pistón gastado → pasa aceite a la cámara → humo azul y bujía sucia.
  - conecta: 11, 9, 10, 4 · efectos: 0
- **9 · Pasador del pistón** · cambia · taller · PASADOR, PISTON · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El eje hueco de acero que une el pistón (8) con el ojo chico de la biela (4).
  - sirve: Deja que la biela oscile mientras el pistón sube y baja.
  - porque: Diámetro de 12,996 a 13,000 mm, límite 12,976 mm (manual, p. 4-33). Por debajo, va nuevo.
  - cuando: Revísalo cuando se baje el cilindro.
  - fallas: desgaste: Se gasta y le da juego al ojo chico de la biela.
  - sintomas: Golpeteo seco arriba del motor.
  - arrastra: Pasador gastado → golpea → se agranda el ojo de la biela.
  - conecta: 8, 10, 4 · efectos: 0
- **10 · Seguros del pasador** · cambia · taller · SEGURO · 2 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: Los dos aros de alambre que trancan el pasador (9) en el pistón (8), uno a cada lado.
  - sirve: No dejan que el pasador se corra y raye el cilindro.
  - porque: Van nuevos en cada armado (manual, p. 4-34); antes de meterlos, tapa la boca del cárter con un trapo para que no caigan adentro.
  - cuando: Nuevos cada vez que se saque el pasador.
  - fallas: maluso: Reutilizado o mal metido, se sale de su ranura.
  - sintomas: Raya vertical en el cilindro.
  - arrastra: Seguro suelto → el pasador se corre → raya el cilindro.
  - conecta: 9, 8 · efectos: 0
- **11 · Juego de anillos** · cambia · taller · JUEGO DE ANILLOS (NORMA) · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: Tres aros que van en las ranuras del pistón (8): el de arriba, el segundo y el de aceite.
  - sirve: Sellan la cámara para que no pase la compresión al cárter y raspan el aceite de la pared del cilindro.
  - porque: Abertura del de arriba: 0,10 a 0,20 mm, límite 0,40 mm (manual, p. 4-32). Fuera de eso, el juego completo nuevo, del mismo tamaño que el pistón.
  - cuando: Revísalos cuando se baje el cilindro.
  - fallas: desgaste: Se gastan con los km y pierden tensión.; maluso: Con aceite viejo se pegan en su ranura.
  - sintomas: Humo azul y consumo de aceite.; Pierde fuerza y le cuesta arrancar.; Salen gases y aceite por el respiradero del cárter.
  - arrastra: Anillos gastados → pasa compresión al cárter → humo, aceite consumido y menos fuerza.
  - conecta: 8, 9 · efectos: 0

## Cómo funciona
1. 1 · Admisión. El pistón (8) baja del punto muerto superior y chupa la mezcla de aire y gasolina por la válvula de admisión. El cigüeñal da media vuelta: 180°.
2. 2 · Compresión. Con las válvulas cerradas, el pistón sube y aprieta la mezcla. Los anillos (11) sellan contra el cilindro para que no se escape. Cigüeñal: 360°.
3. 3 · Explosión. Salta la chispa, la mezcla se quema y empuja el pistón hacia abajo con fuerza. La biela (4) convierte ese empujón en giro del cigüeñal (1): 540°.
4. 4 · Escape. El pistón vuelve a subir y saca los gases quemados por la válvula de escape. Con dos vueltas (720°) termina el ciclo y vuelve a empezar.
5. 5 · Equilibrio. Las mitades del cigüeñal hacen de contrapeso y equilibran el peso del pistón y la biela: por eso el motor vibra menos. El rodamiento (6) lo mantiene centrado.
6. 6 · Anillos gastados. En la explosión los gases pasan por los anillos al cárter y el motor pierde fuerza; como ya no raspan la pared, sube aceite a la cámara y sale humo azul. Toca medir y cambiar anillos.

## Si falla
- **Aceite vencido**: Rodamiento de la biela: Las agujas trabajan con aceite sucio y se gastan. → Biela: La biela toma juego y golpea. → Muñón del cigüeñal: El muñón se marca: toca cambiar con prensa la biela, las agujas y el muñón, que se gastan juntos, o el cigüeñal completo.
- **Anillos gastados**: Juego de anillos: Ya no sellan contra el cilindro. → Pistón: Se escapa compresión al cárter y sube aceite a la cámara: humo azul. → Cigüeñal: Pasa menos fuerza al cigüeñal y el motor rinde poco.
- **Seguro reutilizado**: Seguros del pasador: Pierde tensión y se sale de su ranura. → Pasador del pistón: El pasador se corre hacia un lado. → Pistón: Raya el cilindro: toca rectificar con pistón y anillos de sobremedida, o cambiar el cilindro.

## Cuándo
- Aceite del motor (cuida biela y pistón): A los 1.000 km y cada 2.000 km. · Manual del propietario Yamaha Crypton FI (T115FL-5, códigos BF2), copia entregada por el usuario, cuadro de mantenimiento (cap. 7; columnas 1.000 km o 1 mes, 3.000 o 4, 5.000 o 7, 7.000 o 10, 9.000 o 13; después se repite el ciclo cada 2.000 km), fila 20 'Aceite de motor: cambiar. En los primeros 1000 km y cada 2000 km'; consultado el 14-nov-2026 Seguro

## Fuentes y certezas
- Seguro: Números, nombres, cantidades, códigos y sobremedidas (0,50 y 1,00 mm): catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 2.
- Seguro: Trapo en la boca del cárter, pasador sin martillo, marcas de los anillos hacia arriba, flecha al escape, seguros nuevos (p. 4-34), juego pistón-cilindro (0,020 a 0,035 mm, límite 0,15), abertura de anillos y pasador: manual de taller Crypton FI 115, «Cilindro y pistón» (p. 4-29 a 4-34).
- Seguro: Herramienta 90890-01135, descentramiento (límite 0,045 mm), juego lateral de la biela (0,11 a 0,41 mm), rodamientos con aceite e instalador del cigüeñal: manual de taller Crypton FI 115, «Cigüeñal» (p. 4-62 a 4-65).
- Seguro: Aceite a los 1.000 km y cada 2.000 km: manual del propietario Crypton FI (T115FL-5), cuadro, fila 20.
- Aprox.: Dibujo: vista con el eje del cigüeñal hacia el lector, proporciones aproximadas.
- Aprox.: «Cómo funciona»: esquema de un motor de cuatro tiempos; ángulos redondos para mostrar la idea.
- Aprox.: Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-propietario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 97 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 70 (impresa 7-33, 2 piezas), 71 (impresa 7-34, 2 piezas), 72 (impresa 7-35, 2 piezas), 82 (impresa 8-3, 1 piezas), 91 (impresa 13-7, 1 piezas), 92 (impresa 13-8, 2 piezas)
- `manual-taller-crypton-fi-115.pdf` (manual de servicio; 199 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 12 (impresa 4-29, 3 piezas), 13 (impresa -, 3 piezas), 47 (impresa 4-64, 4 piezas), 191 (impresa -, 2 piezas), 192 (impresa 8-2, 2 piezas), 194 (impresa 8-4, 2 piezas)
- `manual-usuario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 101 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 50 (impresa 6-12, 1 piezas), 63 (impresa 6-25, 1 piezas), 70 (impresa 6-32, 2 piezas), 71 (impresa 6-33, 1 piezas), 75 (impresa 7-3, 1 piezas), 85 (impresa 10-2, 3 piezas)
  claves buscadas: biela, chaveta, contrapesa, juego, muñón, pasador, pistón, rodamiento, seguros · para más: `buscar_manual.py crypton-bf24 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Cigüeñal y pistón sin tarea en garaje/intervalos (no tienen cambio por km; «Cuándo» solo trae el aceite).
- Medidas de la falda del pistón (49,970 a 49,985 mm) y del cilindro (50,000 a 50,010 mm) quedan en el manual; la ficha da solo el juego.
