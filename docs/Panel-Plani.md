# Kanal Paneli: Plan (Faz 22)

> 2026-12-07. Scryne: "çok karıştı; aktif kanalları, istatistikleri ve videoları görebileceğim bir site." Bu belge plan;
> kod yazılmadı. Seçimler: dört ek bölüm (hat durumu, yayın takvimi, video detayı, gelir eşiği) ve "yayın odası" tonu.

## 1. Ne, kimin için

Tek kullanıcı (Scryne), tek soru: **"Kanallarım ne durumda, bugün bir şey ters mi?"** Panel açıldığında iki saniyede şunu
söylemeli: hangi kanal video attı, hangisi durdu, neyin izlendiği, sırada ne var, bir hat düştü mü.

Başlık veriden üretilir (premium §1). Örnek: "Bu hafta 3 kanal 21 video attı; izlenmelerin %64'ü Arena Lore'dan.
Trend koşusu yarın 09:00."

## 2. Kanallar (API'den 2026-12-07'de okundu)

| Kanal | Token | Hat | Son yükleme | Abone / toplam izlenme | Panelde |
|---|---|---|---|---|---|
| Arena Lore | `token_spor` | futbol + mma + boks (Actions, günde 3) | 12-07 | 13 / 9.281 | aktif |
| Why It's Everywhere | `token_trend` | trend (Pzt/Çar/Cmt 09:00) | 12-07 | 1 / 4.971 | aktif |
| One Ticket Back | `token_film` | film | 12-05 | 4 / 2.378 | aktif |
| Odd Chapters | yok | tarih (Sal/Per/Paz 09:00) | yok | yok | "yetki bekliyor" kartı |
| Inkwell Oddities | `token` | hikâye | 10-25 | 3 / 3.953 | "durdu" rafı (kısık) |
| Lanternbug Tales | `token_uzay` | uzay/masal | 10-20 | 0 / 193 | "durdu" rafı (kısık) |

Beş token'ın hepsinde `yt-analytics.readonly` kapsamı var, yeni yetki gerekmiyor. Kanal listesi kodda değil,
`panel/kanallar.toml`'da durur: token dosyası, görünen ad, renk, hatlar, durum. Odd Chapters token'ı gelince yalnız bu dosyaya
bir satır eklenir.

## 3. Mimari

- **Yerel, yalnız `127.0.0.1`.** Token'lar bu makinede; panel internete açılmaz, `site/`'e (gizlilik/şartlar sayfaları)
  girmez. Token ve API çağrısı yalnız sunucuda; tarayıcı yalnız hazır JSON görür.
- **Sunucu:** `otomat/panel/sunucu.py`, Python stdlib `ThreadingHTTPServer`, port 8765. Yeni bağımlılık yok (Google
  istemcisi zaten var). Kokpit'in Çalıştır düğmesine `uv run python -m otomat.panel` olarak kaydedilir.
- **Ön yüz:** `panel/` altında derleme adımı olmayan HTML + CSS + ES modülleri. Gerekçe: tek ekranlı yerel araç, Python
  projesine Node araç zinciri eklemek bakım yükü. Sayaç için NumberFlow'un web bileşeni, çekmece için yerel `<dialog>`,
  grafikler elle SVG (kütüphane yok; dokular premium §4 tariflerinden).
- **Önbellek:** `calisma/panel/onbellek.json` (git dışı). Panel açılınca veri 30 dakikadan eskiyse arka planda tazelenir,
  bu arada eldeki veri gösterilir. "Tazele" düğmesi var. Video detayı tıklanınca çekilir ve 6 saat saklanır.

### Uç noktalar

| Yol | Döner |
|---|---|
| `GET /api/ozet` | kanallar, KPI'lar, videolar, takvim, eşikler, hat durumu, tazelik damgaları |
| `POST /api/tazele` | arka plan tazelemeyi başlatır; `GET /api/ozet` içindeki `tazeleniyor` alanı izlenir |
| `GET /api/video/<id>` | tek videonun Analytics detayı (tutma eğrisi, ilk 7 gün, trafik) |

## 4. Veri kaynakları

| Bölüm | Kaynak | Not |
|---|---|---|
| Kanal sayıları | Data API `channels.list` (statistics, snippet, brandingSettings) | canlı |
| Video listesi | uploads playlist → `videos.list` (snippet, statistics, status, contentDetails) | `status.publishAt` zamanlanmışları verir; süre ≤ 3 dk ise Short |
| Günlük seri | Analytics `reports.query` gün boyutu, 90 gün: views, estimatedMinutesWatched, subscribersGained, `creatorContentType` | **48–72 saat geride**; panel bunu açıkça yazar |
| Video detayı | Analytics `video==ID`: averageViewPercentage, averageViewDuration, günlük views (ilk 7 gün), `elapsedVideoTimeRatio` ile tutma eğrisi | Short'ta tutma eğrisi az izlenmede boş gelebilir, boş durum tasarlanır |
| Hat durumu | `.claude/nobet.json` iş listesi + `Get-ScheduledTask Otomat-*` (sonraki koşu, son sonuç) + `gh run list` (Günlük üretim) + `calisma/*/gunluk.log` son satırı + çalışan `otomat.trend.uretim` süreci | "şu an render ediliyor" canlı noktası süreçten gelir |
| Takvim | zamanlanmış/private videolar (`publishAt`) + üretilmiş ama yüklenmemiş işler (yetkisi olmayan kanalda biriken videolar) | 14 günlük şerit |
| Gelir eşiği | 90 gün Shorts izlenmesi (`creatorContentType==SHORTS`), 12 ay uzun video izlenme saati, abone | eşikler `panel/kanallar.toml`'da, aşağıya bak |

**Kota:** tam tazeleme kanal başına ~5–8 Data API birimi (günlük limit 10.000), Analytics ayrı kota. Sorun beklenmiyor;
ilk koşuda ölçülüp buraya yazılacak.

**Gelir eşiği belirsizliği:** üçüncü taraf kaynaklara göre iki yol var: genişletilmiş (500 abone + 3 public video +
3M Shorts/90 gün ya da 3.000 saat) ve tam (1.000 abone + 10M Shorts/90 gün ya da 4.000 saat). vidIQ 2027-02-01'den itibaren
eşiklerin iki katına çıkacağını yazıyor (20M / 8.000 saat); resmi sayfada doğrulanamadı. Bu yüzden eşikler config'de durur,
panelde "Studio'daki 'geçerli' sayı API'dekinden düşük olabilir" notu yer alır. Kesin değer Studio → Para kazan ekranından
alınır.

## 5. Ekran (yayın odası)

Koyu, nötr zemin. Her kanalın rengi yalnız kendi alanında görünür (kart kenarı, sparkline vurgusu, video hapı); sayfanın
geneli tek renkli değildir. Bu, premium §5'teki "tek marka vurgusu" kuralının bilinçli istisnasıdır: kategori kodlaması
var (kanal), o yüzden renk anlam taşır.

Yukarıdan aşağı:

1. **Başlık satırı:** veriden cümle + tazelik ("Güncellendi 4 dk önce · Analytics 2 gün geride · 5 kanal"). Sağda Tazele.
2. **Hafta şeridi (4 KPI):** 7 günlük izlenme (önceki 7 güne göre delta çipi), kazanılan abone, izlenme saati, yayınlanan
   video. Her birinde bağlam satırı ve 28 günlük mikro grafik.
3. **Kanal kartları:** aktif kanallar büyük kart: banner şeridi + avatar, büyük sayı (28 gün izlenme), bağlam
   ("son video 3 sa önce · bu hafta 7 video"), **28 günlük nokta matrisi** (her gün bir hücre; doluluk izlenme, yükleme
   günü işaretli). Durmuş kanallar altta kısık bir rafta, "yetki bekliyor" Odd Chapters'ın kartı taranmış.
4. **Video duvarı:** kapak ızgarası; sekmeli filtre ("Tümü 132 · Arena Lore 79 · …"), tür (Short / Uzun), sıralama (yeni,
   izlenme, izlenme oranı). Kapakta izlenme, oran hapı ve yayın durumu hapı (Public / Zamanlandı Pzt 21:50 / Private).
   Short kapağı 9:16, uzun video 16:9; ikisi aynı ızgarada satır yüksekliği bozulmadan durur.
5. **Sağ bağlam paneli (geniş ekranda), altta (dar ekranda):**
   - **Hat durumu:** her iş için ad, sonraki koşu (geri sayım), son sonuç hapı (tamam / düştü + log satırı), çalışıyorsa
     canlı nokta.
   - **Yayın takvimi:** 14 günlük şerit, "şimdi" çizgisi, zamanlanmış videolar kanal renginde, boş yayın günleri taranmış.
   - **Gelir eşiği:** kanal başına ölçek çentikli ilerleme, kesikli hedef çizgisi, "bu hızla ~N ay" projeksiyonu taranmış
     dolguyla.
6. **Video detayı (sağdan çekmece):** oynatıcı (public ise YouTube embed, değilse yerel mp4 varsa o, yoksa kapak), 4 KPI,
   tutma eğrisi, ilk 7 gün çubukları, **kanal medyanına göre kıyas** ("kanal medyanının 2,3 katı izlendi"), Studio'da aç.

**Ürün imzası (§13):** kanalların kendi kapak görselleri ve kanal renkleri. Video duvarı ekranın görsel çapası; panel
başka bir ürünün panosu gibi durmaz, çünkü içerik bu kanalların kendi işi.

**Durumlar:** ilk açılış (önbellek yok, iskelet), tazeleniyor, token düştü ("Why It's Everywhere'ın yetkisi düştü. Veri
12-05'ten. Yeniden yetki: `…` komutu"), API kotası, Analytics boş (yeni video), kanal hiç video atmamış.

**Kanal renkleri (marka dosyalarından):** Arena Lore `#FF5A3D` (MMA serisi; seri renkleri futbol `#FFD84D` / boks
`#FFB703` video hapında), Why It's Everywhere `#FFD60A`, Odd Chapters `#E5533D`, Inkwell `#FFD84D`, Lanternbug `#FFB703`,
One Ticket Back avatardan çıkarılacak. Çakışan sarılar (Inkwell, Lanternbug, Arena serileri) P0'da ayrıştırılır.

## 6. Uygulama adımları

| Adım | İş | Bitti kriteri |
|---|---|---|
| P0 Yön | `referans-tarama`: YouTube Studio, vidIQ, Social Blade, Spotify for Artists, TubeBuddy'nin gerçek ekranları + Scryne kütüphanesinden 2–3 panel. Aynı örnek veriyle 3 prototip (ton ekseni dahil) | Scryne bir yönü seçti; `panel/DESIGN.md` yazıldı ve `designmd lint` temiz |
| P1 Veri | `otomat/panel/veri.py`: toplayıcı, `kanallar.toml`, önbellek, hat durumu okuyucu; sahte API ile testler | `python -m otomat.panel.veri` 5 kanalın JSON'unu üretiyor; kota ölçüldü; token düşme ve boş Analytics testli |
| P2 Sunucu | `otomat/panel/sunucu.py` + uç noktalar, arka plan tazeleme | üç uç nokta HTTP ile doğrulandı; yalnız 127.0.0.1 dinliyor |
| P3 Ana ekran | başlık, hafta şeridi, kanal kartları, video duvarı + filtre/sıralama | gerçek veriyle 1440 ve 390'da bakıldı |
| P4 Ek bölümler | hat durumu, takvim, gelir eşiği, detay çekmecesi | her biri gerçek veriyle açılıyor, boş/hata durumları görüldü |
| P5 Doğrulama | `break-ui`, `fixing-accessibility`, `web-design-guidelines`, premium §14 listesi, `gorsel-dogrulama` (4 genişlik), Kokpit Çalıştır kaydı | çıkış 0; liste maddeleri işaretli ya da gerekçeli; Scryne panelden bir videoyu açıp detayına baktı |

## 7. Riskler

- **Analytics gecikmesi:** bugünün videosunun oranı yok. Data API'nin canlı izlenmesi gösterilir, oran "2 gün sonra"
  diye yazılır.
- **Private videoların kapağı:** `i.ytimg.com` private kapağı vermeyebilir; `calisma/*/kapak/kapak.jpg` varsa o kullanılır.
- **Token düşmesi:** sessizce eski veri gösterilmez; kart bunu söyler ve son başarılı tarihi verir.
- **"Hat durumu" Windows'a bağlı:** `Get-ScheduledTask` ve süreç okuma yalnız bu makinede çalışır; zaten yerel araç.
