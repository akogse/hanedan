"""32 bölümün dalgalarını üretir ve kaynak/oyun.js içindeki // SEFER-DALGA-BAS ... // SEFER-DALGA-SON arasına yazar.
Zorluk eğrisi eski 16 bölümün ölçülen zorluğundan (dalga canı × sayı, zırh düzeltmesi) çıkarıldı; uzun bölümlerde
son dalga, toplanan altına göre sqrt(dalga oranı) kadar büyütülür. Rastgelelik bölüm numarasıyla tohumlanır (her çalıştırmada aynı).
kullanım: python3 araclar/sefer_dalga.py"""
import json, math, random, os, re
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EN = {  # can, zırh, uçar, ağır (bölüm sonuna doğru), aralık (sn)
 'goblin':(32,0,0,0,0.9),'wolf':(24,0,0,0,0.55),'shieldBandit':(80,.3,0,1,1.6),'armoredBandit':(150,.5,0,1,2.2),
 'raven':(38,0,1,0,0.8),'goblinShaman':(70,0,0,1,1.8),'swampSlime':(200,.1,0,1,2.4),
 'skeleton':(50,.15,0,0,0.8),'fireImp':(38,0,0,0,0.6),'gargoyle':(120,.45,1,1,1.6),'varholKnight':(360,.55,0,1,2.6),
 'ghost':(70,0,0,0,0.9),'necromancer':(110,.1,0,1,2.2),'runeGuard':(240,.25,0,1,2.2),'iceTroll':(420,.3,0,1,3.0),
 'ram':(650,.6,0,1,4.0),'boneGiant':(950,.35,0,1,4.5)}
BOSS = {'goblinChief':620,'alphaWolf':760,'banditCaptain':1050,'garrik':1200,'iskar':2600,'kemikKral':6000,
        'varholKomutani':360*4.5,'buzTroluReisi':420*4.5,'kemikDevAta':950*3.2}
# eski zorluk: q (eski bölüm 1..16) için son dalga ve dalga sayısı
PEAK = [330,700,1700,3200,4300,4600,5200,5600,6400,7400,8600,10000,12000,13500,16000,18500]
WOLD = [3,3,3,4,4,4,5,5,5,5,6,6,6,6,7,7]
GOLD = [260,300,340,460,480,600,640,680,720,880,800,960,960,1250,1120,1200]
def ip(a,q):
    i=min(len(a)-2,max(0,int(math.floor(q-1)))); f=q-1-i
    return a[i]*(1-f)+a[i+1]*f
# 32 bölüm: (tür, dalga, yeni düşman, bosslar[(dalga, ad, durum)], sürpriz)
S = {
 1:('tanitim',3,['goblin'],[],None), 2:('tanitim',3,['wolf'],[],None), 3:('secim',4,[],[],None),
 4:('dusen',5,[],[(5,'goblinChief','kacar')],None),
 5:('tanitim',5,['shieldBandit'],[],None), 6:('tanitim',6,['armoredBandit'],[],None), 7:('secim',6,[],[],'zirhli'),
 8:('dusen',7,[],[(4,'goblinChief','kinli'),(7,'alphaWolf','kacar')],None),
 9:('tanitim',7,['raven'],[],None), 10:('tanitim',8,['goblinShaman'],[],None), 11:('secim',8,[],[],'kuzgun'),
 12:('dusen',9,[],[(5,'alphaWolf','kinli'),(9,'banditCaptain','kacar')],None),
 13:('tanitim',9,['swampSlime'],[],None), 14:('tanitim',10,[],[],None), 15:('savunma',10,[],[],'akin'),
 16:('gerial',11,[],[(6,'banditCaptain','kinli'),(11,'garrik','kacar')],None),
 17:('tanitim',9,['skeleton'],[],None), 18:('tanitim',9,['fireImp'],[],None), 19:('secim',10,[],[],'olu'),
 20:('dusen',10,[],[(5,'garrik','kinli'),(10,'iskar','kacar')],None),
 21:('tanitim',10,['gargoyle'],[],None), 22:('tanitim',11,['varholKnight'],[],None), 23:('secim',11,[],[],'gargoyle'),
 24:('dusen',12,[],[(6,'varholKomutani','sampiyon'),(12,'iskar','kinli')],None),
 25:('tanitim',12,['ghost','necromancer'],[],None), 26:('tanitim',13,['runeGuard','iceTroll'],[],None), 27:('secim',13,[],[],'hayalet'),
 28:('dusen',14,[],[(7,'buzTroluReisi','sampiyon'),(14,'kemikKral','cekilir')],None),
 29:('tanitim',14,['ram'],[],None), 30:('tanitim',15,['boneGiant'],[],None), 31:('savunma',15,[],[],'akin'),
 32:('gerial',16,[],[(8,'kemikDevAta','sampiyon'),(16,'kemikKral','kinli')],None),
}
# düşman rolleri: her dalga bir "soru" sorar; doğru kule karşılığı olmadan geçilmez
ROL = {
 'suru':  ['goblin','wolf','skeleton','fireImp'],
 'zirh':  ['shieldBandit','armoredBandit','varholKnight','ram'],
 'direnc':['swampSlime','goblinShaman','necromancer','runeGuard'],
 'hava':  ['raven','gargoyle'],
 'destek':['goblinShaman','shieldBandit','necromancer','runeGuard'],
 'tank':  ['swampSlime','iceTroll','boneGiant','varholKnight'],
 'gecilmez':['ghost','ram'],
}
# dalga kalıpları: hangi rolleri, hangi sırayla (eskort: önde zırh, arkada destek)
KALIP = {
 'suru':['suru'], 'zirh':['zirh'], 'direnc':['direnc'], 'hava':['hava'],
 'karma':['suru','zirh'], 'eskort':['zirh','destek'], 'kanat':['hava','suru'],
 'kuşatma':['tank','suru'], 'karsit':['zirh','direnc'], 'ruh':['gecilmez','direnc'],
}
# bölüm türüne göre kalıp dizisi (dalga sayısına yayılır); duvar bölümleri her soruyu birden sorar
DIZI = {
 'tanitim':['yeni','yeni','tek','karma','yeni','karsit','eskort','karma','kanat','karsit'],
 'secim':  ['tek','karma','karsit','kanat','eskort','karma','karsit','kuşatma','eskort','ruh'],
 'dusen':  ['karma','karsit','eskort','kanat','kuşatma','karsit','eskort','ruh','karma','kanat'],
 'savunma':['karma','eskort','karsit','kanat','kuşatma','eskort','karsit','ruh','karma','kanat'],
 'gerial': ['karsit','karma','eskort','kanat','kuşatma','karsit','eskort','ruh','karma','kanat'],
}
try: KAL = {int(k):v for k,v in json.load(open(os.path.join(KOK,'araclar/denge_k.json'))).items()}
except Exception: KAL = {}
# destek birlikleri (çağıran/iyileştiren) kalabalık gelirse oyun kırılır: dalga başına tavan
TAVAN={'necromancer':5,'goblinShaman':8,'fireImp':45,'wolf':60}
TAVAN1={'necromancer':5,'goblinShaman':8}  # 1. çağda kurt sürüleri kalibre edildi, dokunma
ERA1=['goblin','wolf','shieldBandit','armoredBandit','raven','goblinShaman','swampSlime']
def havuz(s):
    p=[]
    for k in range(1 if s<=16 else 17, s+1):
        for e in S[k][2]:
            if e not in p: p.append(e)
    # 2. çağ: Varhol 1. çağın düşmanlarını ölü olarak diriltir; karşıt sorular için onlar da havuzda
    if s>16:
        for e in ERA1:
            if e not in p: p.append(e)
    return p
def q_of(s): return 1+(s-1)*7/15 if s<=16 else 9+(s-17)*7/15
def peak(s):
    q=q_of(s); W=S[s][1]
    return ip(PEAK,q)*math.sqrt(W/ip(WOLD,q))
def eff(e): h,a,*_=EN[e]; return h/(1-0.5*a)
def _uret(KAL=KAL):
    out={}
    for s in range(1,33):
        rnd=random.Random(s*7919)
        tur,W,yeni,boss,surp=S[s]; P=peak(s); KK=min(6.0,KAL.get(s,1.0)); pool=havuz(s)
        bossW={d:(ad,dr) for d,ad,dr in boss}
        waves=[]
        for w in range(1,W+1):
            f=(w-1)/max(1,W-1)
            # zorluk katsayısı dalga ilerledikçe devreye girer; ilk dalgalar küçük başlar (başlangıç altınıyla karşılanır)
            # 2. çağda tepe bütçe yüksek ama başlangıç altını sınırlı: ilk dalgalar daha yumuşak yükselir
            B=P*((0.22+0.78*f**1.35) if s<=16 else (0.14+0.86*f**1.2))*(1+(KK-1)*f**0.8)
            if s<=2: B=max(B,190)
            # boss dalgasından sonraki dalga nefes aldırır
            if (w-1) in bossW and w not in bossW: B*=0.7
            g=[]; uyari=None
            if w in bossW: B*=0.55
            # dalga içeriği: kalıp dizisinden bu dalganın sorusu
            dz=DIZI[tur]; kal=dz[(w-1)%len(dz)] if w<W else ('karma' if tur in('tanitim',) else 'eskort')
            tip=[]
            if kal=='yeni' and yeni:
                tip=[yeni[(w-1)%len(yeni)]]
            elif kal=='tek':
                tip=[rnd.choice([x for x in pool if x not in (TAVAN if s>16 else TAVAN1) and (s<=16 or x not in ERA1)])]
            else:
                if kal=='yeni': kal='karma'
                roller=KALIP.get(kal,['suru'])
                for r in roller:
                    aday=[x for x in ROL[r] if x in pool]
                    if not aday: aday=[x for x in pool]
                    # yeni düşmanı öne çıkar
                    ny=[x for x in aday if x in yeni]
                    a2=[x for x in aday if x not in ERA1]
                    c=ny[0] if ny and rnd.random()<0.6 else (rnd.choice(a2) if s>16 and a2 and rnd.random()<0.75 else rnd.choice(aday))
                    if c not in tip: tip.append(c)
                # duvar ve son dalgalar: bir soru daha
                if (tur in('dusen','gerial') or w==W) and f>0.5:
                    ek=[x for x in pool if x not in tip]
                    if ek: tip.append(rnd.choice(ek))
            # sürpriz dalgaları (bölümün 2/3'ünde)
            sw=max(2,round(W*0.66))
            if surp and w==sw:
                uyari=surp
                if surp=='zirhli': tip=['armoredBandit','shieldBandit']
                elif surp=='kuzgun': tip=['raven']
                elif surp=='gargoyle': tip=['gargoyle']
                elif surp=='hayalet': tip=['ghost']
            if surp=='akin' and f>=0.6: uyari=uyari or ('akin' if w==W else None)
            hpK=1+0.025*(w-1)+(0.08 if s>16 else 0.05)*f
            olu = surp=='olu' and w>=2
            if olu:
                tip=[rnd.choice(['goblin','wolf','shieldBandit','armoredBandit']) ,rnd.choice(pool)]
                if w==sw: uyari='olu'
            # 2. çağ: Varhol ölüleri diriltir; 1. çağ düşmanları az sayıda, ölü hâlde katılır
            oluEk = s>16 and not olu and w>1 and rnd.random()<0.45 and len(tip)<3
            if oluEk: tip.append(rnd.choice(['goblin','wolf','shieldBandit','armoredBandit']))
            tip=list(dict.fromkeys(tip))
            # bütçeyi türlere böl
            pay=[1.0]*len(tip)
            if len(tip)>1: pay=[0.55]+[0.45/(len(tip)-1)]*(len(tip)-1)
            delay=0
            # bütçe türlere bölünür; bir grup en çok 40 birim. Fazlası aynı türden ek gruplara gider (kayıp yok),
            # dalga başına ~120 birimi geçince can çarpanı (en çok 2.4) ve ağır birlik devreye girer
            birim=[(e, B*p/(eff(e)*hpK)) for e,p in zip(tip,pay)]
            # tavanlı türlerin fazlası önce ağır birliğe aktarılır, can çarpanı kalanlardan hesaplanır
            artan=0.0; b2=[]
            for e,u in birim:
                tv=(TAVAN if s>16 else TAVAN1).get(e)
                if tv and u>tv: artan+=(u-tv)*eff(e)*hpK; u=tv
                b2.append((e,u))
            birim=b2
            topU=sum(u for _,u in birim)
            hpm=1.0
            if topU>120: hpm=min(2.4, topU/120)
            for e,u in birim:
                u/=hpm
                ng=max(1,math.ceil(u/40))
                if ng>3: artan+=(u-120)*hpm*eff(e)*hpK; u=120; ng=3
                c_each=max(2,round(u/ng))
                for gi in range(ng):
                    grp={'enemy':e,'count':c_each,'interval':round(EN[e][4]*(0.85 if f>0.6 else 1),2),'delay':round(delay,1)}
                    if hpm>1.01: grp['hp']=round(hpm,2)
                    if olu or (oluEk and e==tip[-1] and e in ('goblin','wolf','shieldBandit','armoredBandit')) or (s>16 and e in ERA1): grp['olu']=1
                    if s>=4 and f>0.55 and not EN[e][2] and not (s>16 and e in ('fireImp','wolf')): grp['elite']=max(1,round(c_each*0.15))
                    g.append(grp)
                    delay+=c_each*EN[e][4]*0.55+2
            if artan>0:
                agir=sorted([x for x in pool if x not in tip], key=lambda x:-EN[x][0]) or sorted(tip,key=lambda x:-EN[x][0])
                e=agir[0]; c=max(2,round(artan/(eff(e)*hpK))); k=1
                if c>30: k=min(2.4,c/30); c=30
                grp={'enemy':e,'count':c,'interval':round(EN[e][4]*0.9,2),'delay':round(delay,1)}
                if k>1: grp['hp']=round(k,2)
                if s>16 and e in ERA1: grp['olu']=1
                if s>=4 and not EN[e][2]: grp['elite']=max(1,round(c*0.15))
                g.append(grp); delay+=c*EN[e][4]*0.55+2
            if w in bossW:
                ad,dr=bossW[w]
                bg={'enemy':ad,'count':1,'interval':1,'delay':round(delay+1,1),'boss':dr}
                g.append(bg); uyari=uyari or ('boss2' if dr in('kacar','cekilir') and len(bossW)>1 and w==W else None)
            # N171: kurt sürüsü (bir dalgada >=40 kurt) 7. bölümden itibaren önceden duyurulur; kurtlar hızlı olduğu için ilk karşılaşmada kaleyi
            # öğretilmeden vurmasın (orta oyuncu botu bölüm 8'de dalga 5'te kurt akınıyla düşüyordu); yalnız şerit metni, denge değişmez
            if s>=7 and s<=16 and not uyari and sum(x['count'] for x in g if x['enemy']=='wolf')>=40: uyari='kurt'
            wv={'groups':g,'hpK':round(hpK,3)}
            if uyari: wv['uyari']=uyari
            if surp=='kuzgun' or surp=='hayalet':
                if w==sw+1: wv['pusu']=1
            if surp=='akin' and f>=0.6: wv['akin']=1
            waves.append(wv)
        out[s]={'gold':round(ip(GOLD,q_of(s))/10)*10,'waves':waves}

    return out

GOLDK={'goblin':6,'wolf':5,'shieldBandit':12,'armoredBandit':16,'raven':7,'goblinShaman':14,'swampSlime':18,'skeleton':6,'fireImp':7,'gargoyle':13,'varholKnight':30,'ghost':9,'necromancer':16,'runeGuard':22,'iceTroll':30,'ram':40,'boneGiant':55}
def _altin(w): return sum(GOLDK.get(g['enemy'],0)*g['count'] for g in w['groups'] if not g.get('boss'))
def uret(KAL=KAL):
    # zorluk katsayısı düşmanı çoğaltır ama kazanılan altını çoğaltmaz: her dalga k=1'deki altını verir
    out=_uret(KAL); taban=_uret({})
    for s_ in out:
        # 6'nın üstündeki katsayı düşman sayısına değil, kıt altına dönüşür (düşman artışı orada doyuyor)
        kit=min(1.0,6.0/KAL.get(s_,1.0))
        # 6'nın üstü: düşman sayısı doyduğu için canları ve (biraz) altın kıtlığı artar
        if kit<1:
            out[s_]['gold']=round(out[s_]['gold']*kit**0.3/10)*10
            nW=len(out[s_]['waves'])
            for wi,wk in enumerate(out[s_]['waves']):
                f=wi/max(1,nW-1)
                wk['hpK']=round(wk['hpK']*(1+((1/kit)**0.85-1)*f**0.8),3)
        kit=kit**0.5
        for wk,wb in zip(out[s_]['waves'], taban[s_]['waves']):
            gk,gb=_altin(wk),_altin(wb)
            f=(gb/gk if gk>gb>0 else 1.0)*kit
            if f<0.999:
                for g in wk['groups']:
                    if not g.get('boss'): g['altin']=round(f,3)
            # telefon için: bir dalgada en çok 220 birim; fazlası daha az ama daha canlı birime dönüşür
            # (sayı azalınca altın da azalmasın diye altın çarpanı aynı oranda büyür)
            N=sum(g['count'] for g in wk['groups'] if not g.get('boss'))
            if N>220:
                r=220/N
                for g in wk['groups']:
                    if g.get('boss'): continue
                    c0=g['count']; c1=max(2,round(c0*r)); g['count']=c1
                    g['hp']=round(g.get('hp',1)*c0/c1,2)
                    g['altin']=round(g.get('altin',1)*c0/c1,3)
                    if g.get('elite'): g['elite']=max(1,round(g['elite']*r))
    return out
if __name__=='__main__':
    out=uret()
    js='// SEFER-DALGA-BAS (araclar/sefer_dalga.py üretir, elle düzenleme)\nvar SEFER_DALGA = '+json.dumps(out,separators=(',',':'))+';\n// SEFER-DALGA-SON'
    p=os.path.join(KOK,'kaynak/oyun.js'); src=open(p,encoding='utf-8').read()
    if '// SEFER-DALGA-BAS' in src: src=re.sub(r'// SEFER-DALGA-BAS.*?// SEFER-DALGA-SON',lambda m:js,src,flags=re.S)
    else: src=src.replace('var ce = [',js+'\nvar ce = [',1)
    open(p,'w',encoding='utf-8').write(src)
    GOLDK={'goblin':6,'wolf':5,'shieldBandit':12,'armoredBandit':16,'raven':7,'goblinShaman':14,'swampSlime':18,'skeleton':6,'fireImp':7,'gargoyle':13,'varholKnight':30,'ghost':9,'necromancer':16,'runeGuard':22,'iceTroll':30,'ram':40,'boneGiant':55}
    for s in range(1,33):
        w=out[s]['waves']; print(sum(GOLDK.get(g['enemy'],0)*g['count'] for x in w for g in x['groups']),s,S[s][0],out[s]['gold'],len(w),[sum(g['count'] for g in x['groups']) for x in w])
