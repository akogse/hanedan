# N334: kamera/kale/HUD olcumu (oyun ici, okur; degistirmez) + kare. python -X utf8 -E araclar/n334_kamera_olc.py <cikti_dizin> <etiket> <sorgu> h14t h03d ...   (kilit disaridan)
import sys, os, json, subprocess, time, re
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w'); import lib; from lib import *
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT, ET, Q = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True); R = {}
srv = subprocess.Popen([sys.executable, '-X', 'utf8', '-E', '-m', 'http.server', '8843', '--bind', '127.0.0.1'], cwd=KOK, stdout=-3, stderr=-3); time.sleep(1.5)
JS = """()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,k=b.castle,w=c.worldView,g=b.genis,B=c.getBounds(),r=Math.round,W=k.displayWidth,H=k.displayHeight,X=k.x-k.originX*W,Y=k.y-k.originY*H,z=c.zoom,P=b.paths.map(p=>{const q=p.at(p.length);return [r(q.x),r(q.y)]});
return {resim:b.stage.tablo.img,W:c.width,H:c.height,zoom:+z.toFixed(4),kapla:+b.kaplaZoom.toFixed(4),min:+b.minZoom.toFixed(4),gorus:[w.x,w.y,w.right,w.bottom].map(r),sinir:[B.x,B.y,B.right,B.bottom].map(r),genis:[g.x,g.y,g.x+g.w,g.y+g.h].map(r),kale:[X,Y,X+W,Y+H].map(r),kaleEk:[(X-w.x)*z,(Y-w.y)*z,(X+W-w.x)*z,(Y+H-w.y)*z].map(r),F:[r(k.x),r(k.y)],G:r(W),yol:P,yuvaY:[Math.min(...b.stage.buildSpots.map(q=>q.y)),Math.max(...b.stage.buildSpots.map(q=>q.y))],takim:!!b.n325}}"""
try:
  with sync_playwright() as p:
    for h in sys.argv[4:]:
        m = re.fullmatch(r'h(\d+)([td])', h); key = 'harita_stage%d_%s' % (int(m.group(1)), {'t': 'tam', 'd': 'donus'}[m.group(2)])
        for w, hh in ((844, 390), (667, 375), (1050, 450)):
            lib.URL = 'http://127.0.0.1:8843/index.html' + Q; br, pg, errs = acik(p, w, hh, 3)
            try:
                sid = pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{if(haritaTam(bolumBul(i))===key) return i}catch(x){}} return null}", key); TK = json.loads(os.environ.get('N335_TAKIM', '{}')).get(h); TK and pg.evaluate('([k,t])=>{TABLO[k].takim=t}', [key, TK])   # deneme satiri yalniz bellekte
                savas(pg, sid); pg.wait_for_timeout(1000)
                pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};const ids=Object.keys(oe),o=['archer','fire','ballista','frost','storm'];b.stage.buildSpots.forEach((q,i)=>{const t=o[i%5];b.build(i,ids.includes(t)?t:ids[i%ids.length])})}"); pg.wait_for_timeout(3500)
                r = pg.evaluate(JS); r['hata'] = errs[:2]; R[f'{h}_{w}x{hh}'] = r; print(h, w, json.dumps(r), flush=True); pg.screenshot(path=os.path.join(OUT, f'{h}_{ET}_{w}x{hh}.jpg'), type='jpeg', quality=88)
            except Exception as x: print('BULGU', h, w, str(x)[:200], flush=True)
            finally: br.close()
            json.dump(R, open(os.path.join(OUT, f'olcum_{ET}.json'), 'w'), indent=1)
finally: srv.kill()
