exec(open('/tmp/h/ks.py').read().split('\nwith sync_playwright()')[0])
OUT='/tmp/h/hd'; os.makedirs(OUT,exist_ok=True)
M=__import__('re').search(r'''^M *= *(["'])(.*)\1''',open('/tmp/th/araclar/gerileme.py').read(),8)[2]
with sync_playwright() as p:
    br,pg,errs=acik(p,*map(int,BB.split('x')))
    def harita(ad,js):
        pg.evaluate("()=>{%s;const g=window.__game;g.scene.getScenes(true)[0].scene.start('Map')}"%js); pg.wait_for_timeout(8000); pg.evaluate("()=>{const s=%s;let z=window.__game.loop.time;for(let i=0;i<30;i++){z+=33;s.sys.step(z,33)};s.closeModal()}"%M); pg.wait_for_timeout(2500); pg.screenshot(path=f"{OUT}/{ad}_{BB}.png",timeout=120000); print(ad,flush=True)
    harita('h1',"P().takvim={gun:1,son:gunTarih()};P().treasure=31;P().diamonds=7;P().magaza={}"); harita('h2',"P().treasure=98900;P().diamonds=1284500;P().magaza={naip:true,reklamsiz:true}")
    savas(pg,22); pg.wait_for_timeout(2500)
    for ad,al,can in (('s1','98900','31'),('s2','1250','6.2'),('s3','385','100')):
        pg.evaluate("([a,c])=>{const b=%s;b.gold=+a;b.castleHp=+c;const h=window.__game.scene.getScene('Hud');let z=window.__game.loop.time;for(let i=0;i<4;i++){z+=33;h.sys.step(z,33)}}"%B,[al,can]); pg.wait_for_timeout(1800); pg.screenshot(path=f"{OUT}/{ad}_{BB}.png",timeout=120000); print(ad,flush=True)
    print(errs[:4]); br.close()
