# N153: önce/sonra oyun içi görüntü (savaş, harita, zafer). Kullanım: python araclar/n153_goruntu.py <index dosyası> <once|sonra> [grup,grup]
# Çıktı: notlar/inceleme/kullanici_gorsel/n153_<grup>_<etiket>.jpg (≤500 KB) + 1:1 yazı kırpıkları (_kirpik)
import json, os, sys, functools, http.server, socketserver, threading
from playwright.sync_api import sync_playwright
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K
KOK = K.KOK
HTML, ETIKET = sys.argv[1], sys.argv[2]
SEC = sys.argv[3].split(',') if len(sys.argv) > 3 else None
CIK = os.path.join(KOK, 'notlar', 'inceleme', 'kullanici_gorsel')
BOY = (932, 430)

def kaydet(png, ad, kirpik=None):
    im = Image.open(png).convert('RGB')
    def yaz(im2, yol):
        for olcek in (1.0, 0.85, 0.7, 0.55):
            im3 = im2 if olcek == 1.0 else im2.resize((int(im2.width * olcek), int(im2.height * olcek)))
            for q in (82, 72, 62):
                im3.save(yol, 'JPEG', quality=q)
                if os.path.getsize(yol) <= 500_000: return
    yaz(im, os.path.join(CIK, f'n153_{ad}_{ETIKET}.jpg'))
    for i, (x0, y0, x1, y1) in enumerate(kirpik or []):
        k = im.width / BOY[0]
        yaz(im.crop((int(x0 * k), int(y0 * k), int(x1 * k), int(y1 * k))), os.path.join(CIK, f'n153_{ad}_{ETIKET}_kirpik{i + 1}.jpg'))

def main():
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=KOK))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    adres = f'http://127.0.0.1:{srv.server_address[1]}/{HTML}'
    kayit = json.load(open(os.path.join(KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        ctx = br.new_context(viewport={'width': BOY[0], 'height': BOY[1]}, device_scale_factor=3, service_workers='block'); pg = ctx.new_page(); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
        pg.goto(adres)
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        pg.evaluate(K.YAMA)
        png = os.path.join(CIK, '_n153.png')
        def cek(ad, kirpik=None, bek=1500):
            pg.wait_for_timeout(bek); pg.locator('canvas').first.screenshot(path=png); kaydet(png, ad, kirpik); os.remove(png)
            print(ad, 'hata', hata[:2]); hata.clear()
        def savas(sid, js=''):
            pg.evaluate("(sid)=>{const s=P(); s.snapshot=null; s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}", sid)
            pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()", timeout=90000); pg.wait_for_timeout(3500)
            if js: pg.evaluate(f"()=>{{const h={K.H}, b={K.B}; {js}}}")
        if not SEC or 'savas' in SEC:
            savas(5, 'b.gold=260')
            cek('savas_baslangic')
            pg.evaluate(f"()=>{{const b={K.B}; b.startNextWave()}}"); pg.wait_for_timeout(9000)
            cek('savas_dalga', [(0, 0, 330, 80), (632, 0, 932, 110), (560, 330, 932, 430)])
            pg.evaluate(f"()=>{{const b={K.B}; b.gold=5}}")
            cek('savas_altin_az', None, 800)
        if not SEC or 'harita' in SEC:
            pg.evaluate("()=>{const g=window.__game; window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; P().rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; for(let i=1;i<=40;i++){ if(i<18) P().bestStars[i]=3; else delete P().bestStars[i]; } P().mapSeen=18; j(); g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Map');}")
            pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000); pg.wait_for_timeout(5000)
            cek('harita', [(0, 0, 400, 430)])
            pg.evaluate(f"()=>{{const s={K.M}; s.setScroll(s.maxScroll())}}")
            cek('harita_uc', [(600, 0, 932, 330)], 2500)
        if not SEC or 'zafer' in SEC:
            savas(5)
            pg.evaluate(f"()=>{{const h={K.H}, b={K.B}; " + K.SONUC % "{victory:true,stars:3,hpPct:100,stageId:5,rapor:{puan:999999,yeni:true,zMax:999}}" + "}")
            cek('zafer', [(250, 130, 690, 330), (650, 40, 932, 330)], 9000)
        br.close()
    srv.shutdown()
main()
