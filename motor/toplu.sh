#!/bin/bash
# bash motor/toplu.sh b22_sapka b23_...  -> final/<ad>.mp4 (hepsi bu makinede, çekirdek sayısı kadar parça aynı anda)
set -eo pipefail
mkdir -p final
uret() (  # alt kabuk: hata yalnız bu videoyu durdurur
  set -e
  ad=$1
  b=bolumler/${ad%%_*}
  rm -rf cikti && mkdir cikti
  seq 0 9 | xargs -P "$(nproc)" -I{} python motor/render.py "$b" parca {} 10
  python "$b/ses_kur.py"
  for i in 0 1 2 3 4 5 6 7 8 9; do echo "file 'p0$i.mp4'"; done > cikti/liste.txt
  ffmpeg -y -v error -f concat -safe 0 -i cikti/liste.txt -i cikti/ses.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "final/$ad.mp4"
  python motor/kont.py "final/$ad.mp4"
  echo "BITTI $ad ${SECONDS}sn"
)
hata=0
for ad in "$@"; do
  uret "$ad" &
  wait $! || { echo "HATA $ad"; hata=1; }
done
exit $hata
