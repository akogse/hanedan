import sys,os,json
OUT='/tmp/h/ky'; os.makedirs(OUT,exist_ok=True); sys.argv=['x',OUT,'8904']; os.environ['EK']='844x390'; os.chdir('/tmp/th')
s=open('araclar/n388/tk5.py').read(); i=s.index('with sync_playwright()'); exec(s[:i])
B="window.__game.scene.getScene('Battle')"
with sync_playwright() as p:
    br,pg,errs=acik(p,844,390); print('acik',flush=True)
    YER={'stage12_tam':(1235,697,.69,0xf6dcb8),'stage11_donus':(1200,742,.70,0xb4c0c4),'stage14_donus':(1440,737,.72,0xc4b8e0)}
    HER={'stage12_tam':(1150,612),'stage11_donus':(1172,655),'stage14_donus':(1372,850)}
    YUVA={'stage12_tam':[(1150,800),(1218,886)],'stage11_donus':[(1082,979),(1190,1035)]}
    for key in os.environ['HR'].split(','):
        X,Y,S,TON=YER[key]
        if key in YUVA: print('yuva',pg.evaluate("([k,[a,b]])=>{const q=TABLO['harita_'+k].spots.find(q=>Math.hypot((q.x??q[0])-a[0],(q.y??q[1])-a[1])<4);if(!q)return JSON.stringify(TABLO['harita_'+k].spots.slice(0,2));if(q.x!==undefined){q.x=b[0];q.y=b[1]}else{q[0]=b[0];q[1]=b[1]}return 1}",[key,YUVA[key]]))
        sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+key); savas(pg,sid); pg.wait_for_timeout(1500)
        pg.evaluate("(m)=>new Promise(r=>{const b=%s;b.load.image('kale_yan','gecici_kale/kale_yan.webp');if(m)b.load.image('m11','gecici_kale/m11.jpg');b.load.once('complete',()=>r(1));b.load.start()})"%B,key=='stage11_donus')
        pg.evaluate("()=>{const b="+B+";b.gold=99999;b.basarimSay=()=>{};b.mey=null;const T=['archer','frost','fire','ballista','storm'];b.stage.buildSpots.forEach((q,i)=>{b.build(i,T[i%5]);const t=b.towers[i];if(t){t.insaBitir?.();t.level=3;t.applyArt?.()}})}")
        pg.wait_for_function("()=>{const b="+B+";return b.towers.every(t=>!t||(!t.insaGr&&!b.tweens.isTweening(t.sprite)))}",timeout=150000); pg.evaluate("()=>{const b="+B+";let z=window.__game.loop.time;for(let i=0;i<150;i++){z+=33;b.sys.step(z,33)}}"); pg.wait_for_timeout(1500)
        GIZ="""([X,Y,S,TON,HX,HY])=>{const b=%s;let dd=0;const gez=(c)=>{for(const o of c){const k=o.texture&&o.texture.key;if(k&&/^kale_(buyuk|dik)|^avlu_/.test(k)){o.setVisible(false);if(/buyuk/.test(k))dd=o.depth}if(k&&/^tablo_stage11/.test(k)&&b.textures.exists('m11')){const w=o.displayWidth,h=o.displayHeight;o.setTexture('m11').setDisplaySize(w,h)}if(o.list)gez(o.list)}};gez(b.children.list);
          if(!window.__k||!window.__k.scene){window.__k=b.add.image(0,0,'kale_yan').setOrigin(66/1536,1126/1536).setScale(S).setPosition(X,Y).setDepth(Y+60);TON&&window.__k.setTint(TON)}
          b.hero.x=HX;b.hero.y=HY;b.hero.guardX=HX;b.hero.guardY=HY;b.hero.view.setPosition(HX,HY).setDepth(HY+1)}"""%B
        pg.evaluate("()=>{window.__k=null}"); pg.evaluate(GIZ,[X,Y,S,TON,*HER[key]]); pg.wait_for_timeout(2500); pg.evaluate(GIZ,[X,Y,S,TON,*HER[key]]); pg.screenshot(path=f"{OUT}/{key}_yeni.jpg",type='jpeg',quality=93,timeout=120000); print(key,errs[:2],flush=True)
    br.close()
