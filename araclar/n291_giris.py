import sys,os,json; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
EKR={'844x390':(844,390),'667x375':(667,375),'1050x450':(1050,450)}
hm=sys.argv[1]; ekr=sys.argv[2].split(','); Q=sys.argv[3] if len(sys.argv)>3 else ''
lib.URL='http://127.0.0.1:8796/index.html'+Q
OLC="""()=>{const g=window.__game,b=g.scene.getScene('Battle'),c=g.canvas,cm=b.cameras.main,k=cm.zoom*c.clientWidth/g.scale.width,v=cm.worldView,HK=c.clientHeight/1080;
 return b.enemies.filter(e=>e.alive&&e.dist<700).map(e=>[Math.hypot((e.x-v.x)*k-153*HK,(e.y-v.y)*k-930*HK)-140*HK,e.view.alpha,e.dist])}"""
with sync_playwright() as p:
  for ad in ekr:
    w,h=EKR[ad]; br,pg,errs=acik(p,w,h)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+hm)
    savas(pg,sid); pg.wait_for_timeout(2000)
    pg.evaluate("()=>{const g=window.__game,b=g.scene.getScene('Battle'); b.n260Tur=false; b.waves.index=-1; b.startNextWave(true); g.loop.sleep(); window.__T=g.loop.time||performance.now()}")
    first=None; half=None; sh=0
    for i in range(420):
        pg.evaluate("()=>{const g=window.__game; window.__T+=1000/30; g.step(window.__T,1000/30)}")
        for sd,al,d in pg.evaluate(OLC):
            if al>0.05 and (first is None or sd<first[0]): first=(round(sd),round(al,2),round(d))
            if al>0.5 and (half is None or sd<half[0]): half=(round(sd),round(al,2),round(d))
        if i==150 and sh==0: pg.screenshot(path=f'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/t270/notlar/inceleme/n291/giris_{hm}_{ad}_{"yeni" if "giris40=0" not in Q else "once"}.jpg',type='jpeg',quality=70); sh=1
    print(hm,ad,Q or 'yeni','ilk gorunur(alpha>.05): sd px,alpha,dist',first,'| alpha>.5:',half)
    br.close()
