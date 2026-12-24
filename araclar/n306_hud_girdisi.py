# N307: kale alt HUD girdisi kanit karesi. Kullanim: python -X utf8 -E araclar/n306_hud_girdisi.py <harita>  -> n306/hud_<harita>_<WxH>.jpg + json (kale govdesi alt kenari, alt HUD siniri, girinti px, plakalarin en alt kenari)
import sys,os,json; sys.path.insert(0,os.environ.get('LIBDIR','C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w'))
import lib; from lib import *
from PIL import Image, ImageDraw
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=os.path.join(KOK,'notlar','inceleme','n306'); os.makedirs(OUT,exist_ok=True)
hm=sys.argv[1]; lib.URL='http://127.0.0.1:8796/index.html'; SON={}
JS="""()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,k=c.zoom*window.__game.canvas.clientWidth/window.__game.scale.width/c.zoom,ca=b.castle,v=c.worldView,s=window.__game.canvas.clientWidth/window.__game.scale.width;
 const sx=(x)=>(x-v.x)*c.zoom*s, sy=(y)=>(y-v.y)*c.zoom*s; const G=ca.displayWidth, KF=[ca.originX,ca.originY];
 const botB=ca.y+(0.96-KF[1])*G, topB=ca.y+(0.0258-KF[1])*G;
 const pl=b.stage.buildSpots.map(q=>({x:q.x,y:q.y,sy:sy(q.y+53),sx:sx(q.x)}));
 return {zoom:c.zoom,s:s,G:G,F:[sx(ca.x),sy(ca.y)],kaleAlt:sy(botB),kaleUst:sy(topB),kaleSol:sx(ca.x+(0.0333-KF[0])*G),kaleSag:sx(ca.x+(0.9942-KF[0])*G),plakaAltMax:Math.max(...pl.map(p=>p.sy)),H:window.__game.canvas.clientHeight}}"""
with sync_playwright() as p:
  for w,h in ((667,375),(844,390),(1050,450)):
    br,pg,errs=acik(p,w,h)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+hm)
    savas(pg,sid); pg.wait_for_timeout(3000)
    r=pg.evaluate(JS); pg.screenshot(path=os.path.join(OUT,'_t.png')); br.close()
    hud=r['H']-150*r['H']/1080; r['alt_hud_siniri']=hud; r['girinti_px']=round(max(0,r['kaleAlt']-hud),1); r['girinti_tasarim_px']=round(max(0,r['kaleAlt']-hud)*1080/r['H'],1); SON[f'{w}x{h}']=r
    im=Image.open(os.path.join(OUT,'_t.png')).convert('RGB'); d=ImageDraw.Draw(im)
    d.line([0,hud,w,hud],fill=(255,0,0),width=1); d.line([0,r['kaleAlt'],w,r['kaleAlt']],fill=(255,255,0),width=1); d.rectangle([r['kaleSol'],r['kaleUst'],r['kaleSag'],r['kaleAlt']],outline=(0,255,255),width=1)
    d.text((4,hud-12),f'alt HUD siniri (kirmizi); kale govdesi alt (sari); girinti {r["girinti_px"]}px',fill=(255,255,255)); im.save(os.path.join(OUT,f'hud_{hm}_{w}x{h}.jpg'),quality=88); os.remove(os.path.join(OUT,'_t.png'))
json.dump(SON,open(os.path.join(OUT,f'hud_{hm}.json'),'w'),indent=1); print({k:(v['girinti_px'],round(v['plakaAltMax']),round(v['kaleAlt']),round(v['alt_hud_siniri'])) for k,v in SON.items()})
