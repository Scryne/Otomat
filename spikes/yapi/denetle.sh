#!/bin/bash
# bitmiş film denetimi: bağımsız parçalar aynı anda (siyah/donma 4 dilim, ses yüksekliği, künye, tablo)
cd "$(dirname "$0")"; F=${1:-cikti/keson_film.mp4}; O=cikti/denetim; mkdir -p $O; rm -f $O/*
S=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F" | cut -d. -f1); D=$((S/4+1))
for n in 0 1 2 3; do ffmpeg -hide_banner -nostats -threads 2 -ss $((n*D)) -t $((D+1)) -i "$F" -an -vf "scale=640:-2,blackdetect=d=0.2:pix_th=0.06,freezedetect=n=0.0003:d=0.7" -f null - 2>&1 | grep -oE "black_start.*|freeze_(start|duration): .*" | sed "s/^/dilim $n (+$((n*D)) sn) /" > $O/goruntu_$n.txt & done
ffmpeg -hide_banner -nostats -i "$F" -vn -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|LRA:|Peak:" > $O/ses.txt &
ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,r_frame_rate,nb_read_packets,duration -of csv=p=0 "$F" > $O/kunye.txt &
ffmpeg -v error -y -threads 2 -skip_frame nokey -i "$F" -an -vf "fps=1/7,scale=320:-2,tile=8x8" -frames:v 1 $O/tablo.jpg &
wait; ls -la "$F"; for f in $O/*.txt; do echo "== $f"; cat $f; done
