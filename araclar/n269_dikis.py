import sys,os,json; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *; from PIL import Image, ImageChops
import numpy as np
KD='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n258/notlar/inceleme/n269/'; os.makedirs(KD,exist_ok=True)
lib.URL='http://127.0.0.1:8794/index.html'
GIZLE="()=>{const b=window.__game.scene.getScene('Battle'); if(b.tabloVideoObj)b.tabloVideoObj.setVisible(false); window.__game.scene.getScene('Hud').scene.setVisible(false); b.enemies.length=0}"
def hazir(pg): ok(pg,BAT,120000); pg.wait_for_timeout(2500)
res={}
with sync_playwright() as p:
  for hm in sys.argv[1].split(','):
    for ad,w,h in (('844x390',844,390),):
        br,pg,errs=acik(p,w,h)
        sid=pg.evaluate("(key)=>{for(let i=1;i<=32;i++){const e=bolumBul(i); if(haritaTam(e)===key) return i} return null}",hm)
        savas(pg,sid); pg.evaluate(GIZLE); pg.wait_for_timeout(600)
        pg.screenshot(path=KD+'_a.png')
        info=pg.evaluate("""(k)=>{const g=window.__game,T=TABLO[k],tx=g.textures,src=tx.get(T.img).getSourceImage(),W=src.width,H=src.height,cut=Math.round(W*0.47),L=T.sw+2*(T.ex||0);
          const mk=(n,x0,x1)=>{const c=tx.createCanvas(n,x1-x0,H),cx=c.getContext(); cx.drawImage(src,x0,0,x1-x0,H,0,0,x1-x0,H); c.refresh()}; mk('sp_a',0,cut); mk('sp_b',cut,W);
          T.genis_parcalar=[{img:'sp_a',w:L*cut/W},{img:'sp_b',w:L*(W-cut)/W}];
          const r=g.renderer; return {maxTex:r.maxTextureSize,W,H,cut,parca:[cut,W-cut],L}}""",HAR:=hm) if False else None
        info=pg.evaluate("""(k)=>{const g=window.__game,T=TABLO[k],tx=g.textures,src=tx.get(T.img).getSourceImage(),W=src.width,H=src.height,cut=Math.round(W*0.47),L=T.sw+2*(T.ex||0);
          const mk=(n,x0,x1)=>{const c=tx.createCanvas(n,x1-x0,H),cx=c.getContext(); cx.drawImage(src,x0,0,x1-x0,H,0,0,x1-x0,H); c.refresh()}; mk('sp_a',0,cut); mk('sp_b',cut,W);
          T.genis_parcalar=[{img:'sp_a',w:L*cut/W},{img:'sp_b',w:L*(W-cut)/W}];
          const r=g.renderer; return {maxTex:r.maxTextureSize,W,H,cut,L}}""",hm)
        savas(pg,sid); pg.evaluate(GIZLE); pg.wait_for_timeout(600)
        sx=pg.evaluate("""()=>{const g=window.__game,b=g.scene.getScene('Battle'),c=g.canvas.getBoundingClientRect(),cm=b.cameras.main,k=cm.zoom*c.width/g.scale.width,v=cm.worldView,G=b.genis,P=b.stage.tablo.genis_parcalar,tw=P[0].w+P[1].w; return {x:(G.x+G.w*P[0].w/tw-v.x)*k,parcali:b.children.list.filter(o=>o.depth===-1020).length,zoom:cm.zoom}}""")
        pg.screenshot(path=KD+'_b.png')
        A=np.asarray(Image.open(KD+'_a.png').convert('RGB')).astype(int); B=np.asarray(Image.open(KD+'_b.png').convert('RGB')).astype(int)
        d=np.abs(A-B).mean(axis=2); x=int(round(sx['x'])); sol=d[:,max(0,x-3):x+4].mean() if 0<=x<w else None; genel=d[60:330,:].mean()
        Image.open(KD+'_b.png').convert('RGB').crop((max(0,x-80),100,min(w,x+80),260)).resize((480,480),Image.NEAREST).save(KD+f'{hm}_{ad}_dikis_x3.jpg',quality=85)
        Image.open(KD+'_b.png').convert('RGB').save(KD+f'{hm}_{ad}_parcali.jpg',quality=75); Image.open(KD+'_a.png').convert('RGB').save(KD+f'{hm}_{ad}_tek.jpg',quality=75)
        os.remove(KD+'_a.png'); os.remove(KD+'_b.png')
        res[hm+'_'+ad]=dict(info=info,sx=sx,dikis_farki=None if sol is None else round(float(sol),3),genel_fark=round(float(genel),3),hata=errs[:2]); print(hm,res[hm+'_'+ad],flush=True); br.close()
json.dump(res,open(KD+'dikis.json','w'),indent=1)
