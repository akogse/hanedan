import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
FT='/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Bold.ttf'
AT=cv2.imread('/tmp/th/assets/rakamlar_altin.webp',-1)[:191,:1480]
p=AT[AT[...,3]>250][:,:3].astype(np.float32); p=p[np.argsort(p@[.114,.587,.299])]; LUT=np.stack([q.mean(0) for q in np.array_split(p,256)])
rng=np.random.default_rng(3); NZ=cv2.GaussianBlur(rng.normal(size=(3000,4200)).astype(np.float32),(0,0),1.1); NZ/=NZ.std()
def kabart(m,cap):   # m: float maske 0..1, cap: buyuk harf boyu px -> BGRA
    h,w=m.shape; k=4 if cap<120 else 1; M=cv2.resize(m,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC) if k>1 else m; C=cap*k
    d=cv2.distanceTransform((M>.5).astype(np.uint8),cv2.DIST_L2,5); d=cv2.GaussianBlur(np.minimum(d,C*.1),(0,0),C*.008)
    gx=cv2.Sobel(d,cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(d,cv2.CV_32F,0,1,ksize=3)/8; n=np.sqrt(gx*gx+gy*gy+.55)
    s=(.35*gx+.95*gy+.62*.74)/n+NZ[:M.shape[0],:M.shape[1]]*.018 # isik ust soldan
    ic=M>.5; o=np.argsort(np.argsort(s[ic])); r=np.zeros_like(M); r[ic]=40+215*(o/len(o))**.8; r=cv2.GaussianBlur(r,(0,0),C*.004+.3)
    c=LUT[r.astype(int).clip(0,255)]; ke=np.clip(1-d/(C*.02),0,1)[...,None]; c=c*(1-ke*.85)+np.array([8,30,58])*ke*.85
    c=np.dstack([c,np.clip(M,0,1)*255]); return cv2.resize(c.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA).clip(0,255)
def metin(s,cap,pay=20,kal=.034,ara=.05):
    f=ImageFont.truetype(FT,1000); H=f.getbbox('H'); fs=cap/((H[3]-H[1])/1000); f=ImageFont.truetype(FT,fs); b=f.getbbox(s)
    pay+=int(cap*.1); sw=cap*kal*4; F=ImageFont.truetype(FT,fs*4); x=pay*4.; Wd=int((b[2]-b[0]+2*pay+ara*cap*len(s))*4); Hg=int((b[3]-b[1]+2*pay)*4)
    i=Image.new('L',(Wd,Hg)); D=ImageDraw.Draw(i)
    for n,c in enumerate(s):
        D.text((x-b[0]*4,(pay-b[1])*4),c,font=F,fill=255,stroke_width=int(round(sw)),stroke_fill=255); x+=F.getlength(s[n:n+2])-F.getlength(s[n+1:n+2])+ara*cap*4
    t=f.getbbox('H'); m=cv2.resize(np.array(i).astype(np.float32)/255,(Wd//4,Hg//4),interpolation=cv2.INTER_AREA)
    return m,(pay+t[3]-b[1]),fs
