# una vuelta completa: corte -> despiece -> armado+revision+resumen
cd /c/dev/TallerYa
S=.claude/skills/moto-3d-tripo/scripts; T="C:/Users/volkm/AppData/Local/Temp/claude/8d4b7eebc15d2ff0/52803a08-771c-4838-a2fe-5840519e9f4f/scratchpad/cb"; L="C:/Users/volkm/AppData/Local/Temp/claude/8d4b7eebc15d2ff0/52803a08-771c-4838-a2fe-5840519e9f4f/scratchpad/vuelta.log"
venv/Scripts/python.exe -I $S/ciclo.py $S $T $S/fichas/cb125f.py $T/x.glb --hasta cortar > $L 2>&1 || { tail -5 $L; exit 1; }
venv/Scripts/python.exe -I $S/despiezar.py $S $T $S/fichas/cb125f.py privado/tripo/cb125f/modelo-3d-despiece-cb125f.glb garaje/etiquetas_3d/modelo-3d-despiece-cb125f.json >> $L 2>&1 || { tail -5 $L; exit 1; }
python -I .claude/skills/moto-3d-blender/scripts/correr.py .claude/skills/moto-3d-blender/fichas/cb125f.json informes_noche/3d-tripo-entero >> $L 2>&1
grep -aE "FALLA|REVISI|rueda .*redondez|desplazada|MB," $L
