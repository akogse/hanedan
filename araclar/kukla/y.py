# yandan ve arkadan kukla (parca sayfalari: aldric_naip_yan_parcalar / arka_parcalar)
import cv2,numpy as np,math,sys
S=math.sin; C=math.cos; pi=math.pi; D='/tmp/h/kukla/'
W,H,OX,OY=2700,2250,560,620
def R(a): c,s=C(math.radians(a)),S(math.radians(a)); return np.array([[c,-s],[s,c]])
def yukle(ad):
    i=cv2.imread(f'/tmp/h/nd2/aldric_naip_{ad}_parcalar.png',-1); al=i[...,3]; n,l,st,_=cv2.connectedComponentsWithStats((al>20).astype(np.uint8)); P={};O={};k=0
    for j in sorted(range(1,n),key=lambda j:-st[j,4]):
        x,y,w,h,A=st[j]
        if A<1200: continue
        p=i[y:y+h,x:x+w].astype(np.float32)/255; p[...,3]*=(l[y:y+h,x:x+w]==j); p[...,:3]*=p[...,3:]; P[k]=p; O[k]=(x,y); k+=1
    # ayni boylu ciftler siralama ile karismasin: konuma gore ad
    ad_={}
    for k,(x,y) in O.items():
        if y>700 and x<1200: ad_[('uk' if P[k].shape[0]<200 else {150:'ok',281:'bu',429:'bs',24:'uk'}.get(x if x<500 else x-535,'?'),'R' if x<540 else 'L')]=k
    return P,O,ad_
class Kukla:
    def __init__(s,ad): s.P,s.O,s.a=yukle(ad)
    def koy(s,cv,k,piv,pos,a,ol,img=None,sx=1.,pad=(0,0),ton=1.):
        p=s.P[k] if img is None else img; ox,oy=s.O[k]; ox-=pad[0]; oy-=pad[1]; M=R(a)@np.diag([ol*sx,ol]); q=np.array(piv,float)-(ox,oy); t=np.array(pos,float)+(OX,OY)-M@q
        c=[M@np.array(z,float)+t for z in ((0,0),(p.shape[1],0),(0,p.shape[0]),(p.shape[1],p.shape[0]))]; x0=max(0,int(min(z[0] for z in c))-2); y0=max(0,int(min(z[1] for z in c))-2); x1=min(W,int(max(z[0] for z in c))+3); y1=min(H,int(max(z[1] for z in c))+3)
        if x1<=x0 or y1<=y0: return
        A=np.hstack([M,(t-(x0,y0))[:,None]]); w=cv2.warpAffine(p,A,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
        if ton!=1: w[...,:3]*=ton
        r=cv[y0:y1,x0:x1]; r[:]=w+r*(1-w[...,3:])
    def dalga(s,k,faz,amp,ust,sol):
        """kumas: baglandigi yerden (ust) uzaklastikca dalgalanir"""
        p=s.P[k]; pad=70; q=cv2.copyMakeBorder(p,pad,pad,pad,pad,cv2.BORDER_CONSTANT); h,w=p.shape[:2]; Y,X=np.mgrid[0:q.shape[0],0:q.shape[1]].astype(np.float32); X-=pad; Y-=pad
        r=np.clip(np.hypot(X-ust[0],Y-ust[1])/np.hypot(w,h),0,1); g=r**1.4; dy=g*amp*np.sin(faz-5.5*r); dx=g*amp*.55*np.cos(faz-5.5*r+.6)+sol*r*r
        return cv2.remap(q,(X+pad-dx).astype(np.float32),(Y+pad-dy).astype(np.float32),cv2.INTER_LINEAR),(pad,pad)
    def tuy(s,k,faz,amp,x0):
        p=s.P[k]; Y,X=np.mgrid[0:p.shape[0],0:p.shape[1]].astype(np.float32); v=np.clip((x0-X)/x0,0,1)**1.4; pad=20; q=cv2.copyMakeBorder(p,pad,pad,pad,pad,cv2.BORDER_CONSTANT); Y,X=np.mgrid[-pad:p.shape[0]+pad,-pad:p.shape[1]+pad].astype(np.float32); v=np.clip((x0-X)/x0,0,1)**1.4
        return cv2.remap(q,(X+pad-v*amp*.6*np.cos(faz)).astype(np.float32),(Y+pad-v*amp*np.sin(faz+.012*Y)).astype(np.float32),cv2.INTER_LINEAR),(pad,pad)
def nk(piv,pos,a,s,p): return np.array(pos,float)+R(a)@(np.array(p,float)-piv)*s
def ik(hip,ank,l1,l2,yon=-1):
    d=np.array(ank,float)-hip; L=min(np.hypot(*d),(l1+l2)*.9995); t=math.atan2(d[1],d[0]); a=math.acos(max(-1,min(1,(l1*l1+L*L-l2*l2)/(2*l1*L))))*yon
    kz=hip+l1*np.array([C(t+a),S(t+a)]); e=np.array(ank,float)-kz; return kz,math.degrees(t+a)-90,math.degrees(math.atan2(e[1],e[0]))-90
YAN=Kukla('yan'); ZEM=1480
AY=(1356,572); BUR=(1445,641); TOP=(1330,641); FS=1.42
def ayakpoz(tx,aci,kalk=0,uc='bur'):
    """zemine degen noktaya gore bilek: tx bilegin duz basmadaki x'i"""
    p=BUR if uc=='bur' else TOP; yer=np.array((tx+(p[0]-AY[0])*FS,ZEM-kalk)); return yer+R(aci)@(np.array(AY,float)-p)*FS
def yan(v):
    g=lambda k,d=0.: v.get(k,d); Z=YAN; cv=np.zeros((H,W,4),np.float32); kal=np.array((905+g('x'),832+g('y'))); ga=g('govde',4); bel=kal+R(g('kalca'))@np.array((4,-118.))
    T=lambda p:nk((1058,272),bel,ga,1.42,p)
    def bacak(yan_,ton):
        h=kal+np.array((14,0) if yan_=='L' else (-8,8)); ank,fa=v['ayak'+yan_]; l1,l2=200*1.42,188*1.42; kz,a1,a2=ik(h,ank,l1,l2)
        k1,k2,kf=Z.a[('bu',yan_)],Z.a[('bs',yan_)],15 if yan_=='R' else 16; dx=0 if yan_=='R' else 535
        Z.koy(cv,kf,(AY[0],AY[1]+(231 if kf==15 else 0)),ank,fa,FS,ton=ton); Z.koy(cv,k2,(484+dx,780),kz,a2+2.4,1.42,ton=ton); Z.koy(cv,k1,(344+dx,768),h,a1,1.42,ton=ton)
    # uzak kol + kalkan
    so=T((1062,165)); a=g('solkol',-14); el=nk((610,790),so,a,1.38,(605,938)); fa=g('solon',-62); f2=nk((735,775),el,fa,1.38,(752,950))
    Z.koy(cv,Z.a[('uk','L')],(610,790),so,a,1.38,ton=.8); Z.koy(cv,3,(1425,215),f2,g('kalkan',2),1.28); Z.koy(cv,Z.a[('ok','L')],(735,775),el,fa,1.38,ton=.86)
    bacak('L',.8)
    img,pad=Z.dalga(0,g('pf'),g('pa',16),(468,28),g('pi')); Z.koy(cv,0,(487,45),T((1000,52)),g('pel')+ga*.4,1.44,img,pad=pad)
    bacak('R',1.)
    kb=kal+R(g('kalca'))@np.array((8,-125.)); Z.koy(cv,5,(977,328),kb+(34,62),g('kumas',4),1.18); Z.koy(cv,2,(735,378),kb,g('kalca')+g('etek'),1.36)
    Z.koy(cv,4,(1058,272),bel,ga,1.42)
    img,pad=Z.tuy(1,g('tf'),g('ta',9),250); Z.koy(cv,1,(800,268),T((1052,48)),ga*.5+g('bas'),1.33,img,pad=pad)
    ro=T((1030,158)); ra=g('sagkol',6); re=nk((75,790),ro,ra,1.4,(72,938)); rf=g('sagon',-14); rh=nk((200,775),re,rf,1.4,(219,950))
    Z.koy(cv,8,(1157,400),rh,g('kilic',-52),1.34); Z.koy(cv,Z.a[('uk','R')],(75,790),ro,ra,1.4); Z.koy(cv,Z.a[('ok','R')],(200,775),re,rf,1.4)
    # kolluk omzun altinda kalsin: govdenin omuz parcasi yeniden
    if g('omuz',1) and not 88<ra%360<285:
        m=np.zeros(Z.P[4].shape[:2],np.float32); pts=np.array([(925,30),(1145,30),(1145,125),(1100,165),(1085,178),(975,178),(925,130)],np.int32)-Z.O[4]; cv2.fillPoly(m,[pts],1.); m[:28]=0; m=cv2.GaussianBlur(m,(0,0),2); Z.koy(cv,4,(1058,272),bel,ga,1.42,Z.P[4]*m[...,None])
        Z.koy(cv,1,(800,268),T((1052,48)),ga*.5+g('bas'),1.33,img,pad=pad)
    return cv
def adim(p,A=265,lift=84):
    """tek ayagin dongusu: topukla basar, duz durur, parmak ucundan iter, havada one gelir"""
    p%=1; x=lambda q:903+A-2*A*q/.6
    if p<.1: u=p/.1; return ayakpoz(x(p),-16*(1-u),uc='top'),-16*(1-u)
    if p<.38: return ayakpoz(x(p),0),0
    if p<.6: u=(p-.38)/.22; a=42*u*u*(3-2*u)*1.; return ayakpoz(x(p),a),a
    u=(p-.6)/.4; e=u*u*(3-2*u); a=42*(1-u)**1.5-16*u**2; b0=ayakpoz(x(.6),42); b1=ayakpoz(x(0),-16,uc='top'); q=b0+(b1-b0)*e; q[1]-=lift*S(pi*u)**1.2*(1-.35*u); return q,a
def yan_yuru(t):
    f=2*pi*t; return dict(ayakR=adim(t),ayakL=adim(t+.5),y=22+18*C(2*f),x=0,govde=6+1.2*S(2*f),kalca=1.5*S(f),sagkol=6-20*C(f+.35),sagon=-20-12*C(f-.1),kilic=-54-7*C(f-.3),solkol=-14+8*C(f+.3),solon=-66+5*C(f),kalkan=2+2*C(f),pf=2*f,pa=17,pi=-14,tf=2*f,ta=10,bas=-3-1*S(2*f),kumas=6+7*S(2*f-.6),etek=1.3*S(2*f))
DUR=dict(ayakR=(790,1366.),ayakL=(1035,1366.))
def durus(v):
    v.setdefault('ayakR',(ayakpoz(805,0),0)); v.setdefault('ayakL',(ayakpoz(1055,0),0)); return v
def yan_bekle(t):
    f=2*pi*t; return durus(dict(y=26+4*S(f),x=0,govde=3+.8*S(f),sagkol=2+1.6*S(f-.5),sagon=-16+2*S(f-.8),kilic=-50+1.5*S(f-1),solkol=-14+S(f-.6),solon=-66+1.5*S(f-.6),pf=f,pa=12,pi=26,pel=-7,tf=f,ta=8,bas=-2+.8*S(f-.4),kumas=1.5*S(f-1)))
KEY=[(0,dict(sagkol=2,sagon=-16,kilic=-50,govde=3,x=0,y=26,ad=0,pi=26,pel=-7,bas=-2,solkol=-14,solon=-66)),
 (.18,dict(sagkol=62,sagon=70,kilic=60,govde=-4,x=-26,y=34,ad=0,pi=30,pel=-9,bas=2,solkol=-26,solon=-74)),
 (.36,dict(sagkol=128,sagon=196,kilic=168,govde=-11,x=-44,y=24,ad=.3,pi=34,pel=-10,bas=7,solkol=-34,solon=-84)),
 (.45,dict(sagkol=196,sagon=226,kilic=214,govde=4,x=16,y=30,ad=.85,pi=0,pel=-2,bas=0,solkol=-10,solon=-60)),
 (.54,dict(sagkol=262,sagon=272,kilic=286,govde=17,x=74,y=52,ad=1,pi=-44,pel=6,bas=-9,solkol=16,solon=-40)),
 (.68,dict(sagkol=296,sagon=292,kilic=308,govde=19,x=80,y=58,ad=1,pi=-52,pel=8,bas=-10,solkol=20,solon=-38)),
 (.86,dict(sagkol=336,sagon=324,kilic=312,govde=9,x=34,y=38,ad=.5,pi=-8,pel=-2,bas=-5,solkol=0,solon=-54)),
 (1,dict(sagkol=362,sagon=344,kilic=310,govde=3,x=0,y=26,ad=0,pi=26,pel=-7,bas=-2,solkol=-14,solon=-66))]
def ara(KEY,t):
    for (a,p),(b,q) in zip(KEY,KEY[1:]):
        if a<=t<=b: break
    u=(t-a)/(b-a); u=u*u*(3-2*u) if b<=.36 or a>=.68 else u; return {k:p[k]+(q[k]-p[k])*u for k in p}
def yan_saldir(t):
    v=ara(KEY,t); ad=v.pop('ad'); q=ayakpoz(1055+92*ad,-14*S(pi*ad),46*S(pi*ad),'top') ; v['ayakL']=(q,-14*S(pi*ad)); h=26*ad; v['ayakR']=(ayakpoz(805,h),h); v.update(pf=2*pi*t,pa=16,tf=2*pi*t,ta=12,kumas=-v['govde']*.5); return durus(v)
def on(c,z=90): return ((c[...,:3]+z/255*(1-c[...,3:])).clip(0,1)*255).astype(np.uint8)
KY=[(0,KEY[0][1]),(.2,dict(sagkol=60,sagon=90,kilic=95,govde=-3,x=-10,y=34,ad=0,pi=30,pel=-9,bas=4,solkol=-30,solon=-78)),
 (.42,dict(sagkol=176,sagon=178,kilic=182,govde=-7,x=-8,y=6,ad=0,pi=-20,pel=4,bas=-10,solkol=-52,solon=-70)),
 (.68,dict(sagkol=180,sagon=180,kilic=181,govde=-8,x=-8,y=2,ad=0,pi=-62,pel=12,bas=-12,solkol=-58,solon=-66)),
 (.8,dict(sagkol=268,sagon=300,kilic=330,govde=15,x=50,y=62,ad=.8,pi=-30,pel=2,bas=-6,solkol=10,solon=-44)),
 (.9,dict(sagkol=300,sagon=312,kilic=338,govde=13,x=50,y=62,ad=.8,pi=-10,pel=0,bas=-6,solkol=6,solon=-48)),(1,KEY[-1][1])]
def yan_yetenek(t):
    v=ara(KY,t); ad=v.pop('ad'); v['ayakL']=(ayakpoz(1055+92*ad,-14*S(pi*ad),46*S(pi*ad),'top'),-14*S(pi*ad)); h=26*ad; v['ayakR']=(ayakpoz(805,h),h); v.update(pf=4*pi*t,pa=22,tf=4*pi*t,ta=14,kumas=-v['govde']*.5); return durus(v)
ARKA=Kukla('arka')
def arka(v):
    g=lambda k,d=0.: v.get(k,d); Z=ARKA; cv=np.zeros((H,W,4),np.float32); kal=np.array((862+g('x'),700+g('y'))); ga=g('govde'); T=lambda p:nk((1080,270),kal,ga,1.38,p)
    def bacak(q):
        h=kal+np.array((-66,120.) if q=='L' else (78,115.)); ank,bk=v['ayak'+q]; dx=0 if q=='R' else 535; l1,l2=200*1.36,190*1.36; f=max(.6,min(1.15,np.hypot(*(np.array(ank)-h))/((l1+l2)*(1-bk)))); l1*=f;l2*=f
        kz,a1,a2=ik(h,ank,l1,l2,1); Z.koy(cv,15 if q=='R' else 16,(1352,566+(0 if q=='R' else 231)),ank,g('ta'+q),1.36); Z.koy(cv,Z.a[('bs',q)],(486+dx,775),kz,a2,1.36*f,sx=1/f); Z.koy(cv,Z.a[('bu',q)],(344+dx,765),h,a1,1.36*f,sx=1/f)
    for q in sorted('RL',key=lambda q:v['ayak'+q][0][1]): bacak(q)
    so=T((965,120)); a=g('solkol',14); el=nk((610,790),so,a,1.32,(602,938)); fa=g('solon',8); fi=nk((738,770),el,fa,1.32,(725,950))
    Z.koy(cv,4,(1378,215),fi+(-6,-40),g('kalkan',6),1.28); Z.koy(cv,Z.a[('uk','L')],(610,790),so,a,1.32); Z.koy(cv,Z.a[('ok','L')],(738,770),el,fa,1.32)
    ro=T((1198,120)); ra=g('sagkol',-10); re=nk((75,790),ro,ra,1.32,(82,938)); rf=g('sagon',-16); rh=nk((203,770),re,rf,1.32,(213,950))
    Z.koy(cv,2,(725,375),kal+(0,-6),g('kalca')+g('etek'),1.28)
    Z.koy(cv,8,(1157,400),rh,g('kilic',-32),1.28); Z.koy(cv,Z.a[('uk','R')],(75,790),ro,ra,1.32); Z.koy(cv,Z.a[('ok','R')],(203,770),re,rf,1.32)
    Z.koy(cv,3,(1080,270),kal,ga,1.38)
    img,pad=Z.dalga(0,g('pf'),g('pa',16),(400,30),g('pi')); Z.koy(cv,0,(420,48),T((1080,66)),g('pel',-3)+ga*.4,1.34,img,pad=pad)
    img,pad=Z.tuy(1,g('tf'),g('ta',9),240); Z.koy(cv,1,(792,262),T((1080,44)),ga*.5+g('bas'),1.3,img,pad=pad); return cv
def arka_yuru(t):
    f=2*pi*t; d=np.array((.42,-1.))
    def ay(p,b):
        p%=1; A=70
        if p<.55: k=1-2*p/.55; return (np.array(b)+d*A*k,.004)
        u=(p-.55)/.45; k=-C(pi*u); return (np.array(b)+d*A*k-(0,58*S(pi*u)),.004+.05*S(pi*u))
    return dict(ayakR=ay(t,(930,1332)),ayakL=ay(t+.5,(775,1332)),y=9*C(2*f),govde=2+1.4*S(f),kalca=1.6*S(f),sagkol=-12+7*S(f),sagon=-20+6*S(f-.3),kilic=-34+5*S(f-.5),solkol=14-4*S(f),solon=8,kalkan=6+2*S(f),pf=2*f,pa=18,pi=0,pel=-3+1.5*S(f),tf=2*f,ta=10,bas=-1+S(2*f),etek=1.5*S(f))
def liste(fn,ciz,n,d,s=.3,ad=1): return [on(cv2.resize(ciz(fn(i/(n if d else n-1))),None,fx=s,fy=s,interpolation=cv2.INTER_AREA)) for i in range(0,n,ad)]
if __name__=='__main__':
    b=liste(yan_saldir,yan,16,0,.3,1)[4:12]; c=liste(yan_yetenek,yan,14,0,.3,1); e=liste(arka_yuru,arka,20,1,.3,2)
    c=[c[i] for i in (0,3,5,7,9,10,11,13)]; e=e[:8]; kes=lambda q:q[:640,110:640]
    cv2.imwrite(D+'y4.jpg',np.vstack([np.hstack([kes(q) for q in r]) for r in (b,c,e)]))
