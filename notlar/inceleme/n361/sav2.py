import cv2
s=open('/tmp/ipw/gez.py').read(); i=s.index('with sync_playwright() as p:\n    for e in'); exec(s[:i])
with sync_playwright() as p:
    br,pg,errs=ac(p,844,390)
    pts=pg.evaluate("()=>{const b="+BB+";b.n260Tur=1;b.gold=99999;b.basarimSay=()=>{};b.mey=null;const P=b.paths[0];const r=[];for(let d=0;d<=P.length;d+=10){const q=P.at(d);r.push([q.x,q.y])}b.startNextWave();return r}"); json.dump(pts,open('/tmp/b1/yolpts.json','w')); print(len(pts),pts[-1],flush=True)
    pg.wait_for_function("()=>{const b="+BB+";return b.enemies.length>0}",timeout=100000)
    for n,f in enumerate((.12,.7,.8,.85,.9,.94)):
        pg.evaluate("(f)=>{const b="+BB+";const e=b.enemies[0];e.alive&&(e.hp=e.maxHp,e.dist=b.paths[0].length*f)}",f); pg.wait_for_timeout(5000)
        xy=pg.evaluate("()=>{const b="+BB+",e=b.enemies[0],c=b.cameras.main;return e&&[(e.x-c.worldView.x)*c.zoom,(e.y-c.worldView.y)*c.zoom,b.scale.gameSize.width]}"); print(f,xy,flush=True)
        cek(pg,'e')
        if xy:
            r=cv2.imread(f'{OUT}/e.jpg'); k=r.shape[1]/xy[2]; x,y=int(xy[0]*k),int(xy[1]*k); a=cv2.copyMakeBorder(r,150,150,150,150,cv2.BORDER_CONSTANT); cv2.imwrite(f'{OUT}/e{n}.jpg',cv2.resize(a[y+30:y+220,x+10:x+290],None,fx=2.5,fy=2.5))
    print(errs); br.close()
