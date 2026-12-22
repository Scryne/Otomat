#!/bin/bash
# bash kuyruk.sh isci_no kod... → tam kareler (cikti/film/<kod>); çizilmiş kare atlanır, o yüzden yeniden başlatılabilir
cd "$(dirname "$0")"; W=$1; shift; mkdir -p cikti/film
for s in "$@"; do mkdir cikti/film/.$s 2>/dev/null || continue   # başka işçi aldıysa geç
 mkdir -p cikti/film/$s; for d in 1 2; do bash bl.sh film.py $s 100 16 > cikti/film/$s.log 2>&1; c=$?; [ $c -eq 0 ] && break; done
 echo "$(date +%H:%M) w$W $s kod=$c kare=$(ls cikti/film/$s | wc -l)" >> cikti/film/gunluk.txt; done; echo "$(date +%H:%M) w$W BITTI" >> cikti/film/gunluk.txt
