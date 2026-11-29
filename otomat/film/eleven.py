"""ElevenLabs anlatıcı (Eleven v4): sahne başına bir istek, önceki üç isteğin kimliğiyle tonlama sürekliliği.

Neden: 11-30 Scryne "ses hâlâ kötü, gerçek bir insan gibi olmalı". Artificial Analysis kör tercih sıralamasında (11-30)
Eleven v4 klon yarışında 1157, hatta kullanılan Ming 1075; açık ağırlıklı, ticari açık ve 8 GB'a sığan Ming'den iyisi
yok (araştırma 15). Voice Library sesleri sahiplerinin izniyle paylaşılan gerçek insan sesleri; ticari kullanım ücretli
planda (Starter ve üstü).

Uç: POST /v1/text-to-speech/{voice_id}?output_format=pcm_24000 → ham 16 bit mono PCM, hattın 24 kHz'i. Aynı uzun
anlatının parçaları `previous_request_ids` (en çok 3) ile birbirine bağlanır (belge: request stitching).
Anahtar `ELEVENLABS_API_KEY` ortam değişkeninden ya da `sirlar/elevenlabs.json` ({"anahtar": "..."}); log'a yazılmaz.
"""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np

from otomat.ayarlar import KOK

UC = "https://api.elevenlabs.io/v1/text-to-speech/{ses}?output_format=pcm_24000"
MODEL = "eleven_v4"
SR = 24000
SIR = KOK / "sirlar" / "elevenlabs.json"
KARARLILIK = 0.45  # v4: düşük = geniş duygu aralığı, yüksek = tekdüze (belge); belgesel anlatı için orta


class ElevenHatasi(RuntimeError):
    pass


def anahtar() -> str | None:
    if a := os.environ.get("ELEVENLABS_API_KEY"):
        return a
    try:
        return json.loads(SIR.read_text(encoding="utf-8")).get("anahtar") or None
    except (OSError, ValueError):
        return None


def _istek(ses: str, metin: str, onceki: list[str], kararlilik: float) -> tuple[bytes, str | None]:
    govde = {"text": metin, "model_id": MODEL, "voice_settings": {"stability": kararlilik}}
    if onceki:
        govde["previous_request_ids"] = onceki[-3:]
    istek = urllib.request.Request(UC.format(ses=ses), json.dumps(govde).encode("utf-8"),
                                   {"xi-api-key": anahtar() or "", "content-type": "application/json",
                                    "accept": "audio/pcm"})  # fmt: skip
    with urllib.request.urlopen(istek, timeout=180) as y:
        return y.read(), y.headers.get("request-id")


def uret(isler: list[dict], ses: str, kararlilik: float = KARARLILIK, deneme: int = 4) -> None:
    """isler: [{"metin", "hedef"}] anlatım sırasıyla. Var olan hedef atlanır (önceki kimlik zinciri o noktada kopar,
    bir sonraki istek bağlamsız başlar; bu kabul edilebilir). 429/5xx'te bekleyip yeniden dener."""
    from otomat.film.anlatim import wav_yaz

    if not anahtar():
        raise ElevenHatasi("ElevenLabs anahtarı yok (ELEVENLABS_API_KEY ya da sirlar/elevenlabs.json)")
    zincir: list[str] = []
    for is_ in isler:
        hedef = Path(is_["hedef"])
        if hedef.exists():
            continue
        son = None
        for d in range(deneme):
            try:
                ham, kimlik = _istek(ses, is_["metin"], zincir, kararlilik)
                break
            except urllib.error.HTTPError as e:
                son = f"{e.code} {e.read()[:300].decode('utf-8', 'replace')}"
                if e.code in (429, 500, 502, 503, 504):
                    time.sleep(5 * (d + 1))
                    continue
                raise ElevenHatasi(son) from None
            except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
                son = str(e)
                time.sleep(5 * (d + 1))
        else:
            raise ElevenHatasi(f"ElevenLabs yanıt vermedi: {son}")
        x = np.frombuffer(ham[: len(ham) // 2 * 2], dtype="<i2").astype(np.float32) / 32768.0
        if len(x) < SR // 10:
            raise ElevenHatasi(f"boş ses döndü ({len(ham)} bayt)")
        wav_yaz(hedef, x)
        if kimlik:
            zincir.append(kimlik)
        print(f"eleven ok {hedef.name} ({len(x) / SR:.1f} sn)", flush=True)
