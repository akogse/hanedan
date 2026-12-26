import sys,os,json
OUT='/tmp/h/ks'; os.makedirs(OUT,exist_ok=True); sys.argv=['x',OUT,'8904']; BB=os.environ.get('BB','844x390'); os.environ['EK']=BB; os.chdir('/tmp/th')
s=open('araclar/n388/tk5.py').read(); i=s.index('with sync_playwright()'); exec(s[:i].replace('device_scale_factor=2','device_scale_factor=%s'%os.environ.get('DSF','2')))
B="window.__game.scene.getScene('Battle')"
STEP="(n)=>{const b=%s;let z=window.__z??window.__game.loop.time;for(let i=0;i<n;i++){z+=33;b.sys.step(z,33)}window.__z=z}"%B
with sync_playwright() as p:
    br,pg,errs=acik(p,*map(int,BB.split('x'))); print('acik',flush=True)
    for key in os.environ['HR'].split(','):
        sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+key); savas(pg,sid); pg.evaluate("()=>{window.__z=undefined}"); pg.wait_for_timeout(2500)
        print(key,pg.evaluate("()=>{const b=%s;return JSON.stringify([b.castle.texture.key,b.castle.displayWidth,b.castle.x,b.castle.y,b.paths.map(p=>{const q=p.at(p.length);return [Math.round(p.length),Math.round(q.x),Math.round(q.y)]})])}"%B),flush=True)
        if not os.environ.get("BOS"): pg.evaluate("()=>{const b="+B+";b.gold=99999;b.basarimSay=()=>{};b.mey=null;const T=['archer','frost','fire','ballista','storm'];b.stage.buildSpots.forEach((q,i)=>{b.build(i,T[i%5]);const t=b.towers[i];if(t){t.insaBitir?.();t.level=3;t.applyArt?.()}})}")
        pg.evaluate(STEP,420); pg.wait_for_timeout(1500); pg.screenshot(path=f"{OUT}/{key}_{BB}_a.jpg",type='jpeg',quality=93,timeout=120000)
        if os.environ.get('SAVAS'):
            print(pg.evaluate("()=>{const b=%s;b.hero.maxHp=b.hero.hp=1e6;b.startNextWave();return 1}"%B))
            for _ in range(25):
                pg.evaluate(STEP,14); n=pg.evaluate("()=>%s.enemies.length"%B)
                if n>=4: break
            r=pg.evaluate("()=>{const b=%s;b.castleHp=b.castleMax*0.2;b.updateCastleDamage();const r=[];b.enemies.slice(0,5).forEach((e,i)=>{const L=(e.path??b.paths[0]).length;const a=Object.keys(e).filter(k=>typeof e[k]==='number'&&/dist|yol|^d$|prog/i.test(k));r.push(a);e.dist=L-30-i*62;e.x=(e.path??b.paths[0]).at(e.dist).x;});return JSON.stringify([r[0],b.castle.texture.key])}"%B); print(r)
            pg.evaluate(STEP,6); pg.wait_for_timeout(800); pg.screenshot(path=f"{OUT}/{key}_{BB}_b.jpg",type='jpeg',quality=93,timeout=120000)
        print(errs[:3],flush=True)
    br.close()
