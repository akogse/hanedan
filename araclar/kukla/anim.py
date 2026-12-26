import sys; sys.path.insert(0,'/tmp/h/kukla')
from k import *
S=math.sin; C=math.cos; pi=math.pi
def yuru(t):
    f=2*pi*t; d=np.array((.87,.42)); A=100
    def ayak(p,b):
        p%=1
        if p<.5: k=1-4*p; return np.array(b)+d*A*k,.01,0
        q=(p-.5)*2; k=-C(pi*q); h=S(pi*q); return np.array(b)+d*A*k-np.array((0,70*h)),.01+.10*h,14*S(2*pi*q)*(q<.5)
    aL,bL,tL=ayak(t,(690,1412)); aR,bR,tR=ayak(t+.5,(452,1290)); bob=-16*abs(S(f+.4))
    return dict(y=bob+8,x=0,govde=3+1.6*S(f),kalca=1.8*S(f),ayakL=aL,ayakR=aR,bukL=bL,bukR=bR,bilekL=tL,bilekR=tR,sagkol=4+13*S(f),sagon=-6+16*S(f-.3),kilic=20+9*S(f-.5),solkol=-6-7*S(f),solon=-60-6*S(f-.2),kalkan=2*S(f),pf=f*1+0,pa=17,pi=-34,pel=2,tf=2*f,ta=11,bas=-1.5+1.2*S(2*f),kumas=5*S(f-.6),etek=1.2*S(f))
def bekle(t):
    f=2*pi*t; return dict(y=5*S(f),ayakL=(772,1478),ayakR=(425,1205),govde=.7*S(f),sagkol=4+1.6*S(f-.5),sagon=2+2*S(f-.8),kilic=27+1.5*S(f-1),solkol=-6+1.2*S(f-.6),pf=f,pa=11,tf=f,ta=9,bas=.8*S(f-.4),kumas=1.5*S(f-1),kalkanxy=(-70,-20+3*S(f-.5)))
KEY=[(0,dict(sagkol=4,sagon=2,kilic=27,govde=0,x=0,y=0,adim=0,pi=0,bas=0,kalkan=0,kol=0)),
 (.16,dict(sagkol=30,sagon=108,kilic=112,govde=-5,x=-22,y=4,adim=0,pi=14,bas=3,kalkan=-3,kol=0)),
 (.36,dict(sagkol=98,sagon=172,kilic=168,govde=-10,x=-36,y=-4,adim=.25,pi=26,bas=6,kalkan=-6,kol=0)),
 (.45,dict(sagkol=170,sagon=212,kilic=232,govde=2,x=20,y=0,adim=.8,pi=0,bas=0,kalkan=-2,kol=1)),
 (.54,dict(sagkol=236,sagon=262,kilic=312,govde=13,x=64,y=22,adim=1,pi=-44,bas=-7,kalkan=8,kol=2)),
 (.68,dict(sagkol=248,sagon=280,kilic=338,govde=14,x=66,y=28,adim=1,pi=-54,bas=-8,kalkan=9,kol=2)),
 (.86,dict(sagkol=322,sagon=338,kilic=378,govde=5,x=26,y=8,adim=.5,pi=-18,bas=-3,kalkan=3,kol=2)),
 (1,dict(sagkol=364,sagon=362,kilic=387,govde=0,x=0,y=0,adim=0,pi=0,bas=0,kalkan=0,kol=1))]
def saldir(t):
    for (a,p),(b,q) in zip(KEY,KEY[1:]):
        if a<=t<=b: break
    u=(t-a)/(b-a); u=u*u*(3-2*u) if b<=.36 or a>=.68 else u; v={k:p[k]+(q[k]-p[k])*u for k in p}; ad=v.pop('adim'); v['kolust']=q['kol']
    v.update(ayakL=(772+58*ad,1478+18*ad-(40*S(pi*ad) if a<.5 else 0)),ayakR=(425,1205),pf=2*pi*t,pa=14,tf=2*pi*t,ta=12,kumas=-v['govde']*.6); return v
AD=dict(yuru=(yuru,20,1),bekle=(bekle,24,1),saldiri=(saldir,16,0))
if __name__=='__main__':
    for ad in sys.argv[1:]:
        fn,n,dongu=AD[ad]; sut=5 if n<=10 else n//4 if n%4==0 else 5; K=[on(ekran(kare(fn(i/(n if dongu else n-1))),.2)) for i in range(n)]
        sut=8 if n>16 else 8; K=K+[K[0]*0+90]*(-n%sut); cv2.imwrite(f'{D}k_{ad}.jpg',np.vstack([np.hstack(K[r:r+sut]) for r in range(0,len(K),sut)]))
