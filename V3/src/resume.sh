set -eu
for n in "$@";do
 case $n in
 1) a=1;b=225;;2) a=226;b=420;;3) a=421;b=675;;4) a=676;b=945;;5) a=946;b=1200;;6) a=1201;b=1470;;7) a=1471;b=1650;;
 esac
 if [ ! -e scene/Part-0$n.blend ]; then bash src/build.sh "$n"; fi
 while [ -s "$(printf 'frames/%04d.jpg' "$a")" ] && [ "$a" -le "$b" ];do a=$((a+1));done
 if [ "$a" -le "$b" ];then
 PULSE_SERVER=unix:/nonexistent blender -b --factory-startup -noaudio "scene/Part-0$n.blend" -o "$PWD/frames/" -F JPEG -s "$a" -e "$b" -a --python-expr 'import os;os._exit(0)' >review/resume$n.log 2>&1
 fi
done
