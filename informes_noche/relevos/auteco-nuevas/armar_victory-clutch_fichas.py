# Fichas de victory-clutch (se ejecuta dentro de armar_victory-clutch.py, con d, CAT, MAN y ficha ya definidos)
TALLER = "Cómo trabaja y cómo falla: práctica de taller en clutch centrífugos multidisco de este tipo; aprox."
def F(r, nombre, que, corto, sirve, sintomas, fallas, decision, porque, dif, cuando, arrastra, conecta, cd=None):
    f = d["fichas"][r]
    f.update(nombre=nombre, que=que, corto=corto, sirve=sirve, sintomas=sintomas, fallas=fallas, decision=decision, porque=porque,
             dif=dif, cuando=cuando, arrastra=arrastra, conecta=conecta)
    f["certeza"] = [c for c in f.get("certeza", []) if c[0] == "ok" and c[1].startswith("Nombre")][:1] + [["ap", TALLER]]
    f["certezaDe"] = cd or {"sirve": "ap", "porque": "ap", "cuando": "ap"}
    d.setdefault("nombres", {})[r] = nombre
    for k in ("efectos",): f.pop(k, None)

F("2", "Tapa del clutch",
  "La tapa de afuera del clutch, con cuatro orejas (el catálogo la llama «tapa porta resortes»): lleva el [[29|rodamiento]] en el centro y se sujeta con cuatro [[28|tornillos]] y su [[3|empaque]].",
  "Es la tapa de afuera del clutch. Cuando pisas el pedal de cambios, el empujador de la tapa derecha del motor la presiona y el clutch se suelta un instante.",
  "Recibe el empuje del empujador de la tapa derecha del motor («Cubierta clutch» en el catálogo) por el [[29|rodamiento]] y separa los discos al cambiar.",
  ["Los cambios entran duro o con golpe aunque el ajuste esté bien.", "Ruido o roce en la tapa derecha con el motor en mínimo."],
  [["desgaste", "La cara donde apoya el empujador se marca con los años."], ["armado", "Tornillos apretados disparejos: la tapa queda torcida y suelta el clutch a medias."]],
  "reutiliza", "Si no tiene grietas ni la cara del rodamiento marcada, vuelve a su lugar con empaque nuevo.", "taller",
  "Revísala cada vez que abras la tapa derecha.", ["Tapa torcida → los [[6|discos]] no se separan parejo y la caja sufre en cada cambio."], ["29", "28"])
F("29", "Rodamiento de la tapa del clutch",
  "El rodamiento de bolas 6000 que va en el centro de la [[2|tapa del clutch]].",
  "Es el rodamiento del centro de la tapa del clutch. Deja que el clutch gire mientras el empujador, que no gira, lo presiona al cambiar.",
  "Deja que la [[2|tapa]] gire con el clutch mientras el empujador de la tapa derecha la presiona sin girar.",
  ["Zumbido o chillido en el lado derecho del motor que cambia al pisar el pedal.", "Cambios duros."],
  [["desgaste", "Pierde la grasa o se le mete mugre del aceite viejo y se pone duro."]],
  "cambia", "Duro, con juego o ruidoso al girarlo con el dedo, va nuevo: es un 6000 normal.", "taller",
  "Gíralo con el dedo cada vez que saques la tapa del clutch.", ["Rodamiento duro → la [[2|tapa]] se calienta y los cambios entran con golpe."], ["2"],
  {"que": "ok", "sirve": "ap", "porque": "ap", "cuando": "ap"})
F("3", "Empaque de la tapa del clutch",
  "El empaque delgado que va entre la [[2|tapa del clutch]] y la [[1|corona]].",
  "Es el empaque delgado debajo de la tapa del clutch. Sella esa unión para que el aceite trabaje por donde debe.",
  "Sella la unión de la [[2|tapa]] con la [[1|corona]].",
  ["Después de armar, la tapa queda floja o no asienta pareja."],
  [["armado", "Se rompe o se aplasta al desarmar: no se reutiliza."]],
  "cambia", "Es barato y se daña al soltarlo: siempre nuevo.", "taller", "Cámbialo cada vez que saques la tapa del clutch.", [], ["2", "1"])
F("28", "Tornillos de la tapa del clutch",
  "Los cuatro tornillos M5 × 10 que sujetan la [[2|tapa del clutch]].",
  "Son los cuatro tornillos pequeños que sujetan la tapa del clutch. Se aflojan y aprietan en cruz.",
  "Sujetan la [[2|tapa]] y aprietan su [[3|empaque]] parejo.",
  ["Tapa floja o ruido metálico en el clutch."],
  [["armado", "Apretados de más se barre la rosca; disparejos, la tapa se tuerce."]],
  "reutiliza", "Si la rosca y la cabeza están sanas, vuelven en cruz al torque del manual de servicio.", "taller",
  "Revísalos cada vez que saques la tapa del clutch.", ["Tornillo flojo → la [[2|tapa]] se corre y suelta el clutch a medias."], ["2"],
  {"que": "ok", "sirve": "ap", "porque": "ap", "cuando": "ap"})
F("22", "Tuerca del cigüeñal",
  "La tuerca que sujeta el clutch completo en la punta derecha del cigüeñal.",
  "Es la tuerca que aprieta todo el clutch en la punta del cigüeñal. Se afloja con el clutch trabado y se aprieta al torque del manual de servicio.",
  "Impide que el clutch se salga o baile en las estrías del cigüeñal.",
  ["Golpeteo en el lado derecho del motor si quedó floja."],
  [["armado", "Sin torque o sin sus arandelas, se suelta y el clutch golpea las estrías."]],
  "reutiliza", "Si la rosca está sana, vuelve con sus arandelas al torque del manual de servicio.", "taller",
  "Revísala cada vez que saques el clutch.", ["Floja, deja bailar el clutch y daña las estrías del cigüeñal."], ["23", "24", "1"])
F("23", "Arandela de la tuerca",
  "La arandela que va debajo de la [[22|tuerca del cigüeñal]].",
  "Es la arandela que va justo debajo de la tuerca del cigüeñal y reparte su apriete.",
  "Reparte el apriete de la [[22|tuerca]].",
  ["La tuerca del cigüeñal se afloja sola."],
  [["armado", "Si se pierde o se pone al revés, la tuerca no asienta parejo."]],
  "reutiliza", "Si está plana y sin grietas, vuelve a su lugar; deformada, va nueva.", "taller",
  "Revísala cada vez que saques el clutch.", [], ["22", "24"])
F("24", "Arandela de asiento del clutch",
  "La otra arandela de la [[22|tuerca del cigüeñal]], entre la [[23|arandela de la tuerca]] y el clutch.",
  "Es la segunda arandela de la tuerca del cigüeñal: hace de asiento entre la tuerca y el clutch.",
  "Hace de asiento para que la [[22|tuerca]] apriete el clutch sin morderlo.",
  ["La tuerca del cigüeñal se afloja sola o el clutch queda con juego."],
  [["armado", "Si se olvida, la tuerca aprieta mal y el clutch queda con juego."]],
  "reutiliza", "Si está plana y sin marcas, vuelve en su mismo orden.", "taller",
  "Revísala cada vez que saques el clutch.", [], ["22", "23"])
F("1", "Corona del clutch",
  "La carcasa redonda de afuera del clutch completo (el catálogo la llama «corona clutch»): en sus ventanas entran las orejas de los [[6|discos de fricción]].",
  "Es la carcasa de afuera del clutch. Lleva adentro los discos y el centrífugo, y gira con ellos cuando el clutch pega.",
  "Encierra el paquete de discos y el centrífugo, y gira con los [[6|discos de fricción]].",
  ["El clutch patina o arranca a saltos.", "Ruido de golpeteo en el clutch al acelerar y soltar."],
  [["desgaste", "Las orejas de los discos marcan escalones en las ventanas y los discos se traban."]],
  "reutiliza", "Si las ventanas están lisas, vuelve; con escalones hondos, va nueva o el clutch completo.", "taller",
  "Revisa las ventanas cada vez que cambies discos.", ["Ventanas con escalones → los [[6|discos]] no se separan y el clutch arrastra."], ["6", "10", "27"])
F("27", "Tornillos de los resortes",
  "Los cuatro tornillos M5 × 12 que, con sus [[25|arandelas]], sujetan los [[13|resortes del clutch]] en la [[1|corona]] (aprox., por el plano).",
  "Son los cuatro tornillos que comprimen los resortes del clutch. Se aflojan en cruz, poco a poco, para que la pieza no se tuerza.",
  "Mantienen comprimidos los [[13|resortes del clutch]] y unen el [[10|porta resorte]] a la [[1|corona]].",
  ["Clutch que patina después de un armado.", "Ruido metálico dentro del clutch."],
  [["armado", "Apretados disparejos o de más, se barre la rosca o los resortes trabajan torcidos."]],
  "reutiliza", "Si la rosca está sana, vuelven en cruz al torque del manual de servicio.", "taller",
  "Revísalos cada vez que desarmes el clutch.", ["Tornillo flojo → uno de los [[13|resortes]] aprieta menos y el clutch patina de un lado."], ["25", "13", "1"])
F("25", "Arandelas de los tornillos de los resortes",
  "Las cuatro arandelas M5 que van debajo de los [[27|tornillos de los resortes]].",
  "Son las arandelas pequeñas de los tornillos de los resortes. Reparten el apriete para que el tornillo no se hunda.",
  "Reparten el apriete de los [[27|tornillos]] sobre los [[13|resortes]].",
  ["Tornillo que se afloja o se hunde."],
  [["armado", "Si se pierde una, ese tornillo no aprieta igual que los otros."]],
  "reutiliza", "Si están planas, vuelven; deformadas, van nuevas.", "taller", "Revísalas cada vez que desarmes el clutch.", [], ["27"])
F("13", "Resortes del clutch",
  "Los cuatro resortes que comprimen los [[27|tornillos]] contra la [[1|corona]] (el catálogo: «resorte clutch»).",
  "Son los resortes que mantienen apretados los discos con la moto andando. Si se cansan, el clutch patina.",
  "Mantienen apretado el paquete de discos para que el clutch no patine con la moto andando.",
  ["El motor sube de vueltas y la moto no avanza igual, sobre todo en subida."],
  [["fatiga", "Con el calor y los años pierden largo y fuerza."]],
  "cambia", "Si están más cortos que el largo del manual de servicio, va el juego de cuatro: nunca uno solo.", "taller",
  "Mídelos cada vez que cambies discos.", ["Resortes cansados → los [[6|discos]] patinan, se calientan y se vitrifican."], ["27", "6"])
F("11", "Resortes del centrífugo",
  "Los cuatro resortes del centrífugo (el catálogo: «resorte auto clutch»), entre la [[1|corona]] y el [[10|porta resorte]] (aprox., por el plano).",
  "Son los resortes que mantienen el clutch suelto en ralentí. Cuando subes de vueltas, la fuerza centrífuga les gana y el clutch pega.",
  "Separan los discos en ralentí: hasta que las rpm suben, ganan a la fuerza centrífuga y la moto no avanza.",
  ["En primera y en mínimo, la moto se arrastra o se apaga al frenar.", "El clutch pega de golpe a pocas vueltas."],
  [["fatiga", "Se cansan o se parten con el uso y el calor."]],
  "cambia", "Cansados o partidos, va el juego de cuatro.", "taller",
  "Revísalos si la moto se arrastra en ralentí con el mínimo bien ajustado.", ["Resortes cansados → el clutch arrastra en mínimo y los [[6|discos]] se gastan parados."], ["10", "1"])
F("10", "Porta resorte del clutch",
  "El plato del centrífugo (el catálogo: «porta resorte clutch»): va dentro de la [[1|corona]] y es el que aprieta los discos cuando subes de vueltas (aprox., por el plano).",
  "Es el plato del centrífugo. Con las vueltas, la fuerza centrífuga lo empuja contra los discos y así arranca la moto sin palanca de clutch.",
  "Con las rpm, la fuerza centrífuga lo empuja contra el paquete de [[6|discos]] y el clutch pega; en ralentí, los [[11|resortes del centrífugo]] lo devuelven.",
  ["La moto arranca a saltos o patina al salir.", "Se arrastra en ralentí."],
  [["desgaste", "Las ranuras y las caras de apoyo se marcan y el plato se traba."]],
  "reutiliza", "Si las caras y las ranuras están lisas, vuelve; marcado o trabado, va nuevo o el clutch completo.", "taller",
  "Revísalo cada vez que desarmes el clutch.", ["Plato trabado → el clutch no suelta en mínimo o no pega parejo."], ["11", "1", "6"])
F("16", "Arandela de la corona",
  "La arandela que va entre la [[1|corona]] y el [[10|porta resorte]] (posición del plano).",
  "Es una arandela del interior del clutch, entre la corona y el porta resorte. Hace de apoyo para que no se rocen.",
  "Hace de apoyo entre la [[1|corona]] y el [[10|porta resorte]].",
  ["Roce o ruido dentro del clutch."],
  [["desgaste", "Se adelgaza con el roce."]],
  "reutiliza", "Si no está marcada ni delgada, vuelve en su lugar.", "taller", "Revísala cada vez que desarmes el clutch.", [], ["1", "10"])
F("15", "Arandela del porta resorte",
  "La arandela que va entre el [[10|porta resorte]] y la [[4|corona interna]] (posición del plano).",
  "Es otra arandela del interior del clutch, entre el porta resorte y la corona interna.",
  "Hace de apoyo entre el [[10|porta resorte]] y la [[4|corona interna]].",
  ["Roce o ruido dentro del clutch."],
  [["desgaste", "Se adelgaza con el roce."]],
  "reutiliza", "Si no está marcada ni delgada, vuelve en su lugar.", "taller", "Revísala cada vez que desarmes el clutch.", [], ["10", "4"])
F("32", "Antivibrantes",
  "Las tres piezas pequeñas de caucho o plástico que van junto a la [[4|corona interna]] (el catálogo: «antivibrante»; aprox., por el plano).",
  "Son tres topes pequeños que van dentro del clutch, junto a la corona interna. Amortiguan el golpe entre piezas para que el clutch no suene.",
  "Amortiguan el golpe entre la [[4|corona interna]] y el [[10|porta resorte]] (aprox.).",
  ["Golpeteo o traqueteo en el clutch al acelerar y soltar."],
  [["desgaste", "Se endurecen o se parten con el calor del aceite."]],
  "cambia", "Duros, partidos o aplastados, van los tres nuevos.", "taller", "Revísalos cada vez que desarmes el clutch.",
  ["Antivibrantes partidos → golpeteo dentro del clutch en cada cambio de aceleración."], ["4", "10"])
F("4", "Corona interna del clutch",
  "El centro del clutch (el catálogo: «corona interna clutch»): por fuera engranan los [[7|discos metálicos]] y lleva el [[20|buje porta discos]].",
  "Es el centro del clutch. Los discos metálicos van en sus estrías y, cuando el clutch pega, pasa la fuerza hacia el piñón primario.",
  "Recibe la fuerza de los [[7|discos metálicos]] y la pasa al [[21|piñón primario]], que la lleva a la caja.",
  ["El clutch no suelta parejo y los cambios entran con golpe."],
  [["desgaste", "Los discos marcan escalones en sus estrías y se traban."]],
  "reutiliza", "Si las estrías están lisas, vuelve; con escalones, va nueva o el clutch completo.", "taller",
  "Revisa las estrías cada vez que cambies discos.", ["Estrías con escalones → los [[7|discos]] se traban y el clutch arrastra."], ["7", "20", "21"])
F("14", "Pines de la corona interna",
  "Los 32 pines pequeños que el plano dibuja junto a la [[4|corona interna]] (el catálogo: «pin arandela clutch»).",
  "Son pines muy pequeños del interior del clutch, junto a la corona interna. Se pierden fácil: cuéntalos al desarmar.",
  "Van entre la [[4|corona interna]] y el [[20|buje]]; su función exacta no la da el catálogo (aprox.).",
  ["Ruido dentro del clutch si falta alguno."],
  [["armado", "Se caen y se pierden al desarmar sobre un banco sucio."]],
  "reutiliza", "Si están completos y sin desgaste, vuelven; si falta uno, se reponen.", "taller",
  "Cuéntalos cada vez que desarmes el clutch.", [], ["4", "20"])
F("20", "Buje porta discos",
  "El buje que va en el centro de la [[4|corona interna]].",
  "Es el buje del centro de la corona interna. Deja que gire centrada sobre el cigüeñal.",
  "Centra la [[4|corona interna]] y la deja girar suelta mientras el clutch no pega (aprox.).",
  ["Ruido o vibración en el clutch en mínimo."],
  [["desgaste", "Se le hace juego con el aceite sucio."]],
  "cambia", "Con juego o rayado, va nuevo.", "taller", "Revísalo cada vez que desarmes el clutch.", ["Con juego, la [[4|corona interna]] cabecea y gasta los discos disparejo."], ["4"])
F("7", "Disco metálico de afuera",
  "Uno de los dos discos lisos de acero del paquete, el del lado de la [[4|corona interna]] (posición del plano); van entre los [[6|discos de fricción]].",
  "Es un disco liso de acero. Va entre los discos de fricción y gira con la corona interna.",
  "Hace de cara de apoyo para los [[6|discos de fricción]] y gira con la [[4|corona interna]].",
  ["El clutch arrastra o patina."],
  [["calor", "Se tuerce o se pone azul por recalentarse."]],
  "reutiliza", "Plano y sin color azul, vuelve; torcido o azul, va nuevo.", "taller", "Revísalo sobre un vidrio cada vez que cambies discos.",
  ["Disco torcido → el clutch no suelta del todo y los cambios golpean."], ["6", "4", "8"])
F("8", "Disco metálico de adentro",
  "El otro disco liso de acero del paquete, con otro código que el [[7|de afuera]]; va del lado de los [[6|discos de fricción]] (posición del plano).",
  "Es el segundo disco liso de acero, con otro código. Va en el paquete junto a los de fricción.",
  "Hace de cara de apoyo para los [[6|discos de fricción]] y gira con la [[4|corona interna]].",
  ["El clutch arrastra o patina."],
  [["calor", "Se tuerce o se pone azul por recalentarse."]],
  "reutiliza", "Plano y sin color azul, vuelve; torcido o azul, va nuevo.", "taller", "Revísalo sobre un vidrio cada vez que cambies discos.",
  ["Disco torcido → el clutch no suelta del todo y los cambios golpean."], ["6", "7"])
F("12", "Resortes separadores",
  "Los cuatro resortes pequeños del paquete de discos (el catálogo: «resorte separador clutch»).",
  "Son resortes pequeños dentro del paquete de discos. Los separan cuando el clutch suelta, para que no arrastre.",
  "Separan los discos cuando el clutch suelta, para que no se rocen (aprox.).",
  ["La moto se arrastra en ralentí o los cambios entran duro."],
  [["fatiga", "Se cansan o se pierden al desarmar."]],
  "cambia", "Cansados o perdidos, va el juego de cuatro.", "taller", "Revísalos cada vez que cambies discos.", [], ["7", "8"])
F("6", "Discos de fricción",
  "Los tres discos con forro y orejas por fuera; el catálogo los vende en juego («kit discos clutch x 3 sin separadores»). También vienen en el kit 9 con los discos metálicos.",
  "Son los discos con forro. Al apretarse contra los discos lisos pasan la fuerza del motor hacia la caja; son lo que más se gasta del clutch.",
  "Al apretarse contra los [[7|discos metálicos]] pasan la fuerza de la [[1|corona]] a la [[4|corona interna]].",
  ["El motor sube de vueltas y la moto no avanza igual (patina), sobre todo en subida.", "Olor a quemado después de mucho trancón."],
  [["desgaste", "El forro se gasta con el uso, más con muchas salidas en subida y con pasajero."], ["calor", "Aceite para carro (sin JASO MA) o viejo: se vitrifican y resbalan."]],
  "cambia", "Gastados, o brillantes y duros (vitrificados), va el juego completo de tres.", "taller",
  "Revísalos en taller cuando patine con el aceite y el ajuste bien.", ["Discos gastados → los [[13|resortes]] se calientan y se cansan."], ["1", "7"])
F("17", "Arandela de seguridad del paquete",
  "La arandela grande de seguridad que va al final del paquete de discos (el catálogo: «arandela seguridad»; posición del plano).",
  "Es una arandela grande del extremo de adentro del clutch completo. Ayuda a mantener el paquete de discos en su sitio.",
  "Junto con el [[26|seguro]], mantiene el paquete de discos dentro de la [[1|corona]] (aprox.).",
  ["Ruido o juego en el paquete de discos."],
  [["armado", "Se deforma si se saca a la fuerza."]],
  "cambia", "Deformada, va nueva.", "taller", "Revísala cada vez que desarmes el clutch.", [], ["26", "31"])
F("31", "Arandela grande del paquete",
  "La arandela grande y gruesa que va entre la [[17|arandela de seguridad]] y el [[26|seguro]] (posición del plano).",
  "Es la arandela grande del extremo de adentro del clutch completo, junto al seguro.",
  "Hace de apoyo para el [[26|seguro]] al final del paquete (aprox.).",
  ["Juego en el paquete de discos."],
  [["desgaste", "Se marca con el roce."]],
  "reutiliza", "Si no está marcada ni deformada, vuelve en su lugar.", "taller", "Revísala cada vez que desarmes el clutch.", [], ["26", "17"])
F("26", "Seguro del paquete",
  "El seguro (anillo elástico) de 45 que cierra el clutch completo por dentro (el catálogo: «pin seguridad 45»).",
  "Es el anillo elástico que cierra el clutch completo. Se saca con pinzas de seguros, en el banco.",
  "Mantiene adentro todo el paquete: arandelas, discos y [[4|corona interna]].",
  ["Ruido fuerte o clutch que se desarma por dentro (raro)."],
  [["armado", "Si no entra entero en su ranura, se sale con las vueltas."]],
  "reutiliza", "Si conserva su forma y su fuerza, vuelve; abierto o flojo, va nuevo.", "taller",
  "Revísalo cada vez que desarmes el clutch.", ["Seguro flojo → el paquete se corre y golpea dentro de la [[1|corona]]."], ["31", "17", "4"],
  {"que": "ok", "sirve": "ap", "porque": "ap", "cuando": "ap"})
F("21", "Piñón primario",
  "El piñón pequeño que va en el cigüeñal detrás del clutch, sobre su [[5|buje]].",
  "Es el piñón que saca la fuerza del clutch hacia la caja. Engrana con la corona grande.",
  "Recibe el giro de la [[4|corona interna]] y lo pasa a la [[19|corona]], camino a la caja.",
  ["Zumbido o chillido del lado derecho del motor que sube con las rpm.", "Golpeteo al acelerar y soltar."],
  [["desgaste", "Dientes picados por aceite sucio o falta de aceite."]],
  "cambia", "Con dientes picados o despuntados, va nuevo (y revisa la [[19|corona]]).", "taller",
  "Revísalo cada vez que saques el clutch.", ["Dientes picados → se gasta también la [[19|corona]]."], ["5", "19", "4"])
F("5", "Buje del piñón primario",
  "El buje que va dentro del [[21|piñón primario]], sobre el cigüeñal.",
  "Es el buje sobre el que gira el piñón primario. Con aceite sucio se le hace juego.",
  "Deja girar el [[21|piñón primario]] centrado sobre el cigüeñal (aprox.).",
  ["Zumbido en el lado derecho del motor."],
  [["desgaste", "Se le hace juego con aceite sucio o escaso."]],
  "cambia", "Con juego o rayado, va nuevo.", "taller", "Revísalo cada vez que saques el piñón primario.", ["Con juego, el [[21|piñón]] cabecea y suena."], ["21"])
F("19", "Corona del piñón primario",
  "La corona dentada grande que engrana con el [[21|piñón primario]] (el catálogo: «piñón corona clutch»); se sujeta con su [[18|seguro]].",
  "Es la rueda dentada grande que recibe la fuerza del piñón primario y la lleva hacia la caja de cambios.",
  "Recibe el giro del [[21|piñón primario]] y lo lleva hacia la caja (aprox.).",
  ["Zumbido que sube con las rpm.", "Golpeteo al acelerar y soltar."],
  [["desgaste", "Dientes picados por aceite sucio."]],
  "cambia", "Con dientes picados, va nueva, y se revisa el [[21|piñón primario]].", "taller",
  "Revísala cada vez que saques el clutch.", ["Dientes gastados → ruido y desgaste del [[21|piñón primario]]."], ["21", "18"])
F("18", "Seguro de la corona",
  "El seguro (anillo elástico) que sujeta la [[19|corona del piñón primario]] (el catálogo: «pin seguridad»).",
  "Es el anillo elástico que sujeta la corona grande. Se saca con pinzas de seguros.",
  "Impide que la [[19|corona]] se salga de su eje.",
  ["Ruido metálico o corona que se corre."],
  [["armado", "Si no entra entero en su ranura, se sale."]],
  "reutiliza", "Si conserva su forma y su fuerza, vuelve; abierto, va nuevo.", "taller", "Revísalo cada vez que saques la corona.", [], ["19"])

K30 = " · también en el kit ref. 30 (clutch completo, PGD22100A0A00)"; K9 = " · también en el kit ref. 9 (kit discos y separadores, KITDISCL-AD110/125)"
for r in d["kits"]["30"]:
    c = d["fichas"][r]["cat"]
    if "ref. 9" not in c and r in d["kits"]["9"]: c += K9
    if "ref. 30" not in c: c += K30
    d["fichas"][r]["cat"] = c

# r3 (12-dic): la ficha 10 llega a la tapa y a los resortes 13
for _n in ("2","13"):
    if _n not in d["fichas"]["10"]["conecta"]: d["fichas"]["10"]["conecta"].append(_n)

# r4 (12-dic): arrastra de los resortes separadores
if not d["fichas"]["12"].get("arrastra"): d["fichas"]["12"]["arrastra"] = ["Resortes cansados → los [[6|discos]] siguen rozando con el clutch suelto, la moto se arrastra en mínimo y se gastan parados."]
