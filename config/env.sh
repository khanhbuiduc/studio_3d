STUDIO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]:-${(%):-%x}}")/.." && pwd)"
export STUDIO_ROOT
export PATH="$STUDIO_ROOT/.runtime/bin:$STUDIO_ROOT/.venv/bin:$PATH"
export PY="$STUDIO_ROOT/.venv/bin/python"
export FF="$STUDIO_ROOT/.runtime/bin/ffmpeg" FFMPEG="$STUDIO_ROOT/.runtime/bin/ffmpeg"
export UV_CACHE_DIR="$STUDIO_ROOT/.runtime/uv-cache" UV_PYTHON_INSTALL_DIR="$STUDIO_ROOT/.runtime/python"
export HF_HOME="$STUDIO_ROOT/models/cache" HF_HUB_CACHE="$STUDIO_ROOT/models/cache/hub"
export HF_HUB_OFFLINE=1 PYTHONNOUSERSITE=1
unset PYTHONPATH
