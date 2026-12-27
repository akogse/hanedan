# gelen/ -> assets/du_*, itt_*, lig_arma*, rek_* (saydam nesneler kendi sınırından kesilir, önce alfa ile çarpılıp küçültülür)
import cv2,numpy as np,os
K='/tmp/th/'; D=K+'araclar/duello/gelen/'
def yaz(ad,i,q=90): cv2.imwrite(K+'assets/'+ad+'.webp',i,[cv2.IMWRITE_WEBP_QUALITY,q]); print(ad,i.shape,os.path.getsize(K+'assets/'+ad+'.webp')//1024,'KB')
def kes(f,kutu,ad,boy,yon='h'):
    i=cv2.imread(D+f,-1); H,W=i.shape[:2]; x0,y0,x1,y1=[int(a*b) for a,b in zip(kutu,(W,H,W,H))]; p=i[y0:y1,x0:x1].astype(np.float32)
    n,l,s,_=cv2.connectedComponentsWithStats((p[...,3]>24).astype(np.uint8)); buyuk=[k for k in range(1,n) if s[k,4]>150]   # toz lekeleri atılır
    m=cv2.dilate(np.isin(l,buyuk).astype(np.uint8),np.ones((5,5),np.uint8)); p[...,3]*=m
    ys,xs=np.nonzero(p[...,3]>8); assert xs.min()>0 and ys.min()>0 and xs.max()<p.shape[1]-1 and ys.max()<p.shape[0]-1,(ad,'kutu nesneyi kesiyor')
    p=p[ys.min():ys.max()+1,xs.min():xs.max()+1]; a=p[...,3:]/255; p[...,:3]*=a; o=boy/(p.shape[0] if yon=='h' else p.shape[1])
    p=cv2.resize(p,None,fx=o,fy=o,interpolation=cv2.INTER_AREA); p[...,:3]/=np.maximum(p[...,3:]/255,1/255); yaz(ad,np.clip(p,0,255).astype(np.uint8),92)
for ad,f in dict(du_arena='duello_arena',du_afis='duello_afis',itt_savas='ittifak_savasi').items():
    i=cv2.imread(D+f+'.png'); yaz(ad,cv2.resize(i,(2304,1536),interpolation=cv2.INTER_LANCZOS4) if ad=='du_arena' else i,86)
for n,k in enumerate([(0,0,.333,.5),(.333,0,.667,.5),(.667,0,1,.5),(.17,.5,.5,1),(.5,.5,.85,1)]): kes('lig_armalari.png',k,f'lig_arma{n}',300)
for n in range(8): kes('ittifak_armalari.png',(n%4/4,n//4/2,(n%4+1)/4,(n//4+1)/2),f'itt_arma{n}',300)
for n,ad in enumerate(('duello','lig','ittifak')): kes('rekabet_dugmeleri.png',(n/3,0,(n+1)/3,1),'rek_'+ad,280)
for ad,k,b,y in (('du_halka_m',(0,.1,.333,.4),400,'w'),('du_halka_k',(.333,.1,.667,.4),400,'w'),('du_zafer',(.667,0,1,.5),420,'h'),('du_yenilgi',(0,.5,.333,1),420,'h'),('du_intikam',(.333,.5,.667,1),240,'h'),('itt_sandik',(.667,.55,1,1),300,'h')): kes('rekabet_nesneleri.png',k,ad,b,y)
