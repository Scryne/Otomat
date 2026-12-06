"""Odd Chapters (tarih kanalı, K-52) YouTube görselleri: profil (800, daire kırpılır), banner (2560×1440, içerik ortadaki
1546×423 güvenli alanda), filigran (150) ve daire önizlemesi (88/48/24 px). Değerler `kanallar/tarih/DESIGN.md`'de.

    uv run python docs/marka/tarih/uret.py
"""

import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

KOK = Path(__file__).parent
FELL = KOK.parent / "fontlar" / "IMFellEnglish-Regular.ttf"
KAGIT, MUREKKEP, KIRMIZI = "#EBE3D3", "#15130F", "#B3261E"


def _kagit(w: int, h: int, tohum: int = 7) -> Image.Image:
    """Düz kâğıt + çok hafif lif dokusu (baskıda boş zemin hissi; gradyan değil)."""
    im = Image.new("RGB", (w, h), KAGIT)
    d = ImageDraw.Draw(im)
    r = random.Random(tohum)
    for _ in range(w * h // 900):
        x, y = r.randrange(w), r.randrange(h)
        t = r.randint(-10, 6)
        c = tuple(max(0, min(255, v + t)) for v in (235, 227, 211))
        d.point((x, y), fill=c)
    return im


def _yazi(d: ImageDraw.ImageDraw, xy, metin, boy, renk, cap="mm"):
    d.text(xy, metin, font=ImageFont.truetype(str(FELL), boy), fill=renk, anchor=cap)


def profil() -> Image.Image:
    im = Image.new("RGB", (800, 800), MUREKKEP)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(str(FELL), 430)
    # "Ch" + kırmızı nokta: kitaptaki bölüm kısaltması; sıra dışı olan tek ayrıntı nokta
    gen = d.textlength("Ch", font=f)
    nokta = 74
    x0 = (800 - gen - nokta * 1.1) / 2
    taban = 562  # harf gövdesi (~320 px) dikeyde ortada
    d.text((x0, taban), "Ch", font=f, fill=KAGIT, anchor="ls")
    cx = x0 + gen + nokta * 0.62
    d.ellipse((cx - nokta / 2, taban - nokta, cx + nokta / 2, taban), fill=KIRMIZI)
    return im


def banner() -> Image.Image:
    im = _kagit(2560, 1440)
    d = ImageDraw.Draw(im)
    cy = 705  # güvenli alan y 508-931; alt satırın kuyrukları sınıra değmesin
    _yazi(d, (1280, cy - 150), "REAL PEOPLE  ·  REAL PLACES  ·  REAL SOURCES", 34, KIRMIZI)
    _yazi(d, (1280, cy - 10), "Odd Chapters", 210, MUREKKEP)
    # bölüm başlığı süsü: iki ince çizgi + ortada kırmızı nokta
    for x0, x1 in ((880, 1230), (1330, 1680)):
        d.line((x0, cy + 120, x1, cy + 120), fill=MUREKKEP, width=3)
    d.ellipse((1280 - 11, cy + 109, 1280 + 11, cy + 131), fill=KIRMIZI)
    _yazi(d, (1280, cy + 180), "True history that sounds made up.", 54, MUREKKEP)
    return im


def filigran() -> Image.Image:
    im = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
    k = profil().resize((150, 150), Image.Resampling.LANCZOS)
    maske = Image.new("L", (150, 150), 0)
    ImageDraw.Draw(maske).ellipse((0, 0, 149, 149), fill=255)
    im.paste(k, (0, 0), maske)
    return im


def onizleme(p: Image.Image) -> Image.Image:
    """Daire kırpılmış profil 88/48/24 px, beyaz ve koyu YouTube zemininde."""
    out = Image.new("RGB", (2 * (88 + 48 + 24 + 60), 120), "#FFFFFF")
    x = 10
    for zemin in ("#FFFFFF", "#0F0F0F"):
        ImageDraw.Draw(out).rectangle((x - 10, 0, x + 88 + 48 + 24 + 50, 120), fill=zemin)
        for boy in (88, 48, 24):
            k = p.resize((boy, boy), Image.Resampling.LANCZOS)
            m = Image.new("L", (boy, boy), 0)
            ImageDraw.Draw(m).ellipse((0, 0, boy - 1, boy - 1), fill=255)
            out.paste(k, (x, 60 - boy // 2), m)
            x += boy + 16
        x += 14
    return out


if __name__ == "__main__":
    p = profil()
    p.save(KOK / "profil-800.png")
    banner().save(KOK / "banner-2560x1440.png")
    filigran().save(KOK / "filigran-150.png")
    onizleme(p).save(KOK / "profil-onizleme.png")
    print("tamam:", ", ".join(x.name for x in sorted(KOK.glob("*.png"))))
