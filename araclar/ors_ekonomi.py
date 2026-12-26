"""Örs taşı ekonomisi: Monte Carlo oyuncu yolculuğu. Formüller kaynak/oyun.js ile aynı (seviyeEgrisi, orsBeklenen, buyume, hzOdul).
Oyuncu davranışı (günde kaç zafer, bölüm hızı, eşyaya ayrılan pay) VARSAYIMDIR: PROFIL."""
import random, sys
HZ=100; SANS=[(5,100),(10,85),(20,70),(30,60),(40,50),(50,40)]; BANT=[10,20,30,40,50]
taban=lambda lv:next(p for b,p in SANS if lv+1<=b)
bant=lambda lv:next(i for i,b in enumerate(BANT) if lv+1<=b)
buy=lambda b:1.15**(min(32,max(1,b))-1); zafer=lambda b:24*HZ*buy(b)
egri=lambda a:1.35**min(a,19)*1.12**max(0,a-19)
def bek(p,ek=0,adim=10):
    k=1;E=0;f=0
    while k>1e-12: E+=k;k*=1-min(100,p+ek+adim*f)/100;f+=1
    return E
def bedel(lv,q): return 80*HZ*(q+1)*egri(lv-1)/bek(taban(lv))
# gunluk zafer, bolum/gun (ilk 16, sonra), savas sonu ortalama kat, ors reklami/deneme, gunluk etkinlik katilimi
PROFIL={'az':(4,.7,.25,1.0,0,.6),'orta':(8,1.2,.4,1.0,0,.9),'orta+reklam':(8,1.2,.4,None,3,.9),'cok':(18,2.2,.7,1.0,0,1.0)}
kat=lambda b:5 if b>=25 else 4 if b>=17 else 3 if b>=9 else 2
def yolculuk(prof,tas,ek_elmas=0,gun=365,tas_pay=.5,rng=None,pay=.4,sandik=0,ayir=0,gunluk=99):
    """tas(lv,q)->[(puan,elmas)] secenekleri; oyuncu eksigi dolduran en ucuz etkili tasi elmasi yettikce takar. doner: seviye->gun, tas harcamasi"""
    W,h1,h2,km,rk,et=PROFIL[prof]; b=1.; hz=0.; el=0.; it=[1,1,1]; f=[0,0,0]; tk=[0,0,0]; q=0; son={}; harc=0; den=0; tasli=0; gec=0; kayit=[]; top_s=0
    for d in range(gun):
        b=min(32,b+(h1 if b<16 else h2)); k=km or (1+(kat(int(b))-1)*.5)   # reklamci savaslarin yarisinda tavana kadar izler
        hz+=pay*(W*zafer(int(b))*k+et*(40+60+43+21)*HZ*buy(int(b)))
        el+=et*(50+40+21+49)*tas_pay+ek_elmas/30
        # tas icin 'ayir' elmas kenarda kalir, ustu Hazine Sandigina gider (100 elmas = sandik kadar zafer)
        if sandik and ek_elmas and el>ayir+100:
            n=min(gunluk,int((el-ayir)//100)); el-=n*100; hz+=n*sandik*zafer(int(b)); top_s+=n
        if q==0 and b>=8: q=1; it=[max(1,x-4) for x in it]
        if q==1 and b>=20: q=2; it=[max(1,x-6) for x in it]
        while 1:
            i=min(range(3),key=lambda i:it[i]); lv=it[i]
            if lv>=50: break
            c=bedel(lv,q)
            if hz<c: break
            if not tk[i] and tas and taban(lv)<100:
                sec=[(p,e) for p,e in tas(lv,q) if e<=el]
                eksik=100-taban(lv)-10*rk
                if sec and eksik>0:
                    p,e=min(sec,key=lambda s:(abs(min(s[0],eksik)-min(30,eksik)),s[1])); el-=e; harc+=e; tk[i]=p; tasli+=1
            hz-=c; den+=1
            if rng.random()*100<min(100,taban(lv)+10*f[i]+tk[i]+10*rk):
                it[i]+=1; f[i]=0; tk[i]=0; gec+=1; m=min(it); son.setdefault(m,(d+1,int(b),q))
            else: f[i]+=1
        kayit.append((min(it),el))
    return son,harc,den,tasli,gec,kayit
def ozet(prof,tas,ek=0,n=60,gun=365,**k):
    R=[yolculuk(prof,tas,ek,gun,rng=random.Random(s),**k) for s in range(n)]
    ort=lambda x:sum(x)/len(x)
    sv=[ort([r[5][g-1][0] for r in R]) for g in (30,60,120,240,365)]
    return sv,ort([r[1] for r in R]),ort([r[3]/max(1,r[4]) for r in R]),ort([r[5][-1][1] for r in R]),R
if __name__=='__main__':
    duz=lambda lv,q:[(10,25),(20,45),(30,60)]
    print('BIR SEVIYE ICIN: o seviyeye gelindigi bolumde tasin kurtardigi zafer / 100 elmas (Hazine Sandigi = 3)')
    s=yolculuk('orta',None,rng=random.Random(1),gun=1500)[0]
    for lv in (7,9,12,16,19,22,26,29,33,37,40):
        if lv in s:
            d,b,q=s[lv]; c=bedel(lv,q)/zafer(b); t=taban(lv); print('sv',lv+1,'gun',d,'bolum',b,'q',q,'deneme=%.1f zafer'%c,'| zafer/100el: '+' '.join('%d:%.1f'%(p,(bek(t)-bek(t,p))*c/e*100) for p,e in duz(lv,q)))
    for prof in PROFIL:
        for ad,t,ek in (('tassiz',None,0),('tas, parasiz',duz,0),('tas +600/ay',duz,600),('tas +3200/ay',duz,3200)):
            sv,h,o,art,_=ozet(prof,t,ek); print('%-12s %-13s sv 30/60/120/240/365g: %s | tas elmasi/yil %d, tasli yukseltme %%%d, artan %d'%(prof,ad,' '.join('%.1f'%x for x in sv),h,o*100,art))
