# Vorgath botu: 90 sn savaşı çizmeden oynar. KAC=kaçma başarısı, seviye ve yıldız değişir. Sonra gerçek fareyle sürükleme + duraklatma.
exec(open('/tmp/h/hd.py').read().split('\nwith sync_playwright()')[0])
S="window.__game.scene.getScene('Bekci')"; OUT='/tmp/h/ek'
def ac(pg,js=''):
    pg.evaluate("(d)=>{it(d);const s=P();s.takvim={gun:1,son:gunTarih()};s.bekciOgren=9;%s;const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Bekci')}"%js,os.environ.get('DIL','tr'))
    for _ in range(90):
        pg.wait_for_timeout(700)
        if pg.evaluate("()=>!!%s.basladi"%S): break
OYNA="""(kac)=>{const b=%s;let z=window.__game.loop.time+1;const t0=performance.now();let say=0;
 b.add.image=b.add.image; b.cameras.main.shake=()=>{};
 while(!b.bitti&&say<5200&&performance.now()-t0<95000){z+=40;say++;b.sys.step(z,40);
  for(const o of b.uyarilar){if(o.__k===undefined)o.__k=Math.random()<kac;if(!o.__k||o.t<.35)continue;for(const h of b.kahr)if(h.sag&&b.icinde(o,h)){const y=o.y>1400?o.y-o.ry-60:o.y+o.ry+60;h.git(h.x<o.x?o.x-o.rx-70:o.x+o.rx+70,y)}}
  if(!b.dusuyor)for(const h of b.kahr)if(h.buyuT<=0&&h.sag)b.buyu(h);}
 return [say,b.sev,b.yikim,Math.round(b.puan),(b.sevPuan/b.canT).toFixed(2),b.kahr.map(h=>[h.id,h.canT,+(h.guc).toFixed(2)]).join('|'),((performance.now()-t0)/1000).toFixed(0)]}"""%S
with sync_playwright() as p:
    br,pg,errs=acik(p,*map(int,BB.split('x')))
    xp=lambda n:"s.heroXp=Object.fromEntries(['aldric','sarya','velmora','thorgar'].map(h=>[h,%d]))"%n
    for ad,n,sev in (('Lv1',0,1),('Lv10',3000,1),('Lv18 sev4',30000,4)):
        for kac in (0,.5,.9):
            R=[]
            for _ in range(3): ac(pg,"s.bekci={sev:%d};"%sev+xp(n)); R.append(pg.evaluate(OYNA,kac))
            print(ad,'kac',kac,[(r[1],r[2],r[3],r[4]) for r in R],R[0][5][:40],flush=True)
    print(errs[:4]); br.close()
