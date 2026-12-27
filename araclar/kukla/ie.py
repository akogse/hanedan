src=open('/tmp/h/mg.py').read().split('\nwith sync_playwright()')[0].replace("'tr'","'%s'"%__import__('os').environ.get('DIL','tr'))
exec(src)
DIL=os.environ.get('DIL','tr')
with sync_playwright() as p:
    br,pg,errs=acik(p,*map(int,BB.split('x')))
    if DIL=='en': pg.evaluate("()=>{localStorage.setItem('hk-dil','en'); try{Jt='en'}catch(e){}}")
    pg.evaluate("()=>{P().magaza={};P().takvim={gun:1,son:gunTarih()};P().diamonds=0;const g=window.__game;g.scene.getScenes(true)[0].scene.start('Map')}"); pg.wait_for_timeout(9000)
    for k in ('hami','hazine','pazar'):
        pg.evaluate("(k)=>{const s=%s;s.closeModal();s.magaza(k)}"%M,k); pg.wait_for_timeout(4500); pg.evaluate("()=>{const s=%s;let z=window.__game.loop.time;for(let i=0;i<30;i++){z+=33;s.sys.step(z,33)}}"%M); pg.wait_for_timeout(1200); pg.screenshot(path=f"{OUT}/{k}_{BB}_{DIL}.jpg",type='jpeg',quality=90,timeout=120000); print(k,flush=True)
    print(errs[:3]); br.close()
