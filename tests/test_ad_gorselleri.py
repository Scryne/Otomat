"""Anlatımda adı geçen ama havuzda olmayan eserin sayfa görseli (11-30 Archaic smile: Sarcophagus of the Spouses)."""

import json
from pathlib import Path

from otomat.trend import kaynak, senaryo, uretim
from otomat.trend.kaynak import Gorsel


def _sen(*metinler: str) -> dict:
    return {"sahneler": [{"anlatim": m} for m in metinler]}


def test_anlatim_adlari_cok_sozcuklu_ozel_adlar():
    sen = _sen(
        "In the necropolis at Cerveteri there was the Sarcophagus of the Spouses.",
        "Alongside Kroisos, one famous example is the Peplos Kore, a kore being a statue.",
        "If Neer is right, Richard Neer's theory holds. So What changed? alongside it, so be it.",
        "The Archaic smile appears again on the Peplos Kore.",
    )
    adlar = uretim.anlatim_adlari(sen, konu="Archaic smile")
    assert adlar[0] == "Peplos Kore"  # iki kez geçti
    assert "Sarcophagus of the Spouses" in adlar and "Richard Neer" in adlar
    assert not any(a.startswith(("Alongside", "If ", "So ")) for a in adlar)  # cümle başı sıradan sözcük düşer
    assert "Archaic smile" not in adlar and "The Archaic" not in adlar


def test_sayfa_gorseli_ayristir_yonlendirmeyi_geri_baglar():
    yanit = {"query": {
        "normalized": [{"from": "peplos Kore", "to": "Peplos Kore"}],
        "redirects": [{"from": "Sarcophagus of the Spouses", "to": "Sarcofago degli Sposi"}],
        "pages": [
            {"title": "Sarcofago degli Sposi", "pageimage": "Sarcophagus_of_the_Spouses.jpg"},
            {"title": "Peplos Kore", "pageimage": "Peplos_kore.jpg"},
            {"title": "Richard Neer"},  # görselsiz
            {"title": "Mercury", "pageimage": "x.jpg", "pageprops": {"disambiguation": ""}},
            {"title": "Yok Boyle", "missing": True},
        ]}}  # fmt: skip
    assert kaynak.sayfa_gorseli_ayristir(json.dumps(yanit)) == {
        "Sarcophagus of the Spouses": "File:Sarcophagus of the Spouses.jpg",
        "peplos Kore": "File:Peplos kore.jpg",
    }


def _g(dosya: str, genislik: int = 2000) -> Gorsel:
    return Gorsel(dosya=dosya, url="u", genislik=genislik, yukseklik=1500, mime="image/jpeg", lisans="CC BY-SA 4.0",
                  yazar="x", kredi_satiri="Photo: x / CC BY-SA 4.0", sayfa="s")  # fmt: skip


def test_ad_gorselleri_havuz_sonuna_eklenir_bir_kez(tmp_path: Path, monkeypatch):
    kay = {"gorseller": [{"dosya": "File:Peplos Kore Acropolis.jpg"}, {"dosya": "File:Kroisos Kouros 01.JPG"}]}
    sen = _sen("The Peplos Kore stands by Kroisos Kouros.", "Then the Sarcophagus of the Spouses and Asia Minor.",
               "Small Thing appears.")  # fmt: skip
    istenen = []
    sayfa = {"Sarcophagus of the Spouses": "File:Sarco.jpg", "Asia Minor": "File:Kucuk.jpg",
             "Small Thing": "File:Sarco.jpg"}  # fmt: skip
    monkeypatch.setattr(kaynak, "sayfa_gorselleri", lambda b: istenen.extend(b) or sayfa)
    monkeypatch.setattr(kaynak, "commons_dosyalar", lambda f: [_g("File:Sarco.jpg"), _g("File:Kucuk.jpg", 400)])
    monkeypatch.setattr(kaynak, "gorsel_indir", lambda g, d: d / Path(g.dosya).name)
    eklenen = uretim.ad_gorselleri_ekle(tmp_path, sen, kay)
    assert "Peplos Kore" not in istenen and "Kroisos Kouros" not in istenen  # havuzda var: sorulmaz
    assert eklenen == ["Sarcophagus of the Spouses → File:Sarco.jpg"]  # küçük görsel elenir, aynı dosya bir kez
    assert len(kay["gorseller"]) == 3 and kay["gorseller"][2]["ad"] == "Sarcophagus of the Spouses"
    assert kay["gorseller"][0]["dosya"] == "File:Peplos Kore Acropolis.jpg"  # G numaraları kaymaz
    assert json.loads((tmp_path / "kaynak.json").read_text(encoding="utf-8"))["ad_gorselleri"] == eklenen
    monkeypatch.setattr(kaynak, "sayfa_gorselleri", lambda b: 1 / 0)
    assert uretim.ad_gorselleri_ekle(tmp_path, sen, kay) == eklenen  # kayıtlı: ağa çıkmaz


def test_ad_gorselleri_ag_dusunce_havuz_kalir(tmp_path: Path, monkeypatch):
    kay = {"gorseller": [{"dosya": "File:A.jpg"}]}
    monkeypatch.setattr(kaynak, "sayfa_gorselleri", lambda b: (_ for _ in ()).throw(kaynak.KaynakHatasi("503")))
    assert uretim.ad_gorselleri_ekle(tmp_path, _sen("The Sarcophagus of the Spouses."), kay) == []
    assert kay == {"gorseller": [{"dosya": "File:A.jpg"}]}


def test_gorsel_listesi_sayfa_gorselinin_adini_yazar():
    metin = senaryo.gorsel_listesi([_g("File:A b.jpg"), _g("File:Sarcofago.jpg")], {1: "Sarcophagus of the Spouses"})
    assert "G1: A b (landscape)" in metin
    assert "G2: Sarcophagus of the Spouses (Wikipedia lead image: Sarcofago) (landscape)" in metin
