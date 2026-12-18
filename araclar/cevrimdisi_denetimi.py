# T18: ağ kopması. Oyun yüklendikten sonra ağ kesilir; harita, mağaza, savaş ve dalga akışı hatasız sürmeli, HATA paneli çıkmamalı.
# Ayrıca savaş sırasında ağ kesilip geri gelir (çevrimdışı/çevrimiçi olayları).
import sys, os, json, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv = ['x']
import kalite_gecidi as K
from playwright.sync_api import sync_playwright
srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
PANEL = "()=>[...document.querySelectorAll('div')].filter(d=>d.textContent.startsWith('HATA #')).length"
sorun = []; ham = {}
with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
    ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); pg = ctx.new_page(); hata = []
    pg.on('pageerror', lambda e: hata.append(str(e)[:160]))
    pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.clear();localStorage.setItem('hk-dil','tr')}")
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
    pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=120000)
    pg.wait_for_function("!window.__game.scene.isActive('Arka')", timeout=180000)
    pg.evaluate("()=>{const t=P(); t.rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; window.takvimHazir=()=>false; for(let i=1;i<=8;i++) t.bestStars[i]=3; const g=window.__game; g.scene.getScenes(true).forEach(s=>s.scene.key!=='Arka'&&g.scene.stop(s.scene.key)); g.scene.start('Map')}")
    pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000); pg.wait_for_timeout(5000)
    ctx.set_offline(True); pg.evaluate("()=>window.dispatchEvent(new Event('offline'))"); pg.wait_for_timeout(800)
    for ad, js in (('magaza', 's.magaza("hazine")'), ('ayarlar', 's.settings()'), ('kahraman', 's.heroPanel()'), ('vakayiname', 's.vakayiname()'), ('etkinlik', 's.etkinlikler()')):
        pg.evaluate("()=>{const s=window.__game.scene.getScene('Map'); s.closeModal(); %s}" % js); pg.wait_for_timeout(1500)
        ham[ad] = pg.evaluate(PANEL)
    pg.evaluate("()=>{const s=window.__game.scene.getScene('Map'); s.closeModal()}")
    pg.evaluate("()=>window.__game.scene.getScene('Map').scene.start('Battle',{stageId:5})")
    pg.wait_for_timeout(8000)
    ham['bekleme_ekrani'] = pg.evaluate("()=>(window.__game.scene.getScene('Battle')?.children?.list||[]).filter(o=>o.text&&o.visible).map(o=>o.text)")
    if not any('ağlantı' in t or 'nternet' in t for t in ham['bekleme_ekrani']): sorun.append('çevrimdışıyken savaş yüklenemiyor ama "bağlantı yok" mesajı görünmüyor: %s' % ham['bekleme_ekrani'][:6])
    if pg.evaluate(PANEL): sorun.append('çevrimdışı yükleme sırasında HATA paneli çıktı')
    ctx.set_offline(False); pg.evaluate("()=>window.dispatchEvent(new Event('online'))")
    try:
        pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.cameras.main.alpha>0.99&&!b.load.isLoading()&&!b.bekliyor)})()", timeout=90000)
        pg.wait_for_timeout(2500); pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.castleHp=99; b.startNextWave()}"); pg.wait_for_timeout(3000)
        t0 = pg.evaluate("()=>window.__game.scene.getScene('Battle').time.now"); pg.wait_for_timeout(2000)
        ham['savas_ilerliyor'] = pg.evaluate("(t)=>window.__game.scene.getScene('Battle').time.now>t+1500", t0)
        if not ham['savas_ilerliyor']: sorun.append('bağlantı gelince savaş ilerlemiyor')
    except Exception as e:
        sorun.append('bağlantı gelince savaş kendiliğinden yüklenmedi: %s' % str(e)[:100])
    if hata: sorun.append('sayfa hatası: %s' % hata[:2])
    if any(ham.get(k) for k in ('magaza','ayarlar','kahraman','vakayiname','etkinlik')) or pg.evaluate(PANEL): sorun.append('HATA paneli çıktı %s' % ham)
    br.close()
srv.shutdown()
json.dump({'ham': ham, 'sorun': sorun}, open(os.path.join(K.KOK, 'notlar', 'inceleme', 'gecit', 'cevrimdisi.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('GECTI' if not sorun else 'KALDI', sorun, ham)
