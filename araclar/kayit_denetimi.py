# T17: bozuk, eksik ve eski kayıtla açılış -> harita. Sayfa hatası ve oyunun kendi HATA paneli sayılır.
import sys, os, json, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); argv = sys.argv; sys.argv = ['x']
import kalite_gecidi as K
from playwright.sync_api import sync_playwright
srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
KAYITLAR = {
  'cop': '{{bozuk', 'null': 'null', 'dizi': '[]', 'sayi': '5', 'bos_nesne': '{}',
  'yanlis_tur': json.dumps({'sefer': 2, 'yildiz3': 1, 'bestStars': None, 'diamonds': 'abc', 'hero': 7, 'lang': 'xx', 'katilan': 'x', 'heroXp': [], 'runes': 5, 'seenTowers': None}),
  'eski_surum': json.dumps({'bestStars': {'1': 5, '2': 3, '8': 4}, 'diamonds': 10, 'hero': 'aldric', 'mastery': 2, 'heroXp': {'aldric': 100}}),
  'bozuk_anlik': json.dumps({'sefer': 2, 'yildiz3': 1, 'bestStars': {'1': 3}, 'snapshot': {'stageId': 999}}),
  'yarim_anlik': json.dumps({'sefer': 2, 'yildiz3': 1, 'bestStars': {'1': 3}, 'snapshot': {'stageId': 2}}),
}
kalan = []
with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
    for ad, ham in KAYITLAR.items():
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); pg = ctx.new_page(); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.clear();localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(ham))
        try:
            pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
            pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=120000)
            pg.wait_for_function("!window.__game.scene.isActive('Arka')", timeout=180000)
            pg.evaluate("()=>{const g=window.__game; g.scene.getScenes(true).forEach(s=>s.scene.key!=='Arka'&&g.scene.stop(s.scene.key)); g.scene.start('Map')}")
            pg.wait_for_timeout(9000)
            panel = pg.evaluate("()=>[...document.querySelectorAll('div')].filter(d=>d.textContent.startsWith('HATA #')).map(d=>d.textContent.slice(0,200))")
            sahne = pg.evaluate("()=>window.__game.scene.getScenes(true).map(s=>s.scene.key).join()")
            pg.screenshot(path=os.path.join(argv[1] if len(argv) > 1 else '.', f'kayit_{ad}.png'))
        except Exception as e:
            panel, sahne = [], 'ACILMADI ' + str(e)[:150]
        print(ad, sahne, 'hata', hata[:2], 'panel', panel[:2], flush=True)
        if hata or panel or 'Map' not in sahne: kalan.append(ad)
        ctx.close()
    br.close()
srv.shutdown()
print('GECTI' if not kalan else 'KALDI %s' % kalan)
