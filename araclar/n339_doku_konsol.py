# N339: acilis + bolum boyunca konsol hatalari ve iki kez kuyruga giren doku anahtarlari. python -X utf8 -E araclar/n339_doku_konsol.py <cikti.json> [bolum]  (kilit disaridan)
import sys, os, json, subprocess, time
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from playwright.sync_api import sync_playwright
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = sys.argv[1]; SID = int(sys.argv[2]) if len(sys.argv) > 2 else 1; PORT = '8844'; lib.URL = 'http://127.0.0.1:%s/index.html' % PORT
KANCA = """(()=>{let v;window.__kuy=[];Object.defineProperty(window,'Phaser',{configurable:true,get:()=>v,set(x){const ilk=v!==x;v=x;if(ilk&&x?.Loader)try{const L=x.Loader.LoaderPlugin.prototype,a=L.addFile;
 L.addFile=function(f){for(const q of Array.isArray(f)?f:[f])if(q&&/image|spritesheet/.test(q.type))window.__kuy.push({k:q.key,s:this.scene.sys.settings.key,t:Math.round(performance.now()),var:this.scene.textures.exists(q.key),y:new Error().stack.split('\\n').slice(2,9).map(l=>l.trim().replace(/\\(.*\\/([^/]*)\\)/,'($1)')).join(' < ')});return a.call(this,f)}}catch(e){window.__kancaHata=String(e)}}})})()"""
srv = subprocess.Popen([sys.executable, '-X', 'utf8', '-E', '-m', 'http.server', PORT, '--bind', '127.0.0.1'], cwd=KOK, stdout=-3, stderr=-3); time.sleep(1.5)
try:
  with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True)
    try:
        pg = br.new_context(viewport={'width': 667, 'height': 375}, device_scale_factor=2, service_workers='block').new_page(); kon = []; errs = []
        pg.on('response', lambda r: r.status >= 400 and kon.append(['http', r.url])); pg.on('console', lambda m: m.type in ('error', 'warning') and kon.append([m.type, m.text[:200]])); pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        pg.add_init_script(KANCA); pg.add_init_script("localStorage.setItem('hanedan-kusatmasi-save-v1',%s)" % json.dumps(json.dumps(lib.save)))
        pg.goto(lib.URL); a = lib.ok(pg, "window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", 120000); n0 = len(kon)
        # oyuncunun yolu: acilistan dogrudan haritaya (arka plan yuklemesi surerken)
        pg.evaluate("()=>window.__game.scene.getScene('Opening').goMenu()"); c = lib.ok(pg, "window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()&&ARKA.hazir", 200000); pg.wait_for_timeout(3000)
        n1 = len(kon)
        # lib.savas KTX tablosunu sildigi icin (N85'te kaldirilan webp'ler 404 verir) bolum burada dogrudan acilir
        pg.evaluate("(sid)=>{const g=window.__game;g.scene.getScenes(true).forEach(x=>g.scene.stop(x.scene.key));g.scene.start('Battle',{stageId:sid})}", SID); s = lib.ok(pg, lib.BAT, 120000); pg.wait_for_timeout(1500)
        pg.evaluate("()=>window.__game.scene.getScene('Battle').startNextWave()"); pg.wait_for_timeout(8000)
        kuy = pg.evaluate('window.__kuy'); g = {}
        for q in kuy: g.setdefault(q['k'], []).append(q)
        # ayni anahtar doku bellekteyken ya da baska yuklemedeyken yeniden kuyruga girdi mi
        cift = {k: v for k, v in g.items() if len(v) > 1}
        R = dict(acilis=a, arka=c, savas=s, bolum=SID, konsol=kon, konsol_acilis=n0, konsol_arka=n1, pageerror=errs, panel=pg.evaluate("()=>!!document.getElementById('hataKutu')"), kanca=pg.evaluate('window.__kancaHata||null'), kuyruk=len(kuy), cift=cift)
        json.dump(R, open(OUT, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
        print(json.dumps({**{k: v for k, v in R.items() if k != 'cift'}, 'cift': {k: [(q['s'], q['t'], q['var']) for q in v] for k, v in cift.items()}}, ensure_ascii=False)[:3500])
    finally: br.close()
finally: srv.terminate()
