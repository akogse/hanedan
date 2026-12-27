exec(open('/tmp/h/ks.py').read().split('\nwith sync_playwright()')[0])
OUT='/tmp/h/nz'; os.makedirs(OUT,exist_ok=True)
with sync_playwright() as p:
    br,pg,errs=acik(p,844,390); print('acik',flush=True)
    pg.evaluate("()=>{P().magaza={naip:true,reklamsiz:true};P().hero='aldric'}"); savas(pg,1); pg.wait_for_timeout(3000)
    print(pg.evaluate("()=>{const h=%s.hero;P().magaza={};const a=heroCarpan('aldric');P().magaza={naip:true,reklamsiz:true};const c=heroCarpan('aldric');return JSON.stringify([h.sanat,h.walkAnim,h.atkAnim,h.maxHp,h.img.scaleX,h.img.displayHeight,a,c])}"%B),flush=True)
    def cek(ad,n): pg.evaluate(STEP,n); pg.wait_for_timeout(700); pg.screenshot(path=f"{OUT}/{ad}.jpg",type='jpeg',quality=92,timeout=120000); print(ad,pg.evaluate("()=>{const h=%s.hero;return [h.img.texture.key,h.x|0,h.y|0,h.alive,h.respawnT]}"%B),flush=True)
    pg.evaluate("()=>{const b=%s;b.gold=99999;const h=b.hero;h.x=1000;h.y=850;h.moveTo(700,870)}"%B); cek('yuru',25)
    pg.evaluate("()=>{const b=%s;const h=b.hero;h.maxHp=h.hp=1e5;b.startNextWave()}"%B)
    for _ in range(40):
        pg.evaluate(STEP,14)
        if pg.evaluate("()=>!!%s.hero.engaged"%B): break
    pg.evaluate("()=>%s.enemies.forEach(e=>{e.maxHp=e.hp=1e5})"%B); cek('savas',12); cek('savas2',7)
    pg.evaluate("()=>{const h=%s.hero;h.hp=1;h.takeHit(1e6)}"%B); cek('dustu',25); cek('dustu2',300); cek('dondu',185)
    print(errs[:4]); br.close()
