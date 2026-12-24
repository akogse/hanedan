# N313(2): oyun-ici kare; V1 = mevcut oyun, V2 = calisma zamaninda buyu dugmeleri Dalgayi Baslat soluna (KOD DEGISMEZ, yalniz sayfada konum). BOT KILIDI alinmis olmali.
# python n313_kare.py <stageN_tur> <V1|V2> [WxH]  -> n313/hud_<harita>_<V>_<WxH>.jpg
import sys, os, json
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w'); import lib; from lib import *
OUT = 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/ko10/notlar/inceleme/n313/'; lib.URL = 'http://127.0.0.1:8796/index.html'
key, var = sys.argv[1], sys.argv[2]; w, h = map(int, (sys.argv[3] if len(sys.argv) > 3 else '844x390').split('x'))
JS = """(v)=>{let U=null; for(const s of window.__game.scene.scenes){ if(s.spellBtns&&s.spellBtns.length){U=s;break} }
 if(!U) return {hata:'UI sahnesi yok'}; const W=window.__game.scale.width; const H=1080; const n=U.spellBtns.length+(U.b.bomba?1:0);
 const sl=158, sag=W-527-24; const out={W:W,n:n,s:window.__game.canvas.clientHeight/1080};
 if(v==='V2'){ U.spellBtns.forEach((q,i)=>{ q.c.x = sag - sl/2 - (n-1-i)*sl }); out.sira='V2' }
 out.pos=U.spellBtns.map(q=>[q.c.x,q.c.y]); return out}"""
with sync_playwright() as p:
    br, pg, errs = acik(p, w, h)
    sid = pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}", 'harita_' + key)
    savas(pg, sid); pg.wait_for_timeout(3500); r = pg.evaluate(JS, var); print(r); pg.screenshot(path=OUT + 'hud_%s_%s_%dx%d.png' % (key, var, w, h)); br.close()
from PIL import Image
f = OUT + 'hud_%s_%s_%dx%d' % (key, var, w, h); Image.open(f + '.png').convert('RGB').save(f + '.jpg', quality=90); os.remove(f + '.png')
