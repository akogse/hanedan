# N179: kale konumu (köprü ayağı 'ankraj') her harita için yolun KENDİ üzerinde, kale görselinin footprint'i sığacak en uç noktaya seçilir.
# Çıktı: araclar/n179_ankraj.json  {anahtar: {x, y, G, ayna, oncekiF, ...}}; oyun.js TABLO girişlerindeki `ankraj: b(x, y)` bu dosyadan yazılır (--yaz).
# Kullanım: python -E araclar/n179_ankraj.py        (ölçüm verisini araclar/n179_veri.json'a yazar, seçilen ankrajları yazdırır)
#           python -E araclar/n179_ankraj.py --yaz  (ankraj + kale boyunu kaynak/oyun.js TABLO girişlerine işler; sonra python kaynak/derle.py)
# Kısıtlar: ayak yol çizgisinin üstünde ve çok kollu haritada kolların birleştiği yerden sonra; görsel tuvali harita kenarından taşmaz;
#           kule yuvası kalenin altında kalmaz; kale tepesi tablonun üstüne (alan[0]-270) taşmaz; seçilen yol bitişine (bit) en yakın nokta.
import json, os, sys, functools, threading, math, re
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K
KOK = K.KOK
KOP = (0.115, 0.915); KAP = (0.30, 0.77)
N = 150
def maske(f):
    a = np.array(Image.open(os.path.join(KOK, f)).convert('RGBA'))[..., 3]
    a = a.reshape(N, a.shape[0] // N, N, a.shape[1] // N).max(axis=(1, 3))
    return a > 24
MASK = maske('assets/kale_buyuk.webp') | maske('assets/kozmetik/kale_kizilay.webp')
YS, XS = np.nonzero(MASK)
U = (XS + 0.5) / N; V = (YS + 0.5) / N   # görsel kesirleri

JS = r"""(sid) => {
  const b = window.__game.scene.getScene('Battle'), TB = b.stage.tablo;
  const ps = TB.paths.map(r => new ks(r));
  const G = b.genis;
  return { img: TB.img, key: haritaTam(b.stage), raw: TB.paths.map(r => r.map(q => [q.x, q.y])), pts: ps.map(p => p.pts.map(q => [q.x, q.y])), spots: TB.spots.map(q => [q.x, q.y]),
    alan: TB.alan, G0: TB.kale ?? KALE_GEN, sol: G.x + 20, sag: G.x + G.w - 20, castle: [TB.castle.x, TB.castle.y], bit: [TB.paths[0][TB.paths[0].length - 2].x, TB.paths[0][TB.paths[0].length - 2].y],
    F0: [b.castle.x, b.castle.y], G1: b.castle.displayWidth, ayna0: !!b.castle.flipX, mines: (TB.mines ?? []).map(i => [TB.spots[i].x, TB.spots[i].y]) };
}"""

def ayna_mi(pts, k):
    # yol kaleye soldan mı sağdan mı geliyor: F'den 230 birim geriden F'e
    i = k; yol = 0
    while i > 0 and yol < 230: yol += math.dist(pts[i], pts[i - 1]); i -= 1
    dx, dy = pts[k][0] - pts[i][0], pts[k][1] - pts[i][1]
    return dx < -0.5 * math.hypot(dx, dy)

def ayak(F, G, ayna):
    """kale görselinin dolu piksellerinin dünya koordinatı"""
    x = F[0] + ((KOP[0] - U) if ayna else (U - KOP[0])) * G
    y = F[1] + (V - KOP[1]) * G
    return x, y

def degerlendir(F, G, ayna, d):
    x, y = ayak(F, G, ayna)
    ih = []
    ust = y.min() - d['alan'][0]
    alt = y.max() - d['alan'][1]
    ort = []
    # yuva (kule yeri) kalenin altında kalıyor mu: yuva merkezi (x, y+22), 48 birim payla
    kapli = 0
    for sx, sy in d['spots']:
        if np.any(((x - sx) ** 2 + (y - (sy + 22)) ** 2) < 48 ** 2): kapli += 1
    # oyun kodundaki kenar denetimiyle aynı: görselin TUVAL genişliği harita kenarından taşmaz
    sol_k, sag_k = (F[0] - (1 - KOP[0]) * G, F[0] + KOP[0] * G) if ayna else (F[0] - KOP[0] * G, F[0] + (1 - KOP[0]) * G)
    return {'sol': sol_k, 'sag': sag_k, 'ust': ust, 'alt': alt, 'kapli': kapli}

def acik_yol(d, F, G, ayna, k, ib):
    """F ile boyalı yolun bitişi (bit) arasındaki yol parçasının kale görselince ÖRTÜLMEYEN uzunluğu (birim)"""
    x, y = ayak(F, G, ayna); pts = d['pts'][0]; acik = 0.0
    for i in range(k, ib):
        a, b = pts[i], pts[i + 1]
        ort = np.any(((x - a[0]) ** 2 + (y - a[1]) ** 2) < 30 ** 2)
        if not ort: acik += math.dist(a, b)
    return acik

def ara(d, tol_ust, tol_alt):
    pts = d['pts'][0]
    ib = min(range(len(pts)), key=lambda k: math.dist(pts[k], d['bit']))
    kimler = []
    for k in range(ib, 20, -1):
        F = pts[k]
        if any(min(math.dist(F, q) for q in P) > 12 for P in d['pts'][1:]): continue
        ayna = ayna_mi(pts, k)
        for G in sorted({d['G0'], 500, 470, 440}, reverse=True):
            if G > d['G0']: continue
            r = degerlendir(F, G, ayna, d)
            if r['kapli'] == 0 and r['sol'] >= d['sol'] and r['sag'] <= d['sag'] and r['ust'] >= tol_ust and r['alt'] <= tol_alt:
                return {'k': k, 'ib': ib, 'F': F, 'G': G, 'ayna': ayna, 'acik': acik_yol(d, F, G, ayna, k, ib), **r}
    return None

def main():
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=KOK))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    adres = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    kayit = json.load(open(os.path.join(KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    sonuc = {}
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); pg = ctx.new_page()
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
        pg.goto(adres)
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        for sid in list(range(1, 33)) + [99, 199]:
            pg.evaluate("(sid)=>{const s=P(); s.snapshot=null; s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}", sid)
            pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99&&b.castle)})()", timeout=90000); pg.wait_for_timeout(1500)
            d = pg.evaluate(JS, sid); d['sid'] = sid
            sonuc[sid] = d
        br.close()
    srv.shutdown()
    json.dump(sonuc, open(os.path.join(KOK, 'araclar', 'n179_veri.json'), 'w'), ensure_ascii=False)
    return sonuc
def sec(d): return ara(d, -270, 40)

def yaz(V):
    oy = open(os.path.join(KOK, 'kaynak', 'oyun.js'), encoding='utf-8').read()
    a = oy.index('var TABLO = {'); b = oy.index('var TABLO_VIDEO'); T = oy[a:b]
    for sid, d in V.items():
        r = sec(d)
        if not r: print('YER YOK:', sid, d['key']); continue
        x, y = r['F']
        m = re.search(r'\n  ' + d['key'] + r': \{\n(.*?)\n  \},(?=\n)', T, re.S); g = m.group(1)
        g2 = re.sub(r'\n    ankraj: b\([^)]*\),', '', re.sub(r'\n    kale: \d+,', '', g))
        ins = '\n    ankraj: b(%d, %d),' % (round(x), round(y)) + ('\n    kale: %d,' % r['G'] if r['G'] != 540 else '')
        T = T.replace(g, re.sub(r'(\n    castle: b\(\d+, \d+\),)', lambda mm: mm.group(1) + ins, g2))
    open(os.path.join(KOK, 'kaynak', 'oyun.js'), 'w', encoding='utf-8').write(oy[:a] + T + oy[b:])

if __name__ == '__main__':
    VERI = main()
    for sid, d in VERI.items():
        r = sec(d)
        print(sid, d['key'], r and {'F': [round(v) for v in r['F']], 'G': r['G'], 'bit_uzak': round(math.dist(r['F'], d['bit'])), 'acik': round(r['acik'])})
    if '--yaz' in sys.argv: yaz(VERI)
