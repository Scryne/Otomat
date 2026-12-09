---
proje: Otomat
created: 2026-12-09
type: arastirma
---
# 19 — Belgesel anlatıcısı: "AI belli oluyor" sorunu (12-08/09 gecesi)

Tetik (Scryne, 12-08): "şuanki üretilen videolardaki ses anlatımı ile belgesel videoları yapamayız… çok fazla ai olduğu
belli oluyor. bir insanın seslendirildiği gibi değil." Sınır: ücretli TTS yok, yerel ve ücretsiz. Yetki: tam (Scryne
uyurken).

[B] birincil kaynak, [Ö] kendi ölçümümüz. Dinleme sayfası: `calisma/ses_dinleme/index.html` (kör etiketli; anahtar
`anahtar.json`).

## 1. Çıta: başarılı kanalların anlatıcısı nasıl konuşuyor [Ö]

Not 18'deki kanallardan 80 sn (müzikli) ses, faster-whisper small.en kelime zaman damgaları. "Durak" = iki kelime
arasında 0,15–0,85 sn boşluk; "uzun" = ≥0,85 sn (cümle/paragraf nefesi).

| Kanal | Tempo (kelime/dk) | Durak ort / sapma (sn) | Uzun durak (80 sn'de) |
|---|---|---|---|
| Helix Report (AI ses) | 150 | 0,51 / 0,15 | 9, ort 0,98 |
| Arthur Revives the Past (AI ses, 12-07 demonetize) | 97 | 0,60 / 0,14 | 11, ort 1,20 |
| Rome Unscrolled | 140 | 0,55 / 0,18 | 10, ort 1,02 |
| Nils History (insan) | 184 | 0,44 / 0,18 | 1, ort 0,86 |

Bulgu: büyüyen yüzsüz belgesel kanallarının çoğu da sentetik ses kullanıyor. Onları "insan gibi" yapan şey tını değil,
**yavaş tempo (140-150 k/dk) ve cümle sonlarında 1 sn civarı nefes**: 80 sn'de 9-11 uzun durak.

## 2. Bizim hat neden belli ediyor [Ö]

Aynı 170 kelimelik Pompeii girişi (5 paragraf, `scratchpad/ses/metin.txt`), aynı ölçü:

| Aday | Tempo | Durak ort / sapma | Not |
|---|---|---|---|
| Bugünkü hat (Ming UK_George, cümle cümle) | 164 | 0,48 / 0,17 | Cümle arası sabit boy |
| Ming IP, paragraf paragraf | 156 | 0,49 / 0,11 | |
| Ming VOICE_DESIGN ("BBC belgesel anlatıcısı") | 202 | 0,45 / 0,08 | İlk paragraf tasarım, kalanı ondan klon |
| Ming FREEFORM (anlatıcı talimatı) | 160 | 0,51 / 0,11 | |
| Ming klon + `[Breathing]` | 200 | 0,47 / 0,07 | Etiket yine etkisiz (not 16 ile aynı) |
| Ming klon, Jenny (Dioco) referansı | 191 | 0,48 / 0,10 | İrlanda aksanlı kadın; ticari kullanım serbest |

Hepsi sentetik çıtadan (140-150) hızlı ve cümle arasını aynı boyda tutuyor; insan anlatıcı (Nils) hızlı ama cümleleri
bağlayarak okuyor, bunu taklit etmek daha zor. Model değiştirmek (aynı Ming içinde) ritmi düzeltmiyor.

## 3. Çözüm adayı: anlatı ritmi son işlemi [Ö]

`scratchpad/ses/ritim.py`: üretilen sese, modelden bağımsız uygulanır.

1. `atempo` ile tempo düşürülür (Ming 0,93, hızlı adaylar 0,85).
2. Whisper kelime zamanları bilinen metne hizalanır; cümle sonları metinden bulunur (17/17 cümle bulundu).
3. Her cümle sonundaki boşluk, metnin yapısına göre yeniden kurulur:
   - paragraf sonu 1,1–1,4 sn;
   - soru 0,9–1,15 sn;
   - kısa vurgu cümlesi (≤6 kelime) 0,8–1,05 sn;
   - diğer 0,5–0,8 sn;
   - "But / And / Here's…" ile başlayan cümleden önce +0,2 sn.
   Rastgelelik tohumlu.
4. Boşluk dijital sessizlik değil, -58 dB yumuşak oda tonu.

| Aday (ritim sonrası) | Tempo | Durak ort / sapma | Uzun durak |
|---|---|---|---|
| Bugünkü hat | 136 | 0,61 / 0,23 | 13, ort 1,23 |
| Ming IP paragraf | 137 | 0,55 / 0,18 | 15, ort 1,22 |
| Ming VOICE_DESIGN | 157 | 0,57 / 0,13 | 13, ort 1,20 |
| Ming FREEFORM | 141 | 0,61 / 0,17 | 12, ort 1,27 |
| Jenny klon | 151 | 0,58 / 0,15 | 12, ort 1,22 |

Kelime kapsamı işlem öncesiyle aynı (%94,8–95,4: kesimler kelime yemiyor). Sayılar artık çıtanın içinde. Ama "insan
gibi mi" sorusunu sayı cevaplamaz (not 16: UTMOS Scryne'ın kulağıyla ters düştü). Karar dinleme sayfasında Scryne'ın.

## 4. Yeni model: ZONOS3-Mini (Zyphra, Apache 2.0) [B/Ö]

- Apache 2.0, İngilizce hazır erkek sesler: Rupert (İngiliz), Thaddeus (sunucu), Wyatt (Amerikan). Konuşma hızı ve
  "voice design" yönlendirmesi (`steer.gguf`) koşul olarak verilebiliyor: ritim sorununa modelin içinden dokunabilen tek
  aday.
- Windows'a hazır derleme yok. Resmî yollar Linux+CUDA (sgl), Mac (MLX) ya da C++/ggml (cmake + Rust + C++17 derleyici,
  bu makinede üçü de yok). Tarayıcıda WebGPU sürümü de var (zyphra.com/zonos3-mini/localplayground, kurulumsuz).
- İndirilen: `~/zonos3` (repo + ggml/textnorm alt modülleri), `~/zonos3/servers/ggml/gguf` (PTQ omurga 0,66 GB,
  kodek, konuşmacı kodlayıcı, steer, İngilizce sesler; toplam ~1,1 GB).
- Docker (Ubuntu 24.04, CPU) içinde derleme denemesi 12-09 gecesi sistem belleği azaldığı için Claude Code tarafından
  durduruldu; sonuç yok. Dockerfile: `scratchpad/zonos_docker/Dockerfile`. Yeniden denemek Scryne'ın onayıyla
  (bilgisayar boşken).

## 5. Elenenler [B]

- LibriVox / Common Voice seslerini klonlamak: konuşmacının klon onayı yok.
- Fish Drama 3: 48 GB+, 8 GB'a sığmaz. Fish S3 Pro kapalı. Vevo ticari kullanıma kapalı.
- Step Audio EditX: yalnız Linux.
- Qwen3-TTS 1.7B VoiceDesign: uzun metinde kararsız (önceki deneme), Ming'i geçmedi.
- Seed-VC V2 (GPL, arşivlendi): Scryne'ın kendi sesinden tını dönüştürme. Ancak ritim çözülmezse ve Scryne kendi sesini
  isterse; yedek.

## 6. Sıradaki

1. Scryne dinleme sayfasını dinler: en iyi ses (A–E), ritim işlemi işe yarıyor mu (X/Y).
2. Ritim işlemi kazanırsa `otomat/film/anlatim.py`'ye seçmeli son işlem olarak girer (`config/trend_ses.json`), 30-35 dk
   spike'ta (Faz 23) uzun metinde denenir.
3. Hiçbiri yeterli değilse: ZONOS3-Mini derlemesi (Docker ya da WebGPU) ve Rupert/Thaddeus sesleriyle aynı metin.
