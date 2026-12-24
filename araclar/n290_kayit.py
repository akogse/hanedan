import sys,os,json,time,subprocess,shutil; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
SP='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/'
FF=SP+'ffmpeg_pkg/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe'
# python n290_kayit.py ad WxH saniye [kule_sayisi] ; kareler n290/<ad>/ ; mp4: n290/<ad>.mp4
ad=sys.argv[1]; w,h=map(int,sys.argv[2].split('x')); SN=float(sys.argv[3]); NK=int(sys.argv[4]) if len(sys.argv)>4 else 6
lib.URL='http://127.0.0.1:8796/index.html'
D=SP+f'n290/{ad}/'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D)
with sync_playwright() as p:
    br,pg,errs=acik(p,w,h)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_stage2_tam')
    pg.evaluate("""(sid)=>{const s=P(); s.rehber={ilk:1,z1:1,z2:1,z3:1,z8:1,hz:1,el:1}; s.seenTowers=Object.keys(oe); s.seenEnemies=s.seenEnemies||[]; Object.defineProperty(s.seenEnemies,"includes",{value:()=>true,enumerable:false}); j(); seferKur(); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); Object.getPrototypeOf(g.scene.getScene('Hud')).modal=function(){return Promise.resolve();}; g.scene.start('Battle',{stageId:sid}); }""",sid)
    ok(pg,BAT,120000); pg.wait_for_timeout(3000)
    print('towers',pg.evaluate("Object.keys(oe).join(',')"))
    plan=pg.evaluate("""(NK)=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};const P=b.paths[0].pts;
      const sp=b.stage.buildSpots.map((q,i)=>{let d=1e9;for(const r of P){d=Math.min(d,Math.hypot(q.x-r.x,(q.y-r.y)*1.15))};return [i,d,q.x]}).filter(a=>a[1]<190).sort((a,c)=>c[2]-a[2]);
      return sp.slice(0,NK)}""",NK)
    print('plan',plan)
    ids=pg.evaluate("Object.keys(oe)"); order=['archer','fire','ballista','frost','storm','archer']
    for i,(idx,d,x) in enumerate(plan):
        t=order[i%len(order)]; t=t if t in ids else ids[i%len(ids)]
        pg.evaluate("([i,t])=>{const b=window.__game.scene.getScene('Battle');b.build(i,t)}",[idx,t])
    pg.wait_for_timeout(3500)
    pg.evaluate("()=>{window.__game.scene.getScene('Battle').gold=240}")
    pg.evaluate("()=>{const g=window.__game,b=g.scene.getScene('Battle'); b.n260Tur=false; b.waves.index=-1; b.startNextWave(true); g.loop.sleep(); window.__T=g.loop.time||performance.now()}")
    WARM=int(float(os.environ.get('WARM','0'))*30)
    for i in range(WARM): pg.evaluate("()=>{const g=window.__game; window.__T+=1000/30; g.step(window.__T,1000/30)}")
    N=int(SN*30); t0=time.time()
    for i in range(N):
        pg.evaluate("()=>{const g=window.__game; window.__T+=1000/30; g.step(window.__T,1000/30)}")
        pg.screenshot(path=D+f'f{i:05d}.jpg',type='jpeg',quality=88)
        if os.environ.get('DBG') and i%30==0: print(i,pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');return [b.enemies.filter(e=>e.alive).map(e=>[e.def.id,Math.round(e.dist),+e.view.alpha.toFixed(2)]),b.waves.index,b.castleHp, b.enemies.filter(e=>e.alive).slice(0,2).map(e=>[e.view.visible,e.view.texture&&e.view.texture.key,Math.round(e.view.x),Math.round(e.view.y),e.view.depth,e.view.scale]), b.towers.filter(Boolean).slice(0,2).map(t=>[t.def.id,t.insa,t.cd,t.target&&t.target.def.id,t.level])]}"))
    print('kare',N,'sure',round(time.time()-t0),'s','hata',errs[:2])
    br.close()
cmd=[FF,'-y','-loglevel','error','-framerate','30','-i',D+'f%05d.jpg','-vf','scale=trunc(iw/2)*2:trunc(ih/2)*2','-c:v','libx264','-pix_fmt','yuv420p','-crf','24','-preset','medium','-movflags','+faststart',SP+f'n290/{ad}.mp4']
subprocess.run(cmd); print(os.path.getsize(SP+f'n290/{ad}.mp4')//1024,'KB')
