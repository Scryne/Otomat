"""Metin modeli arka ucu: Go / Claude seçimi ve `claude -p` çıktısının Go yanıt biçimine çevrilmesi (ağ yok)."""

import json
import subprocess

import pytest

from otomat.trend import llm


def test_arka_ortam_degiskeni_dosyayi_ezer(tmp_path, monkeypatch):
    dosya = tmp_path / "trend_llm.json"
    dosya.write_text(json.dumps({"arka": "claude"}), encoding="utf-8")
    monkeypatch.setattr(llm, "ARKA_DOSYA", dosya)
    monkeypatch.delenv("OTOMAT_LLM_ARKA", raising=False)
    assert llm.arka() == "claude"
    monkeypatch.setenv("OTOMAT_LLM_ARKA", "go")
    assert llm.arka() == "go"


def test_arka_dosya_yoksa_go(tmp_path, monkeypatch):
    monkeypatch.setattr(llm, "ARKA_DOSYA", tmp_path / "yok.json")
    monkeypatch.delenv("OTOMAT_LLM_ARKA", raising=False)
    assert llm.arka() == "go"


def test_claude_model_eslemesi(monkeypatch):
    monkeypatch.delenv("OTOMAT_CLAUDE_MODEL", raising=False)
    assert llm.claude_modeli("kimi-k3") == "claude-opus-5-5"
    assert llm.claude_modeli("glm-5.3") == "claude-sonnet-5-5"
    assert llm.claude_modeli("gemini-4-argon") == "claude-sonnet-5-5"


def _sahte_calistir(cikti: list[dict], kayit: list):
    def calistir(komut, **kw):
        kayit.append((komut, kw))
        return subprocess.CompletedProcess(komut, 0, "\n".join(json.dumps(o) for o in cikti), "")

    return calistir


def test_claude_yaniti_go_bicimine_cevrilir(monkeypatch):
    monkeypatch.setenv("OTOMAT_LLM_ARKA", "claude")
    kayit: list = []
    kul = {"input_tokens": 3, "cache_read_input_tokens": 100, "output_tokens": 7}
    cikti = [{"type": "system"}, {"type": "result", "is_error": False, "result": '{"a": 4}', "stop_reason": "end_turn",
                                  "total_cost_usd": 0.01, "usage": kul}]  # fmt: skip
    monkeypatch.setattr(subprocess, "run", _sahte_calistir(cikti, kayit))
    o = llm.Oturum("t")
    assert o.json_sor("sys", "soru", model="kimi-k3", dusun=False) == {"a": 4}
    komut, kw = kayit[0]
    assert komut[komut.index("--model") + 1] == "claude-opus-5-5"
    assert komut[komut.index("--effort") + 1] == "low"
    assert komut[komut.index("--setting-sources") + 1] == ""
    assert komut[komut.index("--system-prompt") + 1] == "sys"
    assert json.loads(kw["input"])["message"]["content"] == "soru"
    assert o.kullanim == [{"model": "claude-opus-5-5", "girdi": 103, "cikti": 7, "pay": None, "usd": 0.01}]


def test_claude_gorsel_blogu_tasinir(monkeypatch):
    monkeypatch.setenv("OTOMAT_LLM_ARKA", "claude")
    kayit: list = []
    cikti = [{"type": "result", "is_error": False, "result": "{}", "usage": {}}]
    monkeypatch.setattr(subprocess, "run", _sahte_calistir(cikti, kayit))
    blok = [{"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": "QUJD"}},
            {"type": "text", "text": "bak"}]  # fmt: skip
    llm.Oturum("t")._istek({"model": "gemini-4-argon", "system": "s", "messages": [{"role": "user", "content": blok}]})
    assert json.loads(kayit[0][1]["input"])["message"]["content"] == blok


def test_senaryo_arka_ayari(tmp_path, monkeypatch):
    dosya = tmp_path / "trend_llm.json"
    monkeypatch.setattr(llm, "ARKA_DOSYA", dosya)
    monkeypatch.delenv("OTOMAT_LLM_ARKA", raising=False)
    assert llm.senaryo_arka() == "go"
    dosya.write_text(json.dumps({"arka": "go", "senaryo": "claude"}), encoding="utf-8")
    assert llm.arka() == "go" and llm.senaryo_arka() == "claude"


def test_abonelik_limiti_dolunca_goya_duser(monkeypatch):
    monkeypatch.delenv("OTOMAT_LLM_ARKA", raising=False)
    cikti = [{"type": "result", "is_error": True, "result": "You've hit your 5-hour limit · resets 5am"}]
    monkeypatch.setattr(subprocess, "run", _sahte_calistir(cikti, []))
    go_cagri = []

    def akis(self, govde):
        go_cagri.append(govde["model"])
        return {"content": [{"type": "text", "text": "tamam"}], "usage": {}, "stop_reason": "end_turn"}

    monkeypatch.setattr(llm.Oturum, "_akis", akis)
    monkeypatch.setattr(llm.time, "sleep", lambda s: None)
    o = llm.Oturum("t")
    o.zorla = "claude"
    assert o.sor("s", "m", model="kimi-k3") == "tamam"
    assert o.claude_bitti and go_cagri == ["kimi-k3"]
    assert o.sor("s", "m2") == "tamam" and len(go_cagri) == 2  # kalanı doğrudan Go


def test_claude_limit_hatasi_429_sayilir(monkeypatch):
    monkeypatch.setenv("OTOMAT_LLM_ARKA", "claude")
    cikti = [{"type": "result", "is_error": True, "result": "API Error: 529 overloaded_error"}]  # geçici: bekler
    monkeypatch.setattr(subprocess, "run", _sahte_calistir(cikti, []))
    monkeypatch.setattr(llm.time, "sleep", lambda s: None)
    with pytest.raises(llm.LLMHatasi, match="429"):
        llm.Oturum("t").sor("s", "m", deneme=1)
