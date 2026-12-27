# gelen/ -> assets/bk_*.webp (oyundaki kukla parçaları, arena, ön kenar, efektler). kutular kukla.py ile aynı
import cv2,numpy as np,sys
sys.path.insert(0,'/tmp/th/araclar/boss'); import kukla as k
A='/tmp/th/assets/bk_'
def yaz(ad,i,q=90): cv2.imwrite(A+ad+'.webp',i,[cv2.IMWRITE_WEBP_QUALITY,q])
for ad,p in k.P.items():
    x0,y0,x1,y1=p[:4]; yaz(ad,k.S[y0:y1,x0:x1])
    if ad in('govde','kafa','kafa_ac','ust_y','on_y','ust_u','on_u'): yaz(ad+'_k',k.K[y0:y1,x0:x1])
D=k.D; a=cv2.imread(D+'arena.png'); yaz('arena',cv2.resize(a,(2304,1536),interpolation=cv2.INTER_LANCZOS4),86)
b=cv2.resize(a,(3072,2048),interpolation=cv2.INTER_CUBIC); x0,x1,y0,y1=1560,2440,1120,1360
yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); on=1130+104*np.sqrt(np.clip(1-((xx-1996)/382)**2,0,1)); al=np.clip((yy-on)/3,0,1)*np.clip((y1-yy)/14,0,1)*np.clip((420-np.abs(xx-1996))/30,0,1)
yaz('on',np.dstack([b[y0:y1,x0:x1],(al*255).astype(np.uint8)]),92)
e=cv2.imread(D+'boss_efektler.png',-1)
for ad,(x0,y0,x1,y1) in dict(isaret=(35,120,475,385),serit=(535,195,1000,312),krater=(1045,120,1510,400),diken=(28,535,480,955),ates=(540,635,995,870),tas=(1090,530,1470,975)).items(): yaz(ad,e[y0:y1,x0:x1])
m=cv2.imread(D+'madalyon_bekci.png',-1).astype(np.float32); m[...,:3]*=m[...,3:]/255; m=cv2.resize(m,(420,420),interpolation=cv2.INTER_AREA); m[...,:3]/=np.maximum(m[...,3:],1)/255; yaz('madalyon',np.clip(m,0,255).astype(np.uint8))
yaz('afis',cv2.imread(D+'boss_afis.png'),86)
