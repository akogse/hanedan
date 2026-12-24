import sys,os,json,time; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
import numpy as np; from PIL import Image
import io
KD='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/t270/notlar/inceleme/n291/'
hm=sys.argv[1]; W,H=844,390; DIST=float(sys.argv[2]) if len(sys.argv)>2 else 700
lib.URL='http://127.0.0.1:8796/index.html'+os.environ.get('Q','')
TAG=os.environ.get('TAG','')
VAR={'0_once':"",
 'a_golge':"const g=b.scene; const gl=g.add.image(0,6,'golge_yumusak').setDisplaySize(e.def.size*3.6,e.def.size*1.5).setAlpha(0.8); e.view.addAt(gl,1); e.__gl=gl; e.view.list[0].setAlpha(0);",
 'b_koyu':"e.body.preFX&&e.body.preFX.addGlow(0x000000,3,0,false,0.1,8);",
 'b_isik':"e.body.preFX&&e.body.preFX.addGlow(0xffe0b0,3,0,false,0.1,8);",
 'c_parlak':"if(e.body.preFX){const cm=e.body.preFX.addColorMatrix();cm.brightness(1.4,true);}",
 'ac_golge_parlak':"const g=b.scene; const gl=g.add.image(0,6,'golge_yumusak').setDisplaySize(e.def.size*3.6,e.def.size*1.5).setAlpha(0.8); e.view.addAt(gl,1); e.__gl=gl; e.view.list[0].setAlpha(0); if(e.body.preFX){const cm=e.body.preFX.addColorMatrix();cm.brightness(1.3,true);}"}
if os.environ.get('VARS'): VAR={k:v for k,v in VAR.items() if k in os.environ['VARS'].split(',')}
with sync_playwright() as p:
    br,pg,errs=acik(p,W,H)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+hm)
    pg.evaluate("""(sid)=>{const s=P(); s.rehber={ilk:1,z1:1,z2:1,z3:1,z8:1,hz:1,el:1}; s.seenTowers=Object.keys(oe); s.seenEnemies=s.seenEnemies||[]; Object.defineProperty(s.seenEnemies,"includes",{value:()=>true,enumerable:false}); j(); seferKur(); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); Object.getPrototypeOf(g.scene.getScene('Hud')).modal=function(){return Promise.resolve();}; g.scene.start('Battle',{stageId:sid}); }""",sid)
    ok(pg,BAT,120000); pg.wait_for_timeout(2000)
    types=pg.evaluate("()=>Object.keys(Te).filter(k=>!Te[k].boss)")
    print(len(types),'tur')
    # yukle: hepsini dogur, beklet
    pg.evaluate("""(T)=>{const b=window.__game.scene.getScene('Battle');b.n275Solma=false;window.__E={};for(const t of T){try{const d=b.spawnEnemy(t,0,null,0,700,true);d.speed=0;d.hp=1e9;d.maxHp=1e9;d.view.setVisible(false);window.__E[t]=d}catch(x){}}}""",types)
    pg.wait_for_timeout(9000)
    pg.evaluate("()=>{const g=window.__game;g.loop.sleep();window.__T=g.loop.time||performance.now()}")
    def step(n=2):
        for _ in range(n): pg.evaluate("()=>{const g=window.__game;window.__T+=1000/30;g.step(window.__T,1000/30)}")
    def shot(): return np.asarray(Image.open(io.BytesIO(pg.screenshot(type='png'))).convert('RGB')).astype(float)
    res={}; crops={}
    L=lambda a:0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]
    for vn,vjs in VAR.items():
        for t in types:
            info=pg.evaluate("""(t)=>{const b=window.__game.scene.getScene('Battle');const E=window.__E[t];if(!E)return null;for(const k in window.__E)window.__E[k].view.setVisible(false);E.view.setVisible(true);E.view.setAlpha(1);E.dist=%f;E.speed=0;return 1}"""%DIST,t)
            if not info: continue
            step(3)
            info=pg.evaluate("""(t)=>{const b=window.__game.scene.getScene('Battle');const E=window.__E[t];const g=window.__game,c=g.canvas.getBoundingClientRect(),cm=b.cameras.main,k=cm.zoom*c.width/g.scale.width,v=cm.worldView;return [(E.view.x-v.x)*k,(E.view.y-v.y)*k]}""",t)
            pg.evaluate("(t)=>{window.__E[t].view.setVisible(false)}",t); step(2); bg=shot()
            pg.evaluate("""([t,js])=>{const b=window.__game.scene.getScene('Battle');const e=window.__E[t];e.view.setVisible(true);b.scene=b;e.__fx&&0;eval(js)}""",[t,vjs]); step(3); fr=shot()
            diff=np.abs(fr-bg).sum(2)>30
            xx,yy=int(info[0]),int(info[1]); win=np.zeros_like(diff); win[max(0,yy-70):yy+25,max(0,xx-45):xx+45]=True; diff=diff&win
            if diff.sum()<30: continue
            Le=L(fr)[diff].mean(); Lb=L(bg)[diff].mean()
            res.setdefault(t,{})[vn]=dict(kontrast=round(abs(Le-Lb)/(Lb+8),3),sd=round(float(np.abs(L(fr)-L(bg))[diff].mean()),1),n=int(diff.sum()))
            x,y=int(info[0]),int(info[1]); x0=max(0,min(W-80,x-40)); y0=max(0,min(H-80,y-55))
            crops[(t,vn)]=fr[y0:y0+80,x0:x0+80].astype(np.uint8)
            pg.evaluate("""(t)=>{const e=window.__E[t];try{e.body.preFX&&e.body.preFX.clear()}catch(x){} if(e.__gl){e.__gl.destroy();e.__gl=null} e.view.list[0].setAlpha(0.38)}""",t)
    # ozet
    vns=list(VAR.keys())
    print('VAR ort sd / kontrast (tum tur)')
    for vn in vns:
        sds=[res[t][vn]['sd'] for t in res if vn in res[t]]; ks=[res[t][vn]['kontrast'] for t in res if vn in res[t]]
        print(' ',vn,'sd',round(sum(sds)/len(sds),1),'kontrast',round(sum(ks)/len(ks),3),'min sd',min(sds))
    json.dump(res,open(KD+f'dusman_{hm}{TAG}.json','w'))
    ts=[t for t in types if (t,vns[0]) in crops]
    for part in range(0,len(ts),9):
        sub=ts[part:part+9]; sheet=Image.new('RGB',(80*len(vns),80*len(sub)))
        for r,t in enumerate(sub):
            for c,vn in enumerate(vns):
                if (t,vn) in crops: sheet.paste(Image.fromarray(crops[(t,vn)]),(c*80,r*80))
        sheet=sheet.resize((sheet.width*2,sheet.height*2),Image.LANCZOS); sheet.save(KD+f'dusman_{hm}{TAG}_s{part//9}.jpg',quality=88)
        print('sheet',part//9,sub)
    br.close()
