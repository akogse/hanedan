exec(open('/tmp/h/hd.py').read().split('\nwith sync_playwright()')[0])
OUT='/tmp/h/ek'; os.makedirs(OUT,exist_ok=True); HR=os.environ.get('LV','22,1').split(',')
def adim(pg,n=30): pg.evaluate("(n)=>{const s=%s; let z=window.__z2=Math.max(window.__z2??0,window.__game.loop.time); for(let i=0;i<n;i++){z+=33;s.sys.step(z,33)} window.__z2=z}"%M,n)
with sync_playwright() as p:
    br,pg,errs=acik(p,*map(int,BB.split('x')))
    def c(ad): pg.wait_for_timeout(1200); pg.screenshot(path=f"{OUT}/{ad}_{BB}.jpg",type='jpeg',quality=88,timeout=120000); print(ad,flush=True)
    pg.evaluate("()=>{P().treasure=98900;P().diamonds=12845;P().takvim={gun:1,son:gunTarih()};const g=window.__game;g.scene.getScenes(true)[0].scene.start('Map')}"); pg.wait_for_timeout(8000); adim(pg); pg.evaluate("()=>%s.closeModal()"%M); adim(pg,20); pg.wait_for_timeout(1500); c('harita')
    print(pg.evaluate("()=>{const c=window.__game.canvas.getBoundingClientRect();return [c.left,c.top,c.width,c.height,innerWidth,innerHeight]}"))
    for ad,js in (('magaza','s.magaza("hazine")'),('kahraman','s.heroDetay("aldric")'),('takvim','s.gunlukTakvim?.(!0)')):
        try: pg.evaluate("()=>{const s=%s;s.closeModal();%s}"%(M,js)); pg.wait_for_timeout(4500); adim(pg,40); c(ad)
        except Exception as e: print('HATA',ad,str(e)[:160],flush=True)
    for l in HR: savas(pg,int(l)); pg.wait_for_timeout(2500); c('b'+l)
    print(errs[:4]); br.close()
