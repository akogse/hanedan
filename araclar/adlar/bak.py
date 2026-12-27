# yeni adlar taşıyor mu: sayfa sayfa kare. DIL=tr/en BB=
exec(open('/tmp/h/hd.py').read().split('\nwith sync_playwright()')[0])
OUT='/tmp/h/ad'; os.makedirs(OUT,exist_ok=True); DIL=os.environ.get('DIL','tr')
def adim(pg,n=30): pg.evaluate("(n)=>{const s=%s; let z=window.__z2=Math.max(window.__z2??0,window.__game.loop.time); for(let i=0;i<n;i++){z+=33;s.sys.step(z,33)} window.__z2=z}"%M,n)
with sync_playwright() as p:
    br,pg,errs=acik(p,*map(int,BB.split('x')))
    def c(ad): pg.wait_for_timeout(900); pg.screenshot(path=f"{OUT}/{ad}_{BB}_{DIL}.jpg",type='jpeg',quality=88,timeout=120000); print(ad,flush=True)
    pg.evaluate("(d)=>{it(d);const s=P();s.takvim={gun:1,son:gunTarih()};s.treasure=5e6;s.diamonds=12845;s.taslar={cirak:3,usta:2,kral:1};s.canta=[];['silah','zirh','tilsim'].forEach(y=>[0,1,2].forEach(b=>s.canta.push(ganimetUret((b+1)%3,'aldric',y,b))));s.giyili={aldric:{silah:s.canta[1].id,zirh:s.canta[4].id,tilsim:s.canta[7].id}};const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Map')}",DIL); pg.wait_for_timeout(8000); adim(pg)
    for ad,js in (('hami','s.magaza("hami")'),('ayr','s.magaza("ayricalik")'),('pazar','s.magaza("pazar")'),('canta','s.cantaPanel("aldric")'),('tac','s.tacAgaci()'),('kahr','s.heroDetay("velmora")'),('salon','s.sanSalonu("usta")'),('bolum','s.stagePanel(ce.find(q=>q.id===22))')):
        try: pg.evaluate("()=>{const s=%s;s.closeModal();%s}"%(M,js)); pg.wait_for_timeout(9000 if ad=='tac' else 4000); adim(pg,45); ad=='canta' and (pg.evaluate("()=>{const s=%s;const f=(l)=>{for(const o of l){if(o.input?.enabled&&o.type==='Zone'&&o.width<220&&o.width>90&&o.getWorldTransformMatrix().tx>s.scale.width*.5&&o.listenerCount('pointerup')&&!window.__tik){window.__tik=1;o.emit('pointerup',{x:0,y:0,event:{}},0,0,{stopPropagation(){}})}if(o.list)f(o.list)}};f(s.modal)}"%M), pg.wait_for_timeout(1500), adim(pg,20)); c(ad)
        except Exception as e: print('HATA',ad,str(e)[:200],flush=True)
    savas(pg,14); pg.wait_for_timeout(2500)
    pg.evaluate("()=>{const b=%s;b.gold=9e4;const i=b.stage.buildSpots.findIndex((q,i)=>!b.stage.mineSpots.includes(i));b.openBuildMenu(i,'alchemist')}"%B); pg.evaluate("()=>{const b=%s,h=window.__game.scene.getScene('Hud');let z=window.__game.loop.time;for(let i=0;i<14;i++){z+=33;b.sys.step(z,33);h.sys.step(z,33)}}"%B); c('kur')
    pg.evaluate("()=>{const b=%s;b.closeMenu();b.build(4,'archer');const t=b.towers[4];t.insaBitir?.();t.level=3;b.openTowerMenu(4,t.def.branches[0].id);b.beginSpell?.(0);window.__game.scene.getScene('Hud').toast(m('spell.royalGuard')+': '+m('spell.royalGuard.desc'))}"%B); pg.evaluate("()=>{const b=%s,h=window.__game.scene.getScene('Hud');let z=window.__game.loop.time;for(let i=0;i<14;i++){z+=33;b.sys.step(z,33);h.sys.step(z,33)}}"%B); c('dal')
    print(errs[:4]); br.close()
