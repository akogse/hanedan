# N293: giris-portre uzakligi (alpha olmadan): acilis (home) kamerasinda yol baslangicinin ekrandaki yeri portre halkasina gore.
# Kullanim: python -X utf8 -E araclar/n293_giris.py <harita_anahtari> 844x390,667x375,1050x450 [?bayrak]   (n249_w/lib.py gerekir)
# sd: halka kenarina ekran px uzakligi (+ disarida); vis: ekran ici ve HUD cubuklari arasi; d40: yolda sd>=40 ve gorunur olan ilk mesafe (dunya birimi)
import sys,os,json; sys.path.insert(0,os.environ.get('LIBDIR','C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w'))
import lib; from lib import *
EKR={'844x390':(844,390),'667x375':(667,375),'1050x450':(1050,450)}
hm=sys.argv[1]; ekr=sys.argv[2].split(','); Q=sys.argv[3] if len(sys.argv)>3 else ''
lib.URL='http://127.0.0.1:8796/index.html'+Q
OLC="""()=>{const g=window.__game,b=g.scene.getScene('Battle'),c=g.canvas,cm=b.cameras.main,k=cm.zoom*c.clientWidth/g.scale.width,v=cm.worldView,HK=c.clientHeight/1080,W=c.clientWidth,H=c.clientHeight;
 const MU=110*HK,MA=150*HK; const out=[];
 for(const P of b.paths){let r={n:Math.round(P.length),s0:null,vis0:null,dv:null,sdv:null,d40:null};
  for(let d=0;d<=Math.min(P.length,1500);d+=5){const a=P.at(d),x=(a.x-v.x)*k,y=(a.y-v.y)*k,sd=Math.hypot(x-153*HK,y-930*HK)-140*HK,vis=x>=0&&x<=W&&y>=MU&&y<=H-MA;
   if(d==0){r.s0=Math.round(sd);r.vis0=vis;r.p0=[Math.round(x),Math.round(y)]}
   if(vis&&r.dv===null){r.dv=d;r.sdv=Math.round(sd)} if(vis&&sd>=40&&r.d40===null)r.d40=d}
  out.push(r)}
 return {z:+cm.zoom.toFixed(3),bplus:!!b.n260Bant,solma:!!b.n275Solma,yollar:out}}"""
with sync_playwright() as p:
  for ad in ekr:
    w,h=EKR[ad]; br,pg,errs=acik(p,w,h)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+hm)
    savas(pg,sid); pg.wait_for_timeout(1500)
    print(json.dumps({'harita':hm,'ekran':ad,'q':Q,**pg.evaluate(OLC)}),flush=True)
    br.close()
