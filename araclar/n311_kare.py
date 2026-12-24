# N311: avlu baglanmis haritada oyun-ici dolu kule karesi 3 ekran. python -X utf8 -E araclar/n311_kare.py <stageN_tur> <kisa>
import sys,os,json; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=os.path.join(KOK,'notlar','inceleme','n311'); lib.URL='http://127.0.0.1:8796/index.html'
key,kisa=sys.argv[1:3]; R={}
with sync_playwright() as p:
  for w,h in ((667,375),(844,390),(1050,450)):
    br,pg,errs=acik(p,w,h)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+key)
    savas(pg,sid); pg.wait_for_timeout(2500)
    ids=pg.evaluate("Object.keys(oe)"); order=['archer','fire','ballista','frost','storm']
    n=pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};return b.stage.buildSpots.length}")
    for i in range(n):
        t=order[i%5]; t=t if t in ids else ids[i%len(ids)]
        pg.evaluate("([i,t])=>{const b=window.__game.scene.getScene('Battle');b.build(i,t)}",[i,t])
    pg.wait_for_timeout(4500)
    R[f'{w}x{h}']=pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main;return {plaka:b.stage.buildSpots.length,kule:b.towers.length,zoom:c.zoom,G:b.castle&&b.castle.displayWidth,F:[b.castle&&b.castle.x,b.castle&&b.castle.y]}}"); R[f'{w}x{h}']['err']=errs[:3]
    pg.screenshot(path=os.path.join(OUT,f'{kisa}_dolu{os.environ.get('SFX','')}_{w}x{h}.jpg'),type='jpeg',quality=85); br.close()
json.dump(R,open(os.path.join(OUT,f'{kisa}_dolu.json'),'w'),indent=1); print(R)
