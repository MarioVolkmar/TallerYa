# Auditoría del sitio · 28-nov-2026 (rama piloto, local, sin commit ni despliegue)

![captura final: precios, Mi taller y mecánicos a 375 px](auditoria-sitio-28nov.png)

No se tocó despiece, esquema ni 3D. **Suite completa: 1180 pruebas OK.** El comando salió con código 1 solo al borrar la
base de prueba (`FileNotFoundError default_1.sqlite3`, probablemente otra sesión corriendo pruebas a la vez).

## 1. Seguridad (`revisar.py` con pip-audit y npm audit)
Antes: 97 fallas y 40 avisos. **Ningún hallazgo real alto o medio.** Tras anotar los falsos positivos en
`permitidos.txt`, la parte de código y secretos queda en 0 fallas (avisos restantes: campos de archivo, baja, y un
`fetch` de una herramienta local que no se sirve).

| Hallazgo | Veredicto |
|---|---|
| «Secretos» (fallas_frecuentes, ajustes, secciones-pleg, altas asistidas…) | Falsos: son `clave` = identificador |
| `demo_domiciliarios` con clave demo | Aceptado: el comando exige DEBUG |
| `csrf_exempt` en clic de proveedores | Aceptado: solo suma un contador, con freno por IP |
| Objetos por `pk` en consola de proveedores | Protegidos: solo administradores |
| `mark_safe` / `\|safe` | Revisados: HTML del servidor, JSON escapado o enteros |
| IDOR, barrido anónimo, límites | 24 pruebas OK |
| pip-audit / npm audit | Sin vulnerabilidades en Python; 4 leves/moderadas en herramientas de compilación |

Pendiente (pide tu decisión): `CARGAR_DEMO: "1"` sigue en `render.yaml` (si producción usa demo, apagarlo y borrar datos
antes de abrir a talleres reales); HSTS en 3600 s (subir cuando el dominio esté estable); CSP con `unsafe-inline`;
`.env.example` no documenta algunas variables (CALCAS_PERSONALIZADAS, COTIZADOR_ACTIVO, DOMICILIARIOS_*, etc.).

## 2. UX (script a 1280 y 375 px, anónimo, motero, taller y admin)
Sin bloqueantes: ninguna página con scroll horizontal ni errores de estado. Foro y proveedores dan 404 a propósito
(apagados por configuración), no se revisaron.

| Corregido | Dónde |
|---|---|
| 14 celdas «—» → botón «Consultar» (abre pedir cita) | ficha de taller, precios |
| Caja amarilla legal → línea discreta al final con «Más info» (tu regla 10) | /mecanicos/ |
| Enlaces subrayados sueltos → chips («3 zonas», «Ver», «Regístrate / Editar mi perfil») | Mi taller, mecánicos |
| Contraste: sello «Verificada» (2,6:1), contador urgente de la campana (3,1:1), cifra en pestaña activa (1,8:1) | ficha, Mi taller, campana, consola |
| Toques < 44 px en celular: precios, «Cómo llegar», «Responder», buscador de citas | ficha, cupones, Mi taller, citas |
| Texto cortado en «Mis citas» a 375 px | /cuenta/ |
| Contadores en `system-ui` → Archivo | menú |

Pendiente (detalle):
- La burbuja «¿Te ayudo?» de Chispa tapa por un momento el botón «Perfil» en Mi taller a 375 px.
- Contraste 4,2–4,3 en «Ver estado», códigos de cupón y «+20 pts»; nombres largos de moto con «…» en /garaje/.
- «Grúa y emergencias» sigue subrayado; «Admin técnico (Django)» se dejó discreto a propósito.
- «a. m.» puede partirse de renglón en la ficha; «30 Oct» con mayúscula en Métricas.
- /garaje/63/ (página de moto) solo se midió; sus avisos quedan para la sesión del despiece.

## 3. Velocidad (375 px, CPU ×4, 4G, carga fría; segundos)
| Página | FCP antes | LCP antes | FCP después | LCP después | Servidor |
|---|---|---|---|---|---|
| / | 1,8 | 1,8 | 1,9 | 1,9 | 44 ms · 15 c |
| /talleres/ | 2,2 | 2,2 | 2,4–2,7 | 2,9–4,6 | 55 ms · 10 c |
| ficha de taller | 1,6–2,8 | 3,3–5,2 | 2,1–3,1 | 4,5–5,7 | 37 ms · 13 c |
| /motos/ | 2,6 | 2,6 | 1,7 | 2,2 | 7 ms · 1 c |
| /mecanicos/ | 2,3 | 2,3 | 1,7 | 2,2 | 22 ms · 13 c |
| /cupones/ | 2,7 | 2,7 | 2,7 | 2,7 | 16 ms · 6 c |
| /garaje/ | 2,0–3,2 | 2,6–3,6 | 2,6–2,8 | 2,8–3,3 | 50 ms · 13 c |
| /mi-negocio/ | 2,7 | 2,7 | 1,7 | 5,0 | – |
| /consola/ | 2,7 | 4,8 | 1,5–4,1 | 2,5–4,5 | – |

(c = consultas.) Presupuesto: FCP tope 3,0 · LCP tope 4,0.

**No apliqué cambios de velocidad:** el servidor está bien, `/media/` ya tiene caché y no encontré una mejora clara de
alto impacto y bajo riesgo. «Antes» y «después» difieren hasta 100 % entre corridas porque otras sesiones usaban la
máquina; mis cambios solo suman CSS mínimo. Pendiente:
- Repetir con la máquina libre; en especial el LCP de la ficha de taller (a veces sobre el tope).
- Fotos de talleres: 150–300 KB por página en listado y ficha (tope 150). Generar miniaturas al subir.
- CSS: 65–78 KB br sin minificar en desarrollo (tope 60); en producción va minificado.

## Archivos tocados
`.claude/skills/revisar-seguridad/permitidos.txt` · `consola/static/consola/consola.css` ·
`domicilio/static/domicilio/css/domicilio.css` · `domicilio/templates/domicilio/{_aviso,listado}.html` ·
`talleres/static/talleres/css/{tallerya.css,secciones/talleres.css,secciones/cuentas.css,tw.css}` ·
`talleres/templates/talleres/detalle.html`
`tw.css` cambió al correr `npm run css` (clases de otras plantillas). `consola/ajustes.py` y `secciones/garaje.css`
tienen cambios de **otras sesiones**: no incluirlos con esta tanda.
