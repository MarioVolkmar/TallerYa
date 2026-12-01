# Garaje: la lámina «Cómo funciona» dentro del diagrama (propuesta, 29-nov)

**Aplicada la opción 2 el 29-nov (aprobada), sin commit.** Lo que sigue a «Estado actual» es la propuesta original.

## Aplicado
- Cruce único en `esquemas.py` (`codigo_figura`, `coincide`, `de_figura`): garaje, páginas de sistema y pieza y miniaturas. La caché pública pasa a `despiece_publico3`.
- `apache-clutch.json` → `tvs_apache_rtr_160_4v`, republicado (63 láminas).
- Botón «▶ Cómo funciona» en la esquina superior izquierda del dibujo (ajuste del usuario: antes iba en la cabecera), ventana (`despiece.js`, `?ventana=1` con `esquema_ventana.html` y `.js`, includes `_esquema_*`), ▶ en los sistemas con lámina, «Todos los esquemas (N)» y franja quitada.

## Verificación
- Focalizadas 41 y suite rápida 1237: OK.
- NKD (`/garaje/49/`): cierra con Atrás, Esc y ✕, queda el mismo conjunto, scroll y foco; enlaces del sitio con `_top`; sin errores de consola.
- UX 1280 y 375 px: sin desbordes ni hallazgos en lo nuevo. Dentro de la lámina a 375 el script marca texto bajo el dibujo fijo al desplazar (motor, no cambió). Tras moverlo, a 1280 px los dos selectores vuelven a una sola fila.

## Velocidad (`/garaje/40/`, 375 px, 4G, segundos)
| Medida | Antes fría | Después fría (2 corridas) |
|---|---|---|
| FCP | 4,7 | 7,2 · 7,0 |
| LCP | 5,6 | 7,6 · 7,6 |
| Esquema visible | 13,0 | 16,9 · 26,9 |
| Servidor, HTML (ms) | 865 | 1241 |
| Consultas HTML / JSON | 39 / 14 | 39 / 14 |
| HTML / JSON gzip (KB) | 33,5 / 16,4 | 33,5 / 16,5 |

Peso y consultas no cambian y la carga inicial no pide nada nuevo. Los tiempos «después» no son concluyentes (TTFB de 2,3 a 4,5–7,7 s y corridas que difieren más de 30 %, probablemente por carga de la máquina, no comprobado). La repetición fue denegada por el clasificador de permisos y no se reintentó: **falta repetir con la máquina libre**.

## Estado actual
- Franja grande `.dp-funciona` encima del despiece (`garaje/templates/garaje/moto.html:442-447`). Lleva al despiece público de la moto (`#como-funciona`), o sea que no abre la lámina del conjunto que se está viendo.
- **Ya existe un segundo acceso**: «Ver cómo funciona ›» bajo el título del diagrama (`despiece.js:409-423`, datos en `views.py:729-734`). Sale solo cuando coincide el número de figura, así que en AKT, Hunk 150 y CB 125F nunca aparece.

```
HOY
┌ CÓMO FUNCIONA TU NKD 125 ·····························  Ver esquemas › ┐   ← franja
┌ SISTEMAS ┐┌ FRENO DELANTERO          [Dibujo|Plano] [Mant.|Todas] ┐┌ PIEZA 6 ┐
│          ││ (Ver cómo funciona ›)  ← ausente en NKD               ││         │
```

## Cruce conjunto ↔ lámina (base local: 16 motos, 63 láminas)
| Caso | Láminas | Detalle |
|---|---|---|
| Cruza bien hoy | 47 | número de figura igual (Yamaha, Bajaj, TVS Sport, Victory) |
| No cruza por numeración | 12 | NKD E4, F5, F8 · CR4 F6, F7 · Hunk 150 F8 · CB 125F E1-2, E6-1, F8, F10, F13-1, F22-1 |
| Sin conjunto en el despiece | 3 | NMAX fig. 5 (bomba de agua) · Crypton fig. 8 (cárter) y 14 (leva de cambio) |
| **Cruza mal** | 1 | ver abajo |

**Regla para las 12:** la base guarda 205, 104, 213…, pero `Lamina.titulo` empieza con el código del catálogo (`F-5 …`, `E-6-1 CLUTCH…`, `F-13-1 …`). Un conjunto cruza si la figura de la lámina es igual a `str(figura)` **o** a ese código sin el primer guion (`F-13-1` → `F13-1`), con coincidencia exacta. Revisados los 12 contra la base: todos resuelven, sin tabla a mano ni cambiar datos. Debe ser una sola función en `esquemas.py`, usada por el garaje y por las páginas públicas de sistema y pieza (`despiece_publico.py:230` y `:265` tienen el mismo fallo).

**Error aparte:** `apache-clutch` es la fig. 8 del catálogo **4V**, pero su JSON dice `intervalos: tvs_apache_rtr_160` (la 2V). En la 2V la fig. 8 es la caja del filtro de aire: hoy ese conjunto ofrece la lámina del clutch. Arreglo: poner `tvs_apache_rtr_160_4v` en el JSON fuente y volver a publicar.

## Opciones
En las tres el nombre es «Cómo funciona», no «Ver guía»: «guía» ya nombra la guía de mantenimiento por pieza.

### 1. Pestaña «Piezas | Cómo funciona» dentro del diagrama
- A favor: es la idea original; no se sale de la página; se entiende que es otra vista del mismo conjunto.
- En contra: la lámina trae su propia lista de piezas, fichas y pestañas, y quedaría duplicada junto a la columna derecha; en el centro (~1.000 px) va apretada, así que habría que ocultar la ficha y ensanchar. El motor no se puede insertar directo: usa ids globales (incluido `despiece`, que choca con la sección del garaje), escucha teclado y `resize` en todo el documento y no se puede reiniciar. Exige iframe.
- Esfuerzo: alto.

### 2. Botón en la cabecera que abre la lámina en una ventana (recomendada)
```
┌ SISTEMAS ──────┐┌ FRENO DELANTERO     [▶ Cómo funciona] [Dibujo|Plano] [Mant.|Todas] ┐
│ ● Freno del. ▶ ││ Dibujo TallerYa · 18 piezas · 4 de mantenimiento                   │
│ ○ Culata       ││                                                                    │
│ ○ Rueda tras. ▶│
│ Todos los      │      Ventana: ┌ Freno delantero · NKD 125                  [✕] ┐
│ esquemas (3) › │               │ lámina completa (iframe, casi pantalla entera) │
└────────────────┘               └────────────────────────────────────────────────┘
```
- A favor: discreta; la lámina se ve a todo el ancho (pantalla completa en celular); al cerrar se vuelve a la misma pieza; nada pesado carga hasta tocar el botón (motor ~200 KB sin comprimir más los datos, hasta ~85 KB).
- En contra: hay que crear una vista «incrustada» sin menú ni pie (`?ventana=1`) con `xframe_options_sameorigin` (la CSP ya lo admite en ese caso), hacer que Atrás cierre la ventana y que los enlaces de la lámina (talleres, emergencias) abran fuera de ella.
- Esfuerzo: medio.

### 3. Botón que navega a la página de la lámina (lo mínimo)
Mismo boceto, sin ventana: se corrige el cruce, se compacta el botón que ya existe y se pone la marca ▶.
- A favor: casi todo está hecho; «Volver» ya regresa al garaje (`volver()` por referer); sin cambios de seguridad.
- En contra: saca a la persona del despiece y no verifiqué que al volver quede el mismo conjunto elegido.
- Esfuerzo: bajo.

La marca ▶ en «Sistemas» es un complemento, no una opción sola: indica cuáles tienen lámina, pero como botón propio quedaría anidado dentro del botón del sistema y en celular (fila horizontal) sería un toque muy pequeño. Va solo como indicador, con texto para lector de pantalla.

## Sin lámina
- Conjunto sin lámina: no sale botón ni ▶, y no queda hueco ni aviso de «próximamente».
- Al cambiar de sistema con la ventana cerrada, el botón aparece o desaparece.
- Moto sin ninguna lámina, o interruptor `esquemas_activo` apagado: no hay nada nuevo en pantalla.
- Láminas sin conjunto (NMAX bomba de agua; Crypton cárter y leva): se alcanzan desde «Todos los esquemas (N) ›», al pie de «Sistemas» (en celular, bajo el diagrama).

## Qué se quita
- La franja de `moto.html:442-447`; `url_funciona` (`views.py:707`) pasa al enlace «Todos los esquemas».
- El estilo `.dp-funciona` se queda: lo usan las páginas públicas.

## Recomendación
**Opción 2**, en dos pasos que se pueden entregar por separado:
1. Cruce corregido, Apache 4V, quitar la franja, botón compacto, ▶ y «Todos los esquemas» (esto ya es la opción 3 y sirve solo).
2. Cambiar la navegación por la ventana.

La pestaña (opción 1) solo valdría la pena si las láminas tuvieran un modo compacto sin lista ni fichas propias.

## Para verificar al aplicar
Prueba del cruce (numérico, `E-6-1`, sin lámina), `revisar-ux` a 1280 y 375 px y, con la ventana, medir que la carga del garaje no cambie. No hice captura propia: el panel del navegador mostraba «Sin conexión»; me basé en tu captura y en el código.
