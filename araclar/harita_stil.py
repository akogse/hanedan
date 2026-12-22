# N186: 4. görsel (plaka/yol stil referansı) = s8 tam haritanın (bölüm 14, harita_stage8_tam) oyun içi 1:1 kesiti: boyalı yol + taş halkalı plaka.
# Tek başsız tarayıcı, BelowNormal. Çıktı: notlar/inceleme/paket11/11c1/s8t_stil_plaka_yol.jpg (1536x1024 kırpık; kaynak: en yakın yakınlaştırma, HUD gizli)
# Koordinat: kesit merkezi = yola en yakın yuva ile yolun en yakın noktasının orta noktası; json'a yazılır.
import functools, json, os, sys, threading
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K, zoom_olcum as Z
from PIL import Image
try:
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
except Exception: pass
KLASOR = os.path.join(K.KOK, 'notlar', 'inceleme', 'paket11', '11c1')
SEC = """()=>{const b=window.__game.scene.getScene('Battle'); let en=null;
 b.stage.buildSpots.forEach((s,i)=>{ if(b.stage.mineSpots.includes(i)) return; let m=1e9,q=null; for(const P of b.paths){const r=P.nearest(s.x,s.y); if(r.dist<m){m=r.dist;q=r}}
   if(m>150&&m<230&&s.x>500&&s.x<1500&&s.y>150&&s.y<1100&&(!en||m<en.m)) en={i,m,x:s.x,y:s.y,px:q.x??q.point?.x,py:q.y??q.point?.y}});
 return en}"""
def main():
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    kayit = json.load(open(os.path.join(K.KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=3, service_workers='block'); pg = ctx.new_page()
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        pg.evaluate(Z.BASLAT, 14); pg.wait_for_function(Z.BEKLE, timeout=60000); pg.wait_for_timeout(2500)
        en = pg.evaluate(SEC); print(en)
        cx, cy = (en['x'] + en['px']) / 2, (en['y'] + en['py']) / 2
        pg.evaluate("([x,y])=>{const g=window.__game, h=g.scene.getScene('Hud'); h&&h.cameras.main.setVisible(false); const b=g.scene.getScene('Battle'); b.setZoom(b.maxZoom); b.cameras.main.centerOn(x,y)}", [cx, cy]); pg.wait_for_timeout(900)
        png = os.path.join(KLASOR, '_s8.png'); pg.locator('canvas').first.screenshot(path=png)
        im = Image.open(png).convert('RGB'); w, h = im.size; print(im.size)
        kw, kh = min(1536, w), min(1024, h)
        im.crop(((w - kw) // 2, (h - kh) // 2, (w + kw) // 2, (h + kh) // 2)).save(os.path.join(KLASOR, 's8t_stil_plaka_yol.jpg'), quality=90)
        os.remove(png); br.close()
    json.dump(dict(harita='harita_stage8_tam (bölüm 14)', yuva_dunya=[en['x'], en['y'], en['i']], yola_en_yakin_nokta=[en['px'], en['py']], kesit_merkezi_dunya=[cx, cy], yol_yuva_uzaklik=en['m'], kesit_px=[kw, kh], not_='en yakın yakınlaştırma (maxZoom), HUD gizli'),
              open(os.path.join(KLASOR, 's8t_stil_plaka_yol.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); srv.shutdown()
if __name__ == '__main__': main()
