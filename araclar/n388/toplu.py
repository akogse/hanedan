# tek tarayicida cok harita: bos + butun kuleler L3
s=open('araclar/n388/tk5.py').read(); i=s.index('with sync_playwright()'); exec(s[:i].replace('pg.goto(URL)','pg.goto(URL,wait_until="commit")').replace("isActive('Arka')\", 200000","isActive('Arka')\", 70000")) # ARKAKISA
import time
BB="window.__game.scene.getScene('Battle')"
with sync_playwright() as p:
    w,h=map(int,os.environ.get('EK','844x390').split('x')); br,pg,errs=acik(p,w,h); print('acik',flush=True)
    for key in KEYS:
        t0=time.time()
        try:
            sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} try{if(haritaTam(bolumBul(KIZILAY_ID))===key) return KIZILAY_ID}catch(x){} return null}",'harita_'+key)
            savas(pg,sid); pg.wait_for_timeout(2500); pg.screenshot(path=f"{OUT}/{key}_{w}_bos.jpg",type="jpeg",quality=92,timeout=120000)
            if os.environ.get('KULE'):
                pg.evaluate("()=>{const b="+BB+";b.gold=99999;b.basarimSay=()=>{};b.mey=null;const T=['archer','frost','fire','ballista','storm'];b.stage.buildSpots.forEach((q,i)=>{b.build(i,T[i%5]);const t=b.towers[i];if(t){t.insaBitir?.();t.level=3;t.applyArt()}});b.tweens.timeScale=25;b.time.timeScale=25}")
                pg.wait_for_function("()=>{const b="+BB+";return b.towers.every(t=>!t||(!t.insaGr&&!b.tweens.isTweening(t.sprite)))}",timeout=120000); pg.wait_for_timeout(3000); pg.screenshot(path=f"{OUT}/{key}_{w}_kule.jpg",type="jpeg",quality=92,timeout=120000)
            k=pg.evaluate(KALE); print(sid,key,'G',round(k['G']),round(time.time()-t0),errs[:1],flush=True)
        except Exception as e: print(key,'HATA',str(e)[:150],flush=True)
    br.close()
