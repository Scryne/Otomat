# DURUM — Otomat

> Envanter, sertifika değil. Faz durumu `docs/Roadmap.md`'de; ScryneOS'taki proje notu ilişkisel kayıt.

**Ölçüm tarihi:** 2026-11-26

**Yayına hazır karnesi (2026-11-26):** Kod ✅ · Ürün ✅ (günlük üretim Actions'ta yeşil; trend v3 hattı 11-26'da Riemann
videosunu uçtan uca üretti) · Ön yüz ⚪ (arayüz yok; `site/` yalnız gizlilik/şartlar) · Belge ✅ · Kapı ✅ · Dış adımlar aşağıda.

## Ölçüm

- pytest 461 (+1 atlanan), ruff temiz, CI yeşil.
- Trend v3 hattı 11-26 akşamı yeni bir konuda (Miss Universe) gözetimsiz uçtan uca koştu: 9:14 video, kesitli kapak,
  3 Shorts, kara kare yok, -14 LUFS. Hazır iki video `calisma/trend/2026-11-26-1400-*` (Riemann) ve `-1959-*` (Miss Universe).
- Trend v3 (11-26): anlatıcı Ming-3.0-tts UK_George (AA kör tercih 1181 ELO; eski Qwen3 931), konuşma dili yazım
  kuralları, görsel ağırlıklı senaryo, baskı düzeni, görsel süzgeci, kesitli kapak, yakın plan kesmesi. Ayrıntı:
  `docs/arastirma/14-trend-kanali.md` bölüm 9.
- 11-26: Scryne'ın onayıyla ~/ComfyUI (56 GB) silindi, disk 58 GB boş. Film hattı (`otomat/film/comfy.py`:
  FLUX.2 klein + Wan 2.2) ve Matbaa'nın çizim/giyim adımları ComfyUI yeniden kurulmadan çalışmaz.
- Faz 18 kararı kaydedildi (Roadmap): filmler gösterim almıyor, yeni film yok; One Ticket Back'in kaderi Faz 8'de (12-19).

## Dış adımlar (Scryne)

1. Yeni anlatıcıyı dinleyip onaylamak (`calisma/trend/ses_ornekleri/7-…` eski, `8-…` yeni). Yetmezse tek ücretli
   seçenek ElevenLabs (Starter $6/ay).
2. Trend kanalı açıldı ve yetkilendirildi (11-27). Miss Universe ve Riemann yüklü, private: kapak için kanalın telefon
   doğrulaması (T3) bekleniyor; sonra `yukle son` ilk boş yayın günlerine zamanlar. Görev `Otomat-Trend-gunluk`
   Pzt/Çar/Cmt 09:00 (K-49).
3. 12-19 Faz 8 öldürme ölçümünün sonucuna göre One Ticket Back için karar.

## v2 fikirleri

- Stok klipte tanımadık tek kişi orta planda (izleyici hikâyedeki kişi sanabilir): etiket/istem yetmiyor, görüntüye bakan seçim.
- Soyut konularda aynı diyagram 4-5 kez: konuya göre üretilen hareketli grafik sahnesi.
- HyperFrames 0.9.19 → güncel: `check` (yüz üstü metin, güvenli alan) ve `measure` kalite kapısı olarak.

## 2026-11-27 akşam: v4 ("en iyi haline getir", yayın durduruldu)

- Kanaldaki 5 private video (Miss Universe + 3 Short, Riemann) Scryne'ın isteğiyle silindi; `Otomat-Trend-gunluk`
  görevi **kapalı** (hat en iyi hale gelince yeniden açılır: `schtasks /Change /TN \Otomat-Trend-gunluk /ENABLE`).
- v4 (commit 11b6158…b68a566, pytest 487): süre görsel havuzuna göre, stok klip görüntüyle seçilir (kişili satırda görünür
  kişi yok, 1080p), zayıf havuzlu konu yedeğe bırakılır, benzer görsel grubu 4 üye + toplam 4 kullanım, yazım ritmi
  kapısı (bağlaç zinciri, "isn't X, it's Y", slogan), kapak metni alana sığan en büyük boy, Shorts ilk sahnesi kanca
  panelinin altından başlar, eleştirmen sahne anlatımını görür, `yukle son` bayat/`yuklenmez` işi almaz.
- A/B (aynı Miss Universe havuzu, `calisma/trend/2026-11-27-ab-miss-universe`, yüklenmez): 9:14 → 5:28, eleştirmen
  174 → 93 bulgu, ilgisiz görsel 40 → 15; tekrar yoğunluğu hâlâ yüksek (grup düzeltmesi ve anlatımlı eleştirmen bu
  koşudan sonra geldi).
- **Sıradaki:** bugünün konusuyla (11-27 deneme seçimi: Wu-Tang Clan NFL Şükran Günü şovu) tam v4 hattında video üret,
  kareleri ve eleştirmen sayılarını A/B ile kıyasla; iyiyse yükle (ilk boş Pzt/Çar/Cmt 21:50 UTC) ve görevi aç.
  Scryne'da: Ming anlatıcısını dinleyip onaylamak.

## 2026-11-28 gece: v5 (dış dersler + Wu-Tang) ve yayın başladı

- Scryne'ın verdiği üç videodan (Onur Naci Öztürk) çıkan dersler uygulandı (araştırma 14 bölüm 11): kanca seçimi
  (`senaryo.kanca_sec`), sık kesme (`kurgu.vurus_anlari`), İngilizce altyazı + 8 dilde başlık/açıklama (`trend/yerel.py`,
  yükleme ekler), kapak varyantları (`kapak/v2`, `v3`), kapanışta somut yorum sorusu.
- Wu-Tang ölçümünden çıkan düzeltmeler: süzgeç adı geçenleri görür, görselsiz sahne ad eşleşmesiyle/kişi kuralıyla
  dolar, alt yazı yalnız kendi fotoğrafında, eleştirmen P0 anlamsız görseli onarılır, alıntı kartı yalnız insan sözü,
  sarı perde şerit, foto yedeği karartılmaz, kapak kesiti dikine konu ister, ses sayı kapısı tırnak hatası,
  yasak kalıp "other way round"/"whole story". pytest 502.
- **Yüklendi:** Wu-Tang Clan (`calisma/trend/2026-11-28-wutang-v5`, 6:52) `j3_MFi2OZwQ`, 2026-11-28 21:50 UTC;
  Short'lar `7Ka14VRbr5g` (11-29 00:50), `unETXMD8LIA` (11-29 21:50), `w9yjQuV64Hg` (11-30 21:50). Kapak, 8 dil,
  İngilizce altyazı tamam. Eski render'lar (`_v5_ilk`, `_v5_iki`, `2026-11-27-2031-…`) `yuklenmez`.
- `Otomat-Trend-gunluk` **yeniden açık** (her gün 09:00; yükleme Pzt/Çar/Cmt slotlarına).
- Kalan bilinen kusurlar: Short'ta fotoğraf kartı küçük, alt yarı bulanık dolgu; Ford Field ve aynı konser kareleri
  videoda 3-4 kez; kapak varyantları aynı metni taşıyor (alternatif metin yeni senaryolarda gelir).
- Ölçüm: ~30 video / 8 hafta dolmadan format değişmez (2027-01-23). Short hedefi "izlemeye devam" ≥ %70.

## 2026-11-30 gece: Claude senaryo, ses ritmi, ElevenLabs yolu (araştırma 16)

- Kanal 11-29 öğlen: uzun video 7 izlenme / 1 yorum, Short 1 0 izlenme, 0 abone.
- **Senaryo Claude'da** (`483bed7`): A/B'de dört kör yargının dördü Claude senaryosunu seçti; toplu/görsel işler Go'da;
  Claude abonelik limiti dolarsa oturum Go'ya düşer (gece 5 saatlik limit doldu, koşu düşmüştü).
- **OpenCode Go aylık limiti doldu (11-30 05:37, ~12-19'a kadar):** hattın tamamı Claude'da (`config/trend_llm.json`).
  Günlük koşu Scryne'ın Claude limitini kullanır; ikisi aynı anda yoğunsa koşu düşebilir.
- **Ses:** Ming cümle cümle + metne bağlı cümle arası durak (`00507ee`; durak sapması 0,13 → 0,23 sn, insan 0,33-0,56).
  Okunuş: "1.29 m", "$5m/£3m/€40m", "0.259" düzeldi. Yerelde Ming'den iyi ticari açık model yok; **ElevenLabs v4 motoru
  hazır** (`otomat/film/eleven.py`), anahtar ve ses kimliği bekliyor.
- **Shorts:** yatay fotoğraf dikeyde kenarsız tam genişlik 5:4 (`64f95c4`); küçük kart + bulanık alt yarı kusuru kapandı.
- **Yüklendi:** Márquez (`calisma/trend/2026-11-30-ab-claude`, Claude senaryosu + yeni ses ritmi, 7:32, -14,0 LUFS; kareler
  ve Short'lar elle incelendi) `66X0FHMmsrA` 2026-11-30 21:50 UTC; Short'lar `bbjonuDASs4` (12-01 00:50), `FYi3IYeT6-c`
  (12-01 21:50), `kbiR3qHQV6s` (12-02 21:50). 8 dil + altyazı + kapak tamam. 09:00 koşusu Çarşamba slotunu alır.
- `yukle son` adayları artık video üretim zamanına göre sıralı (`c8c404d`).

### 11-30 öğleden sonra

- 09:00 koşusu tamamen Claude'la sorunsuz: Archaic smile (7:03), Çarşamba 21:50 UTC'ye zamanlı, 3 Short.
- **Scryne: ses için ödeme yok.** ElevenLabs yolu kapandı (kod durur, varsayılan Ming). Niş ve geri kalan kararlar bende:
  niş daraltılmaz, format 2027-01-23 ölçümüne kadar sabit (3 video bir sinyal vermez; kanal adı trend açıklayıcı).
- Uzun videolar zamanlama sonrası `embeddable=false`, `publicStatsViewable=false` kalıyordu (status update'i verilmeyen
  alanı varsayılana çeker); düzeltildi, mevcut üç video API'de doğrulandı.
- Görsel havuzu: anlatımda adı geçen eser/kişi/yerin Wikipedia ana görseli havuzda yoksa eklenir (Archaic smile'da
  "Sarcophagus of the Spouses" anlatılırken bronz kouros ve sfenks gösteriliyordu).
- Archaic smile yeniden render'ı (lahit görseli G29 sahne 13-14'e, ilgili P0'lar `elestiri.json`'dan düştü) ilk denemede
  bellek bitince öldürüldü (4 işçi + Undercurrent, TradeBot, Yankı, Matbaa). Render artık işçi sayısını boş belleğe göre
  düşürür (`kurgu.bellege_gore_isci`: (boş − 2,5) / 1,5). İkinci deneme 5,5 GB boşla 2 işçiyle bitti: 7:03, -14,0 LUFS,
  1:37-1:55 lahit kareyle doğrulandı. Eski private `xTute1W5cYs` silindi, yeni **`cFOuUAM09IY`** 12-02 21:50 UTC'ye
  zamanlı (kapak, 9 dil, en altyazı, embeddable doğrulandı); üç Short'un açıklaması yeni linke çevrildi.
- Disk %99'du (9 GB): uv önbelleği, eski Temp, harita kare dökümleri (artık render sonrası silinir), eski Qwen modeli
  temizlendi → 31 GB. Akşam Scryne Yankı ve Matbaa'yı sildirdi (önce GitHub güncellendi, sırlar/db
  `Documents\Arsiv\2026-11-30-proje-kapanis`'te) → 54 GB boş. Kalan büyükler: Docker WSL 60 GB, Undercurrent 15 GB.
- Short'lar 0 izlenme (Wu-Tang'in iki Short'u ~1,5 gündür public): format doğru (1080×1920, /shorts/ açılıyor,
  kısıt yok); API'de dağıtım verisi yok. Márquez Short'ları (12-01) yayına girince yeniden bakılır; hâlâ 0 ise Studio'da
  "Restrictions" ve "Shown in feed".

### 12-01

- İlk dağıtım alan Short: Márquez "29 Kilos" (`bbjonuDASs4`) akşam 949 izlenme, 18 beğeni; ilk abone. Uzun Márquez
  videosu 1 izlenme: Short izleyicisi uzun videoya geçmiyor. Wu-Tang Short'ları hâlâ 0 (gündemdeki isimli konu farkı).
- Short'a "İlgili video" bağlantısı gelişmiş özellik ister; Scryne 22:11'de kimlik doğrulamasını gönderdi (~24 sa
  inceleme). Onay aynı akşam geldi; Scryne Márquez "29 Kilos" Short'una uzun Márquez videosunu bağladı. Etki uzun
  Márquez videosunun izlenmesinden okunur (12-01 akşam: 1). Bağlantı API'de yok, her yeni Short için Studio'da elle.

### 12-02

- 09:00 koşusu (John Wayne havalimanı adı) ses aşamasında düştü: sayı kapısı 3 parçayı reddetti. İkisi yanlış alarm
  ("$1.25 million" sent kuralına düşüyordu; "3-A" / Whisper "3A"), biri gerçek (Ming "179"u 3 tohumda "79" okudu).
  Düzeltme: iki alarm giderildi, üç haneli sayı TTS'e sözle gider, düşen ses aşaması `ses/denetim.json` yazar.
- Elle son kontrolde iki Short kusuru: sayı tek ondalığa yuvarlanıyordu ("$1.3M", anlatım 1.25), sayıyla açılan
  Short'ta etiket altyazıyla üst üste biniyordu. İkisi düzeldi, kesit 3 yeniden render edildi.
- Yüklendi: `5ozW60g9aVA` (7:44, -14,0 LUFS) 12-05 21:50 UTC; Short'lar `tMMeVxIEDPA` 12-06 00:50, `1IWYnJaaOok`
  12-06 21:50, `GnZ8d8X4fDo` 12-07 21:50. Kapak, 9 dil, en altyazı, embeddable API'de doğrulandı.

### 12-03 (12:50 UTC ölçüm)

- Short'lar izleniyor, uzun videolar izlenmiyor. Short: Márquez `bbjonuDASs4` 1.235, `FYi3IYeT6-c` 781,
  `kbiR3qHQV6s` 102; Archaic `-09F1iwJlyc` yayından ~9 saat sonra 224; Wu-Tang Short'ları 0-5. Uzun video: Wu-Tang 22,
  Márquez 3, Archaic 0 (15 saatte). Abone 1.
- Analytics (11-20…, ~3 gün gecikmeli): kanal trafiğinin %89'u Shorts akışı; `bbjonuDASs4` ortalama izlenme oranı %247
  (döngü), abone kazandırmadı. Uzun videolara gelen trafik arama (Wu-Tang 16/20).
- Short'tan uzun videoya geçiş yok denecek kadar az. "İlgili video" bağlantısı (Studio, elle) bu köprünün tek aracı;
  etkisi Archaic ve John Wayne'de ölçülecek. Format kararı ~10 video ya da 2027-01-23.

### 12-05

- 09:00 koşusu (Dune: Part Three galası, Momoa-Bonet ailesi) düşmeden üretti ve yükledi. Elle kontrolde: Lisa Bonet
  bölümünde Villeneuve'ün fotoğrafı ("Denis" "Denise" içinde eşleşti), Bonet'nin sözü Momoa fotoğrafıyla imzalı,
  anlatıcı "the headlines we're working from don't spell out the words" diyor ve tavsiyeyi anlatma sözü tutulmuyordu.
  Düzeltilirken iki hata daha çıktı (reddedilen görselin yerine konu kişisi; "Chalamet and Ronan"ın "and"i). Beşi de
  hatta düzeldi (`d00892c`), iki cümle yeniden yazıldı, video yeniden render edildi.
- Eski `ZeC-m_j_Tt4` ve Short `6KDdKv2jazE` silindi (private, 0 izlenme). Yeni: `5jh0-v4A-bw` 12-07 21:50 UTC;
  Short'lar `bc1I8P6KzGM` 12-08 00:50, `IaP3A3itbKM` 12-09 21:50 (açıklama linkleri yeni videoda). Bonet Short'u
  yüklenmedi: Bonet'nin ücretsiz fotoğrafı yok, Short baştan sona çöl manzarasıydı.
- Ders: konunun ikinci kişisinin fotoğrafı yoksa o bölüm ~100 sn manzara kalıyor. Konu seçicide "ilgili kişinin
  görseli var mı" ölçütü düşünülecek (bir örnek; tekrar ederse).

### 12-06: gelir yolu (araştırma 17, K-50)

- Scryne: "herşeyi sana bırakıyorum, hedefimiz para kazanmak." Ölçüm: 3.884 izlenme, 1 abone, trafiğin %93'ü Shorts;
  Short görüntülemesi izlenme oranıyla gidiyor (%115 → 1.257, %52 → 400-1.000, %39-47 → 130-170); uzun videolar
  %3-12 izleniyor.
- Tarih/UFO nişine geçilmedi: Inkwell (tuhaf tarih, Ekim) Short başına ~100, trend ~500.
- `yukle.siradaki_slot` artık haftanın gününe bakmıyor: video üretildiği gün 21:50 UTC'de (dolu ise ertesi gün).
  Dune bu kurala göre 12-06 21:50'ye çekildi (Short'lar 12-07 00:50, 12-08 21:50; API'de doğrulandı).
- Kesit seçicisi: ilk sahne adı geçen kişiye dair somut şaşırtıcı olgu, son sahne onun sonucu. pytest 540.
- Ölçüt: ~10 videoda (≈12-30) Short medyanı ≥ 1.000 ve izlenme oranı ≥ %60 → günlük koşu; değilse görsel format işi.

### 12-06 akşam: K-51 (yalnız Claude) ve K-52 (tarih kanalı, Faz 21)

- OpenCode Go kaldırıldı (`trend/llm.py` yalnız Claude; limit dolunca ≤ 5,5 sa bekler). `config/trend_llm.json` silindi.
- Trend motoru kanal profiliyle iki kanala açıldı (`trend/profil.py`, `OTOMAT_TREND_KANAL`). Tarih kanalı "Odd Chapters":
  havuz 343 konu (`kanallar/tarih/havuz.json`), editör `trend/tarih.py`, kimlik `kanallar/tarih/` + `docs/marka/tarih/`,
  koşu `araclar/tarih/gunluk.cmd`. Vurgu rengi kanala göre (tarih #E5533D). pytest 546.
- Kanal henüz yok: Scryne açacak (ayrı Google hesabı, telefon doğrulaması, ayrı gün yetki). Token gelene kadar koşu
  videoyu üretir, yükleme atlanır.

### Scryne'da

1. ~~ElevenLabs~~ (11-30 öğleden sonra: ödeme yok, kapandı): video başına ~7.000 karakter (Márquez 1.163 kelime); karakter başına 1 kredi varsayımıyla Creator ($22/ay,
   Professional klon, 121k kredi) ~17 video, Starter ($6, 30k) ~4 video: haftada 3 video için Creator. v4'ün karakter
   başına kredisi doğrulanmadı, ilk videoda `character-cost` başlığından ölçülür. Voice Library'den belgesel tonunda gerçek insan sesi seç (sahibi izinli paylaşıyor). Sonra:
   `sirlar/elevenlabs.json` = {"anahtar": "..."} ve `config/trend_ses.json` = {"motor": "eleven", "ses": "<voice_id>"}.
2. ~~Niş kararı~~ (11-30: Scryne bana bıraktı; 2027-01-23 ölçümüne kadar format sabit): konular dağınık (Wu-Tang, MotoGP, Miss Universe, Riemann). Tek açık vaka (Kapwing) büyümeyi niş daraltmaya
   bağlıyor; öneri spor hikâyeleri, karar Scryne'ın.

### 12-10/11: Faz 23 spike (uzun belgesel, Pompeii)

- `belgesel` profili ve hattı yazıldı (Roadmap Faz 23 "Mimari"); Pompeii belgeseli uçtan uca üretildi:
  `calisma/belgesel/2026-12-10-pompeii/video.mp4` (32:42, 1080p30, -14 LUFS), kapak `kapak/kapak.jpg`, başlık
  "Pompeii Was Stranger Than You Think". Ölçümler Roadmap Faz 23 tablosunda.
- Asıl boşluk görsel: satırın anlattığı şeyin görseli havuzda yoktu; sahne odaklı arama anlamsız görsel oranını
  aranan sahnelerde %49 → %20'ye indirdi.
- Claude: bir belgesel bir 5 saatlik pencereyi aşıyor (eleştirmen en büyük kalem); eski hesabın haftalık limiti doldu,
  Scryne hesap değiştirdi (12-11).
- Yayında değil: Odd Chapters kanalı yok, açıklamadaki kredi listesi sığmıyor, anlatıcıyı Scryne onaylayacak.
