# N330: isik duzeltmesi once/sonra: sahne DURDURULUR, ayni karede yalniz iki isik katmani eski/yeni yerine konur (sis, video, parcacik ayni kalir: fark yalniz duzeltmeden).
# python -X utf8 -E araclar/n330_isik.py <stage2_tam,stage7_donus,...> <cikti_dizin>   (844x390, dsf 3, dolu kule; ortak tarayici kilidi disaridan alinir). Ilk harita ayrica ?isik_fix=0 ile acilir (bayrak kaniti)
import sys, os, json, subprocess, time
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *; from PIL import Image; import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PORT = '8843'; OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True); jp = os.path.join(OUT, 'isik.json'); R = json.load(open(jp)) if os.path.exists(jp) else {}
srv = subprocess.Popen([sys.executable, '-X', 'utf8', '-E', '-m', 'http.server', PORT, '--bind', '127.0.0.1'], cwd=KOK, stdout=-3, stderr=-3); time.sleep(1.5)
YER = """(eski)=>{const b=window.__game.scene.getScene('Battle'),G=b.genis,L=b.children.list,h=L.find(o=>o.texture?.key==='isik_huzmesi'&&o.depth===4300&&o.originX===0),i=L.find(o=>o.texture?.key==='isik'&&o.depth===4400);b.scene.pause();
const o={bulundu:[!!h,!!i],oyunda:[h&&[Math.round(h.x),Math.round(h.y)],i&&[Math.round(i.x),Math.round(i.y)]],G:[G.x,G.y,G.w,G.h].map(Math.round)};
if(h){h.setAlpha(.3);const x=eski?-160:Math.min(-160,G.x),y=eski?-300:Math.min(-300,G.y),w=re*.85-160-x;h.setPosition(x,y).setDisplaySize(w,w*.667)} if(i)eski?i.setPosition(0,0).setDisplaySize(re,ue):i.setPosition(G.x,G.y).setDisplaySize(G.w,G.h);return o}"""
H = sys.argv[1].split(',')
try:
  with sync_playwright() as p:
    for k in H:
        for bay in (['?isik_fix=0', ''] if k == H[0] else ['']):
            lib.URL = 'http://127.0.0.1:%s/index.html%s' % (PORT, bay); br, pg, errs = acik(p, 844, 390, 3)
            try:
                sid = pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}", 'harita_' + k); savas(pg, sid); pg.wait_for_timeout(1200)
                pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};const ids=Object.keys(oe),o=['archer','fire','ballista','frost','storm'];b.stage.buildSpots.forEach((q,i)=>{const t=o[i%5];b.build(i,ids.includes(t)?t:ids[i%ids.length])})}"); pg.wait_for_timeout(4000)
                a = []; ilk = None
                for ad, e in (('once', True), ('sonra', False)):
                    o = pg.evaluate(YER, e); ilk = ilk or o
                    if bay: break
                    pg.wait_for_timeout(500); f = os.path.join(OUT, f'{k}_{ad}.jpg'); pg.screenshot(path=f, type='jpeg', quality=90); a.append(np.asarray(Image.open(f).convert('RGB')).astype(float))
                if bay: R['bayrak_isik_fix_0'] = {'harita': k, **ilk}; print('bayrak', json.dumps(R['bayrak_isik_fix_0']), flush=True); continue
                d = (a[1] - a[0]).mean(2); r = dict(ilk, parlaklik=[round(float(x.mean()), 1) for x in a], fark_ort=round(float(d.mean()), 2), fark_p99=round(float(np.percentile(abs(d), 99)), 1), hata=errs[:3])
                bl = d[:1170, :2520].reshape(13, 90, 30, 84).mean((1, 3)); r['blok_en_cok'] = [round(float(bl.min()), 1), round(float(bl.max()), 1)]
                R[k] = r; json.dump(R, open(jp, 'w'), indent=1); print(k, json.dumps(r), flush=True); w = Image.new('RGB', (1688, 1570)); [w.paste(Image.open(os.path.join(OUT, f'{k}_{n}.jpg')).resize((1688, 780)), (0, i * 790)) for i, n in enumerate(('once', 'sonra'))]; w.save(os.path.join(OUT, f'{k}_yan.jpg'), quality=88)
            except Exception as x: print(k, 'BULGU', str(x)[:200], flush=True)
            finally: br.close()
finally: srv.kill()
