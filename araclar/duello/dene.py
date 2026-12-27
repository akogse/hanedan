exec(open('/tmp/h/hd.py').read().split('\nwith sync_playwright()')[0])
OUT='/tmp/h/ek'; S="window.__game.scene.getScene('Duello')"; HU="window.__game.scene.getScene('DuelloHud')"
AD=lambda n,ms=33: "()=>{const s=%s,h=%s;let z=window.__zb=Math.max(window.__zb??0,window.__game.loop.time);for(let i=0;i<%d;i++){z+=%d;s.sys.step(z,%d);h.sys.settings.status===5&&h.sys.step(z,%d)}window.__zb=z}"%(S,HU,n,ms,ms,ms)
with sync_playwright() as p:
    br,pg,errs=acik(p,*map(int,BB.split('x')))
    def c(ad): pg.wait_for_timeout(700); pg.screenshot(path=f"{OUT}/{ad}_{BB}.jpg",type='jpeg',quality=90,timeout=120000); print(ad,flush=True)
    pg.evaluate("(d)=>{it(d);const s=P();s.takvim={gun:1,son:gunTarih()};s.duello=null;const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Map')}",os.environ.get('DIL','tr')); pg.wait_for_timeout(8000)
    pg.evaluate("()=>{const s=%s;s.closeModal();s.etkinlikler('duello')}"%M); pg.wait_for_timeout(3500); pg.evaluate("()=>{const s=%s;let z=window.__game.loop.time+500;for(let i=0;i<40;i++){z+=33;s.sys.step(z,33)}}"%M); c('du_sekme')
    pg.evaluate("()=>{const s=%s;s.closeModal();s.scene.start('Duello',{rakip:duelloMuhafiz(1)})}"%M)
    for _ in range(90):
        pg.wait_for_timeout(700)
        if pg.evaluate("()=>!!%s.basladi"%S): break
    print(errs[:4],flush=True); pg.evaluate(AD(40)); c('du1')
    for i in range(24):
        pg.evaluate(AD(60)); r=pg.evaluate("()=>{const b=%s;return [b.bitti,b.sure.toFixed(0),b.oran(0).toFixed(2),b.oran(1).toFixed(2)]}"%S); print(r,flush=True)
        if i in (2,5): c('du_%d'%i)
        if r[0]: break
        pg.evaluate("()=>{const b=%s;b.kahr.forEach(h=>h.buyuT<=0&&b.buyu(h))}"%S); 
        if i==4: pg.evaluate(AD(16)); c('du_buyu')
    pg.evaluate(AD(80)); c('du_son'); print(errs[:4]); br.close()
