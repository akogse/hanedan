import sys,os,json; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *; from PIL import Image
KD='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/t270/notlar/inceleme/n270/gizlen/'; os.makedirs(KD,exist_ok=True)
lib.URL='http://127.0.0.1:8796/index.html'
with sync_playwright() as p:
  br,pg,errs=acik(p,844,390); savas(pg,2); pg.wait_for_timeout(3000)
  pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.n260Tur=false; b.cameras.main.stopFollow&&0; b.waves.index=-1; b.startNextWave(true)}")
  hedef=[260,120,50]; k=0; log=[]
  for i in range(160):
    pg.wait_for_timeout(250)
    s=pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');const K=b.stage.tablo.avlu.kapi;let m=null;for(const e of b.enemies){if(!e.alive)continue;const x=e.view?.x??e.x,y=e.view?.y??e.y;const d=Math.hypot(x-K.x,y-K.y);if(!m||d<m.d)m={d,x,y,dist:e.dist,vis:e.view?e.view.visible:null,depth:e.view?e.view.depth:null}}return m}")
    if s: log.append([i,round(s['d']),round(s['x']),round(s['y']),s['depth']])
    if s and k<3 and s['d']<hedef[k]:
      pg.screenshot(path=KD+'_t.png'); Image.open(KD+'_t.png').convert('RGB').crop((380,60,844,300)).resize((928,480),Image.LANCZOS).save(f'{KD}s2_844x390_kapiya_{hedef[k]}.jpg',quality=82); os.remove(KD+'_t.png'); k+=1
    if k>=3: break
  print(k,log[-6:],errs[:2]); br.close()
