# Relevo: CB 125F desde Tripo de una malla (28-nov-2026, 2 rondas de 3)

**Hecho (sin commit):**
- Copia: `FOTOS_MODELADO_TRIPO/honda_cb_125f/model-3d-cb125f.glb`; fotos en `referencia/` (lateral_der, tres_cuartos, farola).
- Corte: `.claude/skills/moto-3d-tripo/scripts/fichas/cb125f.py` (39 reglas + ETIQUETAS) y script nuevo `despiezar.py`.
- Despiezado + pre-etiquetas: `privado/tripo/cb125f/modelo-3d-despiece-cb125f.glb` (local) y
  `garaje/etiquetas_3d/modelo-3d-despiece-cb125f.json` → `/garaje/etiquetar-3d/modelo-3d-despiece-cb125f/` (comprobado 200 con staff).
- Armado: `.claude/skills/moto-3d-blender/fichas/cb125f.json` → `garaje/static/garaje/modelos/cb125f_tripo1.glb` (0,94 MB,
  revisión OK); `MODELOS_TRIPO` en `glb.js`: `"cb[ _-]*125"` `?v=2`. Pruebas del garaje sin lentas: OK (293).
- Imagen-resumen `resumen.png` y capturas del visor con luces `visor_luces.png` en esta carpeta. Método: `metodo.md`.
- Base local: moto pk 73 «CB prueba 3D» (línea 9) de `usuario@prueba.com`, para capturar el visor.

**Falta / a mirar:**
- El usuario corrige etiquetas en la página y se vuelve a correr solo el armado (`correr.py ... fichas/cb125f.json`).
  Ojo: volver a correr `despiezar.py` SOBREESCRIBE las etiquetas con las pre-etiquetas.
- Disco delantero quedó FIJO (Tripo lo trae incompleto, de revolución 0,43): no gira. Llanta trasera justo en el límite (8,0 mm).
- Amortiguadores todo rojos (Tripo no separa resorte y cuerpo). Sin calcas de fábrica ni internos (Rayos X).
- Faro sin `recorte`/`contorno` (mica plana tal como la cortó la regla); comparar de cerca con `farola.jpg`.
- Respaldo de skills hecho en `~/.claude/skills_respaldo/tallerya/`.
