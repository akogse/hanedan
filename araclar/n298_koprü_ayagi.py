# N298: kale koprusu ayagi (yol ucu F) bolgesi 2x kirpma + sayisal dE (CIE76). Kullanim: python -X utf8 -E araclar/n298_koprü_ayagi.py <harita_anahtari>
# Sakin kare (dalga yok), 844x390 dpr 2. Cikti: notlar/inceleme/n298/koprü_ayagi/<harita>.jpg (400x300 px = 200x150 css px) ve n298/koprü_ayagi/<harita>.json
import sys,os,json,math; sys.path.insert(0,os.environ.get('LIBDIR','C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w'))
import lib; from lib import *
from PIL import Image
import numpy as np
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O=os.path.join(KOK,'notlar','inceleme','n298','koprü_ayagi'); os.makedirs(O,exist_ok=True)
hm=sys.argv[1]; lib.URL='http://127.0.0.1:8796/index.html'
POS="""()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,cv=window.__game.canvas,k=c.zoom*cv.clientWidth/window.__game.scale.width,v=c.worldView,ca=b.castle,G=ca.displayWidth,P=b.paths[0],L=P.length;
 const sc=(x,y)=>[(x-v.x)*k,(y-v.y)*k]; const e=P.at(L-6),q=P.at(Math.max(0,L-70));
 return {F:sc(ca.x,ca.y),yolSon:sc(e.x,e.y),yol40:sc(q.x,q.y),G:G,k:k,flip:ca.flipX,avlu:!!(b.stage.tablo&&b.stage.tablo.avlu),ox:ca.originX,oy:ca.originY}}"""
def lab(rgb):
    c=np.array(rgb,float)/255; c=np.where(c>0.04045,((c+0.055)/1.055)**2.4,c/12.92)
    M=np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]]); xyz=M@c/np.array([0.95047,1,1.08883])
    f=np.where(xyz>0.008856,np.cbrt(xyz),7.787*xyz+16/116); return np.array([116*f[1]-16,500*(f[0]-f[1]),200*(f[1]-f[2])])
def patch(im,x,y,r=5):
    a=np.asarray(im.convert('RGB')).astype(float); X=int(x*2);Y=int(y*2); r*=2
    h,w=a.shape[:2]; return a[max(0,Y-r):min(h,Y+r),max(0,X-r):min(w,X+r)].reshape(-1,3).mean(0)
with sync_playwright() as p:
    br,pg,errs=acik(p,844,390,2)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+hm)
    savas(pg,sid); pg.wait_for_timeout(2500)
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'),h=b.hero; if(h){for(const k of Object.keys(h)){const o=h[k]; if(o&&typeof o==='object'&&o.setVisible&&o.scene===b) o.setVisible(false)} h.setVisible&&h.setVisible(false)}}")
    r=pg.evaluate(POS); fx,fy=r['F']; tmp=os.path.join(O,'_t.png')
    pg.screenshot(path=tmp); vis=Image.open(tmp).copy()
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.castle.setVisible(false); b.kaleGolge&&b.kaleGolge.setVisible(false); b.kozHale&&b.kozHale.setVisible(false); b.kaleZemin&&b.kaleZemin.setVisible(false); b.children.list.filter(o=>o.texture&&/^kale_yolu_|^kale_zemin/.test(o.texture.key)).forEach(o=>o.setVisible(false))}")
    pg.wait_for_timeout(400); pg.screenshot(path=tmp); bg=Image.open(tmp).copy(); os.remove(tmp)
    s=r['k']; G=r['G']; sgn=-1 if r['flip'] else 1
    yolPt=(r['yol40'][0],r['yol40'][1]); kop=(fx+sgn*0.03*G*s/ (1) , fy-0.025*G*s)
    A=lab(patch(bg,*yolPt)); B=lab(patch(vis,*kop)); C=lab(patch(bg,fx,fy))
    dE=float(np.linalg.norm(A-B)); dE_zemin=float(np.linalg.norm(A-C))
    cx=max(100,min(844-100,fx)); cy=max(75,min(390-75,fy))
    box=(int((cx-100)*2),int((cy-75)*2),int((cx+100)*2),int((cy+75)*2)); vis.crop(box).convert('RGB').save(os.path.join(O,hm+'.jpg'),quality=90)
    out={'harita':hm,'F_ekran':[round(fx),round(fy)],'dE_yol_kopru':round(dE,1),'dE_yol_zemin_F_altinda':round(dE_zemin,1),'yol40_rgb':[round(x) for x in patch(bg,*yolPt)],'kopru_rgb':[round(x) for x in patch(vis,*kop)],'avlu':r['avlu'],'err':errs[:2]}
    json.dump(out,open(os.path.join(O,hm+'.json'),'w'),ensure_ascii=False); print(json.dumps(out,ensure_ascii=False),flush=True)
    br.close()
