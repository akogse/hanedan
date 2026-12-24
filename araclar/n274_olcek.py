import sys,os,json; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *; from olc import RASTER,YUKLENDI,MIX; from PIL import Image
KD='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/t270/notlar/inceleme/n270/n274/'; os.makedirs(KD,exist_ok=True)
OLC="""()=>{const g=window.__game,b=g.scene.getScene('Battle'),c=g.canvas.getBoundingClientRect(),cm=b.cameras.main,k=cm.zoom*c.width/g.scale.width,v=cm.worldView;
 const S=(x,y)=>[(x-v.x)*k,(y-v.y)*k]; const T=b.towers.filter(Boolean).map(t=>{const r=t.sprite.getBounds();return {x:Math.round((r.x-v.x)*k),y:Math.round((r.y-v.y)*k),w:Math.round(r.width*k),h:Math.round(r.height*k),tx:t.x,ty:t.y}});
 const ca=b.castle,cr=ca.getBounds(); const cw=ca.displayWidth*0.95*k,ch=ca.displayHeight*0.92*k;
 const spots=b.stage.buildSpots.map(q=>{const p=S(q.x,q.y+22);return [Math.round(p[0]),Math.round(p[1]),q.x,q.y]});
 return {k,zoom:cm.zoom,towers:T,kale:{x:cr.x*0+Math.round((cr.x-v.x)*k),y:Math.round((cr.y-v.y)*k),w:Math.round(cw),h:Math.round(ch),G:ca.displayWidth,bw:Math.round(cr.width*k),bh:Math.round(cr.height*k)},spots,G:b.genis.h}}"""
AD=sys.argv[1]; w,h=map(int,AD.split('x')); Q=sys.argv[2] if len(sys.argv)>2 else ''; TAG=sys.argv[3] if len(sys.argv)>3 else 'a'
lib.URL=f'http://127.0.0.1:8796/index.html{Q}'
with sync_playwright() as p:
  br,pg,errs=acik(p,w,h); savas(pg,2); pg.wait_for_timeout(2500)
  pg.evaluate(RASTER,[MIX,3])
  for _ in range(80):
    if pg.evaluate(YUKLENDI): break
    pg.wait_for_timeout(500)
  pg.wait_for_timeout(1500); pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.enemies.length=0}")
  r=pg.evaluate(OLC); T=r['towers']; mh=max(t['h'] for t in T); mw=max(t['w'] for t in T)
  k=r['kale']; print(AD,Q,'kule max h',mh,'max w',mw,'| kale h',k['h'],'w',k['w'],'G',round(k['G']),'| oran h',round(k['h']/mh,2),'w',round(k['w']/mw,2),'zoom',round(r['zoom'],3),errs[:1])
  pg.screenshot(path=KD+'_t.png'); im=Image.open(KD+'_t.png').convert('RGB'); os.remove(KD+'_t.png'); im.save(f'{KD}h02_{AD}_{TAG}.jpg',quality=82)
  json.dump(r,open(f'{KD}h02_{AD}_{TAG}.json','w'))
  br.close()
