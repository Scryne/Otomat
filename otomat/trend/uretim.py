"""Trend videosu uçtan uca: seçim → kaynak → senaryo → ses+zaman → kurgu → render → ses seviyesi → metadata.

Her aşama çıktısını `calisma/trend/<id>/` altına yazar; yeniden koşunca biten aşama atlanır (uzun işlerde yarıda
kalınca baştan başlamasın). Kullanım:

    uv run --extra ses python -m otomat.trend.uretim           # radar + editör günün konusunu seçer
    uv run python -m otomat.trend.uretim --konu "Grand Theft Auto VI"   # konu elle
    uv run python -m otomat.trend.uretim --id 2026-11-20-gta-vi        # var olan işi sürdür
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from otomat.ayarlar import KOK
from otomat.trend import kurgu, medya, profil
from otomat.trend.llm import Oturum

PROFIL = profil.aktif()  # trend ya da tarih kanalı (OTOMAT_TREND_KANAL)
CALISMA = PROFIL.calisma
GECMIS = PROFIL.gecmis
KANAL_ADI = PROFIL.ad


def _slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:40]


def _yaz(yol: Path, veri) -> None:
    yol.parent.mkdir(parents=True, exist_ok=True)
    yol.write_text(json.dumps(veri, ensure_ascii=False, indent=1, default=str), encoding="utf-8")


def _oku(yol: Path):
    return json.loads(yol.read_text(encoding="utf-8"))


def gecmis() -> list[str]:
    return _oku(GECMIS) if GECMIS.exists() else []


# ------------------------------------------------------------------------------------------------- aşamalar
def asama_secim(d: Path, oturum: Oturum, konu: str | None) -> dict:
    yol = d / "secim.json"
    if yol.exists():
        return _oku(yol)
    if konu and PROFIL.uzun:  # uzun belgesel: konunun araştırma planı (ilgili makaleler, Commons aramaları)
        from otomat.trend import belgesel

        secim = belgesel.hazirlik(oturum, konu)
        _yaz(yol, secim)
        return secim
    if konu:
        secim = {"secim": {"hikaye": konu, "wiki_baslik": konu, "ilgili": [], "neden": "", "aci": "",
                           "gorsel_aramalari": [konu]}}  # fmt: skip
        _yaz(yol, secim)
        return secim
    if PROFIL.uzun:  # uzun belgesel: büyük konu havuzu + editör + araştırma planı (belgesel.py)
        from otomat.trend import belgesel

        secim = belgesel.sec(oturum, gecmis())
        _yaz(yol, secim)
        return secim
    if PROFIL.konu == "havuz":  # tarih kanalı: sabit havuz + editör (tarih.py)
        from otomat.trend import tarih

        secim = tarih.sec(oturum, gecmis())
        _yaz(yol, secim)
        return secim
    from otomat.trend import secici

    zengin = secici.adaylar()
    secim = secici.sec(oturum, zengin, gecmis())
    secici.kaydet(d / "adaylar.json", zengin, secim)
    _yaz(yol, secim)
    return secim


def asama_kaynak(d: Path, secim: dict) -> dict:
    yol = d / "kaynak.json"
    if yol.exists():
        return _oku(yol)
    from otomat.trend import kaynak

    s = secim["secim"]
    u = PROFIL.uzun
    if u:
        from otomat.trend import belgesel
    wiki = kaynak.wiki_metin(s["wiki_baslik"])
    ilgili = []
    for b in s.get("ilgili", [])[: belgesel.ILGILI_EN_COK if u else 3]:
        try:
            ilgili.append(kaynak.wiki_metin(b))
        except Exception:  # noqa: BLE001
            pass
    haber = kaynak.haberler(s.get("hikaye") or wiki.baslik, gun=4, en_cok=20) if PROFIL.haber else []
    if PROFIL.haber and len(haber) < 5:
        haber += [h for h in kaynak.haberler(wiki.baslik, gun=4, en_cok=20) if h.url not in {x.url for x in haber}]
    # görseller: makalelerdeki serbest dosyalar + editörün aramaları
    dosyalar = list(dict.fromkeys(wiki.dosyalar + [f for w in ilgili for f in w.dosyalar]))
    gruplar = [kaynak.commons_dosyalar(dosyalar) if dosyalar else []]
    for q in (s.get("gorsel_aramalari") or [])[: belgesel.ARAMA_EN_COK if u else 8]:
        try:
            gruplar.append(kaynak.commons_ara(q, n=30 if u else 12))
        except Exception:  # noqa: BLE001
            gruplar.append([])
    # çeşitlilik: makale görselleri en çok 10, her arama en çok 4; kalan yer sırayla doldurulur (uzun belgeselde
    # makale görselleri 60, arama 6, tavan 260)
    tavan = belgesel.GORSEL_TAVAN if u else 48
    gorulen, gorseller = set(), []
    for tur in range(3):
        for gi, grup in enumerate(gruplar):
            kota = ((60 if u else 10) if gi == 0 else (8 if u else 4)) if tur == 0 else (4 if u else 3)
            alinan = 0
            for g in grup:
                if alinan >= kota or len(gorseller) >= tavan:  # süzgeç (gorsel_suz) ilgisizleri sonra atar
                    break
                if g.dosya in gorulen or not kaynak.gorsel_uygun(g):
                    continue
                gorulen.add(g.dosya)
                gorseller.append(g)
                alinan += 1
    ham = d / "gorsel_ham"
    indirilen = []
    for g in gorseller:
        try:
            yol_g = kaynak.gorsel_indir(g, ham)
            indirilen.append({**g.__dict__, "yerel": str(yol_g)})
        except Exception:  # noqa: BLE001
            pass
    indirilen = medya.yakin_kopyalari_ele(indirilen)
    veri = {"wiki": wiki.__dict__, "ilgili": [w.__dict__ for w in ilgili],
            "haberler": [h.__dict__ for h in haber], "gorseller": indirilen}  # fmt: skip
    _yaz(yol, veri)
    return veri


def gorsel_suz(oturum: Oturum, hikaye: str, kay: dict, en_az: int = 6) -> dict:
    """Konuyla ilgisiz görselleri senaryodan önce havuzdan atar (`gorsel_secici`: görüntü modeli kontak sayfalarına
    bakar, düşerse başlıkla seçilir). 11-26 Riemann havuzu: 32 görselin ~10'u Kentucky tarihi, 1914 havacıları, aynı
    savaş anıtının dört karesi; başlığı masum ama içeriği savaş yıkıntısı olan fotoğraf yalnız görüntüyle yakalandı.
    Model yanıt vermezse ya da 6'dan az bırakırsa havuz olduğu gibi kalır; az ama doğru görselin boşluğunu stok video
    doldurur."""
    from otomat.trend import gorsel_secici
    from otomat.trend import senaryo as senaryo_m

    g = kay["gorseller"]
    liste = senaryo_m.gorsel_listesi([_gorsel_nesne(x) for x in g])
    try:
        if PROFIL.uzun and len(g) > 64:  # uzun belgesel: 64'lük partiler (tek çağrıda 260 görsel dikkat dağıtır)
            tut, gruplar = set(), []
            for bas in range(0, len(g), 64):
                parti = g[bas : bas + 64]
                pl = senaryo_m.gorsel_listesi([_gorsel_nesne(x) for x in parti])
                t, gr = gorsel_secici.goruntuyle_sec(oturum, hikaye, pl, [Path(x["yerel"]) for x in parti])
                tut |= {bas + i for i in t}
                gruplar += [[bas + i for i in grup] for grup in gr]
                print(f"görsel süzme parti {bas // 64 + 1}: {len(parti)} → {len(t)}", flush=True)
        else:
            tut, gruplar = gorsel_secici.goruntuyle_sec(oturum, hikaye, liste, [Path(x["yerel"]) for x in g])
        yol = "görüntü"
    except Exception as e:  # noqa: BLE001 — görüntü modeli düşerse başlıkla
        print(f"görsel süzme (görüntü) düştü: {str(e)[:120]}", flush=True)
        try:
            tut, gruplar = gorsel_secici.basliktan_sec(oturum, hikaye, liste, len(g))
            yol = "başlık"
        except Exception as e2:  # noqa: BLE001
            print(f"görsel süzme atlandı: {str(e2)[:120]}", flush=True)
            return {**kay, "suzuldu": True, "suzgec_kalan": len(g) // 2}  # süzgeç ölçülen havuzların ~yarısını tutar
    grup_ad = {i: f"k{n + 1}" for n, grup in enumerate(gruplar) for i in grup}
    kalan = [{**x, "grup": grup_ad[i]} if i in grup_ad else x for i, x in enumerate(g) if i in tut]
    etkin = etkin_gorsel(kalan)
    if len(kalan) < en_az:
        print(f"görsel süzme {len(kalan)} bırakıyordu (< {en_az}), havuz korunur", flush=True)
        return {**kay, "suzuldu": True, "suzgec_kalan": etkin}
    print(f"görsel süzme ({yol}): {len(g)} → {len(kalan)} ({len(gruplar)} benzer grup, etkin {etkin})", flush=True)
    return {**kay, "gorseller": kalan, "suzuldu": True, "suzgec_kalan": etkin}


GRUP_DEGERI = 1.5  # benzer grup (aynı binanın dört karesi) süre ve konu eşiğinde ~1,5 görsel sayılır


def etkin_gorsel(gorseller: list[dict]) -> int:
    """Süre bütçesi ve konu eşiği için görsel sayısı: tekil görsel 1, her benzer grup GRUP_DEGERI."""
    tekil = sum(1 for x in gorseller if not x.get("grup"))
    grup = len({x["grup"] for x in gorseller if x.get("grup")})
    return int(tekil + GRUP_DEGERI * grup)


GORSEL_EN_AZ = 10  # konunun kabulü için süzgeçten geçen görsel (altında video ~5 dk'nın altına iner ya da tekrar eder)
GORSEL_SON_CARE = 8  # hiçbir aday eşiği geçmezse en zengin havuz bu sayıdaysa yine kullanılır; altı: o gün video yok
if PROFIL.uzun:  # 30-35 dk ~220 sahne, ~%20 stok, görsel en çok 4 kez ve 15 sahne arayla: ~55 etkin görselin altında
    GORSEL_EN_AZ, GORSEL_SON_CARE = 60, 48  # tekrar göze batar (12-10 Pompeii süzgeçten etkin 67 ile geçti)


def suzgec_hikayesi(aday: dict) -> str:
    """Görsel süzgecine giden hikâye: başlık + açı + adı geçen kişiler/yerler. 11-27 Wu-Tang: süzgeç yalnız "Wu-Tang
    Clan's NFL Thanksgiving halftime takeover" başlığını gördü, tezin ikinci kahramanı Chad Smith'in 5 fotoğrafını
    "hikâyede adı geçmeyen kişi" diye attı; yazar onun çocukluğunu Ghostface Killah fotoğrafıyla anlattı (22 P0)."""
    adlar = [str(b).replace("_", " ") for b in [aday.get("wiki_baslik"), *(aday.get("ilgili") or [])] if b]
    parca = [aday.get("hikaye") or "", aday.get("aci") or ""]
    if adlar:
        parca.append("Named in this story: " + ", ".join(dict.fromkeys(adlar)))
    if aday.get("gorsel_aramalari"):
        parca.append("The editor wants pictures of: " + "; ".join(aday["gorsel_aramalari"][:8]))
    return "\n".join(x for x in parca if x)


def konu_kaynak(d: Path, oturum: Oturum, secim: dict) -> tuple[dict, dict]:
    """Editörün seçimi + yedekleri arasından görsel havuzu yeten ilk konu. 11-27: Miss Universe 11, Riemann 9 görselle
    6-9 dakikaya yayıldı; fotoğraflar 5-9 kez döndü. Havuz yazımdan önce ölçülür, yetmeyen konu yedeğe bırakılır.
    Dönüş: (seçim, kaynak). Reddedilenlerin kaynağı `kaynak_red_<n>.json` olarak kalır."""
    if secim.get("gorsel_onay") or (d / "senaryo.json").exists():
        kay = asama_kaynak(d, secim)
        if not kay.get("suzuldu"):
            kay = gorsel_suz(oturum, suzgec_hikayesi(secim["secim"]), kay)
            _yaz(d / "kaynak.json", kay)
        return secim, kay
    yedek = [y for y in secim.get("yedekler") or [] if isinstance(y, dict) and y.get("wiki_baslik")]
    adaylar = [secim["secim"], *yedek]
    olculen: list[tuple[int, int]] = []  # (süzgeçten geçen, aday sırası)
    for n, aday in enumerate(adaylar):
        s = {**secim, "secim": aday}
        (d / "kaynak.json").unlink(missing_ok=True)
        try:
            kay = asama_kaynak(d, s)
        except Exception as e:  # noqa: BLE001 — makalesi açılmayan aday atlanır
            print(f"konu adayı atlandı ({aday.get('hikaye')}): {str(e)[:120]}", flush=True)
            continue
        if not kay.get("suzuldu"):
            kay = gorsel_suz(oturum, suzgec_hikayesi(aday), kay)
            _yaz(d / "kaynak.json", kay)
        kalan = kay.get("suzgec_kalan") or 0
        print(f"konu adayı {n}: {aday['hikaye']} → {kalan} görsel", flush=True)
        if kalan >= GORSEL_EN_AZ:
            secim = {**s, "gorsel_onay": True}
            _yaz(d / "secim.json", secim)
            return secim, kay
        olculen.append((kalan, n))
        (d / "kaynak.json").replace(d / f"kaynak_red_{n}.json")
    if not olculen or max(olculen)[0] < GORSEL_SON_CARE:
        raise RuntimeError(f"hiçbir konu adayının görsel havuzu yetmedi: {olculen}")
    _, n = max(olculen)
    (d / f"kaynak_red_{n}.json").replace(d / "kaynak.json")
    secim = {**secim, "secim": adaylar[n], "gorsel_onay": True}
    _yaz(d / "secim.json", secim)
    print(f"konu: eşiği geçen yok, en zengin havuz seçildi ({adaylar[n]['hikaye']})", flush=True)
    return secim, _oku(d / "kaynak.json")


def _wiki_nesne(dct: dict):
    from otomat.trend.kaynak import WikiMetin

    return WikiMetin(**dct)


def _haber_nesne(dct: dict):
    from otomat.trend.kaynak import Haber

    return Haber(**{**dct, "zaman": dt.datetime.fromisoformat(str(dct["zaman"]))})


def _gorsel_nesne(dct: dict):
    from otomat.trend.kaynak import Gorsel

    alanlar = {f.name for f in __import__("dataclasses").fields(Gorsel)}  # yerel/hazir/grup gibi iş alanları düşer
    return Gorsel(**{k: v for k, v in dct.items() if k in alanlar})


def asama_senaryo(d: Path, oturum: Oturum, secim: dict, kay: dict) -> dict:
    yol = d / "senaryo.json"
    if yol.exists():
        return _oku(yol)
    from otomat.trend import senaryo

    wiki = _wiki_nesne(kay["wiki"])
    haber = [_haber_nesne(h) for h in kay["haberler"]]
    if PROFIL.uzun:
        from otomat.trend import belgesel

        ek_k, paket_k = belgesel.EK_MAKALE_KARAKTER, belgesel.KAYNAK_KARAKTER
    else:
        ek_k, paket_k = 5000, 32000
    ek = [(f"https://en.wikipedia.org/wiki/{w['baslik'].replace(' ', '_')}", w["metin"][:ek_k]) for w in kay["ilgili"]]
    metin, bag = senaryo.kaynak_paketi(wiki, haber, ek, en_cok_karakter=paket_k, ek_karakter=ek_k,
                                       wiki_pay=0.4 if PROFIL.uzun else 0.8)  # fmt: skip
    gorsel = [_gorsel_nesne(g) for g in kay["gorseller"]]
    gmetin = senaryo.gorsel_listesi(gorsel)
    s = secim["secim"]
    kayit: list = []
    sen = senaryo.uret(oturum, {"ad": s["hikaye"], "neden": s.get("neden", ""), "aci": s.get("aci", "")}, metin,
                       gmetin, len(gorsel), kayit=kayit, dizin=d, butce=kay.get("suzgec_kalan"))  # fmt: skip
    _yaz(d / "senaryo_kayit.json", {"kayit": kayit, "kaynak_bag": bag, "kullanim": oturum.kullanim})
    (d / "kaynak_paketi.txt").write_text(metin + "\n\n" + gmetin, encoding="utf-8")
    son = kayit[-1] if kayit else {}
    if any("kesit" in k for k in son.get("kod") or []):  # kesit eksiği Shorts sayısını azaltır, videoyu durdurmaz
        from otomat.trend.senaryo import kesit_sec

        sen["kesitler"] = kesit_sec(oturum, sen["sahneler"])
        son["kod"] = [k for k in son["kod"] if "kesit" not in k]
    # ritim ve kalıp bulguları onarım turlarında düzeltilir; kalanı videoyu durdurmaz, kayda geçer (11-27)
    if yumusak := [k for k in son.get("kod") or [] if k.startswith(("ritim:", "kalıp:"))]:
        print(f"senaryo uyarı ({len(yumusak)}): {yumusak[:4]}", flush=True)
        son["kod"] = [k for k in son["kod"] if k not in yumusak]
    if son.get("kod"):
        _yaz(d / "senaryo_kusurlu.json", sen)
        raise RuntimeError(f"senaryo kod kapısından geçmedi: {son['kod'][:6]}")
    _yaz(yol, sen)
    return sen


def asama_ses(d: Path, sen: dict) -> dict:
    yol = d / "zaman.json"
    if yol.exists():
        return _oku(yol)
    from otomat.film.anlatim import AnlatimHatasi
    from otomat.trend import zamanla

    try:
        z = zamanla.seslendir_ve_zamanla(sen["sahneler"], d / "ses")
    except AnlatimHatasi as e:  # hata mesajı bu dosyayı gösteriyor; yazılmıyordu (12-02 teşhisi elle Whisper'la)
        _yaz(d / "ses" / "denetim.json", e.kayit)
        raise
    _yaz(yol, z)
    return z


def _en_az_gorsel(onceki: list[dict], sonraki: list[dict], n: int, izin: set[int] | None = None) -> int:
    """Plan sahneleri (`assets/img/gNN.jpg`) ve kalan senaryo sahneleri (`GNN`) içinde en az görünen görselin sırası;
    bir önceki ve bir sonraki sahnedekiler hariç. Havuz boşsa -1."""
    import collections

    say: collections.Counter = collections.Counter()
    for p in onceki:
        if (g := p.get("gorsel")) and not p.get("klip"):
            say[int(str(g).rsplit("/g", 1)[-1][:2]) - 1] += 1
    for sh in sonraki:
        if (g := str(sh.get("gorsel") or ""))[1:].isdigit() and not sh.get("klip"):
            say[int(g[1:]) - 1] += 1
    yasak = set()
    if onceki and (g := onceki[-1].get("gorsel")):
        yasak.add(int(str(g).rsplit("/g", 1)[-1][:2]) - 1)
    if sonraki and (g := str(sonraki[0].get("gorsel") or ""))[1:].isdigit():
        yasak.add(int(g[1:]) - 1)
    serbest = [k for k in range(n) if izin is None or k in izin]
    adaylar = [k for k in serbest if k not in yasak] or serbest
    return min(adaylar, key=lambda k: (say[k], k)) if adaylar else -1


def kisi_izni(sen: dict, metin: str, konu: str, n: int) -> set[int]:
    """Yedek olarak gösterilebilecek fotoğraflar: kişisiz ya da kişisi sahnede/konuda adıyla geçen (görsel
    eşleştirmenin kişi haritası). 11-28 Wu-Tang v5: en az kullanılan yedek, Ol' Dirty Bastard'ın hapis satırına
    Chad Smith'i, Chad Smith'in zaman çizelgesine RZA'yı koydu."""
    from otomat.trend import senaryo as senaryo_m

    kisiler = sen.get("gorsel_kisiler") or {}
    return {k for k in range(n) if senaryo_m._kisi_uygun(kisiler.get(f"G{k + 1}"), metin, konu)}


def onar_izni(sen: dict, sh: dict, n: int) -> set[int]:
    """Eleştirmenin reddettiği görselin yerine geçebilecekler: kişisiz ya da kişisi sahnenin kendi metninde adıyla
    geçen.
    Videonun konusu olan kişi burada serbest değil: 12-05 Dune'da Bonet'nin "explicit scene with him" (Mickey Rourke)
    satırına Jason Momoa'nın fotoğrafı geldi. İlgisiz bir manzara yanlış kişiden iyidir."""
    from otomat.trend import senaryo as senaryo_m

    return kisi_izni(sen, senaryo_m.kisi_baglami(sh, "")[0], "", n)


_AD_DISI = frozenset({"file", "the", "and", "new", "with", "from", "for", "jpg", "png", "jpeg", "copie", "dsc"})
ILGILI_EN_COK = 3  # ad eşleşmesiyle seçilen yedek fotoğraf en çok bu kadar sahnede


def ad_sozcukleri(dosya: str) -> set[str]:
    """Commons dosya adındaki özel ad gibi sözcükler (büyük harfle başlayan, ≥3 harf), küçük harfle."""
    ad = dosya.removeprefix("File:").rsplit(".", 1)[0]
    return {w.lower() for w in re.findall(r"[A-ZÀ-Þ][\w']{2,}", ad)} - _AD_DISI  # "Smith-Rio" → smith, rio


AD_GORSEL_EN_COK = 8  # anlatımdaki adlar için en çok bu kadar sayfa görseli eklenir
_CUMLE_BASI = frozenset(
    "a an the if so but and or nor yet in on at by for from with as when while after before then now this that these "
    "those his her its their our your my what which who how why where picture imagine alongside over under into one "
    "today later much even still just there here it he she they we you i".split()
)
_AD_KALIBI = re.compile(
    r"[A-ZÀ-Þ][\w'’-]+(?:\s+(?:of the|of|de|del|la|von|van|the)\s+[A-ZÀ-Þ][\w'’-]+|\s+[A-ZÀ-Þ][\w'’-]+)+"
)


def anlatim_adlari(sen: dict, konu: str = "") -> list[str]:
    """Anlatımda geçen çok sözcüklü özel adlar ("Sarcophagus of the Spouses", "Peplos Kore"), sıklığa göre.
    Cümle başındaki sıradan sözcük ("Alongside Kroisos") metinde küçük harfle de geçiyorsa düşer."""
    metinler = [str(sh.get("anlatim") or "") for sh in sen.get("sahneler") or []]
    kucuk = {w for m in metinler for w in re.findall(r"\b[a-z][\w'-]*", m)}
    sayac: dict[str, int] = {}
    for m in metinler:
        for bul in _AD_KALIBI.finditer(m):
            parca = re.sub(r"['’]s$", "", bul.group(0)).split()
            while parca and (parca[0].lower() in kucuk or parca[0].lower() in _CUMLE_BASI):
                parca = parca[1:]
            while parca and parca[-1].lower() in {"of", "the", "de", "la"}:
                parca = parca[:-1]
            if len(parca) < 2:
                continue
            ad = " ".join(parca)
            if ad.lower() != konu.lower():
                sayac[ad] = sayac.get(ad, 0) + 1
    return sorted(sayac, key=lambda a: (-sayac[a], a))


def ad_gorselleri_ekle(d: Path, sen: dict, kay: dict, konu: str = "") -> list[str]:
    """Anlatımda adı geçen ama havuzda fotoğrafı olmayan eser/kişi/yerin Wikipedia ana görselini havuzun SONUNA ekler
    (G numaraları kaymaz; sonraki anlamla eşleştirme kullanır). 11-30 Archaic smile: anlatım "Sarcophagus of the
    Spouses"u anlatırken havuzda yoktu, ekranda bronz kouros ve sfenks vardı (eleştirmen 4 P0). Bir kez, kayıtlı."""
    if "ad_gorselleri" in kay:
        return kay["ad_gorselleri"]
    from otomat.trend import kaynak

    havuz = [ad_sozcukleri(g.get("dosya", "")) | set(re.findall(r"[a-z]+", g.get("dosya", "").lower()))
             for g in kay["gorseller"]]  # fmt: skip
    adlar = [a for a in anlatim_adlari(sen, konu)
             if not any(ad_sozcukleri("File:" + a) <= h for h in havuz)][:AD_GORSEL_EN_COK]  # fmt: skip
    eklenen = []
    try:
        dosyalar = kaynak.sayfa_gorselleri(adlar)
        gorulen = {g.get("dosya") for g in kay["gorseller"]}
        yeni = [f for f in dict.fromkeys(dosyalar.values()) if f not in gorulen]
        bilgi = {g.dosya: g for g in kaynak.commons_dosyalar(yeni)} if yeni else {}
        for ad, f in dosyalar.items():
            g = bilgi.get(f)
            if g is None or not kaynak.gorsel_uygun(g) or f in gorulen:
                continue
            gorulen.add(f)
            yol = kaynak.gorsel_indir(g, d / "gorsel_ham")
            kay["gorseller"].append({**g.__dict__, "yerel": str(yol), "ad": ad})
            eklenen.append(f"{ad} → {f}")
    except Exception as e:  # noqa: BLE001 - ağ düşerse havuz olduğu gibi kalır
        print(f"ad görselleri atlandı: {e}", flush=True)
        return []
    kay["ad_gorselleri"] = eklenen
    _yaz(d / "kaynak.json", kay)
    return eklenen


def _plan_gorsel_no(p: dict) -> int:
    g = str(p.get("gorsel") or "")
    return int(g.rsplit("/g", 1)[-1][:2]) - 1 if "/g" in g and not p.get("klip") else -1


def ilgili_gorsel(metin: str, gorsel: list[dict], kullanim: dict[int, int], yasak: set[int]) -> int:
    """Anlatımda adı geçen kişiyi/yeri gösteren fotoğraf (dosya adındaki özel adlarla eşleşme); yoksa -1.
    11-27 Wu-Tang: görselsiz kalan sahneler en az kullanılan fotoğrafla dolduruluyordu; "RZA ve Ghostface" satırı
    Washington-Lions maçının, plak anlaşmaları Ford Field'ın üstüne düştü (eleştirmen 22 P0)."""
    kelime = set(re.findall(r"[\w']+", metin.lower()))
    en, en_iyi = -1, (0, 0)
    for k, g in enumerate(gorsel):
        if k in yasak or kullanim.get(k, 0) >= ILGILI_EN_COK:
            continue
        puan = len(ad_sozcukleri(g.get("dosya", "")) & kelime)
        if puan and (puan, -kullanim.get(k, 0)) > en_iyi:
            en, en_iyi = k, (puan, -kullanim.get(k, 0))
    return en


def etiket_uygun(etiket: str, dosya: str) -> bool:
    """Fotoğraf alt yazısındaki özel adların hepsi fotoğrafın dosya adında geçmeli (yanlış kişinin altında ad yok)."""
    adlar = ad_sozcukleri("File:" + etiket)
    return not adlar or adlar <= ad_sozcukleri(dosya) | {w.lower() for w in re.findall(r"\w+", dosya)}


def gorsel_onar(plan: dict, bulgular: list[dict], gorsel: list[dict], varlik: dict, izin_bul=None) -> list[str]:
    """Eleştirmenin P0 "anlamsız görsel" dediği fotoğraf sahnesi (stok klipsiz) anlatımda adı geçeni gösteren
    fotoğrafa geçer; bulunamazsa sahne olduğu gibi kalır (rapora girer)."""
    s = plan["sahneler"]
    sira = {sh["id"]: i for i, sh in enumerate(s)}
    hedef = {b["sahne"] for b in bulgular if b.get("tur") == "anlamsiz_gorsel" and b.get("siddet") == "P0"
             and b.get("sahne") in sira}  # fmt: skip
    yapilan = []
    for sid in sorted(hedef, key=lambda x: sira[x]):
        i = sira[sid]
        sh = s[i]
        if sh.get("klip") or sh.get("tur") == "harita" or not sh.get("gorsel"):
            continue
        kullanim: dict[int, int] = {}
        for p in s:
            if (k := _plan_gorsel_no(p)) >= 0:
                kullanim[k] = kullanim.get(k, 0) + 1
        yasak = {_plan_gorsel_no(s[j]) for j in (i - 1, i, i + 1) if 0 <= j < len(s)}
        ad_metni = sh["kim"] if sh.get("tur") == "alinti" and sh.get("kim") else sh.get("anlatim", "")
        gi = ilgili_gorsel(ad_metni, gorsel, kullanim, yasak)
        if gi < 0 and izin_bul is not None:  # ad eşleşmesi yoksa: kişisi uygun, en az kullanılan fotoğraf
            izin = [k for k in izin_bul(sh) if k not in yasak]
            gi = min(izin, key=lambda k: (kullanim.get(k, 0), k)) if izin else -1
        if gi < 0:
            continue
        eski = sh["gorsel"]
        yol = f"assets/img/g{gi + 1:02d}.jpg"
        varlik[yol] = Path(gorsel[gi]["hazir"])
        sh.update(gorsel=yol, kredi=gorsel[gi]["kredi_satiri"])
        for k in ("derinlik", "kesit", "koyu"):
            sh.pop(k, None)
        if sh.get("etiket") and not etiket_uygun(sh["etiket"], gorsel[gi].get("dosya", "")):
            sh.pop("etiket")
        yapilan.append(f"{sid}: {eski} → {yol} (anlamsız görsel, ad eşleşmesi)")
    return yapilan


def plan_kur(sen: dict, kay: dict, z: dict, secim: dict, kategori: str) -> tuple[dict, dict[str, Path]]:
    from otomat.trend import derinlik, stok

    gorsel = kay["gorseller"]
    varlik: dict[str, Path] = {"assets/ses/anlatim.wav": Path(z["wav"])}
    sahneler = []
    for i, (sh, zz) in enumerate(zip(sen["sahneler"], z["sahneler"], strict=True)):
        p = dict(sh)
        p["id"] = f"s{i + 1:02d}"
        p.update(bas=zz["bas"], sure=zz["sure"], kelimeler=zz["kelimeler"], tohum=i * 7 + 3)
        if g := sh.get("gorsel"):
            gi = int(str(g)[1:]) - 1
            if 0 <= gi < len(gorsel):
                hedef = f"assets/img/g{gi + 1:02d}.jpg"
                hazir = Path(gorsel[gi]["hazir"])
                varlik[hedef] = hazir
                p["gorsel"] = hedef
                p["kredi"] = gorsel[gi]["kredi_satiri"]
                # 2.5D parallax için derinlik haritası (kurgu.zemin): düz kare + yavaş zoom "slayt" gibiydi (11-20)
                # dolgulu (dikey) fotoğrafta derinlik yok: fotoğrafla bulanık dolgu ayrı kayıp kesik gibi duruyordu
                yerel = Path(gorsel[gi]["yerel"])
                if not medya.dolgulu(yerel) and not medya.diyagram(yerel):  # diyagramda derinlik ızgarayı büker
                    dh = derinlik.harita(hazir, hazir.parent.parent / "derinlik" / f"g{gi + 1:02d}.png")
                    varlik[f"assets/derinlik/g{gi + 1:02d}.png"] = dh
                    p["derinlik"] = f"assets/derinlik/g{gi + 1:02d}.png"
                    if sh["tur"] == "bolum":  # bölüm numarası kişinin arkasında (kurgu.sahne_bolum)
                        from otomat.trend import kesik

                        if k := kesik.kes(hazir, hazir.parent.parent / "kesit" / f"h{gi + 1:02d}.png"):
                            varlik[f"assets/kesit/h{gi + 1:02d}.png"] = k
                            p["kesit"] = f"assets/kesit/h{gi + 1:02d}.png"
            else:
                p.pop("gorsel")
        p.pop("klip", None)
        if stok.gecerli_klip(sh):
            k = sh["klip"]
            try:
                hit = {"id": k["id"], "duration": k.get("sure"), "videos": {"medium": {"url": k["url"]}}}
                yol = stok.hazirla(hit, zz["sure"], Path(z["wav"]).parent.parent / "klip")
                varlik[f"assets/klip/{yol.name}"] = yol
                p["klip"] = f"assets/klip/{yol.name}"
                p["kredi"] = "Video: Pixabay"
            except Exception as e:  # noqa: BLE001 — klip inmezse sahne fotoğrafta kalır
                print(f"stok klip düştü ({k.get('id')}): {str(e)[:120]}", flush=True)
        if not p.get("gorsel") and not p.get("klip") and sh["tur"] != "harita":
            # havuz tükenince görselsiz kalan sahne (11-26 Miss Universe: sayı kartı ve kapanış koyu lekeler üstündeydi)
            # koyulaştırılmış bir fotoğraf üstünde durur. 11-27: hep kapak görseli seçiliyordu, o fotoğraf videoda
            # tekrarın başı oldu; artık en az kullanılan, önceki sahnede görünmeyen fotoğraf
            kullanim: dict[int, int] = {}
            for q in sahneler:
                if (k := _plan_gorsel_no(q)) >= 0:
                    kullanim[k] = kullanim.get(k, 0) + 1
            for q in sen["sahneler"][i + 1 :]:
                if (g := str(q.get("gorsel") or ""))[1:].isdigit() and not q.get("klip"):
                    kullanim[int(g[1:]) - 1] = kullanim.get(int(g[1:]) - 1, 0) + 1
            yasak = {_plan_gorsel_no(sahneler[-1])} if sahneler else set()
            if (g := str((sen["sahneler"][i + 1 :] or [{}])[0].get("gorsel") or ""))[1:].isdigit():
                yasak.add(int(g[1:]) - 1)
            from otomat.trend import senaryo as senaryo_m

            konu = str(secim["secim"].get("wiki_baslik") or "").replace("_", " ")
            metin, k_konu = senaryo_m.kisi_baglami(sh, konu)  # alıntıda yalnız konuşan
            gi = ilgili_gorsel(metin, gorsel, kullanim, yasak)  # önce anlatımda adı geçeni gösteren fotoğraf
            ilgili = gi >= 0
            if not ilgili:
                izin = kisi_izni(sen, metin, k_konu, len(gorsel))
                gi = _en_az_gorsel(sahneler, sen["sahneler"][i + 1 :], len(gorsel), izin)
            if gi >= 0:
                varlik[f"assets/img/g{gi + 1:02d}.jpg"] = Path(gorsel[gi]["hazir"])
                p.update(gorsel=f"assets/img/g{gi + 1:02d}.jpg", kredi=gorsel[gi]["kredi_satiri"])
                if not ilgili and sh["tur"] != "foto":  # kart okunsun diye koyu; fotoğraf sahnesinde fotoğraf içeriktir
                    p["koyu"] = True  # (11-28 Wu-Tang: ikinci yarı koyu-flu yedek karelerle yer tutucu gibiydi)
        # alt yazı yalnız onu taşıyan fotoğrafın altında kalır (11-27: "RZA" yazısı bir NFL maçı fotoğrafının altında)
        if p.get("etiket") and sh["tur"] == "foto":
            gi = _plan_gorsel_no(p)
            if gi < 0 or not etiket_uygun(p["etiket"], gorsel[gi].get("dosya", "")):
                p.pop("etiket")
        if sh["tur"] == "kapanis":
            p["kanal"] = KANAL_ADI
        if sh["tur"] == "harita":
            from otomat.trend import harita

            k = harita.koordinat(sh.get("yer_wiki") or sh.get("yer", ""))
            try:
                if not k:
                    raise RuntimeError("koordinat yok")
                hd = KOK / "calisma" / "trend" / "harita"
                v = harita.pisir(k[0], k[1], sh.get("yakinlik", "city"), zz["sure"], hd)
                hedef = f"assets/harita/{v.name}"
                varlik[hedef] = v
                p.update(video=hedef, kredi=harita.KREDI)
            except Exception as e:  # noqa: BLE001 — harita olmazsa yer adı büyük ifade olur
                print(f"harita düştü ({sh.get('yer')}): {str(e)[:120]}", flush=True)
                p.update(tur="ifade", metin=sh.get("yer", ""))
        sahneler.append(p)
    # müzik anlatıma önceden karıştırılır (asama_muzik): kökte ayrı müzik izi yok
    plan = {"sure": z["sure"], "sahneler": sahneler, "muzik": None}
    return plan, varlik


def asama_muzik(d: Path, sen: dict, plan: dict, z: dict) -> Path:
    """Bölüm başına üretilen müzik + kısılma zarfı, anlatımla tek WAV (muzik.py)."""
    from otomat.trend import muzik

    hedef = d / "ses" / "karisim.wav"
    bolumler = muzik.bolumler(plan["sahneler"], sen.get("muzik_plani"), plan["sure"])
    if PROFIL.uzun:  # 12-11 Pompeii: 4-5 dk'lık parçalar (ACE-Step) üretilirken sistem belleği bitti, koşu öldürüldü
        bolumler = muzik_bol(bolumler)
    tohum = sum(map(ord, d.name)) % 1000
    parcalar = muzik.uret(bolumler, d / "muzik", tohum)
    if not hedef.exists() or any(p.stat().st_mtime > hedef.stat().st_mtime for p in parcalar):
        muzik.karistir(Path(z["wav"]), parcalar, bolumler, plan["sahneler"], plan["sure"], hedef)
    _yaz(d / "muzik" / "bolumler.json", bolumler)
    print("müzik: " + ", ".join(f"{b['ruh']} {b['son'] - b['bas']:.0f} sn" for b in bolumler), flush=True)
    return hedef


MUZIK_EN_UZUN = 150.0  # sn; uzun belgeselde tek müzik parçası (aynı ruh hâlinde ardışık parçalar çapraz geçişle)


def muzik_bol(bolumler: list[dict], en_uzun: float = MUZIK_EN_UZUN) -> list[dict]:
    """En_uzun'u aşan müzik bölümünü eşit, aynı ruhlu alt bölümlere böler (her biri ayrı tohumla üretilir)."""
    import math

    out = []
    for b in bolumler:
        n = max(1, math.ceil((b["son"] - b["bas"]) / en_uzun))
        adim = (b["son"] - b["bas"]) / n
        for k in range(n):
            out.append({**b, "bas": round(b["bas"] + k * adim, 3), "son": round(b["bas"] + (k + 1) * adim, 3)})
    out[-1]["son"] = bolumler[-1]["son"]
    return out


def gorselleri_hazirla(d: Path, kay: dict) -> None:
    for g in kay["gorseller"]:
        if "hazir" in g and Path(g["hazir"]).exists():
            continue
        g["hazir"] = str(medya.hazirla(Path(g["yerel"]), d / "gorsel" / (Path(g["yerel"]).stem + ".jpg")))
    _yaz(d / "kaynak.json", kay)


def ses_seviyesi(video: Path, hedef: Path, lufs: float = -14.0) -> Path:
    """İki geçişli loudnorm (-14 LUFS, -1 dBTP); görüntü kopyalanır."""
    olc = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-af",
                          f"loudnorm=I={lufs}:TP=-1.0:LRA=11:print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace")  # fmt: skip
    j = json.loads(olc.stderr[olc.stderr.rfind("{") : olc.stderr.rfind("}") + 1])
    af = (
        f"loudnorm=I={lufs}:TP=-1.0:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
        f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    )
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(video), "-c:v", "copy", "-af", af,
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(hedef)], check=True)  # fmt: skip
    return hedef


def bolum_zamanlari(plan: dict) -> list[tuple[float, str]]:
    out = [(0.0, "Intro")]
    for sh in plan["sahneler"]:
        if sh["tur"] == "bolum":
            out.append((sh["bas"], sh["baslik"].title()))
    return out


def _dk(t: float) -> str:
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


def metadata(sen: dict, plan: dict, kay: dict, bag: dict) -> dict:
    kullanilan = {sh.get("gorsel") for sh in plan["sahneler"] if sh.get("gorsel")}
    krediler = []
    for i, g in enumerate(kay["gorseller"]):
        if f"assets/img/g{i + 1:02d}.jpg" in kullanilan:
            krediler.append(f"- {g['dosya'].removeprefix('File:')}: {g['yazar'] or 'Wikimedia Commons'}, {g['lisans']} "
                            f"({g['sayfa']})")  # fmt: skip
    stok_kredi = sorted({f"{sh['klip']['yazar']} ({sh['klip']['sayfa']})" for sh in sen["sahneler"]
                         if isinstance(sh.get("klip"), dict) and sh["klip"].get("sayfa")})  # fmt: skip
    kaynaklar = [f"- Wikipedia, \"{kay['wiki']['baslik']}\" (revision {kay['wiki']['revid']}): "
                 f"https://en.wikipedia.org/w/index.php?oldid={kay['wiki']['revid']} (CC BY-SA 4.0)"]  # fmt: skip
    kullanilan_n = sorted({k for sh in sen["sahneler"] for k in (sh.get("kaynak") or []) if str(k).startswith("N")})
    for k in kullanilan_n[:12]:
        if k in bag:
            kaynaklar.append(f"- {bag[k]}")
    bolumler = "\n".join(f"{_dk(t)} {b}" for t, b in bolum_zamanlari(plan))
    aciklama = (f"{sen.get('aciklama', '').strip()}\n\n{bolumler}\n\nSources:\n" + "\n".join(kaynaklar) +
                "\n\nPhotos (Wikimedia Commons):\n" + "\n".join(krediler) +
                ("\nStock footage (Pixabay Content License): " + ", ".join(stok_kredi) if stok_kredi else "") +
                ("\nSatellite imagery: Esri, Maxar, Earthstar Geographics."
                 if any(sh["tur"] == "harita" for sh in plan["sahneler"]) else "") +
                "\n\nMusic: original score composed for this video (ACE-Step 1.5, MIT)."
                "\nSound effects: Pixabay Content License."
                "\nNarration is AI-generated (synthetic voice). Script researched from the sources above and "
                "fact-checked line by line against them.")  # fmt: skip
    return {
        "basliklar": sen.get("baslik_adaylari", []),
        "baslik": (sen.get("baslik_adaylari") or [""])[0],
        "aciklama": aciklama[:4900],
        "kapak_metni": sen.get("kapak_metni", ""),
        "tez": sen.get("tez", ""),
    }


def on_kontrol(render_yap: bool = True) -> list[str]:
    """Yerel araçların eksikleri. 11-28: `~/ace-step` silinmişti; koşu konu ve senaryo için LLM kotasını harcayıp
    müzik aşamasında düşecekti. Eksik varsa koşu en başta durur."""
    from otomat.film import anlatim
    from otomat.trend import muzik

    gerekli = {"ACE-Step (müzik)": muzik.ACE_PY, "Ming (anlatım)": anlatim.MING_PY}
    if render_yap:
        gerekli["HyperFrames (render)"] = kurgu.MOTOR_DIZIN / "node_modules" / "hyperframes" / "bin" / "hyperframes.mjs"
    eksik = [f"{ad}: {yol}" for ad, yol in gerekli.items() if not Path(yol).exists()]
    if not shutil.which("ffmpeg"):
        eksik.append("ffmpeg: PATH'te yok")
    return eksik


def calistir(konu: str | None = None, is_id: str | None = None, render_yap: bool = True) -> Path:
    if eksik := on_kontrol(render_yap):
        raise SystemExit("yerel araç eksik, koşu başlamadı:\n  " + "\n  ".join(eksik))
    if is_id:
        d = CALISMA / is_id
    else:
        ad = f"{dt.date.today():%Y-%m-%d}-{_slug(konu)}" if konu else f"{dt.datetime.now():%Y-%m-%d-%H%M}-gunun-konusu"
        d = CALISMA / ad
    d.mkdir(parents=True, exist_ok=True)
    oturum = Oturum(d.name)
    secim = asama_secim(d, oturum, konu)
    secim, kay = konu_kaynak(d, oturum, secim)  # görsel havuzu yetmeyen konu yedeğe bırakılır; G1… burada sabitlenir
    print("seçim:", secim["secim"]["hikaye"], "|", secim["secim"].get("aci", ""), flush=True)
    print(f"kaynak: wiki {len(kay['wiki']['metin'])} karakter, {len(kay['haberler'])} haber, "
          f"{len(kay['gorseller'])} görsel", flush=True)  # fmt: skip
    gorselleri_hazirla(d, kay)
    sen = asama_senaryo(d, oturum, secim, kay)
    if not sen.get("gorsel_eslendi"):  # anlamla görsel ataması (yanlış kişiyi göstermesin); bir kez, kayıtlı
        from otomat.trend import senaryo as senaryo_m

        if eklenen := ad_gorselleri_ekle(d, sen, kay, secim["secim"].get("wiki_baslik", "")):
            gorselleri_hazirla(d, kay)
            print(f"ad görselleri: {len(eklenen)} ({'; '.join(eklenen)})", flush=True)
        adlar = {i: g["ad"] for i, g in enumerate(kay["gorseller"]) if g.get("ad")}
        gmetin = senaryo_m.gorsel_listesi([_gorsel_nesne(g) for g in kay["gorseller"]], adlar)
        degisen = senaryo_m.gorsel_eslestir(
            oturum, sen, gmetin, len(kay["gorseller"]), konu=secim["secim"].get("wiki_baslik", "")
        )
        gruplar = {f"G{i + 1}": g["grup"] for i, g in enumerate(kay["gorseller"]) if g.get("grup")}
        grup = senaryo_m.grup_siniri(sen, gruplar)
        _yaz(d / "senaryo.json", sen)
        print(f"görsel eşleştirme: {len(degisen)} değişiklik, grup sınırı {len(grup)} sahne", flush=True)
    if PROFIL.uzun and not sen.get("sahne_gorsel"):  # tam uyan görseli olmayan sahnelere hedefli arama (bir kez)
        from otomat.trend import sahne_gorsel

        sahne_gorsel.uygula(oturum, d, sen, kay, secim["secim"]["hikaye"])
        gorselleri_hazirla(d, kay)
        sen["sahne_gorsel"] = True
        _yaz(d / "senaryo.json", sen)
    n = sum(len(s["anlatim"].split()) for s in sen["sahneler"])
    print(f"senaryo: {len(sen['sahneler'])} sahne, {n} kelime | tez: {sen.get('tez')}", flush=True)
    z = asama_ses(d, sen)
    print(f"ses: {z['sure']:.1f} sn", flush=True)
    if not sen.get("stok_secildi"):  # kişiye özgü olmayan sahnelere stok video (stok.py); bir kez, kayıtlı
        from otomat.trend import stok

        sureler = {i: zz["sure"] for i, zz in enumerate(z["sahneler"])}
        yapilan = stok.uygula(oturum, sen["sahneler"], sureler, sen.get("tez") or secim["secim"]["hikaye"])
        sen["stok_secildi"] = True
        _yaz(d / "senaryo.json", sen)
        print(f"stok video: {len([y for y in yapilan if y.startswith('sahne')])} sahne", flush=True)
    kategori = "other"
    if (d / "adaylar.json").exists():
        for a in _oku(d / "adaylar.json")["adaylar"]:
            if a.get("wiki") and a["wiki"].replace("_", " ") == secim["secim"]["wiki_baslik"]:
                kategori = (a.get("ts") or {}).get("kategori", "other")
    plan, varlik = plan_kur(sen, kay, z, secim, kategori)

    def izin_bul(sh: dict) -> set[int]:
        return onar_izni(sen, sh, len(kay["gorseller"]))

    varlik["assets/ses/anlatim.wav"] = asama_muzik(d, sen, plan, z)
    if PROFIL.uzun:  # uzun belgesel: bölüm bölüm inceleme ve render, Shorts yok (K-53)
        bag = _oku(d / "senaryo_kayit.json")["kaynak_bag"] if (d / "senaryo_kayit.json").exists() else {}
        _yaz(d / "meta.json", metadata(sen, plan, kay, bag))
        asama_yerel(d, sen, z, oturum)
        if not render_yap:
            return d
        son = asama_uzun_kurgu(d, sen, plan, varlik, kay, oturum, izin_bul)
        print("video:", son, flush=True)
        hikaye = secim["secim"]["hikaye"]
        if hikaye not in (g := gecmis()):
            _yaz(GECMIS, (g + [hikaye])[-60:])
        asama_kapak(d, sen, kay)
        return son
    if (d / "elestiri.json").exists():  # önceki eleştirinin düzeltmeleri her koşuda yeniden uygulanır
        from otomat.trend import elestirmen

        onceki = _oku(d / "elestiri.json")["bulgular"]
        elestirmen.duzelt(plan, onceki)
        gorsel_onar(plan, onceki, kay["gorseller"], varlik, izin_bul)
    proje = kurgu.proje_yaz(plan, d / "proje", varlik)
    rapor = kurgu.denetle(proje)
    _yaz(d / "denetim.json", rapor)
    if not (d / "elestiri.json").exists():
        from otomat.trend import elestirmen

        sayfalar = kurgu.inceleme_sayfalari(proje)
        ham_bulgu = elestirmen.incele(sayfalar, sen.get("tez", ""), oturum, elestirmen.sahne_listesi(plan))
        bulgular = elestirmen.sahneye_bagla(ham_bulgu, plan)
        yapilan = elestirmen.duzelt(plan, bulgular)
        yapilan += gorsel_onar(plan, bulgular, kay["gorseller"], varlik, izin_bul)
        _yaz(d / "elestiri.json", {"bulgular": bulgular, "duzeltmeler": yapilan})
        if yapilan:  # düzeltilen sahneler yeniden yazılır
            proje = kurgu.proje_yaz(plan, d / "proje", varlik)
            _yaz(d / "denetim.json", kurgu.denetle(proje))
        print(f"eleştirmen: {len(bulgular)} bulgu, {len(yapilan)} düzeltme", flush=True)
        # inceleme kareleri ~4,5 GB tutuyor; render ise geçici kare için ~16 GB istiyor (11-20 disk dolup render düştü)
        shutil.rmtree(proje / ".hyperframes" / "artifacts" / "snapshots", ignore_errors=True)
    bag = _oku(d / "senaryo_kayit.json")["kaynak_bag"] if (d / "senaryo_kayit.json").exists() else {}
    _yaz(d / "meta.json", metadata(sen, plan, kay, bag))
    asama_yerel(d, sen, z, oturum)
    if not render_yap:
        return proje
    ham = d / "video_ham.mp4"
    son = d / "video.mp4"
    if not guncel_render(proje, ham):
        kurgu.render(proje, ham)
        render_damgala(proje, ham)
        son.unlink(missing_ok=True)
    if not son.exists():
        ses_seviyesi(ham, son)
    print("video:", son, flush=True)
    hikaye = secim["secim"]["hikaye"]
    if hikaye not in (g := gecmis()):  # editör aynı hikâyeyi yeniden seçmesin (secici.sec)
        _yaz(GECMIS, (g + [hikaye])[-60:])
    asama_kapak(d, sen, kay)
    asama_kesitler(d, sen, plan, varlik, kay)
    return son


def asama_uzun_kurgu(d: Path, sen: dict, plan: dict, varlik: dict, kay: dict, oturum: Oturum, izin_bul) -> Path:
    """Uzun belgesel: bölüm parçaları → parça başına eleştirmen (inceleme kareleri parça bitince silinir) → düzeltmeler
    bütün plana → parçalar yeniden yazılır → parça render → birleştirme + tam ses → -14 LUFS (belgesel.py)."""
    from otomat.trend import belgesel, elestirmen

    ses = varlik["assets/ses/anlatim.wav"]
    pd = d / "parcalar"
    if (d / "elestiri.json").exists():  # önceki eleştirinin düzeltmeleri her koşuda yeniden uygulanır
        onceki = _oku(d / "elestiri.json")["bulgular"]
        elestirmen.duzelt(plan, onceki)
        gorsel_onar(plan, onceki, kay["gorseller"], varlik, izin_bul)
        parcalar = belgesel.parca_projeleri(plan, varlik, ses, pd)
    else:
        parcalar = belgesel.parca_projeleri(plan, varlik, ses, pd)
        bulgular: list[dict] = []
        for p in parcalar:
            pp = _oku(p["proje"] / "plan.json")
            try:
                sayfalar = kurgu.inceleme_sayfalari(p["proje"])
                ham = elestirmen.incele(sayfalar, sen.get("tez", ""), oturum, elestirmen.sahne_listesi(pp))
            except Exception as e:  # noqa: BLE001 — bir parçanın incelemesi düşerse render durmaz
                print(f"eleştirmen ({p['proje'].parent.name}) düştü: {str(e)[:160]}", flush=True)
                ham = []
            finally:
                shutil.rmtree(p["proje"] / ".hyperframes" / "artifacts" / "snapshots", ignore_errors=True)
            for b in elestirmen.sahneye_bagla(ham, pp):
                if "t" in b:
                    try:
                        b["t_video"] = round(float(b["t"]) + p["bas"], 2)
                    except (TypeError, ValueError):
                        pass
                bulgular.append({**b, "parca": p["proje"].parent.name})
            print(f"eleştirmen {p['proje'].parent.name}: {len(ham)} bulgu", flush=True)
        yapilan = elestirmen.duzelt(plan, bulgular)
        yapilan += gorsel_onar(plan, bulgular, kay["gorseller"], varlik, izin_bul)
        _yaz(d / "elestiri.json", {"bulgular": bulgular, "duzeltmeler": yapilan})
        print(f"eleştirmen: {len(bulgular)} bulgu, {len(yapilan)} düzeltme", flush=True)
        if yapilan:
            parcalar = belgesel.parca_projeleri(plan, varlik, ses, pd)
    _yaz(d / "parcalar.json", [{**p, "proje": str(p["proje"])} for p in parcalar])
    for p in parcalar:
        _yaz(p["proje"].parent / "denetim.json", kurgu.denetle(p["proje"]))
    videolar = belgesel.parcalari_render(parcalar, guncel_render, render_damgala)
    ham = d / "video_ham.mp4"
    son = d / "video.mp4"
    if not ham.exists() or any(v.stat().st_mtime > ham.stat().st_mtime for v in videolar):
        belgesel.birlestir(videolar, Path(ses), ham)
        son.unlink(missing_ok=True)
    if not son.exists():
        ses_seviyesi(ham, son)
    print(f"belgesel: {len(videolar)} parça, {belgesel.sure_sn(son) / 60:.1f} dk", flush=True)
    return son


def asama_yerel(d: Path, sen: dict, z: dict, oturum: Oturum) -> None:
    """İngilizce altyazı (`altyazi_en.srt`) ve başlık/açıklama çevirileri (`yerel.json`); düşerse video yine çıkar."""
    from otomat.trend import yerel

    srt_yol = d / "altyazi_en.srt"
    if not srt_yol.exists():
        srt_yol.write_text(yerel.srt(yerel.ipuclari(sen["sahneler"], z)), encoding="utf-8")
    if (d / "yerel.json").exists():
        return
    meta = _oku(d / "meta.json")
    try:
        ceviri = yerel.yerellestir(oturum, meta["baslik"], meta["aciklama"])
    except Exception as e:  # noqa: BLE001
        print(f"çeviri düştü: {str(e)[:120]}", flush=True)
        return
    _yaz(d / "yerel.json", ceviri)
    print(f"çeviri: {len(ceviri)} dil ({', '.join(ceviri)})", flush=True)


def _proje_ozeti(proje: Path) -> str:
    import hashlib

    h = hashlib.sha1()
    for p in sorted([proje / "index.html", proje / "plan.json", *(proje / "compositions").glob("*.html")]):
        if p.exists():
            h.update(p.name.encode() + p.read_bytes())
    return h.hexdigest()


def guncel_render(proje: Path, ham: Path) -> bool:
    """Ham video bu projenin şimdiki halinden mi render edildi. 11-26: sahneye yeni görsel atanıp yeniden koşulunca
    önceki render'ın `video_ham.mp4`'ü yerinde durduğu için yeniden kullanıldı, eski görseller videoda kaldı. Ham
    videonun yanında render edildiği projenin özeti tutulur; özet tutmuyorsa (ya da yoksa) yeniden render edilir."""
    damga = ham.with_suffix(".proje")
    return ham.exists() and damga.exists() and damga.read_text(encoding="utf-8").strip() == _proje_ozeti(proje)


def render_damgala(proje: Path, ham: Path) -> None:
    ham.with_suffix(".proje").write_text(_proje_ozeti(proje), encoding="utf-8")


def asama_kapak(d: Path, sen: dict, kay: dict) -> Path:
    from otomat.trend import kapak

    hedef = d / "kapak" / "kapak.jpg"
    if hedef.exists():
        return hedef
    from otomat.trend import kesik

    n = len(kay["gorseller"])

    def _gi(g: object) -> int:
        g = str(g or "G1")
        return min(max(int(g[1:]) - 1 if g[1:].isdigit() else 0, 0), n - 1)

    # kesitli kapak için aday: yazarın kapak görseli, sonra açılış sahnelerinin görselleri (konunun kendisi)
    acilis = [_gi(sh["gorsel"]) for sh in sen["sahneler"][:8] if sh.get("gorsel")]
    kisili = {_gi(g) for g in (sen.get("gorsel_kisiler") or {})}
    # kişili fotoğraf öne (11-28 Wu-Tang: yazarın kapak görseli stadyumdu, kesit seyirci şeridi çıktı)
    adaylar = sorted(dict.fromkeys([_gi(sen.get("kapak_gorsel")), *acilis, *sorted(kisili)]),
                     key=lambda g: g not in kisili)[:6]  # fmt: skip
    secilen = adaylar[0]
    for gi in adaylar:
        if kesik.kes(Path(kay["gorseller"][gi]["yerel"]), d / "kesit" / f"g{gi + 1:02d}.png"):
            secilen = gi
            break
    g = kay["gorseller"][secilen]
    yol = kapak.uret(sen.get("kapak_metni") or "", Path(g["hazir"]), d / "kapak", ham=Path(g["yerel"]))
    print("kapak:", yol, flush=True)
    kapak_varyantlari(d, sen, kay, secilen, _gi)
    return yol


def kapak_varyantlari(d: Path, sen: dict, kay: dict, ana: int, gi_bul) -> list[Path]:
    """A/B için iki kapak daha (`kapak/v2`, `kapak/v3`): farklı görsel, yazarın alternatif metni (yoksa aynı metin).
    YouTube "Test & compare" yalnız Studio'da; kanal hak kazanınca elle yüklenir (11-27 ders: üç kapak üretildi)."""
    from otomat.trend import kapak

    alt = [a for a in sen.get("kapak_alternatif") or [] if isinstance(a, dict)]
    kullanilan = {ana}
    kisili = {gi_bul(g) for g in (sen.get("gorsel_kisiler") or {})}
    sira = [gi_bul(sh["gorsel"]) for sh in sen["sahneler"] if sh.get("gorsel") and sh.get("tur") == "foto"]
    sira = sorted(dict.fromkeys(sira), key=lambda g: g not in kisili)  # kişili fotoğraf öne
    out = []
    for n in range(2):
        a = alt[n] if n < len(alt) else {}
        aday = [gi_bul(a["gorsel"])] if a.get("gorsel") else []
        gi = next((x for x in [*aday, *sira] if x not in kullanilan), None)
        if gi is None:
            break
        kullanilan.add(gi)
        g = kay["gorseller"][gi]
        try:
            out.append(kapak.uret(str(a.get("metin") or sen.get("kapak_metni") or ""), Path(g["hazir"]),
                                  d / "kapak" / f"v{n + 2}", ham=Path(g["yerel"])))  # fmt: skip
        except Exception as e:  # noqa: BLE001 — varyant düşerse ana kapak yeter
            print(f"kapak varyantı düştü: {str(e)[:120]}", flush=True)
    return out


def asama_kesitler(d: Path, sen: dict, plan: dict, varlik: dict, kay: dict) -> list[Path]:
    """Senaryodaki kesitler: dikey yeniden kurulum, render, ses seviyesi. Kesit başına en çok ~58 sn."""
    from otomat.trend import derinlik, kesit

    out = []
    dikey = {}
    kullanilan = {sh["gorsel"].rsplit("/", 1)[-1] for sh in plan["sahneler"] if sh.get("gorsel")}
    for i, g in enumerate(kay["gorseller"]):
        ad = f"g{i + 1:02d}"
        if f"{ad}.jpg" not in kullanilan:
            continue
        hedef = medya.hazirla(Path(g["yerel"]), d / "gorsel_dikey" / f"{ad}.jpg", (1080, 1920))
        dikey[f"assets/dikey/{ad}.jpg"] = hedef
        if not medya.dolgulu(Path(g["yerel"]), (1080, 1920)):
            dikey[f"assets/dikey_derinlik/{ad}.png"] = derinlik.harita(hedef, d / "derinlik_dikey" / f"{ad}.png")
    for ki, k in enumerate(sen.get("kesitler") or []):
        idx = [int(x) for x in k.get("sahneler", []) if 0 <= int(x) < len(plan["sahneler"])]
        if not idx:
            continue
        idx = list(range(min(idx), max(idx) + 1))
        while len(idx) > 1 and (plan["sahneler"][idx[-1]]["bas"] + plan["sahneler"][idx[-1]]["sure"]
                                - plan["sahneler"][idx[0]]["bas"]) > 58:  # fmt: skip
            idx.pop()
        kd = d / f"kesit{ki + 1}"
        son = kd / "kesit.mp4"
        if son.exists():
            out.append(son)
            continue
        kesit.proje_yaz(plan, {**k, "sahneler": idx}, kd / "proje", varlik, dikey)
        _yaz(kd / "denetim.json", kurgu.denetle(kd / "proje"))
        ham = kd / "kesit_ham.mp4"
        if not guncel_render(kd / "proje", ham):
            kurgu.render(kd / "proje", ham)
            render_damgala(kd / "proje", ham)
        ses_seviyesi(ham, son)
        print(f"kesit {ki + 1}:", son, flush=True)
        out.append(son)
    return out


def main() -> None:
    a = argparse.ArgumentParser()
    a.add_argument("--konu")
    a.add_argument("--id")
    a.add_argument("--render-yok", action="store_true")
    g = a.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
    try:
        calistir(g.konu, g.id, not g.render_yok)
    finally:
        if n := kurgu.artiklari_kapat():
            print(f"asılı HyperFrames süreci kapatıldı: {n}", flush=True)


if __name__ == "__main__":
    main()
