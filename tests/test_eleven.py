"""ElevenLabs anlatıcı: istek gövdesi, önceki istek zinciri, PCM → WAV, 429 yeniden deneme, anahtarsız Ming'e dönüş."""

import io
import json
import urllib.error

import numpy as np
import pytest

from otomat.film import anlatim, eleven
from otomat.trend import zamanla


class _Yanit:
    def __init__(self, govde: bytes, kimlik: str):
        self._g, self.headers = govde, {"request-id": kimlik}

    def read(self):
        return self._g

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def _pcm(sn: float) -> bytes:
    return (np.sin(np.linspace(0, 400, int(24000 * sn))) * 8000).astype("<i2").tobytes()


def test_uret_zincir_ve_wav(tmp_path, monkeypatch):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "x")
    giden = []

    def ac(istek, timeout=0):
        giden.append((istek.full_url, json.loads(istek.data), istek.headers))
        return _Yanit(_pcm(1.0), f"r{len(giden)}")

    monkeypatch.setattr(eleven.urllib.request, "urlopen", ac)
    isler = [{"metin": f"Cümle {i}.", "hedef": str(tmp_path / f"p{i}.wav")} for i in range(5)]
    eleven.uret(isler, "SES1")
    assert "SES1" in giden[0][0] and "pcm_24000" in giden[0][0]
    assert giden[0][1]["model_id"] == "eleven_v4" and "previous_request_ids" not in giden[0][1]
    assert giden[4][1]["previous_request_ids"] == ["r2", "r3", "r4"]  # en çok 3
    x = anlatim.wav_oku(tmp_path / "p0.wav")
    assert abs(len(x) / anlatim.SR - 1.0) < 0.01


def test_uret_429_bekler_ve_surer(tmp_path, monkeypatch):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "x")
    monkeypatch.setattr(eleven.time, "sleep", lambda s: None)
    sayac = {"n": 0}

    def ac(istek, timeout=0):
        sayac["n"] += 1
        if sayac["n"] == 1:
            raise urllib.error.HTTPError(istek.full_url, 429, "çok", {}, io.BytesIO(b"rate"))
        return _Yanit(_pcm(0.5), "r")

    monkeypatch.setattr(eleven.urllib.request, "urlopen", ac)
    eleven.uret([{"metin": "a.", "hedef": str(tmp_path / "a.wav")}], "S")
    assert sayac["n"] == 2 and (tmp_path / "a.wav").exists()


def test_uret_401_hemen_duser(tmp_path, monkeypatch):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "x")

    def ac(istek, timeout=0):
        raise urllib.error.HTTPError(istek.full_url, 401, "yetki", {}, io.BytesIO(b"invalid key"))

    monkeypatch.setattr(eleven.urllib.request, "urlopen", ac)
    with pytest.raises(eleven.ElevenHatasi, match="401"):
        eleven.uret([{"metin": "a.", "hedef": str(tmp_path / "a.wav")}], "S")


def test_anlatici_secimi(tmp_path, monkeypatch):
    ayar = tmp_path / "trend_ses.json"
    monkeypatch.setattr(zamanla, "SES_AYAR", ayar)
    monkeypatch.setattr(eleven, "SIR", tmp_path / "yok.json")
    monkeypatch.delenv("ELEVENLABS_API_KEY", raising=False)
    assert zamanla.anlatici() == ("ming", "UK_George")  # ayar yok
    ayar.write_text(json.dumps({"motor": "eleven", "ses": "V1"}), encoding="utf-8")
    assert zamanla.anlatici() == ("ming", "UK_George")  # anahtar yok: Ming'e döner
    monkeypatch.setenv("ELEVENLABS_API_KEY", "x")
    assert zamanla.anlatici() == ("eleven", "V1")
