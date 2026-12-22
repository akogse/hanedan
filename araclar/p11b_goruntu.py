# N182 / paket 11b: oyun içi göz testi görüntüleri (düğüm sancakları, menzil halkası, kapat-X + anahtar, karşı saldırı kartı, plakalar...).
# Kullanım: python -E -P araclar/p11b_goruntu.py <index dosyası> <etiket> <ekran,ekran>   (ekranlar: harita, ayarlar, brifing, secim, menzil, kizilay, hud)
# Çıktı: notlar/inceleme/kullanici_gorsel/p11b_<ekran>_<etiket>.jpg (≤500 KB, 932x430@3) ve _kirpikN (1:1 kırpık) dosyaları.
# TEK tarayıcı, başsız. Düşük öncelik için: python -E <sarmalayıcı> araclar/p11b_goruntu.py ... (mesai modunda BelowNormal).
import json, os, sys, functools, threading
from playwright.sync_api import sync_playwright
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv, _argv = ['x'], sys.argv
import kalite_gecidi as K
sys.argv = _argv
KOK = K.KOK
HTML, ETIKET = sys.argv[1], sys.argv[2]
SEC = sys.argv[3].split(',') if len(sys.argv) > 3 else ['harita']
CIK = os.path.join(KOK, 'notlar', 'inceleme', 'kullanici_gorsel')
BOY = tuple(int(v) for v in os.environ.get('EKRAN', '932x430').split('x'))
KOZ_JS = open(os.path.join(KOK, 'kaynak', 'kozmetik.js'), encoding='utf-8').read().replace('var Kozmetik =', 'window.Kozmetik =', 1)
KUCUK_PARCA = os.environ.get('KIRPIK')  # "x0,y0,x1,y1;..." oyun birimi (932x430)

def yaz(im, yol):
    for olcek in (1.0, 0.85, 0.7, 0.55):
        im3 = im if olcek == 1.0 else im.resize((int(im.width * olcek), int(im.height * olcek)))
        for q in (88, 80, 70):
            im3.save(yol, 'JPEG', quality=q)
            if os.path.getsize(yol) <= 500_000: return

def kaydet(png, ad, kirpik):
    im = Image.open(png).convert('RGB'); k = im.width / BOY[0]
    yaz(im, os.path.join(CIK, f'p11b_{ad}_{ETIKET}{"" if BOY[0] == 932 else "_" + str(BOY[0])}.jpg'))
    for i, (x0, y0, x1, y1) in enumerate(kirpik):
        yaz(im.crop((int(x0 * k), int(y0 * k), int(x1 * k), int(y1 * k))), os.path.join(CIK, f'p11b_{ad}_{ETIKET}{"" if BOY[0] == 932 else "_" + str(BOY[0])}_kirpik{i + 1}.jpg'))

def main():
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=KOK))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    adres = f'http://127.0.0.1:{srv.server_address[1]}/{HTML}'
    kayit = json.load(open(os.path.join(KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    os.makedirs(CIK, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        def yeni(koz=False):
            ctx = br.new_context(viewport={'width': BOY[0], 'height': BOY[1]}, device_scale_factor=3, service_workers='block'); pg = ctx.new_page(); hata = []
            pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
            pg.on('requestfailed', lambda r: hata.append('istek:' + r.url[:120]))
            pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
            if koz: pg.add_init_script(KOZ_JS + '\nKozmetik.ACIK = true;')
            pg.goto(adres)
            pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
            pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
            return ctx, pg, hata
        png = os.path.join(CIK, '_p11b.png')
        def cek(pg, hata, ad, bek, kirpik):
            pg.wait_for_timeout(bek); pg.locator('canvas').first.screenshot(path=png); kaydet(png, ad, kirpik); os.remove(png)
            panel = pg.evaluate("()=>(document.body.innerText.match(/HATA #\\d+[^\\n]*/g)||[]).slice(0,2)")
            print(ad, 'pageerror', hata[:3], 'HATA paneli', panel, flush=True); hata.clear()
        HAR = [a for a in SEC if a in ('harita', 'ayarlar', 'brifing', 'secim', 'hud', 'kahraman')]
        if HAR:
            ctx, pg, hata = yeni()
            pg.evaluate("()=>{const g=window.__game; window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; P().rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; j(); g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Map');}")
            pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000); pg.wait_for_timeout(5000)
            for ad in HAR:
                js = {'ayarlar': 's.settings()', 'brifing': 's.stagePanel(ce.find(e=>e.id===5))', 'kahraman': 's.heroPanel()', 'secim': 's.stagePanel(ce.find(e=>e.secimsiz && e.tur==="secim"))'}.get(ad, '')
                if ad == 'harita':
                    pass
                pg.evaluate(f"()=>{{const s={K.M}; if (typeof USTKAT !== 'undefined') USTKAT.splice(0).forEach(u => u.acik() && u.kapat()); s.closeModal(); {js}}}")
                if js:
                    try: pg.wait_for_function(f"(()=>{{const s={K.M}; return s.modal?.length>0 && !s._aciliyor}})()", timeout=8000)
                    except Exception: pass
                kirp = [(0, 0, 932, 430)] if ad != 'ayarlar' else [(150, 60, 600, 330)]
                if ad == 'kahraman': kirp = [(120, 20, 500, 400)]
                cek(pg, hata, ad, 3000, kirp)
            ctx.close()
        if 'harita' in SEC:
            ctx, pg, hata = yeni()
            KIL = os.environ.get('KILIT')
            if KIL: pg.evaluate("(n)=>{const b=P().bestStars; for(const k of Object.keys(b)) if(+k>n) delete b[k]; j();}", int(KIL))
            def sahneye(x):
                pg.evaluate("()=>{const g=window.__game; P().rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; j(); g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Map');}")
                pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000); pg.wait_for_timeout(4000)
            sahneye(0)
            # açılış ödülü penceresini kapat; haritayı sıradaki düğüme kaydır
            pg.evaluate("()=>{const s=window.__game.scene.getScene('Map'); s.closeModal(); const n=s.nodes.get(s.siradaki); if(n){const cam=s.cameras.main,m=n.getWorldTransformMatrix(),W=window.__game.scale.width,Hh=window.__game.scale.height; s.world.x+= (W*0.5-(m.tx-cam.worldView.x)*cam.zoom)/cam.zoom; s.world.y+=(Hh*0.5-(m.ty-cam.worldView.y)*cam.zoom)/cam.zoom;}}")
            pg.wait_for_timeout(1500)
            # düğümlerin ekran konumları (oyun birimi 932x430 ölçeğinde): her ekranda görünen ilk 5 düğüm
            konum = pg.evaluate("""()=>{const s=window.__game.scene.getScene('Map'),cam=s.cameras.main,W=window.__game.scale.width,out=[];
              s.nodes.forEach((n,id)=>{const m=n.getWorldTransformMatrix(); out.push({id,x:(m.tx-cam.worldView.x)*cam.zoom,y:(m.ty-cam.worldView.y)*cam.zoom,sc:m.scaleX*cam.zoom})});
              return {W,H:window.__game.scale.height,out,siradaki:s.siradaki}}""")
            print('dugumler', json.dumps(konum)[:400], flush=True)
            json.dump(konum, open(os.path.join(CIK, '_p11b_konum.json'), 'w'))
            # oyun birimi -> 932x430 görüntü: canvas CSS = 932x430
            k = BOY[0] / konum['W']
            kirp = []
            for d in sorted(konum['out'], key=lambda d: abs(d['x'] * k - 466) + abs(d['y'] * k - 215)):
                x, y = d['x'] * k, d['y'] * k
                if 60 < x < 872 and 70 < y < 330 and len(kirp) < 3: kirp.append((max(0, x - 100), max(0, y - 120), min(932, x + 100), min(430, y + 90)))
            cek(pg, hata, 'harita', 500, kirp)
            ctx.close()
        if 'menzil' in SEC:
            ctx, pg, hata = yeni()
            pg.evaluate("(sid)=>{window.basarimKontrol=()=>{}; const s=P(); s.snapshot=null; s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); s.rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}", 16)
            pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()", timeout=90000); pg.wait_for_timeout(3500)
            pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.gold=9999; b.build(0,'archer'); setTimeout(()=>b.openTowerMenu(0),1500)}")
            pg.wait_for_timeout(5000)
            xy = pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'),t=b.towers[0],cam=b.cameras.main;return {x:(t.x-cam.worldView.x)*cam.zoom,y:(t.y-cam.worldView.y)*cam.zoom,W:window.__game.scale.width}}")
            k = BOY[0] / xy['W']; x, y = xy['x'] * k, xy['y'] * k
            cek(pg, hata, 'menzil', 300, [(max(0, x - 260), max(0, y - 190), min(932, x + 260), min(430, y + 150)), (500, 0, 700, 80)])
            ctx.close()
        if 'kizilay' in SEC:
            ctx, pg, hata = yeni(True)
            pg.evaluate("()=>{Kozmetik.satinAlindi(P(),'efsane_kizil_ay'); Kozmetik.setKusan(P(),'kizil_ay'); j()}")
            pg.evaluate("(sid)=>{window.basarimKontrol=()=>{}; const s=P(); s.snapshot=null; s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); s.rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}", 5)
            pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()", timeout=90000); pg.wait_for_timeout(3000)
            pg.evaluate("""([T,S])=>{const b=window.__game.scene.getScene('Battle'); b.gold=999999; const k=b.castle; const sp=b.stage.buildSpots.map((s,i)=>({i,d:Math.hypot(s.x-k.x,s.y-k.y)})).sort((a,c)=>a.d-c.d).slice(0,6);
              sp.forEach((o,n)=>{ const t=b.placeTower(o.i,T[n],1); for(let l=1;l<S[n];l++){ t.level=l+1; } t.applyArt(); })}""", [['barracks', 'frost', 'storm', 'barracks', 'frost', 'storm'], [1, 2, 3, 3, 1, 2]])
            pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !b.load.isLoading()})()", timeout=60000); pg.wait_for_timeout(2500)
            pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.towers.filter(Boolean).forEach(t=>t.applyArt())}"); pg.wait_for_timeout(2500)
            cek(pg, hata, 'kizilay', 300, [(250, 100, 700, 380)])
            ctx.close()
        br.close()
    srv.shutdown()
main()
