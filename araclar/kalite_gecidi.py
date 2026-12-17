# N98 kalite geçidi: her ekran+durumu açar, yazı/düğme yerleşimini ölçer, ihlalleri listeler ve işaretli görüntü bırakır.
# Kullanım: python araclar/kalite_gecidi.py [tr,en] [932x430,844x390] [durum,durum]   (Chrome + playwright gerekir)
import json, os, sys, re, threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CIKTI = os.path.join(KOK, 'notlar', 'inceleme', 'gecit')
DILLER = (sys.argv[1] if len(sys.argv) > 1 else 'tr,en').split(',')
BOYLAR = (sys.argv[2] if len(sys.argv) > 2 else '932x430,844x390').split(',')
SEC = sys.argv[3].split(',') if len(sys.argv) > 3 else None

class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class Sunucu(socketserver.ThreadingMixIn, socketserver.TCPServer):
    daemon_threads = True

M = "window.__game.scene.getScene('Map')"
B = "window.__game.scene.getScene('Battle')"
H = "window.__game.scene.getScene('Hud')"

# (ad, sahne grubu, js, bekleme ms)
HARITA = [
    ('harita', ''), ('takvim', 'window.takvimHazir=()=>!0; s.takvimAc()'), ('kahraman', 's.heroPanel()'),
    ('canta', 's.cantaPanel()'), ('emanet', 's.sanSalonu("emanet")'), ('run', 's.sanSalonu("run")'),
    ('ustalik', 's.sanSalonu("usta")'), ('basarim', 's.sanSalonu("basarim")'), ('magaza_hazine', 's.magaza("hazine")'),
    ('magaza_ayricalik', 's.magaza("ayricalik")'), ('etkinlik', 's.etkinlikler()'), ('etkinlik_talim', 's.etkinlikler("talim")'),
    ('ayarlar', 's.settings()'), ('tac_agaci', 's.tacAgaci()'), ('brifing_1', 's.stagePanel(ce.find(e=>e.id===1))'),
    ('brifing_5', 's.stagePanel(ce.find(e=>e.id===5))'), ('brifing_16', 's.stagePanel(ce.find(e=>e.id===16))'),
    ('brifing_32', 's.stagePanel(ce.find(e=>e.id===32))'), ('vakayiname', 's.vakayiname()'),
]
SONUC = "h.tut=null; b.ended=true; h.endSequence(%s)"
SAVAS = [
    ('savas', 5, '', 1500), ('duraklat', 5, 'h.openPause()', 1500),
    ('yeni_dusman', 5, 'h.newEnemyCard("armoredBandit")', 1200),
    ('zafer', 5, SONUC % "{victory:true,stars:3,hpPct:100,stageId:5,rapor:{puan:999999,yeni:true,zMax:999}}", 9000),
    ('yenilgi', 5, SONUC % "{victory:false,stars:0,hpPct:0,stageId:12,rapor:{puan:0,kalan:12,sonDalga:true,tehdit:'armoredBandit'}}", 8000),
    ('sonsuz', 99, '', 1500),
]

OLC = r"""() => {
  const g = window.__game, W = g.scale.width, HH = g.scale.height, hepsi = [];
  const sahneler = g.scene.getScenes(true).filter(s => !['Arka','Boot'].includes(s.scene.key));
  for (const sc of sahneler) {
    const cam = sc.cameras.main, wv = cam.worldView;
    const gez = (o, alfa, derinlik) => {
      if (!o.visible || alfa * (o.alpha ?? 1) < 0.08) return;
      const a = alfa * (o.alpha ?? 1);
      if (o.type === 'Container') { o.list.forEach(c => gez(c, a, derinlik)); return; }
      if (!o.getBounds) return;
      let b; try { b = o.getBounds(); } catch (e) { return; }
      const sbt = o.scrollFactorX === 0, z = cam.zoom;
      const x = sbt ? b.x : (b.x - wv.x) * z, y = sbt ? b.y : (b.y - wv.y) * z, bw = b.width * (sbt ? 1 : z), bh = b.height * (sbt ? 1 : z);
      const m = o.getWorldTransformMatrix ? o.getWorldTransformMatrix() : null;
      const oy = m ? Math.hypot(m.c, m.d) * (sbt ? 1 : z) : 1;
      hepsi.push({ sahne: sc.scene.key, tur: o.type, x, y, w: bw, h: bh, key: o.texture?.key ?? '', metin: o.type === 'Text' ? o.text : '',
        punto: o.type === 'Text' ? parseFloat(o.style.fontSize) * oy : 0, sx: m ? Math.hypot(m.a, m.b) * (sbt ? 1 : z) : 1, yer: o.__yer || '' });
    };
    [...sc.children.list].map((o, i) => [o, i]).sort((p, q) => (p[0].depth - q[0].depth) || (p[1] - q[1])).forEach(([o]) => gez(o, 1, o.depth));
  }
  // üstte tam ekran perde varsa altındakiler denetlenmez
  let bas = 0;
  hepsi.forEach((o, i) => { if (!o.metin && o.tur !== 'Zone' && o.x <= W * 0.02 && o.y <= HH * 0.02 && o.x + o.w >= W * 0.98 && o.y + o.h >= HH * 0.98) bas = i + 1; });
  return { W, H: HH, ust: hepsi.slice(bas), okuma: typeof OKUMA_PX !== 'undefined' ? OKUMA_PX : 39 };
}"""

YAMA = """() => {
  const F = Phaser.GameObjects.GameObjectFactory.prototype;
  for (const ad of ['graphics','rectangle','circle','ellipse','triangle','line','star','polygon']) {
    const eski = F[ad];
    F[ad] = function (...a) { const o = eski.apply(this, a); const s = (new Error().stack || '').split('\\n')[2] || ''; o.__yer = ad + ':' + (s.match(/:(\\d+):\\d+\\)?$/) || [,''])[1]; return o; };
  }
}"""

EMOJI = re.compile(u'[\u2139\u2194-\u21ff\u2300-\u23ff\u2460-\u24ff\u25a0-\u27bf\u2b00-\u2bff\U0001F000-\U0001FAFF]')

def ic_alan(o):
    k, x, y, w, h, sx = o['key'], o['x'], o['y'], o['w'], o['h'], o['sx']
    if k.startswith('dg_k_'):
        return (x + 24 * sx, y + h * 0.10, x + w - 24 * sx, y + h * 0.90)
    if k.startswith('dg_'):
        kap = {'dg_tehlike': 170}.get(k, 182)
        return (x + kap * sx, y + h * 0.10, x + w - kap * sx, y + h * 0.90)
    if k.startswith('panel_') or k == 'bilgi_balonu':
        return (x + 22, y + 18, x + w - 22, y + h - 18)
    if k in ('menu_ad_plakasi', 'agac_ad_plakasi', 'z_fiyat_plakasi', 'yuk_ipucu_panel'):
        return (x + w * 0.06, y + h * 0.08, x + w * 0.94, y + h * 0.92)
    return None

def denetle(d):
    W, HH, u = d['W'], d['H'], d['ust']
    ihl = []
    def ekle(tur, o, ek=''):
        ihl.append({'tur': tur, 'metin': o.get('metin', '')[:60], 'kutu': [round(o['x']), round(o['y']), round(o['w']), round(o['h'])], 'ek': ek})
    yazilar = [(i, o) for i, o in enumerate(u) if o['metin'].strip()]
    for i, t in yazilar:
        x0, y0, x1, y1 = t['x'], t['y'], t['x'] + t['w'], t['y'] + t['h']
        if x1 < 0 or y1 < 0 or x0 > W or y0 > HH: continue
        if re.fullmatch(r'\d{1,2}', t['metin'].strip()): continue
        if EMOJI.search(t['metin']): ekle('simge', t, EMOJI.search(t['metin']).group())
        if x0 < 16 or x1 > W - 16 or y0 < 4 or y1 > HH - 4: ekle('kenar', t)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        for o in reversed(u[:i]):
            ic = ic_alan(o) if o['key'] else None
            if o['key'].startswith('panel_') and cy < o['y'] + 80: continue  # başlık şeridi panelin tepesine oturur
            if ic and o['x'] <= cx <= o['x'] + o['w'] and o['y'] <= cy <= o['y'] + o['h']:
                tasma = max(ic[0] - x0, x1 - ic[2], ic[1] - y0 - 4, y1 - ic[3] - 4)
                if tasma > 4: ekle('tasma', t, f"{o['key']} {round(tasma)}px")
                break
    for n, (i, a) in enumerate(yazilar):
        for j, b in yazilar[n + 1:]:
            ox = min(a['x'] + a['w'], b['x'] + b['w']) - max(a['x'], b['x'])
            oy = min(a['y'] + a['h'], b['y'] + b['h']) - max(a['y'], b['y'])
            if ox > 3 and oy > max(8, 0.22 * min(a['h'], b['h'])) and ox * oy > 0.10 * min(a['w'] * a['h'], b['w'] * b['h']):
                if a['metin'] == b['metin'] and abs(a['x'] - b['x']) < 12: continue
                ekle('binisme', a, b['metin'][:40])
    for o in u:
        if o['key'] == '__MISSING': ekle('eksik_doku', o)
    kucuk = sorted({(round(t['punto']), t['metin'][:40]) for _, t in yazilar if t['punto'] < d['okuma'] * 0.99})
    cizim = sorted({o['yer'] for o in u if o['tur'] in ('Graphics', 'Rectangle', 'Arc', 'Ellipse', 'Triangle', 'Line', 'Star', 'Polygon') and o['yer']})
    return ihl, kucuk, cizim

def isaretle(png, d, ihl, yol, k):
    im = Image.open(png).convert('RGB'); c = ImageDraw.Draw(im)
    renk = {'tasma': (255, 60, 60), 'binisme': (255, 0, 255), 'kenar': (255, 160, 0), 'simge': (0, 255, 255), 'eksik_doku': (0, 255, 0)}
    for v in ihl:
        x, y, w, h = v['kutu']; c.rectangle([x * k, y * k, (x + w) * k, (y + h) * k], outline=renk[v['tur']], width=4)
    im.resize((im.width // 2, im.height // 2), 1).save(yol, quality=85)

def main():
    srv = Sunucu(('127.0.0.1', 0), functools.partial(Sessiz, directory=KOK))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    adres = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    kayit = json.load(open(os.path.join(KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    toplam = {}
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        for dil in DILLER:
            for boy in BOYLAR:
                cw, ch = map(int, boy.split('x')); klasor = os.path.join(CIKTI, f'{dil}_{boy}'); os.makedirs(klasor, exist_ok=True)
                sv = dict(kayit, lang=dil)
                ctx = br.new_context(viewport={'width': cw, 'height': ch}, device_scale_factor=3, service_workers='block'); pg = ctx.new_page(); hata = []
                pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
                pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(sv)))
                pg.goto(adres)
                pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
                pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
                pg.evaluate(YAMA)
                sonuc = {}
                def cek(ad, bek):
                    pg.wait_for_timeout(bek); png = os.path.join(klasor, '_tmp.png'); pg.screenshot(path=png)
                    d = pg.evaluate(OLC); ihl, kucuk, cizim = denetle(d)
                    panel = pg.evaluate("()=>(document.body.innerText.match(/HATA #\\d+[^\\n]*/g)||[]).slice(0,2)")
                    for h in hata[:2] + panel: ihl.append({'tur': 'eksik_doku', 'metin': h, 'kutu': [0, 0, 10, 10], 'ek': 'hata'})
                    hata.clear(); k = cw * 3 / d['W']
                    isaretle(png, d, ihl, os.path.join(klasor, ad + '.jpg'), k); os.remove(png)
                    sonuc[ad] = {'ihlal': ihl, 'kucuk': kucuk, 'cizim': cizim}
                    say = {}
                    for v in ihl: say[v['tur']] = say.get(v['tur'], 0) + 1
                    print(dil, boy, ad, say, 'kucuk', len(kucuk), 'cizim', len(cizim), flush=True)
                def ac_harita():
                    pg.evaluate("()=>{const g=window.__game; window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; P().rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; j(); g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Map');}")
                    pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000); pg.wait_for_timeout(5000)
                if not SEC or any(a in SEC for a, _ in HARITA):
                    ac_harita()
                    for ad, js in HARITA:
                        if SEC and ad not in SEC: continue
                        try: pg.evaluate(f"()=>{{const s={M}; s.closeModal(); {js}}}")
                        except Exception as e: print(dil, boy, ad, 'ACILMADI', str(e)[:120], flush=True); sonuc[ad] = {'acilmadi': str(e)[:200]}; continue
                        cek(ad, 2500)
                for ad, sid, js, bek in SAVAS:
                    if SEC and ad not in SEC: continue
                    try:
                        pg.evaluate("(sid)=>{const s=P(); s.snapshot=null; s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}", sid)
                        pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()", timeout=90000); pg.wait_for_timeout(3500)
                        if js: pg.evaluate(f"()=>{{const h={H}, b={B}; {js}}}")
                        cek(ad, bek)
                    except Exception as e: print(dil, boy, ad, 'ACILMADI', str(e)[:120], flush=True); sonuc[ad] = {'acilmadi': str(e)[:200]}
                json.dump(sonuc, open(os.path.join(klasor, 'ihlaller.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
                toplam[f'{dil}_{boy}'] = sum(len(v.get('ihlal', [])) for v in sonuc.values())
                ctx.close()
        br.close()
    srv.shutdown()
    print('TOPLAM', toplam)

if __name__ == '__main__': main()
