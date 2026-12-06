# 17 — Gelir yolu: Why It's Everywhere (2026-12-06)

Tetik (Scryne, 12-06): "kanal büyümedi gibi" → "tarihi videolar ya da UFO mu yapsak?" → X'teki sekiz gönderi + bir Whop
ürünü → "ben şu anda herşeyi sana bırakıyorum… hedefimiz para kazanmak."

## 1. Ölçüm (API, 12-06)

- Kanal: 3.884 izlenme, 1 abone (2 kazanılan, 1 kaybedilen), 4 uzun + 9 public Short.
- Trafik (11-20…12-03): Shorts akışı 2.789 / ~3.000 (%93), arama 159, geri kalanı tek haneli.
- Short izlenmesi ortalama izlenme oranıyla gidiyor (Analytics, video boyutu):

| Short | Ort. izlenme % | Görüntüleme |
| --- | --- | --- |
| Márquez "29 Kilos" (`bbjonuDASs4`) | 115 | 1.257 |
| Márquez "10 Straight Wins" | 52 | 997 |
| Archaic "Why Do Greek Statues Smile?" | 52 | 401 |
| Márquez "The Crash" | 47 | 171 |
| Archaic "Smiling Ones" | 39 | 136 |

- Uzun videolar: Wu-Tang %11,8 (48 sn / 6:52), Márquez %3,6; görüntülemeler 0-60, trafik aramadan.
- Kendi geçmişimiz, Short başına görüntüleme: Arena Lore (spor hikâyesi, çizim) ~30 (68 video, 12 abone);
  Inkwell Oddities (Wikipedia:Unusual articles tuhaf tarih, YZ suluboya, ~37 sn; Ekim, K-35 ile durdu) ~100, izlenme
  oranı ~%31; trend (gündem + gerçek fotoğraf + Claude senaryosu) ~500.

## 2. Dış bulgular (arastirmaci, 12-06; ayrıntı ve kaynaklar araştırma 07/12 ve bu oturumun raporu)

- YPP: bugün 1.000 abone + 4.000 saat ya da 90 günde 10M Shorts; 2027-02-01'den yeni başvuruda 8.000 saat/365 gün ya
  da 20M Shorts/90 gün (blog.youtube 2026-08-10).
- Shorts RPM ~$0,07-0,20 / 1.000 (AIR, 2026-09); eğitim uzun video medyanı ~$10. $500+/ay kazanan faceless kanalların
  %69'u yalnız uzun video, %7'si yalnız Shorts (Profitable, 2026-12-01).
- Inauthentic content kanal düzeyinde incelenir; Ocak 2026 dalgasındaki 16 kanalın ortak özelliği insan editoryal girdisi
  olmayan şablonlu yüksek hacim. Adı geçen tarih kanalı yok.
- Türkiye'den başka platform geliri: TikTok Creator Rewards kapalı; Facebook Content Monetization davetle (üçüncü taraf
  listeler Türkiye'yi uygun sayıyor, resmî doğrulama yok); Instagram/Snapchat kanıtsız.
- X gönderileri (Pixel Body, 2.5D stickman, Zelva, golf karakter): ortak ders, kanalın kimliği tek ve tanınır bir görsel
  format + tek bir dizi formülü. Rakamlar satıcıların beyanı, doğrulanmadı.

## 3. Hesap

10M Shorts / 90 gün = günde ~111K görüntüleme. Bugünkü ~500/Short ve haftada 9 Short ile günde ~650: 170 kat geride.
Abone dönüşümü ~1/1.000 Short görüntülemesi; 1.000 abone ~1M Short görüntülemesi ister. Para tek bir değişkene bağlı:
Short'un izlenme oranı (dağıtımı o açıyor). Uzun video bu kanalda izlenmiyor; 8.000 saat yolu bugün gerçekçi değil.

## 4. Kararlar (K-50, 2026-12-06)

1. **Niş değişmez.** Tarih/UFO'ya geçilmez: aynı fikir Inkwell'de denendi ve trend formatının beşte biri kadar izlendi.
   Gündem + gerçek fotoğraf bizim en iyi formatımız.
2. **Tazelik:** yayın günü Pzt/Çar/Cmt'ye bağlı değil; video üretildiği günün (sığmazsa ertesi günün) 21:50 UTC'sine
   gider (`yukle.siradaki_slot`). Haftada 3 video (K-49) koşu günleriyle korunur. Eski kural bir yeniden yüklemeden
   sonra her videoyu bir slot kaydırıyordu (John Wayne 3 gün, Dune 2 gün geç).
3. **Short seçimi izlenme oranına göre:** kesit seçicisi ilk sahnesi adı geçen kişiye dair somut, şaşırtıcı bir olgu
   (sayı, yaş, kilo, rekor) söyleyen ve son sahnesi onu bağlayan parçaları seçer (`senaryo.SISTEM_KESIT`).
4. **Ölçüt:** ~10 videoda (yaklaşık 2026-12-30) Short başına medyan görüntüleme ve izlenme oranı. Medyan ≥ 1.000 ve
   oran ≥ %60 ise sıklık artırılır (günlük koşu; OpenCode Go 12-19'da döner, Claude limitine yük azalır). Değilse
   görsel format işine geçilir (X dersleri: tanınır tek görsel kimlik). Format kararının nihai günü 2027-01-23 kalır.
5. **Uzun video** Short'ların kaynağı olarak üretilmeye ve yüklenmeye devam eder (aramadan gelen az trafik bedava);
   geliştirmeye emek gitmez.
6. Facebook Reels'e çapraz yayın: gelir beklentisi düşük, Scryne'ın Facebook sayfası açmasını gerektirir; ölçüt 4
   tutarsa açılır.

## 5. Sonra (aynı gün): ikinci kanal ve Claude (K-51, K-52)

- Scryne: "başka bir kanal açsam oraya tarih videoları, başka bir kanala da UFO videoları?" → tarih evet, UFO hayır.
  Tarih: bu hatta işlenen tek tarih konusu (Archaic Smile) Short'ta trend ortalamasında (480/291/806); konu eskimez,
  aramadan birikir; tarih/belgesel kazanan faceless kanalların en kalabalık nişi (Profitable, 506 kanal). Inkwell'i
  konu değil biçim batırdı (YZ suluboya, 37 sn, gpt-oss senaryosu). UFO: gerçek görsel yok (12-05 Bonet dersi:
  görselsiz bölüm manzara), olgu kapısı iddia ağırlıklı anlatıyı geçirmez; belgeli vakalar tarih havuzunda.
- **K-51:** "OpenCode Go'yu kullanmayalım, direkt Claude'dan yap." Go arka ucu kaldırıldı; Claude limiti dolunca
  oturum en çok 5,5 sa bekler. Bedel: iki kanalın koşuları Scryne'ın Claude limitini paylaşır; bu yüzden kanallar aynı
  gün koşmaz (trend Pzt/Çar/Cmt, tarih Sal/Per/Paz).
- **K-52:** tarih kanalı "Odd Chapters" (Roadmap Faz 21): trend motoru + kanal profili, havuz 343 konu.
