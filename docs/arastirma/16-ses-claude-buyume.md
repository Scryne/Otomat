---
proje: Otomat
created: 2026-11-30
type: arastirma
---
# 16 — Anlatıcı sesi, Claude'a geçiş ve kanal büyümesi (11-30 gecesi)

Tetik (Scryne, 11-29/30): "otomat kurguyu vs open code go da olan herşeyi claude yapsın… videoların sesi hala kötü. ses
klonu kullanıcaz gerçek bir kişinin… amacımız videodaki sesin gerçek bir insan gibi olması… claude a geçiş sebebim de
daha kaliteli ve en iyi halde olması için. eğer open code go'da da böyleyse geçmiyelim… hedefim belli; youtube da video
paylaşarak zengin olmak." Yetki: tam (bu gece Scryne uyurken).

[B] birincil, [İ] ikincil, [Ö] kendi ölçümümüz.

## 1. Ses

### 1.1 Pazar (Artificial Analysis Speech Arena, Kasım 2026 anlık görüntüsü) [B]

- Klon yarışı (Controlled Voice; herkes aynı 8 referans sesle): Qwen-Audio-3.1-TTS-Plus 1210, HeyGen 1191,
  **Eleven v4 1157**; açık ağırlıklılarda **Ming-3.0-tts 1075** (hatta kullanılan), Fish Drama 3 1072, Breeze 2 1020,
  Higgs V3 964, Chatterbox 942.
- Sağlayıcı sesi yarışı: Eleven v4 1340; açıklarda Fish Drama 3 1280 (48 GB+, 8 GB'a sığmaz), Ming 1179.
- Sonuç: 8 GB'a sığan, ticari kullanıma açık modeller arasında Ming'den iyisi yok. Belirgin sıçrama ancak ücretli
  ElevenLabs v4'te (klon yarışında +82 ELO). Kaynaklar: artificialanalysis.ai/text-to-speech/leaderboard/controlled-voice,
  …/provider-voice/open-weights.
- Lisans tuzakları: Breeze 2, Voxtral, F5-TTS, Spark-TTS, Fish S2 Pro ticari kullanıma kapalı; VibeVoice resmî olarak
  geri çekildi; Higgs V3 "Creator Use Grant" ile monetize kanala açık ama atıf şartlı.

### 1.2 "Gerçek bir insanın sesi" [B]

- Ming, Fish ve Higgs şartları rızasız gerçek kişi klonunu yasaklıyor. Konuşma veri setleri (LJSpeech, VCTK,
  LibriTTS-R, Hi-Fi TTS) kaydın lisansını veriyor, konuşmacının klona rızasını vermiyor; Expresso ticari değil.
- Discord'daki RVC modelleri (AI Hub) değerlendirme dışı bırakıldı (11-29 konuşması): çoğu izinsiz ünlü sesi, RVC
  tonlamayı değiştirmiyor (TTS'in ritmi kalır).
- İzinli gerçek insan sesi yolları: ElevenLabs Voice Library (sahibi paylaşıyor ve kullanımdan pay alıyor), ücretli bir
  seslendirmenden klon izinli kayıt (Fiverr), Scryne'ın kendi sesi.
- ElevenLabs [B, elevenlabs.io/pricing ve docs]: ücretsiz plan ticari değil; Starter $6/ay (30k kredi, Instant klon),
  Creator $22/ay (121k kredi, Professional klon). v4 TTS uç noktasında `model_id: eleven_v4`; `previous_request_ids`
  (en çok 3) ile parçalar arası tonlama sürer; `stability` düşükse geniş duygu aralığı.

### 1.3 Ölçüm: "yapay" his nereden geliyor [Ö]

Araç: UTMOS (SpeechMOS utmos22_strong), pyin ile perde (F0, yarım ton), RMS ile ≥150 ms duraklamalar. İnsan tabanı:
LibriVox kamu malı okumalar (yalnız ölçüm için, klon için değil), 75 sn.

| Ses | UTMOS | F0 sapma (st) | Durak ort / sapma (sn) |
|---|---|---|---|
| İnsan a (Alexander the Great) | 4,26 | 3,37 | 0,88 / **0,56** |
| İnsan b (9/11 Report) | 4,30 | 4,86 | 0,44 / **0,33** |
| Eski Chatterbox ("dümdüz, AI belli") | **4,47** | 3,57 | 0,41 / 0,21 |
| Ming UK_George, hat (sahne sahne) | 4,21 | 3,59 | 0,40 / **0,13** |
| Ming, bütün metin tek iş | 4,19 | 4,00 | 0,47 / 0,15 |
| Ming, cümle cümle + `cumle_arasi` | 4,18 | 3,64 | 0,48 / **0,23** |

- UTMOS Scryne'ın kulağıyla ters düşüyor (en yüksek puan, Scryne'ın en kötü bulduğu sese): karar aracı değil.
- Perde değişkenliği insan aralığında. Ölçülebilir fark ritimde: Ming her parçanın sonundaki sessizliği sabit boya
  kırpıyor (`ming_tts.py` `trim_trailing_silence`), cümle araları aynı uzunlukta. Cümle cümle üretim + metne bağlı durak
  sapmayı 0,13 → 0,23'e çıkardı (`00507ee`). İnsan 0,33-0,56; kalan fark Ming'in cümle içi virgül araları.
- Ming'in `[Breathing]` etiketi İngilizce hazır seste etkisiz (süre ve başlangıç değişmedi).

### 1.4 Karar ve kalan adım

- Hat: Ming cümle cümle + `cumle_arasi` (varsayılan). ElevenLabs v4 motoru hazır (`otomat/film/eleven.py`); anahtar
  (`sirlar/elevenlabs.json` ya da `ELEVENLABS_API_KEY`) ve `config/trend_ses.json` = {"motor": "eleven", "ses":
  "<voice_id>"} verilince devreye girer, anahtar yoksa koşu Ming'le sürer.
- Scryne'da: ElevenLabs hesabı (Creator önerilir: Professional klon ve 121k kredi; 3 video/hafta ≈ 6-7 bin karakter/video
  → ~80-90k/ay) ve Voice Library'den ses seçimi; ya da izinli bir seslendirmenden kayıt.

## 2. Claude'a geçiş (metin modeli)

- `otomat/trend/llm.py`: `claude -p` arka ucu (`ac51c02`), `--setting-sources ""` ile CLAUDE.md/hook/MCP yüklenmez, görsel
  blokları stream-json ile gider. Seçim `config/trend_llm.json` {"arka": "claude"} ya da `OTOMAT_LLM_ARKA`.
- A/B (aynı konu, aynı kaynak ve görsel havuzu: Marc Márquez'in emekliliği, `calisma/trend/2026-11-30-ab-*`): sonuç §4.
- Maliyet [Ö]: Claude senaryosu 8 dk, 4 tur, 62 bin çıktı / 300 bin girdi token, API karşılığı $1,86 (seçim + görsel
  süzgeci ayrıca ~$0,2). **11-30 04:xx: aynı gece süren geliştirme oturumuyla birlikte Claude aboneliğinin 5 saatlik
  limiti doldu, üretim stok aşamasında "429 You've hit your 5-hour limit" ile düştü.** Hattın tamamı Claude'a geçerse
  Scryne'ın kendi Claude işiyle aynı havuzu paylaşır ve iki taraf da yarıda kalabilir. Kalan aşamalar Go ile bitirildi.

## 3. Büyüme ve para kazanma [B/İ]

- YPP [B support.google.com/youtube/answer/72851, /12843009]: bugün 1.000 abone + 4.000 saat (12 ay) ya da 10M Shorts
  (90 gün). **1 Şubat 2027'den yeni başvurana 8.000 saat ya da 20M Shorts.** Shorts saati sayılmaz. Fan funding kademesi
  [B /13429240]: 500 abone + 3 yükleme (90 gün) + 3.000 saat ya da 3M Shorts; değişmiyor.
- Politika [B /1311392, Temmuz 2025 adı "inauthentic"]: şablon hikâye, slayt gösterisi, başkasının metnini okumak,
  videolar arası az değişen seri üretim monetize olmaz. Kabul: anlatı, yorum, eğitsel değer, dönüştürme. Bizim için risk:
  Wikipedia + haber metnini yeniden anlatmak; karşılığı açık tez, karşılaştırma, "neden şimdi" açısı.
- Sentetik beyan [B /14328491]: gerçekçi sahte görüntü/olay için gerekli; TTS anlatım için açık hüküm yok.
- Büyüme verisi [İ vidIQ 2026-09, 32,9M kanal]: 360 günde 52+ video yükleyenlerin %30,8'i 1.000 aboneye ulaştı, 12-51
  yükleyenlerin %8,7'si. [İ Kapwing 2025]: tek açık vaka, 157 günde 1.000 abone; işe yarayan niş daraltma, tekrarlanan
  format, arama niyetli başlık; uzun videoda AI sesin tonlamasızlığı sorun oldu.
- Başlık [İ vidIQ 4M video, araştırma 14]: soruyla biten başlık 0,82×; kural yerinde kalır.
- Gündem hızı: haber videosunun 24 saatlik yarı ömrü ~6-7 saat [B arXiv 2507.21187]; açıklayıcı için ölçüm yok.

### Öneri (değerlendirme, kaynak değil)

1. Haftada 3 uzun + 9 Short temposu korunur: vidIQ eğrisi yükleme sayısına bağlı.
2. Niş daraltma (ör. spor hikâyeleri) Scryne'ın kararı: bugünkü konular (Wu-Tang, MotoGP, Miss Universe, Riemann) dağınık.
3. Her videoda açık tez + "neden şimdi" (senaryo zaten `tez` alanı taşıyor): YPP incelemesinde "inauthentic" riskine karşı.
4. Ses: insan gibi anlatıcı (ElevenLabs) YPP incelemesi ve izlenme süresi için en büyük tek adım.

## 4. A/B sonucu (11-30) [Ö]

Aynı taban (`2026-11-30-ab-taban`: Márquez, 77 bin karakter wiki, 20 haber, 37 görsel), senaryo aşaması iki arka uçla.

| | İlk taslak kod / olgu | Son | Süre | Bedel |
|---|---|---|---|---|
| Claude (iskelet/editör Opus, bölüm Sonnet) | 0 / 12 | 0 bulgu, 0 sahne çıkarıldı | 477 sn | $1,86 API karşılığı (abonelik) |
| Go (kimi-k3, glm-5.3, gemini) | 4 / 16 | 1 bulgu, 9 sahne çıkarıldı | 346 sn | pay 1,55 |

Kör yargı (A/B adları gizli, iki sıra, `scratchpad/ab/yargi.py`): dört yargının dördü Claude.

| Yargıç | Sıra | Claude (kanca/doğallık/anlaşılırlık/hikâye/içgörü) | Go |
|---|---|---|---|
| kimi-k3 | C-G | 9/7/8/8/7 | 8/5/6/6/7 |
| kimi-k3 | G-C | 8/7/8/8/7 | 9/6/6/8/8 |
| Opus | C-G | 7/6/7/6/5 | 7/5/4/5/6 |
| Opus | G-C | 7/6/7/7/5 | 7/4/4/5/5 |

İki yargıcın ortak gerekçesi: Go senaryosu kronoloji atlıyor (kırık kol, Gresini yılı; "sekizinci şampiyonluk" sayısı
tutmuyor), tekrar ediyor, "you can hear the gap in Jorge Martín's face" gibi bozuk cümleler taşıyor. Go'nun kancası
ve tezi ("free, not sad") daha keskin bulundu. Olgu çaprazı karışık: Go denetçisi Claude 2 / Go 1, Claude denetçisi
Claude 0 / Go 20.

**Karar (`483bed7`):** senaryo yazımı Claude (`config/trend_llm.json` "senaryo": "claude"), seçim, görsel süzgeç,
stok, eleştirmen ve çeviri Go'da. Claude abonelik limiti dolarsa oturumun kalanı Go'ya düşer (koşu durmaz).

**Güncelleme (11-30 05:37):** aynı gece OpenCode Go'nun **aylık** limiti doldu ("resets in 19d 14h", ~12-19). Çeviri
çağrısı 429 ile düştü. Go olmadan günlük koşu konu seçiminde düşeceği için hattın tamamı Claude'a alındı
(`"arka": "claude"`). Go yenilenince karma düzene dönüş Scryne'ın kararı: Claude aboneliği onun işiyle paylaşılıyor.
