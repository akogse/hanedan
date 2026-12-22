# N204: bolum 24 (yeni4 DENEME) oyun ici savas kareleri: kuleler kurulu, dalga 3 gercekten oynanir, dusman yolda. Kullanim: python -X utf8 -E araclar/yeni4_kare.py [onek=yeni4] [stageId=24] [cikis/klasoru]
import functools, json, os, sys, threading
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K, zoom_olcum as Z
try:
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
except Exception: pass
SID = int(sys.argv[2]) if len(sys.argv) > 2 else 24
CIK = os.path.join(K.KOK, *(sys.argv[3].split('/') if len(sys.argv) > 3 else ['notlar', 'inceleme', 'paket11', '11c1c', 'ekran']))
os.makedirs(CIK, exist_ok=True)
ON = sys.argv[1] if len(sys.argv) > 1 else 'yeni4'
SINIF = {'844x390': (844, 390), '1024x768': (1024, 768), '934x400': (934, 400), '1024x439': (1024, 439), '1050x450': (1050, 450)}
if os.environ.get('OLC_SINIF'): SINIF = {k: v for k, v in SINIF.items() if k in os.environ['OLC_SINIF'].split(',')}   # N237: yalniz secilen boyutlar (ornek 844x390,1050x450,1024x768)
TIP = ['archer', 'ballista', 'archer', 'frost', 'archer', 'ballista', 'archer', 'archer', 'frost', 'ballista', 'archer', 'archer']
def main():
    from playwright.sync_api import sync_playwright
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    kayit = json.load(open(os.path.join(K.KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
        for ad, (w, h) in SINIF.items():
            ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, service_workers='block'); pg = ctx.new_page(); pe = []
            pg.on('pageerror', lambda e: pe.append(str(e)[:200]))
            pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
            if os.environ.get('OLC_SECIM'): pg.add_init_script('window.__OLC_SECIM=' + os.environ['OLC_SECIM'])   # N220: dönüş haritası seçimi (resim_olc_hepsi dışında, derlenmiş oyunda)
            pg.goto((os.environ.get('OLC_URL') or f'http://127.0.0.1:{srv.server_address[1]}') + '/index.html')   # N209: OLC_URL = resim_olc_hepsi kaplama sunucusu
            pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
            pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
            pg.evaluate(Z.BASLAT, SID); pg.wait_for_function(Z.BEKLE, timeout=60000); pg.wait_for_timeout(1500)
            pg.evaluate("(t)=>{const b=window.__game.scene.getScene('Battle'); b.gold=99999; for(let i=0;i<b.stage.buildSpots.length;i++){try{b.placeTower(i,t[i%t.length],1)}catch(e){console.error(e)}} }", TIP)
            pg.wait_for_timeout(1500)
            durum = None
            for k in range(3):
                pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.startNextWave(!1)}")
                if k < 2:
                    try: pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !b.waves.spawning})()", timeout=150000)
                    except Exception: print('uyari: dalga spawn bitmedi (uzun dalga), kare mevcut durumdan', flush=True)   # N220: bolum 28 ilk dalga >150 sn
                    pg.wait_for_timeout(9000)
            # dalga 3: dusmanlar yola ciktiktan sonra
            pg.wait_for_timeout(7000)
            durum = pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); return {idx:b.waves.index, canli:b.enemies.filter(e=>e.alive).length, kale:b.castleHp??b.lives??null, kule:b.towers.filter(Boolean).length}}")
            print(ad, durum, flush=True)
            for ad2, js in (('savas', None),):
                png = os.path.join(CIK, '_s.png'); pg.locator('canvas').first.screenshot(path=png)
                im = Image.open(png).convert('RGB'); im.save(os.path.join(CIK, f'{ON}_savas_dalga3_{ad}.jpg'), quality=86); os.remove(png)
            if ad == '844x390':
                pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,k=b.castle; c.centerOn(k.x+(k.displayWidth*(0.5-k.originX)), k.y-k.displayHeight*(k.originY-0.5)); }")
                pg.wait_for_timeout(700)
                png = os.path.join(CIK, '_s.png'); pg.locator('canvas').first.screenshot(path=png)
                Image.open(png).convert('RGB').save(os.path.join(CIK, f'{ON}_kale_yakin_{ad}.jpg'), quality=88); os.remove(png)
            print(ad, 'pageerror', pe, 'hataKutu', pg.evaluate("()=>document.getElementById('hataKutu')?.textContent||''"), flush=True); ctx.close()
        br.close()
    srv.shutdown()
main()
