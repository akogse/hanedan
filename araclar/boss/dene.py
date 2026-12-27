exec(open('/tmp/h/hd.py').read().split('\nwith sync_playwright()')[0])
OUT='/tmp/h/ek'; S="window.__game.scene.getScene('Bekci')"; HU="window.__game.scene.getScene('BekciHud')"
AD=lambda n,ms=33: "()=>{const s=%s,h=%s;let z=window.__zb=Math.max(window.__zb??0,window.__game.loop.time);for(let i=0;i<%d;i++){z+=%d;s.sys.step(z,%d);h.sys.settings.status===5&&h.sys.step(z,%d)}window.__zb=z}"%(S,HU,n,ms,ms,ms)
with sync_playwright() as p:
    br,pg,errs=acik(p,*map(int,BB.split('x')))
    def c(ad): pg.wait_for_timeout(700); pg.screenshot(path=f"{OUT}/{ad}_{BB}.jpg",type='jpeg',quality=90,timeout=120000); print(ad,flush=True)
    pg.evaluate("()=>{const s=P();s.takvim={gun:1,son:gunTarih()};s.bekci=null;const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Bekci')}")
    for _ in range(40):
        pg.wait_for_timeout(2500)
        if _==1: c('bk0')
        if pg.evaluate("()=>!!%s.basladi"%S): break
    print(errs[:4],flush=True); pg.evaluate(AD(70)); c('bk1')
    for i in range(int(os.environ.get('N','5'))):
        pg.evaluate(AD(int(os.environ.get('AR','34')))); c('bk%d'%(i+2)); print(pg.evaluate("()=>{const b=%s;return JSON.stringify([b.t.toFixed(1),b.can,b.canT,b.evre,b.uyarilar.length,b.kahr.map(h=>[h.id,Math.round(h.can),h.canT,Math.round(h.x),Math.round(h.y),h.sag])])}"%S),flush=True)
    print(errs[:4],flush=True)
    pg.evaluate("()=>{const b=%s;b.can=Math.round(b.canT*.52);b.kahr.forEach(h=>{h.buyuT=0});b.buyu(b.kahr[2]);}"%S); pg.evaluate(AD(26)); c('bk_buyu'); pg.evaluate(AD(28)); c('bk_kiril'); pg.evaluate(AD(60)); c('bk_evre2')
    pg.evaluate("()=>{const b=%s;b.hasar(b.can+5,!0,1900,900)}"%S); pg.evaluate(AD(50)); c('bk_olum'); pg.evaluate(AD(75)); c('bk_sonuc')
    print(errs[:6]); br.close()
