s=open('/tmp/ipw/tk5.py').read(); i=s.index('with sync_playwright()'); exec(s[:i])
key='stage1_tam'; BB="window.__game.scene.getScene('Battle')"
def ac(p,w,h):
    br,pg,errs=acik(p,w,h); sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+key)
    pg.evaluate("([k,t])=>{TABLO['harita_'+k].takim=t;}",[key,json.loads(os.environ['TK'])[key]]); savas(pg,sid); pg.wait_for_timeout(2500); return br,pg,errs
def cek(pg,ad): pg.screenshot(path=f"{OUT}/{ad}.jpg",type="jpeg",quality=92,timeout=180000)
with sync_playwright() as p:
    for e in os.environ['EK'].split(','):
        w,h=map(int,e.split('x')); br,pg,errs=ac(p,w,h); cek(pg,f'g_{w}_bos'); print(w,json.dumps(pg.evaluate(KALE)),errs[:2],flush=True)
        if os.environ.get('DALGA'):
            print(pg.evaluate("()=>{const b="+BB+";b.gold=99999;b.basarimSay=()=>{};b.mey=null;[1,3,5,8].forEach((i,n)=>{b.build(i,['archer','frost','fire','ballista'][n]);b.towers[i]?.insaBitir?.()});b.startNextWave();return [b.waves.index,b.enemies.length]}"),flush=True)
            for n in range(int(os.environ['DALGA'])):
                pg.wait_for_timeout(28000); cek(pg,f'd_{w}_{n}'); print(n,pg.evaluate("()=>{const b="+BB+";return [Math.round(b.time.now),b.lives??b.can,b.enemies.filter(e=>e.alive).map(e=>[Math.round(e.x),Math.round(e.y)])]}"),errs[:2],flush=True)
        br.close()
