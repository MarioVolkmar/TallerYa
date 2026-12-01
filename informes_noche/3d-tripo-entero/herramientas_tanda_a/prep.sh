# prep.sh <nombre> <ejes>: preparar + medir + vistas crudas
cd /c/dev/TallerYa; SP="C:/Users/volkm/AppData/Local/Temp/claude/8d4b7eebc15d2ff0/e08bcf31-f46e-4eb8-b79c-1cfeca770be3/scratchpad"; S=.claude/skills/moto-3d-tripo/scripts; T=$SP/$1
venv/Scripts/python.exe -I $S/preparar.py $T $2 ${3:-90} > $T/prep.log 2>&1 || { tail -5 $T/prep.log; exit 1; }
for f in $T/w_*.bin; do b=$(basename $f); cp $f $T/s_${b#w_}; done
venv/Scripts/python.exe -I $S/medir.py $S $T > $T/medir.log 2>&1; tail -3 $T/prep.log; grep -a "centro" $T/medir.log
venv/Scripts/python.exe -I $S/ver2.py $S $T $T/crudo_der.png s "der;650;None" > /dev/null 2>&1
venv/Scripts/python.exe -I $S/ver2.py $S $T $T/crudo_otras.png s "izq;350;None" "frente;350;None" "atras;350;None" "arriba;350;None" > /dev/null 2>&1
