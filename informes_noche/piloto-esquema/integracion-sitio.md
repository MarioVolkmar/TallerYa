# Esquema pedagógico integrado al sitio local (28-nov-2026)

**Listo en el localhost, detrás de un interruptor de la consola (apagado por defecto):** las **23 láminas** terminadas de `motor/` se ven en el sitio, cada una en su página dentro del despiece público de su moto, con el diseño del sitio. Las láminas nuevas que salgan esta noche en `motor/datos/` aparecen solas, sin tocar código. No hay commit.

## Interruptor en la consola (ajuste del usuario, 28-nov noche)
- **Consola › Configuración › «Esquemas interactivos del despiece»** (`esquemas_activo` en `consola/ajustes.py`, mismo patrón que `foro_activo`). **Apagado por defecto** (`settings.ESQUEMAS_ACTIVO`, que no existe: falso).
- **Apagado:** el sitio queda exactamente como antes.
  - `/despiece/<moto>/esquema/…` da 404.
  - No sale la sección «Esquemas interactivos» ni el enlace bajo los dibujos.
  - `despiece.json` no trae `esquema`.
  - En DEBUG no se publica nada.
- **Prendido:** todo lo de abajo. Se corta en un solo lugar: `esquemas.activo()`, que leen `de_linea()` y `lineas()`.
- **Comprobado en el servidor real:** apagado 404/0/0 → prendido 200 / sección / enlace → apagado 404/0/0. Se dejó **apagado**.
- **Para revisar:** `/consola/?seccion=configuracion`, prender el interruptor y abrir `/despiece/yamaha-nmax-155/`. El cambio tarda hasta 10 s, por la caché de ajustes.
- **Pruebas:** `PaginaEsquemaTest` (prendido) e `InterruptorApagadoTest` (apagado: 404, sin sección, listas vacías, apagado por defecto). 12 en `garaje.tests_esquemas`.
- **Suite rápida tras el ajuste:** 1129 OK con `--parallel 1`. En paralelo, una corrida se cortó por un error que el ejecutor no pudo serializar («cannot pickle traceback»), con otras sesiones usando la máquina; en serie no se repite.

## Dónde se ve
| Página | Qué cambió |
|---|---|
| `/despiece/<moto>/esquema/<lámina>/` (**nueva**) | La lámina completa con su motor: armado y desarme, Cómo funciona, Si falla, Cuándo, fichas, 3D y la capa UX v3 (buscar por lo que notas, resumen de una línea, teclado y latido). Encima va la cabecera del sitio: volver, etiqueta, H1, «¿Varado? Talleres y grúas cerca ›» y, al final, «Más esquemas de la moto». |
| `/despiece/<moto>/` | Sección nueva, **«Esquemas interactivos»**, con una tarjeta por lámina. Si una moto tuviera láminas pero no despiece dibujado, la página también existe y muestra solo los esquemas. |
| `/despiece/<moto>/<sistema>/` | Si el dibujo es de la misma figura del catálogo, sale un enlace bajo el dibujo: «Ver el esquema interactivo…». Funciona en las 10 láminas dibujadas de la NMAX. |
| Garaje: visor «Piezas y repuestos» (`/garaje/<id>/`) | Las láminas con esquema traen la URL en `despiece.json` y el visor muestra un enlace bajo el resumen: «Esquema interactivo: armado y cómo funciona ›». Comprobado en el JSON de la moto 3: 10 láminas con enlace. No lo vi en pantalla porque el panel tiene abierta la sesión de otra cuenta y no la toqué. |

Motos con láminas: NMAX 155 (11), CB 125F (5), NKD 125 (3), Boxer CT100 (2), Crypton FI 115 (2, la horquilla llegó esta noche y salió sola) y Apache RTR 160 (1).

## Cómo funciona (para sumar láminas sin tocar código)
- **`garaje/esquemas.py`**:
  - `publicar()` copia al sitio, en `garaje/static/garaje/esquemas/`, el motor (`esquema.js`, `esquema3d.js` y `piezas-comunes.js`) y la capa v3 (`prototipo-v3/prototipo.*` pasa a llamarse `esquema-v3.*`).
  - El CSS va **acotado a `.esq-sitio`**: un acotador propio antepone el prefijo a cada selector y convierte `:root`, `html` y `body` en el prefijo, para que el motor no pise el sitio ni el sitio el motor.
  - También copia `datos/<lámina>.json` (sin «Prototipo local»), su `-arte.js` y escribe `indice.json`.
- **Qué lámina entra:** los `datos/*.json` que no son copias (`.antes`, `.esqueleto`, `.hallazgos`, `-v1`, `_…`), que tienen arte, `figura` e `intervalos` y no traen `"publicar": false`.
  - Si dos son de la misma figura de la misma moto, va la de nombre más corto. Por eso `nkd-freno-estilo` queda fuera.
  - La moto se reconoce porque `intervalos` del JSON es igual a `intervalos.slug_linea(linea)`.
  - El servicio de «Talleres» sale del sistema (frenos, suspensión, aceite, eléctrico, sincronización) o del campo `"servicio"` del JSON.
- **En DEBUG** se publica sola: al abrir una página del despiece, si algún archivo de `motor/` es más nuevo que el índice. Así lo que la otra sesión produzca esta noche sale solo en el 8001.
- **A mano o en producción:** `venv/Scripts/python.exe manage.py publicar_esquemas`. Lista lo publicado.
- Para ocultar una lámina: `"publicar": false` en su JSON.
- **Carga:** la página trae los scripts con `defer` y precarga el JSON (`preload as=fetch`). `garaje/static/garaje/js/esquema_sitio.js` llama a `Esquema.iniciar` y marca `#despiece.despiece-listo`, la misma señal del visor que usan las mediciones. three.js sale del vendor local (`ESQ_THREE_URL`).

## Archivos
- **Nuevos:**
  - `garaje/esquemas.py` y `garaje/management/commands/publicar_esquemas.py`
  - `garaje/templates/garaje/despiece_publico/esquema.html` y `garaje/static/garaje/js/esquema_sitio.js`
  - `garaje/tests_esquemas.py` (7 pruebas)
  - `garaje/static/garaje/esquemas/`: generado, **1,7 MB**; va al repo para desplegar
- **Tocados:**
  - `garaje/despiece_publico.py`: vista `esquema`; `moto` acepta motos solo con esquemas; `sistema` pasa `esquema`; `figura` en las láminas públicas
  - `garaje/urls.py`
  - `garaje/views.py`: en `despiece_json`, el bloque «Láminas con esquema…» y el import de `slugify`
  - `garaje/static/garaje/js/despiece.js`: enlace del visor
  - Plantillas `moto.html` y `sistema.html`
  - `talleres/static/talleres/css/secciones/garaje.css`: bloque «Esquema pedagógico en el despiece público»
  - `.claude/launch.json`: preview `tallerya-esquema` en el puerto 8026 con `--noreload`, porque el 8024 de medir lo tenía otra sesión
- **Ojo:** `git status` muestra cambios en `despiece_fichas.py`, `despiece_glosario.py`, `despiece_guia_mecanica.py` y `diagnostico.py` que **no son de esta sesión**.

## Pruebas
- Focalizadas: `garaje.tests_esquemas` y `garaje.tests_despiece_publico`, 12 OK. Cubren el acotador de CSS, qué se publica y qué no, la limpieza de textos, la página de la lámina, el 404, la moto solo con esquemas y `de_figura`.
- Suite rápida: **1124 pruebas OK** en 76 s.
- Las 23 páginas responden 200 y en Chrome sin ventana (375 px) todas pintan el esquema: entre 0,6 y 1,4 s en caliente; las primeras, en frío, hasta 5 s.

## revisar-ux (1280 y 375 px)
| Prioridad | Dónde | Problema | Arreglo |
|---|---|---|---|
| Bloqueante (arreglado) | Esquema · hoja inferior en el celular | La hoja de la pieza quedaba bajo la barra inferior del sitio | `bottom: var(--alto-barra)` cuando `body.con-barra-inferior`; el cuerpo de la hoja abierta descuenta la barra |
| Importante (arreglado) | Esquema · hoja inferior | Chispa (el chat flotante) se montaba sobre «Ver ficha» | Chispa se oculta mientras la hoja está abierta (`:has`, solo < 960 px) |
| Importante (arreglado) | Esquema · aviso de la lámina | Borde punteado (preferencia: nada punteado) | Borde sólido en el sitio |
| Arreglado | Esquema · cabecera | El motor traía su propia cinta, su H1 y su «¿Varado?» | Ocultos: la cabecera la pone la plantilla (un solo H1) |
| Arreglado | Tarjetas de esquema | El conteo de piezas excluía las internas (NKD: 7 en vez de 12) | Cuenta también las ocultas en el armado |
| Ruido del sitio (sin tocar) | Pie y barra | Enlaces del pie con toque < 44 y el contador de la campanita | Ya conocido |

Sin scroll horizontal ni hallazgos propios a 1280 ni a 375. Las cuatro páginas quedaron limpias: esquema, moto con despiece, moto solo con esquemas y sistema.

**Estilos nuevos:** `.dp-esquema` (tarjeta de texto, como `.dp-lamina` sin imagen) y `.dp-esq-enlace` / `.dp-esq-varado` (enlace mostaza discreto, el mismo de la propuesta v3). Están justificados porque ningún componente cubría una tarjeta sin imagen. Falta sumarlos a `.claude/skills/revisar-ux/anexo-guia.md` (pendiente abajo).

## Velocidad (optimizar-velocidad, celular 375 px, CPU ×4, 4G; servidor 8026 sin autorrecarga)
| Página | Medida | Antes | Después | Meta / tope |
|---|---|---|---|---|
| `/despiece/yamaha-nmax-155/` | ms del servidor | 65 | 46 | ≤ 150 / 300 ✓ |
| | HTML gzip | 9,8 KB | 10,2 KB | ✓ |
| | FCP / LCP (fría) | 2,19 / 3,30 s | 1,85 / 1,85 s | sin regresión ✓ |
| `/…/esquema/bombas-de-freno/` (nueva, 49 piezas) | ms del servidor | — | 29 | ✓ |
| | FCP / LCP (fría) | — | 2,14 / 2,14 s | ✓ |
| | esquema visible (tibia) | — | 2,3 s | ≤ 3,0 ✓ |
| | tarea más larga (fría) | — | **2,7 s** | ✗ |
| `/…/esquema/freno-delantero/` | FCP / LCP (fría) | — | 2,26 / 2,26 s | ✓ |
| | tarea más larga (fría) | — | 2,1 s | ✗ |
| | JS / JSON / CSS br | — | 67 / 11 / 86 KB | 250 / 40 / 60 |

- **La tarea larga es `Esquema.iniciar`:** el motor arma todo el SVG y las fichas de una vez. Es la misma en las páginas sueltas del piloto. Se arregla en el motor (sesión de láminas), no en la integración: pintar primero el armado y diferir fichas y Cómo funciona con `requestIdleCallback`.
- **CSS 86 KB br > tope 60:** viene de antes. `tallerya.css` (52) y `garaje.css` (19) ya pasan solos; el esquema suma 8 KB (motor 7, v3 1).

## Cómo desplegarlo en tallerya.co (cuando el usuario lo decida)
1. `venv/Scripts/python.exe manage.py publicar_esquemas`, para que la carpeta quede al día con la última lámina.
2. Commit de los archivos de esta sesión, incluida `garaje/static/garaje/esquemas/`. **No** subir `motor/` si se quiere mantener local: el sitio no lo necesita.
3. En producción (`C:\dev\TallerYa-produccion`, ver memoria «Despliegue pendiente»):
   - `git pull`
   - `manage.py collectstatic --noinput`: WhiteNoise pone hash y .br también a los JSON
   - reiniciar
   - Sin migraciones.
4. Prender el interruptor en la consola de producción y probar `/despiece/yamaha-nmax-155/` → «Esquemas interactivos» → una lámina, a 375 px.
5. En producción no se publica solo (DEBUG=False): cada lámina nueva pide el paso 1 y un nuevo despliegue.

## Pendientes
- Sumar `.dp-esquema` y `.dp-esq-enlace` a `anexo-guia.md` de revisar-ux y a su respaldo.
- Diferir partes de `Esquema.iniciar` en el motor por la tarea larga (sesión de láminas).
- Ver a mano el enlace del visor del garaje con una sesión propia (solo se comprobó por el JSON).
- La integración profunda de la muestra `integrado-v3.html`, con el esquema dentro del visor del garaje en vez de la lámina y el estado del plan en la ficha, queda para después: hoy el visor enlaza a la página del esquema.
- Capturas en `capturas-integracion/`:
  - `esquema-1280.jpg`: fig. 26 a 1280.
  - `esquema-375-hoja.jpg`: hoja inferior sobre la barra, tomada **antes** de ocultar Chispa.
  - Se usaron 3 capturas, una más que la meta de la skill.
