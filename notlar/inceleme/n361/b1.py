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
ICIM=I.copy()
# YUVA TASIMA: boyali kaide eski yerden kesilir, alti ayni cayirla kapanir, yol kenarina konur (2x tuval)
def cim_kapat(I,cx,cy,rx,ry,seed):
    r_=np.random.default_rng(seed); H_,W_=I.shape[:2]; m_=np.zeros((H_,W_),np.float32); cv2.ellipse(m_,(cx,cy),(rx,ry),0,0,360,1.,-1)
    x0,x1,y0,y1=cx-rx-200,cx+rx+200,cy-ry-160,cy+ry+160; q=I[y0:y1,x0:x1].astype(np.float32); mm=m_[y0:y1,x0:x1]; w_=1-cv2.dilate(mm,np.ones((13,13))); hs=q.copy()
    yl=((q[:,:,2]-q[:,:,1])>8).astype(np.float32); w_=w_*(1-cv2.dilate(yl,np.ones((23,23))))*(1-ENG[y0:y1,x0:x1]); w_=w_*(q.mean(2)>np.percentile(q.mean(2)[w_>.5],25)); lo=(g(q*w_[:,:,None],24)+.01*g(q*w_[:,:,None],80))/(g(w_,24)+.01*g(w_,80)+1e-7)[:,:,None]; lo=g(lo,8)
    hi=np.zeros_like(q)
    for dy in range(cy-ry-30,cy+ry+20,34):
        for dx in range(cx-rx-40,cx+rx+20,70):
            pw,ph=130,88; sx=int(r_.integers(1816,2226-pw)); sy=int(r_.integers(1310,1406-ph)); t=I[sy:sy+ph,sx:sx+pw].astype(np.float32); t=t-g(t,14); t=t[:,::-1] if r_.integers(2) else t
            u=np.zeros((ph,pw),np.uint8); u[1:-1,1:-1]=1; f=np.clip(cv2.distanceTransform(u,2,3)/16,0,1)[:,:,None]; f=f*f*(3-2*f); X,Y=dx-x0,dy-y0; hi[Y:Y+ph,X:X+pw]=hi[Y:Y+ph,X:X+pw]*(1-f)+t*f
    a_=g(cv2.dilate(mm,np.ones((7,7))),4)[:,:,None]; I[y0:y1,x0:x1]=np.clip(q*(1-a_)+(lo+hi)*a_,0,255).astype(np.uint8)
PADS={'A':(791,267),'B':(1027,327),'C':(871,338),'D':(865,400),'E':(855,465),'F':(680,464),'G':(659,521),'H':(788,541),'I':(755,608),'J':(945,608),'K':(1057,556),'L':(1067,497)}
YER=json.load(open('/tmp/b1/yer.json')); TASI={k_:YER.get(k_) for k_ in PADS}
cv=lambda q:(int(round(1942+(q[0]-1067)/.55)),int(round(1096+(q[1]-497)/.55)))
pm=np.zeros((112,176),np.float32); cv2.ellipse(pm,(88,56),(76,43),0,0,360,1.,-1); pm=g(pm,1.6)[:,:,None]
kes={k_:I[cv(PADS[k_])[1]-56:cv(PADS[k_])[1]+56,cv(PADS[k_])[0]-88:cv(PADS[k_])[0]+88].astype(np.float32).copy() for k_ in TASI}
ENG=np.zeros(I.shape[:2],np.float32)
for q_ in PADS.values(): cv2.ellipse(ENG,cv(q_),(92,60),0,0,360,1.,-1)
for no,k_ in enumerate(TASI): cim_kapat(I,*cv(PADS[k_]),82,52,no+1)
cim_kapat(I,1953,958,48,36,9); cim_kapat(I,1466,866,50,36,21); cim_kapat(I,1018,1217,44,34,22)
for k_,y_ in TASI.items():
    if y_ is None: continue
    X,Y=y_; q=I[Y-56:Y+56,X-88:X+88].astype(np.float32); gl=np.zeros((112,176),np.float32); cv2.ellipse(gl,(92,61),(77,43),0,0,360,.45,-1); q*=1-g(gl,4)[:,:,None]
    I[Y-56:Y+56,X-88:X+88]=np.clip(q*(1-pm)+kes[k_]*pm,0,255).astype(np.uint8)
SP={'A':(1047,87),'B':(1558,216),'C':(1220,240),'D':(1206,375),'E':(1184,514),'F':(806,512),'G':(760,638),'H':(1040,682),'I':(966,828),'J':(1383,828),'K':(1624,716),'L':(1652,585)}
json.dump([[SP[k_],None if y_ is None else [round(y_[0]/.83660-684),round(y_[1]/.83660-696-25)]] for k_,y_ in TASI.items()],open('/tmp/b1/yuva.json','w'))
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
