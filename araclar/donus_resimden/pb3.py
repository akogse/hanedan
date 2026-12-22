import cv2, numpy as np
im=cv2.imread('harita03_donus.png'); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
sc=np.full(g.shape,-1e9,np.float32)
for w,h in [(100,44),(112,50),(124,56)]:
    t=np.zeros((h+30,w+30),np.float32); c=((w+30)//2,(h+30)//2)
    a=t.copy(); cv2.ellipse(a,c,(w//2-14,h//2-8),0,0,360,1,-1); a/=a.sum()
    o=t.copy(); cv2.ellipse(o,c,(w//2+12,h//2+9),0,0,360,1,-1); cv2.ellipse(o,c,(w//2+3,h//2+2),0,0,360,0,-1); o/=o.sum()
    r=t.copy(); cv2.ellipse(r,c,(w//2,h//2),0,0,360,1,-1); cv2.ellipse(r,c,(w//2-12,h//2-8),0,0,360,0,-1); r/=r.sum()
    s=(cv2.filter2D(g,-1,o)+cv2.filter2D(g,-1,r))/2-cv2.filter2D(g,-1,a)
    sc=np.maximum(sc,s)
res=[]
for _ in range(16):
    _,mv,_,ml=cv2.minMaxLoc(sc); res.append((ml[0],ml[1],float(mv))); cv2.circle(sc,ml,55,-1e9,-1)
for i,(x,y,v) in enumerate(res):
    cv2.circle(im,(x,y),6,(0,0,255) if i<12 else (0,255,255),3); cv2.putText(im,'%d:%.0f'%(i+1,v),(x+8,y),0,0.6,(0,0,255),2)
cv2.imwrite('pb_03.png',im); print([(x,y,round(v)) for x,y,v in res])
