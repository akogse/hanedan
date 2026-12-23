import sys,os,json; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
lib.URL='http://127.0.0.1:8796/index.html'+(sys.argv[1] if len(sys.argv)>1 else '')
N=int(sys.argv[2]) if len(sys.argv)>2 else 60
with sync_playwright() as p:
    br,pg,errs=acik(p,844,390)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_stage2_tam')
    pg.evaluate("""(sid)=>{const s=P(); s.rehber={ilk:1,z1:1,z2:1,z3:1,z8:1,hz:1,el:1}; s.seenTowers=Object.keys(oe); s.seenEnemies=s.seenEnemies||[]; Object.defineProperty(s.seenEnemies,"includes",{value:()=>true,enumerable:false}); j(); seferKur(); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); Object.getPrototypeOf(g.scene.getScene('Hud')).modal=function(){return Promise.resolve();}; g.scene.start('Battle',{stageId:sid}); }""",sid)
    ok(pg,BAT,120000); pg.wait_for_timeout(2000)
    pg.evaluate("""(N)=>{const b=window.__game.scene.getScene('Battle');b.n275Solma=false;const T=['wolf','goblin','skeleton','shieldBandit','raven'];window.__E=[];for(let i=0;i<N;i++){const d=b.spawnEnemy(T[i%5],0,null,0,500+i*22,true);d.speed=0;d.hp=1e9;d.maxHp=1e9;d.view.setAlpha(1);window.__E.push(d)}}""",N)
    pg.wait_for_timeout(8000)
    def fps(sec=4):
        return pg.evaluate("""(s)=>new Promise(r=>{let n=0,t0=performance.now(),mx=0,l=t0;const f=(t)=>{n++;mx=Math.max(mx,t-l);l=t;if(t-t0<s*1000)requestAnimationFrame(f);else r([n/((t-t0)/1000),mx])};requestAnimationFrame(f)})""",sec)
    print('base',fps(), 'N',N)
    print('base2',fps())
    sys.exit(br.close() or 0) if os.environ.get('NOGLOW') else None
    pg.evaluate("()=>{for(const d of window.__E){d.body&&d.body.preFX&&d.body.preFX.addGlow(0x000000,3,0,false,0.1,8)}}"); pg.wait_for_timeout(500)
    print('glow',fps()); print('glow2',fps())
    print(pg.evaluate("()=>window.__game.renderer.type"), errs[:1])
    br.close()
