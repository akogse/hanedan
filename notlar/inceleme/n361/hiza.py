import cv2,numpy as np,sys
f=cv2.imread(sys.argv[1]); r=cv2.imread('r2.jpg'); o=cv2.SIFT_create(6000)
def es(a,ma,b):
    k1,d1=o.detectAndCompute(cv2.cvtColor(a,6),ma);k2,d2=o.detectAndCompute(cv2.cvtColor(b,6),None)
    m=[x for x,y in cv2.BFMatcher().knnMatch(d1,d2,2) if x.distance<.7*y.distance]
    P=np.float32([k1[x.queryIdx].pt for x in m]);Q=np.float32([k2[x.trainIdx].pt for x in m]);M,i=cv2.estimateAffinePartial2D(P,Q,ransacReprojThreshold=2);return M,int(i.sum())
# r2: 2x tuval, ofset (1760,300)
mk=np.zeros(r.shape[:2],np.uint8); mk[80:900,360:1240]=255
Mk,n1=es(r,mk,f)
z=cv2.imread('zemin.png'); mz=np.zeros(z.shape[:2],np.uint8); mz[:,:1750]=255; Mz,n2=es(z,mz,f)
sk=np.hypot(Mk[0,0],Mk[1,0]); sz=np.hypot(Mz[0,0],Mz[1,0]); print('kale olcek',sk,n1,'zemin olcek',sz,n2)
for q in ((400,300),(400,650),(1200,650),(900,120)):
    a=Mk@np.array([q[0],q[1],1]); b=Mz@np.array([q[0]+1760,q[1]+300,1]); print(q,'fark ekran px',(a-b).round(2),'2x tuval px',((a-b)/sz).round(1))
np.savez('hiza.npz',Mk=Mk,Mz=Mz)
