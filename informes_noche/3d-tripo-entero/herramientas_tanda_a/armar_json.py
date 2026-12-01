# armar_json.py moto carpeta_fotos ejes desp.log forzar_json [notas_json] : ficha de moto-3d-blender con las partes leidas de desp.log
import json, sys, re
moto, fotos, ejes, log = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
forzar = json.loads(sys.argv[5]); notas = json.loads(sys.argv[6]) if len(sys.argv) > 6 else {}
P = {}
for l in open(log, encoding="utf-8", errors="replace"):
    mm = re.match(r"tripo_part_(\d+)\s+\S+?\.(\S+)", l)
    if mm: P[mm.group(2)] = int(mm.group(1))
ruedas = {"tras": {"llanta": [P["llanta_tras"]], "rin": [P["rin_tras"]]}, "del": {"llanta": [P["llanta_del"]], "rin": [P["rin_del"]]}}
if "disco_del" in P: ruedas["del"]["disco"] = [P["disco_del"]]
if "disco_tras" in P: ruedas["tras"]["disco"] = [P["disco_tras"]]
luces = [{"tipo": "faro", "de": [P["faro"], 0]}, {"tipo": "stop", "de": [P["stop"], 0]}] + [{"tipo": "direccional", "de": [P[k], 0]} for k in P if k.startswith("direccional")]
forzar = {str(P[k]): v for k, v in forzar.items()}
j = {"moto": moto, "entrada": f"privado/tripo/{moto}/modelo-3d-despiece-{moto}.glb", "etiquetas": f"garaje/etiquetas_3d/modelo-3d-despiece-{moto}.json",
     "salida": f"garaje/static/garaje/modelos/{moto}_tripo1.glb", "fotos": f"FOTOS_MODELADO_TRIPO/{fotos}/referencia", "distancia_ejes": ejes,
     "ruedas": ruedas, "luces": luces, "placa": {"parte": P["portaplaca"]},
     "notas_forzar": {"origen": f"Tripo de UNA malla: partes separadas con moto-3d-tripo/despiezar.py (fichas/{moto}.py) y pre-etiquetadas; el usuario corrige en /garaje/etiquetar-3d/modelo-3d-despiece-{moto}/",
                      "simplificar": "Tripo de una malla ya liviano: simplificar poco", **notas},
     "simplificar": {"ratio": 0.7, "error": 0.0008}, "forzar": forzar}
json.dump(j, open(f".claude/skills/moto-3d-blender/fichas/{moto}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ficha", moto, "ruedas", ruedas, "placa", P["portaplaca"], "forzar", forzar)
