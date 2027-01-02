# (cikti: /tmp/canlandir/yeni2.mp4 + yeni_maske.png -> canli/tablo_stage2_tam_f*)
# 2. bolum: degirmenin dumani genisletilmis resmin ustune kadar yukselsin.
# Kaynak: resmin KENDI dumani (piksel) + eldeki video. Duman, kutlesi boyunca yukari-saga akar (iki evreli akis, dongu dikissiz).
import cv2,numpy as np,sys,os,subprocess
K=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'; im=cv2.imread(K+'assets/tablo_stage2_tam_f.webp'); H,W=im.shape[:2]
cap=cv2.VideoCapture(K+'araclar/canlandir/eski/stage2_tam_f.mp4'); F=[]
while 1:
    ok,f=cap.read()
    if not ok:break
    F.append(f)
N=len(F); vh,vw=F[0].shape[:2]
YX,YY,YW,YH=[0.13405,0.14545,0.73089,0.69878]
o=vw/(YW*W)                       # video pikseli / resim pikseli
# yeni kutu: resmin en ustunden videonun altina; sagda hareket bitince biter (mesaleler x<0.76)
bx0=YX*W; bx1=0.772*W; by0=0; by1=(YY+YH)*H
nw=int(round((bx1-bx0)*o))//2*2; nh=int(round((by1-by0)*o))//2*2
taban=cv2.resize(im[int(by0):int(by1),int(bx0):int(bx1)],(nw,nh),interpolation=cv2.INTER_AREA).astype(np.float32)
oy=int(round(YY*H*o)); print('yeni',nw,nh,'video ust kenari',oy,'kare',N)
m0=cv2.imread(K+'araclar/canlandir/eski/stage2_tam_f_maske.png',-1)[...,3]
m0=cv2.resize(m0,(vw,vh)).astype(np.float32)/255
# duman kutlesi (kutu pikseli, onizleme 1500 genislikten): cokgen
s=W/1500*o; P=lambda l:np.array([[(x*W/1500-bx0)*o,y*W/1500*o] for x,y in l],np.int32)
G=np.zeros((nh,nw),np.float32)
cv2.fillPoly(G,[P([(360,205),(385,150),(425,105),(440,60),(470,-60),(800,-60),(790,60),(760,110),(735,150),(690,190),(640,235),(560,270),(470,240)])],1)
sb=cv2.GaussianBlur(G,(0,0),16); hz=np.clip((sb-.12)/.8,0,1)          # hiz kenarda sifira iner: agac/gok suruklenmez
gm=np.clip((sb-.1)/.45,0,1)                                         # gorunurluk
yy,xx=np.mgrid[0:nh,0:nw].astype(np.float32)
# akis yonu: govde egrisi (asagida dik, yukarida saga yatar)
u=np.clip(1-yy/(270*s),0,1); vx=.50+.38*u; vy=-(.95-.20*u)
T=N/2.0                           # bir evre: dongunun yarisi
hiz=54*s/24/1.0                   # onizleme pikseli/sn -> kutu pikseli/kare
rng=np.random.default_rng(7)
def gurultu(sig,t):               # zamanda donguyle ayni noktaya donen yumusak dalgalanma
    a=2*np.pi*t/N; r=0
    for (A,B,k) in gurultu.L[sig]: r=r+A*np.cos(a*k)+B*np.sin(a*k)
    return r
def alan(sig):
    q=cv2.GaussianBlur(rng.standard_normal((nh//4,nw//4)).astype(np.float32),(0,0),sig/4); q/=q.std(); return cv2.resize(q,(nw,nh),interpolation=cv2.INTER_CUBIC)
gurultu.L={'x':[(alan(34),alan(34),1),(alan(22)*.6,alan(22)*.6,2)],'y':[(alan(34),alan(34),1),(alan(22)*.6,alan(22)*.6,2)]}
# kaynak cizgisi: bunun altindaki piksel (cati, alev dibi) dumana tasinmaz; cizgide yansir
onx=(xx/o+bx0)*1500/W; L=(168+48/(1+np.exp(-(onx-505)/16)))*s
V=[]
for t in range(N):
    R=0;S=0
    for e in (0,.5):
        ta=((t/T+e)%1); w=.5-.5*np.cos(2*np.pi*ta); d=(ta-.5)*T*hiz*hz
        dx=vx*d+gurultu('x',t)*5.5*s*hz; dy=vy*d+gurultu('y',t)*5.5*s*hz
        sy=yy-dy; kay=np.where(sy>L,L-(sy-L)*.55,sy); q=np.clip((yy-L)/(30*s),0,1); q=q*q*(3-2*q); kay=yy+(kay-yy)*(1-(1-hz)*q); R=R+w*cv2.remap(taban,(xx-dx).astype(np.float32),kay.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101); S+=w
    R/=S
    # iki evrenin ust uste binmesi kontrasti dusurur: yerel ortalama cevresinde geri verilir
    Y=R@np.array([.114,.587,.299]); ort=cv2.GaussianBlur(Y,(0,0),14*s); Y2=ort+(Y-ort)*(1+.25*np.sin(np.pi*((t/T)%1)*2)**2*hz); R=R*(np.clip(Y2,2,255)/np.maximum(Y,2))[...,None]
    k=taban*(1-gm[...,None])+np.clip(R,0,255)*gm[...,None]
    # eski video: kendi maskesiyle, ust kenarinda 90 piksellik yumusak gecisle
    fv=F[t][:min(vh,nh-oy),:nw].astype(np.float32); mm=m0[:fv.shape[0],:nw].copy()
    ry=np.clip((np.arange(fv.shape[0])-6)/(88*s*1.0),0,1); ry=ry*ry*(3-2*ry); mm*=ry[:,None]
    a=k[oy:oy+fv.shape[0]]; k[oy:oy+fv.shape[0]]=a*(1-mm[...,None])+fv*mm[...,None]
    V.append(np.clip(k,0,255).astype(np.uint8))
np.save('/tmp/canlandir/kutu.npy',np.array([bx0/W,by0/H,(nw/o)/W,(nh/o)/H]))
ma=gm.copy(); a=ma[oy:oy+vh]; n_=min(vh,nh-oy); ma[oy:oy+n_]=np.maximum(ma[oy:oy+n_],m0[:n_,:nw])
cv2.imwrite('/tmp/canlandir/yeni_maske.png',np.dstack([np.full((nh//2,nw//2,3),255,np.uint8),cv2.resize((ma*255).astype(np.uint8),(nw//2,nh//2),interpolation=cv2.INTER_AREA)]))
pr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{nw}x{nh}','-r','24','-i','-','-c:v','libx264','-preset','slow','-crf','22','-pix_fmt','yuv420p','-movflags','+faststart','/tmp/canlandir/yeni2.mp4'],stdin=subprocess.PIPE)
for k in V: pr.stdin.write(k.tobytes())
pr.stdin.close(); pr.wait(); print(os.path.getsize('/tmp/canlandir/yeni2.mp4'))
Q=[cv2.resize(V[i][:int(300*s),int(60*s):int(640*s)],None,fx=1.3,fy=1.3) for i in (20,24,28,116,120,124)]
cv2.imwrite('/tmp/canlandir/yd.jpg',np.vstack([np.hstack(Q[j:j+2]) for j in (0,2,4)]))
g=[cv2.cvtColor(v[:oy,:],6).astype(int) for v in V]; d=[np.abs(g[i]-g[(i+1)%N]).mean() for i in range(N)]; print('ardisik',np.mean(d[:-1]),max(d[:-1]),'dikis',d[-1])
