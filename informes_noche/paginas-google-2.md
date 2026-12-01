# Que Google encuentre TallerYa, parte 2: guías por moto (29-nov-2026)

Sin commit y sin desplegar.

## Qué es nuevo
- **Guía «Mantenimiento por kilometraje»** por moto: `/motos/yamaha-nmax-155/kilometraje/`. Hay 32.
  Trae lo que toca muy seguido (menos de 3.000 km), qué toca en cada kilometraje hasta 36.000 km, lo que va solo por
  tiempo, las fallas frecuentes con su síntoma («qué revisar»), precios si los hay, y enlaces a talleres, despiece y
  garaje. Solo existe si la moto tiene 3 o más mantenimientos con dato por kilómetros.
- Título, descripción, canónica, H1, migas y datos `Article`; está en el sitemap y se enlaza desde la moto, cada falla
  y cada mantenimiento.
- **Bloque «Cuánto cobran en Medellín»** en la moto, la guía, fallas y mantenimientos.

Todo sale de los archivos de fallas e intervalos: lo que otras sesiones agreguen aparece solo. No se tocó el despiece.

## Precios: hoy no se ven
Dependen del interruptor de Consola **«Mostrar precio típico por servicio»** (`precio_tipico`), apagado por defecto;
lo respeté. Con él encendido, un rango solo sale si:
- hay 3 o más precios del mismo servicio para ese cilindraje (se publica la mediana, nunca el de uno solo);
- son de talleres activos en Medellín o mecánicos aprobados con zona en Medellín, con «mostrar precios» activado;
- fueron confirmados en los últimos 75 días y la cuenta no es demo ni de prueba (por el dominio del correo).

Servicios: cambio de aceite, frenos, kit de arrastre, suspensión y llantas. «Mantenimiento general» y «Sistema
eléctrico» quedan fuera porque mezclan trabajos distintos (correa, válvulas, bujía).

**Antes de encenderlo:** revisa que en producción no haya talleres de ejemplo **sin cuenta** (los de `cargar_demo`):
esos no se pueden distinguir y contarían. El interruptor enciende también la nota de precio del directorio y de «Mis precios».

## Comprobado (en local)
- Pruebas de las páginas públicas: 9 de 9 OK (incluyen la guía, los filtros de precios y que todas las URL de `/motos/`
  del sitemap abran).
- Suite rápida: 1.137 pruebas OK (con los cambios sin commit de todas las sesiones en la carpeta).
- revisar-ux a 1280 y 375 px (moto y guía): sin scroll horizontal ni hallazgos propios; lo que marca (enlaces del pie,
  contador de la barra) ya estaba. El bloque de precios se revisó con datos de muestra insertados en el navegador,
  porque en local está apagado. Fallas y mantenimiento usan el mismo bloque y no se revisaron aparte.
- `/sitemap.xml` en el servidor local: 0,73 s la primera vez y 0,43–0,48 s después.

## Al desplegar
Igual que en `paginas-google.md` (collectstatic, reiniciar, `precalentar_despiece`) y correr la suite completa.
Sin migraciones. Pedir indexación de 5 o 10 guías en Search Console.

## Archivos
Nuevos: `garaje/guias_publico.py`, `garaje/templates/garaje/motos_publico/kilometraje.html` y `_costos.html`.
Cambiados: `garaje/motos_publico.py`, `garaje/urls.py` (una ruta; ese archivo ya tenía un cambio de otra sesión),
`config/sitemaps.py`, `moto.html`, `falla.html`, `mantenimiento.html`, `garaje/tests_motos_publico.py`.

## Límites
- La tabla repite cada intervalo desde cero; no modela el primer servicio (p. ej. 1.000 km) ni las versiones por año:
  eso está en el detalle de cada mantenimiento.
- No hay páginas por kilometraje suelto («revisión de los 12.000 km»): serían muy parecidas entre sí.
