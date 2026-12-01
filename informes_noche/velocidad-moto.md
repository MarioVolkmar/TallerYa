# Velocidad del detalle de la moto · 29-nov-2026 (rama piloto, local, sin commit ni despliegue)

## Resumen
- **El 3D de la ficha queda listo 5 a 6 s antes** en celular con 4G: NMAX 16,3 → **10,5 s**; Raider (Tripo) 16,6 → **11,4 s** (medianas de 8 corridas intercaladas).
- Causa: el 3D arrancaba tarde porque primero se armaba el despiece (que está mucho más abajo), y el modelo se pedía cuando todo lo demás ya había bajado.
- Costo: el esquema del despiece (abajo) queda listo ~3-5 s después. Si la persona baja antes, se arma al acercarse (0,4 s en la prueba).
- El servidor **no** es el problema: 21 a 132 ms por página.
- Suite completa: **1274 pruebas OK** (antes de la segunda ronda, que solo cambió `moto3d.js`).
- Segunda ronda: la mayor congelación tras aparecer el 3D bajó a la mitad (ver abajo).

## Cómo se midió
375 px, CPU ×4, 4G (150 ms, 9 Mbps), Chrome sin ventana, carga fría, servidor propio sin recarga en el puerto 8026 (el 8024 lo usaba otra sesión). Cuentas de prueba locales: NMAX `/garaje/39/`, Raider `/garaje/43/`.
- **La carga de la CPU no se pudo leer** (el permiso fue denegado). Había otras sesiones abiertas y la primera tanda salió muy ruidosa: la portada dio 3,9 s de FCP y, una hora después y sin cambios, 2,0 s. Por eso la comparación de la moto se hizo **intercalada (antes, después, después, antes…)**.
- El servidor de desarrollo entrega CSS, JS y GLB **sin comprimir** (~2,5 veces más bytes que producción): en producción los tiempos de red deben ser mejores. No se midió contra producción.

## Antes y después: ficha de la moto (mediana [mín–máx], s, n=8)
| Medida | NMAX antes | NMAX después | Raider antes | Raider después |
|---|---|---|---|---|
| FCP | 3,5 [2,9–6,1] | 3,0 [2,5–3,7] | 2,8 [2,5–5,1] | 2,9 [2,4–3,9] |
| LCP | 4,0 [3,3–15,2] | 3,5 [2,9–4,1] | 4,2 [2,9–6,4] | 3,2 [2,7–4,2] |
| **3D listo** (tope 20) | 16,3 [13,5–18,9] | **10,5 [9,0–15,4]** | 16,6 [10,2–21,6] | **11,4 [9,4–16,9]** |
| Carga completa | 6,6 | 5,5 | 6,4 | 5,1 |
| Tarea larga máx. (tope 1,0) ✗ | 1,7 | 1,8 | 1,5 | 1,9 |
| Suma de tareas largas (tope 8) | 8,3 | 7,2 | 8,3 | 9,3 |
| Esquema listo, sin bajar (≈) | 9,6 | 12,1 | 9,0 | 13,8 |

Las tareas largas **no mejoraron** (diferencias dentro del ruido; en la Raider, algo peores).

Una primera versión del cambio no ganaba nada (el despiece se armaba durante la compilación del 3D); se corrigió antes de esta tabla.

## Páginas principales (mediana de 3, s; no se tocó su carga)
| Página | FCP 1.ª tanda (ruidosa) | FCP 2.ª tanda | LCP 2.ª | Tarea larga máx. 2.ª | ms servidor | consultas |
|---|---|---|---|---|---|---|
| Portada `/` | 3,9 | 2,0 | 2,0 | **1,5** ✗ | 51 | 15 |
| `/talleres/` | 2,8 | 1,8 | 2,0 | 0,8 | 45 | 10 |
| `/diagnostico/` | 3,4 | 1,6 | 1,6 | 0,1 | 21 | 1 |
| `/despiece/` | 2,7 | 1,5 | 1,6 | 0,1 | 24 | 1 |
| `/despiece/yamaha-nmax-155/` | 3,5 | 2,4 | 2,6 | 0,1 | 86 | 2 |
| Esquema (cilindro y culata) | — | 2,6 | 2,6 | **1,6** ✗ (esquema visible ~5,9) | — | — |
| `/motos/` (otra sesión lo está rehaciendo) | 3,3 | 2,1 | 2,1 | 0,3 | 104 | 3 |
| `/garaje/` | 2,9 | 1,7 | 1,7 | 0,4 | 48 | 13 |
| Ficha de moto (HTML) | | | | | 124–132 | **39** ✗ (tope 35, 0 repetidas) |

Todas cumplen FCP ≤ 3,0 y LCP ≤ 4,0 en la tanda tranquila.

## Pesos de la ficha (brotli, `pesos.py`)
| Tipo | NMAX | Raider | Tope |
|---|---|---|---|
| GLB | **671** | **579** | 500 (`pesos.py`; el anexo de la skill dice 600) |
| JS (three.js 132) | 295 | 295 | 350 ✓ |
| CSS sin minificar (`tallerya.css` 52) | **85** | **85** | 60 |
| `despiece.json` | 33 | 28 | 40 ✓ |

Portada, talleres y diagnóstico: CSS 70–79 KB (tope 60); fotos de `/talleres/` 248 KB (tope 150).
El buscador semántico (118 MB) **no se baja en la ficha ni al cargar el diagnóstico**: solo al tocar el cuadro de «Describe la falla», con el interruptor encendido.

## Cambios aplicados (sin commit)
| Archivo (`garaje/static/garaje/js/`) | Cambio |
|---|---|
| `moto3d-carga.js` | El 3D arranca al terminar de leerse la página (ya no espera al despiece); pide el modelo a la vez que los módulos; precarga `glb.js` |
| `moto3d/glb.js` | `adelantarGlb()`: descarga adelantada con prioridad baja, usada luego por el cargador. La geometría y el modelo no cambian |
| `moto3d.js` | Una línea: evento `moto3d-pintado` cuando el 3D ya se ve |
| `despiece.js` | Con 3D, el esquema se arma cuando el 3D ya se pintó, al acercarse al bajar, o a los 25 s de respaldo. Las guías (310 KB) solo se piden al llegar al despiece. Sin 3D, igual que antes |
| `diag_libre.js` | En pantallas táctiles sin dato de la red (iPhone) ya no baja el modelo de 118 MB: busca el servidor. **Efecto: iPhone y iPad nunca usan el buscador en el equipo, ni con wifi** |

Comprobado en Chrome sin ventana a 375 px: ficha NMAX (3D, Personalizar, esquema con 30 piezas, guías al bajar), bajar antes de que cargue el 3D, y `/garaje/43/vista-3d/`: sin errores en consola. No hay cambios visuales; no se corrió `revisar-ux`. El cambio de `diag_libre.js` no se probó en un teléfono real. En esas mismas capturas se ve el aviso «Instala TallerYa» y la mascota tapando parte del visor (no es de esta tarea).

## Segunda ronda: la congelación después de aparecer el 3D
La traza mostró la peor tarea larga **después** de «3D listo» (no entraba en la tabla de arriba): el cálculo de las líneas de Rayos X (`EdgesGeometry`), 2-3 s de cálculo en un solo bloque. En `moto3d.js` ahora se calcula por tandas de ~50 ms (`calcularAristas`) y las líneas aparecen cuando están todas. No cambia la geometría ni el aspecto.

| Mediana de 5 intercaladas, s | NMAX antes | NMAX después | Raider antes | Raider después |
|---|---|---|---|---|
| **Tarea larga máx. después de 3D listo** | 2,28 | **1,15** | 2,71 | **1,42** |
| Suma de tareas largas después | 7,7 | 7,7 | 7,2 | 8,1 |
| Tarea larga máx. de toda la carga | 2,39 | 2,25 | 2,71 | 2,42 |
| 3D listo | 20,8 | 20,0 | 18,2 | 18,9 |

El equipo estaba bastante más lento en esta tanda (3D listo ~20 s contra ~11 de la anterior): sirve la comparación, no los valores absolutos. El trabajo total no baja, solo se reparte; una sola malla grande aún ocupa ~1 s (sigue sobre el tope).

Lo que queda en las tareas largas (perfil de CPU): espera de la GPU al crear el contexto y enlazar shaders (`getUniforms`, 0,8-1,7 s y el tiempo nativo), armado de la moto genérica antes de montar el GLB y primer layout.

### No aplicado (necesita decisión o es de más riesgo)
- **Visor solo al tocar:** en celular el visor ya está en la primera pantalla, así que «cargar al verlo» no ahorra nada; «al tocar» cambia lo que la persona ve al entrar.
- **Imagen fija mientras carga:** hay que generar una captura por cada moto (y no sigue el color elegido).
- **Saltarse el armado genérico en modelos de Tripo:** posiblemente lo que más ganaría, pero `montarGlb` usa esa moto para piezas, placa y Personalizar.
- **Dividir el JS:** `construir.js` (40 KB br) solo se puede separar junto con lo anterior.
- **Aligerar el GLB:** sin tocar la geometría de Tripo solo queda meshopt (falta el decodificador).

## Pendiente, por ganancia ÷ esfuerzo (propuestas, no aplicadas)
| # | Propuesta | Ganancia estimada | Esfuerzo / riesgo |
|---|---|---|---|
| 1 | Partir el armado del 3D en tareas más cortas y compilar shaders sin bloquear (tarea larga 1,5–1,9 s; el armado y la compilación son ~5 s de los 10) | 1–3 s y menos congelones | M, sesión del 3D |
| 2 | Imagen fija de la moto mientras carga el 3D (o «tocar para ver en 3D» en celular) | LCP real de la moto ~3 s; evita 600–700 KB si no se toca | M; decisión de producto |
| 3 | meshopt en los GLB (falta el decodificador en el visor) | ~200–300 KB por moto, 0,2–0,3 s en 4G | M, riesgo medio; revisar los 30 modelos |
| 4 | NMAX: bajar su GLB de 671 a unos 580 KB br, como las demás | ~0,1 s | S, toca el modelo de Tripo: pedir permiso |
| 5 | Portada: 1,5 s de tarea larga, casi todo el primer layout (la traza lo atribuye a `controles.js`, que lee `innerWidth`). Probar `content-visibility:auto` en las secciones de abajo y diferir esa lectura | hasta ~1 s de bloqueo | S, requiere `revisar-ux` |
| 6 | Seguir partiendo `tallerya.css` por sección | 0,1–0,2 s en todas las páginas | M |
| 7 | Reducir las fotos de talleres ya subidas (comando de una vez); `icon-192.png` (20 KB en cada página) | ~150 KB en `/talleres/` | S |
| 8 | Fuentes propias en vez de Google Fonts | menos variación del LCP | S |
| 9 | Ficha de moto: bajar de 39 a ≤35 consultas | pocos ms | S, poco valor |
| 10 | Esquema pedagógico: 4 s de tareas largas al abrir | ~1 s | M, sesión de esquemas |
