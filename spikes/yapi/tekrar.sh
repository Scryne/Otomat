#!/bin/bash
# iki işçi bitince tekrar.txt'teki sahneleri baştan çizer (iki paralel)
cd "$(dirname "$0")"; until [ "$(grep -c BITTI cikti/film/gunluk.txt)" -ge 2 ]; do sleep 20; done
L=$(cat tekrar.txt); for s in $L; do rm -rf cikti/film/$s cikti/film/.$s; done; bash kuyruk.sh t1 $L & bash kuyruk.sh t2 $L & wait; echo TEKRAR_TAMAM >> cikti/film/gunluk.txt
