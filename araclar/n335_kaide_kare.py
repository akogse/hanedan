# N335 kaide kareleri (gercek oyun, deviceScaleFactor 3): bos yuvalar + dolu kuleler, 3 ekran. python -X utf8 -E araclar/n335_kaide_kare.py <h12t> <sorgu> <etiket> [cikti]   (tarayici kilidi disaridan)
import sys, os, json, subprocess, time, re
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); h, sor, et = sys.argv[1:4]; OUT = sys.argv[4] if len(sys.argv) > 4 else os.path.join(KOK, 'notlar/inceleme/n335'); PORT = '8843'; EK = os.environ.get('N335_EKRAN', '844x390,667x375,1050x450')
m = re.fullmatch(r'h(\d+)([td])', h); key = 'harita_stage%d_%s' % (int(m.group(1)), {'t': 'tam', 'd': 'donus'}[m.group(2)]); lib.URL = 'http://127.0.0.1:%s/index.html%s' % (PORT, sor)
srv = subprocess.Popen([sys.executable, '-X', 'utf8', '-E', '-m', 'http.server', PORT, '--bind', '127.0.0.1'], cwd=KOK, stdout=-3, stderr=-3); time.sleep(1.5); R = {}
OLC = """()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,g=b.genis;return {kaide:(b.kaideler??[]).length,doku:b.kaideler?.[0]?.texture?.key,yuva:b.stage.buildSpots.length,plakaBoyali:!!b.stage.tablo?.plakaBoyali,takim:!!b.n325,zoom:c.zoom,
 gorus:[c.worldView.x,c.worldView.y,c.worldView.right,c.worldView.bottom].map(Math.round),resim:g&&[g.x,g.y,g.x+g.w,g.y+g.h].map(Math.round),kaleG:Math.round(b.castle.displayWidth),yol:b.paths.map(p=>Math.round(p.length)),kule:b.towers.filter(Boolean).length,
 kuleZemin:b.towers.filter(Boolean).flatMap(t=>(t.zemin??[]).map(z=>z.texture.key)).reduce((a,k)=>(a[k]=(a[k]||0)+1,a),{})}}"""
try:
  with sync_playwright() as p:
    for e in EK.split(','):
        w, hh = map(int, e.split('x')); br, pg, errs = acik(p, w, hh, 3)
        try:
            sid = pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}", key); savas(pg, sid); pg.wait_for_timeout(1500)
            pg.screenshot(path=os.path.join(OUT, f'{h}_{et}_bos_{e}.jpg'), type='jpeg', quality=90); a = pg.evaluate(OLC)
            pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};const ids=Object.keys(oe),o=['archer','fire','ballista','frost','storm'];b.stage.buildSpots.forEach((q,i)=>{const t=o[i%5];b.build(i,ids.includes(t)?t:ids[i%ids.length])});b.towers.forEach(t=>t&&t.insaBitir?.())}")
            pg.wait_for_timeout(6000); pg.screenshot(path=os.path.join(OUT, f'{h}_{et}_kuleli_{e}.jpg'), type='jpeg', quality=90)
            R[e] = dict(sid=sid, bos=a, kuleli=pg.evaluate(OLC), hata_paneli=pg.evaluate("()=>/HATA/.test(document.body.innerText)"), hata=errs[:3]); print(e, json.dumps(R[e]), flush=True); json.dump(R, open(os.path.join(OUT, f'{h}_{et}.json'), 'w'), indent=1)
        finally: br.close()
finally: srv.terminate()
