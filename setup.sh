#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
case "$(uname -sm)" in "Linux x86_64") ;; *) echo "Cần Linux x86-64 (Windows dùng Ubuntu qua WSL2)." >&2; exit 2;; esac
for c in python3 curl git; do command -v "$c" >/dev/null || { echo "Thiếu $c. Xem README.md" >&2; exit 2; }; done
python3 -c 'import tarfile;assert hasattr(tarfile,"data_filter"),"Cần Python 3.12 hoặc bản có tarfile.data_filter"'
tts=1; media=1; blender_args=()
for arg in "$@";do
 case "$arg" in
 --core) tts=0;;
 --skip-media) media=0;;
 --system-blender) blender_args+=(--system-blender);;
 --help) echo 'bash setup.sh [--core] [--skip-media] [--system-blender]';exit;;
 *) echo "Tùy chọn không hợp lệ: $arg" >&2;exit 2;;
 esac
done
if ! command -v g++ >/dev/null || [[ ! -f /usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf || ! -f /usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf ]];then echo "Để dựng V5 trên Ubuntu cần thêm g++ và fonts-dejavu-core.";fi
mkdir -p .runtime .work frames review V2/{frames,review} V3/{clean,frames,review} V4/boards
python3 tools/bootstrap.py "${blender_args[@]}"
source config/env.sh
if [[ ! -x "$PY" ]];then uv venv --python 3.12 .venv;fi
lock=config/requirements.lock
if ((tts)); then lock=config/voice.lock;fi
uv pip install --python "$PY" --require-hashes --only-binary :all: -r "$lock"
if [[ -e .git ]]; then
  if ! git config --get filter.lfs.process >/dev/null;then
    git lfs install --local --skip-repo
    if [[ -x .runtime/bin/git-lfs ]];then
      git config --local filter.lfs.clean '.runtime/bin/git-lfs clean -- %f'
      git config --local filter.lfs.smudge '.runtime/bin/git-lfs smudge -- %f'
      git config --local filter.lfs.process '.runtime/bin/git-lfs filter-process'
    fi
  fi
  hook="$(git rev-parse --git-path hooks/pre-push)"
  if [[ ! -e "$hook" && -x .runtime/bin/git-lfs ]] && ! git config --get core.hooksPath >/dev/null;then
    mkdir -p "$(dirname "$hook")"
    printf '%s\n' '#!/bin/sh' 'exec .runtime/bin/git-lfs pre-push "$@"' > "$hook"
    chmod +x "$hook"
  fi
  if ((media)) && python3 tools/media_pending.py; then
    git lfs pull
  fi
fi
if ((tts)); then "$PY" tools/fetch_models.py;fi
"$PY" tools/doctor.py "${@}"
