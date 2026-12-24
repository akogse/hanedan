# N333: oyundaki h10d resminde (tablo_stage10_donus_e, takim kapali) sol dikisin ekrandaki yeri/eni + kare. Yalniz olcu, resim degismez. python -X utf8 -E araclar/n333_e_dikis.py <cikti_dizin>  (kilit disaridan)
import sys, os, json, subprocess, time
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w'); import lib; from lib import *
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
srv = subprocess.Popen([sys.executable, '-X', 'utf8', '-E', '-m', 'http.server', '8843', '--bind', '127.0.0.1'], cwd=KOK, stdout=-3, stderr=-3); time.sleep(1.5)
try:
  with sync_playwright() as p:
    for w, h in ((844, 390), (667, 375), (1050, 450)):
        lib.URL = 'http://127.0.0.1:8843/index.html?avlutakim=0'; br, pg, errs = acik(p, w, h, 3)
        try:
            pg.wait_for_timeout(3000); sid = pg.evaluate("()=>{for(let i=1;i<=200;i++){try{if(haritaTam(bolumBul(i))==='harita_stage10_donus') return i}catch(x){}} return null}"); savas(pg, sid); pg.wait_for_timeout(3000)
            r = pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,o=window.__game.canvas.getBoundingClientRect(),k=o.width/window.__game.scale.width*3,f=3678.75/3924,X=x=>(x*f-687.375-c.worldView.x)*c.zoom*k,Y=y=>(y*f-698.25-c.worldView.y)*c.zoom*k;return {resim:b.stage.tablo.img,x0:X(428),x1:X(447),y0:Y(1350),y1:Y(2150)}}")
            r['en'] = r['x1'] - r['x0']; print(w, h, json.dumps(r), errs[:2], flush=True); pg.screenshot(path=os.path.join(OUT, f'h10d_e_dikis_{w}x{h}.jpg'), type='jpeg', quality=90)
        finally: br.close()
finally: srv.kill()
