"""Boyali yolu enine genisletir: kenar seridi (tas/ot kiyisi) oldugu gibi disari kayar, ic kisim yolun kendi dokusuyla katlanarak dolar (gerilme yok). Kule plakasina degecek yerde yol daralir."""
import sys; sys.path.insert(0,'/tmp/h'); import cv2,numpy as np,re
from zeminler import G
def veri(k):
    g=re.sub(r'\n    yan:[^\n]*','',G['harita_'+k]); q=lambda n:int((re.search(r'\n    %s: (-?\d+)'%n,g) or [0,0])[1])
    P=re.search(r'paths: \[(.*?)\],?\n',g,re.S)[1].split('],'); ps=[np.array([(float(a),float(b)) for a,b in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',p)]) for p in P]; sp=[(float(x),float(y)) for x,y in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',re.search(r'spots: \[([^\n]*)',g)[1])]
    return q('ex'),q('ey'),q('y0'),[p for p in ps if len(p)>4],sp
def genislet(i,k,hedef=80,agiz=None,agizen=56,log=True):
    ex,ey,y0,ps,sp=veri(k); H,W=i.shape[:2]; f=W/(2304+3*ex); X0,Y0=-1.5*ex,-(y0+ey)*1.5; L=cv2.cvtColor(cv2.GaussianBlur(i,(0,0),2.2*f),cv2.COLOR_BGR2LAB).astype(np.float32); C=[];E=[];T=[]
    for p in ps:
        s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; u=np.arange(0,s[-1],6.); q=np.stack([np.interp(u,s,p[:,0]),np.interp(u,s,p[:,1])],1); d=np.gradient(cv2.GaussianBlur(q.astype(np.float32),(1,0),0,sigmaX=.1,sigmaY=4) if 0 else q,axis=0); d=np.stack([np.convolve(np.pad(d[:,z],6,'edge'),np.ones(13)/13,'valid') for z in (0,1)],1); d/=np.hypot(*d.T)[:,None]+1e-6; n=np.stack([-d[:,1],d[:,0]],1); t=np.arange(-80,81,2.); mid=np.zeros(len(q)); en=np.full(len(q),np.nan)
        for a in range(len(q)):
            xy=((q[a]+n[a]*t[:,None]-(X0,Y0))*f).astype(int)
            if (xy<0).any() or (xy[:,0]>=W).any() or (xy[:,1]>=H).any(): continue
            c=L[xy[:,1],xy[:,0]]; best=None
            o=c[abs(t)<9].mean(0); dis=np.vstack([c[t<-58],c[t>58]]).mean(0); v=dis-o; N=np.linalg.norm(v)
            if N<8: continue
            r=((c-o)@v)/(N*N); m=40; l=h=m
            while l>0 and r[l-1]<.5: l-=1
            while h<80 and r[h+1]<.5: h+=1
            if h-l<60: mid[a]=(t[l]+t[h])/2; en[a]=t[h]-t[l]+2
        ok=~np.isnan(en); w0=np.median(en[ok]); mid=np.where(ok&(abs(mid)<20),mid,0); K=np.ones(25)/25; mid=np.convolve(np.pad(mid,12,'edge'),K,'valid'); en=np.interp(np.arange(len(q)),np.where(ok)[0],en[ok]); en=np.convolve(np.pad(en,12,'edge'),K,'valid'); q=q+n*mid[:,None]
        hd=np.full(len(q),float(hedef))
        for x,y in sp:   # plaka elipsi (115x64, y+22): 8 birim pay
            r=np.hypot((q[:,0]-x)/1.,(q[:,1]-y-22)/1.); aci=np.arctan2(q[:,1]-y-22,q[:,0]-x); R=1/np.sqrt((np.cos(aci)/118)**2+(np.sin(aci)/66)**2); hd=np.minimum(hd,np.maximum(2*(r-R-6),en))
        if agiz: r=np.hypot(q[:,0]-agiz[0],q[:,1]-agiz[1]); hd=np.minimum(hd,np.maximum(agizen+.35*np.maximum(r-30,0),en*0+agizen))
        hd=np.maximum(hd,en); hd=np.minimum.reduce([np.roll(hd,z) if 0<=z else np.roll(hd,z) for z in (0,)]); hd=np.convolve(np.pad(hd,10,'edge'),np.ones(21)/21,'valid'); C.append(np.c_[q,n]); E.append(en); T.append(hd)
        if log: print(k,'yol',len(q),'bugunku en',round(float(w0)),'yeni en ort',round(float(hd.mean())),'en az',round(float(hd.min())))
    # en yakin merkez noktasi (piksel basina), dusuk cozunurlukte
    sc=3; hh,ww=H//sc,W//sc; A=np.vstack(C); en=np.r_[tuple(E)]; hd=np.r_[tuple(T)]; lab=np.full((hh,ww),-1,np.int32); pm=((A[:,:2]-(X0,Y0))*f/sc); m=np.full((hh,ww),255,np.uint8); xi=np.clip(pm.round().astype(int),0,[ww-1,hh-1]); m[xi[:,1],xi[:,0]]=0; idx=np.zeros((hh,ww),np.int32); idx[xi[:,1],xi[:,0]]=np.arange(len(A)); dst,lb=cv2.distanceTransformWithLabels(m,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); lut=np.zeros(lb.max()+1,np.int32); z=m==0; lut[lb[z]]=idx[z]; j=lut[lb]; Rm=95
    j=cv2.resize(j.astype(np.float32),(W,H),interpolation=cv2.INTER_NEAREST).astype(np.int32); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); wx=xx/f+X0; wy=yy/f+Y0; a=A[j]; dx=wx-a[...,0]; dy=wy-a[...,1]; sd=dx*a[...,2]+dy*a[...,3]; al=np.abs(sd); r=np.hypot(dx,dy); e0=cv2.GaussianBlur(en[j].astype(np.float32),(0,0),5*f)/2; e1=cv2.GaussianBlur(hd[j].astype(np.float32),(0,0),5*f)/2
    ek=e1-e0; kn=9.; dis=e1+55
    # disari: kenar seridi kayar, sonra 55 birimde sikisarak eski yerine baglanir
    u=np.clip((al-e1)/(dis-e1),0,1); src=np.where(al>=e1,al-ek*(1-u)**1.5,np.where(al>=e1-kn,al-ek,0)); ic=al<e1-kn; c0=np.maximum(e0-kn,3.); per=2*c0; tr=np.abs(((al+0)%per)-c0); src=np.where(ic,np.abs(c0-tr),src)
    akt=(r<dis)&(abs(dx*a[...,3]*-1+dy*a[...,2])<60)&(ek>.5); si=np.where(sd<0,-1.,1.); mx=xx+np.where(akt,(si*src-sd)*a[...,2]*f,0).astype(np.float32); my=yy+np.where(akt,(si*src-sd)*a[...,3]*f,0).astype(np.float32); o=cv2.remap(i,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    # ic doldurma sinirini yumusat
    b=cv2.GaussianBlur(o,(0,0),1.6*f); g=np.exp(-((al-(e1-kn))/2.2)**2)*akt; return (o*(1-g[...,None])+b*g[...,None]).clip(0,255).astype(np.uint8),(X0,Y0,f)
if __name__=='__main__':
    k,src,hed=sys.argv[1],sys.argv[2],int(sys.argv[3]); i=cv2.imread(src); F=tuple(map(float,sys.argv[4].split(','))); o,(X0,Y0,f)=genislet(i,k,hed,F); cv2.imwrite(sys.argv[5],o); p=lambda x,y:(int((x-X0)*f),int((y-Y0)*f)); a=p(-100,150);b=p(1500,1000); c=np.vstack([i[a[1]:b[1],a[0]:b[0]],o[a[1]:b[1],a[0]:b[0]]]); cv2.imwrite('/tmp/h/ky/g.jpg',cv2.resize(c,(1700,int(c.shape[0]*1700/c.shape[1]))),[1,90])
