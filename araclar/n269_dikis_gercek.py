import sys,os,json; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *; from PIL import Image
import numpy as np
KD='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/t270/notlar/inceleme/n269/'; os.makedirs(KD,exist_ok=True)
lib.URL='http://127.0.0.1:8796/index.html'
out={}
with sync_playwright() as p:
  for ad,w,h in (('844x390',844,390),('1050x450',1050,450)):
    br,pg,errs=acik(p,w,h)
    savas(pg,1); pg.wait_for_timeout(6000)
    pg.evaluate("()=>{const g=window.__game,b=g.scene.getScene('Battle'); b.enemies.length=0; g.scene.getScene('Hud').scene.setVisible(false); if(b.tabloVideoObj)b.tabloVideoObj.setVisible(false)}")
    pg.wait_for_timeout(500)
    q=pg.evaluate("""()=>{const g=window.__game,b=g.scene.getScene('Battle'),c=g.canvas.getBoundingClientRect(),cm=b.cameras.main,k=cm.zoom*c.width/g.scale.width,v=cm.worldView,G=b.genis,P=b.stage.tablo.genis_parcalar,tw=P[0].w+P[1].w,tx=g.textures;
      const sz=P.map(o=>{const s=tx.get(o.img).source[0];return [s.width,s.height]});
      return {maxTex:g.renderer.maxTextureSize,parca:P.map(o=>o.img),dokuPx:sz,sx:(G.x+G.w*P[0].w/tw-v.x)*k,zoom:cm.zoom,gl:g.renderer.type}}""")
    pg.screenshot(path=KD+'_t.png'); im=np.asarray(Image.open(KD+'_t.png').convert('RGB')).astype(float); os.remove(KD+'_t.png')
    x=int(round(q['sx'])); d=np.abs(np.diff(im,axis=1)).mean(axis=2)[60:330,:]   # yatay komsu fark profili
    col=d.mean(axis=0); yer=col[max(0,x-2):x+2].max() if 0<x<w-2 else None; kom=np.median(col[max(0,x-40):x+40]) if 0<x<w-2 else None
    Image.fromarray(im.astype('uint8')).save(KD+f'stage1_{ad}_parcali.jpg',quality=80)
    if 0<x<w: Image.fromarray(im.astype('uint8')).crop((max(0,x-60),90,min(w,x+60),250)).resize((480,640),Image.NEAREST).save(KD+f'stage1_{ad}_dikis_x4.jpg',quality=85)
    out[ad]=dict(q=q,dikis_x=x,dikis_sutun_fark=None if yer is None else round(float(yer),2),komsu_medyan=None if kom is None else round(float(kom),2),hata=errs[:2]); print(ad,out[ad],flush=True); br.close()
json.dump(out,open(KD+'dikis.json','w'),indent=1)
