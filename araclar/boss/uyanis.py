exec(open('/tmp/h/hd.py').read().split('\nwith sync_playwright()')[0])
OUT='/tmp/h/ek'; S="window.__game.scene.getScene('Bekci')"; HU="window.__game.scene.getScene('BekciHud')"
AD=lambda n,ms=33: "()=>{const s=%s,h=%s;let z=window.__zb=Math.max(window.__zb??0,window.__game.loop.time);for(let i=0;i<%d;i++){z+=%d;s.sys.step(z,%d);h.sys.settings.status===5&&h.sys.step(z,%d)}window.__zb=z}"%(S,HU,n,ms,ms,ms)
with sync_playwright() as p:
    br,pg,errs=acik(p,*map(int,BB.split('x')))
    def c(ad): pg.wait_for_timeout(700); pg.screenshot(path=f"{OUT}/{ad}_{BB}.jpg",type='jpeg',quality=90,timeout=120000); print(ad,flush=True)
    pg.evaluate("()=>{const s=P();s.takvim={gun:1,son:gunTarih()};s.bekci=null;const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Map')}"); pg.wait_for_timeout(7000); pg.evaluate("()=>{const s=%s;s.closeModal();s.etkinlikler('bekci')}"%M); pg.wait_for_timeout(5000); pg.evaluate("(n)=>{const s=%s;let z=window.__game.loop.time;for(let i=0;i<40;i++){z+=33;s.sys.step(z,33)}}"%M); c('bk_sekme')
    pg.evaluate("()=>{const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Bekci')}")
    for _ in range(80):
        pg.wait_for_timeout(500)
        if _==1 and not pg.evaluate("()=>!!%s.basladi"%S): c('bk0')
        if pg.evaluate("()=>!!%s.basladi"%S): break
    print(errs[:4],flush=True); pg.evaluate(AD(14)); c('bk_giris'); pg.evaluate(AD(56)); c('bk1')
    for i in range(int(os.environ.get('N','5'))):
        pg.evaluate(AD(int(os.environ.get('AR','34')))); c('bk%d'%(i+2)); print(pg.evaluate("()=>{const b=%s;return JSON.stringify([b.t.toFixed(1),b.can,b.canT,b.evre,b.uyarilar.length,b.kahr.map(h=>[h.id,Math.round(h.can),h.canT,Math.round(h.x),Math.round(h.y),h.sag])])}"%S),flush=True)
    print(errs[:4],flush=True)
    pg.evaluate("()=>{const b=%s;b.can=40}"%S); pg.evaluate(AD(20)); c('u1'); pg.evaluate(AD(36)); c('u2'); pg.evaluate(AD(46)); c('u3'); pg.evaluate(AD(60)); print(pg.evaluate("()=>{const b=%s;return [b.sev,b.can,b.canT,b.evre,b.yuk,b.sure,b.yikim,b.gov.govde.texture.key]}"%S),flush=True); c('u4')
    pg.evaluate("()=>{const b=%s;b.supur(1)}"%S); pg.evaluate(AD(44)); c('u_supur'); pg.evaluate("()=>{const b=%s;b.kahr[3].buyuT=0;b.buyu(b.kahr[3])}"%S); pg.evaluate(AD(12)); c('u_sersem')
    pg.evaluate("()=>{const b=%s;b.sure=.05;bekciKayit().kul=3}"%S); pg.evaluate(AD(60)); c('u_sonuc'); print(errs[:4]); br.close()
