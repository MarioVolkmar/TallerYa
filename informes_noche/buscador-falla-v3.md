# Buscador «Describe la falla»: banco 2 (7-dic)

Banco nuevo `CASOS_BANCO2` (41 descripciones, escritas antes de tocar el motor) en `garaje/diagnostico_libre_casos.py`.
Se mide solo con la capa léxica (`semantico=False`), que es la que corre en producción sin IA. Las expectativas las puse con
criterio de mecánico (no abrí la skill `mecanico` aparte); la primera causa esperada es la que un mecánico pondría de primera.

| Medida (41 casos) | Antes | Después |
|---|---|---|
| Top 1 | 29 (71 %) | 40 (98 %) |
| Top 3 | 32 (78 %) | 41 (100 %) |
| Causas irrelevantes | 12 | 4 |
| Bancos anteriores (97 casos) | 97/97 | 97/97 (sin regresión) |

Los 4 irrelevantes que quedan son detrás del primer puesto y plausibles (luces débiles → mínimo inestable, etc.).
Con el modo semántico prendido (e5 local, camino «servidor_semantico», como en tallerya.co) el resultado es idéntico: 40/41 y 41/41, 97/97 en los anteriores; no bajó nada.

## Qué falló y qué cambió (`garaje/diagnostico_libre.py`)
- Ortografía: `corregir_ortografia` (lista `ERRORES` + palabra más parecida del vocabulario del árbol): «preende», «aoga».
- Jerga nueva: «huele dulce» (refrigerante), «botando refrigerante», «tac tac tac» al dar arranque, «el burro no gira / luces se apagan»,
  «no le entran los cambios / crujido», «tun tun en el manubrio» (dirección, ya no biela), «zumba la rueda» (balineras),
  «tironea al arrancar» en scooter (clutch centrífugo), «blandita» (manigueta), «rin chueco», «llanta sin aire».
- Corregido: «amanece sin aire» disparaba batería.
Prueba automática: `test_banco2_sin_semantica` y `test_errores_de_ortografia` (75 pruebas OK). Suite rápida completa (`--exclude-tag=lenta`, `--parallel 1`): 1305 pruebas OK.
Sin cambios en recomendaciones: sigue la regla «el manual manda».
