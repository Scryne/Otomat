# 18 — Başarılı kanallardan ders (2026-12-08)

Tetik (Scryne, 12-08): "Kanallar izlenmiyor, hiçbir kanalda para kazanma açılmadı, bu işi çözmemiz lazım." Ardından:
"Bizim kanala bakma; izleyici gelmezken bizim kanaldan çıkarım yapamazsın. Başarılı olmuş, izlenme alan, para kazanan
kanallara bak." Bu belge o bakışın kaydı. Kendi kanallarımızın sayıları burada kanıt olarak kullanılmadı.

## 1. Yöntem

- YouTube Data API `search.list`: son 90 günde yayımlanan videolar, `order=viewCount`, 18 sorgu (tarih belgeseli,
  tuhaf/karanlık tarih, açıklayıcı, "rise and fall", "what happened to", futbol/boks/UFC hikâyesi; uzun ve kısa ayrı).
  873 video, 726 kanal.
- Süzgeç: kanal **2024-06'dan sonra açılmış** (sıfırdan büyüme bizim durumumuz). Bu süzgeçten geçen her kanalın son 30
  videosu ölçüldü: tek bir isabet mi, yoksa tekrarlanan bir format mı?
- 5 kanalın ilk 75 saniyesi indirildi, kareleri ve İngilizce altyazısı okundu.
- Dış kaynak taraması (arastirmaci, 12-08): YPP, Shorts dağıtımı, inauthentic content politikası.

## 2. Tekrarlanan başarı: genç, yüzsüz, uzun video kanalları

| Kanal | Açılış | Abone | Son 30 video: medyan izlenme | Medyan süre | Başlık kalıbı |
|---|---|---|---|---|---|
| Nils History | 2026-06 | 106K | 515K | 38 dk | "X Was Weirder/Stranger Than You Think" (yüzlü sunucu, "No AI") |
| Deep Dive History | 2025-06 | 122K | 362K | 200 dk | "THE X: The Entire Story" (mitler, destanlar) |
| The Helix Report | 2026-03 | 21K | 77K | 32 dk | "Archeologists Found Something in [eyalet] That Has No Modern Equivalent" |
| Genius History | 2024-11 | 51K | 66K | 18 dk | "The ENTIRE History of X in N Minutes" |
| Arthur Revives the Past | 2026-01 | 70K | 48K | 58 dk | "THE X TRAGEDY: … \| Full Documentary" |
| Mr Space Explainer | 2026-03 | 28K | 43K | 30 dk | "Every X Explained Like You're 5" |
| Blue Ridge Whispers | 2025-05 | 27K | 40K | 119 dk | Appalachia karanlık hikâyeleri |
| Rome Unscrolled | 2026-08 | 21K | 14K (en iyisi 2,8M) | 30 dk | "What Did Roman Soldiers Do When…?" |
| StickOrbit | 2026-03 | 15K | 12K | 17 dk | "Entire History of X Explained" (stickman) |

Ortak olan (beşinden fazlasında):
1. **Uzunluk 30-60+ dk.** Arka planda/uykuda izlenen belgesel. İzlenme saatini bu üretiyor: 40 dk × 50K izlenme × %35
   ortalama izlenme ≈ 11.600 saat. Tek bir orta başarılı video YPP saat eşiğini aşıyor.
2. **Büyük, bilinen, eskimeyen konu.** Babil, İskenderiye Kütüphanesi, Pompeii, Lizbon depremi, Roma'da günlük hayat,
   Japonya tarihi, Odysseia. Az bilinen tek bir kişinin tuhaf hikâyesi değil.
3. **Tek başlık kalıbı, seri gibi tekrar.** İzleyici ve öneri sistemi kanalı bir kalıpla tanıyor.
4. **Sık yayın.** Helix Kasım'da neredeyse her gün; Rome Unscrolled Eylül'de her gün.
5. **Sürükleyici açılış.** Altyazıdan:
   - Rome Unscrolled: "It's still dark outside. You were lying on a straw mattress… someone is banging on your door…
     Because if you weren't there, you didn't eat that day… Stay with me." (ikinci tekil şahıs, sahnenin içinde)
   - Arthur: "November the 1st, 1755… In a single morning, the richest capital in Europe will stop existing… In 40
     minutes, the sea will arrive." (geri sayım, şimdiki zaman)
   - Helix: "On a roadless island… a researcher counted 1,041 pits… a mass of pure copper, nearly 6 tons… For a
     century and a half, the accepted answer was a lost race…" (somut nesne → yanlış kabul → vaat)
6. **Tanınır tek görsel dil.** Rome Unscrolled: aynı çubuk adam karakteri Roma sahnelerinde; Mr Space: düz diyagram
   animasyonu; Arthur ve Helix: sinematik, büyük kısmı YZ üretimi görsel.
7. **Shorts yok ya da önemsiz.** Bu kanalların çoğu hiç Short atmıyor.

## 3. Uyarı: YZ ağırlıklı belgesel gelirden çıkarılabiliyor

Arthur Revives the Past (4M izlenmeli videosu var, Ağustos-Aralık arası ~57 dk'lık 27 video, görsellerin çoğu YZ)
**2026-12-07'de para kazanmadan çıkarıldı**. Kanalın kendi videosu: "YouTube removed the channel from monetization for
'unsatisfying or off-putting content'". Politika (support.google.com/youtube/answer/1311392, 2025-07-15 adı inauthentic
content oldu) yasakladığı örnekleri şöyle sayıyor: "minimal anlatı/yorum/eğitim değeri olmayan slayt gösterileri,
şablonlu hikâyeler" ve "kitlesel üretim izlenimi veren jenerik YZ içerik". Ocak 2026'da 16 büyük faceless kanal
kapatıldı (TNW, ikincil kaynak). Nils History başlıklarına "(No AI)" ekliyor.

Ders: izlenme YZ ile de geliyor, ama **gelir** için içerik kaynaklı, düzenlenmiş ve kanalın kendine ait bir bakışı olan
bir iş gibi durmalı. Bizim tarih hattında olgu denetimi, kaynak listesi ve gerçek arşiv görseli var. Bu bir avantaj. Ama
"fotoğraf + anlatıcı" yapısı slayt gösterisi tanımına yakın, hareket ve kurgu bunu kırmalı.

## 4. Eşik ve takvim (resmî)

- blog.youtube 2026-08-10: **2027-02-01'den itibaren yeni başvurularda** 1.000 abone + 8.000 saat (365 gün) ya da
  20M Shorts (90 gün). Bugünkü eşik 4.000 saat / 10M Shorts.
- Shorts yolu (90 günde 20M) bu ölçekte gerçekçi değil; Shorts RPM ~$0,07-0,20. Para ve eşik **uzun videonun izlenme
  saatinde**.
- 500 abone kademesi (üyelik, Super Thanks): 500 abone + 3.000 saat. Reklam payı yok ama ilk ara hedef.

## 5. Shorts dağıtımı (dış kaynak)

YouTube resmî bir "viewed vs swiped" eşiği yayımlamıyor. Paddy Galloway'in 2023 verisinde (33 kanal, 5.400 Short)
%60'ın altında olanlar nadiren dağıtım alıyor, en iyiler %70-90. İlk 1-2 saniyeye dair ölçülmüş ve doğrulanabilir bir A/B
çalışması bulunamadı. Bu, Shorts'u gelir yolu olarak değil, uzun videoya trafik taşıyan bir fragman olarak kullanmak
için bir gerekçe daha.

## 6. Karar önerisi (K-53, Scryne onayı bekleyen kısımlar işaretli)

1. **Tek kanal, tek format.** Bütün emek (Claude limiti, GPU, render saati) tek kanala: **Odd Chapters**, 30-45 dk
   belgesel, haftada 3-4.
2. **Konu:** büyük, bilinen, eskimeyen tarih konuları (antik uygarlıklar, ünlü felaketler, imparatorluklar, gündelik
   hayat). Kanalın adına uyan tek kalıp: **"The Strange Truth About X"** / **"X Was Stranger Than You Think"**. Az
   bilinen tek kişi hikâyeleri (Norton gibi) yalnız bölüm içinde, başlık değil.
3. **Anlatı:** açılış sahnenin içinden, şimdiki zaman ya da ikinci tekil şahıs, ilk 30 saniyede somut nesne/sayı + yanlış
   kabul + vaat. Bölümler kronoloji değil merak sorusu: "Why…", "What did…".
4. **Görsel:** gerçek arşiv, müze ve kazı fotoğrafı + harita + zaman çizelgesi animasyonu + 2.5D parallax + dönem stok
   videosu. YZ görseli yalnız boşluk doldurmak için ve azınlıkta (Arthur dersi). Tek bir tanınır kanal öğesi (kırmızı
   bölüm bandı zaten var).
5. **Shorts:** gelir hedefi değil; her uzun videodan 1-2 fragman, "Related video" bağlantısı uzun videoya.
6. **Durdurulacaklar (Scryne onayı gerekiyor, Kurallar: özellik kaldırma sorulur):** Arena Lore günlük üretimi
   (Actions, günde 3 Short), One Ticket Back, Why It's Everywhere koşusu. Kanallar silinmez, yalnız üretim durur.
7. **Önce spike:** bir 30-35 dk video (ör. "Pompeii Was Stranger Than You Think") uçtan uca; ölçülecek: süre, render
   saati, Claude limiti, görsel havuzu yeterliliği, tekrar oranı, slayt hissi. Spike geçmeden hat değişikliği main'e
   girmez.
8. **Ölçüt:** ilk 10 videoda Browse + Suggested gösterim payı, gösterim TO ve ortalama izlenme süresi (Studio). Tek
   video 10K izlenmeyi geçerse ölçek artırılır. Hiçbiri 1K'yı geçmezse format yeniden açılır.

## Kaynaklar

- YouTube Data API ölçümü 2026-12-08 (betikler scratchpad'de; ham veri kaydedilmedi).
- blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/ (2026-08-10)
- support.google.com/youtube/answer/1311392 (inauthentic content)
- blog.youtube/inside-youtube/engaged-views-youtube-explained/ (2026-08-19)
- threadreaderapp.com/thread/1646898356419981315.html (Galloway, 2023)
- thenextweb.com/news/youtube-ai-slop-crackdown-faceless-creators-collateral-damage (2026-06-15)
- techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/
