<!-- json 454a438b5520 -->
# Revisión rápida · bws-cvt

Variador, correa y clutch · BWS 125 · catálogo bws-ba54 fig. 10 · página `motor/bws-cvt.html` · hermana `nmax-fig12` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 1 avisos.
  - aviso: armado transparente: 20·20 y 19·19 muy juntos (0.5 px de radio); solo se ven al tocar la pieza
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 5.0 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.93

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Cojinete interior del eje de entrada ×1 · 2 Eje de entrada de la transmisión ×1 · 3 Cojinete del eje de entrada ×1 · 4 Retén del eje de entrada ×1 · 5 Polea móvil del variador ×1 · 6 Sellos de la polea móvil del variador ×2 · 7 Rodillos del variador (juego) ×6 · 8 Leva del variador ×1 · 9 Correderas de la leva ×3 · 10 Buje del variador ×1 · 11 Arandela de la tuerca del variador ×1 · 12 Arandela del buje ×1 · 13 Correa en V ×1 · 14 Polea fija del variador (con aletas) ×1 · 15 Tuerca del variador ×1 · 16 Polea fija trasera ×1 · 17 Polea móvil trasera ×1 · 18 Sellos de la polea móvil trasera ×2 · 19 Anillos O de la polea trasera ×2 · 20 Pasadores guía ×3 · 21 Resorte de la polea trasera ×1 · 22 Asiento del resorte ×1 · 23 Portador del clutch con zapatas ×1 · 24 Resortes de las zapatas ×3 · 25 Tuerca del portador del clutch ×1 · 26 Campana del clutch ×1 · 27 Tuerca de la campana ×1

## Grupos (nombre (id); tornillería aparte)
- **Variador** [variador]: Polea fija del variador (con aletas) (14), Polea móvil del variador (5), Sellos de la polea móvil del variador (6), Rodillos del variador (juego) (7), Leva del variador (8), Correderas de la leva (9), Buje del variador (10), Arandela del buje (12) · Tuerca y arandela del variador (15, 11)
- **Correa** [correa]: Correa en V (13)
- **Campana** [campana]: Campana del clutch (26) · Tuerca de la campana (27)
- **Clutch y polea trasera** [clutch]: Portador del clutch con zapatas (23), Resortes de las zapatas (24), Polea fija trasera (16), Polea móvil trasera (17), Sellos de la polea móvil trasera (18), Anillos O de la polea trasera (19), Pasadores guía (20), Resorte de la polea trasera (21), Asiento del resorte (22) · Tuerca del portazapatas (25)
- **Eje de entrada** [eje]: Cojinete interior del eje de entrada (1), Eje de entrada de la transmisión (2), Cojinete del eje de entrada (3), Retén del eje de entrada (4)

## Desarme
1. Tapa de la CVT. Con la moto en el gato central y el motor frío, suelta los tornillos de la tapa del lado izquierdo y retírala (es otra figura).
2. (heredado)
3. Polea de aletas. Sale la mitad de afuera del variador, la que tiene aletas para ventilar la caja, y detrás de ella su arandela (12). La correa queda floja adelante.
4. (heredado)
5. (heredado)
6. (heredado)
7. Polea móvil del variador. Sale del cigüeñal con todo lo de adentro: buje, rodillos, leva y correderas. Sostenla cerrada para que los rodillos no se caigan.
8. (heredado)
9. Leva y correderas. Sale la leva, la pared de atrás contra la que se apoyan los rodillos. Las tres correderas plásticas la centran dentro de la polea y se gastan.
10. (heredado)
11. Sellos de la polea móvil del variador. Salen los dos, uno a cada lado del centro. Van nuevos si están resecos o rotos.
12. Portador del clutch. Con el compresor de resorte aprieta el resorte de la polea trasera y, con la llave especial, suelta la tuerca grande. Sale el portador con las zapatas puestas. No sueltes la tuerca sin compresor: el resorte salta.
13. Resortes del clutch. Revisa las zapatas y suelta los tres resortes. Mide el forro: si está delgado, vidriado o disparejo, cambia el portador completo.
14. (heredado)
15. Las dos mitades de la polea trasera. Saca los tres pasadores guía: la polea móvil sale con sus sellos y sus anillos O. Al armar: caras limpias y sin grasa; grasa solo por dentro; sellos y anillos O nuevos; tuercas al torque del manual de servicio.
16. Eje de entrada de la transmisión. Va detrás de la polea trasera y entra a la caja de engranajes: solo sale al abrir la caja (fig. 11), con su cojinete, retén y el otro cojinete. Al armar: retén nuevo.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Cojinete interior del eje de entrada** · cambia · taller · COJINETE · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Un cojinete de bolas en la punta del eje de entrada (2), dentro de la caja de engranajes.
  - sirve: Sostiene la punta del eje para que gire sin juego.
  - porque: Un cojinete ruidoso o con juego va nuevo; no se repara.
  - cuando: Revísalo cuando abras la caja de engranajes.
  - fallas: desgaste: Las bolas y las pistas se pican con los años o con aceite viejo.; humedad: Si entra agua a la caja, se oxida.
  - sintomas: Zumbido atrás que sube con la velocidad.; Juego en la polea trasera al moverla con la mano.
  - arrastra: Cojinete dañado → el eje (2) baila y daña el retén (4).
  - conecta: 2 · efectos: 0
- **2 · Eje de entrada de la transmisión** · cambia · taller · ENGRANAJE TRACC.PRIMARIA · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: El eje con piñón que atraviesa la polea fija trasera (16) y la campana (26) y entra a la caja de engranajes.
  - sirve: Recibe el giro de la campana y lo lleva a los engranajes de la rueda.
  - porque: Si tiene dientes picados o estrías redondeadas va nuevo, junto con el piñón que engrana.
  - cuando: Revísalo cuando abras la caja de engranajes.
  - fallas: desgaste: Los dientes o las estrías se gastan.; maluso: Con la tuerca (27) floja se dañan las estrías.
  - sintomas: Ruido de engranajes que cambia al acelerar y soltar.; La rueda no se mueve aunque la campana gire.
  - arrastra: — falta
  - conecta: 1, 3, 4, 26 · efectos: 0
- **3 · Cojinete del eje de entrada** · cambia · taller · COJINETE · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: El cojinete grande que sostiene el eje de entrada (2) en la pared de la caja.
  - sirve: Aguanta la fuerza del eje y de la polea trasera.
  - porque: No se repara: va nuevo y con retén (4) nuevo.
  - cuando: Revísalo cuando abras la caja o si la polea trasera tiene juego.
  - fallas: desgaste: Se pica y empieza a zumbar.; humedad: El agua le lava la grasa y lo oxida.
  - sintomas: Zumbido en la rueda trasera.; Polea trasera con juego.
  - arrastra: — falta
  - conecta: 2, 4 · efectos: 0
- **4 · Retén del eje de entrada** · cambia · taller · SELLO ACEITE · 1 pieza · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Un retén de caucho entre la caja de engranajes y el lado de la correa.
  - sirve: Deja el aceite en la caja y no lo deja pasar a la correa (13) ni a las zapatas.
  - porque: Un retén que gotea va nuevo, siempre.
  - cuando: Revísalo en cada cambio de correa: busca aceite alrededor.
  - fallas: desgaste: El labio se reseca y se endurece.; maluso: Si se instala torcido o sin lubricar, fuga desde el primer día.
  - sintomas: Aceite o goteo detrás del clutch.; La correa o la campana aparecen aceitadas y el clutch patina.
  - arrastra: Aceite en la caja de la correa → la correa patina y las zapatas se contaminan.
  - conecta: 2, 3, 13 · efectos: 0
- **5 · Polea móvil del variador** · cambia · taller · ROLDANA PRIMARIA MOVIL · 1 pieza · aprox.: que, sintomas, fallas, porque, cuando
  - que: La mitad de adentro del variador, en la punta del cigüeñal: un cono de aluminio que se corre sobre el buje (10). Por detrás tiene seis canales inclinados, uno por cada rodillo, por donde suben.
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Revísala cada vez que abras la CVT para la correa (cambio cada 18.000 km). Como práctica de taller, límpiale el polvo de correa al revisar el filtro de la caja, seguido, y más si andas con polvo.
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 7, 8, 10, 14, 13 · efectos: 0
- **6 · Sellos de la polea móvil del variador** · cambia · taller · SELLO ACEITE · 2 piezas · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Dos sellos de caucho, uno a cada lado del centro de la polea móvil (5).
  - sirve: Encierran la grasa del buje (10) para que no llegue a la correa.
  - porque: Van nuevos si están duros, cortados o dejan grasa.
  - cuando: Revísalos en cada cambio de correa.
  - fallas: desgaste: El caucho se reseca con el calor.; maluso: Si se aplastan al armar, dejan salir la grasa.
  - sintomas: Grasa salpicada dentro de la tapa.; La correa patina sin razón aparente.
  - arrastra: Grasa en la correa → patina y se recalienta.
  - conecta: 5, 10 · efectos: 0
- **7 · Rodillos del variador (juego)** · cambia · taller · CONTRAPESO · 6 piezas · aprox.: que, sintomas, fallas, porque, cuando
  - que: Seis cilindros pesados con funda de plástico duro. Van en los canales inclinados de la polea móvil (5), apoyados por detrás en la leva (8).
  - sirve: Son el «cerebro» del cambio: con las revoluciones salen por fuerza centrífuga, suben por los canales y, como la leva no se mueve, empujan la polea móvil hacia la fija. Su peso decide a cuántas vueltas sube la correa.
  - porque: (heredado)
  - cuando: Revísalos con la correa (cada 18.000 km). Cámbialos si alguno está plano, ovalado o más delgado que los otros. Revisa a la vez la leva (8) y las correderas (9).
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 5, 8, 9 · efectos: 0
- **8 · Leva del variador** · cambia · taller · LEVA · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: La leva de tres brazos, fija al cigüeñal detrás de los rodillos (7). Es la pared de atrás del variador; los canales donde corren los rodillos están en la polea móvil (5).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); desgaste: Sus correderas (9) se gastan y la leva golpetea dentro de la polea.
  - sintomas: (heredado); Traqueteo en ralentí.
  - arrastra: (heredado)
  - conecta: 7, 9, 5 · efectos: 0
- **9 · Correderas de la leva** · cambia · taller · CORREDERA · 3 piezas · aprox.: sintomas, fallas, porque, cuando
  - que: Tres correderas de plástico en las puntas de los brazos de la leva (8).
  - sirve: Centran la leva (8) dentro de la polea móvil y dejan que la polea se corra suave, sin metal contra metal.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: Correderas gastadas → la leva (8) golpetea dentro de la polea.
  - conecta: 8, 5 · efectos: 0
- **10 · Buje del variador** · cambia · taller · ESPACIADOR · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 5, 14 · efectos: 0
- **11 · Arandela de la tuerca del variador** · cambia · taller · ARANDELA PLANA · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Revísala al desarmar.
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 15, 14 · efectos: 0
- **12 · Arandela del buje** · reutiliza · taller · ARANDELA PLANA · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: Una arandela plana entre el buje (10) y la polea de aletas (14).
  - sirve: Hace de tope entre el buje y la polea de aletas: deja la polea a su distancia cuando aprietas la tuerca.
  - porque: Reutilízala si está plana.
  - cuando: (heredado)
  - fallas: desgaste: Se marca poco.
  - sintomas: (heredado)
  - arrastra: Arandela torcida → la polea de aletas queda torcida y la correa vibra.
  - conecta: 10, 14 · efectos: 0
- **13 · Correa en V** · cambia · taller · CORREA EN V · 1 pieza · aprox.: sintomas, fallas, porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: Pon una original o de la misma medida. Al cambiarla, revisa rodillos (7), correderas (9), zapatas (23) y campana (26).
  - cuando: Cámbiala cada 18.000 km. Si la moto anda mucho en loma y trancón, mírala antes. El filtro de la caja se limpia cada 6.000 km, y más si andas con polvo.
  - fallas: (heredado); (heredado); (heredado); (heredado)
  - sintomas: (heredado); Pierde velocidad final.; (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 5, 14, 16, 17, 7 · efectos: 0
- **14 · Polea fija del variador (con aletas)** · cambia · taller · PISCO FIXADOR DE POREA · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); (heredado)
  - sintomas: Vibra en ralentí.; (heredado); Hay aletas partidas.
  - arrastra: (heredado); (heredado)
  - conecta: 5, 13, 11, 15 · efectos: 0
- **15 · Tuerca del variador** · cambia · taller · TUERCA · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 11, 14 · efectos: 0
- **16 · Polea fija trasera** · cambia · taller · ROLDANA SECUNDARIA FIJA COMPL. · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: La mitad de adentro de la polea trasera, con un eje hueco largo que va sobre el eje de entrada (2); trae sus cojinetes.
  - sirve: Es la pared fija de la polea trasera. Sobre su eje van el resorte (21) y el portazapatas (23); por dentro pasa el eje de entrada (2), que lleva la campana (26). En ese eje van fijos los tres pasadores guía (20): son la mitad fija de la leva de torque.
  - porque: Si la cara tiene escalón o los cojinetes suenan o tienen juego, va nueva (el catálogo la vende completa).
  - cuando: Revísala con la correa.
  - fallas: (heredado); desgaste: El cojinete de agujas se seca y hace ruido.
  - sintomas: (heredado); Ves surcos en el cono.
  - arrastra: (heredado); Cojinete seco → zumbido atrás.
  - conecta: 17, 20, 2 · efectos: 0
- **17 · Polea móvil trasera** · repara · taller · ROLDANA SECUNDARIA CORREDIZA · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Cambia los sellos (18) y los anillos O (19), y los pasadores guía (20) si tienen planos; la polea, solo si el cono tiene escalón.
  - cuando: (heredado)
  - fallas: desgaste: Se gastan las ranuras del cuello y los pasadores guía: el cambio hacia abajo se traba.; (heredado)
  - sintomas: (heredado); (heredado); (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 16, 18, 20, 21, 13 · efectos: 0
- **18 · Sellos de la polea móvil trasera** · cambia · taller · SELLO ACEITE · 2 piezas · aprox.: sintomas, fallas, porque, cuando
  - que: Dos sellos de aceite en el cuello de la polea móvil trasera (17).
  - sirve: Guardan la grasa adentro, uno en cada punta del cuello, y la mantienen lejos de la correa.
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 17 · efectos: 0
- **19 · Anillos O de la polea trasera** · cambia · taller · ANILLO O · 2 piezas · aprox.: que, sirve, sintomas, fallas, porque, cuando
  - que: Dos anillos de caucho en el cuello de la polea móvil trasera (17).
  - sirve: Retienen la grasa de los pasadores guía (20) dentro del cuello.
  - porque: Son baratos: van nuevos en cada desarme.
  - cuando: Cámbialos cada vez que abras la polea trasera.
  - fallas: desgaste: Se endurecen con el calor.; maluso: Se cortan si se montan en seco o torcidos.
  - sintomas: Grasa en las caras de la polea trasera.; La correa se unta y patina.
  - arrastra: Anillo O roto → la grasa llega a la correa y a las zapatas.
  - conecta: 17, 18, 20 · efectos: 0
- **20 · Pasadores guía** · cambia · taller · PASADOR DE GUIA · 3 piezas · aprox.: sintomas, fallas, porque, cuando
  - que: Tres pasadores cortos que van en el cuello de la polea trasera y asoman por las ranuras de la polea móvil (17).
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: Pierde fuerza en subidas.
  - arrastra: (heredado)
  - conecta: 16, 17 · efectos: 0
- **21 · Resorte de la polea trasera** · cambia · taller · RESORTE DE COMPRESION · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado); (heredado)
  - conecta: 17, 22, 23 · efectos: 0
- **22 · Asiento del resorte** · cambia · taller · ASIENTO DE RESORTE SECUNDARIO · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: Si está muy marcado, nuevo.
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: (heredado)
  - arrastra: (heredado)
  - conecta: 21, 23 · efectos: 0
- **23 · Portador del clutch con zapatas** · repara · taller · CLUTCH CARRIER ASSY · 1 conjunto (trae 24) · aprox.: sintomas, fallas, porque, cuando
  - que: Una placa de aluminio montada en la polea trasera con las tres zapatas de fricción pivotando en sus pasadores; trae los tres resortes (24) de las zapatas.
  - sirve: Cuando sube la velocidad, las zapatas se abren y agarran la campana (26); en ralentí vuelven y la rueda queda suelta.
  - porque: El catálogo lo vende completo («portador de embrague completo»): si el forro está delgado o vidriado, va el conjunto; los resortes se venden aparte.
  - cuando: Revísalo con la correa.
  - fallas: desgaste: El forro de las zapatas se adelgaza o se vidria.; maluso: Si le llega grasa o aceite, el clutch patina.
  - sintomas: La moto vibra al arrancar.; Acelera y no avanza con fuerza.; La rueda quiere avanzar en ralentí.
  - arrastra: Pasadores de las zapatas gastados → las zapatas quedan flojas y el clutch vibra.
  - conecta: 24, 26, 25 · efectos: 0
- **24 · Resortes de las zapatas** · cambia · taller · RESORTE CONTRAPESO EMBRAGUE 1 · 3 piezas · aprox.: sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Cámbialos con las zapatas.
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 23 · efectos: 0
- **25 · Tuerca del portador del clutch** · cambia · taller · TUERCA · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: Golpeteo atrás.; El clutch tiene juego.
  - arrastra: (heredado)
  - conecta: 23, 21, 16 · efectos: 0
- **26 · Campana del clutch** · cambia · taller · CAJA DE EMBRAGUE COMPLETO · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado); (heredado); golpe: Una caída la puede ovalar.
  - sintomas: Vibra al arrancar.; (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 23, 27 · efectos: 0
- **27 · Tuerca de la campana** · cambia · taller · TUERCA · 1 pieza · aprox.: sintomas, fallas, porque, cuando
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: (heredado)
  - fallas: (heredado)
  - sintomas: Golpeteo atrás.
  - arrastra: (heredado)
  - conecta: 26 · efectos: 0
- **tapa · Tapa de la CVT** · repara · taller · Otra figura (cárter izquierdo) · aprox.: sintomas, fallas, porque
  - que: (heredado)
  - sirve: (heredado)
  - porque: (heredado)
  - cuando: Limpia el filtro de la caja cada 6.000 km (manual de la YW125, otro mercado), y más seguido si andas con polvo.
  - fallas: (heredado)
  - sintomas: (heredado); (heredado)
  - arrastra: (heredado)
  - conecta: 13 · efectos: 0
- fichas con los textos principales heredados: 10, 14, 15, 21, 25, 26, 27

## Cómo funciona
1. 1 · Ralentí. El motor gira despacio (1.700 a 1.900 rpm según el manual de la YW125). Adelante la correa va abajo, cerca del centro; atrás va arriba. Los resortes tienen las zapatas recogidas: la campana y la rueda están quietas.
2. (heredado)
3. (heredado)
4. (heredado)
5. (heredado)
6. (heredado)
7. (heredado)

## Si falla
- **Rodillos planos**: Rodillos del variador (juego): Los rodillos se aplanan y dejan de rodar. → Polea móvil del variador: Se arrastran y marcan los canales de la polea móvil. → Leva del variador: La leva de atrás también se marca. → Correa en V: El cambio va a saltos y la correa patina en el camino.

## Cuándo
- Cambiar la correa en V: Cada 18.000 km. · Manual del propietario Yamaha YW125 (1CE-F8199-S0, otro mercado), cuadro de mantenimiento (pp. 6-3 a 6-5). Aproximado
- Revisar rodillos, correderas, sellos y zapatas: Con cada cambio de correa. Cámbialos si hay rodillos planos, correderas gastadas o forro vidriado. · Práctica de taller. Aproximado
- Limpiar el filtro de la caja de la correa: Cada 6.000 km; más seguido si andas con polvo. · Manual del propietario Yamaha YW125 (1CE-F8199-S0, otro mercado), cuadro de mantenimiento (p. 6-4). Aproximado

## Fuentes y certezas
- Seguro: Números, nombres y cantidades: catálogo de partes BWS 125 (BA54, Colombia), fig. 10 «Embrague».
- Seguro: Transmisión automática por correa en V con clutch centrífugo seco (disposición de la fig. 10).
- Aprox.: Dibujo propio de TallerYa, adaptado de la CVT de otro scooter: proporciones aproximadas.
- Aprox.: Orden de desarme: procedimiento general de una CVT de scooter; no hay manual de servicio de la BWS (torques: «manual de servicio»).
- Aprox.: Rpm de enganche de la animación: orden de magnitud típico, no es dato del fabricante. Ralentí: manual del propietario YW125, p. 6-14 (otro mercado).
- Aprox.: Intervalos del manual de la YW125, de otro mercado.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `yw125-1ce-otro-mercado-manual-propietario.pdf` (manual de propietario, sin torques de chasis ni motor; 80 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 6 (impresa 1-1, 3 piezas), 9 (impresa 1-2, 2 piezas), 39 (impresa 6-4, 4 piezas), 70 (impresa 8-1, 2 piezas), 73 (impresa 9-1, 1 piezas), 74 (impresa 6-11, 3 piezas)
  claves buscadas: anillos, arandela, asiento, campana, clutch, cojinete, correa, correderas, entrada, pasadores, polea, portador, resorte, resortes, retén, rodillos, sellos, tuerca, variador · para más: `buscar_manual.py bws-ba54 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Torques de las tuercas del variador, portador y campana (sin manual de servicio de la BWS).
- Medidas de desgaste de correa, rodillos y zapatas.
