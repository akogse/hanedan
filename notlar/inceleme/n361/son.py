s=open('/tmp/ipw/gez.py').read(); i=s.index('with sync_playwright() as p:\n    for e in'); exec(s[:i])
with sync_playwright() as p:
    for e in os.environ['EK'].split(','):
        w,h=map(int,e.split('x')); br,pg,errs=ac(p,w,h)
        pg.evaluate("()=>{const b="+BB+";b.gold=99999;b.basarimSay=()=>{};b.mey=null;const T=['archer','frost','fire','ballista','storm'];b.stage.buildSpots.forEach((q,i)=>{b.build(i,T[i%5]);const t=b.towers[i];if(t){t.insaBitir?.();t.level=3;t.applyArt()}});window.__ev=[];const o=b.events.emit;b.events.emit=function(n,...a){try{window.__ev.push(n+':'+a.map(x=>typeof x=='number'?x:(x&&x.spot!==undefined?'k'+x.spot:typeof x)).join(','))}catch(e){}return o.call(this,n,...a)}}")
        pg.wait_for_function("()=>{const b="+BB+";return b.towers.every(t=>!t||(!t.insaGr&&!b.tweens.isTweening(t.sprite)))}",timeout=150000); pg.wait_for_timeout(int(os.environ.get('BEK','70000'))); cek(pg,f's_{w}')
        r=pg.evaluate("()=>{const b="+BB+";return b.towers.map((t,n)=>{const w=t.sprite.displayWidth*.3,h=t.sprite.displayHeight;let ok=0,top=0;const baska={};for(let fy of [-.62,-.5,-.38,-.26,-.14,-.02])for(let fx of [-1,-.5,0,.5,1]){top++;const v=b.hitTower(t.x+fx*w*(fy<-.3?.7:1),t.y+20+fy*h);const id=typeof v=='number'?v:b.towers.indexOf(v);if(id===n)ok++;else baska[id]=(baska[id]||0)+1}const o=b.hitTower(t.x,t.y-40);return [n,ok+'/'+top,JSON.stringify(baska),'orta:'+(typeof o=='number'?o:b.towers.indexOf(o))]})}")
        [print(q,flush=True) for q in r]
        print(w,errs[:2],flush=True); br.close()
