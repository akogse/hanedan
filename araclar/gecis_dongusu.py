# T19: harita <-> savaş geçişleri tekrarlanınca bellek, doku, tween ve sahne nesneleri birikiyor mu?
import sys, os, json, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); argv = sys.argv; sys.argv = ['x']
import kalite_gecidi as K
from playwright.sync_api import sync_playwright
N = int(os.environ.get('N', '10'))
srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
ORN = """()=>{const g=window.__game; const s=g.scene.getScenes(false); const tw=s.reduce((a,x)=>a+(x.tweens?x.tweens.getTweens().length:0),0); const ob=s.reduce((a,x)=>a+(x.children?x.children.list.length:0),0); const ev=s.reduce((a,x)=>a+(x.time?x.time._active.length:0),0);
 return {heap:Math.round((performance.memory?.usedJSHeapSize||0)/1e6), tex:Object.keys(g.textures.list).length, tw, ob, zamanlayici:ev, snd:g.sound.sounds.length, aktif:g.scene.getScenes(true).map(x=>x.scene.key).join()}}"""
GEC = "(k)=>{const g=window.__game; g.scene.getScenes(true).forEach(s=>s.scene.key!=='Arka'&&g.scene.stop(s.scene.key)); k==='b'?g.scene.start('Battle',{stageId:2}):g.scene.start('Map')}"
with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-precise-memory-info'])
    ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); pg = ctx.new_page(); hata = []
    pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
    pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.clear();localStorage.setItem('hk-dil','tr')}")
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
    pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=120000)
    pg.wait_for_function("!window.__game.scene.isActive('Arka')", timeout=180000)
    pg.evaluate("()=>{const t=P(); t.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); t.hyGor=new Proxy({},{get:()=>true,set:()=>true}); t.perdeGor=new Proxy({},{get:()=>true,set:()=>true}); t.bestStars[1]=3}")
    S = []
    for i in range(N):
        pg.evaluate(GEC, 'b'); pg.wait_for_timeout(9000)
        pg.evaluate(GEC, 'm'); pg.wait_for_timeout(7000)
        o = pg.evaluate(ORN); S.append(o); print(i, o, flush=True)
    panel = pg.evaluate("()=>[...document.querySelectorAll('div')].filter(d=>d.textContent.startsWith('HATA #')).length")
    br.close()
srv.shutdown()
ilk, son = S[2], S[-1]; sorun = []
dip0 = min(o['heap'] for o in S[1:5]); dip1 = min(o['heap'] for o in S[-4:])  # çöp toplama dalgalanır: en düşük değerler karşılaştırılır
if dip1 > dip0 * 1.25 + 10: sorun.append('JS bellek tabanı %d -> %d' % (dip0, dip1))
if son['tex'] > ilk['tex'] + 10: sorun.append('doku %d -> %d' % (ilk['tex'], son['tex']))
if son['tw'] > ilk['tw'] + 20: sorun.append('tween %d -> %d' % (ilk['tw'], son['tw']))
if son['ob'] > ilk['ob'] + 60: sorun.append('nesne %d -> %d' % (ilk['ob'], son['ob']))
if hata or panel: sorun.append('hata %s panel %s' % (hata[:2], panel))
json.dump({'dongu': N, 'ornek': S, 'sorun': sorun}, open(os.path.join(K.KOK, 'notlar', 'inceleme', 'gecit', 'gecis_dongusu.json'), 'w'), indent=1)
print('GECTI' if not sorun else 'KALDI %s' % sorun)
