# T25: oyun mantığı değişmezleri. Gerçek savaşlar 3x hızda oynanır (hile yok: kale canı doğal), her 400 ms'de örneklenir:
# altın/can sonlu ve negatif değil, can azami değeri aşmıyor, düşman konumu/canı sonlu, düşman sayısı makul, oyun bitiyor (zafer ya da yenilgi) ve tam bir kez.
import sys, os, json, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = ['x']
import kalite_gecidi as K
from playwright.sync_api import sync_playwright
BOLUMLER = [int(x) for x in os.environ.get('BOLUM', '1,3,5,9,16,24,32').split(',')]; LIMIT = int(os.environ.get('LIMIT', '200'))
srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
KUR = """()=>{const b=window.__game.scene.getScene('Battle'); const t=Object.keys(oe).filter(k=>oe[k]&&oe[k].levels&&!oe[k].gizli); for(let i=0;i<b.stage.buildSpots.length;i++){ if(!b.towers[i]) b.build(i,t[i%Math.min(4,t.length)]); } }"""
OR = """()=>{const g=window.__game,b=g.scene.getScene('Battle'),h=g.scene.getScene('Hud'); if(!b||!b.stage) return null; const es=(b.enemies||[]).filter(e=>e.alive);
 const kotu=es.filter(e=>!isFinite(e.x)||!isFinite(e.y)||!isFinite(e.hp)||e.hp<=0&&e.alive&&!e.dying&&!e.olu).length;
 return {gold:b.gold, hp:b.castleHp, max:(b.maxCastleHp??b.castleMax), dusman:es.length, kotu, ended:!!b.ended, dalga:b.waves?.index, bitis:window.__bitis||0, kule:b.towers.filter(Boolean).length, t:b.time.now}}"""
sorun = []; ham = {}
with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
    for sid in BOLUMLER:
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); pg = ctx.new_page(); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)[:150]))
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.clear();localStorage.setItem('hk-dil','tr')}")
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=120000)
        pg.wait_for_function("!window.__game.scene.isActive('Arka')", timeout=180000)
        pg.evaluate("""(sid)=>{const t=P(); t.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); t.hyGor=new Proxy({},{get:()=>true,set:()=>true}); t.perdeGor=new Proxy({},{get:()=>true,set:()=>true}); t.seenTowers=Object.keys(oe); t.seenEnemies=Object.keys(Te); t.rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; for(let i=1;i<sid;i++) t.bestStars[i]=3; const g=window.__game; g.scene.getScenes(true).forEach(s=>s.scene.key!=='Arka'&&g.scene.stop(s.scene.key)); g.scene.start('Battle',{stageId:sid})}""", sid)
        pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.cameras.main.alpha>0.99&&!b.load.isLoading())})()", timeout=90000); pg.wait_for_timeout(3500)
        pg.evaluate("()=>{window.__bitis=0; const h=window.__game.scene.getScene('Hud'); const e=h.endSequence.bind(h); h.endSequence=function(...a){window.__bitis++; window.__son=a[0]; return e(...a)}; const b=window.__game.scene.getScene('Battle'); b.setSpeed?(b.setSpeed(3)):(b.speed=3); b.startNextWave()}")
        S = []; bas = 0; ok = False
        for i in range(int(LIMIT * 2.5)):
            pg.wait_for_timeout(400)
            if i % 5 == 0: pg.evaluate(KUR)
            o = pg.evaluate(OR)
            if not o: continue
            S.append(o)
            if o['gold'] < 0 or not isinstance(o['gold'], (int, float)) or o['gold'] != o['gold']: sorun.append('bölüm %d: altın geçersiz %s' % (sid, o['gold'])); break
            if o['hp'] != o['hp'] or o['hp'] > o['max'] + 0.01: sorun.append('bölüm %d: kale canı %s azami %s' % (sid, o['hp'], o['max'])); break
            if o['kotu']: sorun.append('bölüm %d: %d düşmanın konumu/canı geçersiz' % (sid, o['kotu'])); break
            if o['dusman'] > 250: sorun.append('bölüm %d: düşman sayısı %d' % (sid, o['dusman'])); break
            if o['ended']: ok = True; pg.wait_for_timeout(1500); break
        son = pg.evaluate(OR); ham[sid] = {'bitti': ok, 'sure': round((son['t'] if son else 0) / 1000), 'bitis_sayisi': son and son['bitis'], 'dalga': son and son['dalga'], 'kale': son and son['hp'], 'sonuc': pg.evaluate("()=>window.__son&&{v:window.__son.victory,y:window.__son.stars,p:window.__son.hpPct}")}
        print(sid, ham[sid], flush=True)
        if not ok and not any(('bölüm %d' % sid) in x for x in sorun): sorun.append('bölüm %d: %d sn içinde bitmedi (dalga %s, düşman %s)' % (sid, LIMIT, ham[sid]['dalga'], S[-1]['dusman'] if S else '?'))
        if ok and ham[sid]['bitis_sayisi'] != 1: sorun.append('bölüm %d: endSequence %s kez çağrıldı' % (sid, ham[sid]['bitis_sayisi']))
        if hata or pg.evaluate("()=>[...document.querySelectorAll('div')].filter(d=>d.textContent.startsWith('HATA #')).length"): sorun.append('bölüm %d: hata %s' % (sid, hata[:1]))
        ctx.close()
    br.close()
srv.shutdown()
json.dump({'ham': ham, 'sorun': sorun}, open(os.path.join(K.KOK, 'notlar', 'inceleme', 'gecit', 'oyun_mantigi.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('GECTI' if not sorun else 'KALDI'); [print(' -', s) for s in sorun]
