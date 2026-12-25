"""N376-3 kök neden yoklaması: tarayıcı süreci belleği neden sahne geçişiyle büyüyor, hangi dokular birikiyor.
  A) 99<->199 geçişi: her turda tarayıcı/renderer özel belleği, canlı blob URL'leri (createObjectURL - revokeObjectURL), istek sayısı/MB
  B) KONTROL (oyun yok): aynı adresler düz bir sayfada XHR blob olarak aynı sayıda çekilip bırakılır. B de büyürse büyüme oyundan değil düzenekten/Chrome'dan.
  C) bölüm 1..16 kısa açılış: haritaya dönüş tabanında yeni kalan doku anahtarları
Kullanım: python -X utf8 araclar/n376_yokla.py [--tur 10] [--kilit dosya sahip]"""
import argparse, collections, functools, http.server, json, os, re, sys, threading, time
from playwright.sync_api import sync_playwright
BURA = os.path.dirname(os.path.abspath(__file__)); KOK = os.path.dirname(BURA)
sys.stdout.reconfigure(encoding='utf-8')
ap = argparse.ArgumentParser(); ap.add_argument('--tur', type=int, default=10); ap.add_argument('--kilit', nargs=2); A = ap.parse_args()
# uzun koşunun kayıt/ölçüm parçaları (modül çalıştırılmadan alınır)
kod = open(os.path.join(BURA, 'n376_uzun.py'), encoding='utf-8').read()
ns = {}
exec(kod[kod.index('import argparse'):kod.index('KOK = ')], ns)
exec(kod[kod.index('KAYIT = '):kod.index('class Sessiz')], ns)

BLOB = """(()=>{const c=URL.createObjectURL.bind(URL), r=URL.revokeObjectURL.bind(URL), M=window.__blob=new Map();
 URL.createObjectURL=(o)=>{const u=c(o); M.set(u,[o.size||0, o.type||'', new Error().stack.split('\\n').slice(2,5).map(s=>s.trim().replace(/https?:\\/\\/[^ )]*\\//,'')).join(' < ')]); return u;};
 URL.revokeObjectURL=(u)=>{M.delete(u); r(u);};})()"""
CANLI = """()=>{const v=[...window.__blob.values()], k={}; for(const [b,t,s] of v){const a=t+' @ '+s; k[a]??=[0,0]; k[a][0]++; k[a][1]+=b;}
 return {n:v.length, mb:+(v.reduce((a,x)=>a+x[0],0)/1048576).toFixed(1), kume:Object.entries(k).sort((a,b)=>b[1][1]-a[1][1]).slice(0,6)}}"""
DOKU = """()=>{const L=window.__game.textures.list, o={}; for(const k in L){ if(k.startsWith('__')) continue; let b=0; for(const s of L[k].source) b+=s.width*s.height*(s.compressionAlgorithm?1:4); o[k]=b;} return o}"""

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def handle(self):
        try: super().handle()
        except (ConnectionError, OSError): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=KOK)); srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()
ADRES = f'http://127.0.0.1:{srv.server_address[1]}'
def tazele():
    if A.kilit:
        try:
            if open(A.kilit[0]).read().split()[0] == A.kilit[1]: open(A.kilit[0], 'w').write(f'{A.kilit[1]} {int(time.time())}\n')
        except Exception: pass

with sync_playwright() as p:
    ARG = ['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--enable-gpu-rasterization', '--enable-precise-memory-info']
    def ac_tarayici():
        br = p.chromium.launch(channel='chrome', headless=True, args=ARG)
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=2, has_touch=True, service_workers='block')
        return br, br.new_browser_cdp_session(), ctx
    def bel(bs):
        o = collections.Counter()
        for q in bs.send('SystemInfo.getProcessInfo')['processInfo']:
            b = ns['bellek'](q['id'])
            if b: o[{'browser': 'tarayici', 'renderer': 'renderer', 'GPU': 'gpu'}.get(q['type'], 'diger')] += b[0]
        return dict(o)

    # ---------------- A
    br, bs, ctx = ac_tarayici(); pg = ctx.new_page()
    pg.add_init_script("localStorage.setItem('hanedan-kusatmasi-save-v1',%s)" % json.dumps(json.dumps(ns['KAYIT'])))
    pg.add_init_script(BLOB)
    istek = []
    pg.on('request', lambda r: istek.append(r.url))
    cdp = ctx.new_cdp_session(pg)
    pg.goto(ADRES + '/index.html')
    pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=240000)
    pg.evaluate(ns['KUR'])
    HARITA = "window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()"
    pg.evaluate("()=>window.__game.scene.getScene('Opening').goMenu()")
    pg.wait_for_function(HARITA, timeout=240000); pg.wait_for_function('ARKA.hazir', timeout=240000)
    def sahne(sid, ms):
        pg.evaluate("(s)=>{const g=window.__game; g.scene.getScenes(true).find(x=>x.scene.key!=='Arka'&&x.scene.key!=='Hud').scene.start('Battle',{stageId:s})}", sid)
        pg.wait_for_function(f"window.__game.scene.isActive('Battle')&&window.__game.scene.getScene('Battle').stage?.id==={sid}&&!!window.__game.scene.getScene('Battle').waves&&!window.__game.scene.getScene('Battle').load.isLoading()", timeout=120000)
        pg.wait_for_timeout(ms)
    def harita():
        pg.evaluate("()=>{const g=window.__game; g.scene.getScene('Battle').scene.start('Map')}"); pg.wait_for_function(HARITA, timeout=120000); pg.wait_for_timeout(1500)
        cdp.send('HeapProfiler.collectGarbage'); pg.wait_for_timeout(500)
    turlar = []
    for i in range(A.tur):
        n0 = len(istek)
        sahne(99, 3000); harita(); sahne(199, 3000); harita(); tazele()
        yeni = istek[n0:]
        mb = 0; yerel = []
        for u in yeni:
            if u.startswith(ADRES):
                yol = os.path.join(KOK, u[len(ADRES) + 1:].split('?')[0]); yerel.append(u)
                if os.path.isfile(yol): mb += os.path.getsize(yol) / 1048576
        c = pg.evaluate(CANLI)
        turlar.append(yerel)
        print('A', i + 1, bel(bs), 'istek', len(yeni), 'blob-istek', sum(u.startswith('blob:') for u in yeni), 'MB', round(mb, 1), 'canli blob', c['n'], c['mb'], flush=True)
    print('A canli blob kumeleri', json.dumps(c['kume'], ensure_ascii=False))
    son = collections.Counter(os.path.splitext(u.split('?')[0])[1] for u in turlar[-1]); print('A son tur uzantilar', dict(son), 'ornek', [u[len(ADRES):] for u in turlar[-1][:12]])

    # ---------------- C (aynı sayfada)
    onceki = pg.evaluate(DOKU)
    print('C baslangic doku', len(onceki), round(sum(onceki.values()) / 1048576, 1), 'MB')
    for sid in range(1, 17):
        sahne(sid, 2500); harita(); tazele()
        d = pg.evaluate(DOKU); yeni = {k: v for k, v in d.items() if k not in onceki}; giden = [k for k in onceki if k not in d]
        print('C', sid, 'toplam', round(sum(d.values()) / 1048576, 1), 'yeni', [(k, round(v / 1048576, 2)) for k, v in sorted(yeni.items(), key=lambda q: -q[1])[:8]], len(yeni), 'giden', len(giden), 'canli blob', pg.evaluate('()=>window.__blob.size'), flush=True)
        onceki = d
    br.close()

    # ---------------- B: oyun yok, aynı adresler
    br, bs, ctx = ac_tarayici(); pg = ctx.new_page()
    open_url = ADRES + '/manifest.webmanifest'
    pg.goto(open_url)
    adresler = [u for u in turlar[-1] if u.startswith(ADRES)]
    print('B kontrol: tur basina', len(adresler), 'istek; baslangic', bel(bs), flush=True)
    for i in range(A.tur):
        pg.evaluate("""async (L)=>{for(const u of L){ try{ const b=await (await fetch(u,{cache:'default'})).blob(); const o=URL.createObjectURL(b); URL.revokeObjectURL(o);}catch(e){} }}""", adresler)
        pg.wait_for_timeout(1500); tazele()
        print('B', i + 1, bel(bs), flush=True)
    br.close()
print('YOKLAMA BITTI')
