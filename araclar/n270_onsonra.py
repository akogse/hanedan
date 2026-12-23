import sys,os,json; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *; from PIL import Image
KD='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/t270/notlar/inceleme/n270/onsonra/'; os.makedirs(KD,exist_ok=True)
PORT=sys.argv[3] if len(sys.argv)>3 else '8796'
GOR=sys.argv[1].split(',')   # harita anahtarlari
with sync_playwright() as p:
  for hm in GOR:
    for tag,q in (('once','?avlu=0'),('sonra','')):
        lib.URL=f'http://127.0.0.1:{PORT}/index.html{q}'
        br,pg,errs=acik(p,844,390)
        sid=pg.evaluate("(key)=>{for(let i=1;i<=32;i++){const e=bolumBul(i); if(haritaTam(e)===key) return i} return null}",hm)
        savas(pg,sid); pg.wait_for_timeout(5000)
        pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.enemies.length=0}")
        pg.screenshot(path=KD+'_t.png'); Image.open(KD+'_t.png').convert('RGB').save(f'{KD}{hm}_844x390_{tag}.jpg',quality=80); os.remove(KD+'_t.png')
        print(hm,tag,sid,errs[:2],flush=True); br.close()
