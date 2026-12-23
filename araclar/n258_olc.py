import sys, json, time; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
from lib import *
# h14d v1 resmi (1290x876) plaka merkezleri; dunya = (px*2304/1290, py*1536/876-240)
IMG=[(158,183),(472,224),(341,263),(346,332),(352,405),(507,373),(654,410),(540,462),(731,477),(356,478),(421,558),(536,588)]
def dunya(l): return [[round(x*2.2326-288),round(y*2.1918-432)] for x,y in l]
V1=dunya(IMG)
V2=dunya([q for q in IMG if q!=(158,183)]+[(205,300),(205,420)])
KROKI=[[1063,615],[703,363],[1411,663],[691,639],[1039,423],[703,231],[595,855],[1351,531],[703,507],[799,771],[979,867]]
DIZI={'v1':V1,'v2':V2,'kroki':KROKI}
MIX=['storm','alchemist','archer','eagle','rune']

RASTER="""([tipler,yuk])=>{
 const b=window.__game.scene.getScene('Battle'); b.gold=999999; b.paused=true;
 for(let i=0;i<b.towers.length;i++){ if(b.towers[i]){b.towers[i].sprite.destroy(); b.towers[i]=null} }
 b.stage.buildSpots.forEach((s,i)=>{ b.placeTower(i,tipler[i%tipler.length],3,undefined,true) }); return b.towers.length}"""
YUKLENDI="""()=>{const b=window.__game.scene.getScene('Battle'); let hep=true; for(const t of b.towers){ if(!t)continue; if(t.ezme){t.ezme.stop();t.ezme=null} t.insaT=0; t.insaGr&&t.insaGr.clear(); t.applyArt(); if(t.sprite.texture.key==='__MISSING')hep=false; t.sprite.setAlpha(1); t.insaImg&&t.insaImg.setVisible(false);} return hep}"""

OLC="""()=>{
 const g=window.__game,b=g.scene.getScene('Battle'),K=0.5,tw=b.towers;
 const bs=tw.map(t=>t.sprite.getBounds()); const X0=Math.floor(Math.min(...bs.map(r=>r.x)))-10, Y0=Math.floor(Math.min(...bs.map(r=>r.y)))-10;
 const X1=Math.ceil(Math.max(...bs.map(r=>r.right)))+10, Y1=Math.ceil(Math.max(...bs.map(r=>r.bottom)))+10;
 const W=Math.ceil((X1-X0)*K), H=Math.ceil((Y1-Y0)*K), cv=document.createElement('canvas'); cv.width=W; cv.height=H; const cx=cv.getContext('2d',{willReadFrequently:true});
 const M=[];
 tw.forEach((t,i)=>{ const s=t.sprite,fr=s.frame,img=fr.source.image; cx.clearRect(0,0,W,H); cx.save(); cx.translate((s.x-X0)*K,(s.y-Y0)*K); cx.scale(s.scaleX*(s.flipX?-1:1)*K,s.scaleY*K);
   cx.drawImage(img,fr.cutX,fr.cutY,fr.cutWidth,fr.cutHeight,-s.originX*s.width,-s.originY*s.height,s.width,s.height); cx.restore();
   const d=cx.getImageData(0,0,W,H).data, a=new Uint8Array(W*H); let n=0,top=1e9,bot=-1,sx=0; for(let p=0;p<W*H;p++){ if(d[p*4+3]>128){a[p]=1;n++; const y=(p/W)|0; if(y<top)top=y; if(y>bot)bot=y;} }
   M.push({a,n,top,bot,depth:s.depth,tex:s.texture.key}); });
 const out=[]; const order=tw.map((t,i)=>i);
 tw.forEach((t,i)=>{ const mi=M[i]; let vis=0,visTop=0,nTop=0; const kapl={}; const cut=mi.top+Math.round((mi.bot-mi.top)*0.35);
   for(let p=0;p<W*H;p++){ if(!mi.a[p])continue; const y=(p/W)|0; let ort=-1;
     for(let j=0;j<tw.length;j++){ if(j===i)continue; const mj=M[j]; if(mj.a[p] && (mj.depth>mi.depth || (mj.depth===mi.depth&&j>i))){ort=j;break;} }
     const ust=y<=cut; if(ust)nTop++; if(ort<0){vis++; if(ust)visTop++;} else kapl[ort]=(kapl[ort]||0)+1; }
   out.push({i,tip:t.def.id,x:Math.round(t.x),y:Math.round(t.y),opak_alan:mi.n,gorunen:+(vis/mi.n).toFixed(3),tepe_gorunen:+(visTop/Math.max(1,nTop)).toFixed(3),
     yuk:Math.round((mi.bot-mi.top)/K),tepe_y:Math.round(Y0+mi.top/K),kaplayan:Object.fromEntries(Object.entries(kapl).map(([j,c])=>[j,+(c/mi.n).toFixed(3)]))}); });
 // dokunma dogrulugu: her kulenin GORUNEN piksellerinde hitTower ne donuyor
 const dok=tw.map(()=>({tamam:0,yanlis:0,yok:0,yanl_kime:{}}));
 for(let i=0;i<tw.length;i++){ const mi=M[i];
   for(let py=mi.top; py<=mi.bot; py+=3){ for(let px=0; px<W; px+=3){ const p=py*W+px; if(!mi.a[p])continue; let ort=false;
       for(let j=0;j<tw.length;j++){ if(j===i)continue; const mj=M[j]; if(mj.a[p]&&(mj.depth>mi.depth||(mj.depth===mi.depth&&j>i))){ort=true;break;} } if(ort)continue;
       const h=(window.__hf?window.__hf(b,X0+px/K,Y0+py/K):b.hitTower(X0+px/K,Y0+py/K)); const d=dok[i]; if(h===i)d.tamam++; else if(h<0)d.yok++; else {d.yanlis++; d.yanl_kime[h]=(d.yanl_kime[h]||0)+1;} } } }
 out.forEach((o,i)=>o.dok=dok[i]);
 window.__M={M,X0,Y0,K,W,H,n:tw.length}; return {X0,Y0,out}}"""

SAHIP="""([x,y])=>{const q=window.__M; const px=Math.round((x-q.X0)*q.K),py=Math.round((y-q.Y0)*q.K); if(px<0||py<0||px>=q.W||py>=q.H) return -1; const p=py*q.W+px; let en=-1,ed=-1e18; q.M.forEach((m,j)=>{ if(m.a[p]){ const d=m.depth*1000+j; if(d>ed){ed=d;en=j} } }); return en}"""
OLDHIT="""()=>{const b=window.__game.scene.getScene('Battle'); b.hitTower=function(e,t){return this.towers.findIndex((s)=>s&&Math.abs(s.x-e)<70*KULE_OLCEK&&t>s.y-150*KULE_OLCEK&&t<s.y+70)}}"""
def kos(pw,w,h,ad,spots,tipler,dpr=1,ekran=None):
    br,pg,errs=acik(pw,w,h,dpr)
    savas(pg,28,spots)
    n=pg.evaluate(RASTER,[tipler,3]); 
    for _ in range(80):
        if pg.evaluate(YUKLENDI): break
        pg.wait_for_timeout(500)
    pg.wait_for_timeout(800); pg.evaluate(YUKLENDI)
    # kamera: oyuncunun gordugu varsayilan
    r=pg.evaluate(OLC)
    return br,pg,errs,r

HF_A="""(b,x,y)=>{let best=-1,bs=-1e9; b.towers.forEach((s,i)=>{ if(!s)return; const sp=s.sprite,dh=sp.displayHeight,dw=sp.displayWidth; const top=sp.y-sp.originY*dh;
  if(Math.abs(x-s.x)>0.34*dw||y<top+0.06*dh||y>s.y+70)return; const sc=s.y*1000+i; if(sc>bs){bs=sc;best=i}}); return best}"""
def ozet(r):
    t=y=n=0
    for o in r['out']:
        d=o['dok']; t+=d['tamam']; y+=d['yanlis']; n+=d['yok']
    s=t+y+n; return dict(tamam=round(t/s,3),yanlis=round(y/s,3),yok=round(n/s,3),ort_gorunen=round(sum(o['gorunen'] for o in r['out'])/len(r['out']),3),min_gorunen=min(o['gorunen'] for o in r['out']))
