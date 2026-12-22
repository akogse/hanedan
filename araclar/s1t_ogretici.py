# N205: bolum 1 ogretici akisi (tutorial acik): ilk yuva + el, ilk dalga ani. Kullanim: python -X utf8 -E araclar/s1t_ogretici.py [onek] [cikis/klasoru]
import functools, json, os, sys, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K, zoom_olcum as Z
try:
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
except Exception: pass
ON = sys.argv[1] if len(sys.argv) > 1 else 's1t'
CIK = os.path.join(K.KOK, *(sys.argv[2].split('/') if len(sys.argv) > 2 else ['notlar', 'inceleme', 'paket11', 's1t', 'ekran'])); os.makedirs(CIK, exist_ok=True)
def main():
    from playwright.sync_api import sync_playwright
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
        ctx = br.new_context(viewport={'width': 844, 'height': 390}, device_scale_factor=2, service_workers='block'); pg = ctx.new_page(); pe = []
        pg.on('pageerror', lambda e: pe.append(str(e)[:200]))
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        js = "(sid)=>{const s=P(); s.snapshot=null; s.tutorialDone={}; const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}"
        pg.evaluate(js, 1); pg.wait_for_function(Z.BEKLE, timeout=60000); pg.wait_for_timeout(14000)
        for _ in range(3): pg.mouse.click(631, 307); pg.wait_for_timeout(1800)
        pg.wait_for_timeout(3000)
        info = pg.evaluate("""()=>{const g=window.__game; const b=g.scene.getScene('Battle'); let u=g.scene.scenes.find(s=>s.tut);
          const sp=b.stage.buildSpots; const h0=u&&u.tut.steps[0].highlight&&u.tut.steps[0].highlight();
          return {tutSahne:u?u.scene.key:null, adim:u?u.tut.i:null, hl0:h0, spot1:sp[1], spot2:sp[2], spot0:sp[0], nsp:sp.length, kamera:[b.cameras.main.scrollX,b.cameras.main.scrollY,b.cameras.main.zoom]}}""")
        print(json.dumps(info), flush=True)
        pg.locator('canvas').first.screenshot(path=os.path.join(CIK, f'{ON}_ogretici_adim1_844x390.png'))
        # adim 1: yuvaya dokun (menu) -> el okcu dugmesi; sonra dalga baslat
        pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.gold=9999;}")
        pg.wait_for_timeout(1500)
        pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); try{b.placeTower(1,'archer',1)}catch(e){console.error(e)}; try{b.placeTower(2,'barracks',1)}catch(e){}; b.startNextWave(!1);}")
        pg.wait_for_timeout(7000)
        pg.locator('canvas').first.screenshot(path=os.path.join(CIK, f'{ON}_ogretici_ilk_dalga_844x390.png'))
        print('pageerror', pe, 'hataKutu', pg.evaluate("()=>document.getElementById('hataKutu')?.textContent||''"), flush=True)
        br.close()
    srv.shutdown()
main()
