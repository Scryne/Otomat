#!/bin/bash
# birinci yeniden çizim turu bitince ikinci tur
cd "$(dirname "$0")"; until grep -q TEKRAR_TAMAM cikti/film/gunluk.txt; do sleep 15; done
for s in "$@"; do rm -rf cikti/film/$s cikti/film/.$s; done; for w in u1 u2; do bash kuyruk.sh $w "$@" & done; wait; echo TUR2_TAMAM >> cikti/film/gunluk.txt
