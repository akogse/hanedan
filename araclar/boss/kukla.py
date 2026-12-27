# Mezar Bekçisi kuklası: parçalar, eklemler ve pozlar (1024'lük bekci.png uzayı). Oyundaki iskelet de bu sayıları kullanır.
import cv2,numpy as np,math,sys
D='/tmp/th/araclar/boss/gelen/'; S=cv2.imread(D+'bekci_parcalar.png',-1); K=cv2.imread(D+'bekci_kirik_parcalar.png',-1)
# ad: (x0,y0,x1,y1, üst eklem, alt eklem) parça sayfasında
P={'govde':(0,8,822,552),'kafa':(860,28,1120,345),'kafa_ac':(1200,28,1455,350),'kalca':(14,645,440,922),
'ust_y':(824,398,986,654,(905,436),(894,630)),'on_y':(998,382,1186,674,(1092,408),(1076,634)),'yum_y':(888,750,1110,980,(1008,776),(1000,880)),
'ust_u':(1194,408,1342,648,(1268,440),(1272,624)),'on_u':(1356,392,1518,668,(1447,414),(1450,628)),'yum_u':(1214,758,1418,970,(1313,782),(1312,872)),'el':(476,630,816,914,(640,656),(650,780))}
def yap(tuval,ad,M,kirik=False):
    x0,y0,x1,y1=P[ad][:4]; s=(K if kirik and ad in('govde','kafa','kafa_ac','ust_y','on_y','ust_u','on_u') else S)[y0:y1,x0:x1].astype(np.float32); s[...,:3]*=s[...,3:]/255
    w=cv2.warpAffine(s,M,(tuval.shape[1],tuval.shape[0]),flags=cv2.INTER_AREA if abs(M[0,0])<.7 else cv2.INTER_LINEAR); tuval[:]=w+tuval*(1-w[...,3:]/255)
def mat(ad,ek,hedef,aci,o):
    x0,y0=P[ad][:2]; c,s=math.cos(aci)*o,math.sin(aci)*o; ax,ay=ek[0]-x0,ek[1]-y0
    return np.float32([[c,-s,hedef[0]-c*ax+s*ay],[s,c,hedef[1]-s*ax-c*ay]])
def don(m,ad,q): x0,y0=P[ad][:2]; v=m@np.float32([q[0]-x0,q[1]-y0,1]); return (float(v[0]),float(v[1]))
OMUZ={'y':(770,392),'u':(188,425)}
def kol(t,y,a1,a2,a3,kirik,o=(1,1,1),el=False,yalniz=None):
    m1=mat('ust_'+y,P['ust_'+y][4],OMUZ[y],a1,o[0]*1.3); d=don(m1,'ust_'+y,P['ust_'+y][5]); m2=mat('on_'+y,P['on_'+y][4],d,a2,o[1]*1.2); b=don(m2,'on_'+y,P['on_'+y][5]); f='el' if el else 'yum_'+y; m3=mat(f,P[f][4],b,a3,o[2]*1.22)
    if yalniz in(None,'ust'): yap(t,'ust_'+y,m1,kirik)
    if yalniz in(None,'on'): yap(t,f,m3,kirik); yap(t,'on_'+y,m2,kirik)
def ciz(u=(.3,-.22,-.05),y=(-.3,.22,.05),kirik=False,ac=False,egil=0,ou=(1,1,1),oy=(1,1,1),el=False):
    t=np.zeros((1500,1900,4),np.float32); kay=np.float32([[1,0,0],[0,1,0]])
    global OMUZ; OMUZ={'y':(765+530+egil,360+200),'u':(192+530+egil,390+200)}
    yap(t,'kalca',np.float32([[1.07,0,490+0-213*1.07+530],[0,1.07,590+200]]),kirik)
    kol(t,'y',*y,kirik,oy,yalniz='ust'); kol(t,'u',*u,kirik,ou,el,yalniz='ust')
    yap(t,'govde',np.float32([[1.13,0,40+530+egil],[0,1.13,112+200]]),kirik)
    yap(t,'kafa_ac' if ac else 'kafa',np.float32([[1.1,0,212+530+egil*1.25],[0,1.1,52+200]]),kirik)
    kol(t,'y',*y,kirik,oy,yalniz='on'); kol(t,'u',*u,kirik,ou,el,yalniz='on')
    return t
def sahne(t,yol,kahr,isaret=None,krater=None):
    a=cv2.imread(D+'arena.png'); a=cv2.resize(a,(3072,2048),interpolation=cv2.INTER_CUBIC).astype(np.float32); e=cv2.imread(D+'boss_efektler.png',-1).astype(np.float32)
    def koy(i,cx,alt,h):
        w=round(i.shape[1]*h/i.shape[0]); i=i.copy(); i[...,:3]*=i[...,3:]/255; i=cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA); x,y=int(cx-w/2),int(alt-h); a[y:y+h,x:x+w]=i[...,:3]+a[y:y+h,x:x+w]*(1-i[...,3:]/255)
    if krater: koy(e[120:400,1045:1510],*krater,300)
    if isaret: koy(e[120:385,35:475],*isaret,330)
    o=1.12; M=np.float32([[o,0,1998-1020*o],[0,o,1262-1000*o]]); 
    b=cv2.warpAffine(t,M,(3072,2048),flags=cv2.INTER_LINEAR)
    yy,xx=np.mgrid[0:2048,0:3072]; ic=(yy<1130+104*np.sqrt(np.clip(1-((xx-1996)/382.)**2,0,1)))&(abs(xx-1996)<382)
    kal=np.zeros((1500,1900,4),np.float32); yap(kal,'kalca',np.float32([[1.07,0,490-213*1.07+530],[0,1.07,790]])); kb=cv2.warpAffine(kal,M,(3072,2048))[...,3]>0
    # kalçanın ön kenardan taşan kısmı taş çemberin arkasında kalır
    kes=kb&~ic&(yy>1100)&(abs(xx-1996)<420); b[kes]=0
    a=b[...,:3]+a*(1-b[...,3:]/255)
    for n,cx,alt in kahr: 
        i=cv2.imread(f'/tmp/th/assets/kahraman_{n}.webp',-1).astype(np.float32); i=i; g=np.zeros((60,220,4),np.float32); cv2.ellipse(g,(110,30),(95,20),0,0,360,(0,0,0,120),-1); koy(cv2.GaussianBlur(g,(0,0),6),cx,alt+26,52); koy(i,cx,alt,250)
    c=a[330:330+1420,0:3072]; cv2.imwrite(yol,cv2.resize(np.clip(c,0,255).astype(np.uint8),(1688,780),interpolation=cv2.INTER_AREA),[1,90])
if __name__=='__main__':
    K1=[('aldric',1330,1300),('thorgar',1420,1560),('sarya',820,1240),('velmora',620,1420)]
    sahne(ciz(),'/tmp/h/ky/bs1.jpg',K1)
    sahne(ciz(u=(.8,.5,.2),y=(-.25,.15,0),kirik=True,ac=True,egil=-26,ou=(1,1.05,1.2)),'/tmp/h/ky/bs2.jpg',[('aldric',1720,1560),('thorgar',2010,1640),('sarya',760,1210),('velmora',560,1400)],isaret=(1210,1500))
