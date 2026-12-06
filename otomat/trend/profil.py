"""Trend motorunu kullanan kanalların profili. Motor tek; kanala özgü olan yalnız buradadır.

- `trend` (Why It's Everywhere, K-38): gündemdeki konu (radar + editör), haber başlıkları kaynak paketine girer,
  tazelik şartı var.
- `tarih` (K-52, 2026-12-06): sıra dışı gerçek tarih. Konu sabit havuzdan (`kanallar/tarih/havuz.json`, Wikipedia
  "Unusual articles"tan TypeSafe ile süzülmüş), haber yok, video eskimez. Gerekçe: araştırma 17 bölüm 5.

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

    @property
    def calisma(self) -> Path:
        return KOK / "calisma" / self.id

    @property
    def gecmis(self) -> Path:
        return KOK / "durum" / f"{self.id}_gecmis.json"

    @property
    def token(self) -> Path:
        return KOK / "sirlar" / f"token_{self.id}.json"

    @property
    def token_degiskeni(self) -> str:
        return f"YT_TOKEN_JSON_{self.id.upper()}"

    @property
    def marka(self) -> Path:
        return KOK / "kanallar" / self.id / "marka.toml"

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

PROFILLER = {
    "trend": Profil("trend", "Why It's Everywhere", "radar", True, 48, TREND_GIRIS, "the trending thing", "#FFD60A"),
    "tarih": Profil(
        "tarih", "Odd Chapters", "havuz", False, None, TARIH_GIRIS, "the story's central person or event", "#E5533D"
    ),  # arşiv kırmızısının ekran tonu (markadaki #B3261E koyu zeminde 2,9:1 kalıyor)
}


def aktif() -> Profil:
    kimlik = os.environ.get("OTOMAT_TREND_KANAL", "trend")
    if kimlik not in PROFILLER:
        raise ValueError(f"bilinmeyen trend kanalı: {kimlik} (var olanlar: {', '.join(PROFILLER)})")
    return PROFILLER[kimlik]
