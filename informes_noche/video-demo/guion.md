# Guion: video demo TallerYa para dueños de taller

Vertical 1080×1920 · ~80 s · subtítulos grandes · música libre (sin voz) · grabado en LOCAL con cuentas @prueba.com.
Historia: «un día en tu taller».

| # | Seg | Subtítulo | Pantalla | Acción |
|---|-----|-----------|----------|--------|
| 0 | 5 | **TallerYa**: un día en tu taller | Portada con logo | Logo + frase, fondo de marca |
| 1 | 10 | Un motero te encuentra y te pide cita | Ficha pública del taller (`/taller/<slug>/`) | Scroll corto, toque en «Pedir cita», elige franja, envía (cuenta motero) |
| 2 | 10 | Te llega el aviso. Confirmas en un toque | Panel `/mi-taller/citas/` (cuenta taller) | Aparece la cita, toque en «Confirmar» |
| 3 | 14 | Terminas y registras el servicio con el PIN del motero | `/mi-taller/cita/<id>/servicio/` | Elige servicio, escribe PIN, guarda |
| 4 | 10 | Queda en la hoja de vida de su moto | Garaje del motero → hoja de vida de la moto | Se ve el servicio recién registrado, con sello del taller |
| 5 | 10 | Y el motero te deja su reseña | Reseña en la ficha del taller | Estrellas + comentario, envía |
| 6 | 14 | Tus cifras y un cupón para que vuelvan | `/mi-taller/estadisticas/` y `/mi-taller/cupones/nuevo/` | Se ven cifras, se crea un cupón |
| 7 | 7 | **tallerya.co** · Registra tu taller gratis | Cierre con logo | Logo + texto |

Detalles
- Círculo en cada toque; ritmo humano (pausas de ~1 s entre acciones); una escena = un clip.
- Datos: solo `@prueba.com` (`manage.py preparar_demo_prueba`); nunca producción.
- Música: pista CC0 verificable (fuente anotada en `musica.md`); si no hay pista local, queda sin música y se avisa.
- Salida: `informes_noche/video-demo/tallerya-demo-vertical.mp4` (carpeta ya fuera del repo, se verifica).
- Un comando: `venv/Scripts/python.exe herramientas/video_demo/grabar.py`.
- Pide aprobación para `pip install playwright` (venv).

Ajustes posibles: orden de escenas, textos, duración total.
