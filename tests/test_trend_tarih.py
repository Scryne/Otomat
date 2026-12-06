"""Tarih kanalı (K-52): profil seçimi, havuz süzgeci, aday çekimi ve editör çıktısının denetimi (ağ yok)."""

import json

import pytest

from otomat.trend import profil, tarih


def test_profil_ortamdan_secilir(monkeypatch):
    monkeypatch.delenv("OTOMAT_TREND_KANAL", raising=False)
    assert profil.aktif().id == "trend"
    monkeypatch.setenv("OTOMAT_TREND_KANAL", "tarih")
    p = profil.aktif()
    assert p.konu == "havuz" and not p.haber and p.taze_saat is None
    assert p.calisma.name == "tarih" and p.token.name == "token_tarih.json"
    assert p.token_degiskeni == "YT_TOKEN_JSON_TARIH"
    monkeypatch.setenv("OTOMAT_TREND_KANAL", "yok")
    with pytest.raises(ValueError):
        profil.aktif()


def test_trend_yollari_degismedi():
    """Profil öncesi sabit yollar: eski işler, geçmiş ve token aynı yerde kalmalı."""
    p = profil.PROFILLER["trend"]
    assert (p.calisma.name, p.gecmis.name, p.token.name) == ("trend", "trend_gecmis.json", "token_trend.json")
    assert p.ad == "Why It's Everywhere" and p.taze_saat == 48


def test_senaryo_istemi_kanala_uyar(monkeypatch):
    from otomat.trend import senaryo

    monkeypatch.setenv("OTOMAT_TREND_KANAL", "trend")
    assert senaryo.kanala(senaryo.SISTEM_ISKELET) == senaryo.SISTEM_ISKELET
    monkeypatch.setenv("OTOMAT_TREND_KANAL", "tarih")
    t = senaryo.kanala(senaryo.SISTEM_ISKELET)
    assert profil.TREND_GIRIS not in t and "strangest TRUE events" in t and "trending thing" not in t
    assert "trending thing" not in senaryo.kanala(senaryo.SISTEM_KANCA)


def test_donem_kurali_yalniz_tarihte(monkeypatch):
    """12-06 Norton: 1859 gazetesine modern yazıcı, 1860'lara Golden Gate seçildi; kural yalnız tarih kanalına girer."""
    from otomat.trend import gorsel_secici, stok

    monkeypatch.setenv("OTOMAT_TREND_KANAL", "trend")
    assert profil.donemli(stok.SISTEM_GORUNTU) == stok.SISTEM_GORUNTU
    assert profil.donemli(gorsel_secici.SISTEM, gorsel=True) == gorsel_secici.SISTEM
    monkeypatch.setenv("OTOMAT_TREND_KANAL", "tarih")
    assert "timeless" in profil.donemli(stok.SISTEM_SEC) and "aircraft" in profil.donemli(stok.SISTEM_ADAY)
    g = profil.donemli(gorsel_secici.SISTEM, gorsel=True)
    assert "aircraft parts" in g and "timeless" not in g


def _h(baslik, bolum="History", hikaye=0.8, hassas=0.1, siyaset=0.1, bayt=30_000):
    return {"baslik": baslik, "bolum": bolum, "tanim": "t", "bayt": bayt,
            "ts": {"hikaye": hikaye, "hassas": hassas, "siyaset": siyaset}}  # fmt: skip


def test_havuz_suzgeci():
    assert tarih.uygun(_h("a"))
    assert not tarih.uygun(_h("spor", bolum="Sports"))  # Arena Lore'un
    assert not tarih.uygun(_h("kavram", hikaye=0.3))
    assert not tarih.uygun(_h("hassas", hassas=0.6))
    assert not tarih.uygun(_h("siyaset", siyaset=0.7))


def test_adaylar_islenmisi_atlar_ve_tekrarsiz():
    havuz = [_h(f"k{i}") for i in range(30)]
    a = tarih.adaylar(havuz, {"k0", "k1"}, n=24, tohum=1)
    basliklar = [h["baslik"] for h in a]
    assert len(a) == 24 and len(set(basliklar)) == 24 and not {"k0", "k1"} & set(basliklar)
    assert tarih.adaylar(havuz, {h["baslik"] for h in havuz}) == []


class _Oturum:
    def __init__(self, yanit):
        self.yanit = yanit
        self.mesaj = ""

    def json_sor(self, sistem, mesaj, **kw):
        self.mesaj = mesaj
        return self.yanit


def _havuz_yaz(tmp_path, monkeypatch, havuz):
    p = profil.Profil("tarih", "T", "havuz", False, None, "", "", "#000000")
    monkeypatch.setitem(profil.PROFILLER, "tarih", p)
    monkeypatch.setattr(profil, "KOK", tmp_path)
    monkeypatch.setattr(profil.Profil, "havuz", property(lambda self: tmp_path / "havuz.json"))
    monkeypatch.setattr(profil.Profil, "calisma", property(lambda self: tmp_path / "calisma"))
    (tmp_path / "havuz.json").write_text(json.dumps(havuz), encoding="utf-8")


def test_sec_aday_disi_basligi_eler(tmp_path, monkeypatch):
    _havuz_yaz(tmp_path, monkeypatch, [_h("Mathias Rust"), _h("Mary Toft")])
    o = _Oturum({"secim": {"wiki_baslik": "Uydurma Makale"},
                 "yedekler": [{"wiki_baslik": "Mary Toft", "hikaye": "Toft"}, "bozuk"]})  # fmt: skip
    s = tarih.sec(o, [])
    assert s["secim"]["wiki_baslik"] == "Mary Toft" and s["yedekler"] == []
    assert "Mathias Rust" in o.mesaj


def test_sec_islenmis_konuyu_yeniden_sunmaz(tmp_path, monkeypatch):
    _havuz_yaz(tmp_path, monkeypatch, [_h("Mathias Rust"), _h("Mary Toft")])
    eski = tmp_path / "calisma" / "2026-12-01-is"
    eski.mkdir(parents=True)
    (eski / "secim.json").write_text(json.dumps({"secim": {"wiki_baslik": "Mathias Rust"}}), encoding="utf-8")
    o = _Oturum({"secim": {"wiki_baslik": "Mary Toft"}})
    tarih.sec(o, [])
    assert "Mathias Rust" not in o.mesaj


def test_sec_hicbiri_gecerli_degilse_hata(tmp_path, monkeypatch):
    _havuz_yaz(tmp_path, monkeypatch, [_h("Mary Toft")])
    with pytest.raises(RuntimeError, match="aday dışı"):
        tarih.sec(_Oturum({"secim": {"wiki_baslik": "Yok"}}), [])
