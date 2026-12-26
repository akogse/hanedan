import cv2,numpy as np,math,sys
D='/tmp/h/kukla/'
ORG={0:(16,18),1:(1127,16),2:(1189,338),3:(812,17),4:(809,316),5:(825,595),6:(1010,649),7:(644,679),8:(1203,818),9:(1368,818),10:(634,18),11:(327,799),12:(24,799),13:(477,796),14:(175,796)}
P={}
for k in ORG:
    i=cv2.imread(D+f'p{k}.png',-1).astype(np.float32)/255; i[...,:3]*=i[...,3:]; P[k]=i
# kemer: kumasin ustune yeniden cizilir
b=P[4].copy(); u=(b[...,:3]/np.maximum(b[...,3:],1e-3)*255).astype(np.uint8); hsv=cv2.cvtColor(u,cv2.COLOR_BGR2HSV)
m=((hsv[...,0]<13)&(hsv[...,1]>110)&(hsv[...,2]>25)&(hsv[...,2]<175)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)); m[:55]=1; m[140:]=0; m=cv2.GaussianBlur(m.astype(np.float32),(5,5),0); P['kemer']=b*m[...,None]; ORG['kemer']=ORG[4]
W,H,OX,OY=2200,2200,640,610   # tuval ve savas-koordinat kaymasi
def R(a): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return np.array([[c,-s],[s,c]])
def koy(cv,k,piv,pos,a,s,img=None,sx=1.):
    """piv: sayfa koordinati, pos: savas koordinati, a: derece (saat yonu +), s: olcek"""
    p=P[k] if img is None else img; ox,oy=ORG[k]; M=R(a)@np.diag([s*sx,s]); q=np.array(piv,float)-(ox,oy); t=np.array(pos,float)+(OX,OY)-M@q
    A=np.hstack([M,t[:,None]]); w=cv2.warpAffine(p,A,(W,H),flags=cv2.INTER_LINEAR); al=w[...,3:]; cv[:]=w+cv*(1-al)
def nokta(piv,pos,a,s,p): return np.array(pos,float)+R(a)@(np.array(p,float)-piv)*s
def dalga(k,faz,amp,itme=0,ust=0.06):
    p=P[k]; h,w=p.shape[:2]; pad=90; q=cv2.copyMakeBorder(p,0,20,pad,pad,cv2.BORDER_CONSTANT); hh,ww=q.shape[:2]; Y,X=np.mgrid[0:hh,0:ww].astype(np.float32); v=np.clip(Y/h-ust,0,1); u=(X-pad)/w
    dx=v**1.5*(amp*np.sin(faz-3.2*v+1.6*u)+itme); dy=v**2*amp*.28*np.cos(faz-2.5*v+4.5*u)
    return cv2.remap(q,(X-dx).astype(np.float32),(Y-dy).astype(np.float32),cv2.INTER_LINEAR),pad
def tuy(faz,amp):
    p=P[3]; h,w=p.shape[:2]; Y,X=np.mgrid[0:h,0:w].astype(np.float32); v=np.clip((150-X)/150,0,1)**1.4
    return cv2.remap(cv2.copyMakeBorder(p,0,0,0,0,0),(X-v*amp*.6*np.cos(faz)).astype(np.float32),(Y-v*amp*np.sin(faz+.012*Y)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
def ik(hip,ayak,l1,l2,yon):
    d=np.array(ayak,float)-hip; L=min(np.hypot(*d),(l1+l2)*.999); t=math.atan2(d[1],d[0]); c=(l1*l1+L*L-l2*l2)/(2*l1*L); a=math.acos(max(-1,min(1,c)))*yon
    diz=hip+l1*np.array([math.cos(t+a),math.sin(t+a)]); e=np.array(ayak,float)-diz; return diz,math.degrees(math.atan2(d[1],d[0])+a)-90,math.degrees(math.atan2(e[1],e[0]))-90
def kare(v):
    """v: poz sozlugu"""
    g=lambda k,d=0.: v.get(k,d)
    cv=np.zeros((H,W,4),np.float32); kok=np.array([g('x'),g('y')]); ga=g('govde'); ka=g('kalca')
    bel=np.array((562.,632.))+kok
    omz=lambda p:nokta((562,632),bel,ga,1,p)
    # pelerin
    img,pad=dalga(0,g('pf'),g('pa',10),g('pi')); ORG0=ORG[0]; ORG[0]=(ORG0[0]-pad,ORG0[1]); koy(cv,0,(313,36),omz((588,352)),ga*.5+g('pel'),1.26,img); ORG[0]=ORG0
    # bacaklar: hedef taban noktalari
    for yan in ('R','L'):
        if yan=='R': hip=bel+R(ka)@np.array((-138,185.)); s1,s2=1.1*g('sR',1),1.16*g('sR',1); t,sh,tp,dz,sp,tb,kt=8,7,(1264,850),(1264,975),(738,728),(745,972),g('ayakR',(425,1205))
        else: hip=bel+R(ka)@np.array((100,195.)); s1,s2=1.42*g('sL',1),1.47*g('sL',1); t,sh,tp,dz,sp,tb,kt=9,5,(1428,850),(1428,975),(882,665),(900,972),g('ayakL',(772,1478))
        l1=(dz[1]-tp[1])*s1; e=np.array(tb,float)-sp; l2=np.hypot(*e)*s2; ek=math.degrees(math.atan2(e[1],e[0]))-90
        # derinlik: bacak boyu yone gore kisalir/uzar; bukulme ayri verilir
        L=np.hypot(*(np.array(kt,float)-hip)); f=L/((l1+l2)*(1-g('buk'+yan,.004))); f=max(.72,min(1.2,f)); l1*=f; l2*=f
        diz,a1,a2=ik(hip,np.array(kt,float),l1,l2,-1); koy(cv,t,tp,hip,a1,s1*f,sx=1/f); koy(cv,sh,sp,diz,a2-ek+g('bilek'+yan),s2*f,sx=1/f)
    # sol kol (kalkanin arkasi)
    so=omz((752,440)); a=g('solkol',-6); koy(cv,11,(372,828),so,a,1.32); el=nokta((372,828),so,a,1.32,(420,942)); fa=g('solon',-62); koy(cv,13,(588,832),el,fa,1.32); elk=nokta((588,832),el,fa,1.32,(512,962))
    koy(cv,4,(950,332),bel+(4,-4),ka-2+g('etek'),1.3); koy(cv,6,(1068,662),bel+R(ka)@np.array((-14,50.)),ka+g('kumas'),1.34); koy(cv,'kemer',(950,332),bel+(4,-4),ka-2+g('etek'),1.3)
    # sag kol
    ro=omz((398,448)); ra=g('sagkol',4); rf=g('sagon',2); rel=nokta((108,828),ro,ra,1.3,(60,940)); rel2=nokta((262,832),rel,rf,1.32,(216,962))
    def kol():
        koy(cv,12,(108,828),ro,ra,1.3); koy(cv,10,(709,88),rel2,g('kilic',27),1.25*g('kboy',1)); koy(cv,14,(262,832),rel,rf,1.32)
    if g('kolust',0)==0: kol()
    koy(cv,1,(1315,272),bel+(0,2),ga,1.3)
    koy(cv,3,(1022,262),omz((568,352)),ga*.6+g('bas'),1.27,tuy(g('tf',g('pf')),g('ta',7)))
    if g('kolust',0)==1: kol()
    koy(cv,2,(1320,470),elk+np.array(g('kalkanxy',(-70,-20))),g('kalkan',0),1.42)
    if g('kolust',0)==2: kol()
    return cv
def ekran(cv,s,zem=None):
    c=cv2.resize(cv,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); return c
def on(c,z=90): return ((c[...,:3]+z/255*(1-c[...,3:])).clip(0,1)*255).astype(np.uint8)
