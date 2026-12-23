import sys,os,json,time,subprocess,shutil; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
SP='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/'
FF=SP+'ffmpeg_pkg/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe'
# python n290_oyun.py ad WxH maksSaniye [plakalar virgullu] [hiz_tiklama]
ad=sys.argv[1]; w,h=map(int,sys.argv[2].split('x')); MAXS=float(sys.argv[3]); PL=[int(x) for x in (sys.argv[4] if len(sys.argv)>4 else '4,10,7,3').split(',')]; HIZ=int(sys.argv[5]) if len(sys.argv)>5 else 2
KUL=[0,0,2,0]  # menu dugme sirasi: 0 okcu 70, 1 kisla 80, 2 ates 110
lib.URL='http://127.0.0.1:8796/index.html'
D=SP+f'n290/{ad}/'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D)
fr=[0]
with sync_playwright() as p:
    br,pg,errs=acik(p,w,h)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_stage2_tam')
    pg.evaluate("""(sid)=>{const s=P(); s.rehber={ilk:1,z1:1,z2:1,z3:1,z8:1,hz:1,el:1}; s.seenTowers=Object.keys(oe); s.seenEnemies=s.seenEnemies||[]; Object.defineProperty(s.seenEnemies,"includes",{value:()=>true,enumerable:false}); j(); seferKur(); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); Object.getPrototypeOf(g.scene.getScene('Hud')).modal=function(){return Promise.resolve();}; g.scene.start('Battle',{stageId:sid}); }""",sid)
    ok(pg,BAT,120000)
    pg.evaluate("()=>{const g=window.__game;g.loop.sleep();window.__T=g.loop.time||performance.now();window.__game.scene.getScene('Battle').basarimSay=()=>{}}")
    def adv(n=1,cap=True):
        for _ in range(n):
            pg.evaluate("()=>{const g=window.__game; window.__T+=1000/30; g.step(window.__T,1000/30)}")
            if cap: pg.screenshot(path=D+f'f{fr[0]:05d}.jpg',type='jpeg',quality=88); fr[0]+=1
    def S(js,*a): return pg.evaluate(js,*a)
    HUDK=h/1080
    def clk(x,y): pg.mouse.move(x,y); adv(2); pg.mouse.down(); adv(2); pg.mouse.up(); adv(2)
    adv(110)  # acilis ~3.7 sn
    for n,(idx) in enumerate(PL):
        adv(8)
        pos=S("""(i)=>{const g=window.__game,b=g.scene.getScene('Battle'),c=g.canvas.getBoundingClientRect(),cm=b.cameras.main,k=cm.zoom*c.width/g.scale.width,v=cm.worldView,q=b.stage.buildSpots[i];return [(q.x-v.x)*k,(q.y+22-v.y)*k]}""",idx)
        clk(pos[0],pos[1]); adv(10)
        bt=S("""(j)=>{const g=window.__game,b=g.scene.getScene('Battle'),c=g.canvas.getBoundingClientRect(),cm=b.cameras.main,k=cm.zoom*c.width/g.scale.width,v=cm.worldView,m=b.menu;if(!m)return null;const t=m.buttons[j];return [(m.container.x+t.x-v.x)*k,(m.container.y+t.y-v.y)*k,m.buttons.length]}""",KUL[n])
        print('plaka',idx,pos,'dugme',bt)
        if not bt: break
        clk(bt[0],bt[1]); adv(10)   # onizleme
        clk(bt[0],bt[1]); adv(22)   # onay
    print('kuleler',S("()=>window.__game.scene.getScene('Battle').towers.filter(Boolean).length"),'altin',S("()=>window.__game.scene.getScene('Battle').gold"))
    adv(20)
    hp0=S("()=>window.__game.scene.getScene('Battle').castleHp")
    clk(2028*HUDK,988*HUDK); adv(30)   # Dalgayi Baslat
    for _ in range(HIZ): clk(1370*HUDK,78*HUDK); adv(6)
    t_start=fr[0]; hit=None; called2=False
    while fr[0]<MAXS*30:
        adv(15)
        st=S("""()=>{const b=window.__game.scene.getScene('Battle');return [b.waves.index,b.enemies.filter(e=>e.alive).length,b.castleHp,b.waves.countdown,b.ended||false]}""")
        if st[2]<hp0 and hit is None: hit=fr[0]; print('kapiya vuruldu kare',fr[0],st)
        if st[0]==0 and not called2 and st[1]<=2 and fr[0]>t_start+200:
            clk(2028*HUDK,988*HUDK); adv(10); called2=True; print('2. dalga cagrildi kare',fr[0])
        if st[0]>=1 and (hit is not None) and fr[0]>=38*30: break
        if st[4]: break
    adv(60)
    print('kare',fr[0],'sure',round(fr[0]/30,1),'hata',errs[:2])
    br.close()
cmd=[FF,'-y','-loglevel','error','-framerate','30','-i',D+'f%05d.jpg','-vf','scale=trunc(iw/2)*2:trunc(ih/2)*2','-c:v','libx264','-pix_fmt','yuv420p','-crf','24','-preset','medium','-movflags','+faststart',SP+f'n290/{ad}.mp4']
subprocess.run(cmd); print(os.path.getsize(SP+f'n290/{ad}.mp4')//1024,'KB')
