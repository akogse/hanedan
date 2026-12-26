"""Boyali yolu genisletir: yolun kendi dokusu iki yonde ESIT buyutulur (gerilme yok), ortusen parcalar yumusak karisir, kiyisi dogal ot kenariyla zemine baglanir."""
import sys; sys.path.insert(0,'/tmp/h'); import cv2,numpy as np
from genislet import veri
def olc(L,q,n,X0,Y0,f):
    t=np.arange(-80,81,2.); H,W=L.shape[:2]; mid=np.zeros(len(q)); en=np.full(len(q),np.nan)
    for a in range(len(q)):
        xy=((q[a]+n[a]*t[:,None]-(X0,Y0))*f).astype(int)
        if (xy<0).any() or (xy[:,0]>=W).any() or (xy[:,1]>=H).any(): continue
        c=L[xy[:,1],xy[:,0]]; o=c[abs(t)<9].mean(0); v=np.vstack([c[t<-58],c[t>58]]).mean(0)-o; N=np.linalg.norm(v)
        if N<8: continue
        r=((c-o)@v)/(N*N); l=h=40
        while l>0 and r[l-1]<.5: l-=1
        while h<80 and r[h+1]<.5: h+=1
        if h-l<45: mid[a]=(t[l]+t[h])/2; en[a]=t[h]-t[l]+2
    return mid,en
def gen(i,k,hedef,agiz,agizen,seed=5):
    ex,ey,y0,ps,sp=veri(k); H,W=i.shape[:2]; f=W/(2304+3*ex); X0,Y0=-1.5*ex,-(y0+ey)*1.5; L=cv2.cvtColor(cv2.GaussianBlur(i,(0,0),2.2*f),cv2.COLOR_BGR2LAB).astype(np.float32); K=np.ones(31)/31; sm=lambda v:np.convolve(np.pad(v,15,'edge'),K,'valid')
    rg=np.random.default_rng(seed); n1=cv2.GaussianBlur(rg.standard_normal((H//2,W//2)).astype(np.float32),(0,0),7*f/2); n1=cv2.resize(n1/n1.std(),(W,H)); top=np.zeros((H,W,3),np.float32); wt=np.zeros((H,W),np.float32); alf=np.zeros((H,W),np.float32); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    for p in ps:
        s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; u=np.arange(0,s[-1],3.); q=np.stack([sm(np.interp(u,s,p[:,z])) for z in (0,1)],1); d=np.gradient(q,axis=0); d=np.stack([sm(d[:,z]) for z in (0,1)],1); d/=np.hypot(*d.T)[:,None]+1e-6; n=np.stack([-d[:,1],d[:,0]],1); mid,en=olc(L,q,n,X0,Y0,f); ok=~np.isnan(en); w0=float(np.median(en[ok])); q=q+n*sm(np.where(ok&(abs(mid)<16),mid,0))[:,None]
        hd=np.full(len(q),float(max(hedef,w0)))
        for x,y in sp: r=np.hypot(q[:,0]-x,q[:,1]-y-22); ac=np.arctan2(q[:,1]-y-22,q[:,0]-x); R=1/np.sqrt((np.cos(ac)/118)**2+(np.sin(ac)/66)**2); hd=np.minimum(hd,np.maximum(2*(r-R-7),w0))
        r=np.hypot(q[:,0]-agiz[0],q[:,1]-agiz[1]); hd=np.minimum(hd,np.maximum(agizen+.3*np.maximum(r-40,0),min(w0,agizen))); hd=sm(hd); print(k,'bugun',round(w0),'yeni',round(float(np.median(hd))),'en az',round(float(hd.min())))
        pm=np.clip(((q-(X0,Y0))*f).round().astype(int),0,[W-1,H-1]); m=np.full((H,W),255,np.uint8); m[pm[:,1],pm[:,0]]=0; ix=np.zeros((H,W),np.int32); ix[pm[:,1],pm[:,0]]=np.arange(len(q)); _,lb=cv2.distanceTransformWithLabels(m,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); lut=np.zeros(lb.max()+1,np.int32); lut[lb[m==0]]=ix[m==0]; j=lut[lb]
        ys,xs=np.where(cv2.dilate((m==0).astype(np.uint8),np.ones((int(130*f),)*2,np.uint8))>0); jj=j[ys,xs]; wx=xs/f+X0; wy=ys/f+Y0; dx=wx-q[jj,0]; dy=wy-q[jj,1]; sd=dx*n[jj,0]+dy*n[jj,1]; bo=dx*d[jj,0]+dy*d[jj,1]; S=u[jj]+bo; e1=hd[jj]/2; e0=w0/2; k1=e1/e0; col=0; ww=0; B=150.
        for of in (0,.5):
            z=np.floor(S/B+of); c=(z+.5-of)*B; w=np.cos(np.pi*(S-c)/B)**2; c2=np.clip(c+rg.uniform(-25,25,int(z.max())+3)[z.astype(int)+1],60,u[-1]-60); sr=np.clip(c2+(S-c)/k1,0,u[-1]-1); a=np.clip((sr/3).astype(int),0,len(q)-1); fr=sr-u[a]; cr=sd/k1; px=q[a,0]+d[a,0]*fr+n[a,0]*cr; py=q[a,1]+d[a,1]*fr+n[a,1]*cr
            mpx=((px-X0)*f).astype(np.float32); mpy=((py-Y0)*f).astype(np.float32); ek=(-len(mpx))%1000; g=cv2.remap(i,np.pad(mpx,(0,ek)).reshape(-1,1000),np.pad(mpy,(0,ek)).reshape(-1,1000),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).reshape(-1,3)[:len(mpx)].astype(np.float32); col=col+g*w[:,None]; ww=ww+w
        col/=ww[:,None]+1e-6; al=np.abs(sd); A=np.clip((e1+1+2.2*n1[ys,xs]-al)/7,0,1); A=A*A*(3-2*A)*np.clip((40-np.where((jj<4)|(jj>len(q)-5),np.abs(bo),0))/30,0,1); pr=(np.clip(1-al/(e1+8),0,1)**2+1e-3)*A; top[ys,xs]+=col*pr[:,None]; wt[ys,xs]+=pr; alf[ys,xs]=np.maximum(alf[ys,xs],A)
    c=top/np.maximum(wt,1e-6)[...,None]; dt=c-cv2.GaussianBlur(c,(0,0),1.6*f); c=c+dt*.9; a=alf[...,None]; return (i*(1-a)+c*a).clip(0,255).astype(np.uint8),(X0,Y0,f)
if __name__=='__main__':
    k,src,hed=sys.argv[1],sys.argv[2],int(sys.argv[3]); i=cv2.imread(src); F=tuple(map(float,sys.argv[4].split(','))); o,(X0,Y0,f)=gen(i,k,hed,F,52); cv2.imwrite(sys.argv[5],o); p=lambda x,y:(max(0,int((x-X0)*f)),max(0,int((y-Y0)*f))); a=p(-100,150);b=p(1500,1000); c=np.vstack([i[a[1]:b[1],a[0]:b[0]],o[a[1]:b[1],a[0]:b[0]]]); cv2.imwrite('/tmp/h/ky/g.jpg',cv2.resize(c,(1700,int(c.shape[0]*1700/c.shape[1]))),[1,90])
