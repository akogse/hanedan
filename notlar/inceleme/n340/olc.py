import sys, json, functools, http.server, threading
from playwright.sync_api import sync_playwright
KOK='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n340_wt'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=KOK)); threading.Thread(target=srv.serve_forever,daemon=True).start()
KAYIT={"version":1,"lang":"tr","identity":"commander","kingdom":"Kuzeyhan","hero":"aldric","ilkKahraman":"aldric","katilan":["aldric","sarya","velmora","thorgar"],"bestStars":{str(i):3 for i in range(1,33)},"tutorialDone":{k:True for k in ["basics","burn","combo","spell","hero","mine","flying","branch","rally","fusion"]},"introDone":True,"mapSeen":40,"rehber":{k:1 for k in ["ilk","z1","z2","z3","z4","z5","z6","z7","z8","z9","hz","el"]},"sefer":2,"yildiz3":1,"seenTowers":[],"perdeGor":{str(i):1 for i in range(1,9)}}
SAVAS="(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()"
OLC="""()=>{const g=window.__game,b=g.scene.getScene('Battle'),h=g.scene.getScene('Hud'),c=g.canvas,cm=b.cameras.main,k=cm.zoom*c.clientWidth/g.scale.width,v=cm.worldView,K=c.clientHeight/1080,W=c.clientWidth,H=c.clientHeight;
 const R=[]; const FW=318*h.hpK, FH=314*h.hpK; R.push([h.hpX-FW/2,h.hpY-FH/2,h.hpX+FW/2,h.hpY+FH/2]);
 for(const q of h.spellBtns){R.push([q.c.x-79,q.c.y-79,q.c.x+79,q.c.y+79])}
 const R2=R.map(r=>r.map(x=>x*K));
 const MU=110*K, MA=0; const ic=(x,y,m)=>R2.some(r=>x>=r[0]-m&&x<=r[2]+m&&y>=r[1]-m&&y<=r[3]+m);
 const out=[]; for(const P of b.paths){let r={ilk:null,kapali:false,ic0:false};
  for(let d=0;d<=Math.min(P.length,1500);d+=5){const a=P.at(d),x=(a.x-v.x)*k,y=(a.y-v.y)*k;
   if(d==0&&ic(x,y,0)) r.ic0=true;
   if(x>=0&&x<=W&&y>=MU&&y<=H){r.ilk=[Math.round(x),Math.round(y)]; r.kapali=ic(x,y,40)||r.ic0; break}}
  out.push(r)}
 return {kume:R2.map(r=>r.map(Math.round)),yollar:out,kapali:out.some(o=>o.kapali),W,H}}"""
def ac(p,w,h,hud):
    br=p.chromium.launch(channel='chrome',headless=True,args=['--ignore-gpu-blocklist'])
    cx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True,service_workers='block'); pg=cx.new_page()
    pg.add_init_script("localStorage.setItem('hanedan-kusatmasi-save-v1',%s)"%json.dumps(json.dumps(KAYIT)))
    pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html'+('?hud='+hud if hud else ''))
    pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true",timeout=120000)
    pg.evaluate("()=>window.__game.scene.getScene('Opening').goMenu()")
    pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()",timeout=120000); pg.wait_for_function('ARKA.hazir',timeout=120000)
    return br,pg
def savas(pg,sid):
    pg.evaluate("(sid)=>{const g=window.__game; g.scene.getScenes(true).forEach(x=>g.scene.stop(x.scene.key)); const H=g.scene.getScene('Hud'); Object.getPrototypeOf(H).modal=function(){return Promise.resolve()}; g.scene.start('Battle',{stageId:sid})}",sid)
    pg.wait_for_function(SAVAS,timeout=120000); pg.wait_for_timeout(3500)
if __name__=='__main__':
    hudlar=sys.argv[1].split(','); ekr=[tuple(map(int,e.split('x'))) for e in sys.argv[2].split(',')]; sids=[int(x) for x in sys.argv[3].split(',')]; out=sys.argv[4]
    S={}
    with sync_playwright() as p:
        for hud in hudlar:
            for (w,h) in ekr:
                br,pg=ac(p,w,h,hud)
                for i,sid in enumerate(sids):
                    try: savas(pg,sid); S[f'{hud or "cur"}|{w}x{h}|{sid}']=pg.evaluate(OLC)
                    except Exception as e: S[f'{hud or "cur"}|{w}x{h}|{sid}']={'hata':str(e)[:150]}
                    print(hud or 'cur',w,sid,S[f'{hud or "cur"}|{w}x{h}|{sid}'].get('kapali'),flush=True)
                    json.dump(S,open(out,'w'),ensure_ascii=False)
                br.close()
