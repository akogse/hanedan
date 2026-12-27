# düello + Vorgath: ekran boyu, dil, gerçek sürükleme, duraklatma, sonuç, bellek
exec(open('/tmp/h/hd.py').read().split('\nwith sync_playwright()')[0])
OUT='/tmp/h/ek'; DL=os.environ.get('DIL','tr')
with sync_playwright() as p:
    W,H=map(int,BB.split('x')); br,pg,errs=acik(p,W,H)
    def c(ad): pg.wait_for_timeout(700); pg.screenshot(path=f"{OUT}/{ad}_{BB}_{DL}.jpg",type='jpeg',quality=88,timeout=120000); print(ad,flush=True)
    SF="g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key))"
    AD=lambda k,h,n: "()=>{const s=window.__game.scene.getScene('%s'),h=window.__game.scene.getScene('%s');let z=window.__zb=Math.max(window.__zb??0,window.__game.loop.time);for(let i=0;i<%d;i++){z+=33;s.sys.step(z,33);h.sys.settings.status===5&&h.sys.step(z,33)}window.__zb=z}"%(k,h,n)
    def bek(k):
        for _ in range(90):
            pg.wait_for_timeout(700)
            if pg.evaluate("(k)=>!!window.__game.scene.getScene(k).basladi",k): break
    def bellek(): return pg.evaluate("()=>{let t=0,l=[];const x=window.__game.textures;for(const k of x.getTextureKeys())for(const s of x.get(k).source){const b=s.width*s.height*(s.compressionAlgorithm?1:4)/1048576;t+=b;l.push([k,Math.round(b)])}return [Math.round(t),l.sort((a,b)=>b[1]-a[1]).slice(0,5)]}")
    pg.evaluate("(d)=>{it(d);const s=P();s.takvim={gun:1,son:gunTarih()};s.duello=null;const g=window.__game;%s;g.scene.start('Map',{duello:true})}"%SF,DL); pg.wait_for_timeout(11000)
    pg.evaluate("()=>{const s=%s;let z=window.__game.loop.time+500;for(let i=0;i<40;i++){z+=33;s.sys.step(z,33)}}"%M); c('d_sayfa'); print('harita MB',bellek(),flush=True)
    for k,h in (('Duello','DuelloHud'),('Bekci','BekciHud')):
        pg.evaluate("(k)=>{const g=window.__game;%s;g.scene.start(k,k==='Duello'?{rakip:duelloMuhafiz(1)}:{})}"%SF,k); bek(k); pg.evaluate(AD(k,h,60))
        yer="(k)=>{const b=window.__game.scene.getScene(k),c=b.cameras.main,h=b.kahr[1],r=b.game.canvas.getBoundingClientRect(),q=r.width/b.scale.width;const f=(x,y)=>[r.left+(x-c.worldView.x)*c.zoom*q,r.top+(y-c.worldView.y)*c.zoom*q];return [f(h.x,h.y-100),f(1250,1600),[Math.round(h.x),Math.round(h.y)]]}"
        a=pg.evaluate(yer,k); pg.mouse.move(*a[0]); pg.mouse.down(); pg.wait_for_timeout(800); pg.mouse.move((a[0][0]+a[1][0])/2,(a[0][1]+a[1][1])/2); pg.wait_for_timeout(800); pg.mouse.move(*a[1]); pg.wait_for_timeout(800); pg.mouse.up(); pg.wait_for_timeout(600)
        print(k,'surukle',a[2],pg.evaluate("(k)=>{const h=window.__game.scene.getScene(k).kahr[1];return [Math.round(h.hx),Math.round(h.hy)]}",k),flush=True)
        pg.evaluate(AD(k,h,150)); c('d_'+k); print('MB',bellek(),flush=True)
        pp=pg.evaluate("(k)=>{const r=window.__game.canvas.getBoundingClientRect();return [r.right-r.width*76/T,r.top+r.height*80/w]}",k); pg.mouse.click(*pp); pg.wait_for_timeout(2500); print('dur',pg.evaluate("(k)=>window.__game.scene.getScene(k).dur",k)); c('d_%s_dur'%k)
        pg.evaluate("([k,h])=>{const b=window.__game.scene.getScene(k);b.dur=!1;b.tweens.resumeAll();b.time.paused=!1;let z=window.__zb,n=0;while(!b.bitti&&n++<3200){z+=33;b.sys.step(z,33)}window.__zb=z}",[k,h]); pg.wait_for_timeout(4000); pg.evaluate(AD(k,h,90)); pg.wait_for_timeout(1500); c('d_%s_son'%k)
    print(errs[:4]); br.close()
