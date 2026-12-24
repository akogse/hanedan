# N113-2: kayıt aynası. Capacitor Preferences sahte (UserDefaults gibi, sayfa silinse de kalır: localStorage'ta ayrı anahtar), yerel makinede doğrulanır.
# Gerçek iCloud/Android yedeği ve geri yükleme cihazda doğrulanır (notlar/inceleme/T30_yedek.md).
import sys, os, json, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = ['x']
import kalite_gecidi as K
from playwright.sync_api import sync_playwright
srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
MOCK = """(()=>{ const D=%s; window.Capacitor={isNativePlatform:()=>true,getPlatform:()=>'ios',Plugins:{Preferences:{
  async get({key}){ return {value: localStorage.getItem('__pref_'+key)} }, async set({key,value}){ localStorage.setItem('__pref_'+key,value) } }}}; })()"""
sorun = []; ham = {}
def ac(br, ctx=None, temiz=True):
    ctx = ctx or br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); pg = ctx.new_page(); hata = []
    pg.on('pageerror', lambda e: hata.append(str(e)[:150]))
    return ctx, pg, hata
with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
    ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); ctx.add_init_script(MOCK % '0')
    pg = ctx.new_page(); hata = []; pg.on('pageerror', lambda e: hata.append(str(e)[:150]))
    url = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    def hazir(pg): pg.goto(url); pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=120000); pg.wait_for_function("!window.__game.scene.isActive('Arka')", timeout=180000)
    hazir(pg)
    # 1) taze kurulum: kayıt yok, yedek yok -> normal açılır, kayıt yazılınca yedeğe de gider
    pg.evaluate("()=>{const t=P(); t.treasure=424242; t.krallikAdi='YedekDeneme'; j()}"); pg.wait_for_timeout(3000)
    ham['yedek_var'] = pg.evaluate("()=>{const v=localStorage.getItem('__pref_hk-kayit-yedek'); return v?JSON.parse(v).treasure:null}")
    if ham['yedek_var'] != 424242: sorun.append('kayıt Preferences yedeğine yazılmadı (%s)' % ham['yedek_var'])
    # 2) localStorage silinir (tahliye / sil-yükle benzeri), Preferences kalır -> açılışta geri yüklenir
    pg.evaluate("()=>localStorage.removeItem('hanedan-kusatmasi-save-v1')")
    hazir(pg); pg.wait_for_timeout(1500)
    ham['geri'] = pg.evaluate("()=>P().treasure")
    if ham['geri'] != 424242: sorun.append('localStorage silinince yedekten geri yüklenmedi (hazine %s)' % ham['geri'])
    if hata: sorun.append('hata: %s' % hata[:2])
    # 3) geri yükleme döngüsü yok: ikinci açılışta sayfa yeniden yüklenmez
    n = pg.evaluate("()=>performance.getEntriesByType('navigation').length"); ham['gezinme'] = n
    # 4) yedek yok + kayıt yok: oyun açılır, döngü olmaz
    ctx2 = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); ctx2.add_init_script(MOCK % '0'); pg2 = ctx2.new_page(); h2 = []; pg2.on('pageerror', lambda e: h2.append(str(e)[:150]))
    hazir(pg2); ham['taze_hazine'] = pg2.evaluate("()=>P().treasure")
    if h2: sorun.append('taze kurulumda hata: %s' % h2[:2])
    ctx2.close()
    # 5) Preferences olmayan web: kod hiçbir şey yapmaz
    ctx3 = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); pg3 = ctx3.new_page(); h3 = []; pg3.on('pageerror', lambda e: h3.append(str(e)[:150]))
    hazir(pg3); pg3.evaluate("()=>{P().treasure=7; j()}"); pg3.wait_for_timeout(2500)
    if pg3.evaluate("()=>localStorage.getItem('__pref_hk-kayit-yedek')"): sorun.append('web sürümünde yedek anahtarı yazıldı')
    if h3: sorun.append('web: hata %s' % h3[:2])
    ctx3.close(); ctx.close(); br.close()
srv.shutdown()
json.dump({'ham': ham, 'sorun': sorun}, open(os.path.join(K.KOK, 'notlar', 'inceleme', 'gecit', 'yedek.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('GECTI' if not sorun else 'KALDI'); [print(' -', s) for s in sorun]; print(ham)
