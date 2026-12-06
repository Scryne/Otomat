"""Tarih kanalının (profil `tarih`, K-52) konu seçimi: sabit havuz + Claude editör.

Havuz Inkwell'in (Earth, K-15…K-19) Wikipedia "Unusual articles" listesinden gelir; o liste TypeSafe ile zaten
süzülmüştü (`ts.hikaye` hikâye mi, `hassas`, `siyaset`). Inkwell'i konu değil biçim batırdı (YZ suluboya, 37 sn, zayıf
senaryo modeli; araştırma 17): aynı konular bu motorda gerçek arşiv fotoğrafı ve Claude senaryosuyla anlatılır. Spor
Arena Lore'un.
Belgesel 6-9 dk sürer, kısa makale yetmez: makale uzunluğu (bayt) havuz kurulurken ölçülür.

    uv run python -m otomat.trend.tarih havuz     # havuzu kurar/yeniler (kanallar/tarih/havuz.json)
"""

from __future__ import annotations

import json
import random
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

from otomat.trend import profil
from otomat.trend.llm import Oturum

KAYNAK_HAVUZ = profil.KOK / "kanallar" / "earth" / "havuz.json"
BOLUMLER = {"History", "Military", "Society, economy and law", "Science", "Technology, inventions and products",
            "Folklore"}  # fmt: skip
EN_AZ_BAYT = 12_000  # ~2.000 kelime: 6+ dakikalık anlatım için en az bu kadar kaynak metin
ADAY_SAYISI = 24
UA = "otomat-tarih/1.0 (documentary research bot)"


def uygun(h: dict) -> bool:
    t = h.get("ts") or {}
    return (h.get("bolum") in BOLUMLER and t.get("hikaye", 0) >= 0.5 and t.get("hassas", 1) < 0.5
            and t.get("siyaset", 1) < 0.5)  # fmt: skip


def _boyutlar(basliklar: list[str]) -> dict[str, int]:
    """Makale uzunlukları (bayt), 50'lik parçalarla; yönlendirme hedefinin uzunluğu istenen başlığa yazılır."""
    out: dict[str, int] = {}
    for i in range(0, len(basliklar), 50):
        parca = basliklar[i : i + 50]
        q = urllib.parse.urlencode({"action": "query", "prop": "info", "redirects": 1, "format": "json",
                                    "formatversion": 2, "titles": "|".join(parca)})  # fmt: skip
        istek = urllib.request.Request(f"https://en.wikipedia.org/w/api.php?{q}", headers={"User-Agent": UA})
        for d in range(5):
            try:
                with urllib.request.urlopen(istek, timeout=60) as y:
                    veri = json.load(y)["query"]
                break
            except urllib.error.HTTPError as e:
                if e.code != 429 or d == 4:
                    raise
                time.sleep(10 * (d + 1))
        hedef = {n["from"]: n["to"] for n in veri.get("normalized", []) + veri.get("redirects", [])}
        uzunluk = {p["title"]: p.get("length", 0) for p in veri.get("pages", []) if not p.get("missing")}
        for b in parca:
            t = b
            while t in hedef and hedef[t] != t:
                t = hedef[t]
            out[b] = uzunluk.get(t, 0)
        time.sleep(1.5)
    return out


def havuz_kur() -> list[dict]:
    kaynak = json.loads(KAYNAK_HAVUZ.read_text(encoding="utf-8"))
    secilen, gorulen = [], set()
    for h in kaynak:
        if uygun(h) and h["baslik"] not in gorulen:  # bazı makaleler iki bölümde listeli
            gorulen.add(h["baslik"])
            secilen.append(h)
    boy = _boyutlar([h["baslik"] for h in secilen])
    havuz = [{**h, "bayt": boy.get(h["baslik"], 0)} for h in secilen if boy.get(h["baslik"], 0) >= EN_AZ_BAYT]
    havuz.sort(key=lambda h: -h["bayt"])
    yol = profil.PROFILLER["tarih"].havuz
    yol.parent.mkdir(parents=True, exist_ok=True)
    yol.write_text(json.dumps(havuz, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"tarih havuzu: {len(havuz)} konu ({len(secilen)} uygun, {EN_AZ_BAYT} bayt altı elendi) → {yol}")
    return havuz


def islenenler() -> set[str]:
    """Daha önce seçilmiş Wikipedia başlıkları (her işin secim.json'u; yedek değil, asıl seçim)."""
    out = set()
    for y in profil.PROFILLER["tarih"].calisma.glob("*/secim.json"):
        try:
            out.add(json.loads(y.read_text(encoding="utf-8"))["secim"]["wiki_baslik"])
        except (OSError, ValueError, KeyError):
            continue
    return out


def adaylar(havuz: list[dict], islenen: set[str], n: int = ADAY_SAYISI, tohum: int | None = None) -> list[dict]:
    """İşlenmemiş konulardan `n` aday: hikâye puanı ve makale uzunluğuyla ağırlıklı rastgele (her gün başka küme,
    havuzun dibi de gün yüzü görür)."""
    kalan = [h for h in havuz if h["baslik"] not in islenen]
    r = random.Random(tohum)
    agirlik = [h["ts"]["hikaye"] + min(h["bayt"] / 60_000, 1.0) * 0.5 for h in kalan]
    secilen: list[dict] = []
    while kalan and len(secilen) < n:
        i = r.choices(range(len(kalan)), weights=agirlik)[0]
        secilen.append(kalan.pop(i))
        agirlik.pop(i)
    return secilen


SISTEM_EDITOR = """You are the editor-in-chief of a YouTube documentary channel about the strangest TRUE events in
history (global, English, general curious audience; narrated 6-9 minute videos built on archive photos, maps and
documents, plus three Shorts cut from each video). You get candidate stories from Wikipedia's "Unusual articles" list,
each with the list's one-line teaser and the article length.

Pick the ONE story that will make the best video. Criteria, in order:
1. HOOK: one strange, specific, true detail that makes a stranger stop scrolling and think "wait, that really
   happened?" (a number, an absurd decision, an impossible coincidence). Our Shorts only spread when the first line
   carries such a detail.
2. A STORY, not a topic: real people who want something, events in order, a turn and an outcome. Skip concepts, lists,
   places described without events, and things that are odd only because of their name.
3. PICTURES: the story happened where photos, paintings, engravings, maps, newspapers or documents exist on Wikimedia
   Commons (most events after ~1850 and famous earlier ones). A story with no pictures becomes minutes of empty
   landscape.
4. Advertiser-friendly: no graphic violence or gore as the point of the story, nothing sexual, no recent tragedy.
5. Broad appeal for people who never heard of it; vary era and type compared with the RECENTLY COVERED list.

Then give the angle: one sentence thesis that makes the video more than a Wikipedia readout.
Return ONLY JSON: {"secim": {"hikaye": short story name, "wiki_baslik": the candidate's exact title, "ilgili": [up to 3
exact titles of other English Wikipedia articles about the same people or event that you are sure exist], "neden": the
hook detail (1-2 sentences), "aci": the thesis, "gorsel_aramalari": [4-8 short Wikimedia Commons search queries for
real pictures of the people, places, objects and documents]}, "yedekler": [3 more stories from the candidates, same
fields; the pipeline falls back to them when a story has too few free pictures]}"""


def sec(oturum: Oturum, gecmis: list[str], model: str = "kimi-k3") -> dict:
    havuz = json.loads(profil.PROFILLER["tarih"].havuz.read_text(encoding="utf-8"))
    aday = adaylar(havuz, islenenler())
    if not aday:
        raise RuntimeError("tarih havuzu bitti: `python -m otomat.trend.tarih havuz` ya da yeni kaynak")
    sade = [{"wiki_baslik": h["baslik"], "teaser": h["tanim"], "bolum": h["bolum"], "bayt": h["bayt"]} for h in aday]
    mesaj = (f"RECENTLY COVERED: {json.dumps(gecmis[-20:], ensure_ascii=False)}\n\nCANDIDATES:\n"
             f"{json.dumps(sade, ensure_ascii=False, indent=1)}")  # fmt: skip
    y = oturum.json_sor(SISTEM_EDITOR, mesaj, model=model, en_cok=9000, sicaklik=0.4)
    if not isinstance(y, dict):
        raise RuntimeError(f"tarih editörü geçersiz yanıt: {str(y)[:200]}")
    gecerli = {h["baslik"] for h in aday}
    secimler = [s for s in [y.get("secim"), *(y.get("yedekler") or [])]
                if isinstance(s, dict) and s.get("wiki_baslik") in gecerli]  # fmt: skip
    if not secimler:
        raise RuntimeError(f"tarih editörü aday dışı başlık seçti: {str(y.get('secim'))[:200]}")
    return {"secim": secimler[0], "yedekler": secimler[1:], "adaylar": sade}


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
    if sys.argv[1:] == ["havuz"]:
        havuz_kur()
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
