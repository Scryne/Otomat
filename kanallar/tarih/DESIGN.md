---
version: alpha
name: Odd Chapters (true strange history)
description: Tarih kanalının kimliği — eski baskı harfi, kâğıt/mürekkep, tek vurgu arşiv kırmızısı; videoda trend motorunun grafik dili, vurgusu kırmızı.
colors:
  paper: "#EBE3D3"
  ink: "#15130F"
  archive-red: "#B3261E"
  archive-red-screen: "#E5533D"
typography:
  wordmark:
    fontFamily: IM Fell English
    fontWeight: 400
  video-heading:
    fontFamily: League Gothic
    textTransform: uppercase
  video-body:
    fontFamily: Roboto
---
# Odd Chapters — sıra dışı gerçek tarih (K-52)

**Ne:** Wikipedia "Unusual articles"tan seçilmiş tek bir gerçek olay, 6-9 dk anlatımlı belgesel + 3 Short. Görüntü arşiv
fotoğrafı, gravür, harita, belge (Wikimedia Commons); YZ görseli yok.

**Kim için:** "bu gerçekten olmuş mu?" diye duran genel, İngilizce konuşan meraklı izleyici.

**Pazar:** büyük tarih kanalları ya parlak karikatür (Weird History) ya harita/savaş grafiği (Kings and Generals) ya da
düz anlatım. Odd Chapters eski baskı ve arşiv hissinde durur: kitap bölümü metaforu, kâğıt ve mürekkep, tek kırmızı.

**İmza:** "Ch." ve kırmızı nokta. Kitaptaki bölüm kısaltması; sıra dışı olan tek ayrıntı noktanın rengi, kanalın
hikâyelerindeki tek tuhaf ayrıntı gibi. Banner'da aynı kırmızı nokta bölüm başlığı süsünün ortasında.

**Renk kuralı:** markada (profil, banner) `archive-red` #B3261E kâğıt ya da mürekkep üstünde. Videoda koyu fotoğraf
üstünde `archive-red-screen` #E5533D: markadaki ton koyu zeminde 2,9:1 kalıyor, ekran tonu hem yazı olarak (5,1:1) hem
#111 yazılı blok olarak (5,1:1) okunuyor (`otomat/trend/profil.py` `vurgu`).

**Video:** trend motorunun grafik dili (League Gothic başlık, Roboto gövde, kelime kelime altyazı) aynen; vurgu rengi
ve bölüm kartı bandı kanala göre: bant sırayla arşiv kırmızısı ve kâğıt, yazı ikisinde de mürekkep (trend'in mavi bandı
burada yok; ilk videoda kimlik dışı kaldı, 12-06). Stok ve görsel seçiminde dönem kuralı (`profil.TARIH_DONEM`). Kanal kimliği videoda vurgu rengi, kapanış kartındaki ad ve konu seçimiyle ayrışır.

**Dosyalar:** `docs/marka/tarih/uret.py` → `profil-800.png` (Studio'dan yüklenir), `banner-2560x1440.png` (API),
`filigran-150.png`, `profil-onizleme.png` (88/48/24 px daire testi: 24 px'de "Ch" okunuyor, nokta 48 px'den itibaren).
