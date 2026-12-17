"""ElevenLabs API ile notlar/muzik_ve_ses_promptlari.txt listesindeki sesleri üretir (GitHub Actions'ta çalışır).
Anahtar: ELEVENLABS_API_KEY (depo gizli değişkeni). Çıktı: cikti/<ad>__v<n>.mp3 + cikti/rapor.txt
kullanım: python araclar/ses_uret.py <secim> <varyasyon>
  secim: "deneme" (3 SFX + 1 ambiyans, kredi ölçümü), "sfx" (müzik dışı hepsi), "muzik", "hepsi",
         ya da virgülle dosya adları (ör. "arrow.mp3,fire.mp3")
  varyasyon: her ses için kaç örnek (müzikte her zaman 1)"""
import json, os, re, sys, time, urllib.request, urllib.error

API = "https://api.elevenlabs.io/v1"
KEY = os.environ["ELEVENLABS_API_KEY"]


def oku(yol="notlar/muzik_ve_ses_promptlari.txt"):
    t = open(yol, encoding="utf-8").read()
    bloklar = []
    for m in re.finditer(r"^\[(\d+)\]\s+(\S+\.mp3)\s+\((MÜZİK|SFX|AMBİYANS)\s*·\s*([^)]*\)?)\)?\s*$(.*?)^---\s*$\n(.*?)\n^---\s*$", t, re.M | re.S):
        no, ad, tur, sure, _, prompt = m.groups()
        sn = None
        if tur != "MÜZİK":
            s = re.search(r"([\d]+(?:[.,]\d+)?)\s*sn", sure)
            sn = float(s.group(1).replace(",", ".")) if s else None
        bloklar.append({"no": int(no), "ad": ad, "tur": tur, "sn": sn, "prompt": prompt.strip()})
    return bloklar


def istek(yol, govde=None):
    req = urllib.request.Request(API + yol, data=json.dumps(govde).encode() if govde is not None else None,
                                 headers={"xi-api-key": KEY, "Content-Type": "application/json"},
                                 method="POST" if govde is not None else "GET")
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read()


def kredi():
    try:
        d = json.loads(istek("/user/subscription"))
        return d.get("character_count"), d.get("character_limit"), d.get("tier")
    except Exception as e:  # noqa: BLE001
        return None, None, "okunamadı: %s" % e


def uret(b, n):
    if b["tur"] == "MÜZİK":
        return istek("/music", {"prompt": b["prompt"], "music_length_ms": 120000, "force_instrumental": True})
    g = {"text": b["prompt"], "prompt_influence": 0.7}
    if b["sn"]:
        g["duration_seconds"] = max(0.5, min(22.0, b["sn"]))
    return istek("/sound-generation", g)


def tts_satirlari(yol="notlar/tts_satirlar.txt"):
    """Satır biçimi: dosya_adi.mp3 | Ses adı (ElevenLabs kitaplığındaki ad, büyük/küçük fark etmez) | metin"""
    out = []
    for l in open(yol, encoding="utf-8"):
        l = l.strip()
        if not l or l.startswith("#"):
            continue
        ad, ses, metin = [x.strip() for x in l.split("|", 2)]
        out.append({"ad": ad, "ses": ses, "metin": metin})
    return out


def sesler():
    d = json.loads(istek("/voices"))
    return {v["name"].strip().lower(): v["voice_id"] for v in d.get("voices", [])}


def tts(sid, metin):
    return istek("/text-to-speech/%s?output_format=mp3_44100_128" % sid,
                 {"text": metin, "model_id": "eleven_v3"})


def tts_calis(secim, var):
    os.makedirs("cikti", exist_ok=True)
    k0 = kredi()
    satir = ["başlangıç kredisi: %s" % (k0,)]
    try:
        tablo = sesler()
    except Exception as e:  # noqa: BLE001
        tablo = {}
        satir.append("HATA ses listesi okunamadı: %s" % e)
    satir.append("kitaplıktaki sesler: " + ", ".join(sorted(tablo)))
    liste = tts_satirlari()
    if secim not in ("tts", "tts_hepsi"):
        adlar = set(x.strip() for x in secim[4:].split(","))
        liste = [b for b in liste if b["ad"] in adlar]
    for b in liste:
        sid = next((v for k, v in tablo.items() if b["ses"].lower() in k), None)
        if not sid:
            satir.append("SES YOK %s: '%s' kitaplıkta bulunamadı" % (b["ad"], b["ses"]))
            continue
        for v in range(1, var + 1):
            hedef = "cikti/%s__v%d.mp3" % (b["ad"][:-4], v)
            try:
                open(hedef, "wb").write(tts(sid, b["metin"]))
                satir.append("tamam %s" % hedef)
            except urllib.error.HTTPError as e:
                satir.append("HATA %s %s %s" % (hedef, e.code, e.read()[:300].decode("utf-8", "replace")))
    k1 = kredi()
    satir.append("bitiş kredisi: %s" % (k1,))
    open("cikti/rapor.txt", "w", encoding="utf-8").write("\n".join(satir) + "\n")
    print("\n".join(satir))


if __name__ == "__main__":
    secim, var = sys.argv[1], int(sys.argv[2])
    if secim.startswith("tts"):
        tts_calis(secim, var)
        sys.exit(0)
    hepsi = oku()
    assert len(hepsi) >= 100, "prompt dosyası okunamadı: %d blok" % len(hepsi)
    if secim == "deneme":
        liste = [b for b in hepsi if b["ad"] in ("arrow.mp3", "kale_darbe.mp3", "sayfa_cevir.mp3", "ortam_gece.mp3")]
    elif secim == "sfx":
        liste = [b for b in hepsi if b["tur"] != "MÜZİK"]
    elif secim == "muzik":
        liste = [b for b in hepsi if b["tur"] == "MÜZİK"]
    elif secim == "hepsi":
        liste = hepsi
    else:
        adlar = set(s.strip() for s in secim.split(","))
        liste = [b for b in hepsi if b["ad"] in adlar]
    os.makedirs("cikti", exist_ok=True)
    k0 = kredi()
    satir = ["başlangıç kredisi (kullanılan/limit/plan): %s" % (k0,)]
    for b in liste:
        for v in range(1, (1 if b["tur"] == "MÜZİK" else var) + 1):
            hedef = "cikti/%s__v%d.mp3" % (b["ad"][:-4], v)
            for deneme in range(3):
                try:
                    open(hedef, "wb").write(uret(b, v))
                    satir.append("tamam %s (%s)" % (hedef, b["tur"]))
                    break
                except urllib.error.HTTPError as e:
                    msg = e.read()[:300].decode("utf-8", "replace")
                    satir.append("HATA %s %s %s" % (hedef, e.code, msg))
                    if e.code in (401, 402, 403, 422):  # anahtar/kredi/plan sorunu: tekrar denemenin anlamı yok
                        break
                    time.sleep(5 * (deneme + 1))
    k1 = kredi()
    satir.append("bitiş kredisi (kullanılan/limit/plan): %s" % (k1,))
    if k0[0] is not None and k1[0] is not None:
        satir.append("bu çalıştırmada harcanan: %d" % (k1[0] - k0[0]))
    open("cikti/rapor.txt", "w", encoding="utf-8").write("\n".join(satir) + "\n")
    print("\n".join(satir))
