exec(open('/tmp/h/tk5s.py').read().split('\ndef acik')[0].replace("OUT = sys.argv[1]; PORT = sys.argv[2]; KEYS = sys.argv[3:]","PORT='8904'"))
BEKLE=float(os.environ.get('BEKLE','20')); KARE=os.environ.get('KARE')=='1'; os.makedirs('/tmp/h/gc',exist_ok=True)
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=br.new_context(viewport={"width":844,"height":390},device_scale_factor=2,service_workers="block").new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)[:300]))
    SV=dict(SAVE); SV['acilisGoruldu']=True
    pg.add_init_script("localStorage.setItem('hanedan-kusatmasi-save-v1',%s);"%json.dumps(json.dumps(SV))+("" if KARE else "for(const C of [WebGLRenderingContext,WebGL2RenderingContext]){C.prototype.drawArrays=function(){};C.prototype.drawElements=function(){}}")); pg.goto(URL)
    ok(pg,"window.__game&&window.__game.scene.getScene('Opening')?.waiting===true",120000); pg.wait_for_timeout(int(BEKLE*1000))
    DUR="()=>{const g=window.__game;return [ARKA.harita,ARKA.hazir,!!HARITA_ON.imza,g.scene.getScene('Map').sys.settings.status,g.scene.getScenes(true).map(x=>x.scene.key)+'',pt]}"
    print('once',pg.evaluate(DUR))
    if KARE: pg.evaluate("()=>{const st=window.setTimeout;window.setTimeout=(f,ms,...a)=>ms===10000||ms===1800?0:st(f,ms,...a);const p=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){this.playbackRate=.0625;this.defaultPlaybackRate=.0625;return p.call(this)};const g=window.__game;g.loop.stop();window.__z=performance.now();window.__dt=16;Object.getPrototypeOf(g.scene.getScene('Opening').tweens).getDelta=()=>window.__dt}")
    pg.evaluate("""()=>{const g=window.__game;window.__L=[];const t0=performance.now();let s=t0;const w=()=>{const n=performance.now();if(n-s>120)window.__L.push([Math.round(s-t0),'uzun',Math.round(n-s)]);s=n;const k=g.scene.getScenes(true).map(x=>x.scene.key)+'';if(k!==window.__sk){window.__sk=k;window.__L.push([Math.round(n-t0),k,g.scene.getScene('Opening').burst?.video?.currentTime])}requestAnimationFrame(w)};requestAnimationFrame(w);g.scene.getScene('Opening').baslaKap.emit('pointerup')}""")
    if KARE:
        import time
        def adim(n,dt): pg.evaluate("([n,dt])=>{const g=window.__game;for(let i=0;i<n;i++){window.__z+=dt;window.__dt=dt;g.step(window.__z,dt)}}",[n,dt])
        CT="()=>{const b=window.__game.scene.getScene('Opening').burst;return b?.video?b.video.currentTime:-1}"
        son=0;H=[.5,.8,.97,1.05,1.13,1.22,1.32,1.42,1.55,1.7,1.85];i=0;t0=time.time();adim(2,16)
        while i<len(H) and time.time()-t0<200:
            c=pg.evaluate(CT)
            if c<0: adim(1,16); pg.wait_for_timeout(100); c=pg.evaluate("()=>window.__game.scene.getScene('Opening').sys.isActive()"); 
            if c is False: break
            if c is True: continue
            d=c-son
            if d>.012: adim(1,d*1000); son=c
            else: pg.wait_for_timeout(60)
            if c>=H[i]: pg.screenshot(path=f'/tmp/h/gc/{i:02d}.jpg',type='jpeg',quality=85); print(round(c,2),pg.evaluate("()=>{const g=window.__game,o=g.scene.getScene('Opening');return [g.scene.getScenes(true).map(x=>x.scene.key)+'',o.burst?.alpha,o.burst?.visible]}"),flush=True); i+=1
        for k in range(i,13): adim(3,33); pg.screenshot(path=f'/tmp/h/gc/{k:02d}.jpg',type='jpeg',quality=85)
    else: pg.wait_for_timeout(9000)
    for x in pg.evaluate("window.__L"): print(x)
    print('sonra',pg.evaluate(DUR),errs); br.close()
