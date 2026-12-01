<!-- json 302ad4e41695 -->
# Revisión rápida · crypton-rueda-delantera

Rueda delantera · Yamaha Crypton FI 115 · catálogo crypton-bf24 fig. 24 · página `motor/crypton-rueda-delantera.html` · hermana `crypton-rueda-trasera` (lo heredado sin cambio ya se revisó allá y va resumido)

Guía: `informes_noche/piloto-esquema/guia-revision-rapida.md`. Hallazgos: máximo 12, graves primero, en el formato de `aplicar_hallazgos.py`.

## Lo que ya midió la máquina (no lo repitas)
- Validador: 0 errores, 2 avisos.
  - aviso: armado transparente: 2·2 y 4·4 muy juntos (0.7 px de radio); solo se ven al tocar la pieza
  - aviso: paso 1: aflojar el cable o soltar el mando va primero (primera frase del paso 1), antes de drenar o quitar tapas
- Medición: Bloqueantes: ninguno · Medible APRUEBA · Notas estimadas (criterios medibles): 6: 5 · 8: 4.7 · 9: 5.0 · 10: 5.0 · 11: 4.8 · 12: 4.8  → promedio 4.88

## Catálogo (ref · nombre en la lámina · cantidad · código)
- 1 Rin delantero ×1 · 2 Separador de los rodamientos ×1 · 3 Retén de la rueda ×1 · 4 Rodamientos de la rueda ×2 · 5 Llanta delantera ×1 · 6 Tubo ×1 · 7 Collar del eje ×1 · 8 Eje de la rueda ×1 · 9 Tuerca del eje ×1 · 10 Arandela del eje ×1 · 11 Caja del velocímetro ×1

## Grupos (nombre (id); tornillería aparte)
- **Eje y caja del velocímetro** [eje]: Eje de la rueda (8), Collar del eje (7), Caja del velocímetro (11) · Tuerca del eje (9) · Arandela del eje (10)
- **Rodamientos y retén** [rodamientos]: Retén de la rueda (3), Rodamientos de la rueda (4), Rodamientos de la rueda (4b), Separador de los rodamientos (2)
- **Rin, llanta y neumático** [rueda]: Rin delantero (1), Llanta delantera (5), Tubo (6)

## Desarme
1. Rueda en el aire y tuerca. Moto en el gato central con un bloque bajo el motor; suelta el cable del velocímetro y quita la tuerca (9) y la arandela (10). El cáliper (fig. 25) se queda en la barra: no aprietes la manigueta sin el disco.
2. Eje y rueda. Saca el eje (8) sosteniendo la rueda y bájala: el disco sale de entre las pastillas; salen el collar (7) y la caja del velocímetro (11). Al armar: caja con su tope contra la barra, hunde la horquilla varias veces y tuerca a 39 N·m.
3. Rodamientos. Solo si suenan o tienen juego: quita el disco (fig. 25) y el retén (3), bota uno de los rodamientos (4) desde el otro lado, saca el separador (2) y el otro. Al armar: nuevos, empujados por la pista de afuera, y retén nuevo.
4. Llanta y neumático. En la desmontadora, saca la llanta (5) y el neumático (6) sin pellizcarlo. Al armar: flecha de giro en el sentido de marcha, balanceo con el disco puesto y 29 psi en frío.

## Fichas (todos los campos; «(heredado)» = igual que en la hermana, ya revisado; «— falta» = vacío; aprox. = sin fuente)
- **1 · Rin delantero** · cambia · taller · RUEDA FUNDIDA DELANTERA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La rueda de aluminio fundido, de cinco brazos: en el centro lleva el cubo con los rodamientos (4) y a un lado el disco del freno (fig. 25).
  - sirve: Sostiene la llanta (5) y gira sobre los rodamientos alrededor del eje (8).
  - porque: Se mide el descentramiento radial (que esté redondo): límite 1,0 mm, y de lado 0,5 mm, en rin fundido. Si pasa, o si está rajado, va nuevo: un rin de aluminio no se endereza a martillo.
  - cuando: Revísalo al cambiar la llanta o después de un golpe fuerte.
  - fallas: golpe: Un hueco a velocidad le tuerce o le raja el borde.; maluso: Desmontar la llanta con palancas raya el borde y deja fuga.
  - sintomas: Vibra el manubrio a cierta velocidad.; La llanta pierde aire sin hueco visible.; Con la rueda en el aire, la llanta cabecea al girarla.
  - arrastra: Hueco a velocidad → rin torcido → vibra y la llanta pierde aire.
  - conecta: 5, 4, 8 · efectos: 0
- **2 · Separador de los rodamientos** · reutiliza · taller · SEPARADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tubo que va dentro del cubo, entre los dos rodamientos (4), alrededor del eje (8).
  - sirve: Aguanta el apriete de la tuerca: sin él, las pistas de adentro se juntan y los rodamientos se frenan.
  - porque: Dura mucho: se reutiliza si no está torcido ni gastado en las puntas. No armes la rueda sin él.
  - cuando: Se revisa cuando cambias los rodamientos.
  - fallas: maluso: Si se arma sin él o torcido, los rodamientos se aprietan y se dañan.
  - sintomas: Rueda dura o que se calienta en el centro.; (heredado)
  - arrastra: Separador mal puesto → rodamientos apretados → se calientan y suenan.
  - conecta: 4, 8 · efectos: 0
- **3 · Retén de la rueda** · cambia · taller · SELLO ACEITE · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El retén de caucho que tapa el cubo por el lado derecho (el del disco), por fuera del rodamiento (4).
  - sirve: No deja entrar agua ni barro al rodamiento y guarda su grasa.
  - porque: Va nuevo cada vez que lo sacas: al sacarlo se dobla. Al armar, con grasa en el labio.
  - cuando: Cuando cambias los rodamientos.
  - fallas: edad: El labio se endurece y se raja.; humedad: Lavar la moto a presión en el centro de la rueda le mete agua.
  - sintomas: Óxido o grasa sucia en el rodamiento.; Rodamiento que suena pronto.
  - arrastra: Retén roto → entra agua → el rodamiento se oxida y suena.
  - conecta: 4, 7 · efectos: 0
- **4 · Rodamientos de la rueda** · cambia · taller · COJINETE · 2 piezas · aprox.: sirve, sintomas, fallas, cuando
  - que: Los dos rodamientos de bolas del cubo, uno a cada lado del separador (2).
  - sirve: Dejan girar la rueda suave alrededor del eje (8), que no gira.
  - porque: No se reparan: van los dos nuevos y con retén nuevo. Se instalan empujando solo por la pista de afuera, con el cubo limpio.
  - cuando: Revisa el juego a los 3.000, 5.000, 7.000 y 9.000 km; cámbialos si suenan o tienen juego.
  - fallas: desgaste: Con los km se gastan las bolas y las pistas.; humedad: Agua que pasa el retén (3) los oxida.
  - sintomas: (heredado); Juego al mover la rueda de lado con la moto en el aire.; Rueda que gira dura.
  - arrastra: Rodamiento gastado → juego en la rueda → la moto se siente floja al frenar.
  - conecta: 2, 3, 1 · efectos: 0
- **5 · Llanta delantera** · cambia · taller · NEUMATICO (70/90-17 M/C 38L) · 1 pieza · aprox.: sirve, sintomas, fallas
  - que: La llanta 70/90-17 que va sobre el rin (1), con el neumático (6) adentro.
  - sirve: Agarra el piso para frenar y doblar y amortigua los golpes pequeños.
  - porque: Va nueva cuando al dibujo le queda 1,0 mm (o se ven las marcas de desgaste) o si tiene cortes o bombas. Presión en frío: 29 psi. Después de cambiarla, la rueda se balancea.
  - cuando: Revisa la presión y el dibujo antes de salir.
  - fallas: desgaste: El dibujo se gasta y en mojado resbala.; maluso: Andar con poca presión la calienta y gasta los lados.
  - sintomas: Se va de lado en curva o con lluvia.; Desgaste disparejo.; Vibra a cierta velocidad.
  - arrastra: Presión baja → la llanta se calienta → se gasta de lado y agarra menos.
  - conecta: 1, 6 · efectos: 0
- **6 · Tubo** · cambia · media · TUBO (2.25/2.50-17 TR4) · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El tubo de caucho (2.25/2.50-17; el catálogo lo llama «tubo» y a la llanta, «neumático») que va adentro de la llanta (5) y guarda el aire.
  - sirve: Guarda el aire que sostiene el peso de la moto.
  - porque: Un hueco pequeño se parcha; si está cuarteado, pellizcado en varias partes o la válvula está rota, va nuevo.
  - cuando: Cuando pierde aire o al cambiar la llanta.
  - fallas: maluso: Se pellizca al montar la llanta con palancas.; edad: Con los años se cuartea en la válvula.
  - sintomas: Pierde aire de a poco.; Se desinfla de golpe con un clavo.
  - arrastra: Tubo pellizcado → pierde aire → la llanta trabaja baja y se daña.
  - conecta: 5, 1 · efectos: 0
- **7 · Collar del eje** · reutiliza · media · ESPACIADOR · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: El buje corto que va en el eje (8), entre la barra derecha de la horquilla y el retén (3).
  - sirve: Llena el espacio y centra la rueda entre las barras; sobre él trabaja el labio del retén.
  - porque: Se reutiliza si está liso; si tiene surco donde toca el retén, va nuevo.
  - cuando: Se revisa cada vez que sacas la rueda.
  - fallas: desgaste: El labio del retén lo marca con los años.; maluso: Si se pierde o se arma al revés, la rueda queda corrida.
  - sintomas: Rueda corrida hacia un lado.; Retén que gotea grasa.
  - arrastra: Collar con surco → el retén no sella → entra agua al rodamiento.
  - conecta: 8, 3 · efectos: 0
- **8 · Eje de la rueda** · cambia · media · EJE DE LA RUEDA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La barra de acero que entra por el lado derecho y atraviesa la horquilla y la rueda.
  - sirve: Sostiene la rueda y une las dos barras de la horquilla: no gira, la rueda gira a su alrededor.
  - porque: Se mide la flexión: límite 0,25 mm. Si pasa, va nuevo; no se endereza. Al armar, con grasa.
  - cuando: Se revisa y se engrasa cada vez que sacas la rueda.
  - fallas: golpe: Un golpe de frente lo tuerce.; (heredado)
  - sintomas: Rueda que se mueve de lado.; La horquilla no baja parejo.
  - arrastra: Eje torcido → la rueda se tuerce → la moto se va de lado.
  - conecta: 7, 11, 9 · efectos: 0
- **9 · Tuerca del eje** · cambia · media · TUERCA AUTOBLOCANTE · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La tuerca autoblocante del lado izquierdo del eje (8).
  - sirve: Aprieta el eje con la horquilla, el collar, los rodamientos y la caja del velocímetro.
  - porque: Es autoblocante: si el anillo de nailon ya no frena, va nueva. Aprieta a 39 N·m después de hundir la horquilla varias veces con el manubrio.
  - cuando: Se revisa cada vez que sacas la rueda.
  - fallas: maluso: Reusarla muchas veces o apretarla poco la deja floja.
  - sintomas: Rueda que suena o se mueve al frenar.
  - arrastra: Tuerca floja → el eje se mueve → la rueda baila al frenar.
  - conecta: 8, 10 · efectos: 0
- **10 · Arandela del eje** · reutiliza · facil · ARANDELA PLANA · 1 pieza · aprox.: sirve, sintomas, fallas, porque, cuando
  - que: La arandela plana que va debajo de la tuerca (9) del eje.
  - sirve: Reparte el apriete de la tuerca sobre la horquilla.
  - porque: Se reutiliza si no está doblada.
  - cuando: Se revisa cada vez que sacas la rueda.
  - fallas: maluso: Si se pierde, la tuerca muerde la barra.
  - sintomas: No da síntomas propios.
  - arrastra: Sin arandela → la tuerca muerde la barra → pierde apriete.
  - conecta: 9, 8 · efectos: 0
- **11 · Caja del velocímetro** · cambia · media · UNIDAD DE ENGRANAJE COMPLETA · 1 pieza · aprox.: sirve, sintomas, fallas, cuando
  - que: La caja con engranajes del lado izquierdo del cubo, donde se conecta el cable del velocímetro.
  - sirve: Las pestañas del cubo la mueven al girar la rueda y ella gira el cable que mueve la aguja del velocímetro.
  - porque: Si los dientes están gastados o rotos, va nueva. Al armar: con grasa, pestañas en sus ranuras y su tope contra el de la barra de la horquilla.
  - cuando: Se revisa si el velocímetro deja de marcar.
  - fallas: desgaste: Los dientes o las pestañas se gastan.; maluso: Si se arma con las pestañas fuera de sus ranuras, se rompe al girar.
  - sintomas: El velocímetro no marca o la aguja tiembla.; Ruido en el centro de la rueda.
  - arrastra: Caja mal puesta → se rompen las pestañas → el velocímetro deja de marcar.
  - conecta: 1, 8 · efectos: 0

## Cómo funciona
1. 1 · El eje no gira. La tuerca (9) aprieta, entre las dos barras de la horquilla, el eje (8), el collar (7), la pista de adentro de cada rodamiento (4), el separador (2) y la caja del velocímetro (11): todo eso queda quieto.
2. 2 · La rueda gira sobre los rodamientos. El cubo del rin (1) y la pista de afuera de los rodamientos giran; las bolas ruedan entre las dos pistas. Por eso la rueda gira suave aunque el eje esté apretado.
3. 3 · El separador aguanta el apriete. El separador (2) es el que recibe la fuerza de la tuerca. Sin él, las pistas de adentro se juntan, el rodamiento se frena, se calienta y se daña.
4. 4 · El velocímetro. Las pestañas del cubo mueven el anillo de la caja del velocímetro (11); su piñón gira el cable y la aguja sube con la velocidad.
5. 5 · El retén ataja el agua. El retén (3) gira con el cubo y su labio roza el collar (7): no deja entrar agua ni barro al rodamiento. Lavar con chorro a presión en el centro de la rueda le mete agua.

## Si falla
- **Rodamiento gastado**: Retén de la rueda: El retén se raja y entra agua con barro. → Rodamientos de la rueda: El rodamiento se oxida, suena y toma juego. → Rin delantero: La rueda se mueve de lado: la moto se siente floja al frenar y en las curvas.
- **Tuerca del eje floja**: Tuerca del eje: La tuerca queda floja o sin el apriete de 39 N·m. → Eje de la rueda: El eje se mueve dentro de la horquilla. → Rodamientos de la rueda: Los rodamientos trabajan de lado y se dañan; la rueda baila al frenar.
- **Llanta con poca presión**: Tubo: El neumático pierde aire de a poco. → Llanta delantera: La llanta trabaja aplastada: se calienta, se gasta de lado y agarra menos. → Rin delantero: En un hueco, el borde del rin pega contra el piso y se tuerce.

## Cuándo
- Llanta delantera: Presión y dibujo antes de salir; 29 psi en frío. · manual del propietario Crypton FI (T115FL-5), sección «Neumáticos» y cuadro de mantenimiento (p. 42, fila 9) Seguro
- Rodamientos de la rueda: Comprobar a los 3.000, 5.000, 7.000 y 9.000 km (no en el de 1.000). · manual del propietario Crypton FI (T115FL-5), cuadro de mantenimiento (p. 42, fila 10 «Cojinetes de rueda») Seguro

## Fuentes y certezas
- Seguro: Números, nombres, cantidades y códigos: catálogo de partes Yamaha Crypton FI 115 (BF24, Colombia), fig. 24 «Rueda delantera».
- Seguro: Tuerca del eje 39 N·m tras bombear la horquilla, tope de la caja del velocímetro contra la barra, rodamientos por la pista de afuera, balanceo tras cambiar la llanta, descentramiento del rin 1,0 mm y flexión del eje 0,25 mm: manual de taller Crypton FI 115, «Rueda delantera» (p. 6-3 a 6-8).
- Seguro: Llanta 70/90-17, 29 psi en frío y dibujo mínimo 1,0 mm (p. 53); revisar llantas y cojinetes: manual del propietario Crypton FI (T115FL-5) (cuadro de mantenimiento, p. 42).
- Aprox.: Dibujo simplificado desde el lado derecho, sin el disco (fig. 25); las piezas comunes se ven de frente. Lados según la foto del fabricante y el plano: cabeza del eje, collar, retén y disco a la derecha; caja del velocímetro, arandela y tuerca a la izquierda, detrás.
- Aprox.: Fallas, síntomas y decisiones: práctica de taller.

## Páginas del manual que aplican (para la mecánica: lee solo estas)
- `manual-propietario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 97 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 55 (impresa 7-18, 3 piezas), 69 (impresa 7-32, 5 piezas), 70 (impresa 7-33, 5 piezas), 71 (impresa 7-34, 3 piezas), 79 (impresa 90-17, 3 piezas), 83 (impresa 1-1, 3 piezas)
- `manual-taller-crypton-fi-115.pdf` (manual de servicio; 199 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 86 (impresa 6-1, 5 piezas), 87 (impresa 6-2, 5 piezas), 93 (impresa 6-8, 4 piezas), 101 (impresa 6-22, 4 piezas), 123 (impresa 6-44, 4 piezas), 195 (impresa 8-5, 4 piezas)
- `manual-usuario-crypton-fi.pdf` (manual de propietario, sin torques de chasis ni motor; 101 págs.): págs. del PDF contando desde 1 (Read pages=N; en pymupdf, d[N-1]) 11 (impresa 3-6, 4 piezas), 68 (impresa 6-30, 4 piezas), 69 (impresa 6-31, 4 piezas), 70 (impresa 6-32, 3 piezas), 78 (impresa 8-2, 3 piezas), 85 (impresa 10-2, 4 piezas)
  claves buscadas: arandela, collar, crypton, delantera, llanta, retén, rodamientos, rueda, separador, tuerca, velocímetro · para más: `buscar_manual.py crypton-bf24 "palabra,otra" --paginas N-M`

## Pendientes de la creadora
- Cada cuántos km se revisan los rodamientos: el cuadro solo dice «comprobar».
