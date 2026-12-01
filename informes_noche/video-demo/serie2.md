# Serie 2: videos verticales dinámicos

1080×1920 · máx. 7 MB · voz es-CO-SalomeNeural (+18 %) · música electrónica propia a 120 bpm (sin derechos de terceros) ·
cortes cada 2-3 s al ritmo, zoom y paneo, toques visibles, scroll real, titular animado y subtítulo con la palabra resaltada.
Generador: `herramientas/video_demo/serie2.py` (`--video 1,2` captura y monta; `--montar` solo monta). Salida: `serie2/`.

## 1. Moteros (`01-moteros.mp4`)
| Voz / subtítulo | Titular | En pantalla |
|---|---|---|
| ¿Tu moto, al día? | gancho | texto a golpes |
| En tu garaje ves todas tus motos. | TU GARAJE | garaje, scroll |
| Cada una avisa qué le falta. | QUÉ LE FALTA | zoom y toque en la moto |
| Mira tu moto en 3D. | TU MOTO EN 3D | visor 3D |
| El plan te dice qué toca ya. | PLAN DE MANTENIMIENTO | agenda de mantenimiento |
| Y cuánto falta para el aceite. | SIN SORPRESAS | zoom al aceite |
| Todo queda en la hoja de vida. | HOJA DE VIDA | scroll a servicios |
| Con servicios verificados por el taller. | VERIFICADO | filtro «Verificados» |
| ¿Necesitas taller? Búscalo por barrio. | BUSCA TALLER | escribe y busca |
| Compara reseñas y precios. | RESEÑAS REALES | resultados |
| Y pide tu cita en un toque. | PIDE TU CITA | ficha → Pedir cita |
| Los trámites también: pide tu SOAT. | SOAT SIN FILAS | trámites |
| Gratis, en tallerya.co. | cierre | logo + tallerya.co |

## 2. Talleres (`02-talleres.mp4`)
Gancho «¿Todavía en cuaderno?» → Mi día (semana) → agenda → anotar cita → citas en línea → confirmar en un toque →
motos en el taller → marcar lista y avisar → recordatorios → «que vuelvan» → registro gratis → marcar servicios y enviar →
cierre «Registra tu taller gratis · tallerya.co».

## 3. Mecánicos a domicilio (`03-mecanicos-domicilio.mp4`)
Gancho «¿Mecánico a domicilio?» → solicitudes → confirmar → Mi día → anotar visita → moto, fecha y hora → agenda →
empezar trabajo → lista y avisado → ficha pública → registro gratis → zonas y trabajos → cierre «Más visitas, menos desorden».

## 4. Publicitario (`04-publicidad.mp4`, 20-30 s)
Gancho «¿Te varaste?» (primeros 2 s) → grúas → talleres con reseñas → pedir cita → moto en 3D → mantenimiento →
«¿Tienes taller?» Mi día → a domicilio → cierre «Tu moto y tu taller, en un solo lugar · tallerya.co».

## Notas
- Solo localhost con cuentas @prueba.com. En la grabación (no en la base ni en el código) se muestran nombres amables
  («Andrés Mejía», «Mi Aerox», «Jhon Fredy») y se ocultan el asistente flotante y el aviso de notificaciones.
- No se reinician los datos demo (otra sesión usa la base). Los videos 2 y 3 sí confirman una cita, marcan motos listas
  y anotan una visita en las cuentas de prueba; al regrabar, esos botones dependen de que haya datos pendientes.

## Resultado (25-nov)
| Video | Duración | Peso |
|---|---|---|
| `serie2/01-moteros.mp4` | 29 s | 6,5 MB |
| `serie2/02-talleres.mp4` | 29 s | 6,4 MB |
| `serie2/03-mecanicos-domicilio.mp4` | 28,5 s | 6,4 MB |
| `serie2/04-publicidad.mp4` | 24 s | 6,6 MB |

- El visor 3D se toca en «Moto» y se gira con el dedo.
- El audio no se escuchó (solo se midió: ≈ -14,5 LUFS); la voz y la música las aprueba el usuario.
- En el publicitario las grúas muestran la etiqueta «DEMO» (datos de prueba).
- `--desde N` retoma la captura de un video en el plano N. `clips/.gitignore` evita subir las sesiones guardadas.

## Visto en la app (sin tocar)
- Rótulos sin tilde: «Telefono» (diálogo Pedir cita), «Direccion» (/unete/); «Whatsapp» en /unete/.
