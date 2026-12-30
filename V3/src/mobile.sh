set -eu
source env.sh
"$FF" -v error -y -i render/Nguoi-cuoi-cung-ban-om-V3.mp4 -vf scale=720:1280 -c:v libx264 -threads 5 -crf 21 -preset veryfast -c:a copy -movflags +faststart render/V3-mobile.mp4
