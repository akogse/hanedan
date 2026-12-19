# T16: çoklu dokunuş. Savaşta ve haritada gerçek dokunma olaylarıyla (CDP): iki parmak sıkıştırma, beş parmak aynı anda, iki parmakla iki farklı düğme,
# pencere açıkken sıkıştırma, parmak kaldırma sırasızlığı. Sonrasında oyun tek dokunuşa yanıt vermeli (takılı işaretçi yok), kamera sınırda kalmalı, hata yok.
import sys, os, json, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = ['x']
import kalite_gecidi as K, ek_denetim as E
from playwright.sync_api import sync_playwright
srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
PANEL = "()=>[...document.querySelectorAll('div')].filter(d=>d.textContent.startsWith('HATA #')).length"
DURUM = "()=>{const g=window.__game,b=g.scene.getScene('Battle'),h=g.scene.getScene('Hud'); const es=(b.enemies||[]).filter(e=>e.alive); return {zoom:+b.cameras.main.zoom.toFixed(3), hizli:b.speed, dur:!!b.paused, modal:!!h.modalOpen, kale:b.castleHp, dusman:es.length, t:b.time.now, aktif:b.input.manager.pointers.filter(p=>p&&p.isDown).length}}"
sorun = []; ham = {}
def kur(br):
    ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block', has_touch=True); pg = ctx.new_page(); hata = []
    pg.on('pageerror', lambda e: hata.append(str(e)[:150]))
    pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.clear();localStorage.setItem('hk-dil','tr')}")
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
    pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=120000)
    pg.wait_for_function("!window.__game.scene.isActive('Arka')", timeout=180000)
    pg.evaluate("""()=>{const t=P(); t.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); t.hyGor=new Proxy({},{get:()=>true,set:()=>true}); t.perdeGor=new Proxy({},{get:()=>true,set:()=>true}); t.seenTowers=Object.keys(oe); t.seenEnemies=Object.keys(Te); t.rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; t.bestStars[4]=3; const g=window.__game; g.scene.getScenes(true).forEach(s=>s.scene.key!=='Arka'&&g.scene.stop(s.scene.key)); g.scene.start('Battle',{stageId:5})}""")
    pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.cameras.main.alpha>0.99&&!b.load.isLoading())})()", timeout=90000); pg.wait_for_timeout(3000)
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.castleHp=99; b.startNextWave()}"); pg.wait_for_timeout(4000)
    return ctx, pg, hata
with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
    ctx, pg, hata = kur(br); cdp = ctx.new_cdp_session(pg)
    def dok(tur, pts): cdp.send('Input.dispatchTouchEvent', {'type': tur, 'touchPoints': [{'x': x, 'y': y, 'id': i} for i, (x, y) in enumerate(pts)]})
    a = pg.evaluate(DURUM)
    # 1) sıkıştırma aç / kapat, sınırlar
    dok('touchStart', [(406, 215), (526, 215)])
    for k in range(1, 31): d = 60 + 160 * k / 30; dok('touchMove', [(466 - d, 215), (466 + d, 215)]); pg.wait_for_timeout(16)
    z1 = pg.evaluate(DURUM)['zoom']
    for k in range(1, 31): d = 220 - 215 * k / 30; dok('touchMove', [(466 - d, 215), (466 + d, 215)]); pg.wait_for_timeout(16)
    z2 = pg.evaluate(DURUM)['zoom']; dok('touchEnd', []); pg.wait_for_timeout(500)
    ham['pinch'] = {'once': a['zoom'], 'acinca': z1, 'kapaninca': z2}
    if not (0.3 <= z1 <= 4 and 0.3 <= z2 <= 4): sorun.append('sıkıştırma kamera ölçeğini sınır dışına taşıdı %s' % ham['pinch'])
    if abs(z1 - a['zoom']) < 0.01: sorun.append('sıkıştırma hiçbir şey yapmadı (ölçüm geçersiz olabilir): %s' % ham['pinch'])
    # 2) beş parmak aynı anda dokun-bırak, rastgele noktalar
    pts = [(120, 120), (300, 200), (500, 260), (700, 140), (820, 330)]
    for _ in range(4):
        dok('touchStart', pts); pg.wait_for_timeout(40); dok('touchMove', [(x + 14, y + 9) for x, y in pts]); pg.wait_for_timeout(40); dok('touchEnd', []); pg.wait_for_timeout(120)
    s5 = pg.evaluate(DURUM); ham['bes_parmak'] = s5
    if s5['aktif']: sorun.append('beş parmaktan sonra %d işaretçi basılı kaldı (takılı işaretçi)' % s5['aktif'])
    # 3) iki parmak farklı düğmelere aynı anda (hız + duraklat bölgesi); sonuç tutarlı olmalı
    h0 = pg.evaluate(DURUM); dok('touchStart', [(40, 40), (892, 40)]); pg.wait_for_timeout(60); dok('touchEnd', []); pg.wait_for_timeout(900)
    h1 = pg.evaluate(DURUM); ham['iki_dugme'] = {'once': h0, 'sonra': h1}
    # her ne olduysa tek dokunuşla geri alınabilmeli: modal açıksa kapatma tuşu, değilse oyun sürmeli
    pg.evaluate("()=>{const h=window.__game.scene.getScene('Hud'); h.duraklatKapat&&h.duraklatKapat()}"); pg.wait_for_timeout(500)
    # 4) pencere açıkken sıkıştırma: arkadaki kamera oynamamalı
    pg.evaluate("()=>window.__game.scene.getScene('Hud').openPause()"); pg.wait_for_timeout(1200); m0 = pg.evaluate(DURUM)['zoom']
    dok('touchStart', [(406, 215), (526, 215)])
    for k in range(1, 21): d = 60 + 120 * k / 20; dok('touchMove', [(466 - d, 215), (466 + d, 215)]); pg.wait_for_timeout(16)
    dok('touchEnd', []); pg.wait_for_timeout(400); m1 = pg.evaluate(DURUM)['zoom']; ham['pencere_pinch'] = [m0, m1]
    if abs(m1 - m0) > 0.01: sorun.append('duraklat penceresi açıkken sıkıştırma arkadaki kamerayı oynattı (%s -> %s)' % (m0, m1))
    pg.evaluate("()=>window.__game.scene.getScene('Hud').duraklatKapat()"); pg.wait_for_timeout(800)
    # 5) parmak sırasızlığı: ikinci parmak önce kalkar, birinci sürüklemeye devam eder
    dok('touchStart', [(300, 215), (500, 215)]); pg.wait_for_timeout(60); dok('touchMove', [(300, 215), (560, 215)]); pg.wait_for_timeout(60)
    dok('touchEnd', [(300, 215)]); pg.wait_for_timeout(60); dok('touchMove', [(320, 230)]); pg.wait_for_timeout(60); dok('touchEnd', []); pg.wait_for_timeout(500)
    s6 = pg.evaluate(DURUM); ham['siralama'] = s6
    if s6['aktif']: sorun.append('parmak sırasızlığından sonra işaretçi takılı kaldı')
    # 6) hâlâ yanıt veriyor mu: oyun zamanı ilerliyor, tek dokunuş duraklat açar
    t0 = pg.evaluate(DURUM)['t']; pg.wait_for_timeout(1500)
    if pg.evaluate(DURUM)['t'] - t0 < 1000: sorun.append('çoklu dokunuş sonrası oyun ilerlemiyor')
    pg.touchscreen.tap(892, 40); pg.wait_for_timeout(900)
    ham['son_tek_dokunus'] = pg.evaluate(DURUM)
    if hata or pg.evaluate(PANEL): sorun.append('hata: %s' % hata[:2])
    ctx.close(); br.close()
srv.shutdown()
json.dump({'ham': ham, 'sorun': sorun}, open(os.path.join(K.KOK, 'notlar', 'inceleme', 'gecit', 'cokdokunus.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('GECTI' if not sorun else 'KALDI'); [print(' -', s) for s in sorun]; print(json.dumps(ham, ensure_ascii=False)[:900])
