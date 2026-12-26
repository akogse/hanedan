import sys; sys.path.insert(0,'/tmp/h/kukla')
from anim import *; import json,os
from PIL import Image
s=347/1432; os.makedirs('/tmp/th/gecici_naip',exist_ok=True); T={}
for ad,(fn,n,d) in AD.items():
    K=[ekran(kare(fn(i/(n if d else n-1))),s) for i in range(n)]; m=np.max([k[...,3] for k in K],0)>.02; ys,xs=np.where(m); x0,x1,y0,y1=xs.min()-2,xs.max()+3,ys.min()-2,ys.max()+3; w,h=x1-x0,y1-y0; sut=min(n,4096//w); sat=-(-n//sut)
    S=np.zeros((sat*h,sut*w,4),np.float32)
    for i,k in enumerate(K): S[(i//sut)*h:(i//sut)*h+h,(i%sut)*w:(i%sut)*w+w]=k[y0:y1,x0:x1]
    a=S[...,3:]; S[...,:3]=np.where(a>0,S[...,:3]/np.maximum(a,1e-3),0); q=(S.clip(0,1)*255+.5).astype(np.uint8); Image.fromarray(cv2.cvtColor(q,cv2.COLOR_BGRA2RGBA)).save(f'/tmp/th/gecici_naip/{ad}.webp',quality=90,method=4)
    T[ad]=dict(w=int(w),h=int(h),n=n,ox=float(((595+OX)*s-x0)/w),oy=float(((1440+OY)*s-y0)/h),kb=os.path.getsize(f'/tmp/th/gecici_naip/{ad}.webp')//1024)
json.dump(T,open('/tmp/th/gecici_naip/t.json','w')); print(T)
