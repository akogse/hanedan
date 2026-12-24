# N184 / Paket 11c-1: oyun içi ekran görüntüsü (yeni harita görseli bağlandıktan sonra ya da önce/sonra kıyası için). TEK başsız tarayıcı, BelowNormal.
# Kullanım: python -E araclar/harita_ekran.py [bolum,bolum] [--sinif 844x390,4x3_1024x768,16x9_960x540,21x9_1000x430] [--etiket once|sonra] [--cikti klasor]
# Varsayılan: bölüm 24 (s12 dönüş), sınıflar 844x390 (19,5:9) ve 4x3_1024x768. Her kare: açılış kamerası + ayrıca tam yakın (en uzak) görüntü yok; HUD dahil, oyuncunun gördüğü gibi.
# --hudsiz: HUD kamerası gizli (bindirme pencereleri, ör. tapınak seçimi, harita karesini kapatıyorsa).
# Çıktı: <klasor>/<bolum>_<sinif>_<etiket>.jpg (<=500 KB). Gerçek görsel gelince: önce 'once' (bu hâl), bağlayıp 'sonra' koşulur.
import functools, json, os, sys, threading
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K
import zoom_olcum as Z
from PIL import Image
try:
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)  # BELOW_NORMAL (N181)
except Exception: pass
KOK = K.KOK
SINIF = dict(Z.SINIF)
def arg(ad, v=None):
    a = sys.argv
    return a[a.index(ad) + 1] if ad in a else v
def main():
    pos = [x for x in sys.argv[1:] if not x.startswith('--') and sys.argv[sys.argv.index(x) - 1] not in ('--sinif', '--etiket', '--cikti')]
    bolumler = [int(x) for x in pos[0].split(',')] if pos else [24]
    siniflar = arg('--sinif', '844x390,4x3_1024x768').split(','); etiket = arg('--etiket', 'once')
    cik = arg('--cikti', os.path.join(KOK, 'notlar', 'inceleme', 'paket11', '11c1', 'ekran')); os.makedirs(cik, exist_ok=True)
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    adres = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    kayit = json.load(open(os.path.join(KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
        for sn in siniflar:
            w, h, dpr = SINIF[sn]
            ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=dpr, service_workers='block'); pg = ctx.new_page()
            pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
            pg.goto(adres)
            pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
            pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
            for sid in bolumler:
                pg.evaluate(Z.BASLAT, sid); pg.wait_for_function(Z.BEKLE, timeout=60000); pg.wait_for_timeout(2500)
                pg.evaluate("()=>{const g=window.__game; g.scene.getScenes(true).forEach(x=>{if(!['Battle','Hud','Arka'].includes(x.scene.key)) g.scene.setVisible(false,x.scene.key)})}"); pg.wait_for_timeout(500)  # tapınak seçimi gibi bindirme pencerelerini gizle (harita karesi)
                if '--hudsiz' in sys.argv: pg.evaluate("()=>{const h=window.__game.scene.getScene('Hud'); h&&h.cameras.main.setVisible(false)}"); pg.wait_for_timeout(400)
                png = os.path.join(cik, '_e.png'); pg.locator('canvas').first.screenshot(path=png)
                im = Image.open(png).convert('RGB'); yol = os.path.join(cik, f'{sid}_{sn}_{etiket}.jpg')
                for sc in (1.0, 0.85, 0.7, 0.55):
                    im2 = im if sc == 1 else im.resize((int(im.width * sc), int(im.height * sc)))
                    for q in (82, 70, 58):
                        im2.save(yol, 'JPEG', quality=q)
                        if os.path.getsize(yol) <= 500_000: break
                    if os.path.getsize(yol) <= 500_000: break
                os.remove(png); print(yol, im.size, flush=True)
            ctx.close()
        br.close()
    srv.shutdown()
if __name__ == '__main__': main()
