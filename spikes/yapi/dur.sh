#!/bin/bash
# kendi çizim kuyruğumu durdur (kareler kalır, yeniden başlatınca devam eder)
cd "$(dirname "$0")"; ps -ef | grep "kuyruk.sh" | grep -v grep | awk '{print $2}' | xargs -r kill; powershell -NoProfile -Command "Get-CimInstance Win32_Process -Filter \"name='blender.exe'\" | ?{\$_.CommandLine -match 'calisma/yapi/film.py'} | %{Stop-Process -Id \$_.ProcessId -Force}"; sleep 1; rmdir cikti/film/.[a-z]* 2>/dev/null; find cikti/film -name "*.jpg" -size -20k -delete
