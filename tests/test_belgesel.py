"""Uzun belgesel (K-53, profil `belgesel`): senaryo ölçüleri, kaynak alt kümesi, parçalı render planı, anlatı ritmi."""

import numpy as np
import pytest

from otomat.film import anlatim
from otomat.trend import belgesel, profil, senaryo


@pytest.fixture
def uzun(monkeypatch):
    monkeypatch.setenv("OTOMAT_TREND_KANAL", "belgesel")


def test_profil_hesabi_tarihin():
    p = profil.PROFILLER["belgesel"]
    assert p.uzun and p.ad == "Odd Chapters"
    assert p.token.name == "token_tarih.json" and p.marka.parent.name == "tarih"
    assert p.calisma.name == "belgesel"  # iş klasörü ayrı


def test_kelime_hedefi_uzun(uzun):
    assert senaryo.kelime_hedefi(200) == senaryo.UZUN_KELIME
    alt, ust = senaryo.kelime_hedefi(30)  # havuz dar: üst sınır havuzla iner ama 2500'ün altına değil
    assert ust == 2500 and alt < ust


def test_kelime_hedefi_kisa_degismedi(monkeypatch):
    monkeypatch.setenv("OTOMAT_TREND_KANAL", "tarih")
    assert senaryo.kelime_hedefi(100) == (878, 1350)


def test_uzun_istem_bolum_sayisi(uzun):
    s = senaryo.iskelet_sistemi(4700)
    assert "(6-8 chapters;" in s and "7. 6-8 chapters" in s and '"01".."08"' in s
    assert "3-5 chapters" not in s


def test_yapi_kapisi_uzun_kesit_istemez(uzun):
    sahneler = [{"tur": "foto", "anlatim": "word " * 20, "gorsel": "G1"}] * 3
    hata = senaryo.yapi_kapisi({"tez": "x", "sahneler": sahneler, "kesitler": []}, 100)
    assert not any("kesit" in h for h in hata)
    assert any("bölüm kartı 0 (6-8)" in h for h in hata)


def test_kaynak_alt():
    paket = "[W1] giriş\nmetin\n[W2] ikinci\n[A1] bir\n[A2] iki\n"
    assert senaryo.kaynak_alt(paket, ["A2"]) == "[W1] giriş\nmetin\n[A2] iki\n"
    assert senaryo.kaynak_alt(paket, ["Z9"]) == paket  # tanınmayan kimlik: tam paket
    assert senaryo.kaynak_alt(paket, None) == paket


def test_bolum_araliklari():
    s = [{"tur": t} for t in ("foto", "ifade", "bolum", "foto", "bolum", "foto", "kapanis")]
    assert senaryo.bolum_araliklari(s) == [(0, 2), (2, 4), (4, 7)]


def _plan():
    sahneler, t = [], 0.0
    turler = ["foto"] * 20 + ["bolum"] + ["foto"] * 25 + ["bolum"] + ["foto"] * 3 + ["bolum"] + ["foto"] * 20
    for i, tur in enumerate(turler):
        sahneler.append({"id": f"s{i + 1:02d}", "tur": tur, "bas": round(t, 3), "sure": 6.017})
        t += 6.017
    return {"sure": round(t + 2.6, 3), "sahneler": sahneler}


def test_parca_sinirlari_kisa_parca_birlesir():
    plan = _plan()
    p = belgesel.parca_sinirlari(plan)
    assert p[0] == (0, 20)
    assert (21 + 25, 46 + 4) not in p  # 4 sahnelik (~24 sn) bölüm öncekine katıldı
    assert p[-1][1] == len(plan["sahneler"])
    assert all(b == c for (_, b), (c, _) in zip(p, p[1:], strict=False))


def test_parca_plani_kare_izgarasi():
    plan = _plan()
    toplam = 0.0
    for a, b in belgesel.parca_sinirlari(plan):
        pp, t0, sure = belgesel.parca_plani(plan, a, b)
        assert abs(t0 * 30 - round(t0 * 30)) < 1e-6 and abs(sure * 30 - round(sure * 30)) < 0.02
        assert pp["sahneler"][0]["bas"] == 0.0
        son = pp["sahneler"][-1]
        assert abs(son["bas"] + son["sure"] - sure) < 1e-3
        toplam += sure
    assert abs(toplam - plan["sure"]) < 1 / 30


def test_anlati_arasi_yapisi():
    uzun_cumle = "This sentence keeps going for quite a while before it finally ends."
    assert 1.8 <= anlatim.anlati_arasi("End of chapter.", "Next", "bolum") <= 2.3
    assert anlatim.anlati_arasi("and the ash kept falling,", "burying everything", "sahne") < 0.45
    assert anlatim.anlati_arasi("Why would they?", "Vesuvius is green.") >= 0.75
    assert 0.48 <= anlatim.anlati_arasi(uzun_cumle, "Another one follows here.") <= 0.76
    assert anlatim.anlati_arasi(uzun_cumle, "But then.") > anlatim.anlati_arasi(uzun_cumle, "Then", "cumle") - 0.5


def test_oda_tonu_sessiz_ama_sifir_degil():
    x = anlatim.oda_tonu(24000, -58.0)
    assert 0 < np.abs(x).max() <= 10 ** (-58 / 20) + 1e-6


def test_uzun_gorsel_araligi(uzun):
    s = [{"tur": "foto", "anlatim": "x", "gorsel": f"G{i + 1}"} for i in range(40)]
    s[20]["gorsel"] = "G10"  # G10 10 sahne önce kullanıldı: uzun belgeselde yakın tekrar
    assert "G10" in senaryo.yakin_gorseller(s, 20, sonra=False)
    senaryo.yapi_onar({"sahneler": s}, 60)
    assert s[20]["gorsel"] != "G10"
    assert senaryo.gorsel_tavani() == 4


def test_kisa_gorsel_araligi_komsu(monkeypatch):
    monkeypatch.setenv("OTOMAT_TREND_KANAL", "trend")
    s = [{"gorsel": f"G{i}"} for i in range(5)]
    assert senaryo.yakin_gorseller(s, 2) == {"G1", "G3"}


def test_muzik_bol():
    from otomat.trend import uretim

    b = uretim.muzik_bol([{"bas": 0.0, "son": 65.0, "ruh": "merak"}, {"bas": 65.0, "son": 365.0, "ruh": "dram"}])
    assert [x["ruh"] for x in b] == ["merak", "dram", "dram"]
    assert all(x["son"] - x["bas"] <= 150.0 + 1e-6 for x in b) and b[-1]["son"] == 365.0
    assert all(abs(x["son"] - y["bas"]) < 1e-6 for x, y in zip(b, b[1:], strict=False))


def test_sahne_gorsel_hedef_ve_kucuk_url():
    from otomat.trend import kaynak, sahne_gorsel

    s = [{"tur": "foto", "gorsel_uyum": 2}, {"tur": "foto", "gorsel_uyum": 0}, {"tur": "bolum"},
         {"tur": "foto", "klip": {"id": 1}}, {"tur": "ifade", "gorsel_uyum": 1}, {"tur": "harita"}]  # fmt: skip
    assert sahne_gorsel.hedef_sahneler(s) == [1, 4]
    g = kaynak.Gorsel("File:A.jpg", "https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/A.jpg/1920px-A.jpg",
                      3000, 2000, "image/jpeg", "CC0", "x", "Photo", "p")  # fmt: skip
    assert sahne_gorsel.kucuk_url(g).endswith("/330px-A.jpg")
    g.url = "https://upload.wikimedia.org/wikipedia/commons/0/05/B_c.jpg?utm_source=x"
    assert (
        sahne_gorsel.kucuk_url(g) == "https://upload.wikimedia.org/wikipedia/commons/thumb/0/05/B_c.jpg/330px-B_c.jpg"
    )


def test_gecici_alan_sureye_gore(tmp_path):
    import json

    from otomat.trend import kurgu

    (tmp_path / "plan.json").write_text(json.dumps({"sure": 240.0}), encoding="utf-8")
    assert 10 * 1024**3 < kurgu.gecici_alan(tmp_path) < 13 * 1024**3
    assert kurgu.gecici_alan(tmp_path / "yok") == 20 * 1024**3
