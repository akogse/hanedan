# N295: kale boyu ornegi, dolu savas karesi (844x390, 1:1): A = bugunku hal (G_max), B = kale ekran siniri (G_hedef) onizleme + yeni avlu tabani ince cerceve.
# Kalici degisiklik yok: B runtime override (n278AV.kmax=1e9 / n278AV kurulumu). Kullanim: python -X utf8 -E araclar/n295_ab.py <harita> [WxH] [WARM_sn]
import sys,os,json; sys.path.insert(0,os.environ.get('LIBDIR','C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w'))
import lib; from lib import *
from PIL import Image, ImageDraw
hm=sys.argv[1]; GH=float(os.environ.get('GH','0')) or 1e9; w,h=map(int,(sys.argv[2] if len(sys.argv)>2 else '844x390').split('x')); WARM=float(sys.argv[3]) if len(sys.argv)>3 else 14
lib.URL='http://127.0.0.1:8796/index.html'
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=os.path.join(KOK,'notlar','inceleme','n295')
B_JS="""()=>{const b=window.__game.scene.getScene('Battle'),c=b.castle; if(!b.n278AV) b.n278AV={F:{x:c.x,y:c.y},KF:[c.originX,c.originY],G0:c.displayWidth,kmin:null,kmax:%GH%,GL:null}; else {b.n278AV.kmax=%GH%;b.n278AV.kmin=null}; b.n278Kale(); return b.n278Log}"""
FR_JS="""()=>{const b=window.__game.scene.getScene('Battle'),c=b.castle,G=c.displayWidth,KF=[c.originX,c.originY];
 const cx=c.x+(0.514-KF[0])*G, yb=c.y+(0.96-KF[1])*G; const g=b.add.graphics().setDepth(5000); g.lineStyle(2/b.cameras.main.zoom,0x3aa0ff,1);
 g.strokeRect(cx-0.45*G,yb-0.33*G,0.9*G,0.33*G); b.__fr=g; return {G:G,cx:cx,yb:yb}}"""
B_JS=B_JS.replace('%GH%',str(GH))
ISIK_JS="""()=>{const b=window.__game.scene.getScene('Battle'),c=b.castle,T=b.stage.tablo,G=c.displayWidth,KF=[c.originX,c.originY],BB=[0.0333,0.0258,0.9942,0.96];
 const ky=kaleKapiYuva(c.texture.key); const bx0=c.x+(BB[0]-KF[0])*G,bx1=c.x+(BB[2]-KF[0])*G,by0=c.y+(BB[1]-KF[1])*G,by1=c.y+(BB[3]-KF[1])*G;
 const ic=b.stage.buildSpots.filter(q=>q.x>bx0&&q.x<bx1&&q.y>by0&&q.y<by1).length;
 let dmin=1e9; for(const q of b.stage.buildSpots){const dx=Math.max(bx0-q.x,0,q.x-bx1),dy=Math.max(by0-q.y,0,q.y-by1);dmin=Math.min(dmin,Math.hypot(dx,dy))}
 const P0=b.paths[0].pts,D=P0[P0.length-2];
 return {tint:c.tintTopLeft,tablo_kaleTint:T.kaleTint??null,kiOk:!!c.kiOk,pre:c.preFX&&c.preFX.list.length,kaleIsik:T.kaleIsik||null,G:Math.round(G),F:[Math.round(c.x),Math.round(c.y)],kapiMerkez:[Math.round(c.x+(ky[0]-KF[0])*G*(c.flipX?-1:1)),Math.round(c.y+(ky[1]-KF[1])*G)],yolSon:[Math.round(D.x),Math.round(D.y)],plaka_kale_kutusu_ici:ic,plaka_en_yakin:Math.round(dmin)}}"""
SON={}
with sync_playwright() as p:
  for var in ('A','B'):
    br,pg,errs=acik(p,w,h)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+hm)
    savas(pg,sid); pg.wait_for_timeout(2500)
    if var=='B': SON['B']=pg.evaluate(B_JS)
    plan=pg.evaluate("""(NK)=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};const P=b.paths[0].pts;
      const sp=b.stage.buildSpots.map((q,i)=>{let d=1e9;for(const r of P){d=Math.min(d,Math.hypot(q.x-r.x,(q.y-r.y)*1.15))};return [i,d,q.x]}).filter(a=>a[1]<190).sort((a,c)=>c[2]-a[2]);
      return sp.slice(0,NK)}""",8)
    ids=pg.evaluate("Object.keys(oe)"); order=['archer','fire','ballista','frost','storm','archer','fire','ballista']
    for i,(idx,d,x) in enumerate(plan):
        t=order[i%len(order)]; t=t if t in ids else ids[i%len(ids)]
        pg.evaluate("([i,t])=>{const b=window.__game.scene.getScene('Battle');b.build(i,t)}",[idx,t])
    pg.wait_for_timeout(3000)
    pg.evaluate("()=>{const g=window.__game,b=g.scene.getScene('Battle'); b.gold=240; b.n260Tur=false; b.waves.index=-1; b.startNextWave(true); g.loop.sleep(); window.__T=g.loop.time||performance.now()}")
    for i in range(int(WARM*30)): pg.evaluate("()=>{const g=window.__game; window.__T+=1000/30; g.step(window.__T,1000/30)}")
    if var=='B': SON['fr']=pg.evaluate(FR_JS)
    else: SON['A']=pg.evaluate("()=>window.__game.scene.getScene('Battle').n278Log||null"); SON['A_G']=pg.evaluate("()=>window.__game.scene.getScene('Battle').castle.displayWidth")
    pg.evaluate("()=>{const g=window.__game; window.__T+=1000/30; g.step(window.__T,1000/30)}")
    SON[var+'_isik']=pg.evaluate(ISIK_JS)
    pg.screenshot(path=os.path.join(OUT,f'_{hm}_{var}.png'))
    SON[var+'_n']=pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');return [b.towers.length,b.enemies.filter(e=>e.alive).length,b.castle.displayWidth]}")
    SON[var+'_err']=errs[:2]
    br.close()
a=Image.open(os.path.join(OUT,f'_{hm}_A.png')).convert('RGB'); b=Image.open(os.path.join(OUT,f'_{hm}_B.png')).convert('RGB')
bar=26; im=Image.new('RGB',(a.width+b.width+6,a.height+bar),(20,20,20)); im.paste(a,(0,bar)); im.paste(b,(a.width+6,bar))
d=ImageDraw.Draw(im); d.text((6,6),f'A: bugunku (kale G={SON["A_n"][2]:.0f})',fill=(255,230,150)); d.text((a.width+12,6),f'B: ekran siniri onizleme (kale G={SON["B_n"][2]:.0f}); mavi = yeni avlu tabani 0.90G x 0.33G (onizleme, avlu genislemedi)',fill=(120,190,255))
im.save(os.path.join(OUT,f'{hm}_AB.jpg'),quality=92); b.save(os.path.join(OUT,f'{hm}_B.jpg'),quality=92); json.dump(SON,open(os.path.join(OUT,f'{hm}_olcum.json'),'w'),ensure_ascii=False,indent=1); print(hm,json.dumps({k:SON[k] for k in ('A_isik','B_isik')})[:1100]); os.remove(os.path.join(OUT,f'_{hm}_A.png')); os.remove(os.path.join(OUT,f'_{hm}_B.png'))
