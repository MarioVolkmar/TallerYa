# Velocidad · 28-nov-2026 (rama piloto, local, sin commit ni despliegue)

## Resumen
- Con la máquina en reposo, **todas las páginas medidas cumplen el tope** (FCP ≤ 3,0 s y LCP ≤ 4,0 s) y el 3D queda listo en 10,0 s (tope 20).
- Los números altos de antes eran **ruido de CPU**, no el sitio.
- Apliqué dos mejoras de bajo riesgo (fotos de talleres y caché de los modelos 3D). **Ninguna cambia los tiempos de la tabla**: actúan al subir fotos y en producción.

## Cómo se midió
375 px, CPU ×4, 4G (150 ms, 9 Mbps), servidor `tallerya-medir` (8024, sin recarga), 3 rondas, mediana [mín–máx].
- **Ronda 1, CPU ocupada** por otras sesiones: 5–100 % (varias muestras entre 93 y 100 %).
- **Ronda 2, CPU en reposo**: 2–12 %. Es la referencia buena.

Entre ambas rondas el código de las páginas es el mismo: **la diferencia no es mejora**.

## Antes y después (carga fría, segundos)
| Página | FCP ronda 1 | LCP ronda 1 | FCP ronda 2 | LCP ronda 2 |
|---|---|---|---|---|
| Portada `/` | 3,7 [1,8–4,0] | 3,7 [1,8–4,0] | **1,4** [1,4–2,1] | **1,4** [1,4–2,1] |
| `/talleres/` | 4,0 [2,6–5,0] | 4,1 [2,8–14,9] | **1,5** [1,5–1,9] | **1,9** [1,9–3,2] |
| Ficha de taller | 3,5 [1,9–9,9] | 4,8 [4,0–17,0] | **1,5** [1,4–1,9] | **2,8** [2,5–3,4] |
| `/motos/` | 3,9 [1,9–4,5] | 4,9 [2,0–5,3] | **1,4** [1,4–1,5] | **1,5** [1,4–1,6] |
| `/motos/tvs-raider-125/` | 1,9 [1,5–2,7] | 2,0 [1,5–2,7] | 2,1 [1,4–2,8] | 4,2 ¹ (repetida: 1,6–2,2) |
| `/mecanicos/` | 1,4 [1,4–2,1] | 2,1 [1,4–2,5] | **1,4** [1,4–2,5] | **2,0** [1,4–2,5] |
| `/garaje/` | 1,9 [1,8–2,6] | 2,8 [1,8–3,1] | **2,0** [1,8–2,2] | **2,0** [1,8–2,6] |
| Moto con 3D `/garaje/80/` | 2,6 [2,3–3,5] | 2,9 [2,8–4,7] | **2,3** [2,2–2,3] | **2,8** [2,6–2,8] |
| · 3D listo | 13,8 [9,5–25,6] | | **10,0** [10,0–11,8] | |
| · tarea larga máx. | 1,6 [0,9–2,8] | | **0,7** [0,7–1,2] | |
| `/mi-negocio/` | 4,3 [2,5–5,1] | 4,9 [2,5–6,8] | **1,4** | **1,4** |

¹ Tres cargas seguidas dieron 4,2 y otras tres, minutos después, 1,6–2,2. Causa probable (no confirmada): las fuentes de Google llegando tarde y repintando el título.

Servidor: 7–61 ms por página. Consultas sobre lo deseable: `/garaje/80/` 39 (tope 35), `/mi-negocio/` 26 (meta 20, 2 repetidas). A esos tiempos no pesan.

## Pesos (brotli; CSS y JS sin minificar, en producción bajan)
| Medida | Valor | Tope |
|---|---|---|
| CSS moto / garaje | 83 / 78 KB | 60 |
| JS con 3D | 295 KB | 350 ✓ |
| GLB Raider | 954 KB bruto · 578 br | 600 ✓ (por poco) |

## Mejoras aplicadas
| Cambio | Efecto medido | Archivos |
|---|---|---|
| Portada y galería de taller se reducen al subirlas: máx. 1280 px, JPEG 80 (WEBP si hay transparencia), enderezadas y **sin EXIF** (se iba la ubicación del celular). Las livianas quedan igual. | 3.286 → 113 KB · 1.105 → 118 KB · 1.298 → 125 KB (4000×3000). A 9 Mbps, la primera pasa de ~2,9 s a ~0,1 s | `talleres/subidas.py`, `talleres/apps.py` |
| Los `.glb` del visor quedan 30 días en la caché del celular (ya llevan `?v=`). Antes se revalidaban y tras un despliegue podían bajarse de nuevo. | Solo producción; **probado en prueba unitaria, no contra un servidor con DEBUG=0** | `config/settings.py` |

Pruebas nuevas: `talleres/tests_velocidad_fotos.py` (5).

**Ojo:**
- Las fotos **ya subidas** en producción no se reescriben.
- Si se reemplaza un GLB, hay que subir su `?v=` en `moto3d/glb.js` (regla que ya existía); si no, el celular guarda el viejo un mes.

## Suite completa
`manage.py test -v 1`: **1185 pruebas OK** (70 s, código de salida 0).

## Pendiente, por impacto ÷ esfuerzo
1. **Moto: `despiece.json` se pide dos veces** (con y sin `?guias=1`; ~66 KB br y 434 KB que el celular procesa). Es del despiece, no se tocó. Esfuerzo S.
2. **Fuentes propias** (Archivo y Oswald en `static`, sin Google Fonts): quitaría la variación del LCP en títulos. Pide descargar los archivos. S.
3. **3D**: empezar a bajar el GLB junto con los módulos (estimado ≤ 1 s de 10) y partir la tarea larga del armado (llegó a 1,2 s; tope 1,0). Archivos de la sesión 3D. M.
4. **Reducir las fotos ya publicadas** (comando de una sola vez) y las de proveedores y servicios de la moto. S.
5. **CSS base** (`tallerya.css`, 52 KB br): seguir repartiendo por sección. M.
