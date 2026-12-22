#!/bin/bash
# 8 dilim, 3'er 3'er; son dilim son iki sahneyi bekler, sonra ses ile birleştirir
cd "$(dirname "$0")"; rm -f cikti/montaj.txt
seq 0 6 | xargs -P 3 -I{} sh -c 'python film_montaj.py parca {} 8 >/dev/null 2>cikti/parca_{}.log; echo "parca {} kod=$?" >> cikti/montaj.txt'
until grep -q TUR2_TAMAM cikti/film/gunluk.txt; do sleep 5; done
python film_montaj.py parca 7 8 >/dev/null 2>cikti/parca_7.log; echo "parca 7 kod=$?" >> cikti/montaj.txt
python film_montaj.py birlestir 8 2>&1 | tail -2; echo "BIRLESTI kod=${PIPESTATUS[0]} $(date +%H:%M)" >> cikti/montaj.txt; cat cikti/montaj.txt
