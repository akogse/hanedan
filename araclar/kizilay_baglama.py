"""N156: Kizil Ay gorsellerinin OYUN ICI baglanti testi (headless, kozmetik modulu test icin acilir; oyuncuya KAPALI kalir).
Ayni bolum (varsayilan 5), kale + 6 kule (3 seviye karisik), kozmetiksiz / kozmetikli: tam boy goruntu + kare olcumu.
Kullanim: python -E -P araclar/kizilay_baglama.py [bolum] [cikti_klasoru]   (PERF=1: ek kare olcumu)
Cikti: <klasor>/savas_{acik,kapali}.png (tam boy), hata sayaci, PERF sonuclari."""
import json, os, sys, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); argv = sys.argv; sys.argv = ['x']
import kalite_gecidi as K, ek_denetim as E
from playwright.sync_api import sync_playwright
BOLUM = int(argv[1]) if len(argv) > 1 else 5
CIKTI = argv[2] if len(argv) > 2 else os.path.join(K.KOK, 'notlar', 'inceleme', 'kizilay_ham_goruntu')
os.makedirs(CIKTI, exist_ok=True)
PERF = os.environ.get('PERF') == '1'
KOZ_JS = open(os.path.join(K.KOK, 'kaynak', 'kozmetik.js'), encoding='utf-8').read().replace('var Kozmetik =', 'window.Kozmetik =', 1)  # init betigi islev icinde calisir: global yap
srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
KAYIT = json.load(open(os.path.join(K.KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
TURLER = ['archer', 'barracks', 'fire', 'frost', 'ballista', 'storm']
SEVIYE = [1, 2, 3, 1, 2, 3]

def oyna(br, koz, ad):
    ctx = br.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=2, service_workers='block'); pg = ctx.new_page(); hata = []
    pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
    pg.on('requestfailed', lambda r: hata.append('istek:' + r.url[:120]))
    pg.on('console', lambda m: hata.append('console:' + m.text[:160]) if m.type == 'error' else None)
    sv = dict(KAYIT, lang='tr')
    pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(sv)))
    if koz: pg.add_init_script(KOZ_JS + '\nKozmetik.ACIK = true;')   # modul oyuna gomulu degil: yalniz test duzeneginde
    pg.goto(URL)
    pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
    pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
    if koz:
        pg.evaluate("()=>{Kozmetik.satinAlindi(P(),'efsane_kizil_ay'); Kozmetik.setKusan(P(),'kizil_ay'); j()}")
        print(ad, 'gorunum', pg.evaluate("()=>JSON.stringify(Kozmetik.gorunum(P()))"), 'nisan', pg.evaluate("()=>Kozmetik.nisanlar(P())"), flush=True)
    pg.evaluate("(sid)=>{const s=P(); s.snapshot=null; s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); s.rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; INSA_SURE.kur=0;INSA_SURE.yuk2=0;INSA_SURE.yuk3=0; const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}", BOLUM)
    pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()", timeout=90000); pg.wait_for_timeout(3000)
    # kale kapisina en yakin 6 yuva
    bilgi = pg.evaluate("""([T,S])=>{const b=window.__game.scene.getScene('Battle'); b.gold=999999; const k=b.castle; const sp=b.stage.buildSpots.map((s,i)=>({i,d:Math.hypot(s.x-k.x,s.y-k.y)})).sort((a,c)=>a.d-c.d).slice(0,6);
      sp.forEach((o,n)=>{ const t=b.placeTower(o.i,T[n],1); for(let l=1;l<S[n];l++){ t.level=l+1; } t.applyArt(); });
      return {yuvalar:sp.map(o=>o.i), koz: !!b.kozPl, kale: b.kozPl&&b.kozPl.kale, hale: b.kozPl&&b.kozPl.hale, isabet: b.kozPl&&b.kozPl.isabet}}""", [TURLER, SEVIYE])
    print(ad, bilgi, flush=True)
    pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !b.load.isLoading()})()", timeout=60000); pg.wait_for_timeout(2500)
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.towers.filter(Boolean).forEach(t=>t.applyArt())}"); pg.wait_for_timeout(2500)
    anah = pg.evaluate("()=>window.__game.scene.getScene('Battle').towers.filter(Boolean).map(t=>t.sprite.texture.key)")
    print(ad, 'kule dokulari', anah, flush=True)
    pg.locator('canvas').first.screenshot(path=os.path.join(CIKTI, f'savas_{ad}.png'))
    out = {'dokular': anah, 'bilgi': bilgi}
    out['namlu'] = pg.evaluate("()=>window.__game.scene.getScene('Battle').towers.filter(Boolean).map(t=>{const n=t.namlu({x:t.x+100,y:t.y}); return [t.def.id,t.level,+n.x.toFixed(2),+n.y.toFixed(2)]})")
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); window.__isabet=0; window.__ates=0; const f=b.fx.efx.bind(b.fx); b.fx.efx=(k,...a)=>{ if(/_isabet$/.test(k)) window.__isabet++; return f(k,...a)}; window.__mermi=0; const fe=Me.prototype.finish; Me.prototype.finish=function(...a){window.__mermi++; return fe.apply(this,a)}; }")
    if PERF:
        pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.castleHp=b.castleMax; b.setSpeed(2); b.startNextWave(); }")
        try: pg.wait_for_function('window.__mermi>4', timeout=90000)
        except Exception: print(ad, 'UYARI: kuleler 90 sn icinde atis yapmadi')
        pg.wait_for_timeout(1500)
        # kare olcumu: 3 tur, kule atesi suren dalgada; 4x CPU kisitlamasi + 2x oyun hizi (kotu durum)
        pg.evaluate("()=>window.__game.scene.getScene('Battle').setSpeed(2)"); ctx.new_cdp_session(pg).send('Emulation.setCPUThrottlingRate', {'rate': 4})
        print(ad, 'teshis', pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); return {dusman:b.enemies.length, dalga:b.waveIndex??b.wave, kule:b.towers.filter(Boolean).map(t=>[t.def.id,t.level,+(t.cd||0).toFixed(2),t.insaT,t.attacking,Math.round(t.range)])}}"), flush=True)
        tur = []
        for i in range(3):
            pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.castleHp=b.castleMax; if(!b.waveActive&&b.startNextWave) b.startNextWave()}")
            tur.append(E.perf_olc(pg, 4000, 100)['olcum'])
        out['isabet_cagri'] = pg.evaluate('()=>window.__isabet'); out['oldurulen'] = pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); return b.killed ?? b.kills ?? b.stats?.kills ?? null}"); out['mermi'] = pg.evaluate('()=>window.__mermi'); print(ad, 'mermi', out['mermi'], 'isabet cagri', out['isabet_cagri'], 'olum', out['oldurulen'], flush=True)
        out['perf'] = tur; print(ad, 'PERF', tur, flush=True)
        pg.locator('canvas').first.screenshot(path=os.path.join(CIKTI, f'savas_{ad}_dalga.png'))
    panel = pg.evaluate("()=>(document.body.innerText.match(/HATA #\\d+[^\\n]*/g)||[]).slice(0,3)")
    out['hata'] = hata[:6]; out['hata_panel'] = panel; print(ad, 'hata', hata[:4], 'panel', panel, flush=True)
    ctx.close(); return out

with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
    s = {ad: oyna(br, koz, ad) for ad, koz in (('kapali', False), ('acik', True))}
    br.close()
fark = [(a, b) for a, b in zip(s['kapali']['namlu'], s['acik']['namlu']) if a != b]
print('NAMLU kapali/acik farki (hareketli sayfa inince varsayilan kule ~%14 yukselir; kozmetik durağan-resim formulunu kullanir, gerileme t_kozmetik_guc icin):', fark or 'yok')
json.dump(s, open(os.path.join(CIKTI, 'sonuc.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
srv.shutdown()
