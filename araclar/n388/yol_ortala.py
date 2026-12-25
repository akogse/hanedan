# N388: TABLO yol cizgisini boyali yolun ORTASINA oturtur. python3 yol_ortala.py [--yaz] h01t ...   (ciz: /tmp/h/yo_<h>.jpg)
import sys,json,subprocess,re,numpy as np,cv2
R='/tmp/th'; p_=R+'/kaynak/oyun.js'
js=r"""const fs=require('fs'),src=fs.readFileSync('kaynak/oyun.js','utf8'); const i=src.indexOf('var TABLO = {'), j=src.indexOf('\n};',i)+3;
const T=new Function('b','window','location','URLSearchParams',src.slice(i,j)+';return TABLO')((x,y)=>({x,y}),{}, {search:''},URLSearchParams); console.log(JSON.stringify(T))"""
RENK=next((np.array(json.loads(a[7:]),float) for a in sys.argv if a.startswith('--renk=')),None); yaz='--yaz' in sys.argv; AR=float(next((a[5:] for a in sys.argv if a.startswith('--ar=')),45)); hs=[a for a in sys.argv[1:] if a[0]=='h']
T=json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True,cwd=R).stdout); S=open(p_,'rb').read().decode()
def seyrek(P,ad):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=max(2,int(d[-1]/ad)+1); t=np.linspace(0,d[-1],n); return np.stack([np.interp(t,d,P[:,0]),np.interp(t,d,P[:,1])],1)
EL=json.load(open(R+'/araclar/n388/yol_el.json'))      # elle kaba cizilen yollar (sonra ortalanir)
for h in hs:
    k='harita_kizilay_tam' if h=='hkiz' else 'harita_stage%d_%s'%(int(h[1:3]),'tam' if h[3]=='t' else 'donus'); t=T[k]; k2=2304/t['sw']; ex=t.get('ex',0)*k2; ey=t.get('ey',0)*k2; eyb=t.get('eyb'); eyb=ey if eyb is None else eyb*k2
    W=2304+2*ex; H=t['sh']*k2+ey+eyb; X0=-ex; Y0=-t['y0']*k2-ey; ad=[q['img'] for q in t.get('genis_parcalar') or []] or [t['img']]; im=np.hstack([cv2.imread(f'{R}/assets/{a}.webp') for a in ad]); z=.5
    im=cv2.resize(im,(int(W*z),int(H*z)),interpolation=3); L=cv2.GaussianBlur(cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32),(0,0),3.5)
    Y=[]; O=cv2.resize(im,None,fx=1,fy=1)
    PP=[np.array([(q['x'],q['y']) for q in p],float) for p in t['paths']]; 
    for j,P in enumerate(PP):       # kopuk yol: uzun duz sicrama varsa obur yolun ustunden tamamla
        g=np.hypot(*np.diff(P,axis=0).T); i=int(g.argmax())
        if g[i]>400 and len(PP)>1: A=PP[1-j]; PP[j]=np.vstack([P[:i+1],A[np.hypot(*(A-P[i]).T).argmin()+1:]]); print(h,'kopuk yol tamamlandi',j,round(float(g[i])))
    if h in EL: 
        for j,q in EL[h].items(): PP[int(j)]=np.array(q,float)
    PP0=[p.copy() for p in PP]
    def gecis(PP,HW,AR):
        V=[]
        kay=np.arange(-AR,AR+1,3.); yan=np.arange(-AR-90,AR+91,3.)
        for P in PP:
            Q=seyrek(P,12); T_=np.gradient(cv2.blur(Q,(1,9),borderType=cv2.BORDER_REPLICATE),axis=0); T_/=np.hypot(*T_.T)[:,None]+1e-9; N=np.stack([-T_[:,1],T_[:,0]],1)
            X=Q[:,None]+N[:,None]*yan[None,:,None]; mx=((X[:,:,0]-X0)*z).astype(np.float32); my=((X[:,:,1]-Y0)*z).astype(np.float32); pr=cv2.remap(L,mx,my,1,borderMode=cv2.BORDER_REPLICATE); V.append((Q,N,pr,T_,mx,my))
        def cek(pr,s): i=lambda a,b:(yan>=s+a)&(yan<=s+b); return pr[:,i(-HW,HW)].mean(1),(pr[:,i(-HW-32,-HW-9)].mean(1)+pr[:,i(HW+9,HW+32)].mean(1))/2,pr[:,i(-HW-32,-HW-9)].mean(1),pr[:,i(HW+9,HW+32)].mean(1)
        # renk yonu: bir kac tur
        w=None; sk=[np.zeros(len(v[0])) for v in V]
        for tur in range(4):
            F=[]
            for (Q,N,pr,_,mx,my),s0 in zip(V,sk):
                for a in np.unique(np.round(s0/3)*3):
                    m=np.round(s0/3)*3==a; c,f,_1,_2=cek(pr[m],a); F.append(c-f)
            F=np.concatenate(F); w=np.median(F,0); w=w/(np.linalg.norm(w)+1e-6)
            if RENK is not None: w=RENK
            yeni=[]
            for Q,N,pr,_,mx,my in V:
                sc=np.stack([np.minimum((lambda q:(q[0]-q[2])@w)(cek(pr,s)),(lambda q:(q[0]-q[3])@w)(cek(pr,s)))*.5+(lambda q:(q[0]-q[1])@w)(cek(pr,s))*.5 for s in kay],1); sc=np.clip(sc/(np.percentile(sc.max(1),60)+1e-3),-1,1.6)*14; n,m=sc.shape
                D=np.full((n,m),-1e9); B=np.zeros((n,m),int); D[0]=sc[0]; gec=-(np.abs(kay[:,None]-kay[None])/3)**2*1.2
                for i in range(1,n): q=D[i-1][None]+gec; B[i]=q.argmax(1); D[i]=q.max(1)+sc[i]
                j=int(D[-1].argmax()); yol=[j]
                for i in range(n-1,0,-1): j=B[i,j]; yol.append(j)
                yeni.append(kay[np.array(yol[::-1])])
            sk=yeni
        return V,sk,w,float(np.mean([D.max()/len(D)]))
    def uygula(V,sk):
        o=[]
        for (Q,N,pr,T_,mx,my),s in zip(V,sk):
            g=cv2.GaussianBlur(np.pad(s,30,mode='edge')[None].astype(np.float32),(0,0),4)[0][30:-30]; kal=np.arange(len(Q))[::-1]*12.; g=g*np.clip((kal-70)/110,0,1); o.append(Q+N*g[:,None])
        return o
    def guc(V,HW):
        q=[]
        for Q,N,pr,_,mx,my in V:
            yan=(np.arange(pr.shape[1])-pr.shape[1]//2)*3.
            f=lambda a,b:pr[:,(yan>=a)&(yan<=b)].mean(1); q.append(np.minimum(np.linalg.norm(f(-HW,HW)-f(-HW-32,-HW-9),axis=1),np.linalg.norm(f(-HW,HW)-f(HW+9,HW+32),axis=1)))
        return float(np.median(np.concatenate(q)))
    yan=np.arange(-AR-90,AR+91,3.); en=None
    for HW in (18,26,34,42):
        P_=PP0
        for ar in (AR,30,18): V,sk,w,_=gecis(P_,HW,ar); P_=uygula(V,sk)
        V,_,w,_=gecis(P_,HW,18); v=guc(V,HW)*HW**.5
        if en is None or v>en[0]: en=(v,HW,P_,w)
    _,HW,YP,w=en; sk=[]
    yn=[]
    for P,Q2 in zip(PP0,YP):
        yn.append(Q2); a=((P-(X0,Y0))*z).astype(np.int32); b=((Q2-(X0,Y0))*z).astype(np.int32); cv2.polylines(O,[a],False,(255,0,255),1); cv2.polylines(O,[b],False,(0,255,255),2)
    # birlesen yollar: ikinci yol birinciye yaklasinca onun ustunden gider
    for j in range(1,len(yn)):
        A=yn[0]; B_=yn[j]; d=np.hypot(B_[:,None,0]-A[None,:,0],B_[:,None,1]-A[None,:,1]); m=d.min(1)<16; i=len(B_)-1
        while i>0 and m[i]: i-=1
        if i<len(B_)-3: a0=d[i+1].argmin(); yn[j]=np.concatenate([B_[:i+1],A[a0:]])
    print(h,'renk',np.round(w,2),'yari en',HW,'kayma',[round(float(np.abs(np.hypot(*(a-b[np.hypot(a[:,None,0]-b[None,:,0],a[:,None,1]-b[None,:,1]).argmin(1)]).T)).max())) for a,b in zip(yn,[seyrek(p,3) for p in PP0])])
    if yaz:
        i=S.index(f'{k}: {{',S.index('var TABLO = {')); a=S.index('paths: [[',i)+9; b=S.index(']]',a); S=S[:a]+'], ['.join(', '.join('b(%d, %d)'%tuple(np.round(q)) for q in np.vstack([seyrek(y,24)])) for y in yn)+S[b:]
    c=t['castle']; al=np.concatenate(PP); q0=((al.min(0)-(X0,Y0)-60)*z).astype(int).clip(0); q1=((np.maximum(al.max(0),0)-(X0,Y0)+120)*z).astype(int); O=O[q0[1]:q1[1],q0[0]:q1[0]]; O=cv2.resize(O,(960,round(960*O.shape[0]/O.shape[1])),interpolation=3 if O.shape[1]>960 else 2); cv2.putText(O,h,(8,40),0,1.1,(0,0,255),3); cv2.imwrite(f'/tmp/h/yo_{h}.jpg',O,[1,86])
if yaz: open(p_,'wb').write(S.encode())
