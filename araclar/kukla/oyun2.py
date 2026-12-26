import sys,os,json,time,base64
OUT='/tmp/h/kukla/f2'; os.makedirs(OUT,exist_ok=True); sys.argv=['x',OUT,'8904','stage1_tam']; os.environ['EK']='1050x450'; os.chdir('/tmp/th')
s=open('araclar/n388/tk5.py').read(); i=s.index('with sync_playwright()'); exec(s[:i])
T=json.load(open('/tmp/th/gecici_naip/t.json')); SAHNE=os.environ.get('SAHNE','yukari,asagi,savas').split(',')
with sync_playwright() as p:
    br,pg,errs=acik(p,1050,450); print("acik",flush=True); savas(pg,1); print("savas",flush=True); B="window.__game.scene.getScene('Battle')"
    pg.evaluate("""(T)=>new Promise(r=>{const b=%s;for(const k in T)b.load.spritesheet('naip_'+k,'gecici_naip/'+k+'.webp',{frameWidth:T[k].w,frameHeight:T[k].h});b.load.once('complete',()=>r(1));b.load.start()})"""%B,T); print('yuk',flush=True)
    pg.evaluate("""(T)=>{const b=%s,h=b.hero;b.gold=99999;window.__s=b.add.sprite(h.x,h.y,'naip_on_bekle',0);const D={yan:86,arka:62,on:62};let px=h.x,py=h.y,yol=0,yon='yan',ters=false,bek=0,dvs=0;
      window.__sifir=()=>{px=h.x;py=h.y;yol=0};
      const bir=()=>{const dx=h.x-px,dy=h.y-py,d=Math.hypot(dx,dy);px=h.x;py=h.y;const im=h.img,k=im.texture.key;let a,f;
        if(/saldiri|yetenek/.test(k)){a='yan_'+(/saldiri/.test(k)?'saldiri':'yetenek');f=+im.frame.name||0;ters=im.flipX!==(im.scaleX<0);dvs=60}
        else if(d>.2){yol+=d;yon=Math.abs(dy)>1.3*Math.abs(dx)?(dy<0?'arka':'on'):'yan';if(Math.abs(dx)>.3)ters=dx<0;a=yon+'_yuru';f=Math.floor(yol/D[yon]*20)%%20;dvs=0}
        else{bek+=.45;dvs--;a=(h.engaged||dvs>0?'yan':'on')+'_bekle';f=Math.floor(bek)%%24}
        const t=T[a],S=window.__s,o=.3698;im.setVisible(false);S.setTexture('naip_'+a,Math.min(t.n-1,f)).setOrigin(ters?1-t.ox:t.ox,t.oy).setScale(o).setFlipX(ters).setPosition(h.x,h.y).setDepth(h.view.depth+.5);return [a,f]};
      window.__adim=(n)=>{const g=window.__game;let z=window.__z??g.loop.time,r;for(let i=0;i<n;i++){z+=33;b.sys.step(z,33);r=bir()}window.__z=z;return [...r,h.img.texture.key,Math.round(h.x),Math.round(h.y),b.enemies.length]}}"""%B,T)
    pg.evaluate("()=>window.__game.loop.sleep()")
    say=[0]; print('hazir',flush=True)
    def git(x,y): pg.evaluate("([x,y])=>{const h=%s.hero;h.capaX=h.guardX=x;h.capaY=h.guardY=y}"%B,[x,y])
    def koy(x,y): pg.evaluate("([x,y])=>{const h=%s.hero;h.x=x;h.y=y;h.maxHp=h.hp=4000;h.view.setPosition(x,y);window.__sifir()}"%B,[x,y])
    def cek(ad,n,hedef=None):
        for j in range(n):
            r,d=pg.evaluate("()=>{const r=window.__adim(2);const R=window.__game.renderer;R.preRender();window.__game.scene.render(R);R.postRender();return [r,window.__game.canvas.toDataURL('image/jpeg',.92)]}")
            open(f"{OUT}/{ad}_{say[0]:03d}.jpg","wb").write(base64.b64decode(d.split(',')[1])); say[0]+=1
            if j%8==0: print(ad,j,r,flush=True)
            if hedef and abs(r[3]-hedef[0])+abs(r[4]-hedef[1])<8: break
    if 'yukari' in SAHNE:
        koy(610,893); git(850,872); cek('a',45,(850,872)); git(920,770); cek('a',30,(920,770)); git(935,480); cek('a',60,(935,480))
    if 'asagi' in SAHNE: koy(1385,430); git(1400,690); cek('b',50,(1400,690)); cek('b',8)
    if 'savas' in SAHNE:
        koy(820,876); git(820,876); pg.evaluate("()=>%s.startNextWave()"%B)
        for k in range(60):
            r=pg.evaluate("()=>{const b=%s;window.__adim(12);return Math.max(-999,...b.enemies.map(e=>e.x))}"%B)
            if r>500: break
        pg.evaluate("()=>{%s.enemies.forEach(e=>{e.maxHp=e.hp=e.hp*6})}"%B); git(700,882); cek('c',62)
    print(errs[:3]); br.close()
