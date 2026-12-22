"""N207: ChatGPT canlı videosunu RESİMLE birleştirir: durağan bölge resimden, hareketli bölge videodan; kayma ölçer; döngüyü dikişsiz kapatır; N167 biçiminde yazar.

Kullanım:
  python -X utf8 -E araclar/video_birlestir.py video.mp4 resim.png maske.png cikti.mp4 [--sure 8] [--fps 24] [--stabil]
         [--dongu otomatik|capraz|ara|yok] [--capraz-sn 0.75] [--yumusat 6] [--hedef-kb 1500]
         [--oyun-maske YOL.png] [--kare-dizini DIR] [--rapor YOL.json] [--kayma-esik 1.5]

Maske: SİYAH = durağan (resimden gelir, kare kare birebir resim), BEYAZ = hareket edebilir (videodan; kenar --yumusat px yumuşar,
yumuşama hareketli tarafa yatar: durağan piksel ASLA videoya karışmaz).
Adımlar: (1) video resim çerçevesine uydurulur (en-boy farkı varsa merkez kırpma, rapora yazılır); (2) KAYMA ÖLÇÜMÜ kare kare
(durağan bölgede faz korelasyonu: global kayma + 4 çeyrek kayması (zoom/parallax belirtisi) + piksel farkı); eşik aşılırsa UYARI
(çıkış kodu 3); --stabil ile kare başına öteleme düzeltilir; (3) birleştirme; (4) DÖNGÜ DİKİŞİ (ping-pong YOK: yön terslenmez):
en iyi döngü noktası araması ve/veya son N karenin ilk N kareye çapraz geçişi; dikiş farkı önce/sonra raporlanır;
(5) N167 biçimi: H.264 High yuv420p, ses yok, faststart, 24 fps, çözünürlük = resim; ffmpeg'de H.264 kodlayıcı yoksa
(yalnız VP9 varsa) UYARIYLA .webm yazılır ve H.264 için komut basılır (Actions'ta aynı araç çalışır).
Rapor: <cikti>.rapor.json (kare kare + özet)."""
import sys, os, json, glob, shutil, struct, subprocess, tempfile, argparse, time
import numpy as np, cv2

REF_W = 1536  # kayma eşiği (px) 1536 genişlik içindir; başka genişlikte orantılanır


def alcak_oncelik():
    """Mesai kuralı: BelowNormal, az iş parçacığı."""
    try:
        cv2.setNumThreads(2)
        if os.name == "nt":
            import ctypes
            ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
        else:
            os.nice(10)
    except Exception:
        pass


# ---------------------------------------------------------------- ffmpeg bulma
def ffmpeg_adaylari():
    a = []
    if os.environ.get("FFMPEG"): a.append(os.environ["FFMPEG"])
    w = shutil.which("ffmpeg")
    if w: a.append(w)
    try:
        import imageio_ffmpeg
        a.append(imageio_ffmpeg.get_ffmpeg_exe())
    except Exception:
        pass
    home = os.path.expanduser("~")
    for pat in (f"{home}/AppData/Local/ms-playwright/ffmpeg-*/ffmpeg-win64.exe", f"{home}/.cache/ms-playwright/ffmpeg-*/ffmpeg-linux"):
        a += sorted(glob.glob(pat))
    return [x for i, x in enumerate(a) if x and x not in a[:i]]


def ffmpeg_sec():
    """-> (yol, kodlayıcı) ; kodlayıcı: 'libx264' | 'libopenh264' | 'libvpx-vp9' | None (ffmpeg yok)."""
    en = None
    for y in ffmpeg_adaylari():
        try:
            c = subprocess.run([y, "-hide_banner", "-encoders"], capture_output=True, text=True, timeout=30).stdout
        except Exception:
            continue
        for k in ("libx264", "libopenh264"):
            if f" {k} " in c: return y, k
        if " libvpx-vp9 " in c and en is None: en = (y, "libvpx-vp9")
    return en or (None, None)


# ---------------------------------------------------------------- mp4 bilgisi (N167 ölçüsü)
def mp4_bilgi(yol):
    """mp4'ü ayrıştırır (ffprobe gerekmez): çözünürlük, fps, süre, profil/seviye, ses var mı, faststart, bitrate, boyut."""
    b = open(yol, "rb").read()
    ust, off = [], 0
    while off + 8 <= len(b):
        sz, t = struct.unpack(">I4s", b[off:off + 8])
        if sz == 1: sz = struct.unpack(">Q", b[off + 8:off + 16])[0]
        if sz == 0: sz = len(b) - off
        ust.append(t.decode("latin1")); off += sz
        if sz < 8: break
    i = b.find(b"avcC")
    c = cv2.VideoCapture(yol); w, h, fps, n = int(c.get(3)), int(c.get(4)), c.get(5), int(c.get(7)); c.release()
    sn = n / fps if fps else 0
    return {"kodek": "h264" if i > 0 else ("?" if b.find(b"mp4v") < 0 else "mpeg4"), "profil": {66: "baseline", 77: "main", 100: "high"}.get(b[i + 5], b[i + 5]) if i > 0 else None,
            "seviye": b[i + 7] / 10 if i > 0 else None, "w": w, "h": h, "fps": fps, "kare": n, "sure_sn": round(sn, 2), "ses": b.find(b"soun") > 0,
            "faststart": ("moov" in ust and "mdat" in ust and ust.index("moov") < ust.index("mdat")), "kb": len(b) // 1024,
            "kbps": int(len(b) * 8 / sn / 1000) if sn else 0}


def mevcut_canli_ozet(kok):
    """canli/*.mp4 (ambiyans hariç) için en büyük boyut ve ortak biçim (N167 karşılaştırma ölçüsü)."""
    d = []
    for f in glob.glob(f"{kok}/canli/*.mp4"):
        if os.path.basename(f).startswith("amb_"): continue
        d.append((os.path.getsize(f) // 1024, os.path.basename(f)))
    return {"en_buyuk_kb": max(d)[0] if d else None, "en_buyuk": max(d)[1] if d else None, "n": len(d),
            "ortanca_kb": int(np.median([x[0] for x in d])) if d else None,
            "beklenen": "h264 high 4.0 yuv420p, ses yok, faststart, 24 fps, 1536x1024 (tablo_*_tam)"}


# ---------------------------------------------------------------- okuma / uydurma
def uydur(fr, W, H):
    """Kareyi (W,H) çerçevesine uydurur: en-boy farkı varsa merkez kırp. -> (kare, kırpılan_oran)"""
    h, w = fr.shape[:2]
    hedef = W / H; ar = w / h; kirp = 0.0
    if abs(ar - hedef) / hedef > 0.005:
        if ar > hedef:
            nw = int(round(h * hedef)); x0 = (w - nw) // 2; fr = fr[:, x0:x0 + nw]; kirp = 1 - nw / w
        else:
            nh = int(round(w / hedef)); y0 = (h - nh) // 2; fr = fr[y0:y0 + nh]; kirp = 1 - nh / h
    if fr.shape[1] != W or fr.shape[0] != H:
        fr = cv2.resize(fr, (W, H), interpolation=cv2.INTER_AREA if fr.shape[1] > W else cv2.INTER_CUBIC)
    return fr, kirp


def video_oku(yol, W, H, fps_hedef, bellek):
    """Videoyu sırayla okuyup fps_hedef'e örnekler; uydurulmuş kareleri diske (memmap) yazar (RAM'de yalnız tek kare). -> (dizi, bilgi)"""
    c = cv2.VideoCapture(yol)
    if not c.isOpened(): sys.exit(f"video açılamadı: {yol}")
    kfps = c.get(5) or fps_hedef; kw, kh = int(c.get(3)), int(c.get(4)); n = int(c.get(7))
    if n <= 0:
        n = 0
        while c.grab(): n += 1
        c.release(); c = cv2.VideoCapture(yol)
    if n < 4: sys.exit("video çok kısa")
    sure = n / kfps
    m = max(1, int(round(sure * fps_hedef)))
    hedef = {}
    for i in range(m): hedef.setdefault(min(n - 1, int(round(i * kfps / fps_hedef))), []).append(i)
    A = np.lib.format.open_memmap(os.path.join(bellek, "ham.npy"), mode="w+", dtype=np.uint8, shape=(m, H, W, 3))
    kirp = 0.0; son = None; k = 0; yazilan = 0
    while k < n:
        ok, f = c.read()
        if not ok: break
        if k in hedef:
            son, kirp = uydur(f, W, H)
            for i in hedef[k]: A[i] = son; yazilan += 1
        k += 1
    c.release()
    if yazilan < m and son is not None:  # sayaç yanlış çıktıysa kalan kareler son kareyle doldurulur
        for i in range(m):
            if not A[i].any(): A[i] = son
    return A, {"kaynak_w": kw, "kaynak_h": kh, "kaynak_fps": round(kfps, 3), "kaynak_kare": n, "kaynak_sure_sn": round(sure, 2), "kirpilan_oran": round(kirp, 4),
               "kare_adedi": m, "fps": fps_hedef, "yeniden_ornekleme": abs(kfps - fps_hedef) > 0.01}


# ---------------------------------------------------------------- ölçüm
def agirlik_hazirla(durag):
    """Durağan çekirdek ağırlığı (yumuşak kenar): hareketli bölgenin (kare ile resim arasında farklı) kayma tahminine katkısı sıfır,
    maske kenarının kendisi de sahte 'sıfır kayma' tepesi vermesin diye kenar yumuşatılır."""
    w = cv2.erode(durag.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32)
    return cv2.GaussianBlur(w, (0, 0), 6)


def _pc(ga, gb, w, pencere):
    s = w.sum()
    if s < 100: return 0.0, 0.0, 0.0
    ma = (ga * w).sum() / s; mb = (gb * w).sum() / s
    (dx, dy), r = cv2.phaseCorrelate((ga - ma) * w, (gb - mb) * w, pencere)
    return dx, dy, r


def kayma_olc(gri_resim, gri_kare, w, pencere, ceyrek=True):
    """Durağan bölgede resim↔kare öteleme (dx,dy) (kare = resim + (dx,dy)); hareketli bölge ağırlık 0 (katkı vermez)."""
    dx, dy, r = _pc(gri_resim, gri_kare, w, pencere)
    out = {"dx": float(dx), "dy": float(dy), "guven": float(r)}
    if ceyrek:
        H, W = gri_resim.shape; q = []
        p = cv2.createHanningWindow((W // 2, H // 2), cv2.CV_32F)
        for yy in (0, H // 2):
            for xx in (0, W // 2):
                s = (slice(yy, yy + H // 2), slice(xx, xx + W // 2))
                if w[s].mean() < 0.03: q.append(None); continue
                qx, qy, qr = _pc(np.ascontiguousarray(gri_resim[s]), np.ascontiguousarray(gri_kare[s]), np.ascontiguousarray(w[s]), p)
                q.append([float(qx), float(qy)] if qr > 0.02 else None)
        v = [x for x in q if x]
        out["ceyrek"] = q
        out["ceyrek_yayilim"] = float(max(np.ptp([x[0] for x in v]), np.ptp([x[1] for x in v]))) if len(v) >= 3 else None
    return out


def piksel_fark(gri_resim, gri_kare, durag_ic):
    d = np.abs(gri_kare[durag_ic] - gri_resim[durag_ic])
    return {"ort": float(d.mean()), "p95": float(np.percentile(d, 95)), "maks": float(d.max())}


def gri(x): return cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).astype(np.float32)


def maske_hazirla(maske_yol, W, H, yumusat):
    m = cv2.imread(maske_yol, cv2.IMREAD_UNCHANGED)
    if m is None: sys.exit(f"maske okunamadı: {maske_yol}")
    if m.ndim == 3:
        m = m[..., 3] if m.shape[2] == 4 and m[..., 3].min() < 255 else cv2.cvtColor(m[..., :3], cv2.COLOR_BGR2GRAY)
    if m.shape[:2] != (H, W): m = cv2.resize(m, (W, H), interpolation=cv2.INTER_NEAREST)
    hareket = (m > 127).astype(np.uint8)
    # yumuşama hareketli tarafa yatar: önce yumuşama/2 kadar içe erit, sonra yumuşat, durağana sıfır zorla -> durağan piksel %100 resim
    r = max(1, int(round(yumusat / 2)))
    er = cv2.erode(hareket, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    a = cv2.GaussianBlur(er.astype(np.float32), (0, 0), max(0.5, yumusat / 2.0))
    a = np.minimum(a, hareket.astype(np.float32))
    durag = a <= 0.0
    # piksel-farkı ölçümü için kenardan uzak durağan çekirdek
    ic = cv2.erode((1 - hareket), np.ones((2 * (r + 2) + 1,) * 2, np.uint8)).astype(bool)
    return hareket.astype(bool), a, durag, ic


# ---------------------------------------------------------------- döngü
def dongu_uzakligi(A, a, adim=4):
    """Kareler arası hareketli bölge L1 uzaklığı (1/adim küçültülmüş gri) -> (n,n)."""
    from scipy.spatial.distance import cdist
    n = len(A); k = a[::adim, ::adim] > 0.5
    V = np.empty((n, int(k.sum())), np.float32)
    for i in range(n):
        g = cv2.cvtColor(A[i][::adim, ::adim], cv2.COLOR_BGR2GRAY).astype(np.float32)
        V[i] = g[k]
    return cdist(V, V, "cityblock") / V.shape[1]


def p95_hareket(f1, f2, a):
    """Hareketli bölgede iki kare farkı (1/2 küçültme + hafif bulanıklık: kodek gürültüsü sayılmaz). -> (p99, ort). Karar p99 ile (yerel sıçramayı p95 kaçırır)."""
    k = cv2.resize(a, (a.shape[1] // 2, a.shape[0] // 2), interpolation=cv2.INTER_AREA) > 0.5
    g = lambda x: cv2.GaussianBlur(cv2.cvtColor(cv2.resize(x, (x.shape[1] // 2, x.shape[0] // 2), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 1.0)
    d = np.abs(g(f1)[k] - g(f2)[k])
    return float(np.percentile(d, 99)), float(d.mean())


def dongu_kur(A, a, fps, sure, mod, capraz_sn, rapor):
    """Çıktı kare listesi üretir. -> (liste[(i, k_veya_None, w)], bilgi). Her öğe: kare i; k verilmişse i*(1-w)+k*w."""
    n = len(A); T = int(round(sure * fps))
    Nmax = max(0, int(round(capraz_sn * fps)))
    ilk_son = p95_hareket(A[n - 1], A[0], a)
    rapor["dikis_once_p99"], rapor["dikis_once_ort"] = ilk_son
    # tipik ardışık fark (referans)
    ard = [p95_hareket(A[i], A[i + 1], a)[0] for i in range(0, n - 1, max(1, n // 40))]
    tipik = float(np.median(ard)); rapor["tipik_ardisik_p99"] = tipik
    bas, son = 0, n  # kullanılacak aralık [bas, son)
    if mod in ("ara", "otomatik"):
        D = dongu_uzakligi(A, a)
        Lmin = min(n - 2, max(8, int(round(0.8 * min(n, T))) + Nmax)); Lmax = min(n - 1, T + Nmax)
        en = None
        for i in range(0, n - Lmin):
            for j in range(i + Lmin, min(n, i + Lmax + 1)):
                # tercih: küçük fark; eşit farkta uzun döngü
                c = D[i, j] * (1 + 0.5 * (1 - (j - i) / Lmax))
                if en is None or c < en[0]: en = (c, i, j)
        _, bas, son = en
        rapor["dongu_noktasi"] = {"bas": bas, "son": son, "uzaklik": float(D[bas, son]), "aday_uzunluk": son - bas}
    elif mod == "capraz":
        son = min(n, T + Nmax)
    elif mod == "yok":
        son = min(n, T)
    seg = list(range(bas, son))
    # çapraz geçiş
    N = 0
    if mod in ("capraz", "otomatik") and len(seg) > 6:
        N = min(Nmax, len(seg) // 3)
        if mod == "otomatik":
            # arama sonrası dikiş zaten tipik adım kadarsa çapraz geçiş gerekmez
            f = p95_hareket(A[seg[-1]], A[seg[0]], a)[0]
            if f <= max(1.2 * tipik, 3.0): N = 0
    ogeler = []
    L = len(seg) - N
    if mod != "yok":
        if N:
            # çıktı = seg[N:], son N kare başa doğru karışır: son kare ≈ seg[N-1] (ilk çıktı karesi seg[N]'in öncülü)
            for t in range(N, len(seg)):
                kk = t - (len(seg) - N)
                if kk >= 0:
                    w = (kk + 1) / (N + 1); ogeler.append((seg[t], seg[kk], w))
                else:
                    ogeler.append((seg[t], None, 0.0))
        else:
            ogeler = [(i, None, 0.0) for i in seg]
    else:
        ogeler = [(i, None, 0.0) for i in seg]
    bilgi = {"mod": mod, "capraz_kare": N, "cikti_kare": len(ogeler), "cikti_sure_sn": round(len(ogeler) / fps, 2), "hedef_sure_sn": sure}
    if len(ogeler) < T * 0.9: bilgi["uyari"] = f"çıktı hedeften kısa ({len(ogeler)/fps:.2f} sn < {sure} sn): video yeterince uzun değil"
    return ogeler, bilgi


def kare_uret(A, o):
    i, k, w = o
    if k is None: return A[i]
    return cv2.addWeighted(A[i], 1 - w, A[k], w, 0)


# ---------------------------------------------------------------- kodlama
def kodla(kareler, W, H, fps, cikti, ff, enc, hedef_kb):
    """Kare üreteci -> dosya. H.264 varsa N167 mp4; yoksa VP9 webm (uyarı). -> (yazılan_yol, ayar)"""
    if enc in ("libx264", "libopenh264"):
        denemeler = [23, 26, 29, 32]
        for crf in denemeler:
            vf = ["-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-profile:v", "high", "-level", "4.0", "-maxrate", "2500k", "-bufsize", "5000k"] \
                if enc == "libx264" else ["-c:v", "libopenh264", "-b:v", "1500k", "-profile:v", "high"]
            cmd = [ff, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-an", *vf,
                   "-pix_fmt", "yuv420p", "-movflags", "+faststart", cikti]
            p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
            try:
                for f in kareler(): p.stdin.write(np.ascontiguousarray(f).tobytes())
            except BrokenPipeError:
                pass
            p.stdin.close(); p.wait()
            if p.returncode != 0 or not os.path.exists(cikti): return None, {"hata": f"{enc} kodlaması başarısız"}
            if os.path.getsize(cikti) // 1024 <= hedef_kb or enc != "libx264": return cikti, {"kodlayici": enc, "crf": crf}
        return cikti, {"kodlayici": enc, "crf": denemeler[-1], "uyari": f"boyut hedefi ({hedef_kb} KB) tutmadı"}
    if enc == "libvpx-vp9":
        yol = os.path.splitext(cikti)[0] + ".webm"
        cmd = [ff, "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(fps), "-i", "pipe:0", "-an", "-c:v", "libvpx-vp9", "-crf", "30", "-b:v", "0",
               "-deadline", "good", "-cpu-used", "4", "-pix_fmt", "yuv420p", yol]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        try:
            for f in kareler(): p.stdin.write(cv2.imencode(".jpg", f, [cv2.IMWRITE_JPEG_QUALITY, 97])[1].tobytes())
        except BrokenPipeError:
            pass
        p.stdin.close(); p.wait()
        return yol, {"kodlayici": "libvpx-vp9", "uyari": "ffmpeg'de H.264 kodlayıcı YOK: N167 mp4 üretilemedi, yalnız .webm yazıldı; H.264 için kare dizisi + komut (rapor.h264_komut)"}
    return None, {"hata": "ffmpeg bulunamadı"}


# ---------------------------------------------------------------- ana akış
def birlestir(video, resim, maske, cikti, sure=8.0, fps=24, stabil=False, dongu="otomatik", capraz_sn=0.75, yumusat=6.0, hedef_kb=1500,
              kayma_esik=1.5, kodla_=True, oyun_maske=None, kare_dizini=None, sessiz=False):
    t0 = time.time(); alcak_oncelik()
    log = (lambda *a: None) if sessiz else (lambda *a: print(*a, flush=True))
    im = cv2.imread(resim, cv2.IMREAD_COLOR)
    if im is None: sys.exit(f"resim okunamadı: {resim}")
    H, W = im.shape[:2]
    hareket, a, durag, ic = maske_hazirla(maske, W, H, yumusat)
    esik = kayma_esik * W / REF_W
    bellek = tempfile.mkdtemp(prefix="vb_")
    R = {"video": os.path.basename(video), "resim": os.path.basename(resim), "w": W, "h": H, "kayma_esik_px": round(esik, 3), "yumusat_px": yumusat,
         "hareketli_alan_yuzde": round(float(hareket.mean()) * 100, 1), "durag_alan_yuzde": round(float(durag.mean()) * 100, 1)}
    try:
        A, vb = video_oku(video, W, H, fps, bellek); R.update(vb); n = len(A)
        if vb["kirpilan_oran"] > 0: log(f"UYUM: video en-boyu resimle farklı: merkezden %{vb['kirpilan_oran']*100:.1f} kırpıldı ({vb['kaynak_w']}x{vb['kaynak_h']} -> {W}x{H})")
        if vb["kaynak_sure_sn"] + 0.05 < sure: log(f"UYARI: video {vb['kaynak_sure_sn']} sn, istenen {sure} sn")
        gi = gri(im); wag = agirlik_hazirla(durag); pencere = cv2.createHanningWindow((W, H), cv2.CV_32F)
        # (2) ölçüm: ham kareler
        K = []
        for i in range(n):
            g = gri(A[i]); k = kayma_olc(gi, g, wag, pencere); k["fark"] = piksel_fark(gi, g, ic)
            k["kayma_px"] = float(np.hypot(k["dx"], k["dy"])); K.append(k)
        # renk/pozlama sapması (durağan bölgede video - resim ortalaması)
        renk = np.mean([(A[i][ic].astype(np.float32).mean(0) - im[ic].astype(np.float32).mean(0)) for i in range(0, n, max(1, n // 10))], 0)
        R["renk_sapma_BGR"] = [round(float(x), 2) for x in renk]
        ks = np.array([k["kayma_px"] for k in K])
        asan = [i for i, k in enumerate(K) if k["kayma_px"] > esik]
        yay = [k["ceyrek_yayilim"] for k in K if k.get("ceyrek_yayilim") is not None]
        R["kayma_once"] = {"ort_px": round(float(ks.mean()), 3), "maks_px": round(float(ks.max()), 3), "p95_px": round(float(np.percentile(ks, 95)), 3),
                           "asan_kare_adedi": len(asan), "asan_kareler": asan[:200], "ceyrek_yayilim_maks_px": round(float(max(yay)), 3) if yay else None,
                           "dx_ort": round(float(np.mean([k["dx"] for k in K])), 3), "dy_ort": round(float(np.mean([k["dy"] for k in K])), 3)}
        R["piksel_fark_once"] = {"ort": round(float(np.mean([k["fark"]["ort"] for k in K])), 2), "p95_ort": round(float(np.mean([k["fark"]["p95"] for k in K])), 2),
                                 "p95_maks": round(float(max(k["fark"]["p95"] for k in K)), 2), "maks": round(float(max(k["fark"]["maks"] for k in K)), 1)}
        R["kare_kare_once"] = [{"i": i, "dx": round(k["dx"], 3), "dy": round(k["dy"], 3), "kayma_px": round(k["kayma_px"], 3), "guven": round(k["guven"], 3),
                                "fark_p95": round(k["fark"]["p95"], 2), "fark_ort": round(k["fark"]["ort"], 2)} for i, k in enumerate(K)]
        zoom = bool(yay) and max(yay) > esik
        R["zoom_parallax_belirtisi"] = zoom
        uyarilar = []
        if asan: uyarilar.append(f"KAMERA KAYMIŞ: {len(asan)}/{n} karede global kayma > {esik:.2f} px (maks {ks.max():.2f} px)")
        if zoom: uyarilar.append(f"ZOOM/PARALAKS belirtisi: çeyrekler arası kayma yayılımı {max(yay):.2f} px (öteleme düzeltmesi yetmez)")
        if R["piksel_fark_once"]["p95_ort"] > 20 and not (stabil and not zoom): uyarilar.append(f"durağan bölgede piksel farkı yüksek (p95 ort {R['piksel_fark_once']['p95_ort']}): kar/titreme/içerik değişimi")
        if float(np.abs(renk).max()) > 4: uyarilar.append(f"renk/pozlama sapması {R['renk_sapma_BGR']} (BGR): hareketli bölge kenarında dikiş görünebilir")
        # (3) stabil + birleştirme (yerinde)
        if stabil:
            dx = np.array([k["dx"] for k in K]); dy = np.array([k["dy"] for k in K])
            gv = np.array([k["guven"] for k in K])
            # güvensiz kareler komşu ortancayla doldurulur
            for arr in (dx, dy):
                ort = np.median(arr[gv > 0.02]) if (gv > 0.02).any() else 0.0
                arr[gv <= 0.02] = ort
        sonra = []
        for i in range(n):
            f = A[i]
            if stabil:
                M = np.float32([[1, 0, -dx[i]], [0, 1, -dy[i]]])
                f = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
                g = gri(f); k = kayma_olc(gi, g, wag, pencere, ceyrek=False); k["kayma_px"] = float(np.hypot(k["dx"], k["dy"])); sonra.append(k["kayma_px"])
            a3 = a[..., None]
            A[i] = np.clip(im.astype(np.float32) * (1 - a3) + f.astype(np.float32) * a3 + 0.5, 0, 255).astype(np.uint8)
        if stabil:
            sa = np.array(sonra)
            R["kayma_sonra_stabil"] = {"ort_px": round(float(sa.mean()), 3), "maks_px": round(float(sa.max()), 3), "asan_kare_adedi": int((sa > esik).sum())}
            if asan and not (sa > esik).any() and not zoom:
                uyarilar = [u for u in uyarilar if not u.startswith("KAMERA KAYMIŞ")] + [f"kayma --stabil ile düzeltildi (öncesi maks {ks.max():.2f} px, sonrası maks {sa.max():.2f} px)"]
        R["uyarilar"] = uyarilar
        # durağan bölge birebir resim mi
        sap = int(max(np.abs(A[i][durag].astype(np.int16) - im[durag].astype(np.int16)).max() for i in range(0, n, max(1, n // 12))))
        R["durag_bolge_maks_fark_birlesik"] = sap
        # (4) döngü
        ogeler, db = dongu_kur(A, a, fps, sure, dongu, capraz_sn, R)
        ilk = kare_uret(A, ogeler[0]); son = kare_uret(A, ogeler[-1])
        d95, dort = p95_hareket(son, ilk, a)
        ard = [p95_hareket(kare_uret(A, ogeler[i]), kare_uret(A, ogeler[i + 1]), a)[0] for i in range(0, len(ogeler) - 1, max(1, len(ogeler) // 40))]
        db.update({"dikis_sonra_p99": round(d95, 3), "dikis_sonra_ort": round(dort, 3), "dikis_once_p99": round(R["dikis_once_p99"], 3),
                   "tipik_ardisik_p99": round(float(np.median(ard)), 3), "dikis_tamam": bool(d95 <= max(1.2 * float(np.median(ard)), 3.0))})
        R["dongu"] = db
        if not db["dikis_tamam"]: uyarilar.append(f"döngü dikişi kapanmadı (p99 {d95:.2f} > tipik ardışık {np.median(ard):.2f})")
        log(f"döngü: {db['mod']} çapraz {db['capraz_kare']} kare, çıktı {db['cikti_kare']} kare ({db['cikti_sure_sn']} sn); dikiş p99 önce {R['dikis_once_p99']:.2f} -> sonra {d95:.2f} (tipik ardışık {np.median(ard):.2f})")
        if "uyari" in db: uyarilar.append(db["uyari"])
        # (5) çıktı
        if oyun_maske:
            mw = 1024; mh = round(H * mw / W)
            al = cv2.resize((a * 255).astype(np.uint8), (mw, mh), interpolation=cv2.INTER_AREA)
            cv2.imwrite(oyun_maske, np.dstack([np.full((mh, mw, 3), 255, np.uint8), al])); R["oyun_maske"] = oyun_maske
        gen = lambda: (kare_uret(A, o) for o in ogeler)
        if kare_dizini:
            os.makedirs(kare_dizini, exist_ok=True)
            for i, f in enumerate(gen()): cv2.imwrite(os.path.join(kare_dizini, f"k_{i:04d}.png"), f)
            R["h264_komut"] = f'ffmpeg -framerate {fps} -i {kare_dizini}/k_%04d.png -an -c:v libx264 -preset slow -crf 23 -profile:v high -level 4.0 -pix_fmt yuv420p -movflags +faststart {cikti}'
        yazilan = None
        if kodla_:
            ff, enc = ffmpeg_sec(); R["ffmpeg"] = {"yol": ff, "kodlayici": enc}
            yazilan, kb = kodla(gen, W, H, fps, cikti, ff, enc, hedef_kb) if ff else (None, {"hata": "ffmpeg bulunamadı"})
            R["kodlama"] = kb
            if "uyari" in kb: uyarilar.append(kb["uyari"]); log("UYARI:", kb["uyari"])
            if "hata" in kb: uyarilar.append(kb["hata"])
            if "libvpx" in str(kb.get("kodlayici")):
                R["h264_komut"] = R.get("h264_komut") or f'araclar/video_birlestir.py {os.path.basename(video)} {os.path.basename(resim)} {os.path.basename(maske)} {os.path.basename(cikti)} (ffmpeg+libx264 olan makinede/Actions\'ta aynı komut)'
        if yazilan and yazilan.endswith(".mp4"):
            kok = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
            bilgi = mp4_bilgi(yazilan); ref = mevcut_canli_ozet(kok)
            ok = {"h264_high": bilgi["kodek"] == "h264" and bilgi["profil"] == "high", "ses_yok": not bilgi["ses"], "faststart": bilgi["faststart"],
                  "fps_24": abs(bilgi["fps"] - 24) < 0.01, "boyut_resim": (bilgi["w"], bilgi["h"]) == (W, H), "boyut_kb_mevcut_enbuyuk_alti": ref["en_buyuk_kb"] is None or bilgi["kb"] <= ref["en_buyuk_kb"],
                  "hedef_kb": bilgi["kb"] <= hedef_kb}
            R["n167"] = {"cikti": bilgi, "mevcut_canli": ref, "uyum": ok}
            # çıktıyı geri oku: durağan bölge kayması + dikiş
            c = cv2.VideoCapture(yazilan); fr = []
            while True:
                okk, f = c.read()
                if not okk: break
                fr.append(f)
            c.release()
            if fr:
                ks2 = [kayma_olc(gi, gri(f), wag, pencere, ceyrek=False) for f in (fr[0], fr[len(fr) // 2], fr[-1])]
                R["cikti_dogrulama"] = {"kare": len(fr), "kayma_px": [round(float(np.hypot(k["dx"], k["dy"])), 3) for k in ks2],
                                         "durag_fark_p95": round(float(np.mean([piksel_fark(gi, gri(f), ic)["p95"] for f in (fr[0], fr[len(fr) // 2], fr[-1])])), 2),
                                         "dikis_p99": round(p95_hareket(fr[-1], fr[0], a)[0], 3)}
        R["yazilan"] = yazilan; R["uyarilar"] = uyarilar
        R["durum"] = "UYARI" if (asan and not (stabil and R["kayma_sonra_stabil"]["asan_kare_adedi"] == 0)) or zoom or not db["dikis_tamam"] else "TAMAM"
        R["sure_s"] = round(time.time() - t0, 1)
        if cikti:
            rp = (os.path.splitext(cikti)[0]) + ".rapor.json"
            json.dump(R, open(rp, "w", encoding="utf-8"), ensure_ascii=False, indent=1); R["rapor_yolu"] = rp
        R["_cikti_kareleri"] = None
        return R, (A, ogeler, a, durag, im)
    finally:
        pass


def ozet_yaz(R):
    ko = R["kayma_once"]
    print(f"[{R['durum']}] {R['video']} -> {R.get('yazilan')}")
    print(f"  kare {R['kare_adedi']} @ {R['fps']} fps | kaynak {R['kaynak_w']}x{R['kaynak_h']} {R['kaynak_fps']} fps {R['kaynak_sure_sn']} sn | durağan %{R['durag_alan_yuzde']} hareketli %{R['hareketli_alan_yuzde']}")
    print(f"  kayma (eşik {R['kayma_esik_px']} px): ort {ko['ort_px']} maks {ko['maks_px']} p95 {ko['p95_px']} | aşan {ko['asan_kare_adedi']}/{R['kare_adedi']} | çeyrek yayılım maks {ko['ceyrek_yayilim_maks_px']}")
    if "kayma_sonra_stabil" in R: print("  stabil sonrası:", R["kayma_sonra_stabil"])
    print(f"  durağan piksel farkı (video-resim): ort {R['piksel_fark_once']['ort']} p95(ort) {R['piksel_fark_once']['p95_ort']} maks {R['piksel_fark_once']['maks']} | birleşik çıktıda durağan sapma maks {R['durag_bolge_maks_fark_birlesik']}")
    d = R["dongu"]; print(f"  dikiş p99: {d['dikis_once_p99']} -> {d['dikis_sonra_p99']} (tipik ardışık {d['tipik_ardisik_p99']}) tamam={d['dikis_tamam']}")
    if "n167" in R: print("  N167:", {k: v for k, v in R["n167"]["uyum"].items()}, "|", R["n167"]["cikti"]["kb"], "KB")
    if "cikti_dogrulama" in R: print("  çıktı doğrulama:", R["cikti_dogrulama"])
    for u in R["uyarilar"]: print("  !", u)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video"); ap.add_argument("resim"); ap.add_argument("maske"); ap.add_argument("cikti")
    ap.add_argument("--sure", type=float, default=8.0); ap.add_argument("--fps", type=float, default=24)
    ap.add_argument("--stabil", action="store_true"); ap.add_argument("--dongu", default="otomatik", choices=["otomatik", "capraz", "ara", "yok"])
    ap.add_argument("--capraz-sn", type=float, default=0.75); ap.add_argument("--yumusat", type=float, default=6.0)
    ap.add_argument("--hedef-kb", type=int, default=1500); ap.add_argument("--kayma-esik", type=float, default=1.5)
    ap.add_argument("--oyun-maske"); ap.add_argument("--kare-dizini")
    a = ap.parse_args()
    R, _ = birlestir(a.video, a.resim, a.maske, a.cikti, a.sure, a.fps, a.stabil, a.dongu, a.capraz_sn, a.yumusat, a.hedef_kb, a.kayma_esik, True, a.oyun_maske, a.kare_dizini)
    ozet_yaz(R)
    sys.exit(0 if R["durum"] == "TAMAM" else 3)


if __name__ == "__main__":
    main()
