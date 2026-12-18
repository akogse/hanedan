# T19: uzun oturum. Sonsuz Kuşatma (bölüm 99) hızlandırılmış oynanır; bellek ve nesne sayısı örneklenir.
import sys, os, json, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); argv = sys.argv; sys.argv = ['x']
import kalite_gecidi as K
from playwright.sync_api import sync_playwright
DK = float(os.environ.get('DK', '6'))
srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
ORN = """()=>{const g=window.__game,b=g.scene.getScene('Battle'); const n=s=>s&&s.children?s.children.list.length:0;
 return {heap:Math.round((performance.memory?.usedJSHeapSize||0)/1e6), tex:Object.keys(g.textures.list).length, batl:n(b), hud:n(g.scene.getScene('Hud')), dalga:b?.waves?.index, kale:b?.castleHp, snd:g.sound.sounds.length, tw:g.scene.getScene('Battle')?.tweens?.getTweens?.().length}}"""
with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-precise-memory-info'])
    ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); pg = ctx.new_page(); hata = []
    pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
    pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.clear();localStorage.setItem('hk-dil','tr')}")
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
    pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=120000)
    pg.wait_for_function("!window.__game.scene.isActive('Arka')", timeout=180000)
    pg.evaluate("()=>{const t=P(); t.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); t.hyGor=new Proxy({},{get:()=>true,set:()=>true}); t.perdeGor=new Proxy({},{get:()=>true,set:()=>true}); t.seenTowers=Object.keys(oe); t.seenEnemies=Object.keys(Te); t.bestStars[98]=3; const g=window.__game; g.scene.getScenes(true).forEach(s=>s.scene.key!=='Arka'&&g.scene.stop(s.scene.key)); g.scene.start('Battle',{stageId:99,mod:'endless'})}")
    pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.cameras.main.alpha>0.99&&!b.load.isLoading())})()", timeout=90000)
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.castleHp=99999; b.setSpeed?.(3); b.startNextWave()}")
    S = []
    for i in range(int(DK * 2)):
        pg.wait_for_timeout(30000)
        pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.castleHp=99999; if(!b.waveActive&&b.startNextWave) b.startNextWave()}")
        o = pg.evaluate(ORN); S.append(o); print(i, o, flush=True)
    panel = pg.evaluate("()=>[...document.querySelectorAll('div')].filter(d=>d.textContent.startsWith('HATA #')).length")
    br.close()
srv.shutdown()
ilk = S[len(S) // 4]; son = S[-1]
artis = (son['heap'] - ilk['heap']) / max(1, ilk['heap'])
sorun = []
if artis > 0.4: sorun.append('JS bellek artışı %%%d' % (artis * 100))
if son['batl'] > ilk['batl'] * 2 + 200: sorun.append('sahne nesnesi birikiyor')
if son['tex'] > ilk['tex'] + 20: sorun.append('doku sayısı artıyor')
if hata or panel: sorun.append('hata %s panel %s' % (hata[:2], panel))
json.dump({'dakika': DK, 'ornek': S, 'sorun': sorun}, open(os.path.join(K.KOK, 'notlar', 'inceleme', 'gecit', 'uzun_oturum.json'), 'w'), indent=1)
print('GECTI' if not sorun else 'KALDI %s' % sorun)
