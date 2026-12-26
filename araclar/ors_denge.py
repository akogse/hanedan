"""Reklam x odeme dengesi. Beklenen degerle gunluk benzetim; oyuncu her gun kaynagini EN VERIMLI yere harcar (politika ailesi denenir, en iyisi alinir).
Formuller ors_ekonomi.py ile ayni. Davranis varsayimlari: OYUNCU (gunluk zafer), REK (gunluk reklam)."""
import itertools,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ors_ekonomi import bek,taban,bant,buy,zafer,egri,HZ,kat
from functools import lru_cache
B=lru_cache(None)(bek)
def bedel(lv,q): return 80*HZ*(q+1)*egri(lv-1)/B(taban(lv),0)
TAS=((0,0),(10,25),(20,45),(30,60))
def gunler(D,W=8,h1=1.2,h2=.4,et=.9,rek=0,elmas=0,sinirsiz=False,hedef=(20,30,35),gun=2500,pol=(1.,1)):
    """D: n (bant basina tas), sandik (zafer), skat (sandik tavan katla buyusun mu), gunluk (sandik/gun). pol: (tas esigi, sandik al)"""
    n,sandik,skat,gl=D[:4]; art=D[4] if len(D)>4 else 0; b=1.;hz=0.;el=0.;it=[1,1,1];q=0;son={};izle=0;esik,al=pol
    for d in range(1,gun+1):
        b=min(32,b+(h1 if b<16 else h2)); ib=int(b); z=zafer(ib); K=kat(ib)
        el+=et*160*.5+elmas/30; R=1e9 if sinirsiz else rek
        hz+=.4*(W*z+et*164*HZ*buy(ib))
        # reklam once orse (varsa bugun yapilabilecek yukseltme), kalani savas sonu katina
        if q==0 and b>=8: q=1; it=[max(1,x-4) for x in it]
        if q==1 and b>=20: q=2; it=[max(1,x-6) for x in it]
        if al and sandik:
            sz=sandik*(K if skat else 1); s=0
            while s<gl and elmas and el>=100+art*s: el-=100+art*s; hz+=sz*z; s+=1   # parasiz oyuncu elmasini yildiza ve tasa ayirir
        while 1:
            i=min(range(3),key=lambda i:it[i]); lv=it[i]
            if lv>=50: break
            c=bedel(lv,q); t=taban(lv); eniyi=None
            for p,e in TAS:
                e*=n[bant(lv)]
                if e>el or (t==100 and p): continue
                E0=B(t,p); r=3 if R>=3*B(t,min(100-t,p+30)) and t+p<100 else 0
                E=B(t,p+10*r) if r else E0
                kaz=(B(t,10*r)-E)*c/z   # tasin kurtardigi zafer
                sr=sandik*(K if skat else 1)/100 if sandik else .03
                if p and kaz<esik*sr*e: continue
                if c*E<=hz and (eniyi is None or c*E+0*e<eniyi[0]): eniyi=(c*E,e,r*E)
            if not eniyi: break
            hz-=eniyi[0]; el-=eniyi[1]; R-=eniyi[2]; izle+=eniyi[2]; it[i]+=1; m=min(it); son.setdefault(m,d)
        ek=min(R,min(W,D[5] if len(D)>5 else 99)*(K-1)); hz+=.4*ek*z; izle+=0 if sinirsiz else ek
        if min(it)>=max(hedef): break
    return tuple(son.get(h,gun) for h in hedef),izle/d
def eniyi(D,**k): return min((gunler(D,pol=p,**k)[0] for p in ((0,1),(.5,1),(1,1),(3,1),(1,0),(1e9,1))),key=lambda s:s[1])
S=[('reklamsiz, parasiz',{}),('6 reklam/gun',dict(rek=6)),('20 reklam/gun',dict(rek=20)),('600 elmas/ay (150 TL)',dict(elmas=600)),('3200/ay (600 TL)',dict(elmas=3200)),('14000/ay (2400 TL)',dict(elmas=14000)),
   ('Habercisiz (200 TL bir kez)',dict(sinirsiz=True)),('600/ay + 6 reklam',dict(elmas=600,rek=6)),('3200/ay + 20 reklam',dict(elmas=3200,rek=20)),('Habercisiz + 14000/ay',dict(elmas=14000,sinirsiz=True))]
def yaz(ad,D):
    r=[eniyi(D,**k) for _,k in S]; f=r[0]; print('==',ad,D)
    for (a,_),x in zip(S,r): print('  %-28s gun %4d %4d %4d  hiz x%.2f x%.2f x%.2f'%((a,)+x+tuple(f[i]/x[i] for i in range(3))))
if __name__=='__main__':
    yaz('ilk',((1,1,1,1,1),3,False,2)); yaz('son oneri',((1,2,4,7,10),3,False,2)); yaz('sandik tavan katli',((1,2,4,7,10),3,True,2))
