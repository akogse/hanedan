# N365: kule ayak izi (126x62) boyali yola >=10, ortme <=%10, ayak izleri degmez. Yol = resimden olculen boya seridi.
import re,json,math,random,sys,numpy as np,cv2
from PIL import Image
R='/home/user/hanedan-n336'
s=open(R+'/kaynak/oyun.js',encoding='utf-8').read()
ISL=json.load(open('bilgi.json'))
im=np.array(Image.open(R+'/assets/kule_gozcu_3.webp').convert('RGBA').resize((111,178)))[:,:,3]>120; AR=im.sum()
def blok(k):
    i=s.index(f'\n  harita_{k}: {{'); return s[i:s.index('\n  },',i)]
def veri(k):
    t=blok(k)
    P=[(int(float(a)),int(float(b))) for a,b in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',re.search(r'\n    spots: \[(.*?)\]',t,re.S)[1])]
    paths=[np.array([(float(a),float(b)) for a,b in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',q)]) for q in re.findall(r'\[b\([^\[\]]*\)\]',re.search(r'\n    paths: \[.*\],',t)[0])]
    return t,P,paths
def yol_maske(img,z,paths):
    sc=z[5]/z[3]; H,W=img.shape[:2]; m=np.zeros((H,W),np.uint8); off=np.arange(-130,131,3.0)
    for q in paths:
        q=(q-(z[1],z[2]))*sc; L=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; t=np.arange(0,L[-1],12.0)
        p=np.stack([np.interp(t,L,q[:,0]),np.interp(t,L,q[:,1])],1); d=np.gradient(p,axis=0); d/=np.hypot(*d.T)[:,None]+1e-9; nr=np.stack([-d[:,1],d[:,0]],1)
        g=(p[:,None]+nr[:,None]*off[None,:,None]).astype(np.float32)
        pr=cv2.remap(img,g[...,0],g[...,1],1,borderMode=cv2.BORDER_REFLECT)
        C=[];HW=[]
        for row in pr:
            bg=(np.median(row[:10],0)+np.median(row[-10:],0))/2; f=np.linalg.norm(row-bg,axis=1); f=np.convolve(f,np.ones(3)/3,'same'); f-=(f[:10].mean()+f[-10:].mean())/2
            ic=np.abs(off)<=75; tep=f[ic].max(); on=(f>.45*tep)&ic
            if tep<8 or not on.any(): C.append(0); HW.append(40); continue
            C.append((off[on]*f[on]).sum()/f[on].sum()); HW.append(np.ptp(off[on])/2)
        med=lambda v:np.array([np.median(v[max(0,i-6):i+7]) for i in range(len(v))])
        C=np.clip(med(np.array(C)),-45,45); HW=np.clip(med(np.array(HW)),34,60)
        p=p+nr*C[:,None]
        for (x,y),r in zip(p,HW): cv2.circle(m,(int(x),int(y)),int(r),255,-1)
    return m
def hazirla(k):
    t,P,paths=veri(k); z=ISL[k]['z']; img=np.array(Image.open(f'{R}/assets/{z[0]}.webp').convert('RGB'),np.float32); sc=z[5]/z[3]
    ym=yol_maske(img,z,paths); dt=cv2.distanceTransform(255-ym,2,5)/sc
    a=np.linspace(0,2*np.pi,48); EL=np.stack([126*np.cos(a),62*np.sin(a)],1)
    def yolpay(p):   # kaide merkezi = yuva + (0,22)
        q=((EL+(p[0],p[1]+22)-(z[1],z[2]))*sc).astype(int); return float(dt[q[:,1].clip(0,dt.shape[0]-1),q[:,0].clip(0,dt.shape[1]-1)].min())
    def yama(p):
        x,y=int((p[0]-z[1])*sc),int((p[1]+22-z[2])*sc); rx,ry=int(115*sc),int(62*sc)
        if x-rx<0 or y-ry<0 or x+rx>=img.shape[1] or y+ry>=img.shape[0]: return None
        yy,xx=np.mgrid[-ry:ry,-rx:rx]; mm=(xx/rx)**2+(yy/ry)**2<=1; q=img[y-ry:y+ry,x-rx:x+rx][mm]
        return np.r_[q.mean(0),q.std(0),np.percentile(q,97,0)-q.mean(0)]
    return t,P,paths,yolpay,yama,ym
def ortme(Q,i):
    p=Q[i]; c=np.zeros_like(im)
    for k,q in enumerate(Q):
        if k==i or (q[1],k)<(p[1],i): continue
        dx,dy=(q[0]-p[0])//2,(q[1]-p[1])//2
        if abs(dx)>=111 or dy>=178: continue
        x0,x1=max(0,dx),min(111,111+dx); c[dy:178,x0:x1]|=im[0:178-dy,x0-dx:x1-dx]
    return 100*(c&im).sum()/AR
ayrik=lambda a,b: math.hypot((a[0]-b[0])/254,(a[1]-b[1])/126)>=1
def coz(k):
    t,E,paths,yolpay,yama,_=hazirla(k); mine=ISL[k]['mine']
    N=np.vstack([a+(b-a)*np.linspace(0,1,5)[:,None] for q in paths for a,b in zip(q,q[1:])])
    yol=lambda p:float(np.hypot(*(N-p).T).min())
    Y=[v for v in (yama(p) for p in E) if v is not None]
    esik=max([min(np.linalg.norm(a-b) for j,b in enumerate(Y) if j!=n) for n,a in enumerate(Y)])
    T=re.search(r'takim: \{ acik: 1, x: ([\d.]+), y: ([\d.]+), g: ([\d.]+)',t); H=re.search(r'kahraman: \{ x: ([\d.]+), y: ([\d.]+) \}',t)
    C=re.search(r'\n    castle: b\((-?\d+), (-?\d+)\)',t)
    xs=[p[0] for p in E]; ys=[p[1] for p in E]; hi=max(330,max(yol(p) for p in E))
    def sabit(p):
        if T:
            x,y,g=map(float,T.groups())
            if x-.1*g-100<p[0]<x+g+100 and y-.9*g<p[1]<y+.15*g+55: return False
        elif C and math.hypot(p[0]-int(C[1]),p[1]-int(C[2]))<320: return False
        if H and math.hypot(p[0]-float(H[1]),2*(p[1]+22-float(H[2])))<170: return False
        if yol(p)>hi or yolpay(p)<10: return False
        v=yama(p); return v is not None and min(np.linalg.norm(v-b) for b in Y)<=esik
    aday=[(x,y) for x in range(min(xs)-200,max(xs)+201,16) for y in range(min(ys)-130,max(ys)+131,14) if sabit((x,y))]
    A=np.array(aday,float)
    eskiuygun=[int(bool(sabit(p))) for p in E]
    def dene(sira):
        Q=[None]*len(E)
        for j in sira:
            d=np.hypot(*(A-E[j]).T) if len(A) else []
            sec=[tuple(E[j])]*eskiuygun[j]+[aday[i] for i in np.argsort(d)]
            for q in sec:
                var=[x for x in Q if x is not None]
                if not all(ayrik(q,x) for x in var): continue
                L=var+[q]
                if ortme(L,len(L)-1)>10: continue
                if any(abs(x[0]-q[0])<222 and x[1]<=q[1] and q[1]-x[1]<355 and ortme(L,n)>10 for n,x in enumerate(var)): continue
                Q[j]=q; break
        sil=[j for j in range(len(E)) if Q[j] is None]
        kay=sum(math.dist(Q[j],E[j]) for j in range(len(E)) if Q[j] is not None)
        return (len(sil),kay),Q,sil
    random.seed(1); idx=list(range(len(E))); en=None
    siralar=[sorted(idx,key=lambda j:(j not in mine,E[j][1])),sorted(idx,key=lambda j:(j not in mine,-E[j][1])),sorted(idx,key=lambda j:(j not in mine,E[j][0])),sorted(idx,key=lambda j:(j not in mine,-E[j][0]))]
    for n in range(40):
        if n>=len(siralar):
            o=en[3][:]; a,b=random.sample(range(len(o)),2); o.insert(a,o.pop(b)); o.sort(key=lambda j:j not in mine)
        else: o=siralar[n]
        sk,Q,sil=dene(o)
        if en is None or sk<en[0]: en=(sk,Q,sil,o)
        if en[0][0]==0 and n>=8: break
    return E,en[1],en[2],len(aday)
if __name__=='__main__':
    try: son=json.load(open('coz.json'))
    except Exception: son={}
    for k in (sys.argv[1:] or ISL):
        if k in son: continue
        E,Q,sil,na=coz(k); K=[q for q in Q if q is not None]
        son[k]=dict(Q=K,sil=sil,E=E)
        tas=[math.dist(Q[j],E[j]) for j in range(len(E)) if Q[j] is not None]
        print(k,'yuva',len(E),'->',len(K),'kalkan',sil,'ort kayma',round(np.mean(tas)),'en cok',round(max(tas)),'aday',na,flush=True)
        json.dump(son,open('coz.json','w'))
