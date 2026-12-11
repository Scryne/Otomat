"""Sahne odaklı görsel araması (uzun belgesel, K-53).

Neden (12-11 Pompeii spike'ı): 220 sahnelik senaryo 129 görsellik havuza yazıldı; eleştirmen 170 sahnede 197 "anlamsız
görsel" buldu (50 P0). Eşleştiricinin "tam uyuyor" dediği 24 sahnenin yalnız 2'si, "dolgu" dediği 70 sahnenin 27'si
anlamsızdı: sorun eşleştirme değil havuz. Satırın anlattığı şeyin (Fontana'nın tüneli, örtülen fresk) görseli
havuzda hiç yoktu.

Akış: tam uyan görseli olmayan sahneler → Claude satır başına iki Commons sorgusu yazar → sahne başına en çok dört
serbest lisanslı aday → küçük resimlerle kontak sayfası (satır = sahne) → görüntü modeli satırı gerçekten gösteren
adayı seçer ya da hiçbirini → seçilen dosya indirilir, havuzun SONUNA eklenir (G numaraları kaymaz), sahne ona geçer.
"""

from __future__ import annotations

import io
import re
import time
import urllib.request
from pathlib import Path

from otomat.trend import kaynak, profil
from otomat.trend.llm import Oturum

ADAY = 4  # sahne başına küçük resim
SATIR = 6  # sayfa başına sahne
HUCRE = (288, 192)
SORGU_PARTI = 40
UA = {"User-Agent": "otomat-belgesel/1.0 (documentary picture research)"}

SISTEM_SORGU = """You are the picture researcher of a history documentary. For each SCENE you get its narration.
Write TWO short Wikimedia Commons search queries (2-5 words each) for a real picture that SHOWS what the line is
about: the actual object, artwork, fresco, inscription, building, place, person (period portrait, statue, painting),
document, map or a historical photograph/engraving of the event. Use proper names and specific terms from the line
("Domenico Fontana", "Sarno canal", "Lupanar fresco", "Fiorelli plaster cast"). The second query is broader. If the
line is abstract, query the most concrete thing it refers to. Never query modern reconstructions, films or games.
Return ONLY JSON: {"sorgular": [{"i": scene index, "q": ["...", "..."]}]}"""

SISTEM_SEC = """You are the picture editor of a history documentary. Each row of the contact sheet is one SCENE:
candidates labelled like 12a, 12b (scene 12, candidate a), with their Commons file titles below. Look at the PICTURES.
Pick the candidate a viewer would accept as showing exactly what the line is about, or null if none does. Reject:
the wrong person, place, object or era; modern things in a story about the past (cars, signs, tourists filling the
frame) unless the line is about today; text-heavy scans; tiny or unrecognisable subjects; maps or diagrams of
something else; near-duplicates of a picture the scene already has. When unsure, null.
Return ONLY JSON: {"secim": [{"i": scene index, "id": "12a" or null}]}"""


def hedef_sahneler(sahneler: list[dict]) -> list[int]:
    """Tam uyan görseli olmayan, görsel taşıyabilen sahneler (stok klipli, harita ve bölüm kartı hariç)."""
    return [i for i, sh in enumerate(sahneler)
            if sh.get("tur") not in ("harita", "bolum", "kapanis") and not sh.get("klip")
            and sh.get("gorsel_uyum") != 2]  # fmt: skip


def sorgular(oturum: Oturum, sahneler: list[dict], hedef: list[int], hikaye: str) -> dict[int, list[str]]:
    out: dict[int, list[str]] = {}
    for bas in range(0, len(hedef), SORGU_PARTI):
        parti = hedef[bas : bas + SORGU_PARTI]
        metin = f"STORY: {hikaye}\n\n" + "\n".join(f"SCENE {i}: {sahneler[i].get('anlatim', '')}" for i in parti)
        try:
            y = oturum.json_sor(SISTEM_SORGU, metin, model="glm-5.3", en_cok=6000, sicaklik=0.3, dusun=False)
        except Exception as e:  # noqa: BLE001 — sorgu partisi düşerse o sahneler eski görselinde kalır
            print(f"sahne görsel sorgusu düştü ({parti[0]}-{parti[-1]}): {str(e)[:120]}", flush=True)
            continue
        for s in (y.get("sorgular") or []) if isinstance(y, dict) else []:
            try:
                i = int(s["i"])
            except (KeyError, TypeError, ValueError):
                continue
            if i in parti:
                out[i] = [str(q) for q in (s.get("q") or []) if str(q).strip()][:2]
    return out


def adaylar(sorgu: dict[int, list[str]], havuzda: set[str]) -> dict[int, list[kaynak.Gorsel]]:
    """Sahne başına en çok ADAY serbest lisanslı, havuzda olmayan dosya. Aynı sorgu bir kez aranır."""
    onbellek: dict[str, list[kaynak.Gorsel]] = {}
    out: dict[int, list[kaynak.Gorsel]] = {}
    for i, qs in sorgu.items():
        liste: list[kaynak.Gorsel] = []
        for q in qs:
            if q not in onbellek:
                try:
                    onbellek[q] = kaynak.commons_ara(q, n=10)
                except Exception:  # noqa: BLE001
                    onbellek[q] = []
                time.sleep(0.3)
            for g in onbellek[q]:
                if len(liste) >= ADAY:
                    break
                if g.dosya not in havuzda and kaynak.gorsel_uygun(g) and g.dosya not in {x.dosya for x in liste}:
                    liste.append(g)
        out[i] = liste
    return out


def kucuk_url(g: kaynak.Gorsel) -> str:
    """Commons küçük resmi (330 px: Wikimedia yalnız standart genişlikleri veriyor, 320 → HTTP 400). 1920'den dar
    dosyada imageinfo thumb değil asıl dosyayı döndürür; adres thumb biçimine çevrilir (asıl dosya MB'larca)."""
    url = g.url.split("?", 1)[0]
    if "/thumb/" in url:
        return re.sub(r"/(\d+)px-", "/330px-", url)
    m = re.match(r"(https://upload\.wikimedia\.org/wikipedia/commons)/(\w/\w\w)/([^/]+)$", url)
    return f"{m.group(1)}/thumb/{m.group(2)}/{m.group(3)}/330px-{m.group(3)}" if m else url


def _kucuk(g: kaynak.Gorsel, dizin: Path) -> Path | None:
    yol = dizin / (re.sub(r"[^a-z0-9]+", "-", g.dosya.lower())[:80] + ".jpg")
    if yol.exists():
        return yol
    dizin.mkdir(parents=True, exist_ok=True)
    try:
        with urllib.request.urlopen(urllib.request.Request(kucuk_url(g), headers=UA), timeout=30) as y:
            yol.write_bytes(y.read())
    except Exception:  # noqa: BLE001 — küçük resmi inmeyen aday sayfada boş kalır
        return None
    return yol


def sayfalar(aday: dict[int, list[kaynak.Gorsel]], dizin: Path) -> list[tuple[bytes, list[int]]]:
    from PIL import Image, ImageDraw, ImageOps

    from otomat.trend.gorsel_secici import _yazi_tipi

    w, h = HUCRE
    yazi = _yazi_tipi(24)
    for i in list(aday):  # küçük resmi inmeyen aday sayfada boş hücre olur, seçici boşluğa bakıp null diyordu
        aday[i] = [g for g in aday[i] if _kucuk(g, dizin) is not None]
    sahneler = [i for i, gs in aday.items() if gs]
    out = []
    for bas in range(0, len(sahneler), SATIR):
        grup = sahneler[bas : bas + SATIR]
        sayfa = Image.new("RGB", (w * ADAY, h * len(grup)), (24, 24, 26))
        cizim = ImageDraw.Draw(sayfa)
        for r, i in enumerate(grup):
            for c, g in enumerate(aday[i]):
                x, y = c * w, r * h
                if (k := _kucuk(g, dizin)) is not None:
                    try:
                        with Image.open(k) as im:
                            kucuk = ImageOps.exif_transpose(im).convert("RGB")
                            kucuk.thumbnail((w - 4, h - 4))
                        sayfa.paste(kucuk, (x + (w - kucuk.width) // 2, y + (h - kucuk.height) // 2))
                    except OSError:
                        pass
                etiket = f"{i}{chr(97 + c)}"
                cizim.rectangle((x + 3, y + 3, x + 12 + 15 * len(etiket), y + 33), fill=(255, 214, 10))
                cizim.text((x + 7, y + 4), etiket, fill=(17, 17, 17), font=yazi)
        tampon = io.BytesIO()
        sayfa.save(tampon, "JPEG", quality=85)
        out.append((tampon.getvalue(), grup))
    return out


def sec(oturum: Oturum, sahneler: list[dict], aday: dict[int, list[kaynak.Gorsel]], dizin: Path,
        hikaye: str) -> dict[int, kaynak.Gorsel]:  # fmt: skip
    from otomat.trend.gorsel_secici import goruntu_sor

    out: dict[int, kaynak.Gorsel] = {}
    for sayfa, grup in sayfalar(aday, dizin):
        metin = f"STORY: {hikaye[:400]}\n\n" + "\n\n".join(
            f"SCENE {i}: {sahneler[i].get('anlatim', '')}\n"
            + "\n".join(f"  {i}{chr(97 + c)}: {g.dosya.removeprefix('File:')}" for c, g in enumerate(aday[i]))
            for i in grup
        )
        try:
            y = goruntu_sor(oturum, profil.donemli(SISTEM_SEC, gorsel=True), [sayfa], metin, en_cok=800)
        except Exception as e:  # noqa: BLE001
            print(f"sahne görsel seçimi düştü (sahne {grup}): {str(e)[:100]}", flush=True)
            continue
        for s in (y.get("secim") or []) if isinstance(y, dict) else []:
            m = re.fullmatch(r"(\d+)([a-z])", str(s.get("id") or "").strip().lower())
            if not m or int(m.group(1)) not in grup:
                continue
            i, c = int(m.group(1)), ord(m.group(2)) - 97
            if 0 <= c < len(aday[i]):
                out[i] = aday[i][c]
    return out


def uygula(oturum: Oturum, d: Path, sen: dict, kay: dict, hikaye: str) -> list[str]:
    """Senaryo sahnelerine hedefli görsel (yerinde; `kay["gorseller"]` büyür). Dönüş: değişiklik listesi.
    Aynı yeni dosya iki sahneye seçilirse yalnız UZUN_ARALIK sahneden uzak olanlar alır."""
    from otomat.trend import senaryo as senaryo_m

    s = sen["sahneler"]
    hedef = hedef_sahneler(s)
    q = sorgular(oturum, s, hedef, hikaye)
    aday = adaylar(q, {g["dosya"] for g in kay["gorseller"]})
    secilen = sec(oturum, s, aday, d / "sahne_aday", hikaye)
    yeni_no: dict[str, int] = {}
    son_kullanim: dict[str, int] = {}
    yapilan = []
    for i in sorted(secilen):
        g = secilen[i]
        if g.dosya in son_kullanim and i - son_kullanim[g.dosya] <= senaryo_m.UZUN_ARALIK:
            continue
        if g.dosya not in yeni_no:
            try:
                yol = kaynak.gorsel_indir(g, d / "gorsel_ham")
            except Exception as e:  # noqa: BLE001
                print(f"sahne görseli inmedi ({g.dosya}): {str(e)[:100]}", flush=True)
                continue
            kay["gorseller"].append({**g.__dict__, "yerel": str(yol), "sahne_aramasi": True})
            yeni_no[g.dosya] = len(kay["gorseller"])
        son_kullanim[g.dosya] = i
        eski = s[i].get("gorsel")
        s[i]["gorsel"], s[i]["gorsel_uyum"] = f"G{yeni_no[g.dosya]}", 2
        if s[i].get("etiket"):  # alt yazı eski fotoğrafı tanımlıyordu
            s[i].pop("etiket")
        yapilan.append(f"sahne {i}: {eski} → G{yeni_no[g.dosya]} ({g.dosya})")
    print(f"sahne görseli: {len(hedef)} hedef, {sum(1 for v in aday.values() if v)} adaylı, {len(secilen)} seçildi, "
          f"{len(yapilan)} atandı, {len(yeni_no)} yeni dosya", flush=True)  # fmt: skip
    return yapilan
