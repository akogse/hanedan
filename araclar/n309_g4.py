# N309: h04d G4 kulesi kaleyi/kapiyi kapatiyor mu. Dolu kule karesi + G4 kule sprite sinirlari vs kale govdesi/kapi (ekran px). python -X utf8 -E araclar/n309_g4.py <yuva.json> <G4 yuva no (1-tabanli)>
import sys,os,json; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
from PIL import Image, ImageDraw
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=os.path.join(KOK,'notlar','inceleme','n306'); lib.URL='http://127.0.0.1:8796/index.html'
yuva=json.load(open(sys.argv[1])); g4=int(sys.argv[2])-1; R={}
JS="""(g)=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,k=window.__game.canvas.clientWidth/window.__game.scale.width,v=c.worldView,ca=b.castle;
const S=(x,y)=>[(x-v.x)*c.zoom*k,(y-v.y)*c.zoom*k]; const t=b.towers.find(q=>Math.abs(q.x-b.stage.buildSpots[g].x)<3&&Math.abs(q.y-b.stage.buildSpots[g].y)<40)||null;
let tb=null; if(t){const o=(t.sprite||t.img||t.body||t).getBounds?(t.sprite||t.img||t.body||t).getBounds():null; if(o){const a=S(o.x,o.y),d=S(o.right,o.bottom);tb=[a[0],a[1],d[0],d[1]]}}
const G=ca.displayWidth,KF=[ca.originX,ca.originY],L=ca.x-KF[0]*G,T=ca.y-KF[1]*G; const b0=S(L+0.0333*G,T+0.0258*G),b1=S(L+0.9942*G,T+0.96*G); const door=S(L+0.3*G,T+0.77*G);
return {zoom:c.zoom,G:G,castle:[ca.x,ca.y],kule_kutu:tb,kale_kutu:[b0[0],b0[1],b1[0],b1[1]],kapi:door,g4:S(b.stage.buildSpots[g].x,b.stage.buildSpots[g].y),n:b.towers.length}}"""
with sync_playwright() as p:
  for w,h in ((844,390),(667,375)):
    br,pg,errs=acik(p,w,h)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_stage4_donus')
    pg.evaluate("(sp)=>{TABLO.harita_stage4_donus.spots=sp.map(q=>b(q[0],q[1]))}",yuva)
    savas(pg,sid); pg.wait_for_timeout(2500)
    ids=pg.evaluate("Object.keys(oe)"); order=['archer','fire','ballista','frost','storm']
    n=pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};return b.stage.buildSpots.length}")
    for i in range(n):
        t=order[i%5]; t=t if t in ids else ids[i%len(ids)]
        pg.evaluate("([i,t])=>{const b=window.__game.scene.getScene('Battle');b.build(i,t)}",[i,t])
    pg.wait_for_timeout(4500); r=pg.evaluate(JS,g4); R[f'{w}x{h}']=r
    f=os.path.join(OUT,f'_g4_{w}.png'); pg.screenshot(path=f); br.close()
    im=Image.open(f).convert('RGB'); d=ImageDraw.Draw(im)
    if r['kule_kutu']: d.rectangle(r['kule_kutu'],outline=(255,255,0))
    d.rectangle(r['kale_kutu'],outline=(0,255,255)); d.ellipse([r['kapi'][0]-4,r['kapi'][1]-4,r['kapi'][0]+4,r['kapi'][1]+4],outline=(255,0,0),width=2)
    im.save(os.path.join(OUT,f'h04d_G4_{w}x{h}.jpg'),quality=88); os.remove(f)
json.dump(R,open(os.path.join(OUT,'h04d_G4.json'),'w'),indent=1,default=str); print(json.dumps(R,default=str)[:1500])
