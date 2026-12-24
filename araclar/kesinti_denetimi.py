# T14: kesintiler. Savaşta sayfa dondurulur (ekran kilidi / uygulama değiştirme benzeri), 20 sn sonra geri gelir;
# oyun zamanı sıçramamalı, düşman yolu ve kale canı bir kareyle "cezalandırılmamalı", hata ve takılma olmamalı.
import sys, os, json, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); argv = sys.argv; sys.argv = ['x']
import kalite_gecidi as K
from playwright.sync_api import sync_playwright
srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
DUR = """()=>{const b=window.__game.scene.getScene('Battle'), h=window.__game.scene.getScene('Hud'); const es=(b.enemies||[]).filter(e=>e.alive); return {t:+(b.time.now/1000).toFixed(2), dalga:b.waves?.index, kale:b.castleHp, dusman:es.length, yol:+Math.max(0,...es.map(e=>e.dist)).toFixed(0), toplamYol:+es.reduce((a,e)=>a+e.dist,0).toFixed(0), altin:b.gold, duraklat:!!b.paused, modal:!!h.modalOpen, ses:window.__game.sound.context?.state}}"""
sorunlar = []; ham = {}
def kur(br):
    ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); pg = ctx.new_page(); hata = []
    pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
    pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.clear();localStorage.setItem('hk-dil','tr')}")
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
    pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=120000)
    pg.wait_for_function("!window.__game.scene.isActive('Arka')", timeout=180000)
    pg.evaluate("""()=>{const t=P(); t.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); t.hyGor=new Proxy({},{get:()=>true,set:()=>true}); t.perdeGor=new Proxy({},{get:()=>true,set:()=>true}); t.seenTowers=Object.keys(oe); t.seenEnemies=Object.keys(Te); t.rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; t.bestStars[4]=3; const g=window.__game; g.scene.getScenes(true).forEach(s=>s.scene.key!=='Arka'&&g.scene.stop(s.scene.key)); g.scene.start('Battle',{stageId:5})}""")
    pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.cameras.main.alpha>0.99&&!b.load.isLoading())})()", timeout=90000); pg.wait_for_timeout(3000)
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.castleHp=99; b.startNextWave()}"); pg.wait_for_timeout(8000)
    return ctx, pg, hata
with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
    # 1) sayfa dondurma (kilit ekranı / uygulama değiştirme)
    for ad, bek in (('dondur_5sn', 5), ('dondur_20sn', 20)):
        ctx, pg, hata = kur(br); cdp = ctx.new_cdp_session(pg)
        a = pg.evaluate(DUR); pg.evaluate('(ms)=>{const t=performance.now(); while(performance.now()-t<ms){}}', bek * 1000)  # ana iş parçacığı gerçekten durur (ekran kilidi / sistem askıya alma gibi)
        pg.wait_for_timeout(300); b0 = pg.evaluate(DUR); pg.wait_for_timeout(2000); b = pg.evaluate(DUR)
        ham[ad] = {'once': a, 'hemen': b0, 'sonra': b, 'hata': hata[:2]}; print(ad, ham[ad], flush=True)
        adim = b0['toplamYol'] - a['toplamYol']
        if b0['dalga'] != a['dalga'] or b0['dusman'] > a['dusman'] + 1: sorunlar.append('%s: kesinti sırasında yeni dalga/düşman üretildi (dalga %s->%s)' % (ad, a['dalga'], b0['dalga']))
        if adim > 5 * 60: sorunlar.append('%s: kesintiden dönüşte düşmanlar %d px ilerledi' % (ad, adim))
        if b['t'] - b0['t'] < 1.0: sorunlar.append('%s: geri dönüşte oyun ilerlemiyor' % ad)
        if a['kale'] - b['kale'] > 10: sorunlar.append('%s: kesinti sırasında kale %d can kaybetti' % (ad, a['kale'] - b['kale']))
        if hata: sorunlar.append('%s: hata %s' % (ad, hata[:1]))
        ctx.close()
    # 2) sahte gizlenme olayı (ön/arka plan) ve odak kaybı
    ctx, pg, hata = kur(br); a = pg.evaluate(DUR)
    pg.evaluate("()=>{Object.defineProperty(document,'hidden',{get:()=>true,configurable:true}); Object.defineProperty(document,'visibilityState',{get:()=>'hidden',configurable:true}); document.dispatchEvent(new Event('visibilitychange')); window.dispatchEvent(new Event('blur'))}")
    pg.wait_for_timeout(1500); g1 = pg.evaluate(DUR)
    pg.evaluate("()=>{Object.defineProperty(document,'hidden',{get:()=>false,configurable:true}); Object.defineProperty(document,'visibilityState',{get:()=>'visible',configurable:true}); document.dispatchEvent(new Event('visibilitychange')); window.dispatchEvent(new Event('focus'))}")
    pg.wait_for_timeout(3000); g2 = pg.evaluate(DUR); ham['gizle'] = {'once': a, 'gizli': g1, 'sonra': g2}; print('gizle', ham['gizle'], flush=True)
    if not (g1['duraklat'] or g1['modal']): sorunlar.append('arka plana alınınca savaş duraklamadı')
    if g1['modal'] and not g2['modal'] and not g2['duraklat'] is False: pass
    if g2['t'] - g1['t'] < 0.5 and not g2['modal']: sorunlar.append('ön plana dönünce savaş ilerlemiyor')
    if hata: sorunlar.append('gizle: hata %s' % hata[:1])
    ctx.close()
    # 3) yön değişimi / pencere yeniden boyutlama savaş sırasında
    ctx, pg, hata = kur(br); a = pg.evaluate(DUR)
    for w, h in ((430, 932), (932, 430), (667, 375), (932, 430)):
        pg.set_viewport_size({'width': w, 'height': h}); pg.wait_for_timeout(1500)
    b = pg.evaluate(DUR); kutu = pg.evaluate("()=>{const c=document.querySelector('canvas').getBoundingClientRect(); return [Math.round(c.width),Math.round(c.height)]}")
    ham['yon'] = {'once': a, 'sonra': b, 'tuval': kutu, 'hata': hata[:2]}; print('yon', ham['yon'], flush=True)
    if b['t'] - a['t'] < 3: sorunlar.append('yön değişiminden sonra oyun ilerlemiyor')
    if hata: sorunlar.append('yön: hata %s' % hata[:1])
    ctx.close(); br.close()
srv.shutdown()
json.dump({'ham': ham, 'sorun': sorunlar}, open(os.path.join(K.KOK, 'notlar', 'inceleme', 'gecit', 'kesinti.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('GECTI' if not sorunlar else 'KALDI %s' % sorunlar)
