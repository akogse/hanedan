# N362 adim 2 (n361/b4.py yontemi): haritanin kendi yol seridi kavisle kopru agzina; alcak frekans genisler, ince doku gerilmez
import sys,cv2
from ort import *
D=np.array([0.83,-0.55]); D/=np.linalg.norm(D)
def yay(P): return np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
def at(P,L,t): return np.stack([np.interp(t,L,P[:,0]),np.interp(t,L,P[:,1])],-1)
def norm(P):
    d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; return np.stack([-d[:,1],d[:,0]],1)
def bez(a,b,c,e,n):
    t=np.linspace(0,1,n)[:,None]; return (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*e
g_=lambda q,s:cv2.GaussianBlur(q,(0,0),s)
def ornek(I,pts): return cv2.remap(I,pts[...,0].astype(np.float32),pts[...,1].astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
yeni={}
for h,k in H.items():
    P,F,g=oku(k); M=agiz(F,g); p=f'{R}/assets/tablo_{k}_f.webp'; I=cv2.imread(p).astype(np.float32); out=I.copy(); yollar=[]; yapilan=[]
    for yol in P:
        L=yay(yol); s0=L[-1]-0.34*g; P0=at(yol,L,s0); T0=at(yol,L,s0+25)-at(yol,L,s0-25); T0/=np.linalg.norm(T0)
        C=at(yol,L,np.linspace(s0,L[-1],160)); C=cv2.GaussianBlur(np.pad(C,((24,24),(0,0)),'reflect',reflect_type='odd'),(1,49),8)[24:-24]
        E=F+D*np.linspace(0,.05*g,16)[1:,None]; yollar.append(yol)
        if any(np.linalg.norm(P0-q)<30 for q in yapilan): continue
        yapilan.append(P0)
        # kaynak serit: agizdan onceki yol, merkez renge gore duzeltilir
        src=w2i(at(yol,L,np.linspace(s0-0.22*g,s0+0.04*g,400))); nr=norm(src); off=np.arange(-150,151,3.0)
        prof=ornek(I,src[:,None]+nr[:,None]*off[None,:,None]); bg=(np.median(prof[:,:12],axis=(0,1))+np.median(prof[:,-12:],axis=(0,1)))/2
        fark=np.linalg.norm(prof-bg,axis=2).mean(0); fark-=(fark[:12].mean()+fark[-12:].mean())/2
        orta=np.abs(off)<=110; tep=fark[orta].max(); ic=orta&(fark>.45*tep); c=float(np.clip((off[ic]*fark[ic]).sum()/fark[ic].sum(),-40,40)); hw=np.ptp(off[ic])/2; hw=float(np.clip(hw,34,44))
        src=src+nr*c; nr=norm(src); v=np.linspace(-1.8,1.8,161); st=ornek(I,src[:,None]+nr[:,None]*(v*hw)[None,:,None])
        lo=cv2.GaussianBlur(st,(0,0),9,sigmaY=6); hi=st-cv2.GaussianBlur(st,(0,0),7)
        # hedef
        hed=w2i(np.vstack([C,E])); hl=yay(hed); n=int(hl[-1]); hed=at(hed,hl,np.arange(n)); hn=norm(hed)
        u=np.arange(n)/n; w=hw+(max(hw*1.4,68)-hw)*np.clip((u-.25)/.6,0,1)**1.3
        x0,y0=(hed.min(0)-170).astype(int); x1,y1=(hed.max(0)+170).astype(int); gx,gy=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1))
        best=np.full(gx.shape,1e12); U=np.zeros(gx.shape,np.float32); V=np.zeros_like(U)
        for i in range(n):
            dx=gx-hed[i,0]; dy=gy-hed[i,1]; d2=dx*dx+dy*dy; m=d2<best; best[m]=d2[m]; U[m]=i; V[m]=np.where(dx*hn[i,0]+dy*hn[i,1]<0,-1,1)[m]
        V=(V*np.sqrt(best)).astype(np.float32); U=g_(U,7); V=g_(V,2); W=w[U.astype(int)].astype(np.float32); vn=V/W
        su=np.abs(((U*1.0)%(2*398))-398).astype(np.float32)  # kaynak boyunca gidip gelme (uzama yok)
        sv=lambda q:((q+1.8)/3.6*160).astype(np.float32)
        S=cv2.remap(lo,sv(np.clip(vn*1.05,-1.8,1.8)),su,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        vf=V/hw; b=.6; tri=(np.abs(((vf+b)%(4*b))-2*b)-b).astype(np.float32); vv=np.where(np.abs(vf)<=b,vf,tri)
        S=S+cv2.remap(hi,sv(vv),su,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        rng=np.random.default_rng(7); no=g_(rng.standard_normal(gx.shape).astype(np.float32),11); no/=no.std()
        al=np.clip((1.3-np.abs(vn)+no*.09)/.5,0,1)*np.clip((np.sqrt(best)/W*-1+1.6)/.25,0,1)*np.clip(U/(.22*n),0,1); al=g_(al.astype(np.float32),2)[...,None]
        al*=np.clip((n-3-U)/25,0,1)[...,None]
        out[y0:y1,x0:x1]=out[y0:y1,x0:x1]*(1-al)+np.clip(S,0,255)*al
        print(h,'merkez kaymasi',round(float(c)),'yari gen',round(hw),'->',round(float(w[-1])))
    out=np.clip(out,0,255).astype(np.uint8); cv2.imwrite(f'{h}.webp',out,[cv2.IMWRITE_WEBP_QUALITY,82])
    yeni[k]=yollar
    x,y=w2i(F).astype(int); cv2.imwrite(f'{h}_onizle.jpg',out[y-420:y+180,x-600:x+200])
import pickle; pickle.dump(yeni,open('yeni.pkl','wb'))
