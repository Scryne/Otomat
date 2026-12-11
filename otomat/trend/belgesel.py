"""Uzun belgesel (K-53, profil `belgesel`): konu hazırlığı ve bölüm bölüm render.

Neden ayrı parçalar (araştırma 18, Faz 23 spike'ı):
- Konu büyük ve bilinen bir şey (Pompeii, Titanic, Rasputin); 30-35 dk anlatım için tek Wikipedia makalesi yetmez.
  `hazirlik` Claude'a (Opus) konunun araştırma planını yazdırır: ilgili 6-10 makale (kişiler, olaylar, yerler,
  nesneler) ve 25-35 Commons araması. Makaleler kaynak paketine (W, A kimlikleri), aramalar görsel havuzuna gider.
- Render: HyperFrames 7 dk'lık videoda 4 işçiyle ~14 GB geçici kare istiyor (kurgu.render); 33 dk tek parça ~65 GB
  eder, makinede ~26 GB boş. Video bölüm kartlarından bölünür, her parça ayrı proje olarak render edilir (inceleme
  kareleri de parça parça, sonra silinir), parçalar görüntü olarak birleştirilip tam ses tek parça bindirilir.
  Parça sınırı kare ızgarasına oturur (1/30 sn), sesle görüntü kaymaz. Yarıda kalan koşu biten parçaları atlar.
"""

from __future__ import annotations

import json
import math
import shutil
import subprocess
from pathlib import Path

from otomat.trend import kurgu
from otomat.trend.llm import Oturum

ILGILI_EN_COK = 10
ARAMA_EN_COK = 34
GORSEL_TAVAN = 340  # indirilecek ham görsel (12-10 Pompeii: süzgeç 217'nin 81'ini tuttu, ~%37)
KAYNAK_KARAKTER = 150_000  # kaynak paketi: ana makale (W) en çok %40, kalanı ilgili makaleler (A)
EK_MAKALE_KARAKTER = 14_000  # ilgili makale başına
SUZGEC_PARTI = 64  # görsel süzgecine tek çağrıda giden görsel (4 kontak sayfası)

SISTEM_HAZIRLIK = """You are the research producer of a long-form YouTube history documentary channel (30-40 minute
narrated videos, faceless, built on real archive photos, paintings, maps, objects and documents from Wikimedia Commons).
Title style of the channel: "X Was Stranger Than You Think" / "The Strange Truth About X": a BIG subject everyone knows,
told through the strange, surprising and little-known TRUE details.

You get the SUBJECT. Plan the research:
- "wiki_baslik": the exact title of the main English Wikipedia article about the subject.
- "ilgili": 6-10 exact titles of OTHER English Wikipedia articles you are sure exist that together give enough
  material for 30+ minutes: the key people, the defining events, specific places, famous objects and the later
  discovery/afterlife of the subject. Prefer long, detailed articles. No list articles, no disambiguation pages.
- "neden": the strangest specific, true detail that makes a stranger click (1-2 sentences).
- "aci": the thesis of the documentary: one sentence on why the subject is stranger than people think.
- "gorsel_aramalari": 25-35 short Wikimedia Commons search queries (2-5 words each) for REAL pictures: the places,
  people (period portraits, statues, paintings), artefacts, frescoes, documents, maps, engravings and historical
  photographs. Cover every part of the story, not only the most famous image. No queries for modern reconstructions,
  films, games or tourist selfies.
Return ONLY JSON: {"secim": {"hikaye": short subject name, "wiki_baslik": ..., "ilgili": [...], "neden": ...,
"aci": ..., "gorsel_aramalari": [...]}}"""


def hazirlik(oturum: Oturum, konu: str, model: str = "kimi-k3") -> dict:
    """Konu → araştırma planı (`asama_secim`in biçiminde: {"secim": {...}})."""
    y = oturum.json_sor(SISTEM_HAZIRLIK, f"SUBJECT: {konu}", model=model, en_cok=6000, sicaklik=0.4)
    s = y.get("secim") if isinstance(y, dict) else None
    if not isinstance(s, dict) or not s.get("wiki_baslik"):
        raise RuntimeError(f"belgesel hazırlığı geçersiz: {str(y)[:200]}")
    s["hikaye"] = s.get("hikaye") or konu
    s["ilgili"] = [str(b) for b in s.get("ilgili") or [] if b][:ILGILI_EN_COK]
    s["gorsel_aramalari"] = [str(q) for q in s.get("gorsel_aramalari") or [] if q][:ARAMA_EN_COK]
    return {"secim": s}


SISTEM_EDITOR = """You are the editor-in-chief of a long-form YouTube history documentary channel ("X Was Stranger
Than You Think": 30-40 minute narrated documentaries about big, famous subjects, built on real archive pictures). You
get candidate subjects and the subjects RECENTLY COVERED. Pick the ONE that will make the best next video:
1. Search demand and recognition: a subject many people already know by name and would click on at night.
2. A surprising side: real, little-known, true details that make it "stranger than you think".
3. Pictures: plenty of period art, photographs, maps, artefacts and places on Wikimedia Commons.
4. Variety: a different era, region and kind of subject than the last few videos.
5. Advertiser-friendly: the story is not about gore or cruelty itself.
Return ONLY JSON: {"secim": exact "konu" of the chosen candidate, "neden": one sentence}"""


def havuz() -> list[dict]:
    from otomat.trend import profil

    return json.loads(profil.aktif().havuz.read_text(encoding="utf-8"))


def islenenler() -> set[str]:
    """Daha önce işlenmiş konular (iş klasörlerinin secim.json'u)."""
    from otomat.trend import profil

    out = set()
    for y in profil.aktif().calisma.glob("*/secim.json"):
        try:
            s = json.loads(y.read_text(encoding="utf-8"))["secim"]
            out |= {s.get("wiki_baslik", ""), s.get("konu", ""), s.get("hikaye", "")}
        except (OSError, ValueError, KeyError):
            continue
    return out


def sec(oturum: Oturum, gecmis: list[str], n: int = 16, tohum: int | None = None) -> dict:
    """Havuzdan işlenmemiş `n` aday → editör konuyu seçer → `hazirlik` araştırma planını yazar."""
    import random

    islenen = islenenler() | set(gecmis)
    kalan = [h for h in havuz() if h["konu"] not in islenen and h["wiki"] not in islenen]
    if not kalan:
        raise RuntimeError("belgesel havuzu bitti: kanallar/belgesel/havuz.json")
    aday = random.Random(tohum).sample(kalan, min(n, len(kalan)))
    y = oturum.json_sor(SISTEM_EDITOR, f"RECENTLY COVERED: {json.dumps(gecmis[-10:], ensure_ascii=False)}\n\n"
                        f"CANDIDATES: {json.dumps([h['konu'] for h in aday], ensure_ascii=False)}",
                        en_cok=1000, sicaklik=0.4)  # fmt: skip
    ad = str(y.get("secim") if isinstance(y, dict) else "")
    h = next((x for x in aday if x["konu"] == ad), aday[0])
    s = hazirlik(oturum, h["konu"])
    s["secim"]["konu"] = h["konu"]
    s["editor"] = {"adaylar": [x["konu"] for x in aday], "neden": (y or {}).get("neden") if isinstance(y, dict) else ""}
    return s


# ------------------------------------------------------------------------------------------------ parçalı render
def _kare(t: float) -> float:
    return round(t * kurgu.FPS) / kurgu.FPS


def parca_sinirlari(plan: dict) -> list[tuple[int, int]]:
    """Sahne dizinleri: her parça bir bölüm kartıyla başlar (ilk parça kanca). Çok kısa parça (< 90 sn) öncekine
    katılır."""
    s = plan["sahneler"]
    bas = [0] + [i for i, sh in enumerate(s) if sh["tur"] == "bolum" and i > 0]
    araliklar = list(zip(bas, [*bas[1:], len(s)], strict=True))
    out: list[tuple[int, int]] = []
    for a, b in araliklar:
        t0 = s[a]["bas"]
        t1 = s[b]["bas"] if b < len(s) else plan["sure"]
        if out and t1 - t0 < 90:
            out[-1] = (out[-1][0], b)
        else:
            out.append((a, b))
    return out


def parca_plani(plan: dict, a: int, b: int) -> tuple[dict, float, float]:
    """[a, b) sahnelerinin kendi saatine kaydırılmış planı. Dönüş: (plan, videodaki başlangıç, süre); başlangıç ve
    süre kare ızgarasında."""
    s = plan["sahneler"]
    t0 = _kare(s[a]["bas"])
    t1 = _kare(s[b]["bas"]) if b < len(s) else _kare(plan["sure"])
    sahneler = []
    for sh in s[a:b]:
        p = json.loads(json.dumps(sh))
        p["bas"] = round(sh["bas"] - t0, 3)
        sahneler.append(p)
    sahneler[0]["bas"] = 0.0
    son = sahneler[-1]
    son["sure"] = round(t1 - t0 - son["bas"], 3)  # parçanın son sahnesi tam sınıra kadar
    return {**plan, "sure": round(t1 - t0, 3), "sahneler": sahneler}, t0, round(t1 - t0, 3)


def ses_kes(wav: Path, bas: float, sure: float, hedef: Path) -> Path:
    hedef.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{bas:.3f}", "-t", f"{sure:.3f}", "-i", str(wav),
                    "-c:a", "pcm_s16le", str(hedef)], check=True)  # fmt: skip
    return hedef


def kare_sayisi(video: Path) -> int:
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                        "stream=nb_read_packets", "-of", "csv=p=0", str(video)],
                       capture_output=True, text=True)  # fmt: skip
    return int(r.stdout.strip() or 0)


def parca_projeleri(plan: dict, varlik: dict[str, Path], ses: Path, dizin: Path) -> list[dict]:
    """Her parça için HyperFrames projesi (`dizin/b<k>/proje`). Dönüş: [{proje, bas, sure, a, b}]."""
    out = []
    for k, (a, b) in enumerate(parca_sinirlari(plan)):
        pp, t0, sure = parca_plani(plan, a, b)
        kd = dizin / f"b{k:02d}"
        parca_ses = ses_kes(ses, t0, sure, kd / "ses.wav")
        kullanilan = {v for sh in pp["sahneler"] for v in (sh.get("gorsel"), sh.get("derinlik"), sh.get("kesit"),
                                                           sh.get("klip"), sh.get("video")) if v}  # fmt: skip
        pv = {h: y for h, y in varlik.items() if h in kullanilan}
        pv["assets/ses/anlatim.wav"] = parca_ses
        proje = kurgu.proje_yaz(pp, kd / "proje", pv)
        out.append({"proje": proje, "bas": t0, "sure": sure, "a": a, "b": b})
    return out


PARCA_CRF = 18  # 12-11: CRF 16 ile 33 dk 6,4 GB (26 Mb/sn); parça + ham + son kopya diski doldurdu


def parcalari_render(parcalar: list[dict], guncel, damgala) -> list[Path]:
    """Her parçayı render eder, kare sayısını süreyle eşler (fazla kare kırpılır, eksik son kareyle uzatılır) ve ham
    render'ı siler (diskte yalnız parça kalır). Parça, damgası projenin şimdiki özetini taşıyorsa yeniden yapılmaz.
    `guncel`/`damgala`: uretim'in proje özeti işlevleri (damga `parca.proje`)."""
    out = []
    for p in parcalar:
        ham = p["proje"].parent / "parca_ham.mp4"
        hedef = p["proje"].parent / "parca.mp4"
        if guncel(p["proje"], hedef):
            out.append(hedef)
            continue
        hedef.unlink(missing_ok=True)
        kurgu.render(p["proje"], ham)
        shutil.rmtree(p["proje"] / ".hyperframes" / "artifacts" / "snapshots", ignore_errors=True)
        gerek = round(p["sure"] * kurgu.FPS)
        var = kare_sayisi(ham)
        vf = f"tpad=stop_mode=clone:stop={max(0, gerek - var)},trim=end_frame={gerek},setpts=PTS-STARTPTS"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ham), "-an", "-vf", vf, "-r", str(kurgu.FPS),
                        "-c:v", "libx264", "-preset", "medium", "-crf", str(PARCA_CRF), "-pix_fmt", "yuv420p",
                        str(hedef)], check=True)  # fmt: skip
        damgala(p["proje"], hedef)
        ham.unlink(missing_ok=True)
        print(f"parça {p['proje'].parent.name}: {var} → {gerek} kare ({p['sure']:.1f} sn)", flush=True)
        out.append(hedef)
    return out


def loudnorm_suzgeci(ses: Path, lufs: float = -14.0) -> str:
    """İki geçişli loudnorm'un ikinci geçiş süzgeci; ölçüm karışım WAV'ından (videoyu iki kez okumadan)."""
    import json

    olc = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(ses), "-af",
                          f"loudnorm=I={lufs}:TP=-1.0:LRA=11:print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace")  # fmt: skip
    j = json.loads(olc.stderr[olc.stderr.rfind("{") : olc.stderr.rfind("}") + 1])
    return (f"loudnorm=I={lufs}:TP=-1.0:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
            f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:"
            "linear=true")  # fmt: skip


def birlestir(parcalar: list[Path], ses: Path, hedef: Path) -> Path:
    """Parçaların görüntüsü uç uca + tam karışım sesi (-14 LUFS) tek adımda: ara ham kopya yok (12-11 disk doldu).
    Ses tek parça bindirilir, parça sınırında AAC boşluğu olmaz."""
    liste = hedef.with_suffix(".liste.txt")
    liste.write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in parcalar), encoding="utf-8")
    gecici = hedef.with_name(hedef.stem + ".yaziliyor.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(liste), "-i", str(ses),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", loudnorm_suzgeci(ses), "-c:a", "aac",
                    "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", str(gecici)],
                   check=True)  # fmt: skip
    gecici.replace(hedef)
    return hedef


def sure_sn(video: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                       capture_output=True, text=True)  # fmt: skip
    try:
        return float(r.stdout.strip())
    except ValueError:
        return math.nan
