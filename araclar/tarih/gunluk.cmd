@echo off
rem Tarih kanalı koşusu (K-52): Salı/Perşembe/Pazar 09:00 (Görev Zamanlayıcı: Otomat-Tarih-gunluk); trend'le aynı gün
rem çalışmaz (GPU ve Claude limiti). Havuzdan konu -> video + kesitler -> yükleme (token yoksa yükleme atlanır, video
rem birikir; kanal açılınca birikmiş işler sırayla sonraki boş günlere zamanlanır).
cd /d C:\Users\scryn\Documents\Projeler\Otomat
set PYTHONIOENCODING=utf-8
set OTOMAT_TREND_KANAL=tarih
if not exist calisma\tarih mkdir calisma\tarih
echo ==== %date% %time% basladi >> calisma\tarih\gunluk.log
set URETIM=0
uv run --extra ses python -m otomat.trend.uretim >> calisma\tarih\gunluk.log 2>&1
if errorlevel 1 (
  set URETIM=1
  echo ==== uretim DUSTU %date% %time% >> calisma\tarih\gunluk.log
)
uv run --extra ses python -m otomat.trend.yukle son >> calisma\tarih\gunluk.log 2>&1
set YUKLE=%errorlevel%
echo ==== %date% %time% bitti (uretim %URETIM%, yukle %YUKLE%) >> calisma\tarih\gunluk.log
if not "%URETIM%"=="0" exit /b 1
exit /b %YUKLE%
