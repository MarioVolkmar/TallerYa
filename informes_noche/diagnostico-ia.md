# «Describe la falla» en el diagnóstico guiado (29-nov)

## Prueba real: buscador, IA local e IA en la nube (29-nov, noche)

**Recomendación: prender solo el buscador. Las dos IA, apagadas.**

PC: i5-1035G1 (4 núcleos), 8 GB de RAM con ~0,6 GB libres. Ollama 0.40.19, `qwen2.5:1.5b-instruct` (986 MB, ya bajado).

- **IA local: no sirve en este PC.** 22-32 s por consulta (la meta es 8 s): lee el prompt (530-660 tokens) en 8-12 s y
  escribe 94-166 tokens en 12-16 s (~10 por segundo); primera carga +7 s. CPU 70-93 s por consulta (35-44 % del equipo),
  ~1,1 GB de RAM mientras el modelo está cargado (15 min). En el sitio: `explicar` = 204 a los 8 s (queda el buscador).
  Con 120 s de límite la cadena vista → Ollama → plantilla responde 200 (52 s en esa corrida).
- **IA en la nube: sin probar la calidad.** La llave del `.env` se lee, pero la API respondió **402 Payment Required**
  con `gemma4:31b`, `gpt-oss:20b`, `nemotron-3-super`, `mimo-v2.6-flash`, `glm-5.3-flash` y `minimax-m3`: el plan gratis
  pide créditos. No se compró nada. En el sitio: 204 en 1,4-2,1 s, sin error visible; el aviso de proveedor externo sale.

| # | Descripción | Buscador (0,01-0,3 s) | IA local | Nube |
|---|---|---|---|---|
| 1 | Se apaga en semáforos, cuesta prender caliente | 1.º mínimo inestable: bien | 31,6 s; correcta, repite las fichas | 402 |
| 2 | Chilla al frenar atrás y agarra menos | 1.º pastillas cristalizadas: bien; 3.º arranque: sobra | 23,7 s; **inventa** que pastillas acabadas indican problema de motor de arranque o eléctrico; habla de pastillas sin preguntar si atrás es tambor | 402 |
| 3 | Scooter tiembla al arrancar con parrillero | 1.º clutch/campana: bien | 21,8 s; correcta y pobre; no tutea | 402 |
| 4 | Solo «tac tac», luces débiles | 1.º fusible/mando: **mal orden**; 2.º batería (la esperable) | 23,8 s; **elige mal** (mando) y afirma que los conectores «están llenos de mugre» | 402 |
| 5 | Recalienta y charquito verde (líquida) | 1.º fuga de aceite: **mal**; 2.º refrigerante (la correcta) | 28,9 s; **inventa y es peligroso**: dice que el charco verde es típico de aceite | 402 |

Son 5 descripciones escritas para la prueba (no se guardan textos de usuarios), una corrida cada una. El buscador no
inventa (solo muestra el árbol), pero ordenó mal 4 y 5. La IA local tampoco tutea como pide el prompt.

**Pendiente propuesto (no hecho):** sumar a `JERGA` «solo hace tac tac / luces débiles» → batería y «charco o líquido
verde/rojo» → refrigerante.

**Decisión pendiente, aviso de seguridad** (para pasar al usuario):
Las tarjetas «Revísalo pronto» (= esta semana) de frenos, ruedas y suspensión dicen «llévala a un taller antes de seguir rodando»: se contradice.
Recomiendo: en «pronto», «Es de seguridad: llévala a un taller esta semana; si empeora, no la ruedes»; «antes de seguir rodando» solo en «No la ruedes».

## IA en la nube con Ollama Cloud (29-nov)

Tercer interruptor, apagado: **Consola › Configuración › «Diagnóstico con IA en la nube»**
(`diagnostico_nube_activo`). Mismas reglas que la local (elige y explica entre candidatos de la fase 1, id validado,
~150 palabras, cierre de seguridad, una a la vez, caché 7 días, 8 s, sin error visible). Con llave va antes que la
local; sin llave no cuenta (queda la local si está prendida; si no, solo el buscador). Si la API falla no se reintenta
con la local.

- Modelo: `gemma4:31b` con `reasoning_effort: none` (pequeño y permite apagar el razonamiento; `gpt-oss:20b` es más
  chico pero no lo permite). Cambiable con `DIAGNOSTICO_NUBE_MODELO` en el .env; ids en https://ollama.com/v1/models.
- Topes: 10 por usuario y día (`DIAGNOSTICO_NUBE_TOPE_DIA`) y 200 del sitio (`DIAGNOSTICO_NUBE_TOPE_SITIO`). Como la
  caché de topes es la de Django, un reinicio del servidor los pone en cero si la caché es en memoria.
- Al proveedor van el texto (sin correos, teléfonos ni placas reconocidos) y las fichas candidatas. Aviso junto al
  cuadro y párrafo en la política de datos (`templates/legal/privacidad.html`; que lo revise quien lleve lo legal).
- Métricas › «Diagnóstico por camino»: buscador (3 filas), IA local, IA en la nube y árbol guiado.
- La nube no admite salida con esquema (según su documentación): se pide `json_object` y se valida en el servidor.
- **Sin probar contra la API real** (no hay llave): todo con la API simulada. Suite rápida: 1201 OK. El panel de
  métricas y el aviso junto al cuadro no se miraron en el navegador (mismos componentes de antes).

**Ojo con la «capa gratis»:** la página de precios consultada el 29-nov muestra el plan gratuito como pago por uso, que
compra créditos, y no ofrece créditos incluidos; no dice si responde con saldo cero. Si da error, el sitio queda con el
buscador y el comando de abajo muestra la causa. No cargar saldo sin decidirlo.

**Crear la llave y probar** (la pones tú; no va al chat ni al repo):
1. Entra a https://ollama.com, crea la cuenta y en https://ollama.com/settings/keys crea una API key.
2. En el `.env` de la carpeta agrega la línea `OLLAMA_API_KEY=` seguida de tu llave, y reinicia el servidor.
3. Probar sin prender nada (envía ese texto al proveedor):
```powershell
venv\Scripts\python.exe manage.py probar_diagnostico_ia "chilla cuando freno y la manigueta se hunde" --nube --veces 3
```
4. Si cabe en 8 s, prende el interruptor y pruébalo en `/diagnostico/` con sesión iniciada.

En producción: la misma línea en su `.env`.

## Cierre (29-nov): UX con interruptores prendidos, Ollama y despliegue

**Los 4 estados** (en 8001, base local; los interruptores quedaron como estaban: sin filas, apagados):

| Semántico | IA | Cuadro | Camino | Caja IA | `/diagnostico/explicar/` |
|---|---|---|---|---|---|
| no | no | no | — | no | 404 |
| sí | no | sí | servidor_semantico | no | 404 |
| no | sí | sí | servidor_lexico | sí | 204 en ~1,6 s (sin Ollama) |
| sí | sí | sí | servidor_semantico | sí | 204 en ~1,6 s |

**revisar-ux** (1280 y 375 px, con resultados, espera de IA, respuesta de IA simulada, vacío y envío sin recargar):
sin scroll horizontal ni hallazgos del script en el componente. Arreglado: el estado «Preparando el buscador…» iba
pegado al texto de ayuda; ahora va en su propia línea. 34 pruebas OK. Previos, no tocados: chips de moto de 40 px de
alto en celular. No se descargó el modelo al navegador (el texto de progreso se simuló).

**Queda para decidir:**
- Las tarjetas «Revísalo pronto» de frenos/ruedas/suspensión dicen además «Es de seguridad: llévala a un taller antes
  de seguir rodando», y la urgencia del árbol dice «llévala al taller esta semana». Se contradicen. Opción sugerida
  (que la confirme el usuario o la skill `mecanico`): en `pronto`, «Es de seguridad: no lo dejes así, llévala a un
  taller» (también `CIERRE_SEGURIDAD` de la IA). No se cambió: suaviza un aviso de seguridad.
- Sin Ollama y con la IA prendida, la caja «Comparando…» aparece ~1,6 s y desaparece. No prender la IA sin Ollama.

**Ollama:** sigue sin instalar (`ollama` no existe en el PATH ni en `%LOCALAPPDATA%\Programs\Ollama`). Fase 2 de punta
a punta, tiempos y CPU: **sin medir**. Cuando el usuario lo instale, pasos 2-5 de «Cómo activar la fase 2».

**Próximo despliegue** (no se copió nada):
```powershell
robocopy C:\dev\TallerYa\privado\modelos C:\dev\TallerYa-produccion\privado\modelos /E
```
```powershell
C:\dev\TallerYa-produccion\venv\Scripts\python.exe -m pip install numpy==2.5.4 onnxruntime==1.31.1 tokenizers==0.23.3
```
(No se pudo listar `privado/` desde esta sesión: permiso denegado. El servidor local sí respondió por
`servidor_semantico`.)

**Permisos / trabas:** denegado listar `privado/modelos`; el Browser pane negó `localhost:8002` (se usó 8001) y su
service worker mostraba «Sin conexión» hasta desregistrarlo.

## Actualización: híbrido con dos interruptores (29-nov, tarde)

**Consola › Configuración**, los dos apagados por defecto:
- **«Buscador semántico de «Describe la falla»»** (`diagnostico_semantico_activo`).
- **«Diagnóstico con IA local»** (`diagnostico_ia_activo`).

| Semántico | IA | Qué ve el motero |
|---|---|---|
| apagado | apagada | el árbol guiado de siempre, sin cuadro (`?q=` se ignora) |
| prendido | apagada | cuadro: busca con embeddings en el navegador; si no puede, el servidor (e5 o, sin modelo, jerga) |
| apagado | prendida | cuadro con búsqueda por jerga (servidor) + explicación de la IA (registrados) |
| prendido | prendida | las dos cosas |

**Camino en el navegador:** al tocar el cuadro, un worker carga Transformers.js 3.8.1 (servido desde
`garaje/static/garaje/vendor/transformers/`: 0,9 MB de JS + 21,6 MB de wasm) y baja de Hugging Face
`Xenova/multilingual-e5-small` cuantizado (**118 MB, no 30 MB**: no hay un modelo multilingüe decente de ~30 MB; el
más chico de e5 es este). Queda en la caché del navegador. Por el tamaño, **no se baja con datos móviles, con «ahorro
de datos» ni en equipos con < 2 GB de RAM**: ahí busca el servidor. La búsqueda es por `fetch` sin recargar; el
navegador manda solo el vector (int8, 384 bytes en `qv`) y el servidor lo compara con su índice (mismo modelo) y
arma las tarjetas. Si el vector no llega en 1,5 s, responde el servidor.
Medido en Chrome sin ventana en este PC: modelo listo en **84 s** la primera vez (descarga incluida) y primer vector
en 4,9 s (calentamiento; ese primero lo responde el servidor). CSP: se agregó `'wasm-unsafe-eval'` a `script-src`
(solo compilar wasm; no habilita `eval`) y Hugging Face a `connect-src` (`config/cabeceras.py`).

**Camino en el servidor:** ya instalado (`tokenizers` + `privado/modelos/multilingual-e5-small/` con
`model_quantized.onnx` y el índice). Primera consulta del proceso ~8 s (carga el modelo, ~250 MB de RAM); luego
decenas de ms. Mezcla 40 % semántica + 60 % jerga; sin palabras en común solo entra con coseno ≥ 0,86 (los saludos dan
~0,82). En producción hay que copiar esa carpeta (no va al repo).

**Métricas:** eventos `diag_libre_busqueda` (camino, n.º de resultados), `diag_libre_clic` (camino, ficha o taller,
puesto) y `diag_libre_ia` (llegó o no). En **Métricas** del admin hay una tabla «Describe la falla por camino»
(búsquedas, sin resultado, a la ficha, al taller, % que siguió).

**Ollama: no se pudo instalar.** `winget install Ollama.Ollama` fue rechazado por el control de permisos (aceptaba la
licencia en nombre del usuario). Lo tiene que instalar el usuario (pasos de abajo); el resto de la fase 2 está listo.

Pruebas: 34 en `garaje.tests_diagnostico_libre` (los 4 estados, vector del navegador, caminos, clics y panel).

Estado: **la fase 1 está funcionando con la capa léxica (jerga + BM25)**. La capa semántica (e5-small) y la fase 2
(Ollama) están programadas y probadas con dobles, pero **no se bajó ni se instaló nada**: siguen los pasos de abajo.
Sin commit ni despliegue.

## Qué hace

En `/diagnostico/`, paso «¿Qué notas?» (cuando ya se sabe si es de cambios o automática), hay un cuadro **«Describe la
falla con tus palabras»**. Con el texto:

1. **Fase 1** (siempre): devuelve las 2-3 causas más probables **del mismo árbol** para la moto elegida (transmisión y
   refrigeración de su línea). Cada tarjeta muestra la urgencia, el sistema, el camino del árbol («Frena mal › Los dos ›
   Se hunde»), la explicación, un aviso rojo si es de seguridad, **«Ver la ficha completa»** (el resultado del árbol, con
   piezas, esquema y talleres) y **«Buscar taller»** (enviar a un taller o a un mecánico a domicilio). No inventa:
   solo puede devolver hojas del árbol, y una prueba comprueba que cada hoja lleva exactamente a su causa.
2. **La descripción se guarda** en la sesión y llega ya escrita en:
   - la nota de «Enviar a un taller o a un mecánico a domicilio» (va en el WhatsApp como «Nota del motero» y en la ficha),
     con la línea «Es lo que escribiste en «Describe la falla»: se comparte con quien elijas»;
   - el «¿Qué le pasa?» de la solicitud de visita de un mecánico a domicilio («lo verá el mecánico»);
   - el «Detalle» de la cita de un taller («lo verá el taller»).
   Se puede editar o borrar antes de enviar; mandar el cuadro vacío la borra de la sesión.
3. **Fase 2** (opcional, apagada): para usuarios registrados, un modelo local elige y explica entre esos candidatos;
   llega aparte por `fetch` y, si no llega en ~8 s, la página se queda con la fase 1 sin avisar nada.

## Archivos

| Archivo | Qué |
|---|---|
| `garaje/diagnostico_libre.py` | jerga (`JERGA`, ~70 patrones), hojas del árbol, BM25, capa semántica opcional, `buscar()` |
| `garaje/diagnostico_ia.py` | fase 2: prompt, JSON Schema con `enum` de ids, validación, tope 150 palabras, cierre de seguridad, cola, tope diario, caché |
| `garaje/vista_diagnostico_libre.py` | contexto del cuadro, endpoint `POST /diagnostico/explicar/`, `descripcion_guardada()` |
| `garaje/templates/garaje/_diag_libre.html`, `_diag_ia.html` | cuadro, tarjetas y caja de la IA |
| `garaje/management/commands/indexar_diagnostico.py` | precalcula el índice semántico |
| `garaje/management/commands/probar_diagnostico_ia.py` | mide Ollama |
| `garaje/tests_diagnostico_libre.py` | 25 pruebas |
| Toques en otros: `vista_diagnostico.py` (3 líneas), `vista_ficha_diagnostico.py` (prellenar nota), `diagnostico.html` (include), `diagnostico_enviar.html` (aviso), `domicilio/.../ficha.html` y `talleres/views.py` (prellenar detalle), `garaje_extras.py` (tag `descripcion_falla`), `consola/ajustes.py` (interruptor), `garaje/urls.py`, `secciones/garaje.css` (bloque al final), `revisar-ux/anexo-guia.md` (componente nuevo) | |

**Mantenimiento:** si se agrega un síntoma u opción con palabras nuevas en `diagnostico.py`, sumar su jerga en
`JERGA` y, si la capa semántica está activa, correr `manage.py indexar_diagnostico` (con el índice viejo no se rompe:
se ignora solo y queda la capa léxica).

## Medición (PC del usuario, CPU compartida con otras sesiones)

| Qué | Resultado |
|---|---|
| Búsqueda (capa léxica), 210 textos, moto de cambios | mediana **1,7 ms**, p95 15 ms, máx 95 ms; **CPU 1,3 ms** por búsqueda |
| Igual, automática con radiador | mediana 1,5 ms, p95 7 ms, máx 21 ms; CPU 1,5 ms |
| Primera búsqueda del proceso (importar + armar el índice) | ~120 ms de CPU una sola vez (≤ 0,7 s de reloj medido con trazas); memoria < 1 MB |
| Página del paso «¿Qué notas?» sin texto / con texto (cliente de pruebas, 20 pedidos) | mediana 117 / 106 ms; CPU 55 / 60 ms por pedido: **el texto suma ~5 ms** |
| Meta < 200 ms | **cumplida** con holgura (la capa léxica es ~100 veces más rápida que la meta) |
| Aciertos en 22 frases de jerga de prueba | 22/22 con la causa esperada entre las 3 primeras (21 en el primer lugar); son frases escritas para probar, no de usuarios reales |

Sin medir (no se instaló): e5-small en ONNX cuantizado suele tardar ~15-40 ms por consulta con 2 hilos y ocupa
~120 MB de disco y ~250 MB de RAM; Qwen 2.5 1,5B en CPU escribe ~10-20 tokens/s con 4 hilos, así que **150 palabras
(~250 tokens) pueden pasar de 8 s**: en ese caso la página muestra solo la fase 1. Medirlo con `probar_diagnostico_ia`
(abajo) antes de prender el interruptor; si no cabe, bajar `num_predict` en `diagnostico_ia._llamar_ollama` o usar 1,5B
en vez de 3B.

## Cómo activar la capa semántica de la fase 1 (opcional)

Mejora frases que no usan ninguna palabra del árbol ni de la jerga. Requiere descargas (≈ 120 MB):

```powershell
venv\Scripts\python.exe -m pip install tokenizers
```
```powershell
mkdir privado\modelos\multilingual-e5-small\onnx
```
```powershell
curl.exe -L -o privado\modelos\multilingual-e5-small\onnx\model_quantized.onnx https://huggingface.co/Xenova/multilingual-e5-small/resolve/main/onnx/model_quantized.onnx
```
```powershell
curl.exe -L -o privado\modelos\multilingual-e5-small\tokenizer.json https://huggingface.co/Xenova/multilingual-e5-small/resolve/main/tokenizer.json
```
```powershell
venv\Scripts\python.exe manage.py indexar_diagnostico --probar "tironea al acelerar en subida"
```

Luego reiniciar el servidor. En producción (`C:\dev\TallerYa-produccion`) hay que copiar la carpeta
`privado\modelos\multilingual-e5-small` (no va al repo) o apuntar `DIAGNOSTICO_MODELO_DIR` a ella. Ajustes opcionales en
settings: `DIAGNOSTICO_MODELO_DIR`, `DIAGNOSTICO_HILOS` (2 por defecto, para no acaparar la CPU). Mezcla: 55 %
semántica + 45 % léxica.

## Cómo activar la fase 2 (Ollama + Qwen 2.5)

1. Instalar Ollama para Windows (descarga ~1 GB):
   ```powershell
   winget install Ollama.Ollama
   ```
2. Bajar el modelo (1,5B ≈ 1 GB; 3B ≈ 1,9 GB, más lento):
   ```powershell
   ollama pull qwen2.5:1.5b-instruct
   ```
3. Variables de entorno de Ollama (una consulta a la vez, un modelo en memoria), y reiniciar Ollama:
   ```powershell
   setx OLLAMA_NUM_PARALLEL 1; setx OLLAMA_MAX_LOADED_MODELS 1; setx OLLAMA_MAX_QUEUE 4
   ```
4. Medir:
   ```powershell
   venv\Scripts\python.exe manage.py probar_diagnostico_ia "chilla cuando freno y la manigueta se hunde" --veces 3
   ```
5. Si cabe en ~8 s: **Consola › Configuración › «Diagnóstico con IA local»** → prender. Apagado (por defecto)
   `/diagnostico/explicar/` da 404 y no se llama al modelo.

Ajustes opcionales en settings (todos con valor por defecto, no hace falta tocar `settings.py`): `OLLAMA_URL`
(`http://127.0.0.1:11434`), `DIAGNOSTICO_IA_MODELO` (`qwen2.5:1.5b-instruct`), `DIAGNOSTICO_IA_SEGUNDOS` (8),
`DIAGNOSTICO_IA_TOPE_DIA` (10 por usuario), `DIAGNOSTICO_IA_HILOS` (4), `DIAGNOSTICO_IA_KEEP_ALIVE` (`15m`).

### Restricciones de la fase 2 (todas con prueba)
- Solo usuarios registrados y con el interruptor prendido; el endpoint recalcula los candidatos desde el texto (nunca
  confía en ids del navegador).
- Gramática: `format` = JSON Schema con `elegido` como `enum` de los ids de la fase 1; se vuelve a validar al recibir.
- Tope ~150 palabras (recorte en el servidor); sin `<>*#` ni HTML.
- Frenos, ruedas, dirección/suspensión o cualquier «No la ruedes»: la explicación **siempre** termina en «Por seguridad,
  no lo dejes así: llévala a un taller…», diga lo que diga el modelo.
- Una consulta a la vez por proceso (cola con espera dentro de los 8 s), tope diario por usuario, caché 7 días por texto
  + candidatos, y si falla o tarda → 204 y la página se queda con la fase 1.
- La caja dice que la escribe una IA local y que puede equivocarse.

## Pruebas y revisión

- 25 pruebas nuevas (`garaje.tests_diagnostico_libre`); suite completa **1213 OK** (una primera corrida tuvo una falla
  de `foro.tests_velocidad` que pasa sola y en la segunda corrida completa: inestable en paralelo, no tocada aquí).
- `revisar-ux` a 1280 y 375 px: sin bloqueantes propios. Arreglado: un gris fuera de la paleta (`#a7aeb0` → `#949b9d`)
  y la jerarquía (solo la primera tarjeta lleva «Buscar taller» en lava). Previos, no tocados: interruptor «De cambios»
  con contraste 3,2:1, borde punteado del buscador de motos, menú con toques < 44 px, aviso «Instala TallerYa» sobre el pie.
- El Browser pane no navegó en esta sesión (servidor propio en conflicto de puerto y navegación rechazada): la revisión
  se hizo con Chrome sin ventana contra el servidor de 8001 (mismo código).

## Pendiente / ideas
- Probar con descripciones reales de usuarios y ampliar `JERGA` con lo que no encuentre (se podría guardar, anónimo,
  qué textos no dieron resultado; hoy no se guarda nada fuera de la sesión).
- Calentar el índice al arrancar waitress (hoy lo paga la primera búsqueda, ~0,1 s).
- El cuadro no aparece en el paso «¿de cambios o automática?» (hace falta la transmisión para elegir el árbol).
