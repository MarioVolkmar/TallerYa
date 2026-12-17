# Una vuelta completa de una moto de Tripo de UNA malla: corte -> despiece (+ pre-etiquetas) -> armado + revisión + resumen.
# Uso: bash .claude/skills/moto-3d-tripo/scripts/una_malla/vuelta.sh <moto> <T carpeta de trabajo con s_*.bin> <carpeta informe> [solo-armado]
# OJO: despiezar.py SOBREESCRIBE garaje/etiquetas_3d/modelo-3d-despiece-<moto>.json. Si el usuario ya corrigió etiquetas,
# pasar «solo-armado» (corre solo correr.py).
set -u; cd /c/PROYECTOS/TALLERYA/TallerYa
M=$1; T=$2; INF=$3; S=.claude/skills/moto-3d-tripo/scripts; L=$T/vuelta.log; : > $L
if [ "${4:-}" != "solo-armado" ]; then
  venv/Scripts/python.exe -I $S/ciclo.py $S $T $S/fichas/$M.py $T/x.glb --hasta cortar >> $L 2>&1 || { tail -5 $L; exit 1; }
  E=garaje/etiquetas_3d/modelo-3d-despiece-$M.json; FB=.claude/skills/moto-3d-blender/fichas/$M.json
  [ -f $E ] && cp $E $T/etiquetas_antes.json
  venv/Scripts/python.exe -I $S/despiezar.py $S $T $S/fichas/$M.py privado/tripo/$M/modelo-3d-despiece-$M.glb $E >> $L 2>&1 || { tail -5 $L; exit 1; }
  # los números de parte cambian si se agregó o movió una regla: la ficha de armado se renumera por «regla»
  [ -f $T/etiquetas_antes.json ] && [ -f $FB ] && venv/Scripts/python.exe -I $S/una_malla/renumerar_ficha.py $FB $T/etiquetas_antes.json $E
fi
python -I .claude/skills/moto-3d-blender/scripts/correr.py .claude/skills/moto-3d-blender/fichas/$M.json $INF >> $L 2>&1
grep -aE "FALLA|REVISI|MB,|resumen:" $L
