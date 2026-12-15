# FPS ölçümü (G22/G22b): gerçek GPU ile Chrome (headful), 932x430 @2x, 6 dalga çağrılı, ~20 kule; 1x/4x CPU, 1x/2x hız.
# Kullanım: sunucu (depo kökünde `python -m http.server 8765`) açıkken  python araclar/fps_olc.py 16,12,10,26,32,99
# Çıktı: araclar/fps_cikti/fps_out.txt (+ 4x'te 30 FPS altı ise trace_<bolum>.json). Pencere ÖNDE kalmalı (arka plana alınırsa 1 FPS çıkar).
import sys, os, json, time, collections
from playwright.sync_api import sync_playwright
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),"fps_cikti")+"/"
os.makedirs(D+"shots",exist_ok=True)
stages=[int(x) for x in sys.argv[1].split(",")]
out=open(D+"fps_out.txt","a",encoding="utf-8")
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
        for thr in (1,4):
            cdp.send("Emulation.setCPUThrottlingRate",{"rate":thr})
            for spd in (1,2):
                pg.evaluate("""(spd)=>{const b=window.__game.scene.getScene('Battle'); b.setSpeed(spd); for(let i=0;i<6;i++){ try{ b.startNextWave(); }catch(e){} } }""", spd)
                pg.wait_for_timeout(2500)
                d=pg.evaluate(MEAS%12000)
                d=d[3:]
                d.sort()
                n_=len(d); avg=sum(d)/n_; p99=d[int(n_*0.99)-1]; worst1=sum(d[int(n_*0.99):])/max(1,n_-int(n_*0.99))
                info=pg.evaluate("""()=>{const b=window.__game.scene.getScene('Battle'); return [b.enemies?b.enemies.length:null, b.towers?Object.keys(b.towers).length:null, window.__game.textures.list?Object.keys(window.__game.textures.list).length:null]}""")
                log(f"stage {sid} thr {thr}x speed {spd}x towers {n} frames {n_}: avg {avg:.1f}ms ({1000/avg:.0f} FPS), p99 {p99:.1f}ms ({1000/p99:.0f} FPS), worst1% avg {worst1:.1f}ms, enemies/towers/tex {info}, errs {errs[-1:] }")
                if thr==4 and spd==1 and 1000/avg<30:
                    tp=D+f"trace_{sid}.json"
                    b.start_tracing(page=pg,path=tp,categories=["devtools.timeline","disabled-by-default-devtools.timeline.frame","gpu","toplevel","cc"])
                    pg.wait_for_timeout(6000)
                    b.stop_tracing()
                    tr=json.load(open(tp,encoding="utf-8")); ev=tr["traceEvents"] if isinstance(tr,dict) else tr
                    agg=collections.defaultdict(float)
                    runs=[]
                    for e in ev:
                        if e.get("ph")=="X" and "dur" in e:
                            agg[e["name"]]+=e["dur"]/1000
                            if e["name"]=="RunTask": runs.append((e["dur"]/1000,e.get("tid"),e.get("pid")))
                    runs.sort(reverse=True)
                    log("TRACE stage",sid,"en uzun 5 RunTask (ms,tid,pid):",[(round(r[0]),r[1],r[2]) for r in runs[:5]])
                    for k,v in sorted(agg.items(),key=lambda x:-x[1])[:14]: log(f"TRACE   {v:9.0f} ms  {k}")
        pg.screenshot(path=D+f"shots/fps_{sid}.png")
        ctx.close()
    b.close()
