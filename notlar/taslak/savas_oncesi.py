exec(open('/tmp/h/hd.py').read().split('\nwith sync_playwright()')[0])
MM=M; OUT='/tmp/h/tas/'
JS="""(async()=>{const s=%s,e=ce.find(q=>q.id===5)??bolumBul(5);s.closeModal();const hk=haritaKucuk(e);
const gk=[hk,'canta_ikon'].filter(q=>!s.textures.exists(q));await new Promise(r=>gk.length?sayfaIste(s,gk,r):r());
s.openModal(()=>{const PW=1840,PH=900,t=s.add.container(T/2,w/2+6);t.add(pe(s,0,0,PW,PH,m(e.nameKey)));
const y_=(x,y,q,b,r='#f4dc90',a='900',gn)=>{const o=s.add.text(x,y,q,{...z(b,r,a),align:'center',...(gn?{wordWrap:{width:gn}}:{})}).setOrigin(.5).setShadow(0,3,'#000',6,!1,!0);t.add(o);return o};
const LX=-430,RX=440,GW=760,GH=428,GY=-86;
const im=s.add.image(LX,GY,hk);const o=Math.max(GW/im.width,GH/im.height);im.setScale(o).setCrop((im.width-GW/o)/2,(im.height-GH/o)/2,GW/o,GH/o);t.add(im);
const cr=s.add.graphics();cr.lineStyle(6,0xc9a24a,1);cr.strokeRect(LX-GW/2,GY-GH/2,GW,GH);t.add(cr);
y_(LX,GY+GH/2+56,'6 dalga · Yeni düşman: Goblin Şamanı',34,'#e9e1cc','800',GW);
y_(RX,-300,'Kahramanını Seç',42);
['aldric','sarya'].forEach((k,i)=>{const x=RX+(i-.5)*340,R=i?82:92;const p=Ae(s,x,-102,R,'kahraman_'+k+'_portre',15255674);t.add(p);const f=s.add.image(x,-102,i?'brf_kahraman_yuva':'brf_kahraman_yuva_secili');f.setScale((R*2+4)/(i?.743:.645)/f.width);f.setY(-102-((i?.494:.521)-.5)*f.displayHeight);t.add(f);if(i){p.setAlpha(.75);f.setAlpha(.85)}y_(x,68,i?'Sarya':'Aldric',38,i?'#b9b29e':'#f4dc90')});
y_(RX,138,'Kışlaları güçlendirir',34,'#cfe2ff','800');
t.add(F(s,LX,PH/2-122,420,96,'Takviye Al',()=>{},'stone',{size:36}));
t.add(F(s,RX,PH/2-128,600,124,'',()=>{},'gold',{size:44}));y_(RX,PH/2-130,'Savaşa Başla',54);
return [t]});s.children.list.forEach(q=>{if(q.depth>=60&&q.depth<70)q.setVisible(false)});return 1})()"""%MM
with sync_playwright() as p:
    br,pg,errs=acik(p,*map(int,BB.split('x')))
    pg.evaluate("()=>{const t=P();t.hesapSoruldu=1;t.takvim={gun:1,son:gunTarih()};t.bestStars={1:3,2:3,3:2,4:3};t.basarimlar=BASARIM.map(x=>x[0]);t.rehber=new Proxy({},{get:()=>!0,set:()=>!0});t.treasure=9850;t.diamonds=240;const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Map')}")
    pg.wait_for_timeout(10000)
    pg.evaluate("()=>{const s=%s;s.closeModal();s.stagePanel(bolumBul(5))}"%MM); pg.wait_for_timeout(7000); pg.screenshot(path=OUT+'brif_eski.jpg',type='jpeg',quality=92,timeout=120000)
    print(pg.evaluate(JS)); pg.wait_for_timeout(6000); pg.screenshot(path=OUT+'brif_yeni.jpg',type='jpeg',quality=92,timeout=120000); print(errs[:3]); br.close()
