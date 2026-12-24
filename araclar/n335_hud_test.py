# N335: yuva x 3 ekran HUD/alt kenar/kule-ortusme testi (oyunu calistirir, HUD kutulari gercek Hud sahnesinden). python -X utf8 -E araclar/n335_hud_test.py "h12t:stage12_tam:x,y;x,y..." ...   (yuva dunya, plaka merkezi = y+22)
import sys, os, json
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
lib.URL = 'http://127.0.0.1:8797/index.html'
KO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); OUT = os.path.join(KO, 'notlar/inceleme/n335'); os.makedirs(OUT, exist_ok=True)
HM = []
for a in sys.argv[1:]:
    h, key, sp = a.split(':', 2); HM.append((h, key, [list(map(float, s.split(','))) for s in sp.split(';')] if sp != '-' else json.load(open(os.path.join(KO, 'teslim/tek/%s_onhazirlik/yuva_dunya.json' % h)))))
JS_H = """()=>{const s=window.__game.scene.getScene('Hud'); const sc=window.__game.canvas.clientWidth/window.__game.scale.width; const o=[]; const OK=/hud_kaynak_plakasi|hud_kahraman_cercevesi|hud_buyu_cercevesi|dg_tehlike|brf_madalyon_dusman|dugme_yuvarlak|vinyet/; (function w(l,d){for(const c of l){ if(!c.visible||c.alpha===0) continue; const n=(c.texture&&c.texture.key)||''; let b=null; try{b=c.getBounds()}catch(e){} if(b&&b.width>0&&OK.test(n)&&n!=='vinyet'&&d===0||(c.type==='Container'&&d===0&&b&&b.width>30&&b.width<260&&b.y>0)) o.push([n||'container',b.x*sc,b.y*sc,b.width*sc,b.height*sc]); }})(s.children.list,0); return {sc,H:window.__game.canvas.clientHeight,W:window.__game.canvas.clientWidth,o}}"""
JS_V = """()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,v=c.worldView,s=window.__game.canvas.clientWidth/window.__game.scale.width; return {z:c.zoom*s,vx:v.x,vy:v.y,cz:c.zoom,s:s}}"""
JS_C = """(sp)=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,v=c.worldView,s=window.__game.canvas.clientWidth/window.__game.scale.width; return {z:c.zoom*s, pts:sp.map(q=>[(q[0]-v.x)*c.zoom*s,(q[1]+22-v.y)*c.zoom*s])}}"""
def savas2(pg,sid,spots=None):
    if spots is not None:
        pg.evaluate("(sp)=>{TABLO.harita_stage14_donus.spots=sp.map(q=>b(q[0],q[1]))}",spots)
    pg.evaluate("""(sid)=>{const s=P(); s.rehber={ilk:1,z1:1,z2:1,z3:1,z8:1,hz:1,el:1}; s.seenTowers=Object.keys(oe); s.seenEnemies=s.seenEnemies||[]; try{Object.defineProperty(s.seenEnemies,"includes",{value:()=>true,enumerable:false,configurable:true})}catch(e){}; j(); seferKur(); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); Object.getPrototypeOf(g.scene.getScene('Hud')).modal=function(){return Promise.resolve();}; g.scene.start('Battle',{stageId:sid}); }""",sid)
    r=ok(pg,BAT,120000); pg.wait_for_timeout(1500)
    pg.evaluate("()=>{for(const k of Object.keys(KTXT))if(/kule_|kale_buyuk/.test(k))delete KTXT[k]; for(const k of Object.keys(KTX))if(/kule_|kale_buyuk/.test(k))delete KTX[k]}")
    return r
R = {}; CAM = {}
with sync_playwright() as p:
    for w, hh in ((844, 390), (667, 375), (1050, 450)):
        br, pg, errs = acik(p, w, hh)
        for h, key, sp in HM:
            sid = pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}", 'harita_' + key)
            pg.evaluate("([k,sp])=>{TABLO[k].spots=sp.map(q=>b(q[0],q[1]))}", ['harita_' + key, sp])
            savas2(pg, sid); pg.wait_for_timeout(2500)
            hd = pg.evaluate(JS_H); cm = pg.evaluate(JS_C, sp); z = cm['z']; bad = []; CAM.setdefault(h, {})['%dx%d' % (w, hh)] = dict(hud=hd, v=pg.evaluate(JS_V))
            for i, (px, py) in enumerate(cm['pts']):
                sil = (px - 100 * z, py - 260 * z, px + 100 * z, py + 40 * z); pl = (px - 125 * z, py - 63 * z, px + 125 * z, py + 63 * z); why = []
                for (n, x, y, ww, h2) in hd['o']:
                    ix = max(0, min(sil[2], x + ww) - max(sil[0], x)); iy = max(0, min(sil[3], y + h2) - max(sil[1], y)); ar = ix * iy / max(1, (sil[2] - sil[0]) * (sil[3] - sil[1]))
                    ip = max(0, min(pl[2], x + ww) - max(pl[0], x)) * max(0, min(pl[3], y + h2) - max(pl[1], y)) / max(1, (pl[2] - pl[0]) * (pl[3] - pl[1]))
                    if ip > 0.02 or ar > 0.10: why.append('%s kutu %.0f%% kule %.0f%%' % (n, ip * 100, ar * 100))
                if py + 63 * z > hd['H'] - 4: why.append('alt kenar: plaka alti %.0f > ekran %d' % (py + 63 * z, hd['H']))
                if py - 260 * z < 0: why.append('ust kenar: kule bas %.0f' % (py - 260 * z))
                if px - 125 * z < 0 or px + 125 * z > hd['W']: why.append('yan kenar')
                for j, (qx, qy) in enumerate(cm['pts']):
                    if j != i and abs(qx - px) < 80 * z and 20 * z < py - qy < 200 * z: why.append('kule G%d plaka G%d ustunu orter' % (i + 1, j + 1))
                if why: bad.append((i + 1, why))
            R.setdefault(h, {})['%dx%d' % (w, hh)] = bad; print(h, w, hh, bad, flush=True)
        br.close()
for _h, _c in CAM.items(): json.dump(_c, open(os.path.join(OUT, 'hud_cam_%s.json' % _h), 'w'))
json.dump(R, open(os.path.join(OUT, 'hud_yuva_%s.json' % '_'.join(h for h, _, _ in HM)), 'w'), indent=1, ensure_ascii=False)
