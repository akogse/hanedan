"""N207: araclar/video_birlestir.py sentetik doğrulama (ağ yok, ffmpeg gerekmez; kodlama adımı varsa ayrıca denenir).
Kullanım: python -X utf8 -E araclar/video_birlestir_testi.py
Senaryolar: A kamera sabit | B kamera kaymış (negatif kontrol: eşik AŞILMALI; --stabil düzeltmeli) | C zoom (belirti yakalanmalı)
| D en-boy farkı (16:9 tuval, merkez kırpma) | E mp4_bilgi + CLI uçtan uca. Çıkış kodu 0 = hepsi geçti."""
import sys, os, json, tempfile, subprocess, importlib.util, shutil
import numpy as np, cv2

KOK = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
spec = importlib.util.spec_from_file_location("vb", os.path.join(KOK, "araclar", "video_birlestir.py"))
vb = importlib.util.module_from_spec(spec); spec.loader.exec_module(vb)

W, H, FPS, SN = 768, 512, 24, 5.5  # 1536x1024'ün yarısı (eşik orantılı: 0.75 px)
rng = np.random.default_rng(7)
SONUC = []


def kontrol(ad, ok, ayrinti=""):
    SONUC.append(bool(ok)); print(("GEÇTİ " if ok else "KALDI ") + ad + (f"  [{ayrinti}]" if ayrinti else ""), flush=True)


def resim_uret():
    z = np.zeros((H, W, 3), np.float32)
    for s, g in ((64, 60), (24, 40), (8, 25), (3, 15)):
        k = rng.normal(0, 1, (H // s + 2, W // s + 2, 3)).astype(np.float32)
        z += cv2.resize(k, (W, H), interpolation=cv2.INTER_CUBIC) * g
    z += 120
    for _ in range(60):  # yol/plaka benzeri keskin çizgiler ve daireler
        cv2.circle(z, (int(rng.integers(0, W)), int(rng.integers(0, H))), int(rng.integers(8, 30)), tuple(float(x) for x in rng.integers(30, 230, 3)), 2)
    return np.clip(z, 0, 255).astype(np.uint8)


def maske_uret():
    m = np.full((H, W), 255, np.uint8)  # beyaz = hareketli
    cv2.rectangle(m, (0, int(H * 0.62)), (W, int(H * 0.82)), 0, -1)  # yol şeridi (durağan)
    for cx, cy in ((150, 200), (380, 150), (600, 230)): cv2.circle(m, (cx, cy), 38, 0, -1)  # plakalar
    cv2.rectangle(m, (W - 160, H - 130), (W - 20, H - 20), 0, -1)  # kale avlusu
    return m


def kare_uret(im, maske, t, tur, tuval=None):
    """t: 0..1. Hareketli bölgede yörüngede küçük disk + dalgalanan şerit; tur: sabit|kayma|zoom"""
    f = im.astype(np.float32)
    hareket = maske > 127
    ang = 2 * np.pi * (t * SN / 10.0)  # 10 sn'lik yörünge, klip 5.5 sn: döngü KAPANMAZ
    cx, cy = int(W * 0.5 + 180 * np.cos(ang)), int(H * 0.30 + 70 * np.sin(ang))
    ov = f.copy()
    cv2.circle(ov, (cx, cy), 50, (40, 60, 250), -1)
    cv2.rectangle(ov, (40, 20 + int(12 * np.sin(ang * 3))), (200, 90 + int(12 * np.sin(ang * 3))), (250, 220, 80), -1)
    f = np.where(hareket[..., None], ov, f)
    f += rng.normal(0, 1.5, f.shape).astype(np.float32)
    f = np.clip(f, 0, 255).astype(np.uint8)
    if tur == "kayma":
        dx, dy = 4.0 * np.sin(2 * np.pi * t * 0.9), 3.0 * np.sin(2 * np.pi * t * 0.6 + 1)
        f = cv2.warpAffine(f, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REFLECT)
    elif tur == "zoom":
        s = 1 + 0.035 * t
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, s)
        f = cv2.warpAffine(f, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    return f


def video_yaz(yol, im, maske, tur, tuval=None):
    n = int(SN * FPS)
    w, h = tuval or (W, H)
    wr = cv2.VideoWriter(yol, cv2.VideoWriter_fourcc(*"MJPG"), FPS, (w, h))
    for i in range(n):
        f = kare_uret(im, maske, i / (n - 1), tur)
        if tuval:  # 16:9 tuval: resim ortada, yanlar boş (merkez kırpma bunu atmalı)
            c = np.full((h, w, 3), 17, np.uint8); fw = int(h * W / H)
            c[:, (w - fw) // 2:(w - fw) // 2 + fw] = cv2.resize(f, (fw, h), interpolation=cv2.INTER_AREA); f = c
        wr.write(f)
    wr.release()


def calistir(d, ad, tur, tuval=None, **kw):
    im = cv2.imread(f"{d}/resim.png"); mk = cv2.imread(f"{d}/maske.png", 0)
    v = f"{d}/{ad}.avi"; video_yaz(v, im, mk, tur, tuval)
    R, (A, og, a, durag, im2) = vb.birlestir(v, f"{d}/resim.png", f"{d}/maske.png", f"{d}/{ad}.mp4", sure=4.0, fps=FPS, kodla_=False, sessiz=True, **kw)
    return R, A, og, durag, im2


def main():
    vb.alcak_oncelik()
    d = tempfile.mkdtemp(prefix="vbtest_")
    try:
        im = resim_uret(); mk = maske_uret()
        cv2.imwrite(f"{d}/resim.png", im); cv2.imwrite(f"{d}/maske.png", mk)
        esik = 1.5 * W / vb.REF_W
        print(f"eşik {esik:.2f} px (genişlik {W})")

        # A: kamera sabit
        R, A, og, durag, im2 = calistir(d, "a", "sabit")
        ko = R["kayma_once"]
        kontrol("A kamera sabit: kayma maks < eşik/2", ko["maks_px"] < esik / 2, f"maks {ko['maks_px']} px, eşik {esik}")
        kontrol("A aşan kare yok, zoom belirtisi yok", ko["asan_kare_adedi"] == 0 and not R["zoom_parallax_belirtisi"])
        kontrol("A durağan bölge BİREBİR resim (tüm çıktı kareleri, maks fark 0)",
                max(int(np.abs(vb.kare_uret(A, o)[durag].astype(np.int16) - im2[durag].astype(np.int16)).max()) for o in og[::5]) == 0)
        h_ = (mk > 127)
        farkli = np.abs(vb.kare_uret(A, og[len(og) // 2])[h_].astype(np.int16) - im2[h_].astype(np.int16)).mean()
        kontrol("A hareketli bölge videodan geliyor (resimden farklı)", farkli > 1.0, f"ort fark {farkli:.1f}")
        d_ = R["dongu"]
        kontrol("A dikiş önce BÜYÜK (yörünge kapanmıyor)", R["dikis_once_p99"] > 12, f"önce p95 {R['dikis_once_p99']:.1f}")
        kontrol("A dikiş sonra sıfıra yakın (≤ tipik ardışık*1.2 ya da ≤3) ve tamam", d_["dikis_tamam"] and d_["dikis_sonra_p99"] < R["dikis_once_p99"] / 2,
                f"sonra p95 {d_['dikis_sonra_p99']} tipik {d_['tipik_ardisik_p99']} mod {d_['mod']} capraz {d_['capraz_kare']}")
        kontrol("A durum TAMAM", R["durum"] == "TAMAM", str(R["uyarilar"]))
        # çapraz geçiş modu ayrıca
        R2, *_ = calistir(d, "a", "sabit", dongu="capraz")
        kontrol("A2 çapraz geçiş: dikiş kapandı, çıktı süresi ≈ hedef", R2["dongu"]["dikis_tamam"] and abs(R2["dongu"]["cikti_sure_sn"] - 4.0) < 0.1,
                f"p95 {R2['dongu']['dikis_once_p99']}->{R2['dongu']['dikis_sonra_p99']}, {R2['dongu']['cikti_sure_sn']} sn, {R2['dongu']['capraz_kare']} kare")
        R3, *_ = calistir(d, "a", "sabit", dongu="yok")
        kontrol("A3 döngü 'yok': dikiş KAPANMAZ (kontrol: araç gerçekten ölçüyor)", (not R3["dongu"]["dikis_tamam"]) and R3["durum"] == "UYARI")

        # B: kamera kaymış (negatif kontrol)
        RB, A, og, durag, im2 = calistir(d, "b", "kayma")
        kb = RB["kayma_once"]
        kontrol("B kaymış kamera: eşik AŞILIYOR (negatif kontrol)", kb["maks_px"] > esik and kb["asan_kare_adedi"] > 10 and RB["durum"] == "UYARI", f"maks {kb['maks_px']} px, aşan {kb['asan_kare_adedi']}")
        RS, A, og, durag, im2 = calistir(d, "b", "kayma", stabil=True)
        kontrol("B --stabil: kayma eşik altına iniyor", RS["kayma_sonra_stabil"]["maks_px"] < esik / 2 and RS["kayma_sonra_stabil"]["asan_kare_adedi"] == 0,
                f"önce maks {kb['maks_px']} -> sonra {RS['kayma_sonra_stabil']['maks_px']} px")
        kontrol("B --stabil sonrası durum TAMAM", RS["durum"] == "TAMAM", str(RS["uyarilar"]))

        # C: zoom
        RC, *_ = calistir(d, "c", "zoom")
        kontrol("C zoom: belirti yakalanıyor (çeyrek yayılım > eşik), durum UYARI", RC["zoom_parallax_belirtisi"] and RC["durum"] == "UYARI",
                f"yayılım {RC['kayma_once']['ceyrek_yayilim_maks_px']} px")

        # D: en-boy farkı
        RD, *_ = calistir(d, "d", "sabit", tuval=(1024, 576))
        kontrol("D 16:9 tuval: merkez kırpma raporlandı ve kayma küçük", RD["kirpilan_oran"] > 0.1 and RD["kayma_once"]["maks_px"] < esik,
                f"kırpılan %{RD['kirpilan_oran']*100:.1f}, kayma maks {RD['kayma_once']['maks_px']}")

        # E: mp4_bilgi referansı + CLI uçtan uca
        ref = os.path.join(KOK, "canli", "tablo_stage2_tam.mp4")
        if os.path.exists(ref):
            bi = vb.mp4_bilgi(ref)
            kontrol("E mp4_bilgi mevcut canlıyı okur (h264 high, 24 fps, ses yok, faststart, 1536x1024)",
                    bi["kodek"] == "h264" and bi["profil"] == "high" and abs(bi["fps"] - 24) < .01 and not bi["ses"] and bi["faststart"] and (bi["w"], bi["h"]) == (1536, 1024), str(bi))
        env = dict(os.environ, PYTHONUTF8="1")
        p = subprocess.run([sys.executable, "-X", "utf8", "-E", os.path.join(KOK, "araclar", "video_birlestir.py"), f"{d}/a.avi", f"{d}/resim.png", f"{d}/maske.png", f"{d}/cikti.mp4",
                            "--sure", "4", "--oyun-maske", f"{d}/m.png"], capture_output=True, text=True, env=env)
        print(p.stdout[-1500:], p.stderr[-500:])
        rp = f"{d}/cikti.rapor.json"
        ok = p.returncode == 0 and os.path.exists(rp)
        kontrol("E CLI uçtan uca: çıkış 0, rapor JSON var", ok, f"kod {p.returncode}")
        if ok:
            r = json.load(open(rp, encoding="utf-8"))
            yz = r.get("yazilan")
            kontrol("E çıktı dosyası yazıldı (mp4 ya da VP9 yedeği)", bool(yz) and os.path.exists(yz), f"{yz} {r.get('kodlama')}")
            if yz and yz.endswith(".mp4"):
                kontrol("E N167 uyumu: h264 high, ses yok, faststart, 24 fps", all(r["n167"]["uyum"][k] for k in ("h264_high", "ses_yok", "faststart", "fps_24")), str(r["n167"]["uyum"]))
            if yz:
                kontrol("E çıktıdan geri okuma: dikiş p99 küçük, durağan kayma < eşik", r["cikti_dogrulama"]["dikis_p99"] < 6 and max(r["cikti_dogrulama"]["kayma_px"]) < esik, str(r["cikti_dogrulama"])) if "cikti_dogrulama" in r else None
            kontrol("E oyun maskesi (RGBA) yazıldı", os.path.exists(f"{d}/m.png") and cv2.imread(f"{d}/m.png", cv2.IMREAD_UNCHANGED).shape[2] == 4)
    finally:
        shutil.rmtree(d, ignore_errors=True)
    print(f"\n{sum(SONUC)}/{len(SONUC)} geçti")
    sys.exit(0 if all(SONUC) else 1)


if __name__ == "__main__":
    main()
