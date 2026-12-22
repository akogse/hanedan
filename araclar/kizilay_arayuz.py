"""N156: Kizil Ay arayuz yuzeylerinin OYUN ICI goruntuleri (headless; kozmetik modulu yalniz test icin acilir).
 - ana menu: arma isim plakasinda (OYUN KANCASI: oyun.js anaBilgi)       - zafer: zafer tepeligi (OYUN KANCASI: oyun.js endSequence)
 - magaza vitrin karti: mevcut harita sahnesindeki magaza penceresinin ustune test duzeneginin cizdigi kart (magaza arayuzu henuz yok)
 - tac giyme akisi: kizilay_tac_giyme.mp4 sayfa uzerinde, Kozmetik.toren adimlariyla (akis arayuzu henuz yok)
Cikti: <klasor>/*.png (tam boy). Kullanim: python -E -P araclar/kizilay_arayuz.py [klasor]"""
import json, os, sys, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); argv = sys.argv; sys.argv = ['x']
import kalite_gecidi as K
from playwright.sync_api import sync_playwright
CIKTI = argv[1] if len(argv) > 1 else os.path.join(K.KOK, 'notlar', 'inceleme', 'kizilay_ham_goruntu')
os.makedirs(CIKTI, exist_ok=True)
KOZ_JS = open(os.path.join(K.KOK, 'kaynak', 'kozmetik.js'), encoding='utf-8').read().replace('var Kozmetik =', 'window.Kozmetik =', 1)
srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
KAYIT = json.load(open(os.path.join(K.KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
YUVALAR = ['kale', 'kule_archer', 'kule_barracks', 'kule_fire', 'kule_frost', 'kule_ballista', 'kule_storm', 'sancak', 'arma', 'zafer']
KOZ_KAYIT = {'alinan': ['efsane_kizil_ay'], 'secili': {y: y + '_kizil_ay' for y in YUVALAR}, 'tac': []}
CARD = """async () => {
  const g = window.__game, s = g.scene.getScene('Map'), K = window.Kozmetik, u = K.bul('efsane_kizil_ay'), W = g.scale.width, H = g.scale.height;
  await new Promise(r => { if (s.textures.exists('vitrin_kizilay')) r(); else { s.load.image('vitrin_kizilay', KOZMETIK_DOSYA['vitrin_kizilay.webp'][0]); s.load.once('complete', r); s.load.start(); } });
  const cw = Math.min(W * 0.42, 880), ch = H * 0.92, cx = W / 2, cy = H / 2;
  s.add.rectangle(W / 2, H / 2, W, H, 0x000000, 0.78).setDepth(99980);
  const kart = us(s, cw, ch); kart.setPosition(cx, cy).setDepth(99990);
  const im = s.add.image(cx, cy - ch / 2 + 40, 'vitrin_kizilay').setOrigin(0.5, 0).setDepth(99991);
  const k = (cw - 84) / im.width; im.setScale(k);
  const ad = s.add.text(cx, im.y + im.displayHeight + 14, 'Kızıl Ay — Efsane Seti', { fontFamily: D, fontStyle: '700', fontSize: '46px', color: '#f4dc90' }).setOrigin(0.5, 0).setDepth(99992).setShadow(0, 3, '#000', 6, false, true);
  const ac = s.add.text(cx, ad.y + 56, 'Kale, 6 kule, sancak, arma ve zafer tepeliği; canlı hale ve ateş vuruşu', { fontFamily: D, fontSize: '30px', color: '#e9e1cc', align: 'center', wordWrap: { width: cw - 120 } }).setOrigin(0.5, 0).setDepth(99992);
  const dg = s.add.image(cx, 0, 'dg_ana').setDepth(99992); dg.setScale((cw * 0.66) / dg.width); dg.y = cy + ch / 2 - 64 - dg.displayHeight / 2;  // N171: düğme kartın iç dikdörtgeninde
  const fy = s.add.text(cx, dg.y - 2, 'Satın Al · ' + fiyat('p3'), { fontFamily: D, fontStyle: '800', fontSize: '29px', color: '#fbe3a6' }).setOrigin(0.5).setDepth(99993).setStroke('#3a2206', 5);
  return [W, H, cw, ch];
}"""
with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
    for ad, koz in (('kapali', False), ('acik', True)):
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=2, service_workers='block'); pg = ctx.new_page(); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
        sv = dict(KAYIT, lang='tr')
        if koz: sv['kozmetik'] = KOZ_KAYIT
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(sv)))
        if koz: pg.add_init_script(KOZ_JS + '\nKozmetik.ACIK = true;')
        pg.goto(URL)
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        pg.wait_for_timeout(5000)
        pg.locator('canvas').first.screenshot(path=os.path.join(CIKTI, f'ana_{ad}.png'))
        print(ad, 'ana', pg.evaluate("()=>[...window.__game.textures.getTextureKeys()].filter(k=>/kizilay/.test(k))"), flush=True)
        # zafer
        pg.evaluate("()=>{const s=P(); s.snapshot=null; s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); s.rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:5});}")
        pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()", timeout=90000); pg.wait_for_timeout(3000)
        pg.evaluate("()=>{const h=window.__game.scene.getScene('Hud'), b=window.__game.scene.getScene('Battle'); h.tut=null; b.ended=true; h.endSequence({victory:true,stars:3,hpPct:100,stageId:5,rapor:{puan:999999,yeni:true,zMax:999}})}")
        pg.wait_for_timeout(9000); pg.locator('canvas').first.screenshot(path=os.path.join(CIKTI, f'zafer_{ad}.png'))
        # magaza vitrin karti (yalniz kozmetikli kosuda kart; kapali kosuda yalniz mevcut magaza)
        pg.evaluate("()=>{const g=window.__game; window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Map');}")
        pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000); pg.wait_for_timeout(5000)
        if koz:
            pg.evaluate("()=>{const s=window.__game.scene.getScene('Map'); if (typeof USTKAT !== 'undefined') USTKAT.splice(0).forEach(u => u.acik() && u.kapat()); s.closeModal(); s.magaza('hazine')}"); pg.wait_for_timeout(3500)
            print('kart', pg.evaluate(CARD), flush=True); pg.wait_for_timeout(1200)
            pg.locator('canvas').first.screenshot(path=os.path.join(CIKTI, 'magaza_acik.png'))
            # tac giyme: video + Kozmetik.toren adimlari (tam sayfa ustunde)
            tr = pg.evaluate("()=>{const t=Kozmetik.toren(P(),'efsane_kizil_ay','tr','aldric'); return t&&{adimlar:t.adimlar,replik:t.replik,sure:t.sureMs}}"); print('toren', tr, flush=True)
            r = pg.evaluate("()=>{const c=document.querySelector('canvas').getBoundingClientRect(); return [c.x,c.y,c.width,c.height]}")
            pg.evaluate("""([r, url, replik])=>{const v=document.createElement('video'); v.id='tacv'; v.src=url; v.muted=true; v.playsInline=true; v.preload='auto';
              Object.assign(v.style,{position:'fixed',left:r[0]+'px',top:r[1]+'px',width:r[2]+'px',height:r[3]+'px',objectFit:'cover',zIndex:99999,background:'#000'}); document.body.appendChild(v);
              const d=document.createElement('div'); d.id='tacr'; d.textContent=replik; Object.assign(d.style,{position:'fixed',left:r[0]+'px',width:r[2]+'px',top:(r[1]+r[3]*0.78)+'px',textAlign:'center',zIndex:100001,color:'#fbe3a6',font:'700 '+Math.round(r[3]*0.07)+'px \\'Crimson Text\\', Georgia, serif',textShadow:'0 2px 8px #000, 0 0 4px #000',opacity:0}); document.body.appendChild(d);}""", [r, '/assets/kozmetik/kizilay_tac_giyme.mp4', tr['replik']])
            pg.evaluate("""([r, kale, arma])=>{ const mk=(id,src,st)=>{const i=document.createElement('img'); i.id=id; i.src=src; Object.assign(i.style,{position:'fixed',zIndex:100000,opacity:0,transformOrigin:'50% 100%'},st); document.body.appendChild(i); return i};
              mk('tack', kale, {left:(r[0]+r[2]*0.28)+'px', top:(r[1]+r[3]*0.12)+'px', width:(r[2]*0.44)+'px'});
              mk('tacm', arma, {left:(r[0]+r[2]*0.43)+'px', top:(r[1]+r[3]*0.50)+'px', width:(r[2]*0.14)+'px', filter:'drop-shadow(0 4px 10px #000)'}); }""", [r, '/assets/kozmetik/kale_kizilay.webp', '/assets/kozmetik/arma_kizilay.webp'])
            pg.wait_for_function("document.getElementById('tacv').readyState>=3", timeout=30000)
            for i, tm in enumerate((0.5, 1.6, 2.8, 3.8)):
                pg.evaluate("""async (t)=>{const v=document.getElementById('tacv'); v.pause(); await new Promise(r=>{v.onseeked=r; v.currentTime=t}); document.getElementById('tacr').style.opacity = t>3.1 ? 1 : 0;
                const k=document.getElementById('tack'), m=document.getElementById('tacm'); // adimlar: perde 0-0.9, iner 0.9-2.4, muhur 2.4-3.1, replik 3.1-4.6
                const f=Math.min(1,Math.max(0,(t-0.9)/1.5)); k.style.opacity = t<0.9?0:Math.min(1,f*2); k.style.transform='translateY('+((1-f)*-120)+'px)';
                m.style.opacity = t>=2.4 ? 1 : 0; m.style.transform = 'scale('+(t>=2.4&&t<2.9?1.35:1)+')'; }""", tm)
                pg.wait_for_timeout(500); pg.screenshot(path=os.path.join(CIKTI, f'tac_{i}.png'), clip={'x': r[0], 'y': r[1], 'width': r[2], 'height': r[3]})
        print(ad, 'hata', hata[:4], flush=True); ctx.close()
    br.close()
srv.shutdown()
