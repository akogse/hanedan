# N300b: h10t ONCE/SONRA 844x390 dolu kule karesi. SONRA = yuva 1 kaldirilmis (runtime TABLO override, kalici yazim YOK). Kullanim: python -X utf8 -E araclar/n300b_once_sonra.py [WxH]
import sys,os,json; sys.path.insert(0,os.environ.get('LIBDIR','C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w'))
import lib; from lib import *
from PIL import Image, ImageDraw
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=os.path.join(KOK,'notlar','inceleme','n300'); os.makedirs(OUT,exist_ok=True)
w,h=map(int,(sys.argv[1] if len(sys.argv)>1 else '844x390').split('x')); lib.URL='http://127.0.0.1:8796/index.html'
sonra=json.load(open(os.path.join(OUT,'h10t_yuva_sonra.json')))
R={}
with sync_playwright() as p:
  for var in ('once','sonra'):
    br,pg,errs=acik(p,w,h)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_stage10_tam')
    if var=='sonra': pg.evaluate("(sp)=>{TABLO.harita_stage10_tam.spots=sp.map(q=>b(q[0],q[1]))}",sonra)
    savas(pg,sid); pg.wait_for_timeout(2500)
    ids=pg.evaluate("Object.keys(oe)"); order=['archer','fire','ballista','frost','storm','archer','fire','ballista']
    n=pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};return b.stage.buildSpots.length}")
    for i in range(n):
        t=order[i%len(order)]; t=t if t in ids else ids[i%len(ids)]
        pg.evaluate("([i,t])=>{const b=window.__game.scene.getScene('Battle');b.build(i,t)}",[i,t])
    pg.wait_for_timeout(3000)
    R[var]=pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');return {plaka:b.stage.buildSpots.length,kule:b.towers.length,zoom:b.cameras.main.zoom}}"); R[var]['err']=errs[:2]
    pg.screenshot(path=os.path.join(OUT,f'_{var}.png')); br.close()
a=Image.open(os.path.join(OUT,'_once.png')).convert('RGB'); b=Image.open(os.path.join(OUT,'_sonra.png')).convert('RGB')
bar=24; im=Image.new('RGB',(a.width+b.width+6,a.height+bar),(20,20,20)); im.paste(a,(0,bar)); im.paste(b,(a.width+6,bar)); d=ImageDraw.Draw(im)
d.text((6,6),f'ONCE: {R["once"]["plaka"]} plaka, {R["once"]["kule"]} kule',fill=(255,230,150)); d.text((a.width+12,6),f'SONRA: yuva 1 (1124,397) kaldirildi; {R["sonra"]["plaka"]} plaka, {R["sonra"]["kule"]} kule',fill=(120,190,255))
im.save(os.path.join(OUT,'h10t_once_sonra.jpg'),quality=90); os.remove(os.path.join(OUT,'_once.png')); os.remove(os.path.join(OUT,'_sonra.png')); json.dump(R,open(os.path.join(OUT,'h10t_once_sonra.json'),'w'),indent=1); print(R)
