#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
source env.sh
mkdir -p frames clean review parts render
bash src/resume.sh 1 2 3 4 5 6 7
bash src/clean.sh
"$PY" src/film.py 1 2 3 4 5 6 7
bash src/join.sh
bash src/mobile.sh
"$PY" src/gallery.py
"$PY" src/check.py
bash check.sh --pixels --decode
