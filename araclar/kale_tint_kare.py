# N202: bolum kalesi oyun ici kare (headless, kale ortada). Kullanim: python -X utf8 -E araclar/kale_tint_kare.py ETIKET [bolum=24] [--yan=once,sonra]
# Cikti: notlar/inceleme/paket11/11c1c/ekran/kale_tint_ETIKET_<sinif>.jpg ; --yan ile iki etiketi yan yana birlestirir (kale_tint_yan_yana_<sinif>.jpg)
import functools, json, os, sys, threading
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K, zoom_olcum as Z
try:
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
except Exception: pass
CIK = os.path.join(K.KOK, 'notlar', 'inceleme', 'paket11', '11c1c', 'ekran')
SINIF = {'844x390': (844, 390, 2), '1024x768': (1024, 768, 2)}
def kaydet(im, yol):
    for q in (88, 78, 66):
        im.save(yol, 'JPEG', quality=q)
        if os.path.getsize(yol) <= 500_000: return
    im.resize((im.width * 4 // 5, im.height * 4 // 5)).save(yol, 'JPEG', quality=70)
def kare(etiket, sid):
    from playwright.sync_api import sync_playwright
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    kayit = json.load(open(os.path.join(K.KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
        for ad, (w, h, dpr) in SINIF.items():
            ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=dpr, service_workers='block'); pg = ctx.new_page(); pe = []
            pg.on('pageerror', lambda e: pe.append(str(e)[:150]))
            pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
            pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
            pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
            pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
            pg.evaluate(Z.BASLAT, sid); pg.wait_for_function(Z.BEKLE, timeout=60000); pg.wait_for_timeout(2500)
            pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,k=b.castle; c.centerOn(k.x+(k.displayWidth*(0.5-k.originX)), k.y-k.displayHeight*(k.originY-0.5)); }")
            pg.wait_for_timeout(900)
            png = os.path.join(CIK, '_k.png'); pg.locator('canvas').first.screenshot(path=png)
            kaydet(Image.open(png).convert('RGB'), os.path.join(CIK, f'kale_tint_{etiket}_{ad}.jpg')); os.remove(png)
            print(ad, 'pageerror:', pe, flush=True); ctx.close()
        br.close()
    srv.shutdown()
def yan(a, b):
    for ad in SINIF:
        A, B = (Image.open(os.path.join(CIK, f'kale_tint_{x}_{ad}.jpg')) for x in (a, b))
        im = Image.new('RGB', (A.width + B.width + 8, A.height), 'white'); im.paste(A, (0, 0)); im.paste(B, (A.width + 8, 0))
        kaydet(im, os.path.join(CIK, f'kale_tint_yan_yana_{ad}.jpg'))
if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if any(a.startswith('--yan=') for a in sys.argv): yan(*next(a for a in sys.argv if a.startswith('--yan=')).split('=')[1].split(','))
    else: kare(args[0], int(args[1]) if len(args) > 1 else 24)
