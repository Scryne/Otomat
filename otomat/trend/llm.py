"""Metin modeli istemcisi: yalnız Claude (`claude -p`, Scryne'ın Claude aboneliği).

Neden: trend ve tarih hattı her koşuda araştırma özeti, senaryo, olgu denetimi, görsel yargısı ve çeviri yazar. 11-30
A/B'de dört kör yargının dördü Claude senaryosunu seçti; 12-06'da Scryne "OpenCode Go'yu kullanmayalım, direkt
Claude'dan yap" dedi (K-51): Go arka ucu ve Go'ya düşme kaldırıldı.

Çağıranlar tarihsel olarak Go model adlarıyla ister; bunlar artık rol etiketidir: `kimi-k3` (iskelet, editör, kanca)
yazım kalitesi için Opus, geri kalanı Sonnet. Abonelik limiti dolarsa oturum limit sıfırlanana kadar bekler (5 saatlik
pencere; en çok LIMIT_BEKLE_EN_COK), sonra aynı soruyu yeniden sorar.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import uuid
from pathlib import Path

VARSAYILAN = "kimi-k3"  # rol etiketi: Opus
CLAUDE_ESLE = {"kimi-k3": "claude-opus-5-5"}
CLAUDE_DIGER = "claude-sonnet-5-5"
CLAUDE_SURE = 1200  # sn; tek çağrı
LIMIT_BEKLE = 20 * 60  # sn; limit dolunca iki deneme arası
LIMIT_BEKLE_EN_COK = 5.5 * 3600  # sn; 5 saatlik pencere sıfırlanmadıysa haftalık limittir, koşu düşer

ABONELIK_LIMITI = re.compile(r"hit your .*limit|usage limit|limit reached|resets \d", re.I)


def claude_modeli(rol: str) -> str:
    if m := os.environ.get("OTOMAT_CLAUDE_MODEL"):
        return m
    return CLAUDE_ESLE.get(rol, CLAUDE_DIGER)


class LLMHatasi(RuntimeError):
    pass


class AbonelikLimiti(LLMHatasi):
    pass


class Oturum:
    """Bir iş (ör. bir video) boyunca kullanım kaydı ve limit beklemesi."""

    def __init__(self, ad: str = ""):
        self.kimlik = f"otomat-{ad or 'trend'}-{uuid.uuid4().hex[:12]}"
        self.kullanim: list[dict] = []
        self.limit_beklenen = 0.0  # sn; şu anki bekleme döneminde (başarılı çağrıda sıfırlanır)
        self.limit_toplam = 0.0  # sn; oturum boyunca limit için beklenen toplam (rapor)

    def sor(self, sistem: str, mesaj: str, model: str = VARSAYILAN, en_cok: int = 8000, sicaklik: float = 0.7,
            deneme: int = 3, dusun: bool = True) -> str:  # fmt: skip
        """dusun=False: düşük efor (uzun yapılandırılmış çıktıda kesilmeyi ve abonelik payını önler). `en_cok` ve
        `sicaklik` CLI'da yok; imza çağıranlar için korunur."""
        govde = {"model": model, "max_tokens": en_cok, "temperature": sicaklik, "system": sistem,
                 "messages": [{"role": "user", "content": mesaj}]}  # fmt: skip
        if not dusun:
            govde["thinking"] = {"type": "disabled"}
        son = None
        for d in range(deneme):
            try:
                r = self._istek(govde)
            except LLMHatasi as e:
                son = e
                print(f"llm {model} deneme {d + 1}: {str(e)[:160]}", flush=True)
                time.sleep(8 * (d + 1) if str(e)[:3] in ("429", "5xx") else 2)
                continue
            metin = "".join(c.get("text", "") for c in r.get("content", []) if c.get("type") == "text").strip()
            if metin:
                return metin
            son = LLMHatasi(f"{model}: boş yanıt (stop={r.get('stop_reason')})")
        raise LLMHatasi(f"model yanıt vermedi: {son}")

    def json_sor(self, sistem: str, mesaj: str, **kw) -> dict | list:
        """Yanıttan JSON çıkarır (```json bloğu ya da ilk { … son }); bozuksa onarım ister, o da bozuksa soruyu bir kez
        baştan sorar (11-26: bölüm yazımında tırnak kaçışı bozuk geldi, tek onarım da düzeltemedi, koşu düştü)."""
        son_hata: ValueError | None = None
        for _ in range(2):
            metin = self.sor(sistem, mesaj, **kw)
            try:
                return json_cikar(metin)
            except ValueError:
                pass
            onar = self.sor("You fix malformed JSON. Return only valid JSON, nothing else.",
                            f"Fix this into valid JSON with the same content:\n\n{metin}", model=kw.get("model", VARSAYILAN),
                            en_cok=kw.get("en_cok", 8000), sicaklik=0.0, dusun=False)  # fmt: skip
            try:
                return json_cikar(onar)
            except ValueError as e:
                son_hata = e
        raise LLMHatasi(f"geçerli JSON alınamadı: {son_hata}")

    def _istek(self, govde: dict, toplam_sure: float = CLAUDE_SURE) -> dict:
        """Tek istek; abonelik limiti dolduysa sıfırlanmasını bekler (11-30: 5 saatlik limit koşuyu stok aşamasında
        düşürmüştü; eskiden Go'ya geçilirdi, K-51'den beri beklenir). Görsel blokları (eleştirmen, görsel seçici)
        olduğu gibi taşınır."""
        while True:
            try:
                r = self._claude(govde, sure=max(toplam_sure, 300))
                self.limit_beklenen = (
                    0.0  # tavan tek bekleme dönemi içindir (12-10 belgesel: iki ayrı 5 sa penceresinin
                )
                break  # beklemesi toplanıp koşu sıfırlanmadan 1 dk önce düştü)
            except AbonelikLimiti as e:
                if self.limit_beklenen >= LIMIT_BEKLE_EN_COK:
                    raise LLMHatasi(f"Claude limiti {self.limit_beklenen / 3600:.1f} sa sonra da dolu: {e}") from None
                print(f"llm: Claude abonelik limiti dolu, {LIMIT_BEKLE // 60} dk bekleniyor ({e})", flush=True)
                time.sleep(LIMIT_BEKLE)
                self.limit_beklenen += LIMIT_BEKLE
                self.limit_toplam += LIMIT_BEKLE
        u = r["usage"]
        self.kullanim.append({"model": r["model"], "girdi": u["input_tokens"], "cikti": u["output_tokens"],
                              "usd": u["usd"]})  # fmt: skip
        return r

    def _claude(self, govde: dict, sure: float = CLAUDE_SURE) -> dict:
        """`claude -p` ile tek tur: araç yok, ayar kaynağı yok (CLAUDE.md, hook, MCP yüklenmez), oturum diske yazılmaz.
        İleti stream-json ile gider, böylece görsel blokları olduğu gibi taşınır. `thinking: disabled` düşük efor olur.
        Dönüş: {"content": [{"type": "text", "text"}], "model", "usage", "stop_reason"}."""
        model = claude_modeli(govde["model"])
        icerik = govde["messages"][-1]["content"]
        satir = json.dumps({"type": "user", "message": {"role": "user", "content": icerik}})
        efor = "low" if govde.get("thinking", {}).get("type") == "disabled" else "high"
        cli = shutil.which("claude") or str(
            Path.home() / ".local" / "bin" / "claude.exe"
        )  # görevde PATH eksik olabilir
        komut = [cli, "-p", "--model", model, "--effort", efor, "--setting-sources", "", "--tools", "",
                 "--strict-mcp-config", "--no-session-persistence", "--input-format", "stream-json",
                 "--output-format", "stream-json", "--verbose", "--system-prompt", govde.get("system") or ""]  # fmt: skip
        bas = time.time()
        with tempfile.TemporaryDirectory(prefix="otomat-claude-") as notr:  # proje kökünden değil: CLAUDE.md aranmasın
            try:
                p = subprocess.run(komut, input=satir + "\n", capture_output=True, text=True, encoding="utf-8",
                                   errors="replace", timeout=sure, cwd=notr)  # fmt: skip
            except subprocess.TimeoutExpired:
                raise LLMHatasi(f"5xx bağlantı: claude {sure:.0f} sn'de yanıt vermedi") from None
            except FileNotFoundError:
                raise LLMHatasi("claude CLI bulunamadı (PATH)") from None
        sonuc = None
        for ham in p.stdout.splitlines():
            try:
                o = json.loads(ham)
            except ValueError:
                continue
            if o.get("type") == "result":
                sonuc = o
        if sonuc is None or sonuc.get("is_error"):
            neden = str((sonuc or {}).get("result") or p.stderr[-300:] or f"çıkış {p.returncode}")
            if ABONELIK_LIMITI.search(neden):
                raise AbonelikLimiti(neden[:300])
            on = "429" if re.search(r"limit|overload|rate", neden, re.I) else "5xx"  # geçici: beklenip yeniden denenir
            raise LLMHatasi(f"{on} claude: {neden[:300]}")
        u = sonuc.get("usage") or {}
        girdi = sum(u.get(k) or 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        print(f"llm {model}: {u.get('output_tokens')} token, {time.time() - bas:.0f} sn, "
              f"{sonuc.get('stop_reason')}, ${sonuc.get('total_cost_usd')}", flush=True)  # fmt: skip
        return {"content": [{"type": "text", "text": sonuc.get("result") or ""}], "model": model,
                "usage": {"input_tokens": girdi, "output_tokens": u.get("output_tokens"),
                          "usd": sonuc.get("total_cost_usd")}, "stop_reason": sonuc.get("stop_reason")}  # fmt: skip


def json_cikar(metin: str) -> dict | list:
    if m := re.search(r"```(?:json)?\s*(.+?)```", metin, re.S):
        metin = m.group(1)
    bas = min([i for i in (metin.find("{"), metin.find("[")) if i >= 0], default=-1)
    if bas < 0:
        raise ValueError("JSON yok")
    son = max(metin.rfind("}"), metin.rfind("]"))
    return json.loads(metin[bas : son + 1])
