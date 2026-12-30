# Aldric'in normal kiyafetiyle yandan yuruyus kuklasi (30 Ara teslimi: aldric_yan_parcalar). Kullanim: python3 ay.py kare|yaz
import cv2,numpy as np,math,sys,os
from PIL import Image
S=math.sin;C=math.cos;pi=math.pi;YER=os.path.dirname(os.path.abspath(__file__))
W,H,OX,OY=2000,1700,250,120
def R(a): c,s=C(math.radians(a)),S(math.radians(a)); return np.array([[c,-s],[s,c]])
def yukle():
    i=cv2.cvtColor(np.asarray(Image.open(YER+'/aldric_yan_parcalar.webp').convert('RGBA')),cv2.COLOR_RGBA2BGRA); n,l,st,_=cv2.connectedComponentsWithStats((i[...,3]>20).astype(np.uint8)); P={}
    AD=dict(etek=(354,16),govde=(15,16),kalkan=(1124,16),migfer=(713,271),bacR=(320,646),bacL=(968,647),kilic=(1317,81),bas=(768,18),serit=(973,16),kvL=(1150,647),kvR=(499,646),ukL=(654,646),okL=(810,646),okR=(170,646),ukR=(14,646),ayR=(25,423),ayL=(326,423))
    for ad,(X,Y) in AD.items():
        j=min(range(1,n),key=lambda j:abs(st[j,0]-X)+abs(st[j,1]-Y)+(1e6 if st[j,4]<9000 else 0)); x,y,w,h,A=st[j]; pd=3
        p=i[y:y+h,x:x+w].astype(np.float32)/255; p[...,3]*=(l[y:y+h,x:x+w]==j); p[...,:3]*=p[...,3:]; P[ad]=(cv2.copyMakeBorder(p,pd,pd,pd,pd,cv2.BORDER_CONSTANT),(x-pd,y-pd))
    return P
P=yukle()
def koy(cv,ad,piv,pos,a,ol,img=None,yon=1,pad=0,ton=1.):
    p,(ox,oy)=P[ad]; p=p if img is None else img; M=R(a)@np.diag([ol*yon,ol]); q=np.array(piv,float)-(ox-pad,oy-pad); t=np.array(pos,float)+(OX,OY)-M@q
    c=[M@np.array(z,float)+t for z in ((0,0),(p.shape[1],0),(0,p.shape[0]),(p.shape[1],p.shape[0]))]; x0=max(0,int(min(z[0] for z in c))-2);y0=max(0,int(min(z[1] for z in c))-2);x1=min(W,int(max(z[0] for z in c))+3);y1=min(H,int(max(z[1] for z in c))+3)
    w=cv2.warpAffine(p,np.hstack([M,(t-(x0,y0))[:,None]]),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
    if ton!=1: w[...,:3]*=ton
    r=cv[y0:y1,x0:x1]; r[:]=w+r*(1-w[...,3:])
def dalga(ad,faz,amp,ust,itme=0,sinir=0.):
    """kumas/tuy: baglandigi noktadan uzaklastikca dalgalanir, itme = ruzgarla geriye savrulma"""
    p,(ox,oy)=P[ad]; pad=90; q=cv2.copyMakeBorder(p,pad,pad,pad,pad,cv2.BORDER_CONSTANT); h,w=p.shape[:2]; Y,X=np.mgrid[0:q.shape[0],0:q.shape[1]].astype(np.float32); X-=pad;Y-=pad
    r=np.clip((np.hypot(X-(ust[0]-ox),Y-(ust[1]-oy))/np.hypot(w,h)-sinir)/(1-sinir),0,1); g=r**1.4; dx=g*amp*np.sin(faz-5.*r)+itme*r*r; dy=g*amp*.5*np.cos(faz-5.*r+.6)
    return dict(img=cv2.remap(q,(X+pad-dx).astype(np.float32),(Y+pad-dy).astype(np.float32),cv2.INTER_LINEAR),pad=pad)
def nk(piv,pos,a,s,p): return np.array(pos,float)+R(a)@(np.array(p,float)-piv)*s
def ik(hip,ank,l1,l2,yon=-1):
    d=np.array(ank,float)-hip; L=min(np.hypot(*d),(l1+l2)*.9995); t=math.atan2(d[1],d[0]); a=math.acos(max(-1,min(1,(l1*l1+L*L-l2*l2)/(2*l1*L))))*yon
    kz=hip+l1*np.array([C(t+a),S(t+a)]); e=np.array(ank,float)-kz; return kz,math.degrees(t+a)-90,math.degrees(math.atan2(e[1],e[0]))-90
ZEM=1459;FS=1.06;BAS=1.17;KVS=1.14
AY=(92,452);TOP=(48,545);BUR=(205,545)
def ayakpoz(tx,aci,kalk=0,uc='bur'):
    p=BUR if uc=='bur' else TOP; yer=np.array((tx+(p[0]-AY[0])*FS,ZEM-kalk)); return yer+R(aci)@(np.array(AY,float)-p)*FS
def adim(p,A=262,lift=78):
    p%=1; x=lambda q:812+A-2*A*q/.6
    if p<.1: u=p/.1; return ayakpoz(x(p),-17*(1-u),uc='top'),-17*(1-u)
    if p<.38: return ayakpoz(x(p),0),0
    if p<.6: u=(p-.38)/.22; a=42*u*u*(3-2*u); return ayakpoz(x(p),a),a
    u=(p-.6)/.4; e=u*u*(3-2*u); a=42*(1-u)**1.5-17*u**2; b0=ayakpoz(x(.6),42); b1=ayakpoz(x(0),-17,uc='top'); q=b0+(b1-b0)*e; q[1]-=lift*S(pi*u)**1.2*(1-.35*u); return q,a
def ciz(v):
    g=lambda k,d=0.: v.get(k,d); cv=np.zeros((H,W,4),np.float32); kal=np.array((826+g('x'),742+g('y'))); ga=g('govde',5); GS=.98; bel=kal+(6,-112.); BL=(190,372)
    T=lambda p:nk(BL,bel,ga,GS,p)
    def bacak(q,ton):
        dx=0 if q=='R' else 648; h=kal+np.array((-6,14) if q=='R' else (16,6)); ank,fa=v['ayak'+q]; l1,l2=258*BAS,262*KVS; kz,a1,a2=ik(h,ank,l1,l2)
        koy(cv,'ay'+q,(AY[0]+(0 if q=='R' else 301),AY[1]),ank,fa,FS,ton=ton); koy(cv,'bac'+q,(400+dx,712),h,a1,BAS,ton=ton); koy(cv,'kv'+q,(566+(0 if q=='R' else 651),698),kz,a2+1.5,KVS,ton=ton)
    # uzak kol + kalkan
    so=T((255,150)); a=g('solkol',32); el=nk((718,690),so,a,.95,(718,880)); fa=g('solon',-88); f2=nk((865,680),el,fa,.92,(890,915))
    koy(cv,'ukL',(718,690),so,a,.95,ton=.78)
    koy(cv,'kalkan',(1200,215),f2+(34,-8),g('kalkan',8),1.)
    koy(cv,'okL',(865,680),el,fa,.92,ton=.86)
    bacak('L',.8)
    koy(cv,'serit',(1035,25),kal+(-52,-60),g('serit',30),1.12,ton=.82,**dalga('serit',g('ef')+1.2,16,(1035,25),-70))
    bacak('R',1.)
    koy(cv,'serit',(1035,25),kal+(-34,-70),g('serit',30)-9,1.2,**dalga('serit',g('ef'),20,(1035,25),-95))
    mg=kal+(-212+g('mx'),-22+g('my')); koy(cv,'migfer',(812,350),mg,g('mig',8),.9,yon=-1,**dalga('migfer',g('tf'),13,(790,440),0,.38))
    koy(cv,'etek',(555,48),kal+(8,-128),g('etek'),.93,**dalga('etek',g('ef')+.5,12,(555,48),-58,.12))
    koy(cv,'bas',(862,232),T((222,58)),ga*.4+g('bas'),1.,)
    koy(cv,'govde',BL,bel,ga,GS)
    # kemer govdenin alt agzini orter: etegin yalniz on yuzu yeniden cizilir
    ed=dalga('etek',g('ef')+.5,12,(555,48),-58,.12); q=ed['img'].copy(); ox,oy=P['etek'][1]; Y,X=np.mgrid[0:q.shape[0],0:q.shape[1]].astype(np.float32); X+=ox-ed['pad'];Y+=oy-ed['pad']; ust=40+25*np.sqrt(np.clip(1-((X-556)/97)**2,0,1)); q*=np.clip((Y-ust)/2,0,1)[...,None]; koy(cv,'etek',(555,48),kal+(8,-128),g('etek'),.93,img=q,pad=ed['pad'])
    ro=T((112,205)); ra=g('sagkol',4); re=nk((80,700),ro,ra,.97,(80,885)); rf=g('sagon',-12); rh=nk((226,682),re,rf,.95,(250,915))
    koy(cv,'kilic',(1415,178),rh,g('kilic',-62),1.04); koy(cv,'ukR',(80,700),ro,ra,.97); koy(cv,'okR',(226,682),re,rf,.95)
    # omuzluk kolun ustunde kalir
    p,(ox,oy)=P['govde']; m=np.zeros(p.shape[:2],np.float32); cv2.fillPoly(m,[np.array([(10,60),(140,10),(250,60),(272,175),(235,180),(195,218),(100,190),(40,268),(12,262)],np.int32)-(ox,oy)],1.); m=cv2.GaussianBlur(m,(0,0),1.5); koy(cv,'govde',BL,bel,ga,GS,img=p*m[...,None])
    return cv
def yuru(t):
    f=2*pi*t; return dict(ayakR=adim(t),ayakL=adim(t+.5),y=14+15*C(2*f),govde=6+1.2*S(2*f),sagkol=4-17*C(f+.35),sagon=-20-11*C(f-.1),kilic=-60-6*C(f-.3),solkol=33+8*C(f+.3),solon=-90+5*C(f),kalkan=8+2*C(f),ef=2*f,tf=2*f+.5,serit=34+5*S(2*f),etek=1.2*S(2*f),bas=-2-1*S(2*f),mig=8+4*S(2*f-.7),my=5*C(2*f-.5))
def on(c,z=(58,90,74)): return ((c[...,:3]+np.array(z)/255*(1-c[...,3:])).clip(0,1)*255).astype(np.uint8)
if __name__=='__main__' and sys.argv[1]=='kare':
    K=[on(cv2.resize(ciz(yuru(i/8)),None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA))[60:720,80:880] for i in range(8)]
    cv2.imwrite('/tmp/h/ek/ay.jpg',np.vstack([np.hstack(K[:4]),np.hstack(K[4:])]))

if __name__=='__main__' and sys.argv[1]=='yaz':
    N=20;s=360/1390*1.0; Kr=[cv2.resize(ciz(yuru(i/N)),None,fx=s,fy=s,interpolation=cv2.INTER_AREA) for i in range(N)]
    m=np.max([k[...,3] for k in Kr],0)>.02; ys,xs=np.where(m); x0,x1,y0,y1=xs.min()-2,xs.max()+3,ys.min()-2,ys.max()+3; w,h=x1-x0,y1-y0; sut=min(N,4000//w); sat=-(-N//sut); L=np.zeros((sat*h,sut*w,4),np.float32)
    for i,k in enumerate(Kr): L[(i//sut)*h:(i//sut)*h+h,(i%sut)*w:(i%sut)*w+w]=k[y0:y1,x0:x1]
    a=L[...,3:]; L[...,:3]=np.where(a>0,L[...,:3]/np.maximum(a,1e-3),0); q=(L.clip(0,1)*255+.5).astype(np.uint8); Image.fromarray(cv2.cvtColor(q,cv2.COLOR_BGRA2RGBA)).save(sys.argv[2],lossless=True)
    print(dict(frameWidth=int(w),frameHeight=int(h),frames=N,originX=round(float(((826+OX)*s-x0)/w),4),originY=round(float(((ZEM+OY-8)*s-y0)/h),4),bodyHeight=round(1382*s,1)),L.shape)
