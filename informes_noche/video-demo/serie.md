# Serie de videos verticales de TallerYa (propuesta, sin grabar)

Formato común: 1080×1920, subtítulos grandes, música suave, narradora colombiana (es-CO), cierre con logo y «tallerya.co». Todo en local con cuentas `@prueba.com`.

| # | Título | Para quién | Duración |
|---|---|---|---|
| 1 | TallerYa en 30 s | Moteros (general) | ~30 s |
| 2 | Un día en tu taller | Dueños de taller | ~84 s (el actual; se puede recortar a 60 s) |
| 3 | Registra tu taller gratis | Dueños de taller nuevos | ~45 s |
| 4 | Mecánico a domicilio | Mecánicos independientes | ~50 s |
| 5 | Tu moto, al día | Moteros | ~60 s |
| 6 | Papeles y emergencias | Moteros | ~40 s |

## 1. TallerYa en 30 s (visión general)
Portada → buscar taller en el directorio con filtros → ficha con reseñas → pedir cita → garaje con la hoja de vida → «Tu moto y tu taller, en un solo lugar».

## 2. Un día en tu taller (ya hecho)
Cita → confirmar → código/PIN → servicio verificado → hoja de vida → reseña → cifras y cupón → cierre.

## 3. Registra tu taller gratis (inscripción)
Entrar/registro como taller → datos del negocio (nombre, barrio, servicios) → horarios y fotos → ficha pública lista → «Ya te pueden encontrar» → cierre.

## 4. Mecánico a domicilio
Registro como mecánico → ficha con verificación → llega una solicitud → cotizar con precio → aceptar → «Cobras lo justo, sin intermediarios».

## 5. Tu moto, al día (garaje)
Agregar moto → plan de mantenimiento con próximos servicios → diagnóstico guiado de una falla → despiece y 3D de la moto → hoja de vida.

## 6. Papeles y emergencias
SOAT y técnico-mecánica con alertas de vencimiento → botón de emergencias (grúa, taller cercano) → «Nada se te pasa».

## Cómo se genera
`grabar.py --video N` graba y monta uno; sin parámetro regenera toda la serie. Salida: `informes_noche/video-demo/serie/NN-titulo.mp4`.

## Notas
- Escenas 1, 3-6 usan páginas que hay que revisar antes de grabar (formularios reales, datos de prueba); puedo ajustar escenas si algo no existe en la app local.
- Voz: Salomé (es-CO) a +15 % con frases cortas; no pude escucharla, la decide el usuario al ver el video.
