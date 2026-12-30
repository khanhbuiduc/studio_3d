set -eu
source env.sh
for n in "$@"; do
 printf -v file 'parts/%02d.mp4' "$n"
 if "${FF%/*}/ffprobe" -v error -show_entries stream=duration "$file" >/dev/null 2>&1; then continue; fi
 "$PY" src/film.py "$n"
done
