# N335: kapiya yaklasan dusmanin oyun ici hareketi: hiz-zaman (gercek oyun dongusu) + kapi onunde 3 art arda kare (0,35 sn arayla). python -X utf8 -E araclar/n335_hareket.py <cikti> h15t h04d   (kilit disaridan)
import sys, os, json, subprocess, time, re
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = sys.argv[1]; PORT = '8843'; R = {}
srv = subprocess.Popen([sys.executable, '-X', 'utf8', '-E', '-m', 'http.server', PORT, '--bind', '127.0.0.1'], cwd=KOK, stdout=-3, stderr=-3); time.sleep(1.5)
BAS = """()=>{const b=window.__game.scene.getScene('Battle'),H=b.hero,P=b.paths[0];H.x=H.guardX=H.capaX=-250;H.y=H.guardY=H.capaY=-250;const T=Object.keys(Te).filter(i=>!Te[i].boss&&!Te[i].sampiyon),yer=T.find(i=>!Te[i].flying&&!Te[i].ranged),uc=T.find(i=>Te[i].flying);
 const E=window.__E=[yer,uc].map(t=>{const d=b.spawnEnemy(t,0,null,0,P.length-2300,null);d.hp=d.maxHp=1e9;return{t,d,k:[]}});window.__K=0;const f=()=>{for(const e of E)if(e.d.alive&&!e.d.reached)e.k.push([b.time.now,e.d.dist,e.d.x,e.d.y,e.d.view.depth])};b.events.on('postupdate',f);return E.map(e=>e.t)}"""
HIZ = """()=>window.__E.map(e=>{const K=e.k,r=[];let i=0;while(i<K.length-1){let j=i;while(j<K.length-1&&K[j][0]-K[i][0]<500)j++;let u=0;for(let m=i;m<j;m++)u+=Math.hypot(K[m+1][2]-K[m][2],K[m+1][3]-K[m][3]);const t=(K[j][0]-K[i][0])/1000;if(t>.3)r.push([Math.round(K[i][1]),+(u/t).toFixed(1),+((K[j][1]-K[i][1])/t).toFixed(1)]);i=j}return{tur:e.t,kare:K.length,olcum:r}})"""
try:
  with sync_playwright() as p:
    for h in sys.argv[2:]:
        m = re.fullmatch(r'h(\d+)([td])', h); key = 'harita_stage%d_%s' % (int(m[1]), {'t': 'tam', 'd': 'donus'}[m[2]]); lib.URL = 'http://127.0.0.1:%s/index.html' % PORT; br, pg, errs = acik(p, 844, 390, 3)
        try:
            sid = pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}", key); savas(pg, sid); pg.wait_for_timeout(1500); r = {'tur': pg.evaluate(BAS)}
            pg.wait_for_function("()=>{const d=window.__E[0].d,P=window.__game.scene.getScene('Battle').paths[0];return !d.alive||P.length-d.dist<150}", timeout=240000)
            for i in range(3): pg.screenshot(path=os.path.join(OUT, f'{h}_seri{i + 1}_844x390.jpg'), type='jpeg', quality=90); pg.wait_for_timeout(350)
            pg.wait_for_timeout(2500); r['hiz'] = pg.evaluate(HIZ); r['hata'] = errs[:2]; R[h] = r
            for q in r['hiz']: v = [z[1] for z in q['olcum'][1:-1]]; print(h, q['tur'], q['kare'], 'px/sn', v, 'en buyuk art arda oran', round(max(abs(a - b) / max(a, b) for a, b in zip(v, v[1:])), 3), 'en az/en cok', round(min(v) / max(v), 3), flush=True)
            json.dump(R, open(os.path.join(OUT, 'hareket.json'), 'w'), indent=1)
        finally: br.close()
finally: srv.terminate()
