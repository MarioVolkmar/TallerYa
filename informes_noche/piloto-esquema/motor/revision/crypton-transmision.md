<!-- json d721dc811742 -->
# Revisión rápida · crypton-transmision

Transmisión (caja de 4 marchas) · catálogo crypton-bf24 fig. 13 · página `motor/crypton-transmision.html`

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 0 avisos.
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 4.5 · 8: 5.0 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.85

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Eje primario ×1 · 2 Piñón de 3.ª ×1 · 3 Piñón de 4.ª ×1 · 4 Arandela del piñón de 4.ª ×1 · 5 Seguro del piñón de 4.ª ×1 · 6 Piñón de 2.ª ×1 · 7 Arandela del piñón de 2.ª ×1 · 8 Seguro del piñón de 2.ª ×1 · 9 Cojinete del primario (lado del embrague) ×1 · 10 Cojinete del primario (lado de la cadena) ×1 · 11 Placa del cojinete ×1 · 12 Pernos de la placa ×2 · 13 Eje secundario ×1 · 14 Arandela de la rueda de 3.ª ×1 · 15 Seguro de la rueda de 3.ª ×1 · 16 Rueda de 4.ª ×1 · 17 Rueda de 3.ª ×1 · 18 Rueda de 1.ª ×1 · 19 Collar de la rueda de 1.ª ×1 · 20 Arandela de la rueda de 1.ª ×1 · 21 Seguro de la rueda de 1.ª ×1 · 22 Cojinete del secundario (lado del embrague) ×1 · 23 Cojinete del secundario (lado de la cadena) ×1 · 24 Retén del eje secundario ×1 · 25 Piñón de salida ×1 · 26 Soporte del piñón de salida ×1 · 27 Tornillo del soporte ×1

## Grupos (nombre (id); tornillería aparte)
- **Piñón de salida** [salida]: Piñón de salida (25), Soporte del piñón de salida (26) · Tornillo del soporte (27)
- **Eje secundario y ruedas** [secundario]: Eje secundario (13), Rueda de 1.ª (18), Rueda de 4.ª (16), Rueda de 3.ª (17), Collar de la rueda de 1.ª (19), Cojinete del secundario (lado del embrague) (22), Cojinete del secundario (lado de la cadena) (23), Retén del eje secundario (24) · Arandelas y seguros (14, 15, 20, 21)
- **Eje primario y piñones** [primario]: Eje primario (1), Piñón de 4.ª (3), Piñón de 3.ª (2), Piñón de 2.ª (6), Cojinete del primario (lado del embrague) (9), Cojinete del primario (lado de la cadena) (10), Placa del cojinete (11) · Arandelas y seguros (4, 5, 7, 8) · Pernos de la placa (12)

## Desarme
1. Piñón de salida. Quita el pedal de cambios y la tapa del piñón y afloja la cadena. Saca el tornillo (27), gira el soporte (26) y saca el piñón (25) de la cadena. Al armar: tornillo a 10 N·m.
2. Ejes fuera (taller). Cárter separado (fig. 8), sin horquillas ni tambor (fig. 14). Saca los dos ejes juntos; placa (11) y pernos (12) salen solo para cambiar el cojinete (9). Al armar: pernos a 7 N·m con traba roscas; caja en neutro y que gire libre.
3. Eje secundario (taller). Saca el cojinete (22) con extractor, el seguro (21), la arandela (20), el collar (19) y las ruedas de 1.ª (18) y 4.ª (16); luego seguro (15), arandela (14) y rueda de 3.ª (17). Al armar: seguros nuevos.
4. Eje primario (taller). Saca cojinete (10) con extractor, seguro (8), arandela (7) y piñones de 2.ª (6) y 3.ª (2); luego seguro (5), arandela (4) y piñón de 4.ª (3). Al armar: engranajes con aceite de disulfuro de molibdeno, seguros nuevos.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Eje primario** · cambia · taller · EJE PRIMARIO (12T) · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El eje de abajo en el dibujo, el que recibe el giro del embrague. Trae el piñón de 1.ª hecho en el mismo eje y lleva los demás piñones.
  - sirve: Con el piñón de 1.ª y el de 3.ª, que giran con él, mueve sus ruedas del eje de arriba; los de 2.ª y 4.ª giran sueltos hasta que el piñón de 3.ª los traba.
  - porque: Si se tuerce más de 0,08 mm (reloj comparador) o el piñón de 1.ª está picado, va nuevo: el piñón no se cambia aparte (manual, p. 4-70).
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con aceite viejo se gastan las estrías y el piñón de 1.ª.; maluso: Golpes de cambio fuertes lo pueden torcer.
  - sintomas: Ruido de la caja en todas las marchas.; Vibración que crece con las vueltas.
  - arrastra: Eje torcido → los piñones engranan mal → ruido y desgaste de toda la caja.
  - conecta: 3, 2, 6, 9, 10 · efectos: 0
- **2 · Piñón de 3.ª** · cambia · taller · ENGRANAJE PINON DE 3RA (17T) · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El piñón de 3.ª del eje primario, con dientes laterales en las dos caras (en naranja en el dibujo); se desliza sobre las estrías del eje (flecha ↔).
  - sirve: Gira siempre con el eje. Una horquilla del cambio (fig. 14) lo corre para que sus dientes laterales traben al eje el piñón de 2.ª (6), en 2.ª, o el piñón de 4.ª (3), en 4.ª.
  - porque: Con picaduras, dientes desportillados, decoloración azul o desgaste, va nuevo (manual, p. 4-70). Si los dientes laterales están redondeados, también: por eso se sale el cambio.
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con aceite viejo o poco aceite se pican los dientes.; maluso: Cambiar acelerado o de un pisotón golpea los dientes laterales.
  - sintomas: La moto se sale de cambio; Ruido de dientes en la caja
  - arrastra: Dientes laterales redondeados → la marcha se suelta bajo carga → se gasta la rueda vecina.
  - conecta: 1, 17, 6, 3 · efectos: 0
- **3 · Piñón de 4.ª** · cambia · taller · ENGRANAJE PINON DE 4TA (22T) · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El piñón de 4.ª del eje primario, el más grande de ese eje.
  - sirve: Gira suelto en el eje y engrana siempre con la rueda de 4.ª (16); en 4.ª el piñón de 3.ª (2) lo traba al eje y pasa el giro casi uno a uno.
  - porque: Con picaduras, dientes desportillados, decoloración azul o desgaste, va nuevo (manual, p. 4-70). Revisa también la rueda o el piñón con que engrana.
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con aceite viejo o poco aceite se pican los dientes.
  - sintomas: Zumbido o chillido en una sola marcha; Ruido de dientes en la caja
  - arrastra: Diente picado → zumbido en esa marcha → limaduras en el aceite.
  - conecta: 1, 16, 2 · efectos: 0
- **4 · Arandela del piñón de 4.ª** · reutiliza · taller · ARANDELA DE SEPARACION · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela plana junto al piñón de 4.ª (3).
  - sirve: Hace de tope del engranaje contra el seguro y reparte el roce.
  - porque: Si está plana y sin marcas, se vuelve a poner.
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con los km se marca donde roza el engranaje.
  - sintomas: Ruido de la caja si está gastada.
  - arrastra: Arandela gastada → el engranaje baila → ruido.
  - conecta: 3, 5 · efectos: 0
- **5 · Seguro del piñón de 4.ª** · cambia · taller · SEGURO · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El anillo de acero abierto que se mete en la ranura del eje, junto al piñón de 4.ª (3).
  - sirve: Tranca la arandela y el engranaje para que no se corran sobre el eje.
  - porque: Va nuevo cada vez que se saque (manual, p. 4-67 y 4-70).
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: maluso: Reusarlo o abrirlo de más lo deja flojo.
  - sintomas: La moto se sale de cambio o hace ruido si se suelta.
  - arrastra: Seguro flojo → el engranaje se corre → la marcha se suelta.
  - conecta: 4, 3, 1 · efectos: 0
- **6 · Piñón de 2.ª** · cambia · taller · ENGRANAJE DE PINON DE 2DA(16T) · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El piñón de 2.ª del eje primario, cerca del cojinete del lado de la cadena.
  - sirve: Gira suelto en el eje y engrana siempre con la rueda de 2.ª, hecha en el eje secundario (13); en 2.ª el piñón de 3.ª (2) lo traba al eje.
  - porque: Con picaduras, dientes desportillados, decoloración azul o desgaste, va nuevo (manual, p. 4-70). Revisa también la rueda o el piñón con que engrana.
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con aceite viejo o poco aceite se pican los dientes.
  - sintomas: Zumbido o chillido en una sola marcha; Ruido de dientes en la caja
  - arrastra: Diente picado → zumbido en esa marcha → limaduras en el aceite.
  - conecta: 1, 13, 2 · efectos: 0
- **7 · Arandela del piñón de 2.ª** · reutiliza · taller · ARANDELA PLANA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela plana junto al piñón de 2.ª (6).
  - sirve: Hace de tope del engranaje contra el seguro y reparte el roce.
  - porque: Si está plana y sin marcas, se vuelve a poner.
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con los km se marca donde roza el engranaje.
  - sintomas: Ruido de la caja si está gastada.
  - arrastra: Arandela gastada → el engranaje baila → ruido.
  - conecta: 6, 8 · efectos: 0
- **8 · Seguro del piñón de 2.ª** · cambia · taller · PRESILLA REDONDA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El anillo de acero abierto que se mete en la ranura del eje, junto al piñón de 2.ª (6).
  - sirve: Tranca la arandela y el engranaje para que no se corran sobre el eje.
  - porque: Va nuevo cada vez que se saque (manual, p. 4-67 y 4-70).
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: maluso: Reusarlo o abrirlo de más lo deja flojo.
  - sintomas: La moto se sale de cambio o hace ruido si se suelta.
  - arrastra: Seguro flojo → el engranaje se corre → la marcha se suelta.
  - conecta: 7, 6, 1 · efectos: 0
- **9 · Cojinete del primario (lado del embrague)** · cambia · taller · COJINETE · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El cojinete de bolas del eje primario, del lado del embrague, metido en el cárter.
  - sirve: Sostiene el eje primario y lo deja girar suave.
  - porque: Si gira áspero o con juego, va nuevo, aceitado con aceite de motor (manual, p. 4-70).
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con aceite sucio se gasta.
  - sintomas: Ronquido de la caja que sube con la velocidad.; Juego del eje.
  - arrastra: Cojinete gastado → el eje cabecea → los dientes engranan mal.
  - conecta: 1, 11 · efectos: 0
- **10 · Cojinete del primario (lado de la cadena)** · cambia · taller · COJINETE · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El cojinete de bolas del eje primario, del lado de la cadena, montado en la punta del eje y alojado en el cárter.
  - sirve: Sostiene el eje primario y lo deja girar suave.
  - porque: Si gira áspero o con juego, va nuevo, aceitado con aceite de motor (manual, p. 4-70).
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con aceite sucio se gasta.
  - sintomas: Ronquido de la caja que sube con la velocidad.; Juego del eje.
  - arrastra: Cojinete gastado → el eje cabecea → los dientes engranan mal.
  - conecta: 1 · efectos: 0
- **11 · Placa del cojinete** · reutiliza · taller · PLACA, DE CUBIERTA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La placa de acero que tapa el cojinete del primario (9) del lado del embrague.
  - sirve: Tranca el cojinete en el cárter para que no se salga.
  - porque: Si está plana se vuelve a poner, con los pernos a 7 N·m y traba roscas (manual, p. 4-67).
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: maluso: Pernos sin traba roscas se aflojan.
  - sintomas: Ruido de la caja si el cojinete se corre.
  - arrastra: Placa floja → el cojinete se corre → el eje cabecea.
  - conecta: 9, 12 · efectos: 0
- **12 · Pernos de la placa** · reutiliza · taller · PERNO · 2 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: Los dos pernos que sujetan la placa del cojinete (11).
  - sirve: Mantienen la placa firme contra el cárter.
  - porque: Con la rosca sana se vuelven a poner, a 7 N·m con traba roscas (manual, p. 4-67).
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: maluso: Sin traba roscas se aflojan con la vibración.
  - sintomas: Ruido de la caja si se aflojan.
  - arrastra: Perno flojo → la placa se suelta → el cojinete se corre.
  - conecta: 11 · efectos: 0
- **13 · Eje secundario** · cambia · taller · EJE DE TRACCION COMPLETO · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El eje de arriba en el dibujo, el que sale del motor hasta el piñón de la cadena. Trae la rueda de 2.ª hecha en el mismo eje y lleva las demás ruedas.
  - sirve: Recibe el giro de la rueda que esté trabada en cada marcha y lo lleva al piñón de salida (25).
  - porque: Si se tuerce más de 0,08 mm o la rueda de 2.ª está picada, va nuevo (manual, p. 4-70).
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con aceite viejo se gastan las estrías y la rueda de 2.ª.; maluso: Tirones de cadena y golpes lo castigan.
  - sintomas: Ruido de la caja en todas las marchas.; Aceite por el piñón de salida (retén).
  - arrastra: Eje torcido → ruido y desgaste de la caja.
  - conecta: 18, 16, 17, 23, 25 · efectos: 0
- **14 · Arandela de la rueda de 3.ª** · reutiliza · taller · ARANDELA DE SEPARACION · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela plana junto a la rueda de 3.ª (17).
  - sirve: Hace de tope del engranaje contra el seguro y reparte el roce.
  - porque: Si está plana y sin marcas, se vuelve a poner.
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con los km se marca donde roza el engranaje.
  - sintomas: Ruido de la caja si está gastada.
  - arrastra: Arandela gastada → el engranaje baila → ruido.
  - conecta: 17, 15 · efectos: 0
- **15 · Seguro de la rueda de 3.ª** · cambia · taller · SEGURO · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El anillo de acero abierto que se mete en la ranura del eje, junto a la rueda de 3.ª (17).
  - sirve: Tranca la arandela y el engranaje para que no se corran sobre el eje.
  - porque: Va nuevo cada vez que se saque (manual, p. 4-67 y 4-70).
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: maluso: Reusarlo o abrirlo de más lo deja flojo.
  - sintomas: La moto se sale de cambio o hace ruido si se suelta.
  - arrastra: Seguro flojo → el engranaje se corre → la marcha se suelta.
  - conecta: 14, 17, 13 · efectos: 0
- **16 · Rueda de 4.ª** · cambia · taller · ENGRANAJE DE RUEDA 4TA (23T) · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La rueda de 4.ª del eje secundario, con dientes laterales (en naranja en el dibujo); se desliza sobre las estrías del eje (flecha ↔).
  - sirve: Gira siempre con el eje. Una horquilla del cambio (fig. 14) la corre para que sus dientes laterales traben al eje la rueda de 1.ª (18), en 1.ª, o la rueda de 3.ª (17), en 3.ª.
  - porque: Con picaduras, dientes desportillados, decoloración azul o desgaste, va nuevo (manual, p. 4-70). Si los dientes laterales están redondeados, también: por eso se sale el cambio.
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con aceite viejo o poco aceite se pican los dientes.; maluso: Cambiar acelerado o de un pisotón golpea los dientes laterales.
  - sintomas: La moto se sale de cambio; Ruido de dientes en la caja
  - arrastra: Dientes laterales redondeados → la marcha se suelta bajo carga → se gasta la rueda vecina.
  - conecta: 13, 3, 18, 17 · efectos: 0
- **17 · Rueda de 3.ª** · cambia · taller · ENGRANAJE RUEDA DE 3RA (23T) · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La rueda de 3.ª del eje secundario.
  - sirve: Engrana siempre con el piñón de 3.ª (2); gira suelta en el eje hasta que en 3.ª la rueda de 4.ª (16) la traba.
  - porque: Con picaduras, dientes desportillados, decoloración azul o desgaste, va nuevo (manual, p. 4-70). Revisa también la rueda o el piñón con que engrana.
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con aceite viejo o poco aceite se pican los dientes.
  - sintomas: Zumbido o chillido en una sola marcha; Ruido de dientes en la caja
  - arrastra: Diente picado → zumbido en esa marcha → limaduras en el aceite.
  - conecta: 13, 2, 16 · efectos: 0
- **18 · Rueda de 1.ª** · cambia · taller · ENGRANAJE RUEDA DE 1 RA (34T) · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La rueda más grande del eje secundario: la de 1.ª.
  - sirve: Engrana con el piñón de 1.ª del eje primario (1): piñón chico y rueda grande dan la fuerza para arrancar. Gira suelta sobre el collar (19) hasta que en 1.ª la rueda de 4.ª (16) la traba.
  - porque: Con picaduras, dientes desportillados, decoloración azul o desgaste, va nuevo (manual, p. 4-70). Revisa también la rueda o el piñón con que engrana.
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con aceite viejo o poco aceite se pican los dientes.
  - sintomas: Zumbido o chillido en una sola marcha; Ruido de dientes en la caja; Ruido al arrancar en 1.ª
  - arrastra: Diente picado → zumbido en esa marcha → limaduras en el aceite.
  - conecta: 13, 1, 16, 19 · efectos: 0
- **19 · Collar de la rueda de 1.ª** · reutiliza · taller · ESPACIADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El casquillo liso en el que gira la rueda de 1.ª (18) sobre el eje.
  - sirve: Deja que la rueda de 1.ª gire suelta sobre el eje hasta que la traben.
  - porque: Rayado o con juego, va nuevo junto con la revisión de la rueda.
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con aceite viejo se gasta.
  - sintomas: Ruido en 1.ª.; Rueda de 1.ª con juego.
  - arrastra: Collar gastado → la rueda de 1.ª baila → ruido y desgaste.
  - conecta: 18, 20, 13 · efectos: 0
- **20 · Arandela de la rueda de 1.ª** · reutiliza · taller · ARANDELA PLANA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela plana junto al collar (19) de la rueda de 1.ª.
  - sirve: Hace de tope del engranaje contra el seguro y reparte el roce.
  - porque: Si está plana y sin marcas, se vuelve a poner.
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con los km se marca donde roza el engranaje.
  - sintomas: Ruido de la caja si está gastada.
  - arrastra: Arandela gastada → el engranaje baila → ruido.
  - conecta: 19, 21 · efectos: 0
- **21 · Seguro de la rueda de 1.ª** · cambia · taller · PRESILLA REDONDA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El anillo de acero abierto que se mete en la ranura de la punta del eje secundario, junto a la arandela (20).
  - sirve: Tranca la arandela y el engranaje para que no se corran sobre el eje.
  - porque: Va nuevo cada vez que se saque (manual, p. 4-67 y 4-70).
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: maluso: Reusarlo o abrirlo de más lo deja flojo.
  - sintomas: La moto se sale de cambio o hace ruido si se suelta.
  - arrastra: Seguro flojo → el engranaje se corre → la marcha se suelta.
  - conecta: 20, 13 · efectos: 0
- **22 · Cojinete del secundario (lado del embrague)** · cambia · taller · COJINETE · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El cojinete de bolas del eje secundario, del lado del embrague, montado en la punta del eje y alojado en el cárter.
  - sirve: Sostiene el eje secundario y lo deja girar suave.
  - porque: Si gira áspero o con juego, va nuevo, aceitado con aceite de motor (manual, p. 4-70).
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con aceite sucio se gasta.
  - sintomas: Ronquido de la caja que sube con la velocidad.; Juego del eje.
  - arrastra: Cojinete gastado → el eje cabecea → los dientes engranan mal.
  - conecta: 13, 21 · efectos: 0
- **23 · Cojinete del secundario (lado de la cadena)** · cambia · taller · COJINETE · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El cojinete de bolas del eje secundario, del lado de la cadena, metido en el cárter.
  - sirve: Sostiene el eje secundario y lo deja girar suave.
  - porque: Si gira áspero o con juego, va nuevo, aceitado con aceite de motor (manual, p. 4-70).
  - cuando: Revísalo cuando se abra el cárter.
  - fallas: desgaste: Con aceite sucio se gasta.
  - sintomas: Ronquido de la caja que sube con la velocidad.; Juego del eje.
  - arrastra: Cojinete gastado → el eje cabecea → los dientes engranan mal.
  - conecta: 13, 24 · efectos: 0
- **24 · Retén del eje secundario** · cambia · taller · SELLO ACEITE · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El retén de caucho por donde sale el eje secundario (13) del cárter, detrás del piñón de salida.
  - sirve: No deja salir el aceite por el eje.
  - porque: Si gotea, va nuevo, con grasa de litio en el labio (manual, p. 4-67).
  - cuando: Revísalo en cada cambio de aceite: aceite junto al piñón es su aviso.
  - fallas: desgaste: Con los km se endurece y deja pasar aceite.
  - sintomas: Aceite alrededor del piñón de salida.; Cadena siempre untada de aceite del motor.
  - arrastra: Retén duro → gotea aceite → baja el nivel → sufre la caja.
  - conecta: 13, 23, 25 · efectos: 0
- **25 · Piñón de salida** · cambia · media · CORONA (14T) · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El piñón de 14 dientes que va en la punta del eje secundario (13), por fuera del motor: el que mueve la cadena.
  - sirve: Pasa el giro de la caja a la cadena y a la rueda trasera.
  - porque: Con dientes en punta o en gancho va nuevo, junto con la cadena y la corona de atrás.
  - cuando: Revísalo cada vez que lubriques o ajustes la cadena.
  - fallas: desgaste: Se gasta con la cadena, más rápido si va seca o floja.
  - sintomas: Cadena que salta o golpea.; Dientes en punta o en gancho.
  - arrastra: Piñón gastado → la cadena salta → se gasta la corona.
  - conecta: 13, 26, 27 · efectos: 0
- **26 · Soporte del piñón de salida** · reutiliza · media · SOPORTE DE CORONA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La placa con estrías que tranca el piñón de salida (25) en el eje.
  - sirve: Sostiene el piñón para que no se salga del eje.
  - porque: Si no está gastada se vuelve a poner, con el tornillo a 10 N·m (manual, p. 4-67).
  - cuando: Cada vez que se saque el piñón.
  - fallas: maluso: Si el tornillo queda flojo, el piñón baila.
  - sintomas: Golpeteo en el piñón de salida.
  - arrastra: Soporte flojo → el piñón baila → se comen las estrías del eje.
  - conecta: 25, 27 · efectos: 0
- **27 · Tornillo del soporte** · reutiliza · media · CERROJO, REBORDE HUECO PROFUND · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: El tornillo con brida que sujeta el soporte (26) del piñón de salida.
  - sirve: Mantiene firme el soporte y el piñón.
  - porque: Con la rosca sana se vuelve a poner, a 10 N·m (manual, p. 4-67).
  - cuando: Cada vez que se saque el piñón.
  - fallas: maluso: Mal apretado se afloja.
  - sintomas: Golpeteo en el piñón de salida.
  - arrastra: Tornillo flojo → el piñón baila → se dañan las estrías.
  - conecta: 26, 25 · efectos: 0

## Cómo funciona
1. 1 · Neutro. El eje primario (1) gira con el embrague y sus piñones de 1.ª y 3.ª hacen girar sueltas sus ruedas, pero ninguna está trabada al eje secundario (13): la moto no avanza.
2. 2 · Primera. La horquilla corre la rueda de 4.ª (16) y sus dientes laterales traban la rueda de 1.ª (18): piñón de 12 dientes y rueda de 34. El secundario gira casi tres veces más lento, con mucha fuerza.
3. 3 · Segunda y tercera. En 2.ª el piñón de 3.ª (2) se corre y traba el piñón de 2.ª (6), que mueve la rueda de 2.ª del eje; en 3.ª la rueda de 4.ª (16) se corre al otro lado y traba la rueda de 3.ª (17): 23 a 17, más velocidad.
4. 4 · Cuarta. El piñón de 3.ª (2) se corre al otro lado y traba el piñón de 4.ª (3), de 22 dientes, que mueve la rueda de 4.ª (16), de 23: casi uno a uno. La moto va rápido y el motor descansa.
5. 5 · Se sale el cambio. Si los dientes laterales están redondeados o el seguro quedó flojo, la rueda se suelta con la carga y la moto cae a neutro. Toca abrir el cárter (taller).

## Si falla
- **Aceite vencido**: Rueda de 1.ª: Los dientes se pican y se gastan. → Cojinete del primario (lado del embrague): Las limaduras de los dientes viajan con el aceite y ponen áspero el cojinete. → Eje primario: La caja zumba y el eje cabecea.
- **Cambiar acelerado o de un pisotón**: Rueda de 4.ª: Se redondean los dientes laterales. → Rueda de 3.ª: La rueda de 3.ª ya no queda bien trabada. → Eje secundario: La moto se sale de cambio con la carga.
- **Retén del secundario duro**: Retén del eje secundario: Gotea aceite junto al piñón. → Piñón de salida: El aceite sale por el eje, unta la cadena y baja el nivel del motor. → Cojinete del primario (lado del embrague): Con poco aceite, este cojinete se pone áspero.

## Cuándo
- Aceite del motor (también lubrica la caja): A los 1.000 km y luego cada 2.000 km. · Manual del propietario Yamaha Crypton FI (T115FL-5, códigos BF2), copia entregada por el usuario, cuadro de mantenimiento (cap. 7; columnas 1.000 km o 1 mes, 3.000 o 4, 5.000 o 7, 7.000 o 10, 9.000 o 13; después se repite el ciclo cada 2.000 km), fila 20 'Aceite de motor: cambiar. En los primeros 1000 km y cada 2000 km'; consultado el 14-nov-2026 Seguro

## Fuentes y certezas
- Seguro: Números, nombres, cantidades, dientes de piñones y ruedas (12, 16, 17, 22, 23, 23, 34; piñón de salida 14) y códigos: catálogo de partes Yamaha Crypton FI 115 (BF24), fig. 13.
- Seguro: Orden de desarme, pernos de la placa 7 N·m con traba roscas, tornillo del soporte 10 N·m, retén con grasa de litio, seguros nuevos: manual de taller Crypton FI 115, «Transmisión» (p. 4-67 a 4-71), p. 4-67 y 4-68.
- Seguro: Revisión de engranajes, cojinetes y seguros; descentramiento de los ejes 0,08 mm; neutro y engranajes libres antes de cerrar el cárter: manual de taller Crypton FI 115, «Transmisión» (p. 4-67 a 4-71), p. 4-70 y 4-71.
- Seguro: Aceite a los 1.000 km y cada 2.000: manual del propietario Crypton FI (T115FL-5), cuadro, fila 20.
- Aprox.: Dibujo: caja vista de lado con los ejes en horizontal; tamaños de los engranajes proporcionales a sus dientes, sin escala.
- Aprox.: Qué engranajes se deslizan (piñón de 3.ª y rueda de 4.ª) y cómo se traban: esquema de una caja Yamaha de 4 marchas; confirmar en el despiece de la fig. 14.
- Aprox.: Dientes de la rueda de 2.ª (hecha en el eje secundario): no los trae el catálogo; la relación de 2.ª no se muestra.
- Aprox.: Quitar pedal de cambios y tapa del piñón: práctica de taller.
- Aprox.: Fallas, síntomas y «¿se repara o se cambia?»: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-propietario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 97 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 33 (impresa 5-2, 4 piezas), 42 (impresa 7-5, 4 piezas), 69 (impresa 7-32, 3 piezas), 70 (impresa 7-33, 5 piezas), 71 (impresa 7-34, 4 piezas), 82 (impresa 8-3, 3 piezas)
- `manual-taller-crypton-fi-115.pdf` (manual de servicio; 199 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 50 (impresa 4-67, 8 piezas), 51 (impresa 4-68, 6 piezas), 101 (impresa 6-22, 6 piezas), 144 (impresa 6-65, 7 piezas), 145 (impresa 6-66, 5 piezas), 148 (impresa 6-69, 6 piezas)
- `manual-usuario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 101 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 31 (impresa 4-3, 5 piezas), 41 (impresa 6-3, 5 piezas), 68 (impresa 6-30, 3 piezas), 69 (impresa 6-31, 3 piezas), 70 (impresa 6-32, 5 piezas), 73 (impresa 7-1, 3 piezas)
  claves buscadas: arandela, cojinete, collar, marchas, pernos, piñón, placa, primario, retén, rueda, secundario, seguro, soporte, tornillo, transmisión · para más: `buscar_manual.py crypton-bf24 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Confirmar qué engranajes mueven las horquillas L y R (fig. 14) al hacer esa lámina.
- Dientes de la rueda de 2.ª y relación de 2.ª: no están en el catálogo ni en las páginas disponibles.
- Sin 3D: los engranajes se entienden en el dibujo.
