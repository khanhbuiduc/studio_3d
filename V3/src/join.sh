set -eu
source env.sh
printf "file '../parts/%02d.mp4'\n" 1 2 3 4 5 6 7 >review/cuts.txt
"$FF" -y -hide_banner -loglevel error -f concat -safe 0 -i review/cuts.txt -i audio/score.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -metadata title="Người cuối cùng bạn ôm" -movflags +faststart render/Nguoi-cuoi-cung-ban-om-V3.mp4
