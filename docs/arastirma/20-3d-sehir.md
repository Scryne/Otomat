# 20 — 3D şehir gelişimi (2026-12-22)

Tetik (Scryne, 12-22): "denediğimiz şeyler tutmuyor, daha farklı şeyler lazım" → "YouTube üzerinden devam edelim; three.js,
Blender, mimarlık, lüks ev tasarımı" → "herşeyi sana bırakıyorum… önceki videolarla ilgili herşeyi unut" → "global kanal olacak".

## Yöntem
YouTube Data API, son 90 gün, 10 tür × 2 sorgu × 2 sıralama (izlenme + tarih). Tarih sıralaması batan kanalları da gösterir
(araştırma 18 yalnız kazananlara bakmıştı). 1.244 kanal, 2025-06 sonrası açılan 744'ünün son 30 videosu ölçüldü.

## Bulgular
- **3D şehir gelişimi:** CityEons (Ekim 2026) 9 video, 6,9M izlenme, medyan 236K; TimeLoop medyan 65K; Urbavision 47K. Uzun video
  (8-12 dk), anlatıcı yok, yıl sayacı + ekran yazısı.
- **Anlatımlı 3D "nasıl çalışır":** Exploded Works medyan 103K; Keystone TV 8,6K.
- **Lüks ev:** rastgele genç kanallarda uzun video medyanı ≥1K olan 0/4. Tutanlar çoğunlukla Shorts, Hindistan kitlesi.
- **Fizik simülasyonu:** izleniyor, ağırlık Shorts.
- **Risk, kalabalık:** 114 kanaldan 24'ünün medyanı ≥10K. Ekim'de açılan ~20 kanaldan 8'i 10K'yı geçti, Kasım-Aralık'ta açılan
  ~35 kanaldan hiçbiri (bir kısmı çok yeni; elle sayım). Talep sürüyor: Torino 2 haftada 332K, Lahey 4 günde 96K.

## Ayrışma
Rakipler şehre uzaktan bakıyor. Biz: bina bazında kayıtlı yapım yılı, ünlü yapıya yakın plan (inşası), olayın kendisi (yangın).

## Veri (Chicago)
City of Chicago Building Footprints (yıl + kat), OSM (su, yol, park, yükseklik, building:part; ODbL atıf). Modele giren 71.925
binanın %72'sinde yıl kayıtlı; kalanı komşudan örneklenir. Yüksekliğe göre imkânsız yıllar düzeltilir. Yıkılmış binalar
temsilîdir; videoda "Undated and vanished buildings are modelled" yazar. 1833 kıyısı ve yangın sınırı yaklaşıktır.

## Üretim ölçümü
Blender 5.3.1 EEVEE, RTX 4060 Laptop, 1080p, 24 örnek. İki paralel süreç VRAM yüzünden tek süreçten yavaş (0,3 kare/sn).
Binaları doğuş yılına göre 29 parçaya bölüp yalnız değişeni güncellemek kareyi ~1 sn'ye indirdi.

## Chicago örneği ve CityEons kıyası (2026-12-22)
Örnek: 76 sn, 1080p30, -14,1 LUFS, `calisma/sehir/cikti/chicago_ornek.mp4`. Kıyas: CityEons "New York" (3,6M izlenme), 0:00-1:20 ve
5:30-8:50 aralığından alınan karelerle, gözle.
- **Bizde güçlü:** olayın kendisi (gece yangını), yapı inşasına yakın plan (Sears: çelik, sonra cephe), temiz ve okunur ekran.
- **Onlarda güçlü:** bilgi yoğunluğu (karede çoğu zaman 5-10 yapı/semt etiketi, dönem adı, yönetim), köprü, iskele, gemi, sık orman,
  çok sayıda kamera durağı, kapanışta özet harita (dolgu alanları).
- **Bizde eksik:** tek yapı etiketi, 7 olay yazısı; köprü, "L" hattı, tekne yok; ünlü yapılar düz kutu; ilk yıllar boş.
- **Karar:** örnek kıyası geçmedi (belirgin biçimde iyi değil). Tam videodan önce bu eksikler kapanır, kıyas yinelenir.

## Chicago tam film ve ikinci kıyas (2026-12-22)
`calisma/sehir/cikti/chicago_tam.mp4`: 486 sn, 1080p24, 11.664 kare, -15,1 LUFS, tepe -1,3 dBFS; siyah kare yalnız kapanışta, donma ve
sessizlik yok. 38 olay yazısı, 50'den fazla yapı ve semt etiketi. Render ~2 sa 10 dk (kare ~0,55 sn; yangında ~1,1 sn), müzik ~5 dk, kodlama ~6 dk.
İlk tam çizimde bulunup düzeltilenler: su parlaması lekesi, yangın maskesi kenarında sahte alev çizgisi, yıkıntıların tek karede kaybolması,
L'nin bir anda belirmesi, yıl haritasında ünlü kulelerin gri kalması, müzik bölümlerinin erken bitip boşluk bırakması.
- **Kıyas (gözle, aynı dönem kareleri):** yakın plan, inşaat, olay sahnesi, yıl haritası ve gece finalinde öndeyiz; ışık artık denk.
  CityEons hâlâ daha sık dokulu ve daha çok etiketli (bizde kare başına ortalama 2,8, onlarda çoğu zaman 5-10).
- **Karar:** yayına aday. Müziğin kulağa nasıl geldiği ölçülemedi, Scryne dinleyecek. İzleyici tepkisi ancak yayınla ölçülür.
