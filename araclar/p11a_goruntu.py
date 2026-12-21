# N164 / paket 11a: önce/sonra oyun içi görüntü (zafer, yenilgi, duraklat, ayarlar, mağaza, kahraman, vakayiname).
# Kullanım: python -E -P araclar/p11a_goruntu.py <index dosyası> <once|sonra> [ekran,ekran]
# Çıktı: notlar/inceleme/kullanici_gorsel/p11a_<ekran>_<etiket>.jpg (≤500 KB, 932x430@3) ve _kirpik (1:1 kırpık) dosyaları.
# 'önce' için: git show origin/main:index.html > index_once.html (depo kökünde, işten sonra silinir).
import json, os, sys, functools, threading
from playwright.sync_api import sync_playwright
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K
KOK = K.KOK
HTML, ETIKET = sys.argv[1], sys.argv[2]
SEC = sys.argv[3].split(',') if len(sys.argv) > 3 else None
CIK = os.path.join(KOK, 'notlar', 'inceleme', 'kullanici_gorsel')
BOY = (932, 430)
HARITA = {'ayarlar': 's.settings()', 'magaza': 's.magaza("hazine")', 'kahraman': 's.heroPanel()', 'vakayiname': 's.vakayiname()'}
SAVAS = {'duraklat': ('h.openPause()', 2500), 'zafer': (K.SONUC % "{victory:true,stars:3,hpPct:100,stageId:5,rapor:{puan:999999,yeni:true,zMax:999}}", 9000),
         'yenilgi': (K.SONUC % "{victory:false,stars:0,hpPct:0,stageId:12,rapor:{puan:0,kalan:12,sonDalga:true,tehdit:'armoredBandit'}}", 8000)}

def kaydet(png, ad, kirpik=None):
    im = Image.open(png).convert('RGB')
    def yaz(im2, yol):
        for olcek in (1.0, 0.85, 0.7, 0.55):
            im3 = im2 if olcek == 1.0 else im2.resize((int(im2.width * olcek), int(im2.height * olcek)))
            for q in (82, 72, 62):
                im3.save(yol, 'JPEG', quality=q)
                if os.path.getsize(yol) <= 500_000: return
    yaz(im, os.path.join(CIK, f'p11a_{ad}_{ETIKET}.jpg'))
    for i, (x0, y0, x1, y1) in enumerate(kirpik or []):
        k = im.width / BOY[0]
        yaz(im.crop((int(x0 * k), int(y0 * k), int(x1 * k), int(y1 * k))), os.path.join(CIK, f'p11a_{ad}_{ETIKET}_kirpik{i + 1}.jpg'))

def main():
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=KOK))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    adres = f'http://127.0.0.1:{srv.server_address[1]}/{HTML}'
    kayit = json.load(open(os.path.join(KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    os.makedirs(CIK, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        ctx = br.new_context(viewport={'width': BOY[0], 'height': BOY[1]}, device_scale_factor=3, service_workers='block'); pg = ctx.new_page(); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
        pg.goto(adres)
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        png = os.path.join(CIK, '_p11a.png')
        def cek(ad, bek):
            pg.wait_for_timeout(bek); pg.locator('canvas').first.screenshot(path=png); kaydet(png, ad, [(250, 90, 690, 330)]); os.remove(png)
            panel = pg.evaluate("()=>(document.body.innerText.match(/HATA #\\d+[^\\n]*/g)||[]).slice(0,2)")
            print(ad, 'pageerror', hata[:2], 'HATA paneli', panel); hata.clear()
        if not SEC or any(a in SEC for a in HARITA):
            pg.evaluate("()=>{const g=window.__game; window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; P().rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; j(); g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Map');}")
            pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000); pg.wait_for_timeout(5000)
            for ad, js in HARITA.items():
                if SEC and ad not in SEC: continue
                pg.evaluate(f"()=>{{const s={K.M}; if (typeof USTKAT !== 'undefined') USTKAT.splice(0).forEach(u => u.acik() && u.kapat()); s.closeModal(); {js}}}")
                try: pg.wait_for_function(f"(()=>{{const s={K.M}; return s.modal?.length>0 && !s._aciliyor}})()", timeout=8000)
                except Exception: pass
                cek(ad, 3000)
        for ad, (js, bek) in SAVAS.items():
            if SEC and ad not in SEC: continue
            pg.evaluate("(sid)=>{const s=P(); s.snapshot=null; s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}", 12 if ad == 'yenilgi' else 5)
            pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()", timeout=90000); pg.wait_for_timeout(3500)
            pg.evaluate(f"()=>{{const h={K.H}, b={K.B}; {js}}}")
            cek(ad, bek)
        br.close()
    srv.shutdown()
main()
