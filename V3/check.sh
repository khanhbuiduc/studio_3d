#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
source env.sh
"$PY" src/audit.py "$@"
