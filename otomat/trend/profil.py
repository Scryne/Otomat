"""Trend motorunu kullanan kanalların profili. Motor tek; kanala özgü olan yalnız buradadır.

- `trend` (Why It's Everywhere, K-38): gündemdeki konu (radar + editör), haber başlıkları kaynak paketine girer,
  tazelik şartı var.
- `tarih` (K-52, 2026-12-06): sıra dışı gerçek tarih. Konu sabit havuzdan (`kanallar/tarih/havuz.json`, Wikipedia
  "Unusual articles"tan TypeSafe ile süzülmüş), haber yok, video eskimez. Gerekçe: araştırma 17 bölüm 5.
- `belgesel` (K-53, 2026-12-08): aynı kanalda (Odd Chapters; token ve marka `tarih`in) 30-40 dk uzun belgesel, büyük
  ve bilinen konu ("X Was Stranger Than You Think"), Shorts yok. Gerekçe: araştırma 18. `uzun` bayrağı senaryo
  ölçülerini, görsel havuzunu ve parçalı render'ı açar (`belgesel.py`).

Etkin kanal `OTOMAT_TREND_KANAL` ortam değişkeniyle seçilir (varsayılan `trend`); günlük komut dosyası ayarlar.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

KOK = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Profil:
    id: str
    ad: str  # YouTube'daki kanal adı; token başka kanala aitse yükleme durur
    konu: str  # "radar" (gündem) ya da "havuz" (sabit konu havuzu)
    haber: bool  # kaynak paketine haber başlıkları girer mi
    taze_saat: float | None  # video bundan eskiyse günlük koşu yüklemez; None = eskimez
    yazar_giris: str  # senaryo yazarı isteminin ilk paragrafı (kanalın ne olduğu)
    konu_adi: str  # istemlerde konunun adı ("the trending thing")
    vurgu: str  # video, Short ve kapakta vurgu rengi: hem koyu zeminde yazı hem #111 yazılı blok (iki rolde ≥ 4,5:1)
    donem: str = ""  # stok video seçim istemlerine eklenen dönem kuralı (boş: yok)
    donem_gorsel: str = ""  # Commons görsel seçicisine eklenen dar dönem kuralı
    bolum_renkleri: tuple[str, ...] = ("vurgu", "kirmizi", "mavi")  # bölüm kartı bandı, sırayla (kurgu.RENK adları)
    uzun: bool = False  # 30-40 dk belgesel (K-53): uzun senaryo, büyük görsel havuzu, Shorts yok, bölüm bölüm render
    hesap: str = ""  # YouTube hesabı/markası başka profilinse onun kimliği (token, marka.toml); boş: kendi kimliği

    @property
    def calisma(self) -> Path:
        return KOK / "calisma" / self.id

    @property
    def gecmis(self) -> Path:
        return KOK / "durum" / f"{self.id}_gecmis.json"

    @property
    def token(self) -> Path:
        return KOK / "sirlar" / f"token_{self.hesap or self.id}.json"

    @property
    def token_degiskeni(self) -> str:
        return f"YT_TOKEN_JSON_{(self.hesap or self.id).upper()}"

    @property
    def marka(self) -> Path:
        return KOK / "kanallar" / (self.hesap or self.id) / "marka.toml"

    @property
    def havuz(self) -> Path:
        return KOK / "kanallar" / self.id / "havuz.json"


TREND_GIRIS = """You are the head writer of a fast, smart YouTube explainer channel about whatever the world is talking
about right now. Faceless, narrated, motion-graphics heavy. Viewers arrive curious ("why is everyone talking about X?")
and must leave understanding it better than their friends do."""

TARIH_GIRIS = """You are the head writer of a YouTube documentary channel about the strangest TRUE events in history:
real people, real places, things that actually happened and sound made up. Faceless, narrated, built on archive photos,
maps and documents. Viewers arrive because one odd detail made them think "wait, that really happened?" and must leave
knowing the whole story, the people in it and why it turned out the way it did. Tell it like a story, in order, with
the strange detail landing early; no history-lecture tone, no list of dates."""

# 12-06 Emperor Norton: stok seçimi 1859 gazetesine modern yazıcı, 1860'ların San Francisco'suna Golden Gate (1937),
# Commons seçimi 1820'lerin deniz yolculuğuna uçak penceresinden hava fotoğrafı koydu. Tarihte döneme aykırı kare
# anlatının güvenilirliğini bozar.
TARIH_DONEM = """PERIOD STORY: this story happens in the past. When a line is about that time, the picture must not show
anything newer than it: no cars, aircraft or aircraft windows, modern buildings or bridges, electric signs, screens,
plastic, modern machines or modern clothing. Period images (engravings, old photographs, documents, paintings, maps)
come first. Stock footage only of timeless subjects that looked the same then: sea and waves, fog, rain on stone,
fire, candlelight, clouds, forest, fields, horses, old paper, ink and quill, an old empty room. If nothing timeless fits
a line, leave that scene out."""
# Commons seçicisi sahne değil hikâye görür: bugünkü yer fotoğrafı (2023 sokak tabelası, mezar) gerekebilir, o yüzden
# orada yalnız modern olanı açıkça kadrajda taşıyan fotoğraf düşer.
TARIH_DONEM_GORSEL = """PERIOD STORY: the story happens in the past. Prefer period images (engravings, old photographs,
documents, paintings, maps). A modern photo of a story place is kept only if the place itself fills the frame; drop
any photo with aircraft parts, cars, modern signs, modern machines or modern-dressed people clearly in view."""

BELGESEL_GIRIS = """You are the head writer of a long-form YouTube documentary channel. Each video is a 30-40 minute
documentary about a BIG, famous subject from history that everyone thinks they already know (a city, an empire, a
disaster, a legendary person), told through the strange, surprising and little-known TRUE details that make it
"stranger than you think". Faceless, narrated, built on real archive photos, paintings, maps, objects and documents.
People watch these in the evening or fall asleep to them: the voice is calm, unhurried and immersive, a storyteller
walking you through the past, never a lecture and never hype. Viewers must leave knowing the whole story, the people
in it and why it turned out the way it did, and remember three or four details they will retell to a friend."""

PROFILLER = {
    "trend": Profil("trend", "Why It's Everywhere", "radar", True, 48, TREND_GIRIS, "the trending thing", "#FFD60A"),
    "tarih": Profil(
        "tarih",
        "Odd Chapters",
        "havuz",
        False,
        None,
        TARIH_GIRIS,
        "the story's central person or event",
        "#E5533D",
        TARIH_DONEM,
        TARIH_DONEM_GORSEL,
        # 12-06 Norton: dönüşümlü mavi bölüm kartı kimlikte yoktu; kırmızı ve kâğıt bandı, ikisinde mürekkep yazı
        bolum_renkleri=("vurgu", "kagit"),
    ),  # arşiv kırmızısının ekran tonu (markadaki #B3261E koyu zeminde 2,9:1 kalıyor)
    "belgesel": Profil(
        "belgesel",
        "Odd Chapters",
        "havuz",
        False,
        None,
        BELGESEL_GIRIS,
        "the documentary's subject",
        "#E5533D",
        TARIH_DONEM,
        TARIH_DONEM_GORSEL,
        bolum_renkleri=("vurgu", "kagit"),
        uzun=True,
        hesap="tarih",
    ),
}


def donemli(sistem: str, gorsel: bool = False) -> str:
    """Seçim istemine etkin kanalın dönem kuralını ekler (trend'de değişmez); `gorsel`: Commons seçicisinin kuralı."""
    p = aktif()
    d = p.donem_gorsel if gorsel else p.donem
    return f"{sistem}\n{d}" if d else sistem


def aktif() -> Profil:
    kimlik = os.environ.get("OTOMAT_TREND_KANAL", "trend")
    if kimlik not in PROFILLER:
        raise ValueError(f"bilinmeyen trend kanalı: {kimlik} (var olanlar: {', '.join(PROFILLER)})")
    return PROFILLER[kimlik]
