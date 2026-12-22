---
proje: Otomat
created: 2026-10-02
type: roadmap
status: aktif
---
# Otomat — Roadmap

Durum sütunu session-start hook'u tarafından otomatik okunur — format bozulmasın:
⏳ Bekliyor / 🔄 Devam Ediyor / ✅ Tamamlandı.

| Faz | Adı | Durum | Bitti Kriteri |
| --- | --- | --- | --- |
| 24 | 3D şehir gelişimi (global kanal) | 🔄 Devam Ediyor | Chicago örneği (76 sn) uçtan uca üretildi, kareleri ve olguları denetlendi, CityEons'la yan yana kıyaslandı; geçerse ilk tam video (8-10 dk), hat `otomat/sehir` altında testli; global kanal açıldı ve yetkilendi; ilk 6 videonun sayılarıyla karar yazıldı · **12-22 yön:** Scryne Chicago filmini izlenir bulmadı, yayınlanmadı; yeni biçim tek yapı + tek çelişkili soru + anlatıcı (araştırma 21), Brooklyn kesonu örneğini (23 sn) Scryne beğendi ("en iyi haline getirene kadar devam et"); tam film (7:05, 46 sahne) 12-22 20:40'ta bitti ve denetlendi, Scryne'ın izlemesi bekleniyor |
| 1 | İskelet ve sağlık | ✅ Tamamlandı | Private repo `Scryne/Otomat`; CI (ruff + pytest + duman koşusu) yeşil; `.github/dependabot.yml` (uv); `config/modeller.toml`; Actions runner'da qwen3:4b + Kokoro + render süresi ölçülmüş ve yazılmış |
| 2 | Veri ve olgu motoru | ✅ Tamamlandı | USGS, World Bank, Eurostat adaptörleri; her biri ≥ 20 farklı olgu paketi üretir (kaynak URL, zaman, hash); sözleşme testleri kayıtlı gerçek yanıtla; tekrar engeli çalışıyor |
| 3 | Görsel motor | ✅ Tamamlandı | Nokta harita, koroplet, sıralı çubuk şablonları; 1080×1920, bölgesel zoom, atıf köşesi; her şablondan 3 gerçek-veri videosu kare kare kontrol edildi; görsel kimlik `DESIGN.md`'de |
| 4 | Anlatım ve kapılar | ✅ Tamamlandı | Olgu şablon havuzu (tip başına ≥ 5 varyant); LLM kanca/başlık (yer tutucu); anlamsal hakem seçimi 30 etiketli cümleyle ölçüldü (yerel vs Jev, D-8); TTS + kelime zamanlı altyazı; 10 uçtan uca video, kapı sonuçları raporlu |
| 5 | Yayın ve audit | ✅ Tamamlandı | Scryne D1–D3'ü yaptı; OAuth "In production"; yükleyici + planlama + 5 dilli metadata + altyazı; GitHub Pages'ta uygulama/gizlilik/şartlar; audit başvurusu gönderildi; ilk video gerçek kanalda (private-kilitli olsa bile); Plan B paketi çalışıyor |
| 6 | Geri besleme ve işletim | ✅ Tamamlandı | Analitik toplayıcı; faktörlü Thompson sampling (konu, kanca); günlük cron 3 gün kesintisiz; haftalık rapor; `invalid_grant` ve koşu hatası alarmı |
| 14 | Hikâye motoru (format değişimi) | ✅ Tamamlandı | `otomat/hikaye` main'de; Earth (gerçek tuhaf hikâye) ve Orbit (Ezop, genel kitle; K-24) için her kanaldan ≥ 2 uçtan uca video senaryo + kare + ses kontrolünden geçti; günlük koşu iki kanalda yeşil (alarmsız); test + CI yeşil |
| 15 | Kanal kimliği dönüşümü | ✅ Tamamlandı | Scryne kanalları yeniden adlandırdı (Inkwell Oddities Stories, Lanternbug Tales) ve profil resmini yükledi; banner, açıklama (5 dil), anahtar kelime API ile yeni kimlikte; Orbit kanal düzeyinde MFK değil (K-24, 10-13; eski masal videoları video düzeyinde MFK); `kanal.toml` adları YouTube'la aynı; eski veri videoları private |
| 16 | Kart biçimi ve izlenme deneyi | ✅ Tamamlandı | Earth kart biçiminde (K-25) ≥ 5 video yayında; her birinin ilk saniyeleri geçen oranı (engaged / görüntüleme) ve ortalama izlenme %'si (döngü; görüntüleme tekrarı sayar) ölçüldü ve sahneli dönemle (%25-38) kıyaslandı; karar yazıldı: oran ≥ %50 → günde 3 video (slot kimliği), değilse biçim yeniden; Orbit'in genel kitle haftası (10-15'ten) değerlendirildi, kart mı sahne mi kararı yazıldı (Orbit K-33 ile durdu; Earth K-35 ile durdu) |
| 17 | Uzun animasyonlu hikâye (film hattı) | ✅ Tamamlandı (12-22: durduruldu, K-54) | `otomat/film` main'de (senaryo denetimi, yerel FLUX.2 klein karakter kartı + sahne, Wan 2.2 i2v, Chatterbox anlatım + Whisper kapısı, kurgu, kapak, bölümlü açıklama), test + CI yeşil; pilot (Violet Jessop) kare, ses ve olgu denetiminden geçti; yayın yolu deneyle seçildi (K-30) ve pilot One Ticket Back'te public; ikinci ve üçüncü film farklı yapıda yayında |
| 18 | Film ölçümü ve biçim kararı | ✅ Tamamlandı (11-25: ölçülemedi, gösterim yok; yeni film yok, karar Faz 8'de) | İlk üç filmin (Klondike, Violet Jessop, Lowell) yayın + 7 günlük sayıları haftalık film raporunda (görüntüleme, ortalama izlenme %, 30. sn'de kalan, abone, trafik kaynağı; gösterim ve tıklama oranı Studio'dan); biçimler (What if you / kişi) yan yana; Faz 18 detayındaki önceden yazılmış eşiklerle karar yazıldı (biçim, giriş, kapak/başlık, süre); kapak ya da başlık değişecekse planlı filmlere API ile uygulandı; üçüncü ayın dört konusu bu karara göre seçildi |
| 19 | Spor Shorts kanalı (Arena Lore) | ✅ Tamamlandı (12-22: durduruldu, K-54) | Üç seri (futbol, mma, boks) profili, TypeSafe ile süzülmüş havuzlar (seri başına ≥ 120 hikâye) ve `spor` senaryo türü main'de, test + CI yeşil; her seriden ≥ 1 uçtan uca video senaryo, kare (gerçek kişi benzeri, logo, yazı, kan yok) ve ses denetiminden geçti; Scryne kanalı açtı, Buffer'a bağladı ve yetki verdi (ayrı günler); üç seri matriste, ilk planlı videolar public (oturumsuz doğrulandı); 14 gün kesintisiz günde 3 video; Faz 19 detayındaki ölçüm ve devam kuralı yazıldı |
| 20 | Küresel trend açıklayıcı kanalı (Why It's Everywhere) | ✅ Tamamlandı (12-22: durduruldu, K-54) | `otomat/trend` main'de (radar, kaynak, TypeSafe eleme + LLM editör, senaryo + olgu denetimi, Qwen3-TTS anlatıcı + kelime zamanı, ACE-Step müzik, HyperFrames kurgu + 2.5D parallax, görsel eleştirmen, kapak, dikey kesitler), test + CI yeşil; en az iki gerçek trend konusunda uçtan uca video + 3 kesit kare, ses ve olgu denetiminden geçti; Scryne kanalı ayrı Google hesabında açtı ve yetki verdi (ayrı günler); ilk video public; günlük/iki günlük zamanlanmış koşu; Faz 20 detayındaki ölçüm ve devam kuralı yazıldı |
| 21 | Tarih kanalı (Odd Chapters) | ✅ Tamamlandı (12-22: durduruldu, K-54) | Trend motoru kanal profiliyle iki kanala açık (`otomat/trend/profil.py`), tarih havuzu (`kanallar/tarih/havuz.json`, ≥ 300 konu) ve editörü main'de, test + CI yeşil; ilk tarih videosu + 3 kesit kare, ses ve olgu denetiminden geçti; Scryne kanalı ayrı Google hesabında açtı, telefonla doğruladı ve yetki verdi (ayrı günler); kimlik (banner, açıklama, profil) uygulandı; `Otomat-Tarih-gunluk` Sal/Per/Paz 09:00 açık; ilk public videodan ~10 video sonra K-50 ölçütüyle (Short medyanı, izlenme oranı) karar yazıldı |
| 23 | Uzun belgesel: tek kanal, tek format (K-53) | ✅ Tamamlandı (12-22: durduruldu, K-54) | Spike: bir 30-35 dk "X Was Stranger Than You Think" belgeseli (büyük, bilinen konu) uçtan uca üretildi; süre, render saati, Claude limiti, görsel havuzu, tekrar oranı ve slayt hissi ölçülüp Faz 23 detayına yazıldı; spike geçtiyse hat main'de ve `Otomat-Tarih-gunluk` yeni formatla açık; Odd Chapters'ı Scryne açtı ve yetki verdi; ilk 10 videonun Browse+Suggested payı, TO ve ortalama izlenme süresi Studio'dan okunup karar yazıldı |
| 22 | Kanal paneli (yerel site) | ✅ Tamamlandı (12-22: kapsamdan çıktı, K-54) | Plan `docs/Panel-Plani.md`; P0 yönü Scryne seçti ve `panel/DESIGN.md` lint temiz; `python -m otomat.panel` 127.0.0.1'de aktif kanalları, videoları (kapak + izlenme + oran), hat durumunu, 14 günlük takvimi, gelir eşiğini ve video detay çekmecesini gerçek veriyle gösteriyor; token düşme/boş Analytics durumları testli; `gorsel-dogrulama` 4 genişlikte çıkış 0; Kokpit Çalıştır'a kayıtlı |
| 7 | Gerçek kullanım | ✅ Tamamlandı (12-22: kapsamdan çıktı, K-54) | Final-Doküman'daki "bitti = kullanıldı" cümlesi film hattıyla gerçekleşti: bir ayın 4 filmi + 12 kesiti planlandığı saatte, kaçan ve çift olmadan yayına çıktı; haftalık film raporu 4 hafta üst üste kendiliğinden düştü; yayın ve rapor tarafında kod müdahalesi yok (sayaç Faz 18 kararından sonraki ilk planlı filmle başlar); Scryne'ın dokunuşu haftada ≤ 10 dk; bulgular roadmap'e işlendi |
| 8 | Öldürme kriteri değerlendirmesi (tetiklemeli) | ✅ Tamamlandı (12-22: kapat) | One Ticket Back, ilk public filmden (10-24) 8 hafta sonra (12-19): Faz 8 detayındaki eşik ölçüldü; karar (sürdür / biçim değiştir / kapat) yazıldı |
| 9 | Kesitlerin çapraz yayını (koşullu) | ✅ Tamamlandı (12-22: kapsamdan çıktı, K-54) | Faz 8 "sürdür" derse: film kesitleri Facebook/Instagram Reels'e, filmin bağlantısıyla; ölçüm haftalık raporda |
| 10 | Çok kanal temeli | ✅ Tamamlandı | Kanal profili (`kanallar/<id>/kanal.toml`), motor kanaldan habersiz; Actions matrisi (kanal başına iş, alarm, Release); Earth'ün davranışı değişmedi (regresyon testi + bir temiz günlük koşu main'de) |
| 11 | Kanal 2: Orbit Ruler (uzay) | ✅ Tamamlandı | JPL CAD + Exoplanet Archive; `yakin_gecis` + `olcek` şablonları, ayrı kimlik/ses/saat; 6 tipte uçtan uca video kare ve ses kontrolünden geçti; Scryne kanalı açtı ve Buffer'a bağladı (ayrı günler); token secret'ta; matrise eklendi; ilk planlı video public (oturumsuz doğrulandı) |
| 13 | Portföy işletimi | ✅ Tamamlandı | Haftalık raporda kanallar yan yana (üretim, izlenme, abone, kota: Buffer istekleri, API birimleri, Actions dakikası); kanal başına öldürme kriteri (K-14) raporda |

## Faz Detayları

Faz 1 ve "Gerçek kullanım" şablonla gelir: biri projenin sessizce çürümesini engeller, öbürü "bitti"yi kullanıma
bağlar. Aradaki fazlar projeye özeldir. Kararların gerekçesi `docs/Final-Dokuman.md` ve `docs/Proje-Fikri.md`
(Denetim D-1…D-10).

### Faz 24: 3D şehir gelişimi (2026-12-22, K-54)
- **K-54:** Önceki bütün formatlar (film, spor, trend, tarih/belgesel) bırakıldı; Scryne: "önceden yaptığımız videolarla ilgili
  herşeyi unut". YouTube sürer, tek kol: şehirlerin yüzyıllar içindeki gelişimi, gerçek bina verisiyle 3D. Kanal globaldir:
  İngilizce ekran yazısı, metrik + feet, dünyanın her yerinden şehir, çok dilli başlık. Dosyalar silinmedi.
- **Kanıt ve ölçüm:** `docs/arastirma/20-3d-sehir.md`. Kod (spike): `spikes/sehir/`; çıktı `calisma/sehir/`.
- **Bırakma kuralı:** ilk 6 tam videonun hiçbiri 28 günde 10.000 izlenmeyi geçmezse biçim yeniden açılır.

**Durum 2026-12-22 sabah:** 8 dk 6 sn'lik Chicago filmi bitti ve denetlendi, ikinci kıyas yazıldı (araştırma 20): yayına aday. Başlık, bölümler,
9 dil ve iki kapak adayı hazır. Kalan: Scryne'ın izleyip dinlemesi, global kanalın açılması, hattın `otomat/sehir` altına testli taşınması, ikinci şehir.

### Faz 1: İskelet ve sağlık
- **İşler:** `uv init` paket yapısı (`otomat/` altında `veri`, `anlati`, `gorsel`, `ses`, `yayin`, `haydut`, `rapor`);
  ruff + pytest; `.github/workflows/ci.yml` (lint, test, duman: tek videoluk kuru koşu, yüklemesiz);
  `.github/dependabot.yml` (`uv`); `config/modeller.toml` (qwen3 etiketi, Kokoro sürümü + hash); Actions'ta Ollama
  kurulumu ve model cache'i; private repo + Dependabot uyarıları. Spike kodu `spikes/`te kalır, ürün kodu yeniden yazılır.
- **Ölçülecek:** runner'da qwen3:4b ile 5 kanca üretim süresi, Kokoro 30 sn ses süresi, render süresi, cache geri yükleme
  süresi, toplam koşu dakikası → ayda dakika bütçesi.
- **Bitti Kriteri:** tablodaki gibi; ölçümler bu bölüme yazılır.
- **Ölçümler (2026-10-02, ubuntu-latest private runner, 7,8 GiB RAM):**

  | Model | Isınma | Kanca (5 deneme) | Kokoro 16 sn ses | Render 30 sn 1080×1920 |
  | --- | --- | --- | --- | --- |
  | qwen3:4b | 61,8 sn | 60–250 sn | 13,1 sn | 28,3 sn |
  | gemma3:4b | 16,6 sn | 3,0–4,5 sn | 8,5 sn | 19,2 sn |
  | qwen3:4b-instruct | 5,2 sn | 3,3–4,6 sn | 9,0 sn | 20,7 sn |

  Ollama kurulumu + model çekme ilk koşuda ~1,5 dk; ölçüm adımı ~1 dk. Günlük koşu tahmini 3–5 dk → ayda ~150 dk
  (kota 2.000 dk).
- **Notlar:**
  - `qwen3:4b` etiketi `think:false`'u yok sayıp düşünme metni üretti (yanıtlar "Hmm, the user wants…" ile başlıyor),
    kanca başı dakikalar sürdü. **Karar:** `qwen3:4b-instruct` (düşünmesiz, Apache-2.0) varsayılan, `gemma3:4b` yedek.
    Lokaldeki `qwen3:8b` aynı ayarla düşünmüyordu: etiketler zamanla farklı modellere işaret edebiliyor → model kimliği
    config'te ve sağlık nöbetinde, kod LLM yanıtının düşünme metniyle başlamadığını da kontrol etmeli (Faz 4).
  - Kanca çeşitliliği iki modelde de zayıf (5 denemede 3 kez aynı kalıp) → Faz 4'te kanca kalıbı parametreli istem,
    sıcaklık ve tekrar süzgeci.
  - İlk push'ta lint hatası: ölçüm dosyası CI adımları yerelde koşulmadan push edildi. Kural zaten vardı, uygulanmadı.
  - GitHub token'ı `workflow` kapsamı olmadan `gh repo create --push` reddetti; düz `git push` (Git Credential Manager) geçti.

### Faz 2: Veri ve olgu motoru
- **İşler:** adaptör arayüzü (`olgu_paketleri() -> list[OlguPaketi]`); USGS (son 30 gün, ülke bazında en güçlü,
  yıllık sayım), World Bank (askerî harcama/GSYH, borç, yaşam süresi, nüfus… gösterge listesi config'te), Eurostat
  (eğitim, GSYH, nüfus göstergeleri); ülke kodu eşleme (ISO A3 ↔ Natural Earth ↔ Eurostat geo); SQLite şeması;
  tekrar engeli (60 gün).
- **Bitti Kriteri:** tablodaki gibi.
- **Sonuç (2026-10-02):** canlı toplayıcı 105 benzersiz paket: USGS 40 (38 bölge + dünya 30 gün + yılın en güçlü 10'u),
  World Bank 35 (12 gösterge × en yüksek/en düşük/en çok artan), Eurostat 30 (10 veri seti). Sözleşme testleri
  `tests/veri/kayit/` altındaki kırpılmış gerçek yanıtlarla (16 test). Tekrar engeli: hash ya da anahtar 60 gün.
- **Notlar:**
  - World Bank'ta askerî harcama kodu `MS.MIL.XPND.GD.ZS` (hafızadan yazdığım `.GD.PT` geçersizdi) — gösterge kodları
    hep canlı uçla doğrulanır.
  - USGS bölge adları normalize edilmeli: "Japan" / "Japan region", "Fiji" / "Fiji Islands" / "Fiji region" aynı bölge.
    Okyanus sırtları (Mid-Atlantic Ridge vb.) "senin ülken" çerçevesine girmez, ayıklanıyor.
  - Hassas içerik: askerî harcamada 1. sıra Ukrayna (%34,5, savaş). Faz 4 politika listesi savaş/ölüm çerçevesini
    nötr tutmalı ("military spending" veridir, yorum değil).
  - Kaynak API'lerin şeması değişirse adaptör sessizce az paket üretebilir → Faz 6'da günlük paket sayısı alarmı.

### Faz 3: Görsel motor
- **İşler:** üç şablon; kamera/zoom; ilk 1 sn'de kancayı görsel olarak taşıyan açılış; tipografi (OFL font) ve renk
  kimliği (`DESIGN.md`); kapak karesi; atıf köşesi.
- **Bitti Kriteri:** tablodaki gibi; kareler `gorsel-dogrulama` mantığıyla (taşma, okunurluk) gözle kontrol.
- **Sonuç (2026-10-02):** `otomat/gorsel/` — `sahne` (kanca kartı, başlık, atıf, güvenli alan), `nokta_harita` (bölge
  videosunda 2 sn yakınlaşma + 5° ızgara), `sirali_cubuk` (10→1 geri sayım, 1. sıra turuncu, ortanca çizgisi), `koroplet`
  (dünya/Avrupa, rank tabanlı beşte birlik tonlar + sınır değerleri, ilk 3 turuncu kenar, küçük ülkeler halka).
  `ornekler.py` 9 gerçek-veri videosu üretti (3 × şablon), her biri 4 kontrol karesiyle incelendi; 30 sn video ~25 sn.
  Kimlik `DESIGN.md` frontmatter'ından okunuyor (tek kaynak), lint 0 hata/0 uyarı; renkler dataviz doğrulayıcısından geçti.
- **Notlar:**
  - İlk turda bulunan ve düzeltilen kusurlar: okyanus bölgesinde (Tonga) boş harita → ızgara; üç satırlık başlık Avrupa
    haritasına çarpıyordu → içerik üst sınırı başlığın gerçek yüksekliğinden hesaplanıyor; dünya koropleti dikeyde kısa →
    altına büyük ilk-3 listesi; rank tabanlı renk + min/max lejant yanıltıcıydı → beşte birlik sınır değerleri.
  - World Bank "ülke" listesinde Macao, Hong Kong gibi bölgeler var; nüfus yoğunluğunda ilk 3'ün üçü de harita üstünde
    nokta kadar. Faz 4: kapsam ifadesi "countries and territories"; haydut bu tür paketlerde çubuk şablonunu seçebilir.
  - `npx @google/design.md` yine zaman aşımına düştü; paket scratchpad'e kurulup `.bin/design.md` ile çalıştı.

### Faz 4: Anlatım ve kapılar
- **İşler:** olgu tipi → cümle şablon havuzu; LLM istemleri (kanca kalıbı parametreli); sayı/tutucu kapısı; anlamsal
  hakem (olgu paketi + cümle → destekleniyor mu); politika listesi (yasak ifade, tıbbi/siyasi iddia); Kokoro;
  Whisper kelime zamanları; yakılmış altyazı + SRT.
- **Ölçüm (D-8):** 30 cümle (15 doğru, 15 bilerek bozulmuş: yanlış nicelik, yanlış bağlam, veride olmayan iddia) →
  yerel hakem ve Jev'in yakalama/yanlış alarm oranı. Maliyetli seçenek K-1 gereği elenir.
- **Bitti Kriteri:** tablodaki gibi.
- **Sonuç (2026-10-02):**
  - `otomat/anlati/`: `olgu_cumleleri` (6 olgu tipi × 5 varyant, sayılar koddan), `anlatim` (LLM kanca + başlık,
    yer tutuculu; kanca ve başlık ayrı kapıdan geçer, 3 denemede geçemeyen parça `yedek`ten gelir, kaynak kayda geçer),
    `kapilar` (tutucu/rakam/yazıyla sayı, politika listesi, anlamsal hakem), `ses.py` (Kokoro, cümle başına seslendirme →
    kesin cümle zamanları), `uretim.py` (uçtan uca, `meta.json` + `ozet.json`).
  - **Hakem ölçümü** (`hakem_olcum.py`, `tests/veri/hakem_30.json`: 17 doğru, 13 bozuk cümle):

    | Hakem | Yanlışı yakalama | Doğruya yanlış alarm |
    | --- | --- | --- |
    | qwen3:4b-instruct, istem v1 | 13/13 (%100) | 9/17 (%53) |
    | **qwen3:4b-instruct, istem v2** | 12/13 (%92) | 3/17 (%18) |
    | gemma3:4b, istem v2 | 4/13 (%31) | 0/17 (%0) |

    v2 seçildi; kaçırdığı tek cümle ("because of regional threats") politika kapısında yakalanıyor → birlikte 13/13.
    Jev ölçülmedi: ücretli (istek başı ~$0,00003), K-1 gereği Scryne'ın anahtarından harcama yapılmadı.
  - **10 uçtan uca video** (`calisma/uretim/2026-10-02/`): 10/10 üretildi; 20 parçanın (10 kanca + 10 başlık) 16'sı LLM'den
    (kanca 9/10, başlık 7/10), 4'ü yedekten. Video 19–35 sn. Yerel süre/video: anlatım 2–7 sn, ses 5–10 sn, görsel 17–34 sn. Bir videonun sesi
    Whisper'la geri döküldü: ekran metniyle birebir ("€4,800" → "4,800 euros").
- **Notlar:**
  - Altyazı Whisper kelime zamanı yerine **cümle zamanı + karakter orantısı**: her cümle ayrı seslendirildiği için
    cümle sınırları kesin; runner'da Whisper adımı yok. Kelime düzeyinde senkron gerekirse v2.
  - Kanca kartı süresi seslendirilen kancaya göre 1,5–3 sn (DESIGN.md'deki sabit 1,5 sn güncellendi).
  - Model ilk denemede örnek başlığı kopyaladı (küresel videoya "Indonesia"); hakem bunu yakaladı. Örnekler konudan
    uzak tutuldu, başlık "konunun tamamını anlatmalı" kuralı eklendi.
  - Testler bir kapı açığı yakaladı: "thousands" (çoğul) yazıyla-sayı kapısından geçiyordu.
  - Bash heredoc içinde `
` kaçışı iki kez gerçek satır sonuna dönüştü (hafızadaki tuzak); kod düzenlemeleri artık
    yalnız Write/Edit ile.
  - Kalite izlemesi: bazı kancalar tuhaf ("How did Indonesia shape the planet's tremors?"); "This Year" geçmiş 365 gün
    için hafif yanlış. Haydut verisi (Faz 6) hangi kalıbın tuttuğunu gösterecek.

### Faz 5: Yayın ve audit
- **Scryne dokunuşları:** D1 kanal + kanal e-postası, D2 Google Cloud projesi + OAuth onayı, D3 audit formu
  (`docs/Dokunus-Noktalari.md`; her biri için adım adım rehber bu fazda yazılır).
- **İşler:** OAuth akışı (yerelde bir kez, refresh token → Actions Secret); yükleyici (`videos.insert` + `publishAt`);
  `localizations` (EN, ES, PT, DE, FR); `captions.insert` (5 dil); GitHub Pages; audit başvuru metni; Plan B: haftanın
  videoları + metadata dosyası Actions artifact'ı olarak, Studio'da toplu yükleme rehberi.
- **Bitti Kriteri:** tablodaki gibi.
- **Durum (2026-10-02):** hesap gerektirmeyen kısım bitti; Scryne'ın D1–D3'ünü ve site onayını bekliyor.
  - Yazılan: `otomat/yayin/youtube.py` (OAuth masaüstü akışı, `videos.insert` + `publishAt` + `localizations`,
    `captions.insert`, `invalid_grant` hatası), `ceviri.py` (ES/PT/DE/FR; kapı: çeviride rakam kümesi kaynakla aynı),
    `srt.py`, `hazirla.py`, `otomat/gunluk.py` + `.github/workflows/gunluk.yml` (her gün 06:17 UTC; `OTOMAT_YAYIN=teslim`
    iken Plan B: videolar haftanın GitHub Release'ine), `docs/rehber/youtube-kurulum.md` (D1–D3 adım adım),
    `docs/rehber/audit-basvurusu.md` (form metni), `site/` (uygulama sayfası, gizlilik, şartlar; kişisel veri yok).
  - Çeviri ölçümü: 10 video × 4 dil = 40 çiftin 36'sı kapıdan geçti (%90); geçemeyen dil o videoda atlanır.
  - Yerel günlük koşu uçtan uca geçti (teslim modu): 105 paket → seçim → 27 sn video → 4 dil → teslim klasörü.
  - **Runner koşusu geçti** (2026-10-02, workflow_dispatch): toplam ~14 dk (Ollama 1 dk, üretim 12 dk), video haftanın
    Release'ine (teslim-2026-H40) eklendi, durum ve rapor repoya commit'lendi. Ayda ~420 dk (kota 2.000).
  - **D1 ✅ D2 ✅ (2026-10-02):** kanal **Earth in Numbers** (UC6vokENR8hP2Yo1UdZSqdiQ), Cloud projesi `otomat-510419`
    (no. 93875631034), OAuth uygulaması Otomat "In production" (doğrulanmamış), token + istemci GitHub Secrets'ta.
    Site public: https://scryne.github.io/otomat-site/ (yayın-öncesi taraması 0 bulgu). Kanal ülkesi boş (Scryne kararı).
  - **İlk API yüklemesi ✅:** `DBVL_Cakzbw` private; 5 yerelleştirme (en/es/pt/de/fr), 5 altyazı izi doğrulandı.
  - Bekleyen: **D3** audit formu (Scryne). Onay gelince repo değişkeni `OTOMAT_YAYIN=api` → planlı public yayın.
  - **2026-10-03 geri adım:** yeni açılan kanal hesabı (`earthinnumbers.data`) aynı gün Cloud projesi + doğrulanmamış OAuth
    + API yüklemesi sonrası Google'ın otomatik güvenlik sistemine takıldı: girişte telefon istiyor, her numarayı reddediyor;
    OAuth istemcisi `disabled_client`. İlk proje, token ve test videosu kayıp sayıldı (`sirlar/eski-askida/`). Karar
    (Scryne): kanal, Scryne'ın eski Google hesabının altında **marka hesabı**; D1–D2 bu yolla tekrar. Günlük hat
    teslim modunda etkilenmedi. Ders: otomasyon kanalını yeni hesapla değil, yaşlı hesabın marka hesabıyla aç; kurulum
    adımlarını aynı güne yığma.
  - **D1 ✅ D2 ✅ (2026-10-03, marka hesabı):** kanal Earth in Numbers `UClWIcIloPvkYIHEJf8ntArA` (`@earth.innumbers`,
    ülke boş), Cloud projesi `otomat-510508` (no. 915389790988) Scryne'ın kendi hesabında, token + istemci Secrets'ta
    (üzerine yazıldı). Test yüklemesi bilerek ertelendi (aynı güne yığmama dersi). Sırada D3 (ertesi gün).
  - **D3 ✅ (2026-10-03 14:09):** audit formu gönderildi, Google'dan "Thank you for your submission" onayı geldi. Kanıtlar:
    site ekran görüntüleri + `docs/rehber/kanit/otomat-oauth-yukleme-analitik.pdf` + `docs/rehber/otomat-mimari.png`.
    Kullanım alanı: Video Yükleme + Analiz ve Raporlama; ek kota istenmedi (videos.insert 5/gün beyanı). Sırada: Google'ın
    yanıtı (süre taahhüdü yok). Onay → repo değişkeni `OTOMAT_YAYIN=api`, Faz 5 kapanır.
  - **✅ 2026-10-05 — audit'siz yol: `OTOMAT_YAYIN=buffer`.** Kilit yalnız bizim projemizin `videos.insert`'ünde. Buffer'ın
    (ücretsiz plan, GraphQL API) audit'li YouTube bağlantısı videoyu private yükler; `youtube.duzenle` ile etiket,
    yerelleştirme, `publishAt` ve altyazı bizim API'mizden yazılır (`otomat/yayin/buffer.py`, `gunluk.yayinla_buffer`).
    Buffer dosya almaz: video gönderim süresince public `otomat-site/media/`'da durur, sonra silinir (deploy key secret
    `OTOMAT_SITE_ANAHTAR`). Günde tek slot (`yayin_slotu`: 14:00 UTC, kanaldaki son videonun ertesi günü). Buffer düşerse
    video Plan B paketine düşer + alarm. Kanıt: H40 üç video bu kodla yayında/planlı (`LPUuwdrc0E0` public, oturumsuz
    oEmbed 200; `W8-h8hWh5Pc` 06.10, `cv2snoQBV80` 07.10), 10-05 `JXSEMofyS3k` 08.10; 5 dil altyazı izleri doğrulandı.
    Araştırma ve test: `docs/arastirma/06-ucuncu-taraf-yukleme.md`. Audit gelirse `api` moduna dönmek isteğe bağlı.
- **Notlar:**
  - Çeviri ilk sürümde 4 kelimelik altyazı parçalarını tek tek çevirtiyordu: model cümle ortasından bölünmüş satırları
    birleştirdi (13 → 9 satır), kapı ~%50 reddetti. Tam cümle çevirisi + aynı zamanlarla yeniden parçalama → %90.
  - Rakam ayrıştırıcı "August 14, 2026"yı tek sayı sanıyordu; binlik ayracı yalnız ardından tam 3 hane gelirse sayılır.
  - Plan B için artifact yerine haftalık Release: Scryne haftada tek sayfadan 7 videoyu indirir.
  - GitHub Pages private repoda ücretsiz değil → site ayrı public repoya gider (K-1).
  - (2026-10-04) Plan B'de günlük YUKLE.md "üretimin ertesi günü, UTC" saati yazıyordu; haftalık toplu yüklemede bu
    saatler geçmiş olur ve Studio TR saati ister. Artık Release'e `HAFTA.md` (`otomat/yayin/hafta.py`) eklenir: H hafta
    videoları H+1'e günde bir, 17:00 TR, kopyala-yapıştır bloklarıyla. H40 sayfası elle üretilip Release'e kondu.

### Faz 6: Geri besleme ve işletim
- **İşler:** analitik toplayıcı (günlük; `engagedViews`, `averageViewPercentage`; 72 sa olgunlaşma); ödül tanımı;
  konu ve kanca için ayrı Beta posteriorları; seçim logu; haftalık rapor şablonu; alarm.
- **Bitti Kriteri:** tablodaki gibi.
- **Durum (2026-10-04):** kod bitti ve yerelde uçtan uca doğrulandı; "3 gün kesintisiz" sayacı 2026-10-05 koşusuyla başlar.
  - Yazılan: `otomat/analitik.py` (yükleme listesi ↔ seçim başlık eşleştirmesi, Plan B'de elle yüklenen videolar için;
    3 günlük ödül penceresi, 2 gün gecikmeyle bir kez ölçülür), `otomat/haydut.py` (ödül, Beta posteriorları, ters CDF'li
    Thompson, `veri_olmadan` karşı-olgusu), `otomat/rapor.py` (haftalık rapor; elle `python -m otomat.rapor 2026-H41`),
    `durum.py`'de `secimler` + `olcumler` tabloları ve Faz 6 öncesi koşuların `gunluk.jsonl`'dan taşınması. `gunluk.py`:
    analitik üretimden önce (düşerse üretim sürer, alarm), konu ve kanca haydutta (kol rotasyonu kalktı), pazartesi rapor.
    `gunluk.yml`: `issues: write`, "Alarm (issue)" adımı.
  - Ödül tanımı: Final-Doküman "Önemli tasarım kararları".
  - Doğrulama: 9 yeni test (40/40). Gerçek DB kopyası + gerçek token ile yerel günlük koşu geçti (analitik 0 eşleşme /
    0 ölçüm, çünkü kanalda video yok; haydut veri yokken θ = u, `degisti` boş; video + 4 dil). Gerçek API ile H40 raporu
    üretildi. Bozuk refresh token ile analitik adımı `invalid_grant` alarmını çözüm komutuyla yazdı, üretim sürdü.
  - Açık: haydut audit gelene ya da Plan B videoları elle yüklenene kadar veri görmez; o zamana dek seçim prior'dan
    rastgeledir. Analitik toplayıcının gerçek bir videoyla ilk ölçümü ilk public videodan ~5 gün sonra.
  - **✅ (2026-10-07):** 3 gün kesintisiz: 10-05 (elle tetik, sayılır), 10-06 ve 10-07 planlı koşular `durum: tamam`;
    10-05'teki tek alarm (YouTube 500) yeniden denemeyle kapandı, sonrası alarmsız. Pazartesi raporu (H40) üretildi.
    `eslesen: 0` beklenen: eşleştirme yalnız Plan B'nin elle yüklenen videoları için, Buffer modunda kimlik koşuda yazılır.
    İzlenecek: ilk gerçek ödül ölçümü 10-11 koşusunda (`W8-h8hWh5Pc`, yayın 10-06 + 3 gün pencere + 2 gün gecikme).
- **Notlar:**
  - `gh issue list --label alarm` etiket yokken 1 ile çıkıyor; Actions `bash -e` ile koştuğu için etiket önce `--force`
    ile oluşturulur (yerelde sınandı).
  - Ödül mutlak izlenme değil komşu sırası: büyüyen kanalda her yeni video eskisini geçer, bu konu/kanca başarısı değil.
  - (2026-10-04) Yayın öncesi içerik taraması, gerçek metin ve karelerden üç hata çıkardı (Faz 2–4'ten kalma):
    1. "En çok artan" paketi düşüşü artış diye anlatıyordu: 2015–2025'te Avrupa'da doğum oranı hiçbir ülkede artmamış,
       yine de "biggest rise… Serbia, up from 9.3 to 9.1" üretildi. Artık yalnız yuvarlanmış değeri gerçekten artanlar
       aday; 3'ten azsa paket yok (`siralama.py`, testli). Paket sayısı 105 → 104.
    2. Dört gösterge adı "the highest {ad}" kalıbına oturmuyordu ("the highest people who emigrated in one year"):
       fertility rate, yearly emigration, road death rate, birth rate. Artış şablonlarına "the" eklendi.
    3. Sıralı çubuk: artış grafiğinde çubuk seviyeyi, sıra artışı gösteriyordu (3. sıra en uzun çubuk olabiliyordu);
       artık çubuk artışın kendisi, değer "+x", etikette "önceki to son". 10 satırda çubuk içindeki değer çubuktan
       taşıyordu (her 10'lu videoda); değer fontu satır yüksekliğine, köşe yarıçapı DESIGN'daki 4 px'e bağlandı.
  - (2026-10-04) Tam katalog taraması (104 paket × tüm varyantlar, 175 yer adı TTS → Whisper, şablon başına kare):
    4. Ham World Bank adları anlatı ve grafikteydi ("Congo, Dem. Rep.", "Korea, Rep.", "Bahamas, The" → cümle sonunda
       "Rep.."); USGS adlandırılmış depremleri bölge sanıyordu ("Japan Earthquake", "2025 Hubbard Glacier Earthquake"),
       "CA" kısaltması, Turkey/Turkiye/Türkiye üç biçim. Tek ad katmanı: `otomat/veri/adlar.py` (üç adaptör).
    5. Eşitlikte sahte "birinci": onlarca ülke %100'deyken alfabede önce gelen "en yüksek" oluyordu (elektrik, internet,
       orman %0, CO2 0.0). İlk 4 değer gösterimde ayrışmıyorsa bir ondalık daha; yine ayrışmıyorsa paket yok. 104 → 98.
    6. TTS yanlış okuyordu: Türkiye → "Tuakii", Palau, Nauru, Timor-Leste, "U.S." durağı. Yalnız seste yazım değişir
       (`anlatim.OKUNUS`), ekranda asıl ad.
    7. Ada bölgelerinde (110m kara verisinde yok) yakınlaşınca harita boş kalıyordu: bölge adı haritanın üstünde.
    8. Açıklama: iç içe parantezli lisans ve "#TheWorld", "#YourCountry" etiketleri sadeleşti.
  - (2026-10-05) "3 gün kesintisiz" sayacının ilk günü: 06:17 UTC planlı koşu 13:30'a kadar hiç başlamadı (önceki iki gün
    5–6 sa gecikmişti). Koşu elle tetiklendi, geçti (98 paket, orman örtüsü videosu, H41 Release'i, H40 raporu). Önlem:
    ikinci cron 16:47 UTC yedek; gün zaten üretildiyse koşu Ollama kurulmadan biter (`durum.bugun_secildi_mi` + workflow
    adımı); checkout dalın o anki ucunu alır (kuyrukta bekleyen koşu öncekinin durum commit'ini görsün). Sayaç için elle
    tetikleme de bir gün sayılır: ölçülen şey hattın kesintisiz video üretmesi, GitHub zamanlayıcısı değil.
  - (2026-10-05) Analitik adımı YouTube'un tek seferlik `500 INTERNAL_ERROR`'üyle düştü, alarm açıldı; aynı çağrı yerelde
    geçti. API okumaları ve devam ettirilebilir yükleme artık 5xx/429'da 4 kez üstel bekleyerek yeniden dener
    (`youtube.DENEME`); `captions.insert` çift iz açabileceği için denemesiz. H40 raporu analitikle yeniden yazıldı.
  - (2026-10-05) Sıralı çubukta 10 satırda etiketin inen harfleri ("j", "g") çubuğa değiyordu: etiketin alt kenarı artık
    çubuğun 6 px üstünde. Etkilenen iki teslim videosu (H40 10-04, H41 10-05) yalnız görsel yeniden çizilerek Release'te
    değiştirildi: aynı paket (hash kontrolü), aynı ses izi, altyazı zamanları SRT'den.

### Faz 14–15: Format değişimi — hikâye kanalları (2026-10-08)
- **Neden:** Veri videoları izlenmedi (Earth 4 public video: 63/3/3/8; Orbit 60). Scryne: "yapılan videolar izlenebilir
  bir türden değil… çocuk içerikleri, bir şeyi konu alan kısa hikâye daha çok tutuyor." Araştırma, spike'lar (S10, S11)
  ve kararlar: `docs/arastirma/08-format-hikaye.md` (K-15…K-19).
- **Kararlar:** Earth → gerçek tuhaf hikâyeler (Wikipedia:Unusual articles, genel kitle). Orbit → çocuklar için Ezop
  masalları, made for kids (Scryne riskleri gördükten sonra seçti, K-19). Yeni kanal açılmaz (Faz 12 iptal). Metin ve
  görsel Cloudflare Workers AI bedava kotasıyla (gpt-oss-120b, flux-2-klein-4b); havuzlar TypeSafe ile süzüldü (K-18).
- **Faz 7 ile ilişki:** iki kanalın çıktısı baştan değişti; 10-08'de başlayan sayaç geçersiz. Eski veri videoları
  private'a çekildi, planlı yayınları kaldırıldı, günlük workflow geçici olarak durduruldu (10-08 17:10 UTC).
- **Faz 14 durumu (2026-10-08):** `hikaye` dalı; motor + testler (92) yeşil. Earth uçtan uca: "Great Molasses Flood"
  37,7 sn, 1.697 neuron, ~3,5 dk (görseller 4'lü paralel). Bulgular ve düzeltmeler: suluboya kâğıt kenarı (otomatik
  kenar kırpma), "the tank" → askeri tank çizimi (görsel tarifi tek anlamlı olmalı), "40°F" (sembol kodda reddedilir),
  iki panelli görsel (istemde "tek kare"), havuzda iki bölümde listeli makale (tekilleştirme). Orbit ilk denemede 4
  turda hakemden geçemedi; aynı gün spike'larla 10.000 neuron günlük kota doldu (4006) → kota hatası artık
  yeniden denenmeden alarm olur; çocuk hakemi örneklerle netleştirildi, kota sıfırlanınca yeniden denenecek.
- **Doğrulama turu (2026-10-08 akşam, `urun-dogrulama`):** yayın kabul kapısı (`otomat/hikaye/kabul.py`, önce yazıldı,
  `07d2488`; elle düzeltilmiş referans + 5 kusurlu varyantın hepsi reddedildi) üretim hattına bağlandı: kabulden geçmeyen
  video yayına çıkmaz, hikâye düşer. Bulunan ve düzeltilen hatalar: (1) private'a çekilen 10 eski video yayın slotunu
  tutuyordu (Earth'ün ilk hikâyesi 10-12'ye kayacaktı) → `geri_cekilen` tablosu; (2) ses -21,6 LUFS (YouTube sessizi
  yükseltmez) ve müzik -47,5 LUFS'ta duyulmuyordu → anlatıcı -14, müzik -30/-27 LUFS'a ayrı normalize, karışım -15,4 LUFS,
  tepe -1,6 dBFS; (3) kelime vurgusu orantılı tahminde p90 0,58 sn kayıyordu → Whisper (base.en) hizalaması, p90 0,16 sn,
  en kötü 0,20 sn (bağımsız referans: Whisper small). Molasses senaryosunun 8 satırı kaynakla tek tek karşılaştırıldı (8/8).
  Testler 97, CI yeşil (PR #3), test gevşetme bulgularının gerekçesi test_kanal'da (arşiv profili eski değerleri kilitler),
  izolasyon: test koşusu durum/, sirlar/, kanallar/, raporlar/ dosyalarına dokunmadı.
- **Kademeli açılış (2026-10-08 19:38 UTC):** `hikaye` main'e (`95eff03`), günlük workflow yeniden açık. Earth buffer
  modunda (ilk hikâye 10-09 06:17 UTC koşusunda, yayın 14:00 UTC); Orbit `OTOMAT_YAYIN_UZAY=teslim`: çocuk masalı uçtan uca
  henüz üretilmedi (10-08'de kota doldu, ilk deneme 4 turda hakemden geçmedi, hakem netleştirildi). 10-09 koşusunun teslim
  paketindeki video kare + ses + senaryo kontrolünden geçince `buffer`'a alınır. Faz 7 sayacı Earth'ün 10-09 koşusuyla başlar.
- **2026-10-09 — pist ve kanal kararı:**
  - 06:17 cron'u hiç başlamadı. 12:53'te elle tetiklenen koşu iki kanalda Cloudflare 4006'ya takıldı (issue #4, #5).
  - Panelde "0/10k used today" görünüyordu ama engel 10-08 17:33'ten beri sürüyordu. Bu yüzden üretim yayından
    ayrıldı (K-22, `9dfe127`): buffer/api modunda kanal bugün + 2 günü planlı tutar, koşu başına en çok 2 video
    üretir. Yarının videosu planlıysa kota alarm değildir.
  - Araştırma `docs/arastirma/09-kanal-karari.md` (K-20…K-23): yeni kanal açılmaz. Orbit kanal düzeyinde MFK olur, eski
    uzay videoları video düzeyinde MFK değil kalır (silinmez).
  - İçerik:
    - Sahne başına 5 kamera hareketi.
    - Senaryo anlatıcı yayına çekildi, en çok 2 sayı (kod 3'ü aşanı onarıma yollar).
    - İlk sahnenin görseli kaydırmayı durduracak yakın kompozisyon.
    - Haftalık raporda neuron satırı; günlük koşunun üretim klasörü 7 günlük artifact.
- **Kanal adları:** YouTube "Inkwell Oddities"i gerekçesiz reddetti; ardından çok deneme kilidi (24 saat). Yedek adlar
  profilde (`yedek_adlar`); hangisi tutarsa kimlik o adla uygulanır.
- **Faz 15 için Scryne'dan:** iki kanalın adı ve tanıtıcısı (Studio → Özelleştirme → Temel bilgiler) ve profil resmi
  (API ile yüklenemiyor). Gerisi API ile.
- **✅ Kapandı (2026-10-21):** Earth'ün YouTube'daki adı 14 gün kilidi yüzünden hâlâ "Earth in Numbers"tı. Kilit
  açıldı ama "Inkwell Oddities" ikinci kez reddedildi ("Bu adı kullanamazsınız"). Yedek ad **Inkwell Oddities
  Stories** tuttu: Data API'de `title` ve en_US yerelleştirmesi yeni adda, `marka.kontrol` iki kanalda da "tamam".
  `kanal.toml`'da `ad` artık bu, `yedek_adlar` kalktı. `eski_adlar` ~10-28'de silinebilir. Eski veri videoları
  private. Public site (`otomat-site`, `7bd1fb5`) aynı gün güncellendi: yeni ad, One Ticket Back ve doğrudan API
  yüklemesi, Lanternbug Tales'in durduğu. Yayın öncesi tarama temiz (geçmiş dahil, çıkış 0).
  Aynı gün Pillow 13.0.0 ve certifi 2026.10.19'a geçildi (Dependabot: 2 kritik, 6 yüksek, 2 orta). Kapak, kart ve
  kesit kareleri iki Pillow sürümünde üretildi, piksel farkı 0.
- **İlk hikâye yayınları (2026-10-09 akşam):**
  - Kota 17:00 UTC'de açıldı (kayan 24 saat). İlk koşuda 5 hikâye üretildi ama hepsi reddedildi: Actions'ta
    ffprobe yok. Earth'te bir sahne görseli 3030 filtresine takılıp koşuyu düşürdü. Günün kotası gitti.
  - Düzeltmeler:
    - Kabul ffmpeg ile okuyor.
    - Filtreye takılan görsel yalnız o hikâyeyi düşürüyor.
    - Hazır üretim: kabulden geçmiş ama kanala çıkmamış video, artifact'tan dönüp kota harcamadan kullanılıyor.
    - Buffer medya adı kanal önekli (iki kanal `2026-10-10.mp4`'te çakıştı).
    - Hakem anlatım tutarlılığını da denetliyor.
  - Elle inceleme: kareler iki kanalda temiz. Curse of the Colonel (sırası karışık) ve The Ass And The Dog (diyalog
    kopuk) reddedildi.
  - Kanala çıkanlar:
    - Orbit "The Proud Lamp Learns Humility" (10-09 20:00 UTC, MFK). Orbit `OTOMAT_YAYIN_UZAY=buffer`.
    - Earth "Prester John" (10-10 14:00 UTC).
  - Bu videolar çevirisiz çıktı (kota boştu).
  - Earth'ün adı Studio kilidinde (~10-21). Orbit adı tamam, tanıtıcısı bekliyor.
- **Denetim (2026-10-09 gece, uçtan uca kod + Actions + artifact incelemesi):** bulunan ve düzeltilen hatalar:
  1. Artifact kartopu: her koşu önceki 6 koşunun artifact'ını `calisma/gunluk`'a indirip yeniden yüklüyordu (uzay
     44 → 60 → 73 MB, toplam ~380 MB; private repo kotası 500 MB). Önceki üretimler artık `calisma/onceki/<koşu>/`'ya
     iner, yalnız bu koşunun klasörü yüklenir. Kapsanan eski artifact'lar silindi.
  2. Kotaya takılan üretim aynı slotta yeniden seçilince yeni senaryo yazılıyor, eski senaryonun sahne görselleri
     (`cf.gorsel` "varsa üretme") yeni sahnelere karışıyordu. Hakemden geçen senaryo `senaryo.json`'a yazılır, sonraki
     koşu senaryoyu ve biten görselleri sürdürür (kota ikinci kez harcanmaz); senaryo yoksa eski çıktılar silinir.
     Uçtan uca denendi (Cloudflare'siz): 7 sahnenin yalnız eksik 2'si çizildi, video kabulden geçti.
  3. Buffer Orbit videolarını `madeForKids: false` yüklüyordu (sonra `duzenle` düzeltiyordu); Plan B `HAFTA.md`
     Orbit için de "çocuklara özel değil" diyordu. İkisi de kanalın MFK ayarından.
  4. Haftalık rapor yalnız pazartesi deneniyordu: pazartesi koşusu pist dolu diye atlanırsa hafta raporsuz kalırdı.
     Biten haftanın eksik raporu sonraki koşuda yazılır ("Üretilecek iş var mı" adımı bunu da sorar).
  5. Silinmiş/çok kısa Wikipedia makalesi tüm koşuyu düşürüyordu: artık yalnız o hikâye düşer.
  6. Başlık "Title Case" yazıldığı için her kelimesi ad sanılıp onarıma gidiyordu ("name not in source: Haunts");
     başlıkta yalnız sayı kapısı, adları hakem denetler. Onarımın boşalttığı satır onarıma döner.
  7. Kotaya takılan koşu raporda "hata" görünüyordu (alarm yine yazılır); "kota" olarak kalır.
  8. Dayanıklılık: müzik indirilemezse aynı mood'un sıradaki parçası; görselsiz/bozuk Cloudflare yanıtı yeniden
     denenir, yarım dosya yazılmaz; çeviri aynı metin için yeniden yapılmaz (hazır üretim kotayı ikinci kez yakıyordu).
  9. Oran yazımı ("1:4-million") sembol kapısından geçiyordu, anlatıcı "1, 4 million" okudu (Tree of Ténéré,
     10-11 planlı; Whisper small dökümüyle bulundu). Oran onarıma gider; saat ("12:30") okunduğu için serbest.
  - Runner doğrulaması (elle tetik, 10-09 20:19 UTC): yeni indirme düzeni ve artifact (24,5 MB, yalnız bu koşu,
    senaryo + çeviri dahil), Earth 10-11 videosu `StbOqiF1sT0` planlı (4 dil, `ceviri_neuron` 317, `buffer_istek` 2,
    `havuz_kalan` 710). Portföy işi rapor klasörü yokken `git add`'de düştü, düzeltildi. Açık: "Niamey" "Naomi's"
    okunuyor (nadir yer adı telaffuzu; genel çözüm yok).
  - Eklenen: düşen hikâyelerin neuron'u, Buffer istek sayısı ve hikâye havuzunun kalanı günlük kayıtta ve haftalık
    raporda; havuz 21 hikâyenin altına inince alarm. Faz 13 portföy raporu (aşağıda).
  - Açık (kod dışı): 10-09/10-10 videolarında görsel kalite sorunları: karakter kareden kareye değişiyor (0c9d283'ten
    önce üretildi), Cock and Jewel'de iki başlı tavuk ve hikâyede olmayan iki ayı, Prester John'da anlamsız yazılar
    (flux "no text" kuralını her zaman tutmuyor). Bir görsel kalite kapısı (vision model) neuron harcar; ölçülmeden eklenmedi.
- **Görsel kalite ve politika (2026-10-12):**
  - Planlı ve yayındaki 5 videonun sahneleri kare kare incelendi. İki video geri çekildi, yeni komutla:
    `python -m otomat.yayin.youtube geri <id> "<neden>"`. Komut videoyu private yapar, `publishAt`'i düşürür,
    `geri_cekilen` tablosuna yazar.
    - Orbit "The Cock Who Chose a Grain" (`iOvy5ikUJiY`): public'ti, 0 izlenmeyle çekildi. Masalda olmayan iki
      insansı ayı vardı, tavuk her karede başkaydı.
    - Earth "Lord Bloody Wog Rolo" (`aEXgalmgZfA`, 10-13 planlı): başlıkta etnik hakaret ("wog") vardı.
  - Earth "Drag Nun" (10-12) yayında kaldı. Karelerinde anlamsız yazılar var, ama çekilirse slot boş kalırdı.
  - Hakaret kapısı (`kaynaklar.HAKARET`): havuzdaki makale adında ve yayın kabulünde (başlık, satırlar, kaynak
    adı) çalışır. Havuzdaki 713 uygun makalede başka eşleşme yok.
  - `marka.eski_videolari_ayir` artık yalnız format değişiminin veri videolarını "çocuklara özel değil" yapar.
    Kalite yüzünden çekilen masal çocuk içeriği olarak kalır.
  - **Kare içi yazı** (Prester John, LaRouche, Sister Boom Boom, Wog Rolo):
    - Kök neden: senaryo modelinin sahne tarifleri yazı taşıyan nesnelerle dolu ("neon signs", "sandwich board
      covered with slogans", "'For Sale' sign"). flux, "no text" demesine rağmen bunları harfle çiziyor.
    - Önleme 1: senaryo isteminde bu nesneler yasak.
    - Önleme 2: `senaryo.gorsel_temizle`. Tarifte yazı taşıyan nesne kalırsa en çok 2 onarım turu yapılır.
      Onarımdan dönen tarif 8 kelimeden kısaysa alınmaz, çünkü S12'de model iki sahneye tarif yerine "SCENE 2"
      yazdı ve kare ana karaktersiz çıktı.
    - Yakalama: `hikaye/yazi.py`. RapidOCR karede yazı bulursa sahne yeni tohumla yeniden çizilir (video başına
      en çok 3 kare). Yeni kare daha yazılıysa eskisi kalır. Kayıt `meta.json`'da (`yazi`, `gorsel_onarim`).
    - Eşik ölçümü (87 sahne, gözle etiketli): en az 3 Latin harf ve güven ≥ 0,7. Masal karelerinde yanlış
      alarm 0. Gözle yazı görülen Earth karelerinin çoğu yakalanıyor (Sister 7/8, Wog 8/8).
    - S12 spike (~2.300 neuron): Sister'ın en yazılı 4 sahnesi onarımdan sonra 4/4 yazısız çizildi. Wog'un iki
      sahnesinde OCR bulgusu 6'dan 1'e ve 5'ten 0'a indi. Onarım turu metin kotasından ~200 neuron yer.
  - Alarm: pistin 3. gününün bütün hikâyeleri düşünce (10-11, #6) alarm çalıyordu. Yarının videosu planlıysa
    artık çalmıyor (`HikayeDustu`, K-22'nin kota kuralıyla aynı). Sonraki koşu aynı slotu yeniden dener.
  - Testler 138 (yeni ve değişen 9 test eski kodda düşüyor). CI OCR'ı Linux'ta `--extra gorsel` ile kurar.
  - Açık: karakter tutarlılığı ve hikâyede olmayan nesne (ayılar). Bunlar için vision modeli gerekir, neuron
    harcar; ölçülmeden eklenmedi.
- **Senaryo yakınsaması (2026-10-12 akşam):**
  - 10-11 ve 10-12'de Earth'te denenen 8 hikâyeden 7'si hakemden geçmedi, 5'i son turda tek sorunla: kaynakta
    olmayan ayrıntı ("for interviews"), tekrar eden olay, fazla sayı. 10-12 koşusu 3 hikâyeyi de düşürdü, Earth'ün
    10-13 slotu boş kaldı (Wog Rolo da geri çekilmişti). Orbit aynı günlerde hep geçti.
  - Sayı sınırı aşılınca yalnız son sayılı satır işaretleniyordu, onarım öbür satırlara dokunmadı (Loret, 4 turda
    4 sayı). Artık ilk iki sayıdan sonrakini taşıyan her satır onarıma gider.
  - Onarım istemi yeni ayrıntı, amaç, neden ya da sayı eklemeyi yasaklar (onarım yeni uydurma getirebiliyordu).
  - Son çare (`senaryo.satir_cikar`): son turda kalan sorunlar en çok iki ara satırdaysa (başlık, kanca ve son satır
    değil) o satırlar sahneleriyle çıkarılır, senaryo kod kontrolünden ve bir hakem turundan daha geçerse kabul.
    Kabul en az 6 satır ister. Çıkarılan satırlar `meta.json`'da (`senaryo.cikarilan`). Ek maliyet bir hakem çağrısı.
  - Testler 140. Etkisi canlı koşuda ölçülecek: Earth'ün hikâye başına geçme oranı (10-11/12: 1/8).
  - İlk canlı koşu (elle tetik, 10-12 21:00 UTC; dünkü akşam koşusunun kotası kayan pencereden düşünce): Earth'te 3
    hikâyeden 2'si geçti. Mónica Macías 10-13 boş slotuna (`OoBBwiDNlSc`, 4. turda temiz), Bartman 10-14'e
    (`ZwMNjnj4uBk`, 2. turda temiz) planlandı. Roland the Farter tek sorunla düştü ("fertile" kaynakta yok, satır 5).
    Satır çıkarma bu koşuda devreye girmedi. Alarm #7 kapandı.
  - Kare incelemesi: iki videoda hakaret, şiddet ya da yanlış olgu yok, yayında kalıyor (Drag Nun emsali). Kusurlar:
    - Bartman'da skor tabelası "WACTER" diye çizilmiş; formalarda bozuk takım adı var.
    - Bartman'ın son iki satırı ters sırada: "13 yıl sonra yüzük" satırından sonra "polis çıkardı" geliyor. Hakem
      zaman sıçramasını yakalamadı.
    - Mónica'da tabela ve istasyon yazıları anlamsız Asya harfleriyle çizilmiş. OCR yalnız Latin harfi sayıyor,
      masal karelerinde uydurma Çince yanlış alarm verdiği için (yazi.py ölçümü); bu bilerek kabul edilmiş bir açık.
  - Görsel onarımı Bartman'da iki turda hiçbir tarifi değiştirmedi. "jersey" karakter tarifindeydi ve istem
    karakter tarifini değiştirmeyi yasaklıyordu. Skor tabelasının neden kaldığı bilinmiyor (model yanıtı
    kaydedilmiyor). Düzeltmeler:
    - `giysi_duz`: jersey kodla uniform olur, karakter tariflerinde de.
    - `yazisiz`: onarımdan sonra da işaretli kalan tarifin yazı taşıyan yan cümlesi kodla düşer. OCR yeniden
      çiziminde de istemden düşer; eskiden yalnız sona "yazısız" cümlesi ekleniyordu.
    - Bartman'ın gerçek tariflerinde 4 işaretin 4'ü temizleniyor. Testler 142.
- **Değişen görünüş ve Orbit'in kitlesi (2026-10-13):**
  - 10-14/15 videoları kare kare incelendi. Earth "Heraclitus" temiz. Orbit "Felix the Fox Who Loved His Tail"
    (`HPfeJf5PlLc`, 10-15 planlı) geri çekildi: kuyruğunu kaybeden tilki 3 karede kuyrukluydu, masalın konusu bozuk.
    Sahne metni "his tail gone" diyordu, 7. sahne "tails intact" istiyordu.
  - S13 (`spikes/s13_karakter_durumu.py`): klein olumsuzu çizemiyor ("his tail gone" 2/2 kuyruklu), görüneni söyleyen
    olumlu tarifi çiziyor (2/2 kuyruksuz). llama-4-scout 11 karenin 10'unda kuyruğu doğru söyledi, ~51 neuron/kare.
  - Düzeltme (`336bbe2`): senaryo `changes` bildirir (kim, ilk sahne, olumlu görünüş, evet/hayır sorusu); kod sonraki
    sahnelerin istemine "X is now …" ekler; `uretim.durumlari_denetle` soruyu önce değişimden önceki karede sınar
    (ayırt etmiyorsa atlar), sonra her sahnede sorar; tutmayan kare yeni tohumla yeniden çizilir (video başına 3),
    yine tutmazsa hikâye düşer. Karakter tutarlılığı açığının bir kısmını kapatır (renk ve tür kayması hâlâ açık).
  - Orbit 0 izlenme: public 3 masal videosu 0, Earth'ün hikâyeleri 6-81. MFK Shorts'un dağıtımı kapalı görünüyor
    (`docs/arastirma/08`, 10-13 kararı). Scryne genel kitleyi seçti (K-24, `67a79e6`): Ezop yumuşatılmadan, yetişkin
    anlatıcı, gravür stili, IM Fell English altyazı, MFK kapalı; kanal açıklaması, anahtar kelime ve banner sloganı
    API ile uygulandı. `geri_cek` artık MFK'yı videonun kendi ayarından alır. Faz 14'ün Orbit kanıtı yeni formatla
    yeniden toplanır; 7 gün sonra Earth'le kıyas.
  - Kota: bu oturumun spike'ları ve 10-12 21:00 elle koşusu kayan pencerede 10.000'i doldurdu (18:30 UTC). 10-14
    sabah koşusu pistin 3. günü için kotaya takılırsa alarm çalmaz; Orbit'in boşalan 10-15 slotu takılırsa çalar.
- **Tam denetim (2026-10-13 akşam, Scryne: "eksikliklerin ve hataların tamamını çöz"):** dört paralel denetim
  (orkestrasyon/workflow, hikâye hattı, yayın/analitik/haydut, canlı veri tutarlılığı) ~60 bulgu; doğrulananlar
  düzeltildi, her biri için düzeltme öncesi davranışı reddeden test (`tests/test_denetim_*.py`; 148 → 183 test).
  - Hikâye hattı (`d3631a5`): cast `{name, look}` (Earth'te "Ad, tarif" geliyordu, karakter tarifi hiçbir sahne
    istemine girmiyordu); sayı kapısı tam sayı ("19" "1950"den geçiyordu), ad kapısı kısa adı tam kelime arar, gün/ay
    muaf; başlık uzunluğu ve hakaret render'dan önce; uzun kaynakta son da modele gider; Wikipedia 5xx/ağ hatası
    yeniden denenir ve hikâyeyi havuzdan düşürmez; cf.py kilitli neuron sayacı, kopan bağlantı, 401/403 denenmez,
    güven 0-1; sahne çizimi kota/filtrede kuyruğu iptal eder; görünüş denetimi OCR'dan önce, yeniden çizim yazısız;
    render hatasında ffmpeg kapanır; müzik indirmesi mp3 başlığıyla doğrulanır; kabul kaynak atfını türüne göre arar.
  - Yayın/orkestrasyon (`ffd4413`, `3e51c27`): slot "son videonun ertesi günü" değil ilk boş gün; pist denetimi
    planlaması düştüğü kaydedilen (`planlanamayan`) videoyu yeniden planlar, kanalda kaybolanı ve elle çekileni
    alarm yapar; token düşükse üretime girilmez; uzak slot üst üste iki koşu düşerse alarm; geçmişe düşen yayın anı
    hemen public; altyazılar dil başına; çeviri kotada kalan dilleri denemez ve atlananı raporlar; çeviri onarımı
    (`350737e`) çevirisiz planlanan videonun eksik dillerini sonraki koşuda tamamlar (10-15 Earth: 4 dil kotaya
    takılmıştı).
  - Analitik/rapor/Buffer/workflow (`481f9d3`): kanal `donem` (Earth 10-10, Orbit 10-15): haydut ödülleri ve K-14
    sayacı format döneminden (Orbit'in çocuk dönemi kolları kirletmesin; **Orbit K-14 karar günü buna göre kayar**);
    satırsız analitik yanıtı bir haftadan önce kalıcı sıfır yazılmaz; rapor aynı slotu bir kez sayar, geri çekileni
    "ulaşan" saymaz, son 4 haftanın eksiğini ve analitiksiz yazılanı yeniden yazar; Buffer site push'u rebase ile
    yeniden dener, 30 günlük istek sınırına yaklaşınca alarm, Buffer düşünce hikâye harcanmaz (hazır üretim aynı
    videoyu yayınlar); workflow'ta sırlar yalnız Üret adımında, ubuntu-24.04 sabit (ubuntu-latest 10-19'da 26'ya
    geçiyor), 11:37 ve 21:37 yedek cron, artifact adı deneme numaralı ve 4 gün (depo 360 MB'a çıkmıştı).
  - Kalite: onarım istemi rivayeti "reportedly" ile işaretler, desteksiz sıfatı siler; hakem işaretli rivayeti kabul
    eder (`f8d7074`; 10-11/12 düşüşlerinin çoğu bu iki türdü).
  - Karakter referansı (`606f077`): flux-2-klein `input_image_0..3` (+5,37 neuron/görsel); ana karakterin ilk karesi
    sonraki sahnelerine referans. `referans = true` S14 (`spikes/s14_referans.py`) ölçülene kadar kapalı.
  - Bağımsız inceleme (diff + kabul kriteri, bağlamı görmemiş alt ajan): 3 yüksek, 3 orta bulgu, hepsi düzeltildi.
    Yayın anı geçmiş planlanamamış video da onarılır ve pist doluyken de bakım koşusu yapılır (iş var mı adımı
    `planlanamayan`a bakar); onarım üretim klasörü varsa metadata + yerelleştirme + altyazıyla; çeviri onarımı
    `ceviri_onarim` tablosuyla bir kez, tutmayan deneme de sayılır; Buffer gönderisi açılıp sonucu okunamazsa
    (`GonderiBelirsiz`) hikâye harcanır (ikinci kopya gönderilmez); buffer/api'de Plan B paketi konmaz (otomatik
    yeniden yayınla çift çıkardı); artifact penceresi 12 koşu (~3 gün = pist). 187 test.
  - Bilerek açık bırakılanlar: OCR'ın son karede bıraktığı yazı kabulü durdurmaz (daha az yazılı kare seçilir);
    render hatası hikâye değil altyapı hatası sayılır (hikâye harcanmaz, alarm); iş 45 dk zaman aşımına düşerse
    durum commit'i kaybolabilir (Buffer'a gitmiş video ile; çok nadir, koşu ~6 dk).
- **İkinci denetim (2026-10-13 gece, Scryne aynı isteği tekrarladı):** ilk turun kesitinden farklı dört bağımsız
  inceleme (orkestrasyon + iş akışı, hikâye hattı, yayın + analitik, eski kod + test + belge kayması), ~60 bulgu;
  doğrulananlar düzeltildi. Yeni testler (`tests/test_denetim2_*.py`, `test_hikaye_uctan_uca.py`) düzeltme öncesi
  koda karşı koşturuldu: 34'ün 32'si eski kodda düştü (kalan 2'si kapsama testi). 187 → 224 test.
  - Çift video riski: Buffer gönderisi açıldıktan sonra kopan bağlantı/yarım JSON/`post: null` ham istisnaydı,
    "gönderi açılmadı" sayılıp hazır üretim aynı videoyu yeniden gönderiyordu → hepsi `GonderiBelirsiz`. Belirsiz
    gönderinin yetimi analitikte başlıkla bulununca pist denetimine girer (slot sessizce kayboluyordu). "Durumu
    kaydet" adımı `bash -e` altında beş denemeyi hiç yapmıyordu; `durum/` çakışmasında koşunun sürümü + alarm
    (gerçek git senaryosuyla sınandı). Üret adımının kendi süre sınırı (33 dk): iş zaman aşımında kayıt adımı koşar
    (ilk turun "bilerek açık" maddesi kapandı).
  - Hikâye: aynı karakterin ikinci değişimi (taç) ilkinin (kuyruk) denetimini kapatıyordu, bir değişimin geçmesi
    aynı karenin öbür hatasını siliyordu, OCR'ın yeniden çizdiği kare görünüş için sorulmuyordu → görünüş birikir,
    kare başına bütün sorular, OCR sonrası yeniden soru. Senaryo `bicim` imzasıyla sürdürülür (K-24 öncesi masal
    senaryosu artifact'tan dönebilirdi; eski mood render'dan sonra koşuyu düşürürdü). Hakem açılış kalıbını görür,
    kadro tarifindeki yazı taşıyan nesne düşer, Cloudflare 400'ü yeniden denenir, kesinti hikâyeyi havuzdan yakmaz.
  - Pist ve onarım: kayıp ya da kalıcı hatalı video (3 deneme) her cron'u bakım koşusuna çevirmiyor; onarım video
    başına kaydedilir (çift altyazı yok); çeviri onarımı en yakın yayını önce alır ve pist dolu günde bakım koşusu
    açar (10-15 Earth videosu bu yolla onarılır). K-14 penceresi formatın ilk public videosundan.
  - Test ve CI: testler kabuktaki `OTOMAT_KANAL=earth`'le 5 yerde düşüyordu (conftest ezer); `uretim.uret` ve
    hikâye modunda `main()` ilk kez testte; CI üretimle aynı imajda (ubuntu-24.04) ve ses/OCR ekleriyle; Pillow açık
    bağımlılık; canlı koşu arşiv veri motorunu (28 modül + matplotlib) artık yüklemiyor.
  - Belgeler: Final-Doküman'a "Güncel mimari" (hikâye motoru), kökte README, kök `DESIGN.md` arşiv notu.
  - Bilerek açık: satır başındaki uydurma ad kod kapısından geçer (her cümle başı kelimesini sormak Earth'ün zaten
    düşük geçme oranını yanlış alarmla düşürürdü; hakem adları denetliyor); yazıyla yazılmış sayı sayı sınırına
    girmez; Latin dışı uydurma yazı OCR'da sayılmaz; portföyün API birimi tahmini onarım ve marka çağrılarını içermez.
- **Faz 14 ✅ (2026-10-14):** kapanış incelemesi, iki denetimin düzeltmelerinden sonraki ilk üretimlerle.
  - Kanıt: Earth "Heraclitus" (10-15, 10-13'te incelendi) ve "Ganesha" (10-16); Orbit yeni formatta (K-24) "Monkey As
    King" (10-15, `EyLJf022flw`) ve "Crow And The Pitcher" (10-16, `qFQ0QRFW4IY`). Senaryo kaynakla tutarlı, ses
    -14,8/-15,2 LUFS, tepe -1,0 dBFS, 24-32 sn, altyazı vurgusu yerinde. 10-13 akşam ve 10-14 koşuları iki kanalda
    `tamam`, alarmsız. 237 test, CI yeşil.
  - Karelerde kalan kusurlar (yayında kalıyor, Drag Nun emsali): Ganesha 4. sahnesi 4 panelli çizgi roman sayfası;
    Monkey'nin taç sahnesinde iki tilki; Crow'un içme sahnesinde üç ayaklı karga, testi kareden kareye toprak/metal.
  - **Panel kapısı (`74c382d`):** 164 benzersiz sahnenin (artifact'lar + yerel) gözle taramasında 4 panelli kare:
    Ganesha, Mónica Macías (10-13, yayında, son sahne iki panel), Molasses (10-08), Curse of the Colonel (reddedilmişti).
    Ganesha'nınki tarifin kendisinden ("Three separate temples in different settings"); öbür üçü zaman sıçramalı son
    sahne ("now an adult", "Modern summer street"), dünya cümlesi eski dönemi söylerken.
    - `panel.py`: kenar kırpılmış karede iç bölgede kare boyu uzanan düz bant, iki yanında resim. 4/4 yakalandı, 160
      panelsiz karede yanlış alarm 0 (eşiğe en yakın iki panelsiz kare testte). Neuron harcamaz.
    - Panelli sahne yeni tohumla, dünya cümlesi düşmüş + "tek sürekli resim" istemiyle yeniden çizilir (sahne başına 2,
      video başına 3); yine panelliyse video çıkar, `meta.json` `panel.son`.
    - Senaryo: görsel kuralı tek mekân ister (biçim imzası değişti: kayıtlı yarım senaryolar yeniden yazılır); çok
      mekânlı tarif görsel onarımına gider.
    - Açık: S15 (`spikes/s15_panel.py`) yeniden çizimin gerçekten tek kare verdiğini canlı ölçecek. 10-14 sabahı kota
      doluydu (kayan pencere, gece koşuları). Tutmazsa panel `son`a kalır, video yine çıkar.
  - Test hatası: iki pist testi saat 13:00 UTC'den önce düşüyordu (slot "ilk boş gün", bugünün slotu boş). CI akşam
    koştuğu için görülmemişti; test bugünü de planlı kurar.
- **Faz 13 (2026-10-09):** `otomat/portfoy.py` + günlük iş akışında `portfoy` işi (kanal işlerinden sonra, günün ilk
  koşusunda). Kanallar yan yana: üretim, kanala çıkan, düşen/kota/hata, görüntüleme, abone, havuz, neuron, Buffer
  isteği, YouTube API birimi (tahmin), Actions dakikası (GitHub API, kanal işine göre bölünür); K-14 öldürme kriteri
  kanal başına (ilk public + 56 gün; Earth 12-05, Orbit 12-04) ve paylaşılan kotaların en yoğun günü. Kanal raporları
  sayılarını `YYYY-HWW.json`'a yazar (token yalnız kanalın kendi işinde). H41 verisiyle yerelde üretildi. Bitti: ilk
  portföy raporu (H41) repoda.
  - **Kapandı (2026-10-12):** ilk portföy raporu günlük iş akışının `portfoy` işinden geldi (`38e8308`,
    `raporlar/portfoy/2026-H41.md`): iki kanal yan yana, K-14 karar günleri, paylaşılan kotaların en yoğun günü.

### Faz 10–13: Çok kanal (2026-10-06)
- **Neden:** Scryne: "farklı kanallarda farklı konulu kanallar… projeyi en üst seviyeye çıkaracak her şey, tamamen sana
  bırakıyorum." Araştırma, sınırlar ve kararlar: `docs/arastirma/07-cok-kanal.md` (K-10…K-14).
- **Sınırlar:** en çok 3 kanal (Buffer Free 3 kanal; API kotası kanal başı ~2.050 birim/gün; Actions ~420 dk/ay/kanal).
- **Asıl risk:** kanal kümesi cezası (ortak şablon/takvim/altyapı). Önlem: kanallar konu, veri, şablon, kimlik, ses,
  saat ve adla ayrışır; birer birer açılır.
- **Faz 7 ile ilişki:** "14 gün kod müdahalesiz" Earth'ün üretim davranışı için geçerli. Çok kanal işi Earth'ün
  çıktısını değiştirmemeli (test_kanal: eski yollar, kaynaklar, saat, ses; kanca istemine kanal tanımı eklendi, tek
  bilinçli değişiklik). Earth'ün çıktısını değiştiren bir commit Faz 7 sayacını sıfırlar.
- **Faz 10 durumu (2026-10-06):** `cok-kanal` dalı; 62 → 73 test; dal üzerinde iş akışı elle tetiklendi (matris,
  "bugün üretildi mi" adımı kanal başına doğru çalıştı, yayına dokunmadı). Main'e birleşme: 10-07 Earth koşusu Faz 6
  sayacını kapattıktan sonra. (Güncelleme: Earth yerelde tam koşuyla doğrulanınca aynı gece birleşti.)
- **Faz 11 notları (2026-10-06):**
  - JPL CAD çap vermiyor (24/24 kayıtta boş): çap H'den, p = 0,25–0,05 aralığıyla; videoda "estimated" ve aralık.
  - Exoplanet Archive: yalnız transit + ölçülmüş yarıçap. İlk taslakta "en yakınlar" listesinin ilk ikisi aynı yıldızın
    gezegenleriydi (sistem başına tek gezegen), "en kısa yıl" gün cinsinden eşitlendi (saat), "en büyük" listesinin
    tepesi ~2,5 Jüpiter (şüpheli ölçüm, liste çıkarıldı). Sıralamalar kapsamını söyler: "planets seen crossing their star".
  - Windows'ta Python sistem deposu JPL zincirini doğrulayamadı → `http.py` certifi ile.
  - Şablon kare kontrolü üç tur: yollar başlığa taşıyordu (dış halkaya kırpıldı), boyut panelinde eksen oranı daireyi
    yatay şeride çevirdi (piksel oranlı elips), küçük gövde adları üst üste biniyordu (piksel ofsetli etiket).

- **Kanal açıldı (2026-10-06 gece):** Scryne K1+K2'yi aynı gün yaptı (eski hesap, risk düşük), K3 da aynı gece: Orbit Ruler
  `UCbhRAMbzhwX7dqoBJhCcm2g` (`@orbitruler`), Buffer kanalı `6ac549856a5c39ccb634a0b1`, token kanal doğrulamasından geçti,
  `YT_TOKEN_JSON_UZAY` + `OTOMAT_YAYIN_UZAY=buffer`. Dal üzerinde matris koşusu (iki iş yeşil, alarm yok): ilk video
  `M1z_ITgDASs` Orbit Ruler'da private, publishAt 2026-10-07T20:00Z, 5 yerelleştirme, 5 altyazı izi (+ YouTube ASR).
  Aynı gece: Earth için yerel tam koşu (gerçek DB kopyası, teslim modu) yeni kodla geçti (aynı seçim
  `usgs:bolge_yillik:Japan`, 4 dil, alarm yok, yerleşim aynı) → dal main'e alındı (`cd0337b`, CI yeşil).
  Marka kiti (`docs/marka/uzay/`): teğet cetvel sembolü; banner + açıklama (5 dil) + anahtar kelime API ile.
  Açık: (profil resmi + filigran ✅ Scryne, 10-07) 07.10 23:00 TR oturumsuz public kontrolü;
  Faz 10 ✅ için main'de iki kanallı ilk temiz günlük koşu (07.10).
- **Faz 11 ✅ (2026-10-07 20:10 UTC):** ilk video `M1z_ITgDASs` ("The Closest Asteroid Flybys of the Week") oturumsuz
  oEmbed ile public (200, yazar Orbit Ruler). Bu video etiket düzeltmelerinden önce üretildi; ikinci video `rUEu2ssQwIg`
  (08.10 20:00 UTC) planlı, 403 beklenen. Faz 12'nin koşulu (K-13: kanal 2'nin ilk 7 günü alarmsız) 10-14'te dolar.
- **Bulgu (2026-10-06, tüm kanallar):** `uretim.birlestir` `-shortest` ile sesin bittiği yerde kesiyor; tasarlanan
  1,2 sn kapanış karesi (`KUYRUK`) hiçbir videoda yok (Earth dahil). Düzeltme (`apad`) Earth'ün çıktısını değiştirir:
  Faz 7 bitince ya da bilinçli bir Earth değişikliğiyle birlikte yapılacak.
  **Yapıldı (2026-10-07, `f080e42`):** `apad=pad_dur=KUYRUK` + gerçek ffmpeg testi; Faz 7 sayacı henüz başlamadığı için
  sayaç sıfırlanmadan main'e alındı. Aynı birleşmede `yakin_gecis` etiketleri çakışmasız yerleşiyor (9 geçişli kare
  gözle kontrol edildi). Aynı akşam (yalnız uzay): kırpma çemberinde biten komşu yol ucu etikete değiyordu (TQ1 → TX,
  sonra TA → TX): maliyet yolu sık örnekler, boşluklu kutuyla bakar, herhangi bir değme sabit ceza alır; ara kaydırma
  adayları ve halka etiketine aşağı açılar eklendi. 9/6/3 geçişte her yazı her yoldan ≥ 6 px (`test_..._yaziya_degmez`).
- **Faz 10 ✅ (2026-10-07):** main'de iki kanallı ilk planlı koşu (13:34 UTC) iki iş yeşil, alarmsız; Earth seçimi ve
  yerleşimi eski davranışla aynı (`usgs:bolge_yillik:Argentina`, `L2ar7ULV7Ic`), Orbit Ruler `rUEu2ssQwIg` planlı.

### Faz 16: Kart biçimi ve izlenme deneyi (2026-10-14)
- **Neden:** Scryne: "videolar neden izlenmiyor… yanlış mı ilerliyoruz?" Earth'ün public 4 hikâyesi 45, 81, 4, 3 izlendi;
  izlenmelerin %25-38'i ilk saniyeleri geçti. Aynı nişte küçük kanalların tipik videosu 23-125 bin. Kanıt, rakip
  taraması, politika ve karar: `docs/arastirma/10-rakip-kart.md` (K-25).
- **Yapılan (10-14):**
  - `otomat/hikaye/kart.py`: kart metni (gpt-oss; kanca + 3-5 cümle, `[[vurgu]]`), kod kapısı (sayı/ad kaynakta, yıl
    sayı sınırına girmez, vurgu sayısı ve uzunluğu, kelime), olgu hakemi, en çok 4 tur onarım; görsel: makalenin
    Commons ana görseli (serbest lisans, raster, ≥ 400 px, OCR'da ≥ 40 harf = belge → elenir), yoksa tek AI
    illüstrasyonu (panel/yazı çıkarsa bir kez yeniden); 8 sn render (cos zoom, döngüde sıçrama yok), müzik -16 LUFS.
  - Kabul kart dalı (cümle/kelime/kanca, Wikimedia atfı, tek görsel, 5-12 sn); çeviri altyazısız (srt yok, başlık ve
    açıklama 4 dile). Haftalık raporda video başına "Kalan" (engaged / görüntüleme) ve kanal oranı.
  - Testler 237 → 260 (`test_hikaye_kart.py`; iki testin bozuk koda karşı düştüğü elle denendi). Yerel uçtan uca
    (metin modeli sahte, kota kapalıydı): Molasses ve Dancing plague gerçek Commons görseliyle kabulden geçti, Tarrare'nin
    belge görseli elendi.
  - Test izolasyonu açığı: senaryosu sahtelenmiş bir test kart yoluna sapıp yerelde gerçek Cloudflare'e istek attı
    (`cf.kimlik` `sirlar/cloudflare.json`'a düşüyordu; CI'da dosya yok). `conftest` artık Cloudflare, YouTube ve
    Buffer kimliklerini testte kapatıyor.
- **İlk kart (10-15 koşusu, 10-17 slotu, `BpF0N2oblvg`):** Hobby Lobby kaçakçılık skandalı; kod kapısı ve hakem ilk
  turda temiz, olgular Wikipedia'yla tutarlı, 8 sn. Makalenin Commons görseli yok, AI illüstrasyonu (mağaza koridoru;
  tarifteki tabletler çizilmemiş, bir kez yeniden çizildi). Bulunan üç hata düzeltildi:
  - Çeviri kartta hiç çalışmıyordu: altyazı listesi boş, "çevrilmemiş çıktı" kontrolü `[] == []` ile dört dilin
    dördünü reddetti. Boş listede kontrol yalnız başlık/açıklamaya bakar; istem cümle bölümünü sormaz.
  - Çeviri onarımı kartta her dil için srt arayıp "altyazı yüklenemedi" alarmı çalacaktı; `en.srt` yoksa srt
    adımı atlanır. 10-17 videosunun dört dili bir sonraki koşuda bu yoldan tamamlanır.
  - Model `[[ $1.6 million]]` yazıyor, açıklamada çift boşluk kalıyordu: işaret içi kenar boşluğu atılır.
  - Çeviri istemi: "yer adlarını aynen koru" Almancada "UAE dealers", "US customs" bırakıyordu; rakam ve hashtag
    aynen, gerisi (million, yer adı) hedef dilde. Canlı es/de/fr denemesi temiz.
  - Bugüne sabitlenmiş pist testi (10-14 slotu) 10-15'te düştü; gerçek saate göreli yapıldı. 260 → 263 test.
- **Yayında kalan sahneli Earth videoları:** Bartman (10-14), Heraclitus (10-15), Ganesha (10-16). Kıyas tabanı.
- **Üçüncü denetim (2026-10-15, Scryne: "eksikliklerin ve hataların tamamını çöz"):** dört bağımsız inceleme (kart
  biçimi, orkestrasyon + iş akışı, hikâye hattı, yayın + analitik), ~46 bulgu; doğrulananlar düzeltildi. 263 → 307
  test; yeni 44 testin 44'ü eski kodda düşüyor (`tests/test_denetim3*.py`).
  - Canlı bulgu: Ganesha'nın (`CgRlUjXj9F8`, 10-16) fr/pt altyazıları 10-14'te YouTube kotasına takıldı (iki kanal tek
    Cloud projesi = günlük 10.000 birim; o gün elle marka işi de vardı); alarm çaldı ama hiçbir koşu yeniden
    denemiyordu. Artık düşen iz `altyazi_eksik` kuyruğuna girer, kota dolunca kalan diller denenmez, sonraki koşu önce
    videonun izlerini okuyup (çift iz açmadan) tamamlar; 3 kota dışı hatadan sonra alarmla vazgeçer. Ganesha'nın iki
    dili kuyruğa elle yazıldı. Alarm satırı HttpError'un nedenini taşır (`HttpError 403 quotaExceeded`; eskiden 200
    karakterde kesilen URL'ydi). Koşunun ölçülmüş YouTube birimi günlük kayıtta (`yt_birim`), portföy tahmin yerine onu
    kullanır (tahmin kartta da 5 altyazı sayıyordu).
  - Kart (10-17 Hobby Lobby karesi incelendi): AI görseli dikey çiziliyor, bant yatay olduğu için %70'i kırpılıyordu;
    konunun kendisi (masadaki tabletler) karede yoktu → kart görseli yatay 1344×768, istem "konu ortada" (canlı
    denendi). Atıf satırı görsel bandının içine (eskiden Shorts arayüzünün altında, uzun yazar adı kesik). İşarete
    bitişik yazı ayrılıyordu ("Lobby 's"); iç içe/bozuk `[[ ]]` ekrana parantezle çıkıp kabulden geçiyordu; onarım cümle
    ekleyip silemiyordu (iki öğeye sıkışmış kart dört turu boşa yakardı); 3 kelimeden kısa cümle ve ekrana sığmayan
    paragraf ancak render'dan sonra düşüyordu (artık kod kapısında). Lisans süzgeci CC BY-NC/ND'yi geçiriyordu; atıfta
    lisans bağlantısı ve "cropped" notu yok, "Unknown photographer; restored by X" yazarı boş kalıyordu; saydam PNG
    siyaha dönüyordu. Çeviri `captions: [""]` döndürünce kartın dili düşüyordu. Hazır üretim eski biçimin (sahneli)
    yayınlanmamış videosunu kart deneyine karıştırabiliyordu. Müzik döngüsündeki sönme 0,7 → 0,25 sn.
  - **Earth `donem` 10-17** (ilk kart): haydut ödülleri ve K-14 sayacı 8 sn kartları 30 sn sahneli videolarla
    karıştırmasın (Orbit K-24 gibi). **Earth K-14 karar günü buna göre kayar (~12-11).**
  - **"Kalan" uyarısı:** Shorts görüntülemesi 2025-03'ten beri her yeniden oynatmayı sayar, engaged saymaz; döngüye
    giren 8 sn kartta Kalan olduğundan düşük görünür. Faz 16 kararı Kalan'la birlikte ortalama izlenme %'sine de bakar
    (%100'ü aşıyorsa izleyici kartı döndürüyor); rapor bunu tablonun altına yazar.
  - Orkestrasyon: Üret adımının 33 dk sınırı Buffer beklemesinin ortasına düşerse kayıt yoktu, sonraki koşu aynı videoyu
    yeniden gönderirdi → Buffer id'yi verir vermez kayıt (+ planlama onarımı işareti), SIGTERM `finally`'leri koşturur,
    koşu kesilince hikâye harcanır; 12 dk'yı geçen koşu ikinci videoya başlamaz. Bakım koşusu (rapor, onarım) havuz,
    kimlik ve Buffer sınırına bakmadan açık alarmı kapatıyordu → yalnız alarmsız tam koşu kapatır. Kayıt adımı
    `raporlar/` çakışmasında hiç kaydetmiyordu. İş düşünce Python'un alarmına iş durumu eklenir. Önceki artifact'lar
    koşu sayısıyla değil son 4 günle seçilir. Artifact'ı olmayan ya da çevirisi hep düşen video her cron'u yayınına
    kadar bakım koşusuna çeviriyordu → 3 denemede vazgeçilir. Repo değişkeni yoksa kanal sessizce teslim moduna
    düşüyordu → alarm. Dal denemesi main'in eşzamanlılık grubunu paylaşıyor ve kanal kimliğini yazıyordu. uv sürümü
    sabit (0.13.1).
  - Yayın: medya Pages beklemesinde düşünce public repoda kalıyordu; **otomat-site tarihçesi** her videoyu (geri
    çekilenler dahil) tutuyordu, 10 günde 294 MB (Pages sınırı 1 GB, ~1 ayda dolacaktı) → medya klasörü boşaldıkça dal
    tek commit'e sıkıştırılır (kira korumalı force push; gerçek git ile sınandı). Buffer yoklamasında tek GraphQL
    hıçkırığı gönderiyi "belirsiz" yapıp hikâyeyi harcıyordu (artık üst üste 3). `<` `>` YouTube metninde 400 verip
    planlamayı düşürürdü (Commons yazar alanı). Haftalık rapor pazartesi yazılıyordu, Analytics son 2-3 günü eksik
    sayıyordu → hafta bitimi + 3 gün; "Konu" sütunu haydudun kolunu, "düşen" kota koşusunu saymaz. Site sayfaları tek
    kanal ve veri videoları anlatıyordu (Google API politikası doğru beyan ister) → iki kanal, kaynaklar, AI üretimi,
    Buffer, kanal ayarları; `yayin-oncesi` taraması temiz.
  - Hikâye hattı (Orbit): bir sahne filtreye takılınca öbürleri çizilmeye devam ediyordu (~470 neuron boşa); stil
    değişince sürdürülen senaryo her koşu kareleri yeniden siliyordu; yeniden çizilen kare panel/OCR denetiminden
    geçmiyor, panel yeniden çiziminin istemi sonraki çizimlerde geri geliyordu, ikinci görünüş turunun tohumları ilkiyle
    çakışıyordu. Ad kapısı Unicode adları ("Pérez"), unvandan sonrakini ("Dr. X") denetlemiyor, aksanı farklı yazılmış
    gerçek adı reddediyordu. Son 24 saatte düzenlenmiş makale anlatılmaz (vandalizm/istem enjeksiyonu her denetimden
    geçerdi), havuzdan da düşmez. "bullshit" gibi bitişik küfür süzgeçten geçiyordu. Uzun tire tek başına kelime
    oluyordu. Cloudflare yeniden denemesi üstel. Boş cümle listesi kabulü çökertiyordu.
  - Bilerek açık: YouTube kotasının iki kanal arasında önceden bütçelenmesi (ölçüm artık var; kuyruk ve pist onarımı
    kota taşmasını karşılıyor); bakım koşularının neuron/Buffer harcaması günlük kayda yazılmıyor; Wikipedia metni
    revizyona sabitlenmiyor (24 saat süzgeci yetiyor sayıldı).
- **Yayın öncesi kart incelemesi (2026-10-17):** 10-16 ve 10-17 koşuları (iki kanal, 4 koşu) alarmsız; iki kanalda
  pist 10-19'a kadar dolu, hepsi 4 dilli. Hobby Lobby (`BpF0N2oblvg`) 14:00'te yayında, 5 dil
  yerelleştirmesi canlıda doğrulandı. Zelda (10-18, ilk Commons görselli kart: yatay bant ve bant içi atıf doğru) ve
  Montauk (10-19) karesi ve olguları Wikipedia'yla karşılaştırıldı, tutarlı.
  - Bulgu: Montauk kartı "**The article** speculated…" diyor; makalenin kendi cümlesi ("The light-hearted article",
    bir gazete yazısı) taşınmış, izleyici hangi yazı olduğunu bilmiyor. Hakem olgu olarak doğru buldu. Kod kapısına
    `senaryo.kaynak_gondermesi` (kart + sahneli): "Wikipedia", "this article", "according to the source" ve önce bir
    yazı anılmadan "the article/report". Eldeki 16 geçmiş senaryoda yalnız Montauk'u işaretliyor. Video bırakıldı
    (kusur anlamı bozmuyor; geri çekmek deneyden bir slot alırdı). 307 → 311 test.
  - Gözlem: anlatıcısız kartta YouTube'un otomatik altyazısı müziği Vietnamca sanıyor (`asr`, `vi`); videonun
    `defaultAudioLanguage` değeri `en`. Silinemez (asr), etkisi altyazıyı açan izleyiciyle sınırlı; dokunulmadı.
  - **Takvim:** ölçüm penceresi yayın günü + 2 gün, üstüne 2 gün Analytics gecikmesi. 10-17 kartı 10-22'de, beşinci
    kart (10-21) 10-26'da ölçülür; **Faz 16 kararı ~10-26.** Kıyas tabanı canlıda: Bartman (sahneli) 3 günlük
    pencerede 200 görüntüleme, %31,5 Kalan, %50,5 izlenme.

- **K-33 Shorts tek kanala indi (2026-10-18, Scryne: "shorts kanallarını ya kapatalım ya da 1 tanesiyle
  ilerleyelim"):** son 28 gün Earth 662 görüntüleme / 3 abone (son 8 video 5-388, medyan ~55), Orbit 158 / 0 (son 8
  videonun beşi 0-3). **Orbit (Lanternbug Tales) durdu:** günlük matristen ve yayın kontrolünden çıktı, profil ve token
  duruyor, Buffer'da planlı son videolar yayına çıkar, kanal silinmedi. **Earth tek Shorts kanalı:** kart deneyi 10-26
  kararına kadar sürer; oran tutmazsa Earth de durur ve Shorts emeği One Ticket Back'te film kesitlerine (aynı kanalda
  uzun videoya abone çeken dikey fragmanlar) gider.

- **Sonuç ve K-35: Shorts durdu (2026-10-23).** Yayın günü + 2 günlük pencere (`olcumler`), Kalan = engaged / görüntüleme:

  | Biçim | Video | Görüntüleme | Kalan | Ort. izlenme |
  | --- | --- | --- | --- | --- |
  | sahneli | Acacia (10-11) | 81 | %38 | %54 |
  | sahneli | Cubs fan (10-14) | 389 | %31 | %58 |
  | sahneli | Ganesha (10-16) | 139 | %35 | %67 |
  | kart | Hobby Lobby (10-17) | 66 | %32 | %196 |
  | kart | Zelda (10-18) | 1.421 | %32 | %159 |
  | kart | Montauk, Paperclip, McArthur (10-19…21; canlı, pencere kapanmadan) | 3 · 450 · 95 | %33 · %32 · %26 | %223 · %149 · %169 |

  Kart görüntülemeyi artırdı (medyan ~59 → ~145) ama Kalan iki biçimde de %31 civarında kaldı: izleyicinin üçte ikisi
  ilk saniyede, ne görürse görsün kaydırıyor. Kalan izleyici kartı döndürüyor (%150-220), yani içerik değil akıştaki ilk
  kare/konu tutmuyor. Eşik %50, beş kartın hiçbiri %33'ü geçmedi; 10-21 kartının pencere ölçümü 10-26'da gelecekti
  ama eşiğe 17 puan uzak, kararı değiştiremez. K-14 tarafı: ilk karttan bu yana 1.509 / 1.200.000.
  **Karar (K-33'ün önceden yazılmış kuralı):** Earth de durur. `uret` ve `portfoy` işleri kapalı (`if: false`),
  cron'lar 06:17 + 16:47'ye indi (yalnız film raporu); profil, token, `durum/otomat.db` ve kod duruyor, geri açma
  tarifi `gunluk.yml` başında. Pistteki son iki video (Trump Burger 10-24, Third-pound burger 10-25) dört dilli,
  YouTube'da planlı; açık alarm, onarım kuyruğu ve otomat-site'ta kalan medya yok. Orbit gibi kanal silinmedi.
  Ders: Shorts akışında konu ve paketleme değişse de ilk saniye kaydırması değişmedi; üç biçim (veri, sahneli, kart)
  boyunca hiçbir video kendi kitlesini bulamadı. Uzun videoda izleyici bir başlık ve kapağı seçerek gelir, ölçüm de
  bu yüzden orada (Faz 18).

### Faz 17: Uzun animasyonlu hikâye (2026-10-17)
- **Neden:** Scryne: "shorts yerine bu tarzda [Day One Films] bir kanal büyütsek… normal videolar… çok profesyonel olmalı;
  tarihi figürler, yaşanmış ilginç olaylar, bir karakterin macerası." Araştırma, kararlar (K-26…K-30) ve pilot ölçümleri:
  `docs/arastirma/11-uzun-video.md`.
- **Yapılan (10-17…10-18):** `otomat/film/` (Shorts motorundan bağımsız, yerel GPU): senaryo JSON'u ve denetimi, FLUX.2
  klein karakter kartı + `ReferenceLatent` sahneleri, Wan 2.2 TI2V-5B klipleri, Chatterbox anlatım (Kokoro'dan sentetik
  referans ses) + parça başına Whisper kapısı, PIL/ffmpeg kurgu (kamera, tarih damgası, bölüm kartı, bitiş payı, müzik
  yatağı), kapak, bölümlü açıklama. `tests/test_film.py` 23 test; toplam 330 → 334.
- **Pilot (Violet Jessop) ✅ üretildi ve doğrulandı (10-18):** 7:42, -14,4 LUFS; bitmiş videonun sesi Whisper'da %0,8
  kelime farkı, bütün sayılar tutuyor; 96 sahnenin hepsi ve 21 klibin hepsi kare kare incelendi. Üretimde bulunan altı
  kusur sınıfı (bellek, Wan'ın yüz bozması ve kadraja nesne sokması, yan karakterlerin gerçekçi çizilmesi, TTS'in yılı
  yanlış okuması, okunmayan damga) kalıcı düzeltildi; ayrıntı araştırma notunda.
- **Film 2 (Klondike) ✅ üretildi ve doğrulandı (10-18):** K-31 biçimi ("What if you…", İngilizce), 10:38, -14,4 LUFS,
  bitmiş videonun sesi %1,7 kelime farkı ve bütün sayılar tutuyor; 103 sahne ve 19 klip incelendi (33 klibin 14'ü
  bozuktu). Karakter tarifi istemde, sayı kapısı yanlış alarmları düzeltildi; 334 → 338 test.
- **Bir aylık stok (10-18):** Lowell (8:27) ve Ellis Island (8:13) üretildi ve doğrulandı; dört filmin 3'er kesiti
  (`kesit.py`). Takvim (K-34): Klondike 10-24, Violet Jessop 10-31, Lowell 11-07, Ellis 11-14 (cumartesi 19:00 UTC),
  kesitler aradaki pazartesi/çarşamba/cuma. Yükleme yolu (`yukle.py`) yazıldı ve One Ticket Back token'ı alındı.
- **Wan 14B (10-18):** 5B'nin bozuk klipleri yüzünden Lowell ve Ellis durağandı (6 ve 2 klip). Wan 2.2 I2V-A14B GGUF Q3
  (iki istekte iki uzman, 16 fps) + yalnız görseldekini anlatan istemlerle Lowell 20, Ellis 16 klip; ikisi yeniden
  kurgulandı, doğrulandı, kesitleri yenilendi. Ayrıntı: `docs/arastirma/11-uzun-video.md` "Wan 14B'ye geçiş".
- **Yükleme (10-19):** K-30 denemesi geçti (unlisted yüklenen Klondike işlendikten sonra da unlisted, kapak tamam; kilit
  yok). Klondike `bx557A2rIHQ` 10-24 19:00 UTC'ye planlı, 3 kesiti 10-26/28/30. Hesap temkini için günde bir film + 3
  kesit: Violet Jessop 10-19 Görev Zamanlayıcı'dan yüklendi. Scryne "şimdi yükle" dedi: Lowell filmi ve ilk kesiti
  girdi, ikinci kesitte `uploadLimitExceeded` (kanal 24 saatte 10 video; Klondike 4 + Violet 4 + Lowell 2). Kalan 6
  (Lowell 2 kesit, Ellis film + 3 kesit) 10-20 03:45 TR'de tek görevle (`Otomat-Yukle-kalan`,
  `calisma/film/yukle_sira.cmd`, kayıt `calisma/film/yukleme_sira.log`; önceki film bitmeden çalışmaz, yüklenmiş kesit
  atlanır). Denetimde bulunan: `planla` status'u eksik alanla yazınca Klondike gömülemez olmuştu; artık
  `youtube.tam_durum` ile, canlıdaki düzeltildi. 10 videonun gizlilik, `publishAt`, süre, çözünürlük, başlık, açıklama,
  bölümler, etiket, kategori ve kesit-film bağı denetimden temiz geçti.
- **İkinci ay (10-20):** Scryne: "bir sonraki ayın videolarını da üret… tektek sırayla". Dört film üretildi ve
  doğrulandı, biçimler dönüşümlü: Graf Zeppelin (What if you, 1929) 11-21, Emperor Norton (kişi) 11-28, Pony Express
  (What if you, 1860) 12-05, Great Stink (olay, Londra 1858) 12-12; her birinin 3 kesiti. Süreler 8:21-8:43, uçtan uca
  Whisper %0,5-1,7, sayılar tam. Yükleme günde bir film + 3 kesit, Görev Zamanlayıcı'dan 10-21…10-24 04:00
  (`Otomat-Yukle-zeppelin/norton/pony/stink`). Anlatım kapısında iki yanlış alarm kodda düzeldi ("$3.55", "£3m"; film
  testleri 36 → 38). Ayrıntı ve dersler (sakal burun çizdiriyor, modern dünya sızıntısı, bellek
  bekçisinin yanlış ölçüsü): `docs/arastirma/11-uzun-video.md` "İkinci ay".
- **Film raporu (10-21):** Scryne kanal analizi istedi. Canlı durum: One Ticket Back'te 0 public video, 20 planlı;
  Earth karta geçince video medyanı ~59'dan ~145'e çıktı (Zelda 1.416), ama Kalan %31'de sabit kaldı. Film kanalı
  hiçbir rapora bağlı değildi. `otomat/film/rapor.py` eklendi: haftalık `raporlar/film/` raporu (film başına ilk 7
  gün görüntüleme, izlenme saati, ortalama süre/%, 30. sn'de kalan, abone; kesitler; filmlere trafik; YPP saati).
  Kesit, açıklamasındaki "Full film:" bağlantısından filmine bağlanır (yükleme kayıtları Actions'ta yok). Günlük iş
  akışında `film` işi var (secret `YT_TOKEN_JSON_FILM`), portföy raporu film bölümünü okuyor. İlk rapor H43, 10-28'de.
  Sorgular canlı API'de denendi. Gösterim ve tıklama oranı API'de yok, Studio'dan okunur. 359 → 367 test.
- **Kalan (Bitti kriteri):** pilotun yayını (10-31); ikinci ve üçüncü film farklı yapıda yayında. Süre: pilot 8 dk alt sınırının altında kaldı, sonraki senaryolar ~1.500 kelime.
- **Yayın öncesi (10-23):** 28 video planlı (8 film + 20 kesit; Great Stink ve 3 kesiti 10-24 17:00 TR görevinde,
  `Otomat-Yukle-stink`, bilgisayar açık ve oturum açık olmalı). Stok 12-12 filmine, kesitler 12-18'e kadar yetiyor.
  **Yeni film üretimi Faz 18 kararına kadar durur:** sekiz film seyirciyle hiç buluşmamış bir biçimle üretildi; Shorts
  tarafında iki kez (veri, sahneli) önce üretip sonra izlenmediğini öğrendik. Klondike kapağı ("ONE TON.", tek
  karakter, koyu zemin) ve açıklaması (ilk satır özet, 8 bölüm, kaynak, müzik atfı, AI beyanı) incelendi; veri olmadan
  değiştirilmedi.

### Faz 19: Spor Shorts kanalı (2026-10-24, K-37)
- **Neden:** Scryne (10-24): "shorts kanalı açalım… gerçek görüntüler kullanalım, anlatımlı, bir olayı anlatsın,
  popüler şeyler (mma, futbol)"; araştırmadan sonra "herşeyi sana bırakıyorum, para kazanayım yeterli, günde 2-3
  shorts". K-36'yı (yeni Shorts kanalı açılmaz) Scryne'ın kararı açar. Önceki dört Shorts denemesinin ortak zaafı
  hazır kitlesi olmayan konuydu (%31 Kalan, `docs/arastirma/12`); spor hazır talebe bağlanır (PitchnCage: UFC kurgusu,
  28 günde 7,4M görüntüleme, `docs/arastirma/13`).
- **K-37 (karar):**
  - Sıfırdan yeni kanal **Arena Lore** (İngilizce, Sports), One Ticket Back'ten ayrı. Yayın görüntüsü ve fotoğraf
    yok: lisans yolu yok (UFC/PL/LaLiga/UEFA creator programı bulunamadı), talepli Short'un geliri hak sahibine gider,
    3 ihtar kişiyi kapatır ve One Ticket Back'i de götürür (support 2814000, 2802168).
  - Hikâye motorunun sahne biçimi (anlatıcı + 7-8 illüstrasyon, ~35 sn), yeni `spor` senaryo türü: aynı olgu hakemi,
    sayı/ad kapısı; görsel kuralı gerçek kişinin benzerini, logo/armayı, numaralı formayı ve kanı yasaklar, kadro rol
    adıyla (the champion, the striker). Stil grafik roman (gerçekçi değil: sentetik içerik etiketi gerekmez).
  - Üç seri üç profil (`kanallar/futbol`, `mma`, `boks`, `grup = "spor"`): ad, token (`YT_TOKEN_JSON_SPOR`) ve Buffer
    kanalı ortak; havuz, durum, rapor, haydut ve yayın saati (16:00 / 01:00 / 21:00 UTC) seri başına. Motor günde bir
    slot bilir (`durum.yayin_slotu`, `secimler.tarih` birincil anahtar): üç profil günde üç video verir, slot
    mantığına dokunulmaz.
  - Havuz: Wikipedia kategori ağacından maç/dövüş/olay makaleleri, son 60 günün görüntülemesiyle (≥ 15/gün) ve
    TypeSafe `jev-1.14.0` ile süzüldü (`spikes/s17_spor_havuz.py`; `hikaye`, `dram` ≥ 0,5; `hassas`, `siyaset`,
    `olmadi` < 0,5). Seçim kol içinde görüntülemenin kareköküyle ağırlıklı.
  - Diller: İngilizce + es, pt (altyazı izi dil başına 400 birim; YouTube kotası film kanalıyla ortak).
- **Risk ve önlem:** günde 3 otomatik video spam politikasının (2801973) hedefi olabilir: her video ayrı gerçek olay,
  olgu hakeminden geçmeyen yayına çıkmaz, açıklamada kaynak ve "Illustrations made with AI".
- **Ölçüm ve devam kuralı (önceden yazıldı):** ilk public videodan 30 gün sonra (~90 video), seri başına Kalan
  (engaged / görüntüleme, Faz 16'daki ölçü) ve görüntüleme. Para eşiği yeni kanal için 90 günde 20M Shorts
  görüntülemesi (2027-02'den; `docs/arastirma/12`), yani 30 günde ~6,7M.
  - Kalan ≥ %50 ve 30 günde ≥ 1M görüntüleme: sürer; en iyi seri ikinci slota çıkar (günde 4-5 video).
  - Kalan %40-50 ya da 1M altı: biçim tek değişkenle denenir (önce ilk kare/kanca), en kötü seri durur.
  - Kalan < %40 ve 30 günde < 300K: kanal durur (K-35'in kuralı).
- **İlerleme:**
  - 10-24: Scryne kanalı açtı (gün 1): **Arena Lore**, `@arenalorestories` (`@arenalore` dolu), kanal kimliği
    `UCfIUpTZAatx5LcGpFSg8zGQ` (oturumsuz sayfadan okundu). Buffer gün 2 (10-25), yetki gün 3 (10-26).
  - 10-24: marka kiti `docs/marka/arenalore/` (kemer kapılı A: arenanın kapısı; altın `#FFD84D` / mürekkep siyahı
    `#121214`, Barlow Condensed; `docs/marka/arena_gorselleri.py`) ve `kanallar/futbol/marka.toml` (açıklama en/es/pt,
    anahtar kelime, banner, filigran). Kimliği ilk koşu uygular; profil resmi Studio'dan Scryne yükler.
  - 10-25: Buffer bağlandı (gün 2), kanal kimliği üç profile yazıldı.
  - 10-26: YouTube yetkisi (gün 3) Arena Lore'a ait doğrulandı, `YT_TOKEN_JSON_SPOR` secret'ta. Deneme videoları
    (yerel, `calisma/hikaye_deneme*`) üç kusur sınıfı gösterdi, kalıcı düzeltildi (`otomat/hikaye/senaryo.py`):
    - **Yanlış sonuç hakemden geçti:** Rumble in the Jungle "the champion retained his title" (unvan el değiştirmişti).
      Ortak istem 3 denemede 1 yakaladı. Spor hakemi önce sonucu kaynaktan yazıyor (`SORUN_SEMA_SPOR`: kazanan,
      kaybeden, unvan önce/sonra; 5/4) ve iki kez soruluyor (`HAKEM_TEKRAR`, birleşik kaçırma ~%4).
    - **Kadro yanlış görünüşle çizildi:** rol adıyla (the champion/challenger) Foreman beyaz çıktı, model figürleri ten
      rengiyle ayırmıştı. Kadro adı forma rengiyle; kadroda gerçek kişi `person` alanında (çizere gitmez);
      `kadro_denetle` görünüşü gerçek kişiyle kıyaslıyor (3/3 düzeltti, doğru kadroya dokunmadı), yalnız emin
      olduğunda (`certain`; UFC 193'te Herb Dean'i yanlış yöne çevirdi). Model kurala rağmen kadroya gerçek ad yazınca
      (`Rousey`, `Holm`) `adsiz_kadro` kodla "the figure in red"e çeviriyor.
    - **Hikâye yerine liste / sonuçsuz bitiş:** MMA havuzunun 151 adayının 143'ü organizasyon makalesi; UFC 332 kart
      dökümü oldu. İstem en dramatik tek dövüşü anlatır; kanca sonrası zaman sırası; sonuç söylenmeden bitemez (İstanbul
      2005 penaltılar başlarken bitmişti; hakem son satırı işaretler).
    Düzeltilmiş Rumble: sonuç doğru, sıra doğru, iki figür de doğru; 2.383 neuron. Video başına 1.700-3.500 neuron
    (hakem turuna göre): günde 3 video bedava 10.000'e sığar, pist dolarken kotaya takılan slot sonraki koşuya kalır.
    Matris earth → futbol, mma, boks (`OTOMAT_YAYIN_*` = buffer); 21:37 telafi cron'u geri geldi. 379 test.
  - 10-28: ilk public video (MMA, Pride 33) ~12 saatte 72 görüntüleme, 3 beğeni (Earth videoları ömür boyu 3-63).
    **Günde 3 video bedava kotaya sığmadı:** 10-27/28'in dört videosu 2.666-3.715 neuron (+80-165 çeviri; üçünün
    toplamı 10.334); 10-28'in iki koşusunda futbol ve MMA `KotaHatasi` ile düştü, yarı yolda ~1.950 neuron yandı,
    10-29'un futbol/MMA slotu boş kaldı. Döküm (artifact meta.json): görsel sabit ~1.250-1.400 (8 × 156), kalanı
    metin; her video dört hakem turunun hepsini kullandı ve her turda hakem iki kez soruldu. Düzeltme:
    - Spor hakeminin ikinci çağrısı ara turda yalnız temiz görünen senaryoya (`_hakem(ara=, kirli=)`); kabul edilen
      metin yine iki çağrıdan geçer. Ertelenen bulgu için spor bir tur fazla alır (`EK_TUR`). Beklenen: video başına
      ~500 neuron az (~2.750 çeviri dahil, günde ~8.250).
    - Seri işleri sırayla (`max-parallel: 1`, sıra MMA → futbol → boks, yayın saatine göre).
    - Scryne token'a Account Analytics: Read ekledi; Cloudflare'in saatlik sayımı (`aiInferenceAdaptiveGroups`):
      10-27 21:00 koşusu 6.009 metin + 2.605 görsel = 8.614 (üç video, ~2.870/video), 10-28 00:43 koşusu 6.881 + 938.
      **Görsel karesi 104,2 neuron** (4 karo; biz 6 karo, 156 sayıyorduk: `cf.GORSEL_NEURON` düzeltildi). Maliyetin
      ~%75'i metin. 00:43 koşusunda raporlar ~3.100 metin neuron'unu kaçırdı (kaynağı bulunamadı; zaman aşımı yok).
      Pencere kayan 24 saat, engel gecikmeli: 00:43'te pencerede 8,9k varken üç paralel iş 7,8k daha harcayabildi,
      sonra 12:57'de (günlük sayaç 7,8k iken) kapalıydı. Paralel taşma ertesi günün bütçesini de yiyor.
    - Bütçe (`gunluk.harcanan_neuron`): Cloudflare analitiği (`cf.harcanan`) ile rapor satırlarının büyüğü, analitik
      okunamazsa raporlar. Kalan < 3.300 iken, önünde ona yetişen (slottan ≥ 2 sa önce başlayan) cron koşusu olan slot
      başlamaz; yetişen koşusu olmayan slot yine denenir (`yetisen_kosu_var`, `KOSU_SAATLERI` cron'larla testte eşli).
    Ölçülecek: 10-29…11-04 haftasında video başına neuron (Cloudflare sayımıyla hedef ≤ 2.500) ve boş slot (hedef 0).
  - 11-14 (bitirme denetimi; karar ana oturumda, Scryne'ın "kalan her şeyi bitir" yetkisiyle): **boks 11-06'dan beri
    hiç video üretmedi.** Son 7 günün her boks koşusu `bos` (cf_kalan 697-2.986). Sırada önce koşan MMA ve futbol her
    koşuda iki video üretip pistin iki gün ötesini dolduruyor, boksun ertesi günkü slotuna bütçe kalmıyordu: 11-14
    sabahı MMA ve futbol 11-15/16'ya kadar dolu, boksun son videosu 11-06. Kural "bütçe ≥ 3.300 ise üret"ti; seri
    sırası (yayın saatine göre MMA → futbol → boks) fiilen öncelik sırası olmuştu.
    **Karar: ortak bütçe slot zamanına göre paylaşılır.** Yetişen koşusu olan bir slot için eşik `3.300 × (1 + n)`;
    n, aynı gruptaki ve en yakın boş slotu bu slottan erken olan öteki seri sayısı (`gunluk.oncelikli_seriler`,
    `grup_bos_slotlari`: öteki serilerin durum veritabanı salt-okunur). Böylece en erken boş slot her zaman bütçenin
    ilk payını alır; hiçbir seri başkasının uzak slotu yüzünden yakın slotunu kaçırmaz. Yetişen koşusu olmayan slot
    eskisi gibi yine denenir. Testler: `test_ortak_butce_once_erken_slotu_bos_seriye_kalir` (eski eşikle iki durum
    düşüyor), `test_grup_bos_slotlari_oteki_serilerin_en_yakin_bos_slotu`. Kuru koşu (gerçek durumlar, bellekte;
    11-14 06:17, 10.000 neuron): eski kural MMA 11-15 + 11-16, futbol 11-16; boks ertelenir. Yeni kural MMA 11-15 + 11-16,
    futbol ertelenir (11-15'e kadar dolu), boks 11-14'ü üretir. 6.000 neuron'la: eski kuralda yalnız MMA, yeni kuralda
    yalnız boks (en erken boş slot). Ölçülecek: 11-15…11-21 haftasında üç serinin boş slotu (hedef 0).
- **Bitti Kriteri:** tablodaki gibi.

### Faz 23: Uzun belgesel, tek kanal (2026-12-08, K-53)
- **Neden:** Scryne (12-08): "hala bu youtube işini çözemedik… para kazanma hiçbir kanalda açılmadı" → "bizim kanala
  bakma… başarılı olmuş, izlenme alan, para kazanan kanallara bakman lazım" → "herşeyi sana bırakıyorum". Ölçüm ve
  gerekçe: `docs/arastirma/18-basarili-kanallar.md`. 2024-06 sonrası açılıp büyüyen yüzsüz tarih/açıklayıcı kanallarının
  ortak formülü: 30-60+ dk belgesel, büyük ve bilinen konu, tek başlık kalıbı, sık yayın, Shorts yok. YPP eşiği
  2027-02-01'de yeni başvurularda 8.000 saate çıkıyor; para uzun videonun izlenme saatinde.
- **Durdu (Scryne onayı, "hepsi dursun"):** Arena Lore üretimi (`gunluk.yml` `uret` işi `if: false`; film raporu sürer),
  `Otomat-Trend-gunluk`, One Ticket Back (zaten elle). Kısa formatlı `Otomat-Tarih-gunluk` de spike sonucuna kadar
  kapalı. Kanallar silinmedi; geri açma yolu satırların yanında.
- **Uyarı:** Arthur Revives the Past (YZ ağırlıklı, 57 dk, 4M izlenmeli video) 2026-12-07'de "unsatisfying or
  off-putting content" gerekçesiyle gelirden çıkarıldı. Görsel ağırlığı gerçek arşiv/müze/harita/stok; YZ görsel azınlık.
- **Mimari (12-10/11, `belgesel-spike` → main):** ayrı motor yok; trend motoru `belgesel` profiliyle (`profil.py`:
  `uzun=True`, `hesap="tarih"` → Odd Chapters'ın token ve markası). Konu `kanallar/belgesel/havuz.json` (88 büyük konu,
  Wikipedia uzunluğu ölçülü) + editör + araştırma planı (`belgesel.py`: 6-10 ilgili makale, 25-35 Commons araması).
  Senaryo 6-8 bölüm, ~4.500 kelime, bölüm yalnız iskeletin verdiği kaynakları görür; olgu denetimi bölüm bölüm ve yalnız
  atıf yapılan kaynaklarla; görsel en çok 4 kez, 15 sahne arayla. Senaryodan sonra `sahne_gorsel.py`: tam uyan görseli
  olmayan sahneye satırdan Commons sorgusu + kontak sayfasında görüntüyle seçim. Anlatım Ming + ritim son işlemi
  (`anlatim.Ritim`: tempo 0,93, metne göre nefes, -58 dB oda tonu). Müzik parçası ≤ 150 sn. Video bölüm kartlarından
  parçalara bölünür; parça başına eleştirmen ve render, parçalar uç uca + tam ses tek adımda -14 LUFS. Shorts yok.
- **Spike ölçümü (Pompeii, 12-10/11; `calisma/belgesel/2026-12-10-pompeii/`):**

  | Ölçüt | Sonuç |
  | --- | --- |
  | Süre | 32:42 (1.962 sn), 220 sahne, 4.465 kelime, 8 bölüm; 1080p30, -14,0 LUFS, kara kare yok |
  | Ritim | Pompeii deneme metninde 143 kelime/dk, orta durak 0,63 sn, 80 sn'de 13,7 uzun durak (çıta 140-150 / ~0,55 / 9-11) |
  | Görsel havuzu | 340 ham → süzgeç 129 (etkin 103) + sahne araması 76 = 207; kullanılan tekil 156, stok klip 18 |
  | Anlamsız görsel (eleştirmen) | Sahne aramasından önce fotoğraf sahnelerinin ~%49'u; aranan görselde %20, eski havuzda %49. Toplam P0 58 |
  | Tekrar | En çok kullanılan görsel 5 kez (plan_kur yedeği tavanı görmüyor), eleştirmen tekrar bulgusu 39 → 24 |
  | Süre (kesintisiz tahmin) | kaynak+süzgeç ~15 dk, senaryo ~25 dk, denetim ~8 dk, sahne görseli ~12 dk, ses ~65 dk, stok ~6 dk, müzik ~3 dk, eleştirmen ~60 dk, render ~50 dk (4 işçi) / ~2 sa (tek işçi) → ~4-5 sa |
  | Claude | Senaryo 36 çağrı (API eşdeğeri ~$6). Bir video bir 5 saatlik pencereyi aşıyor; en büyük kalem eleştirmenin görüntülü çağrıları (9 parça × sayfa). Eski hesabın haftalık limiti bu spike'ta doldu |
  | Disk | CRF 16 ile 6,4 GB; parça + ham + son kopya diski 0'a indirdi → CRF 18, ham parça silinir, birleştirme tek adım |

- **Spike sırasında düzelen kusurlar:** limit beklemesi iki ayrı pencereyi toplayıp koşuyu düşürüyordu; tam paketli
  denetim tur başına ~37k token × 8; 4-5 dk'lık ACE-Step parçasında sistem belleği bitti (koşu öldürüldü); Commons küçük
  resmi standart dışı genişlikte (320) HTTP 400 → seçici boş hücreye bakıp her şeyi reddetti; sabit 20 GB disk eşiği
  parçaları tek işçiye düşürdü.
- **Açık (yayından önce):** (1) açıklama 4.900 karakterde kesiliyor, 150+ görsel kredisi sığmıyor → kredi sayfası
  (GitHub Pages) + açıklamada bağlantı; (2) eleştirmen örneklemeli (Claude payı); (3) eleştirmenin P0 anlamsız görsel
  sahnelerine notuyla ikinci arama turu; (4) plan_kur yedek ataması tavanı görsün; (5) Scryne videoyu izleyip anlatıcıyı
  onaylar; (6) Odd Chapters kanalı + yetki (Scryne).

### Faz 21: Tarih kanalı (2026-12-06, K-51, K-52)
- **Neden:** Scryne (12-06): "başka bir kanal açsam oraya tarih videoları… ben herşeyi sana bırakıyorum… hedefimiz para
  kazanmak… OpenCode Go'yu kullanmayalım artık, direkt Claude'dan yap." Gerekçe ve sayılar: `docs/arastirma/17-gelir-yolu.md`.
  Bu hatta işlenen tek tarih konusu (Archaic Smile) trend ortalaması kadar izlendi (Short 480/291/806); Inkwell'i (aynı
  konu havuzu) biçim batırdı. Tarih eskimez (arama trafiği birikir) ve uzun videoda RPM'i yüksek nişlerden.
- **Mimari:** ayrı kod yok; `OTOMAT_TREND_KANAL=tarih` ile trend motoru: konu `tarih.sec` (havuzdan 24 aday, Claude
  editör: kanca detayı, hikâye, görsel, reklam uygunluğu), haber yok, yazar istemi kanala uyarlanır (`senaryo.kanala`),
  vurgu rengi kırmızı (`kanallar/tarih/DESIGN.md`), video eskimez (birikmiş işler sırayla sonraki boş günlere).
- **UFO kanalı açılmadı:** gerçek görsel yok, olgu kapısı iddia ağırlıklı anlatıyı geçirmez. Belgeli vakalar (Gary
  McKinnon gibi) tarih havuzunda.
- **Metin modeli (K-51):** yalnız Claude; limit dolunca 5,5 sa'e kadar beklenir, Go'ya düşülmez.

### Faz 20: Küresel trend açıklayıcı kanalı (2026-11-20, K-38…K-41)
- **Neden:** Scryne (11-20): "global olarak dünyada trend olan şeylerle alakalı videolar… bir çok insan gündemde olan
  şeyi videoyu karşısına çıkınca merak edip tıklayacak… yeni bir kanalda… uzun video, sonrasında shorts… video
  üretirken daha iyi olmalısın." Kanal analizi (11-20): One Ticket Back filmleri gösterim almıyor (ömür boyu 2-11
  görüntüleme), Arena Lore'da arama trafiği %18 ve en iyiler isimli/aranan olaylar. Araştırma ve kararlar:
  `docs/arastirma/14-trend-kanali.md`.
- **Mimari (`otomat/trend/`):** `radar` (GT RSS 10 geo + Wikipedia artış) → `secici` (Jev jev-1.14.0 sert eleme +
  kimi-k3 editör: hikâye, tez, görsel aramaları) → `kaynak` (Wikipedia sabit revizyon + Google News + Commons serbest
  lisanslı görsel) → `senaryo` (kimi-k3 yazar, kod kapıları: yapı/çeşitlilik/sayı; glm-5.3 olgu denetimi; onarım ≤ 4
  tur) → `zamanla` (film hattının Chatterbox + Whisper kapısı, kelime zamanı hizalama) → `kurgu` (HyperFrames 0.9.19,
  9 sahne türü, geçiş/SFX planı) → `elestirmen` (gemini-4-argon inceleme sayfaları, kural tabanlı onarım) → render →
  -14 LUFS → `kapak` → `kesit` (dikey yeniden kurulum, kanca 0. karede, kelime vurgulu altyazı).
  Radar ve kaynak modülleri ustaya devredildi (glm-5.3; ikisi de ilk turda kabul, biri küçük düzeltmeyle).
- **Metin modeli:** OpenCode Go doğrudan uç (`otomat/trend/llm.py`); Cloudflare bütçesine ve Claude limitine dokunmaz.
- **Ölçüm ve devam kuralı (önceden yazıldı):** ilk public videodan 30 gün sonra (~10-15 uzun video):
  - Uzun videoların medyan 7 günlük görüntülemesi ≥ 500 ve ortalama izlenme ≥ %30: sürer, sıklık günde bire çıkar.
  - 100-500: konu seçimi (radar ağırlıkları / editör) ve kapak tek değişkenle denenir.
  - < 100 ve kesitler de < 1.000: kanal durur (K-35'in kuralı).
  Kaynak: vidIQ yeni kanal medyanı ilk uzun video için 30 günde 180 görüntüleme [İ].
- **İlerleme (2026-11-20):**
  - Hat uçtan uca çalışıyor; iki gerçek trend konusunda video + 3 kesit üretildi:
    GTA VI çıkışı (5:24, elle senaryo onayı: kelime alt sınırı 750 → 650) ve **tamamen otomatik** Anthropic halka arzı
    (5:34; radar → editör → senaryo olgu denetiminden 0 sorunla geçti). İkisi de -14,1 LUFS, 1080p30; kesitler 25-51 sn.
  - Çıkan ve kalıcı düzeltilen kusurlar: kimi-k3 tek parça senaryoda token sınırı (iskelet + bölüm yazımı, düşünme
    kapalı); glm denetçide akıl yürütme döngüsü (gemini-4-argon); sahnenin ana öğesi geç gelince boş zemin (ana öğe
    ≤ 0,12 sn, rakam söylenince sayaç); kare 0 boş (açılış sahnesi fotoğraf); parlak zeminde başlık (koyu kutu);
    çift kapanış, görsel tekrarı, tek olaylı zaman çizgisi, anlamsız "1" sayısı (kodla `yapi_onar`); anlamsız görsel
    (eleştirmen fotoğrafı kaldırır); Shorts altyazısında sarı-sarı (etkin kelime koyu kutuda).
  - Video başına metin maliyeti ~0,6-1,2 pay (OpenCode Go); üretim süresi ~45-60 dk (senaryo ~10, ses ~8, harita ~3,
    eleştirmen ~8, render ~6, kesitler ~6).
  - Kalan: kanal (T1) ve yetki (T2) Scryne'da; ardından `araclar/trend/gunluk.cmd` Görev Zamanlayıcı'ya ve
    `.claude/nobet.json`'a eklenir.
- **v2 (2026-11-20 akşam, K-42…K-44):** Scryne iki videoyu izledi, "bu halle atamayız": anlatıcı düz ve belli ki
  AI, müzik tek parça döngü, fotoğraflar arasında düz renk kartlar. Değişenler: anlatıcı Qwen3-TTS CustomVoice
  "Ryan" + sahne başına ton (perde yayılımı 3,5 → 5,6 yarım ton); müzik ACE-Step 1.5 ile bölüm başına üretilen
  parça + çapraz geçiş + konuşmaya göre kısılma; her sahnenin altında derinlik haritalı 2.5D parallax (düz renk
  zemin yok), film greni, vinyet; yazar "hikâye anlatıcısı" kuralları. Ayrıntı ve ölçümler: araştırma 14, bölüm 8.
  İlk iki video eski hatla üretildiği için yayına çıkmaz; v2 ile yeni video üretilir.
- **v3 (2026-11-26, K-45…K-48):** Scryne: "sesi ve anlatımı gerçek insan gibi olmalı, videolar en iyi halinde değil".
  Anlatıcı Ming-3.0-tts "UK_George" (AA kör tercih 1181 ELO; Qwen3 TTS 931), sahne arası duraklama metne göre, sayılar
  ve birimler seslendirme öncesi yazıya; yazar "arkadaşına anlatan gerçek kişi" diliyle, YouTube kalıpları kod
  kapısında, tekrar eden olgu denetimde; senaryo görsel ağırlıklı (en az yarı fotoğraf, başlıklı ≤ 1/3, kart ≤ 1/4);
  dikey fotoğraf baskı düzeninde, tek renk derecelendirmesi, yakın kopya + ilgisiz görsel süzgeci, SVG diyagramlar;
  kesitli kapak ve kişinin arkasında bölüm numarası. Ayrıntı ve ölçümler: araştırma 14, bölüm 9.
- **Yayın (2026-11-27, K-49):** kanal açıldı (@WhyItsEverywhereNow, Marka Hesabı), kimlik API ile uygulandı, ilk video
  (Miss Universe) + 3 Shorts yüklendi, 11-27 21:50 UTC'ye zamanlı. Plan: haftada 3 uzun video (Pzt/Çar/Cmt), video
  başına 3 Short, ilk 5 video elle son kontrol, 6. videoda ilk okuma, 30. günde Faz 20 eşiği. Kanıt: araştırma 15.
- **v4 (2026-11-27):** Scryne: "videoları sil, sistemi en üst seviyeye çıkar, sonra baştan at". 5 private video
  silindi, günlük görev kapatıldı. Süre görsel havuzuna göre, stok klip görüntüyle seçilir, zayıf havuzlu konu yedeğe
  bırakılır, benzer görsel grubu sınırı, yazım ritmi kapısı, büyük kapak metni, Shorts kanca düzeni, anlatımı gören
  eleştirmen. A/B (MU): 9:14 → 5:28, eleştirmen 174 → 93. Ayrıntı: araştırma 14, bölüm 10.
- **Yayında (2026-11-28…11-30):** günlük görev Pzt/Çar/Cmt 09:00 (yayın 21:50 UTC). Wu-Tang (11-28) ve Márquez (11-30)
  yayında/zamanlı, Archaic smile 12-02'ye zamanlı; her birine 3 Short. Senaryo Claude'da (A/B 4/4, OpenCode Go aylık
  limiti doldu). Ses ücretsiz kalır (Scryne: ses için ödeme yok), anlatıcı Ming. Format 2027-01-23'e kadar sabit, niş
  daraltılmaz; karar o gün veriyle. 11-30 düzeltmeleri: uzun videolarda embeddable/publicStatsViewable, anlatımda adı
  geçen eserin Wikipedia ana görseli havuza, render işçi sayısı boş belleğe göre. Gün gün kayıt: `DURUM.md`.
- **Bitti Kriteri:** tablodaki gibi.

### Faz 18: Film ölçümü ve biçim kararı (2026-10-23)
- **Karar (2026-11-25, kayıt gecikmeli; karar günü 11-16'ydı):** H47 film raporuna göre ilk üç film 7 günde 5 / 0 / 4
  görüntüleme, ortalama izlenme %11 / %0 / %0; 30. sn'de kalan hiç hesaplanamadı. Ölçütler biçimi kıyaslamak için yazılmıştı,
  ama filmler gösterim almıyor: sorun biçim değil dağıtım (11-20 kanal analizi aynı sonuç). Yeni film üretilmez; planlı stok
  12-18'e kadar yayına çıkar; kanalın kaderi Faz 8 öldürme ölçümünde (12-19). Kesitlerden ikisi (Titanic) 1.289 ve 432
  görüntüleme aldı: aranan/isimli olay dersi trend koluna (Faz 20) taşındı.
- **Neden:** Sekiz film ve 24 kesit tek bir izleyici verisi olmadan üretildi. Üçüncü ay ancak ilk filmlerin sayılarıyla
  seçilir; o güne kadar yeni film üretilmez (Faz 17 "Yayın öncesi").
- **Takvim:** pencere yayın + 7 gün, üstüne 2 gün Analytics gecikmesi. Klondike (10-24) 11-02, Violet Jessop (10-31)
  11-09, Lowell (11-07) **11-16'da**: karar günü. Ellis (11-14) erken okuma olarak girer. Üçüncü ayın ilk boş
  cumartesisi 12-19; üretim (~4 film, 2-3 gün) 11-17…12-12 arasına sığar.
- **Ölçütler (önceden yazıldı; kaynaklar ve gerekçe aşağıda):**

  | Ölçüt | Tutuyor | Sınırda | Tutmuyor |
  | --- | --- | --- | --- |
  | Ortalama izlenme % (8-11 dk) | ≥ %38 | %28-38 | < %28 |
  | 30. sn'de kalan | ≥ %60 | %50-60 | < %50 |
  | Gösterim tıklama oranı (gösterim ağırlıklı ortalama, ≥ 1.000 gösterim) | ≥ %5 | %3-5 | < %3 |

  Kural: üç ölçütün ikisi "tutuyor" ve hiçbiri "tutmuyor" değilse biçim sürer (üçüncü ay aynı biçimde, en iyi giden
  çerçeveye ağırlık). İkisi "tutmuyor"sa düşük olana göre değişir: tıklama düşükse kapak/başlık (planlı filmlere
  `thumbnails.set` + başlık API'den, yeniden render yok), 30. sn düşükse giriş (ilk 30 sn'nin yapısı), ortalama %
  düşükse süre ve ortası. Arada kalan her durum sınırda: biçim sürer, en zayıf ölçüt tek değişkenle denenir.
  Gösterim 1.000'i geçmediyse tıklama oranı karara girmez, sorun dağıtımdır (kesitler ve ilk 48 saat). Biçim kıyası:
  Klondike ve Lowell "What if you", Violet Jessop kişi.
- **Kaynaklar (2026-10-23 araştırması):** 30. sn: YouTube Yardım, %50'nin üstü "tipik girişten iyi" (support
  12942217); %60 hedefi vidIQ [İ]. Tıklama: YouTube Yardım, "kanalların ve videoların yarısı %2-10", yeni videoda daha
  geniş oynar (support 7628154). Ortalama %: AIR Media-Tech (302 kanal, 21.755 video, 5-15 dk) medyan %30, üst çeyrek
  %41; vidIQ 6-9 dk için ~%30 [İ, ikisi de satıcı verisi, yerleşik kanallar]. Tarih nişine özel ve yeni yüzsüz kanal
  için kaynaklı benchmark bulunamadı; Shorts → uzun video yönlendirmesinin ölçülmüş payı da yok, kendi raporumuzdaki
  trafik kaynağı tablosu ("Shorts'taki bağlantı") bunu ölçer.
- **Okuma:** sayılar haftalık film raporundan (`raporlar/film/`). Gösterim ve tıklama oranı API'de yok (10-23'te
  `videoThumbnailImpressions*`, `impressions*` denendi, 400): karar günü Studio'dan tarayıcıyla okunur, olmazsa Scryne
  Studio'nun "Erişim" sekmesinin ekran görüntüsünü atar (tek seferlik, ~1 dk).
- **Bitti Kriteri:** tablodaki gibi.

### Faz 7: Gerçek kullanım
- **İşler:** bir aylık film döngüsü (4 film + 12 kesit) yayın ve rapor tarafında kod müdahalesiz; Scryne'ın dokunuş
  süresinin kaydı. Üretim (senaryo, görsel, klip, kurgu) planlı bir oturum işidir, sayaca girmez; yayın, takvim ve
  rapor girer.
- **Sayaç:** Faz 18 kararından sonraki ilk planlı filmle başlar. (Eskiden Shorts'un günlük koşusuna bağlıydı; Shorts
  K-35 ile durdu.) Dört hafta boyunca yayını ya da raporu düzelten commit sayacı sıfırlar; ölçüm sayılmaz.
  Geçmiş: 10-14 sabahı "Faz 14 kapanınca başlar" yazılmıştı; aynı gün veri, izlenmeyen biçimi 14 gün dondurmanın
  kayıp olduğunu gösterdi (K-25).
- **Bitti Kriteri:** "bitti = kullanıldı" cümlesi.
- **Notlar:**
  - **Kanal kimliği (2026-10-04):** `docs/marka/` — profil resmi, banner, filigran, favicon, logo varyantları (logo-design
    skill'i; şeritli dünya + taşan turuncu bant). Studio'ya yükleme Scryne'da; nereye ne gittiği `docs/marka/README.md`.
  - **Kanal ayarları ✅ (2026-10-06, Scryne):** profil resmi, banner, filigran; açıklama EN + ES/PT/DE/FR; anahtar
    kelimeler; düzen (Kısa videolar bölümü); yükleme varsayılanları (gizli, Bilim ve Teknoloji, EN); topluluk filtresi.
    API'den doğrulandı: açıklama, 5 dil, anahtar kelimeler, banner, profil resmi. Ülke bilerek boş. Açık: oynatma
    listeleri (Earthquakes / World Rankings / Europe by Country) ertelendi; kanalda yanlış adlı tek liste duruyor.
    Kanal düzeyindeki ayarların Shorts önerisine etkisi zayıf; asıl risk YouTube'un "inauthentic content" politikası
    (şablonla seri üretim) → Faz 8 değerlendirmesinde videoların birbirinden ne kadar farklı olduğuna bakılır.
  - **AgentTube karşılaştırması (2026-10-04, darkzOGx/youtube-automation-agent):** kod alınmadı (README'de memecoin
    adresi, Gemini'ye video ürettiriyor). İki fikri zaten bizde: "doğrulanmamış iddia yayını durdurur" = anlamsal hakem +
    politika kapısı (Faz 4); "yeniden seslendirmede sahne süresi sesten gelir" = cümle başına Kokoro, süre sesten (Faz 4).
    Medya hakkı kapısının karşılığı açık veri + açıklamadaki `Data:`/`Source:` atfı (`uretim.py`).

### Faz 8: Öldürme kriteri (One Ticket Back, 2026-12-19)
- **Karar (2026-12-22): kapat.** En çok izlenen film 25 görüntüleme, kanal 4 abone; eşik (1.000 / 50) geçilmedi. Videolar kalır.
- **Neden:** K-14'ün Shorts eşiği (56 günde 1,2M görüntüleme / 200 abone) iki Shorts kanalını kapattı; filmin de
  önceden yazılmış bir eşiği olmalı. Shorts kanalları kapandı, eşik yalnız film kanalı için.
- **Pencere:** ilk public film (Klondike, 10-24) + 56 gün = **12-19**. O güne kadar 8 film ve ~21 kesit public.
- **Eşik (kendi tahminimiz; niş için kaynaklı yeni kanal eğrisi bulunamadı, Faz 18 "Kaynaklar"):**
  - **Sürdür:** herhangi bir film ≥ 10.000 görüntüleme (kanalın bir konuyla patlayabildiğinin kanıtı), ya da toplam
    ≥ 300 saat izlenme ve ≥ 100 abone.
  - **Kapat:** hiçbir film 1.000 görüntülemeyi geçmedi ve abone < 50.
  - **Biçim değiştir:** arada kalan her durum; Faz 18'in en zayıf ölçütü yeni biçimin ilk değişkeni olur.
- YPP notu: yeni başvurularda izlenme şartı 2027-02-01'den 4.000'den 8.000 saate çıkıyor (docs/arastirma/11
  "Politika"); 12-19'a kadar 4.000 saate yetişmek gerçekçi değil, plan 8.000 saat üzerinden yapılır.
- **Bitti Kriteri:** tablodaki gibi.

### Faz 9: Kesitlerin çapraz yayını (koşullu)
- Faz 8 "sürdür" derse: film kesitleri Facebook/Instagram Reels'e, açıklamada filmin bağlantısıyla. Shorts motorunun
  Buffer yolu (`otomat/yayin/buffer.py`) bugün yalnız YouTube'a gönderiyor; Reels kanalı o tarihte Buffer'ın
  güncel desteğiyle denenir. Ölçüm haftalık film raporuna girer.
