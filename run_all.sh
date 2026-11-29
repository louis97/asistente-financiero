#!/usr/bin/env bash
set -euo pipefail
# Por defecto corre la entrega 1 (notebooks 01 a 04) y el mockup. NO descarga: el notebook 01 usa las instantáneas de data/snapshots.
# RUN_DOWNLOAD=1 vuelve a descargar los datos dentro del kernel y exige SEC_USER_AGENT.
# RUN_E2=1 corre además la entrega 2: notebooks 05 a 08 (en ese orden) y scripts/diagramas.py.
#   AVISO: nb07 REESCRIBE app/modelo/modelo.joblib y app/modelo/metadata.json (el modelo que sirve la API desplegada)
#   y tarda unos 32 minutos (nb08 menos de 1). Revise `git diff --stat` antes de subir esos archivos.
[[ "${RUN_DOWNLOAD:-0}" == 1 && -z "${SEC_USER_AGENT:-}" ]] && { echo "Falta SEC_USER_AGENT"; exit 1; }
export RUN_DOWNLOAD="${RUN_DOWNLOAD:-0}"
uv sync
for nb in notebooks/0{1,2,3,4}_*.ipynb; do
  uv run jupyter nbconvert --to notebook --execute --inplace "$nb"
done
uv run python scripts/mockup.py
if [[ "${RUN_E2:-0}" == 1 ]]; then
  echo "RUN_E2=1: nb07 reescribe app/modelo/modelo.joblib (~32 min)."
  for nb in notebooks/0{5,6,7,8}_*.ipynb; do
    uv run jupyter nbconvert --to notebook --execute --inplace "$nb"
  done
  uv run python scripts/diagramas.py
fi
