"""Anlatım sesi: Chatterbox (ifade) + Kokoro'nun sentetik sesinden klon (tını), parça başına Whisper denetimi.

Spike (10-17, aynı üç cümle): Kokoro bm_george perde sapması 3,96 yarım ton, Chatterbox klonu 5,33; ikisi de Whisper'da
hatasız. Referans ses Kokoro'dan üretildiği için (Apache-2.0) gerçek bir kişinin sesi klonlanmaz.
"""

import difflib
import hashlib
import json
import os
import re
import subprocess
import unicodedata
import wave
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from otomat.ayarlar import KOK

SR = 24000
ARA_PARCA = 0.30  # aynı blokta parçalar arası
ARA_BLOK = 0.65
ARA_BOLUM = 1.40
PARCA_KELIME = 32  # Chatterbox uzun girdide kelime atlıyor/uyduruyor; cümleler bu sınıra kadar gruplanır
HATA_ESIGI = 0.12  # Whisper'ın duyduğu ile metin arasındaki fark; üstündeyse parça yeniden üretilir
DENEME = 3
CHATTERBOX_PY = Path(os.environ.get("OTOMAT_CHATTERBOX_PY", Path.home() / "tts-chatterbox/.venv/Scripts/python.exe"))
QWEN_PY = Path(os.environ.get("OTOMAT_QWEN_PY", Path.home() / "tts-qwen3/.venv/Scripts/python.exe"))
QWEN_MODEL = "Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice"
QWEN_PARCA_KELIME = 60  # Qwen sahne boyu metni (≤ 40 kelime) tek parçada okur; bölmek tonlamayı kırar
MING_PY = Path(os.environ.get("OTOMAT_MING_PY", Path.home() / "tts-ming/.venv/Scripts/python.exe"))
# Ming cümle cümle okur (sınır 1 = her cümle ayrı iş): Ming kendi böldüğü parçaların sonundaki sessizliği sabit boya
# kırpıyor, bu da her cümle arasını aynı uzunlukta yapıyordu (11-30 ölçümü: duraklama sapması 0,13-0,15 sn; LibriVox
# insan okumaları 0,33-0,56). Cümle arası sessizliği `cumle_arasi` metne göre koyar.
MING_PARCA_KELIME = 1
ELEVEN_PARCA_KELIME = 400  # Eleven v4 sahneyi tek istekte okur; tonlamayı kendi kurar
BIRIMLER = {"lbs": "pounds", "lb": "pounds", "kg": "kilograms", "km": "kilometres", "mph": "miles per hour",
            "km/h": "kilometres per hour", "ft": "feet"}  # fmt: skip
REFERANS_METNI = (
    "This is a story about a girl who should not have survived. She was born far from the sea, on the open grasslands, "
    "and yet the ocean would shape her whole life. Three great ships. One extraordinary woman."
)


class AnlatimHatasi(RuntimeError):
    def __init__(self, mesaj: str, kayit: list[dict]):
        super().__init__(mesaj)
        self.kayit = kayit


@dataclass(frozen=True)
class Zaman:
    bas: float
    son: float


def parcala(metin: str, sinir: int = PARCA_KELIME) -> list[str]:
    """Cümle sınırında ≤ `sinir` kelimelik parçalar; tek başına uzun cümle bölünmez."""
    cumleler = [c.strip() for c in re.split(r"(?<=[.!?])\s+", metin) if c.strip()]
    parcalar, simdiki = [], []
    for c in cumleler:
        if simdiki and len(" ".join(simdiki + [c]).split()) > sinir:
            parcalar.append(" ".join(simdiki))
            simdiki = []
        simdiki.append(c)
    if simdiki:
        parcalar.append(" ".join(simdiki))
    return parcalar


BIRLER = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen " \
         "seventeen eighteen nineteen".split()  # fmt: skip
ONLAR = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
SIRA = {"first": 1, "second": 2, "third": 3, "fifth": 5, "eighth": 8, "ninth": 9, "twelfth": 12}
SAYI_SOZ = {**{w: i for i, w in enumerate(BIRLER)}, **{w: i * 10 for i, w in enumerate(ONLAR) if w != "_"}}


def _iki_hane(n: int) -> str:
    return BIRLER[n] if n < 20 else ONLAR[n // 10] + (f"-{BIRLER[n % 10]}" if n % 10 else "")


def yil_yaziya(m: re.Match) -> str:
    """1916 → "nineteen sixteen", 1906 → "nineteen oh six". Chatterbox pilotta "1916"yı "1906" okudu (iki Whisper
    modeli de öyle duydu)."""
    y = int(m.group(0))
    bas, son = divmod(y, 100)
    if son == 0:
        return f"{_iki_hane(bas)} hundred"
    return f"{_iki_hane(bas)} {'oh ' + BIRLER[son] if son < 10 else _iki_hane(son)}"


def _uc_hane(m: re.Match) -> str:
    """179 → "one hundred and seventy-nine", 300 → "three hundred"."""
    yuz, kalan = divmod(int(m.group(0)), 100)
    return f"{BIRLER[yuz]} hundred" + (f" and {_iki_hane(kalan)}" if kalan else "")


def _ondalik_yaziya(m: re.Match) -> str:
    """3.3 → "three point three", 12.5 → "twelve point five" (tam kısım < 100 ise sözle; küsurat rakam rakam)."""
    tam, kusur = m[1], m[2]
    bas = _iki_hane(int(tam)) if len(tam) <= 2 else tam
    return f"{bas} point {' '.join(BIRLER[int(c)] for c in kusur)}"


def soylenis(metin: str) -> str:
    """TTS'e giden metin: aksanlar sadeleşir (Bahía → Bahia), uzun tire virgüle döner, yıllar yazıya çevrilir."""
    metin = metin.replace(" — ", ", ").replace("—", ", ")  # ascii'ye inmeden önce: tire yoksa düşer
    # Ming 11-26 (her biçim 3 tohum): "$3.3 billion" 1/3 doğru ("3 billion dollars"), "three point three billion
    # dollars" 3/3; "007" bir koşuda anlaşılmaz, "double-oh-seven" 3/3. Para önce birimin arkasına alınır.
    # 11-30: "$5m", "$1.2bn", "£3m" harf harf ya da bozuk okunuyordu; £/€ ascii'ye inerken düşüp "pounds" kayboluyordu
    kisa = {"m": " million", "bn": " billion", "b": " billion", "k": " thousand", "tn": " trillion"}
    metin = re.sub(r"([$£€])(\d+(?:\.\d+)?)(m|bn|b|k|tn)\b", lambda m: f"{m[1]}{m[2]}{kisa[m[3]]}", metin)
    buyukluk = r"(\s?(?:million|billion|trillion|thousand))"
    ad = {"$": "dollars", "£": "pounds", "€": "euros"}
    metin = re.sub(rf"([$£€])(\d+\.\d+){buyukluk}?\b|([$£€])(\d+){buyukluk}\b",
                   lambda m: f"{m[2] or m[5]}{m[3] or m[6] or ''} {ad[m[1] or m[4]]}", metin)  # fmt: skip
    # birim kısaltması harf harf okunuyordu ("35 lbs" → "L-B-S", Ming 11-26); ondalıktan önce: "1.29 m" ondalık
    # yazıya dönünce rakam kalmıyor, birim "m" diye okunuyordu (11-30 Márquez)
    metin = birim_ac(metin)
    # küsurat 3 haneye kadar: "0.259 seconds" (11-30 Márquez) rakam rakam okunur
    metin = re.sub(r"(?<![\d.,])(\d{1,2})\.(\d{1,3})(?![\d.])", _ondalik_yaziya, metin)
    metin = re.sub(r"\b007\b", "double-oh-seven", metin)
    metin = re.sub(r"(?<=[a-z\d])%", " percent", metin)
    metin = re.sub(r"(?<![\d.])(?<!\d,)1[1-9]\d\d(?!\d|,\d)", yil_yaziya, metin)  # 1,066 gibi sayıya dokunmaz
    # 12-02 John Wayne: Ming "179"u üç tohumda da "79" okudu; üç haneli sayı söze açılır (1,066'nın parçası,
    # "179th", "$179", "747-400" gibi bitişik biçimlere dokunulmaz)
    metin = re.sub(r"(?<![\w.,$£€-])[1-9]\d\d(?![\w-]|[.,]\d)", _uc_hane, metin)
    return unicodedata.normalize("NFKD", metin).encode("ascii", "ignore").decode()


def birim_ac(metin: str) -> str:
    """Sayıdan sonraki birim kısaltması söze açılır. "m"/"cm" yalnız boşlukla ayrıksa ve ardından para ya da sayılan
    bir şey gelmiyorsa ("5 m euros" milyon olabilir)."""
    metin = re.sub(r"(?<=\d)\s?(lbs|lb|kg|km/h|km|mph|ft)\b", lambda m: " " + BIRIMLER[m[1]], metin)
    return re.sub(
        r"(?<=\d)\s(c?m)\b(?!\s*(?:euros?|dollars?|pounds?|people|views|fans|users|viewers))",
        lambda m: " centimetres" if m[1].lower() == "cm" else " metres",
        metin,
    )


def _soz(k: str) -> int | None:
    if k in SAYI_SOZ:
        return SAYI_SOZ[k]
    if k in SIRA:
        return SIRA[k]
    if k.endswith("th") and k[:-2] in SAYI_SOZ:  # fourth, sixth, sixteenth
        return SAYI_SOZ[k[:-2]]
    if k.endswith("ieth") and k[:-4] + "y" in SAYI_SOZ:  # twentieth
        return SAYI_SOZ[k[:-4] + "y"]
    return None


def kelimeler(s: str) -> list[str]:
    """Karşılaştırma birimleri: sayı sözleri ve rakamlar aynı biçime iner ("one thousand and sixty-six", "1,066" ve
    "21st", "twenty-first" → "1066", "21"). Whisper rakam yazıyor, senaryo söz; inmeyince doğru parça 0,22 fark alıp
    üç kez yeniden üretiliyordu (pilot)."""
    # Whisper "three million pounds" → "£3m" yazıyor; £ ascii'de düşmeden söze açılır (Great Stink)
    birim = {"£": "pounds", "$": "dollars", "€": "euros"}
    s = re.sub(r"([£$€])(\d+(?:\.\d+)?)m\b", lambda m: f"{m[2]} million {birim[m[1]]}", s)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().replace("-", " ")
    # harfe yapışık rakam ayrılır: senaryo "Moto2", Whisper "Moto 2" yazıyor; doğru okunmuş parça üç denemede de
    # reddedildi ve otomatik koşu durdu (11-28 Márquez)
    s = re.sub(r"(?<=[a-z])(?=\d)", " ", s)
    # rakama yapışık tek harf de ayrılır: senaryo "3-A" (tire boşluğa döner), Whisper "3A" yazıyor (12-02 John Wayne);
    # k/m/s birim ya da çoğul olabilir ("5k", "5m", "1990s"), dokunulmaz
    s = re.sub(r"(?<=\d)(?=[abcdefghijlnopqrtuvwxyz]\b)", " ", s)
    # senaryo "35 lbs", ses "35 pounds" der (soylenis açar): iki taraf aynı birime iner
    s = birim_ac(s)
    s = re.sub(r"\bdouble oh seven\b|\b00 7\b", "007", s)
    s = s.replace("%", " percent").replace("per cent", "percent")
    # "every one" sayı değil: Whisper "everyone" yazınca sayı farkı 1,0 verip doğru parçayı düşürüyordu (11-26 Riemann)
    s = re.sub(r"\b(every|any|no|each|some) one\b", r"\1one", s)
    # İngiliz anlatıcı (Ming UK_George) Whisper'da İngiliz yazımıyla çözülüyor: "formalisation", "travelled" farkı
    # doğru okunmuş parçayı yeniden ürettiriyordu (11-26 Riemann)
    s = re.sub(r"isation", "ization", s)
    s = re.sub(r"(?<=[aeiou])ll(?=ed\b|ing\b)", "l", s)
    s = re.sub(r"our\b", "or", s) if re.search(r"\b(colour|favour|honour|behaviour|labour|neighbour)\b", s) else s
    s = re.sub(r"\b(cent|theat|met|lit|fib)re\b", r"\1er", s)
    s = re.sub(r"(?<=\d),(?=\d{3})", "", s)
    # Whisper "three dollars and fifty-five cents" → "$3.55" yazıyor: ondalık sayıya dönmeden söze açılır (Zeppelin)
    # ardından büyüklük geliyorsa sent değil: "$1.25 million" "1 dollars and 25 cents million" oluyordu (12-02)
    # "$0.50" yalnız senttir: "0 dollars and 50 cents" fazladan 0 sayısı verip doğru parçayı düşürdü (12-06 Norton)
    s = re.sub(r"\$0\.(\d\d)\b(?!\s*(?:thousand|million|billion|trillion)\b)", r"\1 cents", s)
    s = re.sub(r"\$(\d+)\.(\d\d)\b(?!\s*(?:thousand|million|billion|trillion)\b)", r"\1 dollars and \2 cents", s)
    s = re.sub(r"\b(\d+)(st|nd|rd|th)\b", r"\1", s)
    # Whisper "a dollar" → "$1", "three dollars" → "$3" yazıyor ($ düşer): kelime karşılaştırmadan çıkar (Klondike)
    s = re.sub(r"\ban? dollar\b", "1", s)
    s = re.sub(r"\bdollars?\b", "", s)
    # ondalık: "12.5" ve "twelve and a half" → "12p5" (nokta sayıyı ikiye bölüp yanlış alarm veriyordu, Lowell)
    s = re.sub(r"(\d+)\.(\d+)", r"\1p\2", s)
    s = re.sub(r"\band a half\b", "p5", s)
    # "point two five nine" küsurat rakam rakamdır: toplanınca 16 oluyordu (11-30)
    rakam = "|".join(BIRLER[:10])
    s = re.sub(rf"\bpoint((?:\s+(?:{rakam})\b)+)",
               lambda m: "point " + "".join(str(BIRLER.index(w)) for w in m[1].split()), s)  # fmt: skip
    cikti: list[str] = []
    toplam = simdiki = None
    onceki = ""
    # uçtaki tırnak düşer: "'more demonic than GTA 6'" içindeki "6'" sayı sayılmıyordu, Whisper "GTA 6" duyunca doğru
    # okunmuş parça üç denemede de reddedildi ve üretim durdu (11-28 Wu-Tang)
    birimler = [t for t in (x.strip("'") for x in re.findall(r"[a-z0-9']+|[.,;:!?]", s)) if t]
    for k in birimler + [""]:
        if k and k in ".,;:!?":
            # noktalama sayıyı keser ("a proven one, fifty thousand" 51000 oluyordu);
            # "seven thousand, one hundred" sürer
            if not (k == "," and onceki in ("thousand", "million") and simdiki is not None):
                if simdiki is not None:
                    cikti.append(str(toplam + simdiki))
                    toplam = simdiki = None
            onceki = k
            continue
        son_kelime, onceki = onceki, k
        if k in ("thousand", "million") and simdiki is None and cikti and "p" in cikti[-1] and cikti[-1][0].isdigit():
            cikti[-1] += k[0]  # "1.25 million" → 1p25m (çarpınca küsurat kayıyordu, 12-02)
            continue
        if (k in ("thousand", "million") and simdiki is None and len(cikti) >= 3 and cikti[-1].isdigit()
                and cikti[-2] == "point" and cikti[-3].isdigit()):  # fmt: skip
            cikti[-3:] = [f"{cikti[-3]}p{cikti[-1]}{k[0]}"]  # "one point two five million" → 1p25m
            continue
        if k in ("thousand", "million") and simdiki is None and cikti and cikti[-1].isdigit():
            cikti[-1] = str(int(cikti[-1]) * (1000 if k == "thousand" else 1_000_000))  # Whisper "25 million"
            continue
        n = _soz(k)
        if n is not None or k in ("hundred", "thousand", "million"):
            if simdiki is None:  # "a hundred" = 100
                toplam, simdiki = 0, (0 if n is not None else 1)
            if k == "hundred":
                simdiki *= 100
            elif k in ("thousand", "million"):
                toplam += simdiki * (1000 if k == "thousand" else 1_000_000)
                simdiki = 0
            else:
                simdiki += n
            continue
        # "one thousand and sixty" sürer; "between eighteen and twenty-five" iki sayıdır (43 oluyordu, Ellis)
        if k == "and" and simdiki is not None and son_kelime in ("hundred", "thousand", "million"):
            continue
        if simdiki is not None:
            cikti.append(str(toplam + simdiki))
            toplam = simdiki = None
        if k:
            if re.fullmatch(r"p\d+", k) and cikti and cikti[-1].isdigit():
                cikti[-1] += k  # "twelve" + "p5"
                continue
            cikti.append(k)
    for i in range(len(cikti) - 2):  # "three point three" → 3p3 (Whisper bazen sözle yazar)
        if cikti[i].isdigit() and cikti[i + 1] == "point" and cikti[i + 2].isdigit():
            cikti[i : i + 3] = [f"{cikti[i]}p{cikti[i + 2]}", "", ""]
    cikti = [k for k in cikti if k]
    for i in range(len(cikti) - 2):  # "thirty to forty thousand" = 30000 to 40000 (Whisper aralığı açık yazıyor)
        a, ara, b = cikti[i : i + 3]
        if a.isdigit() and ara in ("to", "or") and b.isdigit():
            n, m = int(a), int(b)
            if n < 1000 <= m and m % 1000 == 0 and n * 1000 <= m:
                cikti[i] = str(n * 1000)
    return cikti


def sayilar(s: str) -> list[str]:
    return sorted(k for k in kelimeler(s) if re.fullmatch(r"\d+(p\d+[tm]?)?", k))


def fark(metin: str, duyulan: str) -> float:
    """Kelime farkı; sayılar (yıl, süre, kişi sayısı) uyuşmuyorsa 1: bir yanlış yıl kelime oranında kaybolup geçiyordu
    (pilotta "1906", fark 0,048)."""
    a, b = kelimeler(metin), kelimeler(duyulan)
    if not a:
        return 0.0
    if sayilar(metin) != sayilar(duyulan):
        return 1.0
    return 1 - difflib.SequenceMatcher(None, a, b).ratio()


def wav_oku(yol: Path) -> np.ndarray:
    with wave.open(str(yol)) as w:
        ham = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32767
        sr = w.getframerate()
    if sr != SR:
        x = np.linspace(0, len(ham) - 1, int(len(ham) * SR / sr))
        ham = np.interp(x, np.arange(len(ham)), ham).astype(np.float32)
    return ham


def wav_yaz(yol: Path, x: np.ndarray) -> None:
    yol.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(yol), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def sessizlik_kirp(x: np.ndarray, esik: float = 0.01) -> np.ndarray:
    """Baştaki/sondaki sessizliği at (Chatterbox parça sonuna değişken uzunlukta boşluk bırakıyor)."""
    i = np.flatnonzero(np.abs(x) > esik)
    if not len(i):
        return x
    pay = int(0.04 * SR)
    return x[max(i[0] - pay, 0) : i[-1] + pay]


def referans(ses: str, dizin: Path) -> Path:
    yol = dizin / f"referans_{ses}.wav"
    if not yol.exists():
        from kokoro_onnx import Kokoro

        from otomat.modeller import kokoro_dosyalari

        model, sesler = kokoro_dosyalari(KOK / "modeller")
        x, sr = Kokoro(str(model), str(sesler)).create(
            REFERANS_METNI, voice=ses, speed=1.0, lang="en-gb" if ses.startswith("b") else "en-us"
        )
        wav_yaz(
            yol, x if sr == SR else np.interp(np.linspace(0, len(x) - 1, int(len(x) * SR / sr)), np.arange(len(x)), x)
        )
    return yol


def _uret_qwen(isler: list[dict], konusmaci: str, dizin: Path) -> None:
    bekleyen = [i for i in isler if not Path(i["hedef"]).exists()]
    if not bekleyen:
        return
    gorev = dizin / "qwen_is.json"
    gorev.write_text(json.dumps({"model": QWEN_MODEL, "konusmaci": konusmaci, "isler": bekleyen}), encoding="utf-8")
    subprocess.run([str(QWEN_PY), "-I", str(Path(__file__).with_name("qwen_isci.py")), str(gorev)], check=True)


def _uret_ming(isler: list[dict], ses: str, dizin: Path) -> None:
    bekleyen = [i for i in isler if not Path(i["hedef"]).exists()]
    if not bekleyen:
        return
    gorev = dizin / "ming_is.json"
    gorev.write_text(json.dumps({"ses": ses, "isler": bekleyen}), encoding="utf-8")
    komut = [str(MING_PY), "-I", str(Path(__file__).with_name("ming_isci.py")), str(gorev)]
    # 11-26: iki Ming süreci aynı anda GPU'dayken yükleme erişim ihlaliyle düştü (0xC0000005). İşçi bitmiş parçaları
    # atladığı için yeniden çağırmak kaldığı yerden sürer.
    for deneme in range(3):
        if subprocess.run(komut).returncode == 0:
            return
        print(f"Ming işçisi düştü (deneme {deneme + 1}/3), yeniden", flush=True)
    raise RuntimeError("Ming işçisi üç kez düştü")


def blok_arasi(onceki: str, sonraki: str, temel: float) -> float:
    """Sahneler arası sessizlik metne göre değişir: anlatıcı sorudan sonra bekler, iki noktadan ya da "and/but" ile
    süren cümlede bekletmez. Sabit 0,38 sn her sahnede aynı ritmi kuruyordu (11-26: "AI olduğu belli")."""
    son = onceki.rstrip()[-1:] if onceki.strip() else ""
    ara = temel
    if son == "?":
        ara += 0.22
    elif son in (":", ",") or re.match(r"(?i)(and|but|so|or)\b", sonraki.strip()):
        ara -= 0.12
    elif son == "!" or len(onceki.split()) <= 4:  # kısa vurgulu cümle yerine otursun
        ara += 0.12
    iz = int(hashlib.sha1((onceki + sonraki).encode()).hexdigest()[:4], 16) / 0xFFFF  # tekrarlanabilir küçük oynama
    return round(max(0.12, ara + (iz - 0.5) * 0.12), 3)


def cumle_arasi(onceki: str, sonraki: str, sahne_siniri: bool = False) -> float:
    """İnsan anlatıcı gibi cümle arası nefes: uzun cümleden sonra daha uzun, sorudan sonra bekler, kısa vurucu cümleden
    önce dramatik durak, "and/but/so" ile süren ya da iki nokta/virgülle biten cümlede kısa; sahne geçişinde biraz
    fazla. Üstüne tekrarlanabilir ±0,18 sn oynama. 11-30 ölçümü (Wu-Tang açılışı): duraklama sapması 0,13 → 0,23 sn,
    ortalama 0,48 sn (LibriVox insan okumaları: sapma 0,33-0,56, ortalama 0,44-0,88)."""
    n_on, n_son = len(onceki.split()), len(sonraki.split())
    baglac = re.match(r"(?i)(and|but|so|or)\b", sonraki.strip())
    ara = 0.30 + min(n_on, 30) * 0.012
    if onceki.rstrip().endswith("?"):
        ara += 0.25
    if onceki.rstrip().endswith((":", ",")):
        ara -= 0.15
    if baglac:
        ara -= 0.15
    elif n_son <= 5:
        ara += 0.22
    if sahne_siniri:
        ara += 0.12
    return round(max(0.14, ara + (_oynama(onceki, sonraki) - 0.5) * 0.36), 3)


@dataclass(frozen=True)
class Ritim:
    """Anlatı ritmi son işlemi (araştırma 19, 12-09). Başarılı yüzsüz belgesel kanallarının anlatıcısı (çoğu sentetik)
    tınıyla değil ritimle insan gibi duruyor: 140-150 kelime/dk ve 80 sn'de 9-11 kez ~1 sn nefes. Bizim hat 164
    kelime/dk okuyup cümle arasını hep aynı boyda tutuyordu. Tempo pitch'i bozmadan düşer (atempo), boşluk metnin
    yapısına göre kurulur ve dijital sessizlik yerine -58 dB oda tonu olur (kesik kesik duyulmasın)."""

    tempo: float = 0.93
    oda_db: float = -58.0


SOZ_DEVAM = re.compile(r"(?:But|And|Then|Here's|So|Yet)\b")


def anlati_arasi(onceki: str, sonraki: str, sinir: str = "cumle") -> float:
    """Ritim açıkken iki cümle arası (sn). `sinir`: "cumle" (sahne içi), "sahne" (sahne geçişi), "bolum".
    Sahne geçişi paragraf sonu gibi davranır (sahne ~20 kelime, ~9 sn: 80 sn'de ~9 uzun durak, ölçülen çıta); sahne
    cümle ortasında bitiyorsa (virgül, iki nokta, noktalamasız) nefes kısa kalır."""
    o = _oynama(onceki, sonraki)
    son = onceki.rstrip()[-1:] if onceki.strip() else ""
    n = len(onceki.split())
    if sinir == "bolum":
        return round(1.8 + 0.5 * o, 3)
    if son in (",", ":", ";", "-", "—") or (son and son not in ".?!\"'”’"):
        return round(0.28 + 0.14 * o, 3)
    if sinir == "sahne":
        g = 0.95 + 0.3 * o if son == "?" else 0.8 + 0.35 * o
    elif son == "?":
        g = 0.75 + 0.25 * o
    elif n <= 6:
        g = 0.62 + 0.25 * o
    else:
        g = 0.48 + 0.28 * o
    if SOZ_DEVAM.match(sonraki.strip()):
        g += 0.12
    return round(g, 3)


def oda_tonu(n: int, db: float = -58.0, tohum: int = 0) -> np.ndarray:
    """Yumuşak (alçak geçiren) gürültü: boşluk dijital sıfır olunca anlatım kesik kesik duyuluyordu."""
    r = np.random.default_rng(tohum + n).standard_normal(n).astype(np.float32)
    r = np.convolve(r, np.ones(40, np.float32) / 40, mode="same")
    return (r / (np.abs(r).max() + 1e-9) * 10 ** (db / 20)).astype(np.float32)


def tempo_uygula(x: np.ndarray, tempo: float) -> np.ndarray:
    """Perdeyi değiştirmeden tempo (ffmpeg atempo, bellekte)."""
    if abs(tempo - 1.0) < 1e-3 or not len(x):
        return x
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af",
                        f"atempo={tempo}", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-"],
                       input=x.astype("<f4").tobytes(), capture_output=True, check=True)  # fmt: skip
    return np.frombuffer(r.stdout, dtype="<f4").astype(np.float32)


def _oynama(onceki: str, sonraki: str) -> float:
    """0-1 arası, metinden türeyen (tekrarlanabilir) oynama."""
    return int(hashlib.sha1((onceki + "|" + sonraki).encode()).hexdigest()[:4], 16) / 0xFFFF


def _uret(isler: list[dict], ref: Path, dizin: Path) -> None:
    bekleyen = [i for i in isler if not Path(i["hedef"]).exists()]
    if not bekleyen:
        return
    gorev = dizin / "chatterbox_is.json"
    gorev.write_text(
        json.dumps({"ref": str(ref), "exaggeration": 0.5, "cfg": 0.5, "isler": bekleyen}), encoding="utf-8"
    )
    subprocess.run([str(CHATTERBOX_PY), str(Path(__file__).with_name("cb_isci.py")), str(gorev)], check=True)


def seslendir(
    bloklar: list[tuple[int, str]],
    ses: str,
    dizin: Path,
    aralar: tuple[float, float, float] | None = None,
    motor: str = "chatterbox",
    tonlar: list[str] | None = None,
    ritim: Ritim | None = None,
) -> tuple[Path, list[Zaman], list[dict]]:
    """bloklar: (bölüm no, anlatım). Tek WAV + blok başına zaman aralığı + parça denetim kaydı döner.

    aralar: (parça, blok, bölüm) arası sessizlik; verilmezse filmin sabitleri (trend hattı daha sıkı tempo ister).
    motor: "chatterbox" (film; `ses` Kokoro referans sesi), "qwen" (`ses` Qwen konuşmacısı, `tonlar` blok başına
    doğal dil ton talimatı) ya da "ming" (trend; `ses` Ming hazır sesi, ör. UK_George; ton talimatı almaz)."""
    from faster_whisper import WhisperModel

    ara_parca, ara_blok, ara_bolum = aralar or (ARA_PARCA, ARA_BLOK, ARA_BOLUM)
    dizin.mkdir(parents=True, exist_ok=True)
    ref = referans(ses, dizin) if motor == "chatterbox" else None
    sinirlar = {"qwen": QWEN_PARCA_KELIME, "ming": MING_PARCA_KELIME, "eleven": ELEVEN_PARCA_KELIME}
    sinir = sinirlar.get(motor, PARCA_KELIME)
    parcalar = [(bi, pi, p) for bi, (_, metin) in enumerate(bloklar) for pi, p in enumerate(parcala(metin, sinir))]
    secim: dict[tuple[int, int], tuple[float, Path]] = {}
    kayit: list[dict] = []
    whisper = WhisperModel("small.en", device="cpu", compute_type="int8")
    acik = parcalar
    for deneme in range(DENEME):
        isler = []
        for bi, pi, p in acik:
            metin = soylenis(p)
            ton = (tonlar[bi] if tonlar and bi < len(tonlar) else "") if motor == "qwen" else ""
            # metin ya da ton değişince eski ses kullanılmasın
            anahtar = f"{motor}|{ses}|{metin}|{ton}" if motor in ("qwen", "ming", "eleven") else metin
            iz = hashlib.sha1(anahtar.encode()).hexdigest()[:8]
            isler.append({"metin": metin, "hedef": str(dizin / f"p{bi:03d}_{pi}_{deneme}_{iz}.wav"), "tohum": deneme,
                          "ton": ton})  # fmt: skip
        if motor == "qwen":
            _uret_qwen(isler, ses, dizin)
        elif motor == "ming":
            _uret_ming(isler, ses, dizin)
        elif motor == "eleven":
            from otomat.film import eleven

            eleven.uret(isler, ses)
        else:
            _uret(isler, ref, dizin)  # type: ignore[arg-type]
        kalan = []
        for (bi, pi, p), is_ in zip(acik, isler, strict=True):
            x = wav_oku(Path(is_["hedef"]))
            duyulan = " ".join(s.text for s in whisper.transcribe(_16k(x), language="en")[0])
            f = fark(p, duyulan)
            kayit.append({"blok": bi, "parca": pi, "deneme": deneme, "fark": round(f, 3), "duyulan": duyulan.strip()})
            if (bi, pi) not in secim or f < secim[(bi, pi)][0]:
                secim[(bi, pi)] = (f, Path(is_["hedef"]))
            if f > HATA_ESIGI:
                kalan.append((bi, pi, p))
        acik = kalan
        if not acik:
            break
    if yanlis := [(bi, pi) for (bi, pi), (f, _) in secim.items() if f >= 1.0]:
        raise AnlatimHatasi(f"{DENEME} denemede sayısı doğru okunmayan parça: {yanlis} (ses/denetim.json)", kayit)
    metinler = {(bi, pi): p for bi, pi, p in parcalar}

    def bosluk(sn: float) -> np.ndarray:
        n = int(sn * SR)
        return oda_tonu(n, ritim.oda_db, len(toplam)) if ritim else np.zeros(n, np.float32)

    toplam: list[np.ndarray] = []
    zamanlar, an = [], 0.0
    for bi, (bolum, _) in enumerate(bloklar):
        if bi:
            ara = ara_bolum if bolum != bloklar[bi - 1][0] else ara_blok
            son_cumle = parcala(bloklar[bi - 1][1], 1)[-1:] or [""]
            ilk_cumle = parcala(bloklar[bi][1], 1)[:1] or [""]
            if ritim:
                ara = anlati_arasi(son_cumle[0], ilk_cumle[0], "bolum" if bolum != bloklar[bi - 1][0] else "sahne")
            elif motor in ("ming", "eleven") and bolum == bloklar[bi - 1][0]:
                ara = cumle_arasi(son_cumle[0], ilk_cumle[0], sahne_siniri=True)
            toplam.append(bosluk(ara))
            an += len(toplam[-1]) / SR
        bas = an
        pis = sorted(pi for b, pi in secim if b == bi)
        for j, pi in enumerate(pis):
            x = sessizlik_kirp(wav_oku(secim[(bi, pi)][1]))
            if ritim:
                x = tempo_uygula(x, ritim.tempo)
            toplam.append(x)
            an += len(x) / SR
            if j < len(pis) - 1:
                ara_p = ara_parca
                if ritim:
                    ara_p = anlati_arasi(metinler[(bi, pi)], metinler[(bi, pis[j + 1])])
                elif motor in ("ming", "eleven"):
                    ara_p = cumle_arasi(metinler[(bi, pi)], metinler[(bi, pis[j + 1])])
                toplam.append(bosluk(ara_p))
                an += len(toplam[-1]) / SR
        zamanlar.append(Zaman(round(bas, 3), round(an, 3)))
    yol = dizin / "anlatim.wav"
    wav_yaz(yol, np.concatenate(toplam))
    return yol, zamanlar, kayit


def _16k(x: np.ndarray) -> np.ndarray:
    n = int(len(x) * 16000 / SR)
    return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)
