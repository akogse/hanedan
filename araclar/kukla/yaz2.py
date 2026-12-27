import sys,json,os; sys.path.insert(0,'/tmp/h/kukla')
import cv2,numpy as np; from PIL import Image
import y as Y, anim as F, k as K
OUT='/tmp/th/gecici_naip'; os.makedirs(OUT,exist_ok=True); T={}
def yaz(ad,fn,ciz,n,d,s,ox,oy,kax,kay):
    Kr=[]
    for i in range(n): Kr.append(cv2.resize(ciz(fn(i/(n if d else n-1))),None,fx=s,fy=s,interpolation=cv2.INTER_AREA))
    m=np.max([k[...,3] for k in Kr],0)>.02; ys,xs=np.where(m); H,W=m.shape; x0,x1,y0,y1=max(0,xs.min()-2),min(W,xs.max()+3),max(0,ys.min()-2),min(H,ys.max()+3); w,h=x1-x0,y1-y0; sut=min(n,4096//w); sat=-(-n//sut); P=np.zeros((sat*h,sut*w,4),np.float32)
    for i,k in enumerate(Kr): P[(i//sut)*h:(i//sut)*h+h,(i%sut)*w:(i%sut)*w+w]=k[y0:y1,x0:x1]
    a=P[...,3:]; P[...,:3]=np.where(a>0,P[...,:3]/np.maximum(a,1e-3),0); q=(P.clip(0,1)*255+.5).astype(np.uint8); Image.fromarray(cv2.cvtColor(q,cv2.COLOR_BGRA2RGBA)).save(f'{OUT}/{ad}.webp',quality=90,method=4)
    T[ad]=dict(w=int(w),h=int(h),n=n,ox=float(((ox+kax)*s-x0)/w),oy=float(((oy+kay)*s-y0)/h)); print(ad,T[ad],'kenar',int(xs.min()),int(ys.min()))
KC=float(os.environ.get("KUCULT",".66")); s=347/1390*1.05*KC; f=347/1432*1.09*KC  # .66: iPad'de bile 1:1 ustu, bellek yarinin altinda
yaz('yan_yuru',Y.yan_yuru,Y.yan,20,1,s,905,1470,Y.OX,Y.OY); yaz('yan_bekle',Y.yan_bekle,Y.yan,24,1,s,905,1470,Y.OX,Y.OY); yaz('yan_saldiri',Y.yan_saldir,Y.yan,16,0,s,905,1470,Y.OX,Y.OY); yaz('yan_yetenek',Y.yan_yetenek,Y.yan,14,0,s,905,1470,Y.OX,Y.OY)
yaz('arka_yuru',Y.arka_yuru,Y.arka,20,1,s,865,1400,Y.OX,Y.OY); yaz('on_yuru',F.yuru,K.kare,20,1,f,575,1430,K.OX,K.OY); yaz('on_bekle',F.bekle,K.kare,24,1,f,595,1430,K.OX,K.OY)
json.dump(T,open(OUT+'/t.json','w'))
b=[Y.on(cv2.resize(K.kare(F.yuru(i/8)),None,fx=.27,fy=.27,interpolation=cv2.INTER_AREA))[120:,120:400] for i in range(8)]; c=[Y.on(cv2.resize(Y.yan(Y.yan_yuru(i/8)),None,fx=.27,fy=.27,interpolation=cv2.INTER_AREA))[120:120+b[0].shape[0],150:570] for i in range(8)]
a=np.hstack(c); z=np.hstack(b); cv2.imwrite('/tmp/h/kukla/y5.jpg',np.vstack([a,cv2.copyMakeBorder(z,0,0,0,a.shape[1]-z.shape[1],cv2.BORDER_CONSTANT)]))
