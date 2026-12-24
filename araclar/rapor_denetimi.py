# N113-1: hata raporlama. Yerel sahte Sentry alıcısı (/api/7/envelope/) ile doğrulanır; gerçek hesap/DSN kullanılmaz.
# Kontroller: DSN yoksa ağa HİÇBİR istek gitmez ve eski hata paneli sürer; DSN varsa JS hatası, promise reddi ve eksik doku olay olarak gider,
# aynı hata bir kez, olay zarfı doğru biçimde, kişisel veri alanı yok (yalnız rastgele kurulum kimliği), IP çıkarımı kapalı, hata paneli GÖSTERİLMEZ,
# çevrimdışıyken kuyruğa yazılır ve bağlantı gelince gönderilir.
import sys, os, json, threading, functools, http.server
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = ['x']
import kalite_gecidi as K
from playwright.sync_api import sync_playwright
srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
GELEN = []
class Alici(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_OPTIONS(self):
        self.send_response(204); self.send_header('Access-Control-Allow-Origin', '*'); self.send_header('Access-Control-Allow-Headers', '*'); self.end_headers()
    def do_POST(self):
        n = int(self.headers.get('Content-Length', 0)); GELEN.append((self.path, self.rfile.read(n).decode('utf-8', 'replace')))
        self.send_response(200); self.send_header('Access-Control-Allow-Origin', '*'); self.end_headers(); self.wfile.write(b'{}')
al = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Alici); threading.Thread(target=al.serve_forever, daemon=True).start()
DSN = 'http://abc123publickey@127.0.0.1:%d/7' % al.server_address[1]
sorun = []; ham = {}
PANEL = "()=>!!document.getElementById('hataKutu')"
def sayfa(br, dsn):
    ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); pg = ctx.new_page()
    pg.add_init_script("window.HK_ORTAM_TEST=1; if(!sessionStorage.x){sessionStorage.x=1;localStorage.clear();localStorage.setItem('hk-dil','tr')}")
    if dsn: pg.add_init_script("Object.defineProperty(window,'HK_ORTAM',{configurable:true,set(v){v.dsn=%s;Object.defineProperty(window,'HK_ORTAM',{value:v,writable:true,configurable:true})},get(){return undefined}})" % json.dumps(dsn))
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
    pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=120000)
    return ctx, pg
def olaylar():
    o = []
    for yol, g in GELEN:
        ls = g.split('\n')
        if len(ls) >= 3: o.append((yol, json.loads(ls[0]), json.loads(ls[1]), json.loads(ls[2])))
    return o
with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
    # A) DSN yok
    ctx, pg = sayfa(br, None); pg.evaluate("()=>{setTimeout(()=>{throw new Error('dsnsiz-hata')},10)}"); pg.wait_for_timeout(8000)
    ham['dsnsiz_istek'] = len(GELEN); ham['dsnsiz_panel'] = pg.evaluate(PANEL)
    if GELEN: sorun.append('DSN yokken ağa istek gitti')
    if not ham['dsnsiz_panel']: sorun.append('DSN yokken eski hata paneli görünmüyor (test derlemesi hata göremez)')
    ctx.close()
    # B) DSN var
    ctx, pg = sayfa(br, DSN)
    pg.evaluate("()=>{setTimeout(()=>{throw new Error('rapor-testi')},10); setTimeout(()=>{throw new Error('rapor-testi')},400); setTimeout(()=>window.__game.scene.getScene('Opening').tweens.add(null),50); setTimeout(()=>window.__game.scene.getScene('Opening').tweens.add(null),500); Promise.reject(new Error('rapor-red')); Phaser.Textures.TextureManager.prototype.get.call(window.__game.textures,'olmayan_doku_x')}")
    pg.wait_for_timeout(2500)
    o = olaylar(); ham['olay_sayisi'] = len(o)
    mesaj = [x[3]['exception']['values'][0]['value'] for x in o]; ham['mesajlar'] = mesaj
    if any(x.startswith('eksik doku: ') and len(x) > 30 for x in mesaj): sorun.append('UUID anahtarlı iç doku gürültüsü gitti')
    if mesaj.count('rapor-testi') != 1: sorun.append('aynı hata %d kez gönderildi (1 olmalı)' % mesaj.count('rapor-testi'))
    for beklenen in ('rapor-red', 'eksik doku: olmayan_doku_x'):
        if beklenen not in mesaj: sorun.append('olay gelmedi: ' + beklenen)
    if o:
        tip = [x for x in o if x[3]['exception']['values'][0]['type'] == 'TypeError']
        if len(tip) != 1: sorun.append('Phaser içi TypeError %d kez gönderildi (1 olmalı)' % len(tip))
        yol, zh, ih, ev = (tip or o)[0]
        if 'sentry_key=abc123publickey' not in yol or '/api/7/envelope/' not in yol: sorun.append('uç adres biçimi yanlış: ' + yol)
        for k in ('event_id', 'timestamp', 'platform', 'level', 'release', 'environment', 'exception'):
            if k not in ev: sorun.append('olayda alan yok: ' + k)
        if ev.get('environment') != 'test': sorun.append('web/test ortamı etiketi test olmalı: %s' % ev.get('environment'))
        if not str(ev.get('release', '')).startswith('dynasty-siege@'): sorun.append('sürüm etiketi yok: %s' % ev.get('release'))
        izinli = {'event_id', 'timestamp', 'platform', 'level', 'release', 'environment', 'exception', 'tags', 'user', 'sdk'}
        if set(ev) - izinli: sorun.append('beklenmeyen alanlar: %s' % (set(ev) - izinli))
        if set(ev.get('user', {})) != {'id', 'geo'} or ev['user']['geo'] != {}: sorun.append('user yalnız rastgele kurulum kimliği ve BOŞ geo olmalı: %s' % ev.get('user'))
        if ev.get('sdk', {}).get('settings', {}).get('infer_ip') != 'never': sorun.append('IP çıkarımı kapatılmamış')
        fr = ev['exception']['values'][0].get('stacktrace', {}).get('frames', [])
        if not fr: sorun.append('yığın izi yok')
        if fr and not str(fr[-1]['filename']).endswith('index.html'): sorun.append('son kare index.html değil: %s' % fr[-1])
        if 'http' in json.dumps(fr): sorun.append('yığın izinde tam URL var')
        ham['ornek'] = {'tags': ev.get('tags'), 'kare': fr[-1:] }
    ham['dsnli_panel'] = pg.evaluate(PANEL)
    if ham['dsnli_panel']: sorun.append('raporlama açıkken oyuncuya hata paneli gösterildi')
    # C) çevrimdışı kuyruk
    n0 = len(GELEN); ctx.set_offline(True); pg.evaluate("()=>window.dispatchEvent(new Event('offline'))")
    pg.evaluate("()=>{Object.defineProperty(navigator,'onLine',{configurable:true,get:()=>false}); setTimeout(()=>{throw new Error('cevrimdisi-hata')},10)}"); pg.wait_for_timeout(1500)
    kuy = pg.evaluate("()=>JSON.parse(localStorage.getItem('hk-rapor-kuyruk')||'[]').length"); ham['kuyruk'] = kuy
    if kuy != 1: sorun.append('çevrimdışı hata kuyruğa yazılmadı (%d)' % kuy)
    if len(GELEN) != n0: sorun.append('çevrimdışıyken gönderim denendi')
    ctx.set_offline(False); pg.evaluate("()=>{Object.defineProperty(navigator,'onLine',{configurable:true,get:()=>true}); window.dispatchEvent(new Event('online'))}"); pg.wait_for_timeout(4000)
    ham['kuyruk_sonra'] = pg.evaluate("()=>JSON.parse(localStorage.getItem('hk-rapor-kuyruk')||'[]').length")
    if 'cevrimdisi-hata' not in [x[3]['exception']['values'][0]['value'] for x in olaylar()]: sorun.append('bağlantı gelince kuyruk gönderilmedi')
    if ham['kuyruk_sonra']: sorun.append('gönderilen olay kuyruktan silinmedi')
    ctx.close()
    # C) SENTRY_ENV=test derlemesi: tek sınama olayı, yeniden açılışta tekrarlanmaz
    GELEN.clear()
    ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); pg = ctx.new_page()
    pg.add_init_script("Object.defineProperty(window,'HK_ORTAM',{configurable:true,set(v){v.dsn=%s;v.env='test';Object.defineProperty(window,'HK_ORTAM',{value:v,writable:true,configurable:true})},get(){return undefined}})" % json.dumps(DSN))
    for tur in (1, 2):
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html'); pg.wait_for_timeout(13000)
    ham['sinama_olayi'] = sum(1 for x in olaylar() if x[3]['exception']['values'][0]['value'].startswith('Sentry sınaması'))
    if ham['sinama_olayi'] != 1: sorun.append('test derlemesinde sınama olayı %d kez gitti (1 olmalı)' % ham['sinama_olayi'])
    ctx.close(); br.close()
srv.shutdown(); al.shutdown()
json.dump({'ham': ham, 'sorun': sorun}, open(os.path.join(K.KOK, 'notlar', 'inceleme', 'gecit', 'rapor.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('GECTI' if not sorun else 'KALDI'); [print(' -', s) for s in sorun]; print(json.dumps(ham, ensure_ascii=False)[:900], 'sinama_olayi=', ham.get('sinama_olayi'))
