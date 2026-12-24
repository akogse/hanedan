# N110 / T3 + T8: kalite geçidinin açamadığı AKIŞLAR için kare izci: açılış, bilgi, kimlik, krallık adı, kahraman seçimi,
# perde kartı, ilk konuşma, harita sürükleme / uzaklaştırma, dalga çalışırken savaş (normal, boss, sonsuz). Sonuç: gecit/akis_perf.json
import sys, os, json, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); argv = sys.argv; sys.argv = ['x']
import kalite_gecidi as K, ek_denetim as E
from playwright.sync_api import sync_playwright
srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
SONUC = {}
SURUKLE = """async ([x0,y0,x1,y1,ms])=>{ const c=document.querySelector('canvas'); const ev=(t,x,y,hedef)=>hedef.dispatchEvent(new MouseEvent(t,{clientX:x,clientY:y,bubbles:true,button:0,buttons:t==='mouseup'?0:1}));
  ev('mousedown',x0,y0,c); const t0=performance.now(); await new Promise(r=>{const f=(t)=>{const k=Math.min(1,(t-t0)/ms); ev('mousemove',x0+(x1-x0)*k,y0+(y1-y0)*k,window); if(k<1) requestAnimationFrame(f); else r()}; requestAnimationFrame(f)}); ev('mouseup',x1,y1,window)}"""
def kaydet(ad, pg, hata, dil, sure=(1500, 2000), hazir=False):
    r = E.perf_olc(pg, *sure, hazir=hazir)
    panel = pg.evaluate("()=>[...document.querySelectorAll('div')].filter(d=>d.textContent.startsWith('HATA #')).length")
    if hata or panel: r['T8'].append('sayfa hatası %s panel %d' % (hata[:1], panel))
    hata.clear(); SONUC.setdefault(ad, {})[dil] = r; print(dil, ad, r['T3'], r['T8'], r['olcum'], flush=True)
def yeni(br, dil, temiz=True, dokunmatik=False):
    ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block', has_touch=dokunmatik); pg = ctx.new_page(); hata = []
    pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
    pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;%slocalStorage.setItem('hk-dil','%s')}" % ('localStorage.clear();' if temiz else '', dil))
    pg.goto(URL); return ctx, pg, hata
def hazir(pg):
    pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=120000)
    pg.wait_for_function("!window.__game.scene.isActive('Arka')", timeout=180000)
with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
    for dil in ('tr', 'en'):
        # -- giriş akışı (temiz kayıt)
        ctx, pg, hata = yeni(br, dil); hazir(pg); pg.wait_for_timeout(2500); kaydet('acilis', pg, hata, dil)
        pg.mouse.click(897, 372); pg.wait_for_timeout(800); kaydet('acilis_bilgi', pg, hata, dil); pg.evaluate("()=>window.geriTusu()"); pg.wait_for_timeout(600)
        # G1: BAŞLA doğrudan ilk savaşa götürür (kimlik/ad/kahraman ilk zaferden sonra)
        pg.mouse.click(466, 380); pg.wait_for_timeout(5500); kaydet('perde_karti', pg, hata, dil, (1000, 1500))
        pg.wait_for_timeout(3000); kaydet('ilk_konusma', pg, hata, dil)
        pg.mouse.click(466, 300); pg.wait_for_timeout(2000); kaydet('ilk_konusma_2', pg, hata, dil)
        for i in range(4): pg.mouse.click(466, 300); pg.wait_for_timeout(900)
        pg.wait_for_timeout(2500); kaydet('ilk_savas_rehber', pg, hata, dil)
        ctx.close()
        # -- ilk zaferden sonra: kimlik, krallık adı, kahraman seçimi (1. bölüm kazanılmış, kimlik yok)
        ctx, pg, hata = yeni(br, dil); hazir(pg)
        pg.evaluate("()=>{P().bestStars[1]=3; j(); window.__game.scene.getScene('Opening').scene.start('Intro')}"); pg.wait_for_timeout(4500); kaydet('kimlik', pg, hata, dil)
        pg.mouse.click(240, 250); pg.wait_for_timeout(1200); pg.mouse.click(466, 398); pg.wait_for_timeout(4000); kaydet('kralik_adi', pg, hata, dil)
        pg.mouse.click(466, 394); pg.wait_for_timeout(4000); kaydet('kahraman_secimi', pg, hata, dil)
        pg.mouse.click(190, 250); pg.wait_for_timeout(1200); kaydet('kahraman_secili', pg, hata, dil)
        ctx.close()
        # -- savaş: dalga çalışırken
        for ad, sid, mod in (('savas_dalga_1', 1, None), ('savas_dalga_5', 5, None), ('savas_boss_16', 16, None), ('savas_sonsuz', 99, 'endless')):
            ctx, pg, hata = yeni(br, dil); hazir(pg)
            pg.evaluate("""([sid,mod])=>{const t=P(); t.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); t.hyGor=new Proxy({},{get:()=>true,set:()=>true}); t.perdeGor=new Proxy({},{get:()=>true,set:()=>true}); t.seenTowers=Object.keys(oe); t.seenEnemies=Object.keys(Te); t.rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; t.bestStars[Math.max(1,sid-1)]=3; const g=window.__game; g.scene.getScenes(true).forEach(s=>s.scene.key!=='Arka'&&g.scene.stop(s.scene.key)); g.scene.start('Battle',mod?{stageId:sid,mod}:{stageId:sid})}""", [sid, mod])
            pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.cameras.main.alpha>0.99&&!b.load.isLoading())})()", timeout=90000); pg.wait_for_timeout(3000)
            pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.castleHp=99999; b.startNextWave()}"); pg.wait_for_timeout(6000)
            for k in range(3):
                pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.castleHp=99999; if(!b.waveActive&&b.startNextWave) b.startNextWave()}")
                kaydet(ad + ('' if k == 0 else '_%d' % (k + 1)), pg, hata, dil, (2500, 3000)); pg.wait_for_timeout(3000)
            ctx.close()
        # -- harita: sürükleme ve uzaklaştırma
        ctx, pg, hata = yeni(br, dil, dokunmatik=True); hazir(pg)
        pg.evaluate("()=>{const t=P(); t.rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; window.takvimHazir=()=>false; t.bestStars[1]=3; t.bestStars[2]=3; t.bestStars[3]=3; const g=window.__game; g.scene.getScenes(true).forEach(s=>s.scene.key!=='Arka'&&g.scene.stop(s.scene.key)); g.scene.start('Map')}")
        pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000); pg.wait_for_timeout(5000)
        pg.evaluate("()=>window.__game.scene.getScene('Map').closeModal()"); pg.wait_for_timeout(1500)
        kaydet('harita_bosta', pg, hata, dil)
        CAM = "()=>{const m=window.__game.scene.getScene('Map'); const c=m.cameras.main; return [Math.round(c.scrollX),Math.round(c.scrollY),+c.zoom.toFixed(3),Math.round(m.world?.x??0),Math.round(m.world?.y??0),+(m.world?.scale??1).toFixed(3),+(m.zum??1).toFixed(3)]}"
        cam0 = pg.evaluate(CAM)
        E.perf_baslat(pg, 300, 3500)
        mid = None
        def surukle(x0, y0, dx, dy):
            pg.mouse.move(x0, y0); pg.mouse.down(); pg.wait_for_timeout(50)
            for k in range(1, 21): pg.mouse.move(x0 + dx * k / 20, y0 + dy * k / 20); pg.wait_for_timeout(16)
            pg.mouse.up(); pg.wait_for_timeout(200)
        for i in range(5):
            surukle(700, 200, -240, 40)
            if i == 0: mid = pg.evaluate(CAM)
            surukle(300, 240, 240, -40)
        kaydet('harita_surukle', pg, hata, dil, hazir=True)
        if cam0 == mid: SONUC['harita_surukle'][dil]['T3'].append('sürükleme haritayı oynatmadı: ölçüm geçersiz %s' % cam0)
        print(dil, 'kamera', cam0, mid, flush=True)
        pg.evaluate("()=>{const m=window.__game.scene.getScene('Map'); window.__w=(async()=>{for(let i=0;i<8;i++){m.input.emit('wheel',m.input.activePointer,[],0,i<4?240:-240,0); await new Promise(r=>setTimeout(r,250))}})()}")
        pg.wait_for_timeout(300); cam2 = pg.evaluate(CAM)
        kaydet('harita_uzaklas', pg, hata, dil, (500, 2500))
        if cam2 == cam0: SONUC['harita_uzaklas'][dil]['T3'].append('tekerlek uzaklaştırmadı: ölçüm geçersiz %s' % cam2)
        print(dil, 'kamera uzak', cam0, cam2, flush=True)
        # iki parmakla uzaklaştırma / yakınlaştırma (gerçek dokunma olayları, CDP)
        cdp = ctx.new_cdp_session(pg)
        def dok(tur, pts): cdp.send('Input.dispatchTouchEvent', {'type': tur, 'touchPoints': [{'x': x, 'y': y, 'id': i} for i, (x, y) in enumerate(pts)]})
        pz0 = pg.evaluate(CAM)
        E.perf_baslat(pg, 300, 3000)
        dok('touchStart', [(406, 215), (526, 215)]); pg.wait_for_timeout(50)
        for k in range(1, 21): d = 60 + 70 * k / 20; dok('touchMove', [(466 - d, 215), (466 + d, 215)]); pg.wait_for_timeout(16)
        pzmid = pg.evaluate(CAM)
        for k in range(1, 21): d = 130 - 100 * k / 20; dok('touchMove', [(466 - d, 215), (466 + d, 215)]); pg.wait_for_timeout(16)
        dok('touchEnd', []); pg.wait_for_timeout(600)
        kaydet('harita_pinch', pg, hata, dil, hazir=True)
        if pz0 == pzmid: SONUC['harita_pinch'][dil]['T3'].append('iki parmak hareketi haritayı değiştirmedi: ölçüm geçersiz %s' % pz0)
        print(dil, 'pinch', pz0, pzmid, flush=True)
        ctx.close()
    br.close()
srv.shutdown()
json.dump(SONUC, open(os.path.join(K.KOK, 'notlar', 'inceleme', 'gecit', 'akis_perf.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
bul = [(a, d, r['T3'] + r['T8']) for a, v in SONUC.items() for d, r in v.items() if r['T3'] or r['T8']]
print('BULGU', len(bul)); [print(b) for b in bul]
