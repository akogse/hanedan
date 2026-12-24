import cv2,numpy as np,json
from PIL import Image
rng=np.random.default_rng(4)
src=cv2.imread('/home/claude/hanedan/assets/tablo_stage1_tam_e_a.webp'); b=cv2.imread('/home/claude/hanedan/assets/tablo_stage1_tam_e_b.webp'); I=np.hstack([src,b]); K=2; I=cv2.resize(I,(1536*K,1024*K),interpolation=cv2.INTER_AREA)
p=json.load(open('/tmp/p6/plan.json'))['stage1_tam']; s,ox,oy=p['s']*K,p['ox']*K+7,p['oy']*K+20
C=Image.open('/tmp/p7/out8/2_Kale_Zemini_Cimen/1_kale.png'); c=np.array(C.resize((round(1536*s),round(1024*s)),1)); k=np.zeros((1024*K,1536*K,4),np.uint8); h,w=c.shape[:2]; h=min(h,1024*K-oy); w=min(w,1536*K-ox); k[oy:oy+h,ox:ox+w]=c[:h,:w]
A=k[:,:,3]
def g(v,z): return cv2.GaussianBlur(v,(0,0),z)
def blend(dst,sx,sy,dx,dy,w,h,mask,flip=False):
    q=I0[sy:sy+h,sx:sx+w].copy(); q=q[:,::-1] if flip else q
    # yerel isik/renk esitle: dusuk frekans hedeften
    d=dst[dy:dy+h,dx:dx+w]; m=mask[dy:dy+h,dx:dx+w,None].astype(np.float32); q=q.astype(np.float32); lo=g(q,40); hi=q-lo
    dst[dy:dy+h,dx:dx+w]=(d*(1-m)+np.clip(TON[dy:dy+h,dx:dx+w]+hi,0,255)*m).astype(np.uint8)
I0=I.copy()
# hedef cayir maskesi: kale tabani + 50px, arkaya da
base=np.zeros((1024*K,1536*K),np.uint8); base[A>60]=255; base[:int(oy+430*s)]=0
m=cv2.dilate(base,cv2.getStructuringElement(2,(110*K,86*K))); m[:int(oy+400*s)]=0
# eski kamp + kayalik
cv2.fillPoly(m,[np.array([(990,395),(1040,352),(1110,335),(1280,345),(1290,420),(1290,600),(1150,600),(1090,560),(1010,510),(985,440)])*K],255)
yol=np.zeros_like(m); cv2.fillPoly(yol,[np.array([(900,650),(960,655),(1020,632),(1060,585),(1125,600),(1090,655),(1020,678),(960,680),(900,665)])*K],255)
n=g(rng.normal(size=(1024*K,1536*K)).astype(np.float32),14*K); n/=n.std()
sd=cv2.distanceTransform(m,2,5)-cv2.distanceTransform(255-m,2,5); M=np.clip((sd+n*9*K)/(10*K)+.5,0,1); M=g(M.astype(np.float32),2*K)
# ton: cayirin ortalama rengi, sola dogru isikli
ton=np.array([38,78,74],np.float32); ref=I0[655*K:700*K,1040*K:1200*K].reshape(-1,3).mean(0); print('cayir',ref)
yy,xx=np.mgrid[0:1024*K,0:1536*K].astype(np.float32); L=1.05-(xx/K-1000)/536*.28-(np.abs(yy/K-560)/300)*.10; TON=(ref[None,None]*L[:,:,None])
out=I.copy(); W,Hh=300*K,120*K
for dy in range(330*K,760*K,70*K):
    for dx in range(960*K,1536*K-W+1,96*K):
        sx=int(rng.integers(880*K,1040*K)); sy=int(rng.integers(648*K,652*K)); 
        t=np.zeros_like(M); cy,cx=dy+Hh//2,dx+W//2; t[dy:dy+Hh,dx:dx+W]=1; t=np.clip(np.minimum(cv2.distanceTransform((t*255).astype(np.uint8),2,3)/(26*K),1),0,1); blend(out,sx,sy,dx,dy,W,Hh,M*t,bool(rng.integers(2)))
cv2.imwrite('g1.png',out); cv2.imwrite('M.png',(M*255).astype(np.uint8))
v=out.astype(np.float32); a=(A/255.)[:,:,None]; r=(k[:,:,2::-1]*a+v*(1-a)).astype(np.uint8); cv2.imwrite('r1.jpg',cv2.resize(r[150*K:760*K,880*K:],None,fx=1.0,fy=1.0),[1,92]); cv2.imwrite('g1v.jpg',out[150*K:760*K,880*K:],[1,92])
