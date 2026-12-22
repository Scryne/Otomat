#!/bin/bash
# bash onizle.sh kareler kod kod ... → cikti/on2, günlük cikti/on2/_gunluk.txt
cd "$(dirname "$0")"; K=$1; shift; mkdir -p cikti/on2
for s in "$@"; do rm -f cikti/on2/${s}_*.jpg; timeout 400 bash bl.sh film.py $s 40 14 on:$K > cikti/on2/_$s.log 2>&1; c=$?; echo "$s $c $(grep -c ^KARE cikti/on2/_$s.log) $(grep -E '^[A-Za-z]*Error|YOK' cikti/on2/_$s.log | tail -2 | tr '\n' ' ')" >> cikti/on2/_gunluk.txt; done; echo SIRA_BITTI >> cikti/on2/_gunluk.txt
