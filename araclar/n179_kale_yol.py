# N179: kale kapısı ile yolun bittiği yer arasındaki uzaklığı her savaş haritasında (32 bölüm + Sonsuz + Kızıl Ay) ve iki kale görünümünde
# (normal, Kızıl Ay) ölçer. Başsız oyun açılır, kale konumu + kapı noktası + boyalı yolun son noktası okunur, kapı bölgesi 1:1 kırpılır.
# Kullanım: python -E araclar/n179_kale_yol.py [--kirpik] [--json yol] [id,id,...]
#   --kirpik : kapı çevresinden en yakın yakınlaştırmada 1:1 kırpık yazar (notlar/inceleme/kullanici_gorsel/n179_<id>_<gorunum>.jpg)
# Çıktı: JSON (varsayılan notlar/inceleme/kale_yol_olcum.json). gerileme.py `t_kapi_yol` aynı ölçümü canlı çalıştırır (olc_hepsi + bulgular; tavan TAVAN=12 birim).
#   --ham: şerit/zemin gizli kırpık da yazar, --isaret: ham kırpığa bit/F/D işareti çizer. Köprü ayağı = kapıya giriş noktası (yuvalar.json kale_buyuk[2:4]).
import json, os, sys, functools, threading
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K
KOK = K.KOK
try:
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)  # BELOW_NORMAL (N181 mesai modu)
except Exception: pass
ARG = [a for a in sys.argv[1:]]
CIK = ARG[ARG.index('--cikti') + 1] if '--cikti' in ARG else os.path.join(KOK, 'notlar', 'inceleme', 'kullanici_gorsel')
os.makedirs(CIK, exist_ok=True)
KIRPIK = '--kirpik' in ARG
ISARET = '--isaret' in ARG
JSON_YOL = os.path.join(KOK, 'notlar', 'inceleme', 'kale_yol_olcum.json')
if '--json' in ARG: JSON_YOL = ARG[ARG.index('--json') + 1]
KIMLER = [a for a in ARG if a[:1].isdigit() and a.replace(',', '').isdigit()]
IDLER = [int(x) for x in KIMLER[0].split(',')] if KIMLER else list(range(1, 33)) + [99, 199]
GORUNUMLER = ['normal', 'kizilay']
BOY = (932, 430)

OLC = r"""() => {
  const b = window.__game.scene.getScene('Battle'), c = b.castle, TB = b.stage.tablo, P0 = b.paths[0], n = P0.pts.length;
  const D = P0.pts[n - 2], ham = TB ? TB.paths[0] : null, bit = ham ? ham[ham.length - 2] : null;
  const yol = (b.children.list.filter(o => o.texture && /^kale_yolu_/.test(o.texture.key))).length;
  const cam = b.cameras.main, ky = kaleKapiYuva(c.texture.key);
  const pts0 = b.paths[0].pts.map(q => [q.x, q.y]);
  const yolTam = TB ? new ks(TB.paths[0]).pts.map(q => [q.x, q.y]) : [];
  // boyalı yol: bitişe (son kontrol noktasından önceki nokta) kadar; sonrası kale çapasına giden çizgi, resimde yol değil
  const ib = bit ? yolTam.reduce((e, q, k) => (Math.hypot(q[0] - bit.x, q[1] - bit.y) < Math.hypot(yolTam[e][0] - bit.x, yolTam[e][1] - bit.y) ? k : e), 0) : 0;
  const yolPts = yolTam.slice(0, ib + 1);
  return { pts0, yolPts, avlu: !!(TB && TB.avlu && !N270AVLU.kapali), takim: !!(TB && TB.takim && AVLUTAKIM.acikMi(TB)), tablo: !!TB, img: TB && TB.img, kaleKey: c.texture.key, F: { x: c.x, y: c.y }, ox: c.originX, oy: c.originY, G: c.displayWidth, ayna: !!c.flipX,
    D: { x: D.x, y: D.y }, bit: bit && { x: bit.x, y: bit.y }, ham_son: ham && { x: ham[ham.length - 1].x, y: ham[ham.length - 1].y }, ham_n: ham && ham.length,
    seritVar: yol > 0, zoom: cam.zoom, acilisZoom: b.acilisZoom, maxZoom: b.maxZoom, minZoom: b.minZoom, KALE_KAPI: [ky[0], ky[1]], KOPRU_AYAK: [ky[2], ky[3]], ucNoktalar: b.paths.map(p => { const q = p.pts[p.pts.length - 1]; return [q.x, q.y]; }) };
}"""

def hazirla(pg, gor):
    """Kızıl Ay görünümü: kozmetik kapalı olsa da kale_kizilay dokusu zorlanır (kozPlan yamalanır; yalnız test sayfasında)"""
    pg.evaluate("()=>{zt.kale_kizilay='assets/kozmetik/kale_kizilay.webp'; window.__kozEski=window.__kozEski||kozPlan;}")
    if gor == 'kizilay': pg.evaluate("()=>{window.kozPlan=()=>({g:null,kale:'kale_kizilay',kule:[],hale:null,isabet:null});}")
    else: pg.evaluate("()=>{window.kozPlan=window.__kozEski;}")

def savas_ac(pg, sid):
    pg.evaluate("(sid)=>{const s=P(); s.snapshot=null; s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}", sid)
    pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99&&b.castle)})()", timeout=90000); pg.wait_for_timeout(1200)

TAVAN = 12.0       # kapı-yol mesafesi tavanı (birim): köprü ayağı ile yol çizgisi
ACIK_TAVAN = 40.0  # ayak ile boyalı yolun bitişi arasında kalenin ÖRTMEDİĞİ yol parçası (birim)
import math
import numpy as np
def _maske():
    def m(f):
        a = np.array(Image.open(os.path.join(KOK, f)).convert('RGBA'))[..., 3]
        N = 150; a = a.reshape(N, a.shape[0] // N, N, a.shape[1] // N).max(axis=(1, 3)); return a > 24
    return m('assets/kale_buyuk.webp'), m('assets/kozmetik/kale_kizilay.webp')
def metrikler(o, kizilay):
    """o: OLC çıktısı -> ölçüler (birim). ayak_yol: köprü ayağının yol çizgisine uzaklığı; merkez_yol: kapı merkezinin yola uzaklığı (bilgi);
    kapi_sapma: oyundaki kapı noktasının yuvalar.json kapı noktasından sapması; acik_yol: ayaktan boyalı yol bitişine kadar kalenin örtmediği yol."""
    F = (o['F']['x'], o['F']['y']); D = (o['D']['x'], o['D']['y']); G = o['G']; ay = o['ayna']
    yp = o['yolPts']; ayak_yol = min(math.dist(F, q) for q in yp)
    merkez_yol = min(math.dist(D, q) for q in yp)
    kap, kop = o['KALE_KAPI'], o['KOPRU_AYAK']
    bekle = (F[0] + ((kop[0] - kap[0]) if ay else (kap[0] - kop[0])) * G, F[1] + (kap[1] - kop[1]) * G)
    kapi_sapma = min(math.dist(bekle, q) for q in o['pts0'])  # yürüme çizgisi beklenen kapı noktasından geçmeli
    mb, mk = _maske(); mm = mb | mk if False else (mk if kizilay else mb)
    ys, xs = np.nonzero(mm); U = (xs + .5) / 150; V = (ys + .5) / 150
    X = F[0] + ((kop[0] - U) if ay else (U - kop[0])) * G; Y = F[1] + (V - kop[1]) * G
    ib = min(range(len(yp)), key=lambda k: math.dist(yp[k], (o['bit']['x'], o['bit']['y'])))
    ik = min(range(len(yp)), key=lambda k: math.dist(yp[k], F))
    acik = 0.0
    for i in range(ik, ib):
        a = yp[i]
        if not np.any((X - a[0]) ** 2 + (Y - a[1]) ** 2 < 900): acik += math.dist(a, yp[i + 1])
    return {'ayak_yol': ayak_yol, 'merkez_yol': merkez_yol, 'ayak_bit': math.dist(F, (o['bit']['x'], o['bit']['y'])), 'merkez_bit': math.dist(D, (o['bit']['x'], o['bit']['y'])), 'kapi_sapma': kapi_sapma, 'acik_yol': acik}

def bulgular(sonuc):
    """sonuc: {'<id>_<gorunum>': OLC çıktısı + 'metrik'} -> kırmızı bulgu listesi"""
    out = []
    for k, o in sonuc.items():
        m = o['metrik']
        if not o['tablo']: out.append(f'{k}: tek tablo yok'); continue
        if not o['gorunum_dogru']: out.append(f'{k}: kale görünümü yanlış ({o["kaleKey"]})')
        if o.get('takim'): continue   # N340: avlu TAKIMI acik haritada kale kapisi/koprusu takimin kendi kilidindedir (n325_kilit.py / n325_takim_test.js); avlu haritalari gibi AYRI tutulur
        if o.get('avlu'): continue   # N287: avlu bagli haritada kapi = TABLO.avlu.kapi (boyali kapi), yuvalar.json kapisi degil; kilit araclar/avlu_kilit.py
        if m['ayak_yol'] > TAVAN: out.append(f'{k}: kapı-yol mesafesi {m["ayak_yol"]:.1f} > {TAVAN:g} (köprü ayağı yolun üstünde değil)')
        if m['kapi_sapma'] > TAVAN: out.append(f'{k}: kapı noktası yuvalar.json değerinden {m["kapi_sapma"]:.1f} birim sapmış')
        if m['acik_yol'] > ACIK_TAVAN: out.append(f'{k}: ayak ile yolun bitişi arasında kalenin örtmediği {m["acik_yol"]:.0f} birim yol var (kale yolun ucundan önce durmuş)')
        if o['seritVar']: out.append(f'{k}: yol dokusu yaması (kale_yolu_*) geri gelmiş')
        for u in o['ucNoktalar']:
            if math.dist(u, o['ucNoktalar'][0]) > 1: out.append(f'{k}: bir yolun ucu ana yolun ucundan ayrı {u}'); break
    return out

def olc_hepsi(pg, idler=None, gorunumler=GORUNUMLER):
    idler = idler or list(range(1, 33)) + [99, 199]; sonuc = {}
    for gor in gorunumler:
        hazirla(pg, gor)
        for sid in idler:
            savas_ac(pg, sid); o = pg.evaluate(OLC); o['gorunum_dogru'] = o['kaleKey'].startswith('kale_yan') or (o['kaleKey'] == 'kale_kizilay') == (gor == 'kizilay')
            if o['tablo']: o['metrik'] = metrikler(o, gor == 'kizilay')
            sonuc[f'{sid}_{gor}'] = o
    return sonuc

def main():
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=KOK))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    adres = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    kayit = json.load(open(os.path.join(KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    sonuc = {}
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        ctx = br.new_context(viewport={'width': BOY[0], 'height': BOY[1]}, device_scale_factor=3, service_workers='block'); pg = ctx.new_page(); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
        pg.goto(adres)
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        pg.evaluate("()=>{zt.kale_kizilay='assets/kozmetik/kale_kizilay.webp'; window.__kozEski=kozPlan;}")
        for gor in GORUNUMLER:
            if gor == 'kizilay': pg.evaluate("()=>{window.kozPlan=()=>({g:null,kale:'kale_kizilay',kule:[],hale:null,isabet:null});}")
            else: pg.evaluate("()=>{window.kozPlan=window.__kozEski;}")
            for sid in IDLER:
                pg.evaluate("(sid)=>{const s=P(); s.snapshot=null; s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}", sid)
                pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99&&b.castle)})()", timeout=90000); pg.wait_for_timeout(2500)
                o = pg.evaluate(OLC)
                o['hata'] = list(hata); hata.clear()
                o['gorunum_dogru'] = o['kaleKey'].startswith('kale_yan') or (o['kaleKey'] == 'kale_kizilay') == (gor == 'kizilay')
                sonuc[f'{sid}_{gor}'] = o
                if KIRPIK:
                    pg.evaluate("()=>{const g=window.__game, h=g.scene.getScene('Hud'); h&&h.cameras.main.setVisible(false); }")
                    for zn in ('max', 'varsayilan'):
                        z = 'b.maxZoom' if zn == 'max' else 'b.acilisZoom'
                        pg.evaluate("(z)=>{const b=window.__game.scene.getScene('Battle'), cam=b.cameras.main; const D=b.paths[0].pts[b.paths[0].pts.length-2]; b.setZoom(eval(z)); cam.centerOn(D.x, D.y);}", z)
                        for mod in (('son', 'ham') if '--ham' in ARG else ('son',)):
                            # ham: şerit yaması ve kale düzlüğü gizli (haritanın kendi boyalı yolu + kale)
                            pg.evaluate("(m)=>{const b=window.__game.scene.getScene('Battle'); b.children.list.forEach(o=>{ if((o.texture&&/^kale_yolu_/.test(o.texture.key))||o===b.kaleZemin) o.setVisible(m!=='ham'); });}", mod)
                            pg.wait_for_timeout(800)
                            r = pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'), cam=b.cameras.main, wv=cam.worldView, P0=b.paths[0], D=P0.pts[P0.pts.length-2], TB=b.stage.tablo, bit=TB.paths[0][TB.paths[0].length-2]; const e=(q)=>[(q.x-wv.x)*cam.zoom,(q.y-wv.y)*cam.zoom]; return {D:e(D), F:e(b.castle), bit:e(bit), z:cam.zoom}}")
                            png = os.path.join(CIK, '_n179.png'); pg.locator('canvas').first.screenshot(path=png)
                            im = Image.open(png).convert('RGB')
                            cx, cy = r['D']; w, h = 190 * 3, 125 * 3
                            box = (int(max(0, cx - w)), int(max(0, cy - h)), int(min(im.width, cx + w)), int(min(im.height, cy + h)))
                            def yaz(img, ad):
                                for ol in (1.0, 0.85, 0.7, 0.55):
                                    k2 = img if ol == 1.0 else img.resize((int(img.width * ol), int(img.height * ol)))
                                    yol = os.path.join(CIK, ad); k2.save(yol, 'JPEG', quality=80)
                                    if os.path.getsize(yol) <= 500_000: break
                            kr = im.crop(box)
                            yaz(kr, f'n179_{sid}_{gor}_{zn}_{mod}.jpg')
                            if mod == 'ham' and ISARET:
                                d = ImageDraw.Draw(kr)
                                for ad, ren in (('bit', (0, 200, 255)), ('F', (0, 255, 0)), ('D', (255, 0, 0))):
                                    x, y = r[ad][0] - box[0], r[ad][1] - box[1]
                                    d.ellipse((x - 9, y - 9, x + 9, y + 9), outline=ren, width=3)
                                yaz(kr, f'n179_{sid}_{gor}_{zn}_isaret.jpg')
                            os.remove(png)
                            o[f'ekran_{zn}_{mod}'] = {'D': r['D'], 'F': r['F'], 'bit': r['bit'], 'zoom': r['z'], 'kutu': box}
                    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.children.list.forEach(o=>{ if((o.texture&&/^kale_yolu_/.test(o.texture.key))||o===b.kaleZemin) o.setVisible(true); });}")
                print(sid, gor, o['kaleKey'], 'D', round(o['D']['x']), round(o['D']['y']), 'bit', o['bit'] and (round(o['bit']['x']), round(o['bit']['y'])), 'serit', o['seritVar'], 'hata', o['hata'][:1], flush=True)
        br.close()
    srv.shutdown()
    json.dump(sonuc, open(JSON_YOL, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    main()
