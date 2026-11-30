"""Render işçi sayısı boş belleğe göre düşer (11-30: 4 işçi + başka projeler belleği bitirdi, render öldürüldü)."""

from pathlib import Path

from otomat.trend import kurgu


def test_bellege_gore_isci():
    assert kurgu.bellege_gore_isci(4, 16.0) == 4
    assert kurgu.bellege_gore_isci(4, 8.5) == 4
    assert kurgu.bellege_gore_isci(4, 6.0) == 2
    assert kurgu.bellege_gore_isci(4, 4.2) == 1
    assert kurgu.bellege_gore_isci(4, 1.0) == 1  # hiç değilse tek işçi
    assert kurgu.bellege_gore_isci(4, None) == 4  # okunamazsa dokunma
    assert kurgu.bellege_gore_isci(1, 30.0) == 1  # yukarı çıkmaz


def test_bos_bellek_okunur():
    bos = kurgu.bos_bellek_gb()
    assert bos is None or 0 < bos < 4096


def test_render_bellek_darsa_az_isciyle_cagirir(tmp_path: Path, monkeypatch):
    cagrilar = []

    def sahte_hf(args, dizin, zaman_asimi):
        cagrilar.append(args)
        Path(args[args.index("-o") + 1]).write_bytes(b"x")
        return type("R", (), {"returncode": 0, "stderr": "", "stdout": ""})()

    monkeypatch.setattr(kurgu, "_hf", sahte_hf)
    monkeypatch.setattr(kurgu, "bos_bellek_gb", lambda: 4.2)
    monkeypatch.setattr(kurgu, "kara_araliklar", lambda v: [])
    kurgu.render(tmp_path, tmp_path / "v.mp4")
    assert cagrilar[0][cagrilar[0].index("-w") + 1] == "1"
