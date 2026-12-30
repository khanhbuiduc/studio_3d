#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
source ../config/env.sh
mkdir -p ../.work/v5 audio character previews segments final
case "${1:-test}" in
 prepare)
  command -v g++ >/dev/null || { echo 'Cần g++ (C++17)';exit 1; }
  g++ -O3 -std=c++17 -shared -fPIC scripts/view.cpp -o ../.work/v5/view.so
  PULSE_SERVER=unix:/nonexistent blender -b --factory-startup -noaudio -t 4 --python-exit-code 1 -P scripts/sculpt.py --python-expr 'import os;os._exit(0)'
  python scripts/movie.py look
  cp ../.work/v5/look.jpg character/turn.jpg
  python scripts/score.py;;
 test|[1-8])
  if [[ ! -s ../.work/v5/mesh || ! -s ../.work/v5/view.so ]];then bash run.sh prepare;fi
  python scripts/movie.py "${1:-test}";;
 master) python scripts/master.py;;
 all) bash run.sh prepare; bash run.sh test
  for i in {1..8};do bash run.sh "$i";done
  bash run.sh master;;
 *) echo 'prepare | test | 1..8 | master | all'; exit 2;;
esac
