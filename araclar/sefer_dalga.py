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
def havuz(s):
    p=[]
    for k in range(1 if s<=16 else 17, s+1):
        for e in S[k][2]:
            if e not in p: p.append(e)
    return p
def q_of(s): return 1+(s-1)*7/15 if s<=16 else 9+(s-17)*7/15
def peak(s):
    q=q_of(s); W=S[s][1]
    return ip(PEAK,q)*math.sqrt(W/ip(WOLD,q))
def eff(e): h,a,*_=EN[e]; return h/(1-0.5*a)
out={}
for s in range(1,33):
    rnd=random.Random(s*7919)
    tur,W,yeni,boss,surp=S[s]; P=peak(s); pool=havuz(s)
    bossW={d:(ad,dr) for d,ad,dr in boss}
    waves=[]
    for w in range(1,W+1):
        f=(w-1)/max(1,W-1)
        B=P*(0.32+0.68*f**1.35)
        if s<=2: B=max(B,190)
        # boss dalgasından sonraki dalga nefes aldırır
        if (w-1) in bossW and w not in bossW: B*=0.7
        g=[]; uyari=None
        if w in bossW: B*=0.55
        # dalga içeriği
        if tur=='tanitim' and yeni and w<=max(1,W//3):
            tip=[yeni[(w-1)%len(yeni)]]+([rnd.choice([x for x in pool if x not in yeni])] if w>1 and len(pool)>len(yeni) else [])
        else:
            n=1 if w==1 else (2 if f<0.5 else 3)
            agir=[x for x in pool if EN[x][3]]; hafif=[x for x in pool if not EN[x][3]]
            tip=[]
            for i in range(n):
                kaynak=agir if (f>0.4 and i==0 and agir) else (pool)
                c=rnd.choice(kaynak)
                if c not in tip: tip.append(c)
            if yeni and f>0.3 and rnd.random()<0.6 and yeni[-1] not in tip: tip.append(yeni[-1])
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
        for e,p in zip(tip,pay):
            ust=max(8,round(34/len(tip)))
            c=max(2,round(B*p/(eff(e)*hpK)))
            if c>ust:
                k=c/ust; c=ust
            else: k=1
            grp={'enemy':e,'count':c,'interval':round(EN[e][4]*(0.85 if f>0.6 else 1),2),'delay':round(delay,1)}
            if k>1: grp['hp']=round(k,2)
            if olu or (oluEk and e==tip[-1] and e in ('goblin','wolf','shieldBandit','armoredBandit')): grp['olu']=1
            if s>=4 and f>0.55 and not EN[e][2]: grp['elite']=max(1,round(c*0.15))
            g.append(grp)
            delay+=c*EN[e][4]*0.55+2
        if w in bossW:
            ad,dr=bossW[w]
            bg={'enemy':ad,'count':1,'interval':1,'delay':round(delay+1,1),'boss':dr}
            g.append(bg); uyari=uyari or ('boss2' if dr in('kacar','cekilir') and len(bossW)>1 and w==W else None)
        wv={'groups':g,'hpK':round(hpK,3)}
        if uyari: wv['uyari']=uyari
        if surp=='kuzgun' or surp=='hayalet':
            if w==sw+1: wv['pusu']=1
        if surp=='akin' and f>=0.6: wv['akin']=1
        waves.append(wv)
    out[s]={'gold':round(ip(GOLD,q_of(s))/10)*10,'waves':waves}
js='// SEFER-DALGA-BAS (araclar/sefer_dalga.py üretir, elle düzenleme)\nvar SEFER_DALGA = '+json.dumps(out,separators=(',',':'))+';\n// SEFER-DALGA-SON'
p=os.path.join(KOK,'kaynak/oyun.js'); src=open(p,encoding='utf-8').read()
if '// SEFER-DALGA-BAS' in src: src=re.sub(r'// SEFER-DALGA-BAS.*?// SEFER-DALGA-SON',lambda m:js,src,flags=re.S)
else: src=src.replace('var ce = [',js+'\nvar ce = [',1)
open(p,'w',encoding='utf-8').write(src)
GOLDK={'goblin':6,'wolf':5,'shieldBandit':12,'armoredBandit':16,'raven':7,'goblinShaman':14,'swampSlime':18,'skeleton':6,'fireImp':7,'gargoyle':13,'varholKnight':30,'ghost':9,'necromancer':16,'runeGuard':22,'iceTroll':30,'ram':40,'boneGiant':55}
for s in range(1,33):
    w=out[s]['waves']; print(sum(GOLDK.get(g['enemy'],0)*g['count'] for x in w for g in x['groups']),s,S[s][0],out[s]['gold'],len(w),[sum(g['count'] for g in x['groups']) for x in w])
