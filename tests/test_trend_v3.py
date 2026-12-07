"""Trend v3 (11-26, "gerçek insan gibi" geri bildirimi): Ming anlatıcısının metin hazırlığı, değişken duraklama, görsel
ağırlıklı senaryo kuralları, yakın kopya ve kesit süzgeçleri, baskı düzeni, bölüm kartı derinliği."""

import shutil
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

from otomat.film.anlatim import blok_arasi, fark, soylenis
from otomat.trend import kesik, kurgu, medya, senaryo


def test_birim_kisaltmasi_yaziya_doner_nokta_kalir():
    assert soylenis("He lost 35 lbs.") == "He lost 35 pounds."
    assert soylenis("10 km at 30 mph") == "10 kilometres at 30 miles per hour"
    assert soylenis("the lbs key") == "the lbs key"  # sayıdan sonra değilse dokunmaz
    assert fark("He lost 35 lbs for the role", "He lost 35 pounds for the role") < 0.12


def test_blok_arasi_metne_gore_degisir():
    soru = blok_arasi("Why him?", "Because Amazon wanted it.", 0.38)
    surer = blok_arasi("Then he said:", "and nobody laughed.", 0.38)
    duz = blok_arasi("He signed in March.", "The studio confirmed it.", 0.38)
    assert soru > duz > surer >= 0.12
    assert blok_arasi("a.", "b.", 0.38) == blok_arasi("a.", "b.", 0.38)  # tekrarlanabilir


def test_metre_ondalikla_birlikte_okunur():
    assert soylenis("he was only 1.29 m tall") == "he was only one point two nine metres tall"
    assert soylenis("ran 100 m in") == "ran one hundred metres in"  # 12-02: üç haneli sayı söze açılır
    assert soylenis("a 30 cm gap") == "a 30 centimetres gap"
    assert soylenis("5 m euros") == "5 m euros"  # milyon olabilir: dokunmaz
    assert soylenis("a $5m deal") == "a 5 million dollars deal"
    assert soylenis("£3m and €40m") == "3 million pounds and 40 million euros"
    assert soylenis("$1.2bn") == "one point two billion dollars"
    assert soylenis("by 0.259 seconds") == "by zero point two five nine seconds"
    assert fark("by 0.259 seconds", "by 0.259 seconds") == 0
    assert fark("by 0.259 seconds", "by zero point two five nine seconds") == 0  # Whisper sözle yazarsa
    assert fark("he was only 1.29 m tall", "he was only 1.29 metres tall") < 0.12


def test_cumle_arasi_kurallari(monkeypatch):
    from otomat.film import anlatim

    monkeypatch.setattr(anlatim, "_oynama", lambda a, b: 0.5)
    uzun = "He crossed the line in first place after twenty two laps of rain."
    duz = anlatim.cumle_arasi(uzun, "The team ran out to meet him.")
    assert anlatim.cumle_arasi(uzun, "Then he quit.") > duz  # vurucu kısa cümle öncesi durak
    assert anlatim.cumle_arasi(uzun + "?", "The team ran out to meet him.") > duz  # soru
    assert anlatim.cumle_arasi(uzun, "And the team ran out to meet him.") < duz  # bağlaçla süren
    assert anlatim.cumle_arasi("Short one.", "The team ran out to meet him.") < duz  # kısa cümleden sonra kısa nefes
    sonra = "The team ran out."
    assert anlatim.cumle_arasi(uzun, sonra, sahne_siniri=True) > anlatim.cumle_arasi(uzun, sonra)
    assert anlatim.cumle_arasi("a,", "and b.") >= 0.14


def test_cumle_arasi_insan_ritmi():
    from statistics import mean, pstdev

    from otomat.film.anlatim import cumle_arasi, parcala

    assert cumle_arasi("a.", "b.") == cumle_arasi("a.", "b.")  # tekrarlanabilir
    metin = ("The rappers on Detroit's stage got their deal only because one label let them sign solo. Wu-Tang Clan "
             "are headlining. Behind them sits a rock drummer. The clip went viral, which is how a lot of the country "
             "found out. A rock drummer backing a rap group feels like a weird booking, and honestly, it is. But Chad "
             "Smith is the clue. The reason he slots in starts with a deal from 1992. Nobody wanted to sign it. "
             "Why would they? The cousins came back with new names and a new plan.")  # fmt: skip
    c = parcala(metin, 1)
    araliklar = [cumle_arasi(a, b) for a, b in zip(c, c[1:], strict=False)]
    assert 0.35 <= mean(araliklar) <= 0.9
    assert pstdev(araliklar) >= 0.15  # sabit ritim değil (Ming'in kendi araları ~0,13 sn sapma)


def test_kalip_ifadeler_yasak():
    for k in ("here's the thing", "hold that thought", "nobody saw it coming", "the real story"):
        assert k in senaryo.YASAK_IFADE
    s = {"tez": "x", "sahneler": [{"tur": "foto", "anlatim": "But here's the thing: it worked.", "gorsel": "G1"}]}
    assert any("yasak ifade" in h for h in senaryo.yapi_kapisi(s, 5))


def test_baslikli_foto_sinirlanir_sayi_ve_bolum_basi_korunur():
    s = [{"tur": "foto", "anlatim": "hook", "gorsel": "G30"},
         {"tur": "bolum", "anlatim": "x", "no": "01", "baslik": "A", "gorsel": "G29"}]  # fmt: skip
    for i in range(9):
        s.append({"tur": "foto", "anlatim": "w " * 10, "gorsel": f"G{i + 1}", "baslik": f"Headline {i}"})
        s.append({"tur": "manset", "anlatim": "w", "mansetler": [], "gorsel": f"G{i + 10}"})
    s[6]["baslik"] = "$3.3B box office"
    s.append({"tur": "kapanis", "anlatim": "end", "metin": "x"})
    d = {"sahneler": s}
    senaryo.yapi_onar(d, gorsel_sayisi=40)
    s = d["sahneler"]
    fotolar = [sh for sh in s if sh["tur"] == "foto"]
    baslikli = [sh for sh in fotolar if sh.get("baslik")]
    assert len(baslikli) <= int(len(fotolar) * senaryo.BASLIKLI_FOTO_PAY)
    assert fotolar[1]["baslik"] == "Headline 0"  # bölüm başındaki ilk fotoğraf
    assert any(sh["baslik"] == "$3.3B box office" for sh in baslikli)  # sayılı başlık


def test_duragan_karttan_donen_foto_basliksiz():
    s = [{"tur": "foto", "anlatim": "w", "gorsel": "G1"}]
    for i in range(6):
        s += [{"tur": "ifade", "anlatim": "w", "metin": f"Big line {i}", "gorsel": f"G{i + 2}"},
              {"tur": "foto", "anlatim": "w", "gorsel": f"G{i + 10}"}]  # fmt: skip
    s.append({"tur": "kapanis", "anlatim": "end", "metin": "x"})
    d = {"sahneler": s}
    senaryo.yapi_onar(d, gorsel_sayisi=40)
    s = d["sahneler"]
    assert sum(1 for sh in s if sh["tur"] in senaryo.STATIK) <= len(s) * senaryo.STATIK_PAY
    donen = [sh for sh in s if sh["tur"] == "foto" and sh.get("gorsel") in {f"G{i + 2}" for i in range(6)}]
    assert donen and all(not sh.get("baslik") for sh in donen)


def _foto(yol: Path, boyut, renk, sekil=True):
    im = Image.new("RGB", boyut, renk)
    if sekil:
        d = ImageDraw.Draw(im)
        d.ellipse((boyut[0] * 0.3, boyut[1] * 0.2, boyut[0] * 0.7, boyut[1] * 0.6), fill=(240, 200, 170))
        d.rectangle((0, 0, boyut[0] * 0.2, boyut[1] * 0.3), fill=(20, 60, 120))
    im.save(yol)
    return yol


def test_yakin_kopya_elenir_buyuk_kalir(tmp_path):
    a = _foto(tmp_path / "pierce-brosnan.jpg", (1200, 1600), (90, 90, 90))
    Image.open(a).crop((0, 0, 1180, 1580)).resize((600, 800)).save(tmp_path / "pierce-brosnan-cropped.jpg")
    c = _foto(tmp_path / "other.jpg", (1600, 1200), (10, 140, 60), sekil=False)
    ImageDraw.Draw(im := Image.open(c)).line((0, 0, 1600, 1200), fill=(255, 255, 0), width=200)
    im.save(c)
    g = [{"yerel": str(tmp_path / "pierce-brosnan-cropped.jpg")}, {"yerel": str(a)}, {"yerel": str(c)}]
    kalan = medya.yakin_kopyalari_ele(g)
    assert [Path(x["yerel"]).name for x in kalan] == ["pierce-brosnan.jpg", "other.jpg"]


def test_dikey_foto_baski_duzeni(tmp_path):
    a = _foto(tmp_path / "portre.jpg", (1000, 1500), (80, 70, 60))
    hedef = medya.hazirla(a, tmp_path / "hazir.jpg")
    im = Image.open(hedef)
    assert im.size == (1920, 1080)
    # baskının beyaz kenarı karede var; dolgu artık ortalanmış bulanık şerit değil
    acik = sum(1 for p in im.convert("L").getdata() if p > 225)
    assert acik > 3000


def test_shorts_yatay_foto_tam_genislik(tmp_path, monkeypatch):
    monkeypatch.setattr(medya, "konu_merkezi", lambda im: 0.5)
    a = _foto(tmp_path / "yatay.jpg", (1500, 1000), (30, 160, 60), sekil=False)
    im = Image.open(medya.hazirla(a, tmp_path / "dikey.jpg", (1080, 1920))).convert("RGB")
    assert im.size == (1080, 1920)
    yuk = round(1080 / medya.DIKEY_ORAN)
    y = round(1920 * medya.DIKEY_MERKEZ - yuk / 2)
    orta = im.getpixel((540, y + yuk // 2))
    kenar = im.getpixel((3, y + yuk // 2))  # kenarsız: fotoğraf sol kenara kadar
    assert orta[1] > 120 and kenar[1] > 120
    assert im.getpixel((540, 40))[1] < orta[1] - 40  # üst bant koyu bulanık


def test_renk_derecelendirmesi_siyahi_kaldirir_beyazi_yumusatir():
    im = Image.new("RGB", (4, 1))
    im.putdata([(0, 0, 0), (255, 255, 255), (128, 128, 128), (60, 60, 60)])
    r = list(medya.renk(im).getdata())
    assert min(r[0]) >= 8 and max(r[1]) <= 250


def test_kesit_belirginlik(tmp_path):
    tek = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
    ImageDraw.Draw(tek).ellipse((50, 30, 150, 190), fill=(200, 150, 120, 255))
    tek.save(tmp_path / "tek.png")
    assert kesik.belirgin(tmp_path / "tek.png")
    parca = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
    for x in range(0, 200, 50):
        ImageDraw.Draw(parca).rectangle((x, 60, x + 20, 140), fill=(1, 1, 1, 255))
    parca.save(tmp_path / "parca.png")
    assert not kesik.belirgin(tmp_path / "parca.png")  # kalabalık: parça parça
    bos = Image.new("RGBA", (200, 200), (0, 0, 0, 0))
    bos.save(tmp_path / "bos.png")
    assert not kesik.belirgin(tmp_path / "bos.png")


def test_bolum_karti_kesitli_derinlik():
    sh = {"id": "s05", "sure": 3.0, "tur": "bolum", "no": "02", "baslik": "The backlash", "anlatim": "x",
          "kelimeler": [], "gorsel": "assets/img/g03.jpg", "kesit": "assets/kesit/h03.png"}  # fmt: skip
    h = kurgu.sahne_bolum(sh, "kesme", 1)
    assert h.index('class="dev gb"') < h.index("assets/kesit/h03.png")  # numara kesitin arkasında
    assert "SA('.kat')" in h  # fotoğraf ve kesit aynı kamerayla
    duz = kurgu.sahne_bolum({**sh, "kesit": None}, "kesme", 1)
    assert 'class="dev gb"' not in duz


def test_bolum_bandi_kanal_renginde(monkeypatch):
    """12-06 Norton: tarih kanalında mavi bant çıktı (kimlikte yok); orada yalnız vurgu ve kâğıt, yazı mürekkep."""
    sh = {"id": "s05", "sure": 3.0, "tur": "bolum", "no": "03", "baslik": "A city", "anlatim": "x", "kelimeler": []}
    monkeypatch.setenv("OTOMAT_TREND_KANAL", "trend")
    assert kurgu.RENK["mavi"] in "".join(kurgu.sahne_bolum(sh, "kesme", t) for t in range(3))
    monkeypatch.setenv("OTOMAT_TREND_KANAL", "tarih")
    tarih = [kurgu.sahne_bolum(sh, "kesme", t) for t in range(4)]
    assert not any(kurgu.RENK["mavi"] in h or kurgu.RENK["kirmizi"] in h for h in tarih)
    assert all("color:#111" in h for h in tarih)


def test_bolum_bandi_numaraya_gore_sirali(monkeypatch):
    """12-07 Norton: renk sahne tohumundan seçilince 01, 02, 03 üst üste kırmızı çıktı; sıra bölüm numarasından."""
    monkeypatch.setenv("OTOMAT_TREND_KANAL", "tarih")
    kagit = f"background:{kurgu.RENK['kagit']}"
    for no, tohum in [("01", 7), ("02", 7), ("03", 12), ("04", 3)]:
        sh = {"id": "s05", "sure": 3.0, "tur": "bolum", "no": no, "baslik": "A city", "anlatim": "x", "kelimeler": []}
        assert (kagit in kurgu.sahne_bolum(sh, "kesme", tohum)) == (int(no) % 2 == 0), no


def test_uzun_sahnede_yakin_plan_kesmesi_kelime_basinda():
    kel = [{"w": "a", "s": 1.0, "e": 1.2}, {"w": "b", "s": 3.4, "e": 3.7}, {"w": "c", "s": 4.5, "e": 4.8}]
    sh = {"id": "s09", "sure": 8.0, "gorsel": "assets/img/g01.jpg", "kelimeler": kel}
    assert kurgu.vurus_ani(sh) == 4.5  # ortaya (4,0) en yakın kelime başı, %35-65 aralığında
    h, js = kurgu.zemin(sh, 2)
    assert h.startswith('<div class="cek"') and "tl.set(S('.cek'), {scale:1.16" in js and "4.500" in js
    assert kurgu.vurus_ani({**sh, "sure": 4.0}) is None  # kısa sahne
    assert kurgu.vurus_ani({**sh, "klip": "assets/klip/x.mp4"}) is None  # stok video zaten hareketli


def test_stok_soyut_grafik_etiketleri_elenir():
    from otomat.trend import stok

    hit = {"duration": 20, "videos": {"medium": {"url": "u", "width": 1920}}}
    assert stok.uygun({**hit, "tags": "city, night, traffic"}, 6)
    assert stok.uygun({**hit, "tags": "iconic, bridge"}, 6)  # sözcük sınırı
    assert not stok.uygun({**hit, "tags": "social media, icon, network"}, 6)
    assert not stok.uygun({**hit, "tags": "3d render, abstract"}, 6)


def test_yil_sayilmaz_ve_binlik_ayiricisiz():
    assert kurgu.yil_mi(1859) and not kurgu.yil_mi(1859, son="M") and not kurgu.yil_mi(76000)
    sh = {"id": "s08", "sure": 5.0, "tur": "sayi", "deger": "1859", "etiket": "year Riemann posed it", "anlatim": "x",
          "kelimeler": []}  # fmt: skip
    h = kurgu.sahne_sayi(sh, "kesme", 1)
    assert "{v:1859.0}, {v:1859.0" in h and "useGrouping:false" in h
    h2 = kurgu.sahne_sayi({**sh, "deger": "76000"}, "kesme", 1)
    assert "{v:0}, {v:76000.0" in h2 and "useGrouping:true" in h2


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg yok (CI)")
def test_karanlik_baslayan_klip(tmp_path):
    import subprocess

    from otomat.trend import stok

    siyah, acik = tmp_path / "siyah.mp4", tmp_path / "acik.mp4"
    for yol, renk in ((siyah, "black"), (acik, "0x8899aa")):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c={renk}:s=320x180:d=1", "-pix_fmt",
                        "yuv420p", str(yol)], check=True)  # fmt: skip
    assert stok.karanlik_bas(siyah) and not stok.karanlik_bas(acik)


def test_kontak_sayfalari_etiketli(tmp_path):
    import io

    from otomat.trend import gorsel_secici

    yollar = []
    for i in range(18):
        p = tmp_path / f"g{i}.jpg"
        Image.new("RGB", (800, 600 if i % 2 else 1000), (i * 12, 80, 120)).save(p)
        yollar.append(p)
    sayfalar = gorsel_secici.kontak_sayfalari(yollar)
    assert len(sayfalar) == 2  # sayfa başına 16
    im = Image.open(io.BytesIO(sayfalar[0]))
    assert im.size == (gorsel_secici.HUCRE[0] * gorsel_secici.SUTUN, gorsel_secici.HUCRE[1] * gorsel_secici.SATIR)
    assert im.getpixel((8, 8))[0] > 200  # sol üstte sarı kimlik etiketi
    assert gorsel_secici._kimlikler({"tut": ["G1", "G18", "G99", "x"]}, 18) == {0, 17}


def test_diyagram_kagitta_buyuk_ve_derinliksiz(tmp_path):
    saydam = Image.new("RGBA", (900, 500), (0, 0, 0, 0))
    ImageDraw.Draw(saydam).line((0, 250, 900, 250), fill=(200, 0, 0, 255), width=6)
    saydam.save(tmp_path / "plot.png")
    beyaz = Image.new("RGB", (900, 500), (255, 255, 255))
    ImageDraw.Draw(beyaz).line((0, 100, 900, 400), fill=(0, 0, 200), width=6)
    beyaz.save(tmp_path / "grafik.png")
    foto = _foto(tmp_path / "foto.png", (900, 600), (90, 60, 40))
    assert medya.diyagram(tmp_path / "plot.png") and medya.diyagram(tmp_path / "grafik.png")
    assert not medya.diyagram(foto)
    im = Image.open(medya.hazirla(tmp_path / "grafik.png", tmp_path / "h.jpg"))
    assert im.size == (1920, 1080)
    kose, orta_zemin = im.getpixel((8, 8)), im.getpixel((960, 900))
    assert all(abs(a - b) <= 3 for a, b in zip(kose, orta_zemin, strict=True))  # beyaz kâğıda erimiş, yama yok


def test_bayat_ham_video_yeniden_render_edilir(tmp_path):
    from otomat.trend import uretim

    proje = tmp_path / "proje"
    (proje / "compositions").mkdir(parents=True)
    (proje / "index.html").write_text("<a>", encoding="utf-8")
    (proje / "compositions" / "s01.html").write_text("g10.jpg", encoding="utf-8")
    ham = tmp_path / "video_ham.mp4"
    ham.write_bytes(b"x")
    assert not uretim.guncel_render(proje, ham)  # damgasız ham video güvenilmez
    uretim.render_damgala(proje, ham)
    assert uretim.guncel_render(proje, ham)
    (proje / "compositions" / "s01.html").write_text("g04.jpg", encoding="utf-8")  # sahnenin görseli değişti
    assert not uretim.guncel_render(proje, ham)


def test_ayni_konu_grubundan_en_cok_iki():
    from otomat.trend import gorsel_secici

    y = {"tut": ["G1", "G2", "G3", "G4", "G5", "G6"], "gruplar": [["G3", "G1", "G5", "G6"], ["G9"], "bozuk"]}
    tut = gorsel_secici._kimlikler(y, 8)
    assert gorsel_secici.gruplari_kirp(y, tut, 8, en_cok=2) == {0, 1, 2, 3}  # G3, G1 kalır; G5, G6 düşer
    assert gorsel_secici.gruplari_kirp(y, tut, 8, en_cok=3) == {0, 1, 2, 3, 4}  # G5 de kalır; G9 tutulmamıştı
    assert gorsel_secici.gruplari_kirp(y, tut, 8) == {0, 1, 2, 3, 4, 5}  # 11-27 varsayılan 4: grup bütünüyle kalır
    tut2 = gorsel_secici.gruplari_kirp(y, tut, 8, en_cok=3)
    assert gorsel_secici.gruplari(y, tut2, 8) == [[2, 0, 4]]  # kırpılan G6 ve tek üyeli G9 grupta yok


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg yok (CI)")
def test_kara_aralik_koyu_zemini_saymaz(tmp_path):
    import subprocess

    yol = tmp_path / "v.mp4"
    # 1 sn koyu lacivert zemin (görselsiz sahne) + 1 sn tam siyah (render hatası) + 1 sn açık
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0x0d0f14:s=320x180:d=1", "-f", "lavfi",
                    "-i", "color=c=black:s=320x180:d=1", "-f", "lavfi", "-i", "color=c=0x8899aa:s=320x180:d=1",
                    "-filter_complex", "[0][1][2]concat=n=3:v=1", "-pix_fmt", "yuv420p", str(yol)],
                   check=True)  # fmt: skip
    kara = kurgu.kara_araliklar(yol)
    assert len(kara) == 1 and 0.9 <= kara[0][0] <= 1.1 and 1.9 <= kara[0][1] <= 2.1
