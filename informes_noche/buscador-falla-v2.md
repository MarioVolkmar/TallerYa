# «Describe la falla» v2: búsqueda híbrida con umbral (29-nov)

**Caso reportado:** «la moto le cuesta prender cuando está fría» daba 1.º «Clutch mal ajustado», 2.º «Le falta mezcla
en frío» y 3.º otra del clutch. **Ahora:** una sola tarjeta, «Le falta mezcla en frío: choque, carburación o sensor de
temperatura» (en cadena y en CVT; probado también en el sitio). El árbol no tiene una hoja «arranque difícil en frío»:
la más cercana que ya existe es esa (su explicación habla del choque y del arranque en frío). No se inventó contenido.

**Causa del error:** «cuesta» coincidía con «Cuesta meter los cambios»; «prender» solo se reconocía en «no prende»; y el
corte relativo (45 % del primero) dejaba pasar cualquier causa con una palabra suelta en común.

## Set de prueba

`garaje/diagnostico_libre_casos.py`, 99 descripciones en jerga de Medellín, cada una con las causas que pueden ir 1.ª
y las que pueden salir detrás sin ser irrelevantes:
- **Principal (64):** escrito antes de cambiar nada (62 con falla + 2 que no deben mostrar nada: un saludo y «quiero
  cambiarle el color a la moto»).
- **Control (35):** dos lotes escritos después de afinar, sin mirar resultados, para medir si generaliza.

Aciertos sobre las descripciones con falla. «Irrelevantes» = tarjetas mostradas fuera de las aceptables.

| Medición | Camino | 1.º puesto | Top 3 | Irrelevantes (casos) | Vacíos bien |
|---|---|---|---|---|---|
| **Antes**, principal (62) | léxico | 57 (92 %) | 58 (94 %) | 45 (30) | 1/2 |
| **Antes**, principal (62) | semántico | 58 (94 %) | 59 (95 %) | 72 (44) | 1/2 |
| Control 1 (20), primera medición | léxico / semántico | 12 / 13 (60-65 %) | 15 / 14 (70-75 %) | 15 / 14 | — |
| Control 2 ciego (15), primera medición | léxico / semántico | 11 / 12 (73-80 %) | 14 / 14 (93 %) | 2 / 6 | — |
| **Después**, los 99 | léxico | 97 (100 %) | 97 (100 %) | 0 | 2/2 |
| **Después**, los 99 | semántico (servidor) | 97 (100 %) | 97 (100 %) | 0 | 2/2 |
| **Después**, los 99 | navegador (vector int8 como Transformers.js) | 97 (100 %) | 97 (100 %) | 0 | 2/2 |

**Cómo leerlo (sin maquillar):** el 100 % está medido sobre frases que sirvieron para afinar. La cifra honesta de
generalización es la del lote ciego en su primera medición: **73-80 % en el 1.º y 93 % en el top 3**, ya por encima de
la meta (65 % y 85 %). Los huecos que mostró se cerraron con reglas generales (diminutivos, «se me…», orden invertido),
no frase por frase, y quedaron en la prueba. El «antes» de los lotes de control no existe con el código original
(`diagnostico_libre.py` no está en git y se midió ya con cambios a medias).

**Tarjetas por caso ahora:** 1 en 91, 2 en 6, 0 en los 2 vacíos. Probé cortes más suaves: al 65 % salen 2-3 tarjetas
en ~20 casos más, pero la mitad de esas segundas son irrelevantes (10-12). Se dejó el corte estricto, como pediste
(«mejor 1 o 2 buenas»). La leyenda lleva a la lista para ir más allá.

## Qué cambió (`garaje/diagnostico_libre.py`)

1. **Dos campos con peso distinto (BM25F simple):** «dicho» = síntoma + respuestas elegidas + causa; «explica» =
   explicación, qué revisar, sistema y **las preguntas del camino** (antes no se indexaban). Coincidir con «explica»
   pesa 0,35 de «dicho».
2. **Raíces y sinónimos:** arrancar/encender/prender → una raíz; fría → frío; «muere» → apagar. Formas coloquiales:
   «se me apaga» → «se apaga», «no me coge» → «no coge», diminutivos («negrito», «bajitas»).
3. **Jerga nueva:** «le cuesta / no quiere / nada que prender», prender + frío/mañana/choque, «le doy pedal», luces
   bajitas al no prender (batería), «no suena el pito», «dejó de marcar», «el freno… casi no para», «pitido al frenar»,
   «la manigueta llega al puño», «la segunda se sale», «gasta aceite», velocidades («a más de 60», «voy rápido»),
   «se corta rodando», «tosiera», «martilleo». Palabras vacías nuevas: cuesta, toca, quiere, harto, parce…
4. **Opuestos:** si dices «caliente» no salen hojas «en frío», y al revés.
5. **Umbral:** entra solo lo que tiene ≥ 75 % del mejor puntaje léxico **y** ≥ 50 % del mejor puntaje sobre el
   síntoma. Si nada coincide con un síntoma o una respuesta, no se muestra nada (antes «quiero cambiarle el color»
   mostraba 3 causas).
6. **e5 solo reordena:** sus cosenos viven en 0,81-0,88 (separa poco), así que ya no decide quién entra; reordena con
   peso 0,35 sobre una escala fija (0,80-0,88), no reescalada dentro del lote. Sin palabras en común entra solo con
   coseno ≥ 0,89 (antes 0,86; los saludos dan ~0,82).
7. **Mismo resultado en navegador y servidor:** el navegador (Transformers.js) solo calcula el vector de la consulta;
   el orden y el umbral se aplican en el servidor para los tres caminos. Comprobado: 99/99 casos idénticos entre
   `navegador` y `servidor_semantico`.

**Leyenda** (`_diag_libre_res.html`): «¿No es esta? / ¿No es ninguna de estas? **Elige tu síntoma en la lista de
abajo** y te guiamos paso a paso.» El enlace lleva a `#elige-sintoma` («O elige lo que notas», con `scroll-margin`
para que no quede bajo la barra). El aviso de «sin resultados» enlaza igual.

## Pruebas y revisión

- Nuevas en `garaje/tests_diagnostico_libre.py`: set completo (metas + cero irrelevantes + vacíos), el caso del frío
  sin clutch, «e5 solo reordena», sinónimos y formas coloquiales, y la leyenda con su enlace. Focalizada: 45 OK.
- Suite rápida: **1209 OK** (84 s).
- **revisar-ux** (1280 y 375 px, /diagnostico/ con resultados): sin scroll horizontal ni hallazgos en el componente;
  el enlace cae a 88 px del borde, bajo la barra. Previos, no tocados: borde punteado del buscador de moto, contraste
  3,2:1 del chip activo «De cambios», enlaces del pie < 24 px.
- `manage.py indexar_diagnostico`: arreglado el «→» que rompía la consola de Windows al imprimir (el índice sí se
  guardaba).

## Al desplegar

El índice semántico cambió (se indexan las preguntas): en producción correr
```powershell
C:\dev\TallerYa-produccion\venv\Scripts\python.exe manage.py indexar_diagnostico
```
o copiar `privado/modelos/multilingual-e5-small/indice_diagnostico.npz`. Si no, el índice viejo se ignora solo y queda
el camino léxico, que da los mismos aciertos en el set.

Sin commit. IA local y de nube sin tocar.
