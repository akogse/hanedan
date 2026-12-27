# 13. bölüm dönüş: kale kapısının önündeki lekeli yol ucu yeniden boyanır (kaynak: aynı resmin soldaki temiz yol kolu ve sağdaki çayır)
import cv2,numpy as np
P='/tmp/th/assets/tablo_stage13_donus_f.webp'; m=cv2.imread(P); X0,Y0=1875,1145; k=1.4
c=m[Y0:Y0+700,X0:X0+1000].astype(np.float32); H,W=c.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
# 1) leke çayırla örtülür
mask=np.zeros((H,W),np.float32); cv2.ellipse(mask,(int(735/k),int(425/k)),(int(175/k),int(205/k)),0,0,360,1,-1); mask=cv2.GaussianBlur(mask,(0,0),12)[...,None]
kay=cv2.remap(c,xx+int(330/k),yy+int(20/k),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); o=c*(1-mask)+kay*mask
# 2) kaynak kolun orta çizgisi: kahverengi piksellerin satır ortası
kah=(cv2.GaussianBlur(c[...,2]-c[...,0],(0,0),6)>12); ys=np.arange(int(350/k),int(735/k)); el=np.interp(ys*k,[340,430,520,610,680,740],[68,95,105,112,130,160])/k
def orta(y,e):
    q=np.nonzero(kah[y,max(0,int(e-75/k)):int(e+75/k)])[0]; return max(0,int(e-75/k))+(q.min()+q.max())/2 if len(q)>30 else e
cx=np.array([orta(y,e) for y,e in zip(ys,el)]); p=np.polyfit(ys,cx,3); print('kaynak',np.polyval(p,ys)[[0,60,120,180,-1]]*k)
S=np.stack([np.polyval(p,ys[::-1]),ys[::-1]],1).astype(np.float32)
def yay(q):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; return d
Hd=np.array([(752,735),(753,680),(750,620),(741,560),(729,500),(724,440),(737,385),(775,330)],np.float32)/k
t=yay(Hd); u=np.linspace(0,t[-1],400); import numpy.polynomial as npp
T=np.stack([np.interp(u,t,Hd[:,0]),np.interp(u,t,Hd[:,1])],1); T=np.stack([cv2.GaussianBlur(np.pad(T[:,i],60,'reflect',reflect_type='odd').reshape(-1,1).astype(np.float64),(1,121),18).ravel()[60:-60] for i in(0,1)],1)
def cerceve(q):
    g=np.gradient(q,axis=0); g/=np.linalg.norm(g,axis=1,keepdims=True); return g,np.stack([-g[:,1],g[:,0]],1)
_,nT=cerceve(T); _,nS=cerceve(S); sT,sS=yay(T),yay(S); print('boy',sT[-1],sS[-1])
pt=np.stack([xx,yy],-1).reshape(-1,2); d2=((pt[:,None]-T[None,::4])**2).sum(-1); j=d2.argmin(1)*4; v=pt-T[j]; g=(v*nT[j]).sum(1); s=sT[j]
js=np.interp(np.minimum(s,sS[-1]*2-s if False else s),sS,np.arange(len(sS))); q=S[js.astype(int)]+nS[js.astype(int)]*g[:,None]
src=cv2.remap(c,q[:,0].reshape(H,W).astype(np.float32),q[:,1].reshape(H,W).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
al=np.clip((84/k-np.abs(g))/(20/k),0,1)*np.clip(s/(60/k),0,1)*(np.linalg.norm(v,axis=1)<90/k); al=cv2.GaussianBlur(al.reshape(H,W).astype(np.float32),(0,0),2)[...,None]
o=o*(1-al)+src*al; m[Y0:Y0+H,X0:X0+W]=np.clip(o,0,255)
cv2.imwrite('/tmp/h/ky/z.jpg',cv2.resize(np.clip(o,0,255).astype(np.uint8),(1400,980)),[1,92])
import sys
if 'yaz' in sys.argv: cv2.imwrite(P,m,[cv2.IMWRITE_WEBP_QUALITY,90])
