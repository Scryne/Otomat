# 21 — Tek yapı, tek çelişki (2026-12-22)

Tetik (Scryne, 12-22): Chicago filmi için "bir kişi bunu açıp izlemez gibi geldi"; neden: anlatım (sıkıcı/uzun) ve görüntü
(yeterince etkileyici değil). Chicago yayınlanmadı, dosyaları duruyor.

## Ölçüm
YouTube Data API, son 180 gün, 6 sorgu × 2 sıralama: 386 video, 57'si ≥2 dk; bu videoların kanallarının son 20 videosu.
- **Konu izleniyor:** "How the Brooklyn Bridge Was Built Underwater" 716K (3 günde, 2:36, dikey); "The upside-down box…" 215K (2:37,
  dikey); Inked Engineering "How Did They Dig the Brooklyn Bridge's Foundations Without Drowning?" 194K (12:20, yatay).
- **Aynı konuda batanlar:** 219, 52 izlenme. Batan iki kanalın kendi medyanı da düşük, yani konu tek başına yetmiyor.
- **Inked Engineering** (31 Ekim'de açıldı): 8 uzun videonun 8'i ≥10K, medyan 307K, en iyisi 1,0M. 12-14 dk, anlatıcılı, sade çizim. Başlıkların
  çoğu bir çelişki: "You Can't Clamp a Ball. So How Did They Make It Perfectly Round?" Kendi Shorts'ları zayıf (228-3.314).
- **Şehir büyümesi kopyaları** (Aralık): 61, 107, 119 izlenme.
- **Sınır:** tek kanalın başarısı kural değildir; arama sonuçları izlenmeye göre sıralı olduğu için kazananlar fazla temsil edilir.

## Karar
Video başına tek çelişkili soru; anlatıcı; görüntüde Inked'in sade çizimine karşı gerçekçi 3D kesit. İlk iş 23 sn'lik örnek sahne.
Scryne beğenmezse tam filme girilmez.

## Örnek sahne: Brooklyn Köprüsü, New York kesonu
Kod `spikes/yapi/`; Blender Cycles + OptiX. İşçiler MPFB (gövde ve kıyafet), dokular ve eşya Poly Haven; ses yerel Ming.
- **Olgular:** 1872 baharı, 78 ft 6 in derinlik (18 Mayıs 1872'de durduruldu), oda yüksekliği 9 ft 6 in, çok katlı kereste tavan (kaynaklar New York
  tavanında çelişiyor: 12 ft ya da 22 kat; videoda sayı söylenmez).
- **Temsilî:** nehir yatağı derinliği, kesonun genişliği (gerçekte 102×172 ft, sahnede dar), kıyı silueti, işçi sayısı, lamba biçimi.
- **Atıf gereken:** gömlek modeli Elvaerwyn (MakeHuman, CC-BY); müzik Kevin MacLeod "Lightless Dawn" (CC-BY).

### Üretim ölçümü
`calisma/yapi/cikti/keson_ornek.mp4`: 23 sn, 1080p24, 552 kare, 40 örnek, hareket bulanıklığı. Siyah kare ve donma yok. Anlatım, karışım içinde
Whisper'la kelimesi kelimesine çözüldü. Scryne'ın izlemesi bekleniyor; tam filme ancak beğenirse girilir.
