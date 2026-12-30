exec(open('/tmp/h/ana.py').read().split("    for l in LS:")[0]+r'''
    ORT="""const y_=(t,x,y,q,b,r='#f4dc90',ox=.5,en)=>{const o=anaYazi(s,x,y,q,b,r,ox,en);t.add(o);return o};
    const bar=(t,x,y,W,o)=>{const f=s.add.image(x,y,'z_xp_cerceve');f.setScale(W/f.width);const iw=W*.859,ih=f.displayHeight*.413;const d=s.add.tileSprite(x-iw/2,y,iw*o,ih,'z_xp_dolgu').setOrigin(0,.5);d.tileScaleY=ih/32;t.add([d,f])};"""
    KAH="""(sek)=>{const s=%s;%s s.closeModal();const kur=()=>s.openModal(()=>{const PW=1760,PH=880,t=s.add.container(T/2,w/2+10);t.ustPay=18;t.ustGizle=!0;t.add(pe(s,0,0,PW,PH,'Aldric'));
     const h=s.add.image(-560,14,'kh_tam_aldric');h.setScale(660/h.height);t.add(s.add.image(-560,0,'z_isik').setBlendMode(1).setAlpha(.4).setTint(0x9fc4ff).setDisplaySize(900,900));t.add(h);
     const RX=190;[['Güçlendir',0],['Yetenekler',1],['Rünler',2]].forEach(([a,i])=>{const b=F(s,RX+(i-1)*318,-262,300,84,a,()=>{},i==sek?'gold':'stone',{});b.setAlpha(i==sek?1:.7);t.add(b)});
     if(sek==0){y_(t,RX,-150,'Seviye 1',56);bar(t,RX,-78,640,.18);y_(t,RX,-14,'Sonraki seviye: +%%4 güç, +%%4 can',34,'#cfe2ff');
       t.add(F(s,RX,90,660,128,'',()=>{},'gold',{}));y_(t,RX-92,88,'Eğit',50,'#fff1c8');{const y=y_(t,RX+62,88,'4.000',44,'#fff1c8',0);t.add(wt(C(s,RX+22,88,'ikon_hazine',1),56))}
       for(let i=0;i<5;i++)t.add(wt(C(s,RX+(i-2)*84,218,i<1?'ikon_yildiz_hud':'ikon_yildiz_bos',1),66).setAlpha(i<1?1:.6));
       t.add(F(s,RX,310,540,96,'',()=>{},'stone',{}));y_(t,RX-54,309,'Yıldız al',38);y_(t,RX+92,309,'800',38,'#cfe2ff',0);t.add(wt(C(s,RX+62,309,'ikon_elmas',1),46))}
     else{y_(t,RX,-178,'2 puanın var',36,'#9fd0ff');[['buyu_saldiri','Saldırı','+%%8 güç',2],['buyu_savunma','Savunma','+%%10 can',1],['buyu_buyu','Büyü','Hızlı büyü',0]].forEach(([k,a,d,n],i)=>{const x=RX+(i-1)*324,c=us(s,312,470,!1).setPosition(x,92);t.add(c);const ik=['ikon_kilic','ikon_kalkan','ikon_buyu'][i];t.add(wt(C(s,x,-66,M(ik)?ik:'ikon_yildiz_hud',1),96));y_(t,x,20,a,42);y_(t,x,68,d,30,'#e9e1cc');for(let q=0;q<4;q++)t.add(wt(s.add.image(x+(q-1.5)*46,126,q<n?'nokta_dolu':'nokta_bos'),30));t.add(F(s,x,226,230,84,'Artır',()=>{},'gold',{}))})}
     t.add(ds(s,...KapatYer(s,PW,PH),()=>{}));return [t]});sayfaIste(s,['kh_tam_aldric','z_xp_cerceve','z_xp_dolgu','nokta_dolu','nokta_bos'].filter(k=>zt[k]),kur)}"""%(MM,ORT)
    GUC="""()=>{const s=%s;%s s.closeModal();const kur=()=>s.openModal(()=>{const PW=1500,PH=860,t=s.add.container(T/2,w/2+10);t.ustPay=18;t.ustGizle=!0;t.add(pe(s,0,0,PW,PH,'Krallık Gücü'));
     t.add(wt(C(s,-150,-232,'guc_amblemi',1),110));y_(t,-70,-232,'1.980',92,'#ffe6a0',0);
     y_(t,-470,-96,'Şövalye',46);y_(t,470,-96,'Lord',46,'#b9b29e');bar(t,0,-96,640,.92);y_(t,0,-26,'Lord olmana 20 güç kaldı · 150 elmas',36,'#cfe2ff');
     y_(t,0,66,'Gücünü artır',40);
     [['ikon_kalkan','Kahramanlar'],['ikon_tac','Taç Ağacı'],['canta_ikon','Eşyalar']].forEach(([k,a],i)=>{const x=(i-1)*400;t.add(F(s,x,166,370,104,a,()=>{},'gold',{}))});
     t.add(F(s,0,304,420,88,'Sıralama',()=>{},'stone',{}));
     t.add(ds(s,...KapatYer(s,PW,PH),()=>{}));return [t]});sayfaIste(s,['z_xp_cerceve','z_xp_dolgu','guc_amblemi'].filter(k=>zt[k]),kur)}"""%(MM,ORT)
    for ad,js in (('kah0',KAH),('kah1',KAH),('guc',GUC)):
        pg.evaluate(js) if ad=='guc' else pg.evaluate(js,int(ad[-1])); pg.wait_for_timeout(5000)
        for i in range(3): pg.evaluate(ST); pg.wait_for_timeout(700)
        pg.screenshot(path=OUT+f'p_{ad}.jpg',type='jpeg',quality=91,timeout=120000)
    print(errs[:4]); br.close()
''')
