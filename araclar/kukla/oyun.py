import sys,os,json,time
OUT='/tmp/h/kukla/f'; os.makedirs(OUT,exist_ok=True); sys.argv=['x',OUT,'8904','stage1_tam']; os.environ['EK']='1050x450'; os.chdir('/tmp/th')
s=open('araclar/n388/tk5.py').read(); i=s.index('with sync_playwright()'); exec(s[:i])
T=json.load(open('/tmp/th/gecici_naip/t.json')); N=int(os.environ.get('N','4'))
with sync_playwright() as p:
    br,pg,errs=acik(p,1050,450); savas(pg,1); B="window.__game.scene.getScene('Battle')"
    pg.evaluate("""(T)=>new Promise(r=>{const b=%s;for(const k in T)b.load.spritesheet('naip_'+k,'gecici_naip/'+k+'.webp',{frameWidth:T[k].w,frameHeight:T[k].h});b.load.once('complete',r);b.load.start()})"""%B,T)
    print(pg.evaluate("""(T)=>{const b=%s,h=b.hero; window.__T=T; window.__dx=-0;
      const f=b.path?.[0]; b.gold=99999; window.__s=b.add.sprite(h.x+230,h.y,'naip_bekle',0); window.__sh=b.add.ellipse(0,0,92,26,0,0.3);
      const re=h.play.bind(h);
      window.__adim=(n)=>{const g=window.__game;let z=window.__z??(g.loop.time);for(let i=0;i<n;i++){z+=33;b.sys.step(z,33)}window.__z=z;
        const im=h.img,k=(h.anim||im.texture.key)+'',m=/(yuru|bekle|saldiri)$/.exec(im.texture.key)||/(yuru|bekle|saldiri)$/.exec(k),a=m?m[1]:(/yetenek/.test(im.texture.key)?'saldiri':/arka/.test(im.texture.key)?'yuru':'bekle'),t=T[a];
        const S=window.__s;S.setTexture('naip_'+a,Math.min(t.n-1,+im.frame.name||0)).setOrigin((im.flipX!==(im.scaleX<0))?1-t.ox:t.ox,t.oy).setScale(Math.abs(im.scaleX)*(h.view?.scaleX??1)*(et[im.texture.key]?.bodyHeight??347)/318,Math.abs(im.scaleY)*(h.view?.scaleY??1)*(et[im.texture.key]?.bodyHeight??347)/318);
        S.setFlipX(im.flipX!==(im.scaleX<0)).setPosition(h.x+window.__ox,h.y+window.__oy).setDepth(h.view.depth+1);window.__sh.setPosition(S.x,S.y).setDepth(h.view.depth-.5);
        return [im.texture.key,im.frame.name,Math.round(h.x),Math.round(h.y),b.enemies.length]};
      window.__ox=230;window.__oy=0;
      return [h.x,h.y,h.img.texture.key,h.img.scaleX,h.view.scaleX,Object.keys(b.waves).slice(0,30),b.stage.paths?.[0]?.slice?.(0,12)]}"""%B,T))
    pg.evaluate("()=>{window.__game.loop.sleep()}")
    import base64
    print(pg.evaluate("""()=>{const b=%s,h=b.hero; b.startNextWave(); return 1}"""%B))
    h0=(1000,884)
    for k in range(60):
        r=pg.evaluate("()=>{const b=%s;window.__adim(12);return [b.enemies.length,Math.max(-999,...b.enemies.map(e=>e.x))]}"%B)
        if k%5==0: print(k,r,flush=True)
        if r[1]>430: break
    pg.evaluate("""()=>{const h=%s.hero;h.x=1130;h.y=865;h.capaX=h.guardX=880;h.capaY=h.guardY=905;h.maxHp=h.hp=4000;h.view.setPosition(h.x,h.y);window.__ox=185;window.__oy=16}"""%B)
    if os.environ.get('CAN'): pg.evaluate("()=>{const b=%s;b.enemies.forEach(e=>{e.maxHp=e.hp=(e.maxHp||e.hp)*6})}"%B)
    for j in range(N):
        r,d=pg.evaluate("()=>{const r=window.__adim(2);window.__game.renderer.preRender();window.__game.scene.render(window.__game.renderer);window.__game.renderer.postRender();return [r,window.__game.canvas.toDataURL('image/jpeg',.92)]}")
        open(f"{OUT}/{j:03d}.jpg","wb").write(base64.b64decode(d.split(',')[1])); print(j,r,flush=True) if j%6==0 else None
    print(errs[:3]); br.close()
