# N110 / T12: oyun hızı kare hızından bağımsız mı? requestAnimationFrame 30 / 60 / 120 Hz'e sabitlenir,
# aynı bölümde aynı rastgele tohumla 20 gerçek saniye oynanır; oyun saati ve düşmanın aldığı yol karşılaştırılır.
import json, os, sys, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); argv = sys.argv; sys.argv = ['x']
import kalite_gecidi as K
from playwright.sync_api import sync_playwright
srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
KUR = """(hz)=>{ window.requestAnimationFrame = cb => setTimeout(()=>cb(performance.now()), 1000/hz - 1);
  let s=7; Math.random=()=>(s=(s*16807)%2147483647)/2147483647; localStorage.setItem('hk-dil','tr') }"""
B = "window.__game.scene.getScene('Battle')"
sonuc = {}
with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
    for hz in (30, 60, 120):
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); pg = ctx.new_page(); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
        pg.add_init_script('(%s)(%d)' % (KUR, hz))
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=120000)
        pg.wait_for_function("!window.__game.scene.isActive('Arka')", timeout=180000)
        pg.evaluate("()=>{const t=P(); t.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); t.hyGor=new Proxy({},{get:()=>true,set:()=>true}); t.perdeGor=new Proxy({},{get:()=>true,set:()=>true}); t.seenTowers=Object.keys(oe); t.seenEnemies=Object.keys(Te); const g=window.__game; g.scene.getScenes(true).forEach(s=>s.scene.key!=='Arka'&&g.scene.stop(s.scene.key)); g.scene.start('Battle',{stageId:5})}")
        pg.wait_for_function("(()=>{const b=%s; return !!(b&&b.stage&&b.cameras.main.alpha>0.99&&!b.load.isLoading())})()" % B, timeout=90000); pg.wait_for_timeout(4000)
        pg.evaluate("()=>{const b=%s; b.startNextWave(); window.__k=0; b.events.on('update',()=>window.__k++); window.__t0=[performance.now(), b.time.now]}" % B)
        pg.wait_for_timeout(20000)
        r = pg.evaluate("()=>{const b=%s; const d=(performance.now()-__t0[0])/1000; const es=(b.enemies||[]).filter(e=>e&&e.alive!==false); const yol=es.map(e=>e.dist??e.s??e.progress??e.traveled??0); return {sure:d, fps:__k/d, oyun:(b.time.now-__t0[1])/1000, dusman:es.length, yol:yol.length?Math.max(...yol):0, kale:b.castleHp, anahtar:es[0]?Object.keys(es[0]).filter(k=>typeof es[0][k]==='number').slice(0,30):[]}}" % B)
        r['hata'] = hata[:3]; sonuc[hz] = r; print(hz, r, flush=True); ctx.close()
    br.close()
srv.shutdown()
ref = sonuc[60]
fark = {h: {k: round(abs(r[k] - ref[k]) / ref[k], 3) for k in ('yol',) if ref[k]} for h, r in sonuc.items()}
gecti = all(v <= 0.08 for f in fark.values() for v in f.values()) and bool(ref['yol']) and not any(r['hata'] for r in sonuc.values())
json.dump({'sonuc': sonuc, 'fark': fark, 'gecti': gecti, 'ekranlar': ['savas'] if ref['yol'] else []}, open(os.path.join(K.KOK, 'notlar', 'inceleme', 'gecit', 'hz.json'), 'w'), indent=1)
print('fark', fark, 'GECTI' if gecti else 'KALDI')
