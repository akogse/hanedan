# 3. bölüm: kapıya çıkan yolun saçaklı ucu yeniden boyanır (kaynak: aynı yolun düz kısmı + yandaki çayır)
import cv2,numpy as np,sys
P='/tmp/th/assets/tablo_stage3_tam_f.webp'; m=cv2.imread(P); X0,Y0=2133,1285; k=1.4
c=m[Y0:Y0+840,X0:X0+1000].astype(np.float32); H,W=c.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
mask=np.zeros((H,W),np.float32); cv2.ellipse(mask,(int(850/k),int(430/k)),(int(160/k),int(215/k)),18,0,360,1,-1); mask=cv2.GaussianBlur(mask,(0,0),12)[...,None]
kay=cv2.remap(c,xx+int(290/k),yy-int(30/k),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); o=c*(1-mask)+kay*mask
S=np.stack([np.linspace(40,570,900),np.linspace(722,724,900)],1).astype(np.float32)/k
Hd=np.array([(700,722),(745,700),(785,655),(808,600),(822,530),(836,460),(868,390),(930,322)],np.float32)/k
yay=lambda q:np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
t=yay(Hd); u=np.linspace(0,t[-1],500); T=np.stack([np.interp(u,t,Hd[:,i]) for i in(0,1)],1)
T=np.stack([cv2.GaussianBlur(np.pad(T[:,i],80,'reflect',reflect_type='odd').reshape(-1,1).astype(np.float64),(1,161),22).ravel()[80:-80] for i in(0,1)],1)
def nor(q): g=np.gradient(q,axis=0); g/=np.linalg.norm(g,axis=1,keepdims=True); return np.stack([-g[:,1],g[:,0]],1)
nT,nS=nor(T),nor(S); sT,sS=yay(T),yay(S); print(sT[-1],sS[-1])
pt=np.stack([xx,yy],-1).reshape(-1,2); j=((pt[:,None]-T[None,::5])**2).sum(-1).argmin(1)*5; v=pt-T[j]; g=(v*nT[j]).sum(1); s=sT[j]+(v*np.stack([nT[j][:,1],-nT[j][:,0]],1)).sum(1)
js=np.clip(np.interp(s,sS,np.arange(len(sS))),0,len(sS)-1).astype(int); q=S[js]+nS[js]*g[:,None]
src=cv2.remap(c,q[:,0].reshape(H,W).astype(np.float32),q[:,1].reshape(H,W).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
al=np.clip((68/k-np.abs(g))/(16/k),0,1)*np.clip((s-10)/(70/k),0,1)*(np.linalg.norm(v,axis=1)<75/k); al=cv2.GaussianBlur(al.reshape(H,W).astype(np.float32),(0,0),2)[...,None]
o=o*(1-al)+src*al; m[Y0:Y0+H,X0:X0+W]=np.clip(o,0,255)
cv2.imwrite('/tmp/h/ky/z.jpg',cv2.resize(np.clip(o,0,255).astype(np.uint8),None,fx=k,fy=k),[1,92])
if 'yaz' in sys.argv: cv2.imwrite(P,m,[cv2.IMWRITE_WEBP_QUALITY,90])
