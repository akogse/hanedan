import sys, json, time, collections
from playwright.sync_api import sync_playwright
D="C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/"
stages=[int(x) for x in sys.argv[1].split(",")]
out=open(D+"g27_out.txt","a",encoding="utf-8")
def log(*a):
    s=" ".join(str(x) for x in a); print(s); out.write(s+"\n"); out.flush()
save={"version":1,"lang":"en","identity":"commander","kingdom":"Kuzeyhan","hero":"aldric","ilkKahraman":"aldric","katilan":["aldric","sarya","velmora","thorgar"],
 "bestStars":{str(i):3 for i in range(1,33)},"tutorialDone":{k:True for k in ["basics","burn","combo","spell","hero","mine","flying","branch","rally","fusion"]},"introDone":True,"mapSeen":40,
 "rehber":{"ilk":1,"z1":1,"z2":1,"z3":1,"z4":1,"z8":1,"hz":1,"el":1,"z5":1,"z6":1,"z7":1,"z9":1},"sefer":2,"yildiz3":1,"seenTowers":[],"perdeGor":{str(i):1 for i in range(1,9)}}
MEAS="""()=>new Promise(res=>{const d=[];let last=performance.now(),t0=last;const f=(t)=>{d.push(t-last);last=t; if(t-t0<%d) requestAnimationFrame(f); else res(d)}; requestAnimationFrame(f)})"""
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome",headless=False,args=["--ignore-gpu-blocklist","--enable-gpu-rasterization"])
    for sid in stages:
        ctx=b.new_context(viewport={"width":932,"height":430},device_scale_factor=2,has_touch=True,service_workers="block")
        pg=ctx.new_page(); errs=[]
        pg.on("pageerror",lambda e:errs.append(str(e)[:200]))
        pg.add_init_script("localStorage.setItem('hanedan-kusatmasi-save-v1',%s)"%json.dumps(json.dumps(save)))
        pg.goto("http://localhost:8765/index.html")
        for _ in range(120):
            if pg.evaluate("!!(window.__game&&window.__game.scene.getScene('Map')&&window.__game.scene.isActive('Map'))"): break
            pg.wait_for_timeout(500)
        gpu=pg.evaluate("(()=>{const c=document.createElement('canvas').getContext('webgl'); const e=c.getExtension('WEBGL_debug_renderer_info'); return e?c.getParameter(e.UNMASKED_RENDERER_WEBGL):'?'})()")
        if sid==stages[0]: log("GPU renderer:",gpu)
        pg.evaluate("""(sid)=>{ const s=P(); s.rehber={ilk:1,z1:1,z2:1,z3:1,z8:1,hz:1,el:1}; s.seenTowers=Object.keys(oe); j(); seferKur();
          const g=window.__game; g.scene.getScenes(true).forEach(x=>g.scene.stop(x.scene.key));
          const H=g.scene.getScene('Hud'); Object.getPrototypeOf(H).modal=function(){return Promise.resolve();};
          g.scene.start('Battle',{stageId:sid}); }""", sid)
        pg.wait_for_timeout(9000)
        n=pg.evaluate("""()=>{const b=window.__game.scene.getScene('Battle'); b.gold=999999; const sp=b.stage.buildSpots; const ty=Object.keys(oe).slice(0,5); let k=0;
          for(let i=0;i<sp.length&&k<20;i++){ try{ if(!b.towers[i]){ b.placeTower(i,ty[i%ty.length],1); k++; } }catch(e){} } return k;}""")
        cdp=ctx.new_cdp_session(pg)
        cdp.send("Emulation.setCPUThrottlingRate",{"rate":4})
        pg.evaluate("""()=>{const b=window.__game.scene.getScene('Battle'); b.setSpeed(1); for(let i=0;i<6;i++){ try{ b.startNextWave(); }catch(e){} } }""")
        pg.wait_for_timeout(2500)
        tp=D+f"g27_trace_{sid}.json"
        b.start_tracing(page=pg,path=tp,categories=["devtools.timeline","v8","v8.execute","disabled-by-default-v8.cpu_profiler","disabled-by-default-devtools.timeline","gpu","toplevel","blink.user_timing"])
        pg.wait_for_timeout(20000)
        b.stop_tracing()
        log("izi kaydedildi",sid,tp,"hatalar",errs[:2])
        ctx.close()
    b.close()
