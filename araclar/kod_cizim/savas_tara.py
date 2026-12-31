import re
exec(open('/tmp/h/tam_tara.py').read().split('\nwith sync')[0].replace("bas,son=int(sys.argv[1]),int(sys.argv[2])",""))
B="window.__game.scene.getScene('Battle')"
def ileri(pg,n): pg.evaluate("(n)=>{const b=%s,h=%s;let z=window.__zz=Math.max(window.__zz??0,window.__game.loop.time);for(let i=0;i<n;i++){z+=33;b.sys.step(z,33);i%%4||h.sys.step(z,33)}window.__zz=z}"%(B,HD),n)
top={}
with sync_playwright() as p:
    br,pg,errs=acik(p,932,430); pg.evaluate(YAMA); pg.evaluate("()=>{%s for(let i=21;i<=32;i++)s.bestStars[i]=3}"%hazir)
    for lv in map(int,os.environ['LV'].split(',')):
        try:
            savas(pg,lv); pg.wait_for_timeout(3000)
            pg.evaluate("()=>{const h=%s;h.closeModal?.();const b=%s;b.gold=99999;const T=Object.keys(oe);b.stage.buildSpots.forEach((q,i)=>{try{b.build(i,T[i%%T.length]);b.towers[i]?.insaBitir?.()}catch(e){}});for(let k=0;k<2;k++)b.towers.forEach(t=>{try{t&&b.upgrade?.(t)}catch(e){}});b.startNextWave()}"%(HD,B)); ileri(pg,260); pg.wait_for_timeout(2500)
            for tur in range(2):
                pg.screenshot(path=f'{OUT}/savas{lv}_{tur}.jpg',type='jpeg',quality=88,timeout=120000)
                r=pg.evaluate(KOD)
                for k,v in r.items():
                    a=re.sub(r' \d+x\d+$','',k) if 1 else k; top.setdefault(a,[0,k.split(' ')[-1],set()]); top[a][0]=max(top[a][0],v); top[a][2].add(lv)
                pg.evaluate("()=>{const b=%s;b.castleHp=Math.max(b.castleHp,1e9);try{b.startNextWave()}catch(e){}}"%B); ileri(pg,330); pg.wait_for_timeout(1500)
            print('bolum',lv,flush=True)
        except Exception as e: print('!!',lv,str(e)[:200],flush=True)
    for k,v in sorted(top.items()): print(k[:150],v[0],v[1],sorted(v[2]))
    print('hata',errs[:3]); br.close()
