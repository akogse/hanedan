"""N152-5: KULE_OLCEK karşı ölçüsü. KULE_OLCEK küçülünce kuleler yuvaya sığar ama küçük ekranda birbirinden ayırt edilemez olabilir.
Küçük Android boylarında (varsayılan 640x360, 800x360, 360x640) her kule türü aynı sahnede kurulur; her kulenin tam boy kırpığı
(1:1, cihaz pikseli) ve fon farkından çıkarılan maskesi alınır. İKİLİ benzerlik: SSIM (maskeli, alt-ortadan hizalı), siluet IoU,
renk (ton-doygunluk) histogram kesişimi. Üçü de eşiği aşan çift AYIRT EDİLEMEZ sayılır. Ayrıca kulenin ekrandaki piksel yüksekliği (en az 56 px).
Kullanım: python araclar/kule_ayirt.py [boy,boy..] [olcek,olcek..] [--yaz klasor]   (karşılaştırma için örn. 640x360,800x360 1.15,1.35; chrome + playwright)
Çıkış 1: ayırt edilemeyen çift ya da çok küçük kule var."""
import functools, http.server, json, os, socketserver, sys, threading
import numpy as np
from PIL import Image
from scipy.ndimage import uniform_filter
from playwright.sync_api import sync_playwright
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')
E_SSIM, E_IOU, E_RENK, E_YUK = 0.80, 0.85, 0.85, 56
TURLER = ['archer', 'barracks', 'fire', 'frost', 'ballista', 'storm', 'eagle', 'alchemist', 'rune']

class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class Srv(socketserver.ThreadingMixIn, socketserver.TCPServer): daemon_threads = True

KUR = """async ([sid, lv, olcek, turler]) => {
  const g = window.__game;
  const s = P(); s.snapshot = null; s.tutorialDone = new Proxy({}, { get: () => true, set: () => true }); s.seenTowers = Object.keys(oe); s.seenEnemies = Object.keys(Te);
  g.scene.getScenes(true).forEach(x => x.scene.key !== 'Arka' && g.scene.stop(x.scene.key));
  g.scene.start('Battle', { stageId: sid });
  for (let i = 0; i < 600; i++) { const b = g.scene.getScene('Battle'); if (b && b.stage && b.stage.buildSpots && !b.load.isLoading() && b.cameras.main.alpha > 0.99) break; await new Promise(r => setTimeout(r, 100)); }
  await new Promise(r => setTimeout(r, 3500));
  const b = g.scene.getScene('Battle');
  if (olcek) KULE_OLCEK = olcek;
  b.gold = 1e6; b.paused = true;
  b.enemies.forEach(e => e.alive && (e.view.setVisible(false)));
  return { spots: b.stage.buildSpots.length, kullanilabilir: b.availableTowers() };
}"""
YER = """() => {
  const g = window.__game, b = g.scene.getScene('Battle'), wv = b.cameras.main.worldView, mn = new Set(b.stage.mineSpots);
  const ys = b.stage.buildSpots.map((q, i) => ({ q, i })).filter(o => !mn.has(o.i) && o.q.x > wv.x + 200 && o.q.x < wv.right - 200 && o.q.y > wv.y + 240 && o.q.y < wv.bottom - 60);
  // komşusundan en uzak yuva (başka kule/yuva görüntüsü maskeye karışmasın)
  const uz = o => Math.min(...b.stage.buildSpots.filter((_, i) => i !== o.i).map(q => Math.hypot(q.x - o.q.x, q.y - o.q.y)));
  ys.sort((a, c) => uz(c) - uz(a));
  return ys[0]?.i ?? 0;
}"""
YERLES = """async ([i, t, lv]) => {
  const g = window.__game, b = g.scene.getScene('Battle'), wv = b.cameras.main.worldView, k = g.scale.width / wv.width;
  b.placeTower(i, t, lv, undefined, true);
  await new Promise(r => setTimeout(r, 1800));
  const sp = b.towers[i]?.sprite; if (!sp) return null;
  const r = sp.getBounds();
  return { kutu: [(r.x - wv.x) * k, (r.y - wv.y) * k, r.width * k, r.height * k], W: g.scale.width };
}"""
SAT = """async (i) => { const b = window.__game.scene.getScene('Battle'); if (b.towers[i]) b.sellTower(i); await new Promise(r => setTimeout(r, 1200)); }"""

def ssim(a, b, w=7):
    a, b = a.mean(2), b.mean(2)
    mu_a, mu_b = uniform_filter(a, w), uniform_filter(b, w)
    saa = uniform_filter(a * a, w) - mu_a ** 2; sbb = uniform_filter(b * b, w) - mu_b ** 2; sab = uniform_filter(a * b, w) - mu_a * mu_b
    c1, c2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2
    return float((((2 * mu_a * mu_b + c1) * (2 * sab + c2)) / ((mu_a ** 2 + mu_b ** 2 + c1) * (saa + sbb + c2))).mean())

def hs(rgb, m):
    im = Image.fromarray(rgb.astype(np.uint8)).convert('HSV'); h = np.asarray(im, np.float32)
    H, S, V = h[..., 0][m] / 256 * 12, h[..., 1][m] / 256 * 4, h[..., 2][m] / 256 * 3
    if not len(H): return np.zeros(12 * 4 * 3)
    idx = (H.astype(int) * 12 + S.astype(int)) * 3 + V.astype(int)
    c = np.bincount(np.clip(idx, 0, 143), minlength=144).astype(np.float32)
    return c / c.sum()

def hazir(img, bg, kutu, S):
    """kutu çevresi; fon farkından maske; alt-orta hizalı SxS tuval (cihaz pikseli, ölçeklenmez)"""
    x, y, w, h = [int(round(v)) for v in kutu]
    x0, y0, x1, y1 = max(0, x - 8), max(0, y - 8), min(img.shape[1], x + w + 8), min(img.shape[0], y + h + 8)
    a, b = img[y0:y1, x0:x1].astype(np.float32), bg[y0:y1, x0:x1].astype(np.float32)
    m = np.abs(a - b).sum(2) > 45
    ys, xs = np.where(m)
    if len(ys) < 20: return None
    ty0, ty1, tx0, tx1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    a, m = a[ty0:ty1, tx0:tx1], m[ty0:ty1, tx0:tx1]
    kan = np.full((S, S, 3), 128, np.float32); km = np.zeros((S, S), bool)
    hh, ww = min(m.shape[0], S), min(m.shape[1], S)
    ox = (S - ww) // 2; oy = S - hh
    a, m = a[-hh:, (m.shape[1] - ww) // 2:(m.shape[1] - ww) // 2 + ww], m[-hh:, (m.shape[1] - ww) // 2:(m.shape[1] - ww) // 2 + ww]
    kan[oy:oy + hh, ox:ox + ww][m] = a[m]; km[oy:oy + hh, ox:ox + ww] = m
    return kan, km, (m.shape[0], m.shape[1])

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    yaz = sys.argv[sys.argv.index('--yaz') + 1] if '--yaz' in sys.argv else None
    if yaz: args = [a for a in args if a != yaz]
    boylar = (args[0] if args else '640x360,800x360,360x640').split(',')
    olcekler = [float(x) for x in (args[1] if len(args) > 1 else '1.15').split(',')]
    srv = Srv(('127.0.0.1', 0), functools.partial(Sessiz, directory=KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    kayit = json.load(open(os.path.join(KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    ihlal = 0; ozet = []
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        for boy in boylar:
            cw, ch = map(int, boy.split('x'))
            for olcek in olcekler:
                for lv in (1, 3):
                    cx = br.new_context(viewport={'width': cw, 'height': ch}, device_scale_factor=1, service_workers='block'); pg = cx.new_page()
                    pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
                    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
                    pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
                    pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
                    pg.evaluate("()=>{const g=window.__game; window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; P().rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; j(); g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key))}")
                    kul = pg.evaluate(KUR, [32, lv, olcek, TURLER])
                    tur = [t for t in TURLER if t in kul['kullanilabilir']]
                    yol = os.path.join(KOK, 'notlar', 'inceleme', 'kural_denetimi', '_t.png'); os.makedirs(os.path.dirname(yol), exist_ok=True)
                    yer = pg.evaluate(YER); cv = pg.locator('canvas').first; ks = {}; yuk = {}
                    for t in tur:
                        cv.screenshot(path=yol); bg = np.asarray(Image.open(yol).convert('RGB'))
                        r = pg.evaluate(YERLES, [yer, t, lv])
                        if not r: continue
                        cv.screenshot(path=yol); img = np.asarray(Image.open(yol).convert('RGB'))
                        h_ = hazir(img, bg, [v * img.shape[1] / r['W'] for v in r['kutu']], 160)
                        if h_: ks[t] = h_; yuk[t] = h_[2][0]
                        pg.evaluate(SAT, yer)
                    os.path.exists(yol) and os.remove(yol)
                    S = 160
                    kotu = []; hepsi = []
                    ts = sorted(ks)
                    for i, a in enumerate(ts):
                        for b in ts[i + 1:]:
                            (ia, ma, _), (ib, mb, _) = ks[a], ks[b]
                            u = (ma | mb).sum(); iou = float((ma & mb).sum() / max(u, 1))
                            ss = ssim(ia * (ma | mb)[..., None], ib * (ma | mb)[..., None])
                            ha, hb = hs(ia, ma), hs(ib, mb); renk = float(np.minimum(ha, hb).sum())
                            hepsi.append((min(ss / E_SSIM, iou / E_IOU, renk / E_RENK), a, b, ss, iou, renk))
                            if ss > E_SSIM and iou > E_IOU and renk > E_RENK: kotu.append((a, b, ss, iou, renk))
                    kucuk = {t: y for t, y in yuk.items() if y < E_YUK}
                    ihlal += len(kotu) + len(kucuk)
                    print(f'{boy} olcek {olcek} seviye {lv}: {len(ks)} kule, piksel yükseklik min {min(yuk.values()) if yuk else 0} ort {np.mean(list(yuk.values())) if yuk else 0:.0f}; ayırt edilemeyen çift {len(kotu)}; çok küçük {kucuk}', flush=True)
                    if hepsi:
                        k_ = max(hepsi); print(f'    en benzer çift: {k_[1]}~{k_[2]} ssim {k_[3]:.2f} iou {k_[4]:.2f} renk {k_[5]:.2f} (eşik {E_SSIM}/{E_IOU}/{E_RENK}, üçü birden aşılırsa ayırt edilemez)', flush=True)
                    for a, b, ss, iou, renk in kotu: print(f'    {a}~{b} ssim {ss:.2f} iou {iou:.2f} renk {renk:.2f}', flush=True)
                    # en yüksek benzerlikli üç çifti de yaz (eşik altı olsa da)
                    if yaz:
                        os.makedirs(yaz, exist_ok=True)
                        sira = [tur_ for tur_ in ts]
                        fark = Image.new('RGB', (S * len(sira), S))
                        for n, t in enumerate(sira): fark.paste(Image.fromarray(ks[t][0].astype(np.uint8)), (n * S, 0))
                        fark.save(os.path.join(yaz, f'kule_ayirt_{boy}_{olcek}_L{lv}.png'))
                    ozet.append((boy, olcek, lv, min(yuk.values()) if yuk else 0, len(kotu)))
                    cx.close()
        br.close()
    srv.shutdown()
    print('ÖZET (boy, ölçek, seviye, en küçük piksel yükseklik, ayırt edilemeyen çift):', ozet)
    sys.exit(1 if ihlal else 0)
if __name__ == "__main__": main()
