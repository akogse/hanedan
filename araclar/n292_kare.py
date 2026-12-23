import sys,os,json; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
KD=os.environ.get('KD','C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/t270/notlar/inceleme/n289/e/'); lib_q=os.environ.get('Q',''); os.makedirs(KD,exist_ok=True)
EKR={'844x390':(844,390),'667x375':(667,375),'1050x450':(1050,450)}
OLC="""()=>{const g=window.__game,b=g.scene.getScene('Battle'),c=g.canvas.getBoundingClientRect(),cm=b.cameras.main,k=cm.zoom*c.width/g.scale.width,v=cm.worldView,h=c.height,w=c.width,t=b.stage.tablo;
 const bgs=b.children.list.filter(o=>o.texture&&o.type==='Image'&&o.displayWidth>1500&&/^tablo_|^harita_/.test(o.texture.key));
 let r=null;if(bgs.length){const bb=bgs.map(o=>o.getBounds());r={x:Math.min(...bb.map(q=>q.x)),y:Math.min(...bb.map(q=>q.y)),right:Math.max(...bb.map(q=>q.right)),bottom:Math.max(...bb.map(q=>q.bottom))};r.width=r.right-r.x;r.height=r.bottom-r.y}
 const bg=bgs[0]||null;
 const S=(x,y)=>[(x-v.x)*k,(y-v.y)*k];
 let out=null,seam=null,sp=[],cast=null;
 if(r){const x0=Math.max(v.x,r.x),x1=Math.min(v.right,r.right),y0=Math.max(v.y,r.y),y1=Math.min(v.bottom,r.bottom);
   const ia=Math.max(0,x1-x0)*Math.max(0,y1-y0);out=+(1-ia/(v.width*v.height)).toFixed(4);
   const gx=+(t.genis_resim||0),gy=+(t.genis_resim_y||0);
   seam={L:S(r.x+gx,0)[0],R:S(r.right-gx,0)[0],T:S(0,r.y+gy)[1],B:S(0,r.bottom-gy)[1],img:[r.x,r.y,r.width,r.height].map(Math.round),tex:bg.texture.key,
     parca:(t.genis_parcalar&&t.genis_parcalar.length>1)?S(r.x+r.width*t.genis_parcalar[0].w/t.genis_parcalar.reduce((a,q)=>a+q.w,0),0)[0]:null}}
 const MU=MENU_UST*h/1080,MA=MENU_ALT*h/1080;
 (t.spots||[]).forEach((q,i)=>{const s=S(q.x,q.y);const sy=s[1]+22*k*0;const dis=r?(q.x<r.x||q.x>r.right||q.y<r.y||q.y>r.bottom):null;
   sp.push([i+1,Math.round(s[0]),Math.round(s[1]),dis,s[1]<MU+20,s[1]>h-MA,s[0]<0||s[0]>w])});
 const ca=b.castle; if(ca){const s=S(ca.x,ca.y);cast=[Math.round(s[0]),Math.round(s[1]),r?(ca.x<r.x||ca.x>r.right||ca.y<r.y||ca.y>r.bottom):null]}
 return {z:+cm.zoom.toFixed(3),bplus:!!b.n260Bant,bant:b.n260Bant||null,out,seam,spots:sp,cast,MU:Math.round(MU),MA:Math.round(MA),w,h,hv:[v.x,v.y,v.width,v.height].map(Math.round)}}"""
OUTF="""()=>{const g=window.__game,b=g.scene.getScene('Battle'),cm=b.cameras.main,v=cm.worldView;
 const bgs=b.children.list.filter(o=>o.texture&&o.type==='Image'&&o.displayWidth>1500&&/^tablo_|^harita_/.test(o.texture.key));
 let r=null;if(bgs.length){const bb=bgs.map(o=>o.getBounds());r={x:Math.min(...bb.map(q=>q.x)),y:Math.min(...bb.map(q=>q.y)),right:Math.max(...bb.map(q=>q.right)),bottom:Math.max(...bb.map(q=>q.bottom))};r.width=r.right-r.x;r.height=r.bottom-r.y}
 
 const x0=Math.max(v.x,r.x),x1=Math.min(v.right,r.right),y0=Math.max(v.y,r.y),y1=Math.min(v.bottom,r.bottom);
 return 1-Math.max(0,x1-x0)*Math.max(0,y1-y0)/(v.width*v.height)}"""
hm=sys.argv[1]; ekr=sys.argv[2].split(','); res={}
lib.URL='http://127.0.0.1:8796/index.html'+os.environ.get('Q','')
with sync_playwright() as p:
  for ad in ekr:
    w,h=EKR[ad]; br,pg,errs=acik(p,w,h)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+hm)
    savas(pg,sid); pg.wait_for_timeout(2500)
    o=pg.evaluate(OLC); pg.screenshot(path=KD+f'{hm}_{ad}_acilis.jpg',type='jpeg',quality=72)
    mx=o['out']
    o['tur_out_max']=round(mx,4); o['err']=errs[:1]; res[ad]=o
    br.close()
json.dump(res,open(KD+f'{hm}.json','w'),ensure_ascii=False)
for ad,o in res.items():
  hud=[s[0] for s in o['spots'] if s[4] or s[5]]; dis=[s[0] for s in o['spots'] if s[3] or s[6]]
  print(hm,ad,'z',o['z'],'B+',o['bplus'],'out acilis',o['out'],'tur max',o['tur_out_max'],'hud',hud,'resimdisi/ekrandisi',dis,'kale',o['cast'],o['err'])
