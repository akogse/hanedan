exec(open('/tmp/h/hd.py').read().split('\nwith sync_playwright()')[0])
MM=M; OUT='/tmp/h/tas/'
YENI="""(async()=>{const s=%s,h0=s.children.list.slice();
const bekle=k=>new Promise(r=>{const e=k.filter(q=>!s.textures.exists(q));e.length?sayfaIste(s,e,r):r()});
await bekle(['bk_afis','du_afis','itt_savas','son_sahne','canta_ikon','perde_1']);
// ekrana sabit eski parcalar gider
h0.forEach(o=>{if(o!==s.world&&(o.depth>=58))o.setVisible(false)}); s.tweens.killAll();
// kilitli dugumler haritayi doldurmaz: yalniz gecilenler ve siradaki
const top=Math.max(0,...Object.keys(P().bestStars).map(Number)), sira=top+1;
for(const [id,n] of s.nodes){ if(+id>sira){n.setAlpha(+id<=sira+3?.6:0)} else if(+id<sira){n.setScale(n.scale*.9);(n.list??[]).forEach(q=>{const k=q.texture?.key??'';if(/flama|bayrak|soru|sancak|hava/.test(k)||q.text==='?'){q.setVisible(false)}});window.__dug=(n.list??[]).map(q=>q.type+':'+(q.texture?.key??'')+':'+(q.text??'')+'@'+Math.round(q.x)+','+Math.round(q.y))} }
const E=(x,y,k,b)=>wt(C(s,x,y,k,1),b);
const golge=s.add.graphics().setDepth(60);golge.fillGradientStyle(0x060b1c,0x060b1c,0x060b1c,0x060b1c,.85,.85,0,0);golge.fillRect(-Ke,0,at,190);golge.fillGradientStyle(0x060b1c,0x060b1c,0x060b1c,0x060b1c,0,0,.92,.92);golge.fillRect(-Ke,w-300,at,300);
const yaz=(x,y,t,b,r='#f4dc90',o=[.5,.5],a='900')=>s.add.text(x,y,t,{...z(b,r,a)}).setOrigin(...o).setShadow(0,3,'#000',6,!1,!0).setDepth(64);
// sol ust: kim oldugun, tek sayi
const px=Math.max(Be,30)+96,py=112; s.add.existing(Ae(s,px,py,62,'kahraman_aldric_portre',15255674)).setDepth(63);
{const fr=s.add.image(px,py,'brf_kahraman_yuva_secili').setDepth(63);fr.setScale(128/.6/fr.width)}
yaz(px+104,py-24,'Kuzeyhan',38,'#f4dc90',[0,.5]); yaz(px+104,py+22,'Güç 14.820',30,'#cfe2ff',[0,.5],'800');
// sag ust: iki para ve ayar
let x=T-Math.max(Be,30)-60; const ay=E(x,86,'ikon_disli',62).setDepth(64);
const para=(ik,t,arti)=>{const g=yaz(0,86,t,38,'#fff1c8',[1,.5]);g.x=x-78;const i=E(g.x-g.width-46,86,ik,66).setDepth(64);x=i.x-6;};
x-=0;para('ikon_elmas','1.240');x-=0;para('ikon_hazine','98,5K');
// alt: dort yer, ortada tek buyuk is
const yer=(cx,ik,ad,b=84)=>{const c=s.add.container(cx,w-158).setDepth(63);const ds=s.add.image(0,0,'brf_madalyon_kule');ds.setScale(144/.72/ds.width);ds.setY(-(0.538-.5)*ds.displayHeight);const gg=s.add.graphics();gg.fillStyle(0x0c1634,1);gg.fillCircle(0,0,68);c.add([gg,E(0,-2,ik,b),ds]);yaz(cx,w-42,ad,38);return c};
const BW=720,ar=(T-2*Be-BW)/4; yer(Be+ar*.62,'canta_ikon','Pazar',88); yer(Be+ar*1.52,'ikon_kalkan','Ordu',80); yer(T-Be-ar*1.52,'ikon_etkinlik','Arena',84);bildirimMuhru(s,T-Be-ar*1.52+58,w-216,26,2).setDepth(66); yer(T-Be-ar*.62,'ikon_bayrak','İttifak',80);
const d=F(s,T/2,w-104,BW,140,'',()=>{},'gold',{size:40}).setDepth(63);yaz(T/2,w-106,'Savaşa Gir',58);

window.__sira=sira; s.focusOn&&s.nodes.get(sira)&&s.focusOn(s.nodes.get(sira).x);
return 1})()"""%MM
ARENA="""(async()=>{const s=%s;const g=s.add.rectangle(-Ke,0,at,w,0x060b1c,.93).setOrigin(0).setDepth(70);
const yaz=(x,y,t,b,r='#f4dc90',a='900',gn)=>s.add.text(x,y,t,{...z(b,r,a),align:'center',...(gn?{wordWrap:{width:gn}}:{})}).setOrigin(.5).setShadow(0,3,'#000',6,!1,!0).setDepth(74);
yaz(T/2,86,'Arena',66);
const K=[['du_afis','Taht Düellosu','Bir rakibe saldır','2 hak'],['bk_afis','Vorgath','Devi birlikte devir','3 hak'],['itt_savas','İttifak Savaşı','Kalan 14 saat','Açık'],['son_sahne','Son Kale','Kaç dalga dayanırsın?','Rekor 21']];
const ARA=36,KW=Math.min(500,(T-2*Be-120-3*ARA)/4),KH=740,y=w/2+60,x0=T/2-(4*KW+3*ARA)/2+KW/2;
K.forEach(([k,ad,alt,rz],i)=>{const x=x0+i*(KW+ARA),t=s.textures.get(k).getSourceImage(),IW=KW-24,IH=400;const im=s.add.image(x,y-KH/2+12+IH/2,k).setDepth(72);const o=Math.max(IW/t.width,IH/t.height);im.setScale(o).setCrop((t.width-IW/o)/2,(t.height-IH/o)/2,IW/o,IH/o);
const z0=s.add.rectangle(x,y,KW-20,KH-20,0x0b1430,1).setDepth(71);
const cer=s.add.nineslice(x,y,'panel_kucuk',void 0,KW/.42,KH/.42,154,154,154,154).setScale(.42).setDepth(73);
yaz(x,y+78,ad,46);yaz(x,y+136,alt,31,'#e9e1cc','700',KW-60);yaz(x,y+186,rz,31,'#9fd0ff','800');F(s,x,y+KH/2-92,KW-130,84,i==2?'Katıl':'Gir',()=>{},'gold',{size:36}).setDepth(74);
0});
ds(s,T-Be-60,86,()=>{},96).setDepth(75);return 1})()"""%MM
with sync_playwright() as p:
    br,pg,errs=acik(p,*map(int,BB.split('x')))
    pg.evaluate("()=>{const t=P();t.hesapSoruldu=1;t.takvim={gun:1,son:gunTarih()};t.bestStars={1:3,2:3,3:2,4:3,5:3,6:3,7:2,8:3};t.basarimlar=BASARIM.map(x=>x[0]);t.rehber=new Proxy({},{get:()=>!0,set:()=>!0});t.treasure=98500;t.diamonds=1240;t.yeniVaka=0;const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Map')}")
    ST="()=>{const s=%s;let z=window.__z??window.__game.loop.time;for(let i=0;i<40;i++){z+=33;s.sys.step(z,33)}window.__z=z}"%MM
    pg.wait_for_timeout(9000)
    for i in range(8): pg.evaluate(ST); pg.wait_for_timeout(500)
    if os.environ.get('ESKI'): pg.screenshot(path=OUT+f'eski_{BB}.jpg',type='jpeg',quality=92,timeout=120000)
    print(pg.evaluate(YENI))
    for i in range(3): pg.evaluate(ST); pg.wait_for_timeout(600)
    print(pg.evaluate('()=>window.__dug'))
    pg.screenshot(path=OUT+f'yeni_{BB}.jpg',type='jpeg',quality=92,timeout=120000)
    print(pg.evaluate(ARENA)); pg.wait_for_timeout(3000); pg.evaluate(ST); pg.wait_for_timeout(1500)
    pg.screenshot(path=OUT+f'arena_{BB}.jpg',type='jpeg',quality=92,timeout=120000)
    print(errs[:4]); br.close()
