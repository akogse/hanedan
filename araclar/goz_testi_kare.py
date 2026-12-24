# N225: oyun ici GOZ TESTI karesi (1:1 dokuya yakin, cihaz pikseli 2). Kullanim:
#   python -X utf8 -E araclar/goz_testi_kare.py <bolumId> <dunyaX> <dunyaY> <cikis.jpg> [--dusman=gargoyle] [--yol-yakin] [--boyut=1024x768] [--zoom=birebir|N]
# Bolum acilir, kamera (dunyaX, dunyaY) merkezine alinir; --dusman verilirse o dusman, merkeze EN YAKIN yol noktasinda (yol ustunde) dogurulur ve donmus bekletilir.
import functools, json, os, sys, threading
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K, zoom_olcum as Z
a = sys.argv[1:]; SID = int(a[0]); WX = float(a[1]); WY = float(a[2]); OUT = a[3]
bay = lambda k, v=None: next((x.split('=', 1)[1] for x in a if x.startswith(k + '=')), v)
DUSMAN = bay('--dusman'); BOYUT = [int(v) for v in bay('--boyut', '1024x768').split('x')]; ZOOM = bay('--zoom', 'birebir')
def main():
    from playwright.sync_api import sync_playwright
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    kayit = json.load(open(os.path.join(K.KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
        ctx = br.new_context(viewport={'width': BOYUT[0], 'height': BOYUT[1]}, device_scale_factor=2, service_workers='block'); pg = ctx.new_page(); pe = []
        pg.on('pageerror', lambda e: pe.append(str(e)[:200]))
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
        pg.goto((os.environ.get('OLC_URL') or f'http://127.0.0.1:{srv.server_address[1]}') + '/index.html')
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        pg.evaluate(Z.BASLAT, SID); pg.wait_for_function(Z.BEKLE, timeout=60000); pg.wait_for_timeout(2000)
        info = pg.evaluate("""([wx,wy,dus,zoom])=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main; let r={};
          if(dus){ // yol noktalarindan merkeze en yakini; oraya dogur
            let best=null; b.paths.forEach((P,pi)=>{let d=0; P.pts.forEach((q,i)=>{ if(i>0){d+=Math.hypot(q.x-P.pts[i-1].x,q.y-P.pts[i-1].y)} const m=Math.hypot(q.x-wx,q.y-wy); if(!best||m<best.m) best={m,d,pi}})});
            b.spawnEnemy(dus,best.pi,null,0,best.d,null); r.dogur=best;
            const e=b.enemies[b.enemies.length-1]; if(e){ r.e=[Math.round(e.x),Math.round(e.y)]; }
            b.physics?.world?.pause?.(); }
          const z = zoom==='birebir' ? b.birebirZoom : parseFloat(zoom); b.setZoom(Math.min(b.maxZoom, Math.max(b.minZoom, z))); c.centerOn(wx,wy); r.zoom=c.zoom; r.birebir=b.birebirZoom; return r}""", [WX, WY, DUSMAN, ZOOM])
        pg.wait_for_timeout(900)
        png = OUT + '.png'; pg.locator('canvas').first.screenshot(path=png); Image.open(png).convert('RGB').save(OUT, quality=90); os.remove(png)
        print(json.dumps(info), 'pageerror', pe, 'hataKutu', pg.evaluate("()=>document.getElementById('hataKutu')?.textContent||''"))
        ctx.close(); br.close()
    srv.shutdown()
main()
