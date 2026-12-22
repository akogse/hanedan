# N186: oyun içi karede (1280 ölçeğinde x,y) o noktada ne var? 1:1 kırpık + o noktayı kaplayan nesne tablosu (Phaser sahne nesneleri). Tek tarayıcı, BelowNormal.
# Kullanım: python -E araclar/harita_nokta.py BOLUM X Y [--sinif 844x390,4x3_1024x768] [--cikti klasor]   (X,Y: 1280 genişlikli karedeki koordinat)
import functools, json, os, sys, threading
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K, zoom_olcum as Z
from PIL import Image
try:
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
except Exception: pass
JS = """([fx,fy])=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,W=c.width,H=c.height,sx=fx/1280*W,sy=fy/1280*W; const out=[];
 const P=(o)=>[(o.x-c.worldView.x)*c.zoom,(o.y-c.worldView.y)*c.zoom];
 b.children.list.forEach(o=>{ if(!o.visible||o.alpha===0||!o.getBounds) return; let r; try{r=o.getBounds()}catch(e){return}
   const x0=(r.x-c.worldView.x)*c.zoom,y0=(r.y-c.worldView.y)*c.zoom,x1=x0+r.width*c.zoom,y1=y0+r.height*c.zoom;
   if(sx>=x0&&sx<=x1&&sy>=y0&&sy<=y1) out.push({tur:o.type,doku:o.texture&&o.texture.key,derinlik:o.depth,alfa:+(o.alpha||0).toFixed(2),kutu:[x0,y0,x1,y1].map(Math.round),genis:Math.round(r.width*c.zoom)}) });
 const k=b.castle; return {W,H,nokta:[Math.round(sx),Math.round(sy)],nesneler:out,kale:k&&{doku:k.texture.key,kutu:(()=>{const r=k.getBounds();return [(r.x-c.worldView.x)*c.zoom,(r.y-c.worldView.y)*c.zoom,(r.right-c.worldView.x)*c.zoom,(r.bottom-c.worldView.y)*c.zoom].map(Math.round)})()}}}"""
def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; sid, fx, fy = int(a[0]), float(a[1]), float(a[2])
    arg = lambda n, v: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else v
    siniflar = arg('--sinif', '844x390,4x3_1024x768').split(','); cik = arg('--cikti', os.path.join(K.KOK, 'notlar', 'inceleme', 'paket11', '11c1', 'nokta')); os.makedirs(cik, exist_ok=True)
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    kayit = json.load(open(os.path.join(K.KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8')); sonuc = {}
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
        for sn in siniflar:
            w, h, dpr = Z.SINIF[sn]; ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=dpr, service_workers='block'); pg = ctx.new_page()
            pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
            pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
            pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
            pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
            pg.evaluate(Z.BASLAT, sid); pg.wait_for_function(Z.BEKLE, timeout=60000); pg.wait_for_timeout(2500)
            r = pg.evaluate(JS, [fx, fy]); png = os.path.join(cik, '_n.png'); pg.locator('canvas').first.screenshot(path=png)
            im = Image.open(png).convert('RGB'); k = im.width / r['W']; cx, cy = r['nokta'][0] * k, r['nokta'][1] * k
            im.crop((int(max(0, cx - 200)), int(max(0, cy - 200)), int(min(im.width, cx + 200)), int(min(im.height, cy + 200)))).save(os.path.join(cik, f'{sid}_{sn}_{int(fx)}x{int(fy)}.jpg'), quality=92)
            r['kare_px'] = im.size; sonuc[sn] = r; os.remove(png); ctx.close()
        br.close()
    srv.shutdown(); json.dump(sonuc, open(os.path.join(cik, f'{sid}_nokta.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for sn, r in sonuc.items(): print(sn, r['nokta'], [(o['tur'], o['doku'], o['kutu']) for o in r['nesneler']], 'kale', r['kale'])
if __name__ == '__main__': main()
