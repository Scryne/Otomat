"""Metin modeli: yalnız Claude (K-51); `claude -p` çıktısının yanıt biçimine çevrilmesi ve limit beklemesi (ağ yok)."""

import json
import subprocess

import pytest

from otomat.trend import llm


def test_claude_model_eslemesi(monkeypatch):
    monkeypatch.delenv("OTOMAT_CLAUDE_MODEL", raising=False)
    assert llm.claude_modeli("kimi-k3") == "claude-opus-5-5"
    assert llm.claude_modeli("glm-5.3") == "claude-sonnet-5-5"
    assert llm.claude_modeli("gemini-4-argon") == "claude-sonnet-5-5"


def _sahte_calistir(ciktilar: list[list[dict]], kayit: list):
    """Her çağrıda sıradaki çıktı listesini döner (son liste tekrar eder)."""

    def calistir(komut, **kw):
        kayit.append((komut, kw))
        cikti = ciktilar[min(len(kayit), len(ciktilar)) - 1]
        return subprocess.CompletedProcess(komut, 0, "\n".join(json.dumps(o) for o in cikti), "")

    return calistir


def test_claude_yaniti_cevrilir(monkeypatch):
    kayit: list = []
    kul = {"input_tokens": 3, "cache_read_input_tokens": 100, "output_tokens": 7}
    cikti = [{"type": "system"}, {"type": "result", "is_error": False, "result": '{"a": 4}', "stop_reason": "end_turn",
                                  "total_cost_usd": 0.01, "usage": kul}]  # fmt: skip
    monkeypatch.setattr(subprocess, "run", _sahte_calistir([cikti], kayit))
    o = llm.Oturum("t")
    assert o.json_sor("sys", "soru", model="kimi-k3", dusun=False) == {"a": 4}
    komut, kw = kayit[0]
    assert komut[komut.index("--model") + 1] == "claude-opus-5-5"
    assert komut[komut.index("--effort") + 1] == "low"
    assert komut[komut.index("--setting-sources") + 1] == ""
    assert komut[komut.index("--system-prompt") + 1] == "sys"
    assert json.loads(kw["input"])["message"]["content"] == "soru"
    assert o.kullanim == [{"model": "claude-opus-5-5", "girdi": 103, "cikti": 7, "usd": 0.01}]


def test_claude_gorsel_blogu_tasinir(monkeypatch):
    kayit: list = []
    cikti = [{"type": "result", "is_error": False, "result": "{}", "usage": {}}]
    monkeypatch.setattr(subprocess, "run", _sahte_calistir([cikti], kayit))
    blok = [{"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": "QUJD"}},
            {"type": "text", "text": "bak"}]  # fmt: skip
    llm.Oturum("t")._istek({"model": "gemini-4-argon", "system": "s", "messages": [{"role": "user", "content": blok}]})
    assert json.loads(kayit[0][1]["input"])["message"]["content"] == blok


LIMIT = [{"type": "result", "is_error": True, "result": "You've hit your 5-hour limit · resets 5am"}]
TAMAM = [{"type": "result", "is_error": False, "result": "tamam", "usage": {"output_tokens": 1}}]


def test_abonelik_limiti_dolunca_bekler_sonra_devam_eder(monkeypatch):
    """K-51: Go'ya düşme yok; limit sıfırlanınca aynı soru Claude'da yeniden sorulur."""
    kayit: list = []
    monkeypatch.setattr(subprocess, "run", _sahte_calistir([LIMIT, LIMIT, TAMAM], kayit))
    uyku: list = []
    monkeypatch.setattr(llm.time, "sleep", uyku.append)
    o = llm.Oturum("t")
    assert o.sor("s", "m", model="kimi-k3") == "tamam"
    assert len(kayit) == 3 and uyku == [llm.LIMIT_BEKLE, llm.LIMIT_BEKLE]
    assert o.limit_toplam == 2 * llm.LIMIT_BEKLE and o.limit_beklenen == 0


def test_limit_uzun_surerse_kosu_duser(monkeypatch):
    """5 saatlik pencere sıfırlanmadıysa haftalık limittir: sonsuz beklenmez, hata yükselir."""
    monkeypatch.setattr(subprocess, "run", _sahte_calistir([LIMIT], []))
    monkeypatch.setattr(llm.time, "sleep", lambda s: None)
    with pytest.raises(llm.LLMHatasi, match="limiti"):
        llm.Oturum("t").sor("s", "m", deneme=1)


def test_asiri_yuk_429_sayilir(monkeypatch):
    cikti = [{"type": "result", "is_error": True, "result": "API Error: 529 overloaded_error"}]  # geçici: bekler
    monkeypatch.setattr(subprocess, "run", _sahte_calistir([cikti], []))
    monkeypatch.setattr(llm.time, "sleep", lambda s: None)
    with pytest.raises(llm.LLMHatasi, match="429"):
        llm.Oturum("t").sor("s", "m", deneme=1)
