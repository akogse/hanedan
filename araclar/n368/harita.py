# tek harita: python3 harita.py <cfg.py>  -> cik/<ad>/ (zemin, on katman, yol, yuva)
import cv2,numpy as np,json,sys,os
from PIL import Image
R='/home/claude/hanedan/'; K=2; Wp_,Hp_=1536*K,1024*K
C={}; exec(open(sys.argv[1]).read(),C); ad=C['AD']; O=f'/tmp/h/cik/{ad}/'; os.makedirs(O,exist_ok=True)
rng=np.random.default_rng(4); g=lambda v,z:cv2.GaussianBlur(v,(0,0),z)
D=json.load(open('/tmp/p6/d.json'))[C['KEY']]; z=D['z']; x0,y0=D['x0'],D['y0']; w2c=lambda x,y:((x-x0)*z,(y-y0)*z)
I=cv2.imread(f'/tmp/p6/{C["KEY"]}.png')[:1024] if not C.get('KAYNAK') else cv2.imread(C['KAYNAK'])
I=cv2.resize(I,(Wp_,Hp_),interpolation=cv2.INTER_CUBIC)
# kale takimi tuvali
def takim(hv):
    e='_'+hv if hv else ''; T=Image.new('RGBA',(1536,1024)); ac=lambda f:Image.open(R+f'assets/{f}{e}.webp').convert('RGBA'); kb='/tmp/b1/kale_buyuk.webp' if not hv else f'/tmp/h/kale_buyuk_{hv}.webp'
    T.alpha_composite(ac('avlu_arka'),(284,368)); k=(Image.open(kb).convert('RGBA') if kb else ac('kale_buyuk')).resize((912,912),1); T.alpha_composite(k,(262,14)); T.alpha_composite(ac('avlu_dir'),(308,640)); T.alpha_composite(ac('avlu_on'),(492,620)); return T
Fw,G=C['F'],C['G']; s=G*z*K/912; Fc=w2c(*Fw); ox,oy=round(Fc[0]*K-367.2*s),round(Fc[1]*K-847.4*s)
c=np.array(takim(C['HAVA']).resize((round(1536*s),round(1024*s)),1)); k=np.zeros((Hp_,Wp_,4),np.uint8); h,w=c.shape[:2]; sy=max(0,-oy); h2=min(h,Hp_-oy); w2=min(w,Wp_-ox); k[max(oy,0):oy+h2,ox:ox+w2]=c[sy:h2,:w2]; A=k[:,:,3]; KR=k[:,:,2::-1].astype(np.float32)
poly=lambda P,m,v:cv2.fillPoly(m,[(np.array(P)*K).astype(np.int32)],v)
DS=C.get('DIS'); KI=None
if DS: KI=cv2.resize(cv2.imread(DS[0])[:1024],(Wp_,Hp_),interpolation=cv2.INTER_CUBIC); C['CAYIR']=DS[1]
KG=DS[2] if DS else 1.0; KY=C['CAYIR']; CK=C.get('YAMA',KY)
def cim_kapat(I,cx,cy,rx,ry,seed,ENG=None):
    r_=np.random.default_rng(seed); m_=np.zeros(I.shape[:2],np.float32); cv2.ellipse(m_,(cx,cy),(rx,ry),0,0,360,1.,-1)
    X0,X1,Y0,Y1=max(cx-rx-200,0),min(cx+rx+200,Wp_),max(cy-ry-160,0),min(cy+ry+160,Hp_); q=I[Y0:Y1,X0:X1].astype(np.float32); mm=m_[Y0:Y1,X0:X1]; w_=1-cv2.dilate(mm,np.ones((13,13)))
    yl=((q[:,:,2]-q[:,:,1])>C.get('YOLRG',8)).astype(np.float32); yl_=g(cv2.dilate(cv2.morphologyEx(yl,2,np.ones((9,9))),np.ones((9,9))),4); w_*=1-cv2.dilate(yl,np.ones((23,23)))
    if ENG is not None: w_*=1-ENG[Y0:Y1,X0:X1]
    if (w_>.5).sum()>50: w_=w_*(q.mean(2)>np.percentile(q.mean(2)[w_>.5],25))
    w_=w_.astype(np.float32); lo=(g(q*w_[:,:,None],24)+.01*g(q*w_[:,:,None],80))/(g(w_,24)+.01*g(w_,80)+1e-7)[:,:,None]; lo=g(lo,8); hi=np.zeros_like(q); H_,W_=q.shape[:2]
    for dy in range(cy-ry-30,cy+ry+20,34):
        for dx in range(cx-rx-40,cx+rx+20,70):
            a,b,ww,hh=CK[int(r_.integers(len(CK)))]; pw,ph=min(130,ww*K-2),min(88,hh*K-2); sx=int(r_.integers(a*K,(a+ww)*K-pw)); sy_=int(r_.integers(b*K,(b+hh)*K-ph)); t=KI[sy_:sy_+ph,sx:sx+pw].astype(np.float32); t=(t-g(t,14))*(C.get('YAMAG',1.15) if DS else 1.0); t=t[:,::-1] if r_.integers(2) else t
            u=np.zeros((ph,pw),np.uint8); u[1:-1,1:-1]=1; f=np.clip(cv2.distanceTransform(u,2,3)/16,0,1); f=(f*f*(3-2*f))[:,:,None]; X,Y=dx-X0,dy-Y0
            if X<0 or Y<0 or X+pw>W_ or Y+ph>H_: continue
            hi[Y:Y+ph,X:X+pw]=hi[Y:Y+ph,X:X+pw]*(1-f)+t*f
    nq=g(r_.normal(size=mm.shape).astype(np.float32),9); nq/=nq.std(); di=cv2.distanceTransform((mm<.5).astype(np.uint8),2,5); a_=g(np.clip((14+nq*7-di)/9,0,1).astype(np.float32)*(di<34),2.5); a_=np.maximum(a_,g(cv2.dilate(mm,np.ones((7,7))),3)); a_=(a_ if ENG is None else a_*(1-np.clip(yl_,0,1)*np.clip((di-3)/9,0,1)))[:,:,None]; I[Y0:Y1,X0:X1]=np.clip(q*(1-a_)+(lo+hi)*a_,0,255).astype(np.uint8)
ICIM=I.copy(); KI=ICIM if KI is None else KI; cv=lambda q:(int(round(q[0]*K)),int(round(q[1]*K)))
# yuvalar
PADS,YENI=C['PADS'],C['YENI']; RP=C.get('PAD_R',(76,44)); pm=np.zeros((176,268),np.float32); cv2.ellipse(pm,(134,88),RP,0,0,360,1.,-1); pm=g(pm,1.4)[:,:,None]
kes_=lambda q:I[cv(q)[1]-88:cv(q)[1]+88,cv(q)[0]-134:cv(q)[0]+134].astype(np.float32).copy()
ORN=kes_(PADS[C['ORNEK']]); ENG=np.zeros(I.shape[:2],np.float32)
for q in PADS.values(): cv2.ellipse(ENG,cv(q),(RP[0]+16,RP[1]+16),0,0,360,1.,-1)
for no,q in enumerate(PADS.values()): cim_kapat(I,*cv(q),RP[0]+8,RP[1]+9,no+1,ENG)
for no,(x,y,a,b) in enumerate(C.get('SIL',[])): cim_kapat(I,x*K,y*K,a*K,b*K,50+no,ENG)
I0=I.copy()
# degisecek cayir maskesi
base=np.zeros((Hp_,Wp_),np.uint8); base[A>60]=255; base[:int(oy+430*s)]=0; m=cv2.dilate(base,cv2.getStructuringElement(2,(110*K,86*K))); m[:int(oy+C.get('UST',400)*s)]=0
for P in C['KAPAT']: poly(P,m,255)
for P in C.get('KORU',[]): poly(P,m,0)
nz=lambda z_:(lambda q:q/q.std())(g(rng.normal(size=(Hp_,Wp_)).astype(np.float32),z_))
n=nz(14*K); sd=cv2.distanceTransform(m,2,5)-cv2.distanceTransform(255-m,2,5); M=np.clip((sd+n*9*K)/(12*K)+.5,0,1); M=g(M.astype(np.float32),3*K)[:,:,None]
rx_,ry_,rw_,rh_=C['TON']; ref=ICIM[ry_*K:(ry_+rh_)*K,rx_*K:(rx_+rw_)*K].reshape(-1,3).mean(0); ref=np.array(C['TONBGR'],np.float32) if 'TONBGR' in C else ref; print('ton',ref.round()); yy,xx=np.mgrid[0:Hp_,0:Wp_].astype(np.float32); L=1.05-np.clip(xx/K-1000,0,None)/536*C.get('SOL',.28)-(np.abs(yy/K-560)/300)*.10; TON=ref[None,None]*L[:,:,None]
hiT=np.zeros((Hp_,Wp_,3),np.float32)
for it in range(1900):
    a,b,w,h=KY[int(rng.integers(len(KY)))]; pw=int(rng.integers(50,min(w,120)+1))*K; ph=min(h,46)*K; sx=int(rng.integers(a*K,(a+w)*K-pw+1)); sy=int(rng.integers(b*K,(b+h)*K-ph+1)); dx=int(rng.integers(C.get('GX0',900)*K,min(Wp_-20*K,(C.get('GX0',900)+700)*K))); dy=int(rng.integers(C.get('CUST',320)*K,760*K))
    q=KI[sy:sy+ph,sx:sx+pw].astype(np.float32); q=(q-g(q,22))*KG; q=q[:,::-1] if rng.integers(2) else q; e=min(pw,Wp_-dx); q=q[:,:e]; u=np.zeros((ph,pw),np.uint8); u[2:-2,2:-2]=1; f=np.clip(cv2.distanceTransform(u,2,3)/(9*K),0,1)[:,:e]; f=(f*f*(3-2*f))[:,:,None]; hiT[dy:dy+ph,dx:dx+e]=hiT[dy:dy+ph,dx:dx+e]*(1-f)+q*f
gr=np.clip(TON*(1+.06*nz(30*K)[:,:,None])+hiT,0,255)
# cayir tonu sinirda haritanin kendi rengine yaklasir
SC=8; kc=lambda q:cv2.resize(q,(Wp_//SC,Hp_//SC),interpolation=cv2.INTER_AREA); i0=kc(I0.astype(np.float32)); wm=1-kc(M[:,:,0]); yr=(kc(I0[:,:,2].astype(np.float32)-I0[:,:,1])>C.get('YOLRG',8)).astype(np.float32); en=kc((I0.max(2)>C.get('PARLAK',150)).astype(np.float32))
wm=np.where(wm>.98,1.,0.)*(1-cv2.dilate(yr,np.ones((5,5))))*(en<.02)
tx0,ty0,tx1,ty1=C.get('TONKUTU',(880,345,1536,720)); q=np.zeros_like(wm); q[ty0*K//SC:ty1*K//SC,tx0*K//SC:tx1*K//SC]=1; wm=(wm*q).astype(np.float32); s_=26*K/SC
i0l=(g(i0*wm[:,:,None],s_)+1e-3*g(i0*wm[:,:,None],s_*4))/(g(wm,s_)+1e-3*g(wm,s_*4)+1e-8)[:,:,None]; grl=g(kc(gr),s_)
ds=cv2.distanceTransform((kc(M[:,:,0])>.3).astype(np.uint8),2,5); xs=np.arange(Wp_//SC)[None]*SC/K; ys=np.arange(Hp_//SC)[:,None]*SC/K
wt=np.exp(-ds*SC/K/75)*np.clip((C.get('TONX',1230)-xs)/120,0,1)*np.clip((ys-ty0)/50,0,1); wt=g(wt.astype(np.float32),3); gr=np.clip(gr+cv2.resize((i0l-grl).astype(np.float32)*wt[:,:,None],(Wp_,Hp_),interpolation=cv2.INTER_CUBIC),0,255)
out=I0.astype(np.float32)*(1-M)+gr*M
if C.get('KIYI'): kb_=np.clip(4*M*(1-M),0,1)**.7*C['KIYI']*np.clip(np.abs(g(I0.astype(np.float32).mean(2),20)-g(gr.mean(2),20))/6,.5,1)[:,:,None]; out*=1-kb_
# yol
P0=np.array([w2c(x,y) for x,y in D['paths'][0]]); rg=g(I0[:,:,2].astype(np.float32)-I0[:,:,1],2*K)
def merkez(P):
    d=np.gradient(P,axis=0); d/=np.hypot(*d.T)[:,None]; nr=np.stack([-d[:,1],d[:,0]],1); o=np.linspace(-16,16,65)
    G_=np.stack([cv2.remap(rg,((P+nr*v)[:,0]*K).astype(np.float32)[None],((P+nr*v)[:,1]*K).astype(np.float32)[None],1)[0] for v in o],1); w=np.clip(G_-C.get('YOLESIK',4),0,None)+1e-3; c_=(w*o).sum(1)/w.sum(1); c_=np.convolve(np.pad(c_,12,'edge'),np.ones(25)/25,'valid'); return P+nr*c_[:,None]
e=int(np.hypot(*(P0-np.array(C['YOLKES'])).T).argmin()); Pm=merkez(P0[:e+1]); print('yol kes',P0[e].round(),Pm[-1].round(1))
def esit(P,n_): L_=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.linspace(0,L_[-1],n_); return np.stack([np.interp(t,L_,P[:,0]),np.interp(t,L_,P[:,1])],1),L_[-1]
T_=Pm[-1]-Pm[-6]; T_/=np.hypot(*T_); b3=np.array(Fc)+np.array(C.get('AGIZ',(9.6,-1))); b2=np.array(Fc)+np.array(C.get('AGIZ2',(-15,49))); b0,b1=Pm[-1],Pm[-1]+T_*C.get('KOL',45); t=np.linspace(0,1,240)[:,None]; cl=(1-t)**3*b0+3*(1-t)**2*t*b1+3*(1-t)*t*t*b2+t**3*b3
NU=int(170*K); cl,LL=esit(cl,NU); json.dump([[float(a/z+x0),float(b/z+y0)] for a,b in cl[::12]],open(O+'yolson.json','w'))
SP,SL=esit(Pm,3000); u0,u1=C.get('SERIT',(.45,.95)); idx=np.linspace(2999*u1,2999*u0,NU) if False else np.linspace(2998-(LL/SL)*2999-C.get('SERITKAY',150),2999-C.get('SERITKAY',150),NU).clip(0,2999); SR_=np.stack([np.interp(idx,np.arange(3000),SP[:,0]),np.interp(idx,np.arange(3000),SP[:,1])],1)[::-1]
nrm=lambda P:(lambda d:np.stack([-d[:,1],d[:,0]],1)/np.hypot(*d.T)[:,None])(np.gradient(P,axis=0)); NV=121; v=np.linspace(-1.5,1.5,NV); hw0=C.get('YARIEN',13.); wd=hw0+(C.get('AGIZEN',33)*G/1050-hw0)*np.clip((np.linspace(0,1,NU)-.35)/.65,0,1)**1.3
sn=-nrm(SR_); q=SR_[None]+sn[None]*(v*hw0)[:,None,None]; strip=cv2.remap(I0,(q[:,:,0]*K).astype(np.float32),(q[:,:,1]*K).astype(np.float32),2); cn=nrm(cl)
bx0,bx1,by0,by1=int(cl[:,0].min()-60)*K,int(cl[:,0].max()+60)*K,int(cl[:,1].min()-50)*K,int(cl[:,1].max()+60)*K; gy,gx=np.mgrid[by0:by1,bx0:bx1].astype(np.float32)/K; best=np.full(gx.shape,1e9,np.float32); U=np.zeros_like(gx); V=np.zeros_like(gx)
for t in range(0,NU,2):
    dx=gx-cl[t,0]; dy=gy-cl[t,1]; d2=dx*dx+dy*dy; w=d2<best; best[w]=d2[w]; U[w]=t; V[w]=((dx*cn[t,0]+dy*cn[t,1])/wd[t])[w]
U=g(U,2); st=strip.astype(np.float32); slo=cv2.GaussianBlur(st,(0,0),6*K,sigmaY=5); shi=st-cv2.GaussianBlur(st,(0,0),5*K); S_=cv2.remap(slo,U,((V.clip(-1,1)*C.get('BANTL',.8)+1.5)/3*(NV-1)).astype(np.float32),1); Wq=wd[U.astype(int)]; vn=V*Wq/hw0; tr=lambda q,b:np.abs(((q+b)%(4*b))-2*b)-b; S_=S_+cv2.remap(shi,U,((tr(vn,C.get('BANT',.72)).astype(np.float32)+1.5)/3*(NV-1)).astype(np.float32),1)*1.15
al=np.clip((1.12-np.abs(V)+n[by0:by1,bx0:bx1]*.05)/.28,0,1)*np.clip((1.45-np.sqrt(best)/Wq)/.2,0,1)*np.clip((U-4*K)/(46*K),0,1); al=g(al,1.2)[:,:,None]*(0. if C.get('YOLYOK') else 1.)
bb=np.zeros((Hp_,Wp_),np.float32); cx_,cy_=Pm[-1]; Q=Pm[max(0,len(Pm)-60):]; cv2.polylines(bb,[(Q*K).astype(np.int32)],False,1.,int(hw0*2*K+18*K)); bb[:, int((cx_+4)*K):]=0; E0=g(bb,5*K)[:,:,None]; out=out*(1-E0)+I0.astype(np.float32)*E0
out[by0:by1,bx0:bx1]=out[by0:by1,bx0:bx1]*(1-al)+S_*al; Rr=np.zeros((Hp_,Wp_,1),np.float32); Rr[by0:by1,bx0:bx1]=al
# yeni yuvalar
for a_,q in YENI.items():
    X,Y=cv(q); d=out[Y-88:Y+88,X-134:X+134]; gl=np.zeros((176,268),np.float32); cv2.ellipse(gl,(138,93),(RP[0]+1,RP[1]),0,0,360,.45,-1); d=d*(1-g(gl,4)[:,:,None]); P=ORN[:,::-1] if (hash(a_)%2) else ORN; out[Y-88:Y+88,X-134:X+134]=d*(1-pm)+P*pm
# golge
fo=(A>60).astype(np.float32); fo[:max(0,int(oy+560*s))]=0; dt=cv2.distanceTransform((fo<.5).astype(np.uint8),2,5).astype(np.float32)/K; q=g(dt,5*K); gX=cv2.Sobel(q,5,1,0); gY=cv2.Sobel(q,5,0,1); nn=np.hypot(gX,gY)+1e-4; yon=g(np.clip(((gX*.45+gY*.89)/nn-.12)/.45,0,1).astype(np.float32),4*K); sh=(np.maximum(np.exp(-(dt/3.5)**2)*.5,np.exp(-(dt/13)**2)*.34)*yon)[:,:,None]*(1-.55*Rr); out=np.clip(out*(1-sh),0,255)
cv2.imwrite(O+'zemin.png',out.astype(np.uint8)); a=(A/255.).astype(np.float32)[:,:,None]
# sur dibi otu (on katman)
al8=A>60; bt=np.where(al8.any(0),(Hp_-1)-al8[::-1].argmax(0),-1); ln=[(x,int(bt[x])) for x in range(Wp_) if bt[x]>oy+640*s and not(ox+300*s<=x<=ox+445*s) and bt[x]<oy+h2-6]+[(x,int(bt[x])) for x in range(int(ox+284*s),int(ox+300*s)) if bt[x]>0]
kb,kr=k[:,:,2].astype(int),k[:,:,0].astype(int); BE=C.get('BAYRAK',30); ban=((kb>kr+BE)&al8).astype(np.uint8); ban=cv2.morphologyEx(cv2.morphologyEx(ban,2,np.ones((7,7))),3,np.ones((41,41))); ban=g(cv2.dilate(ban,np.ones((21,21))).astype(np.float32),1.5)
if C['HAVA'] in('gece','kis'): ban*=0; yb=[(x,w) for x,w in ((628,92),(800,92),(986,80),(1130,80))]; [ban.__setitem__((slice(None),slice(int(ox+a*s),int(ox+(a+b)*s))),1.) for a,b in yb]
OC=np.zeros((Hp_,Wp_,3),np.float32); OA=np.zeros((Hp_,Wp_),np.float32)
def koy(P,a_,X,Y): hh,ww=P.shape[:2]; o=OA[Y:Y+hh,X:X+ww]; OC[Y:Y+hh,X:X+ww]=OC[Y:Y+hh,X:X+ww]*(1-a_[:,:,None])+P*a_[:,:,None]; OA[Y:Y+hh,X:X+ww]=a_+o*(1-a_)
B=np.zeros((Hp_,Wp_),np.float32); [cv2.circle(B,(x,int(y+2*K)),3*K,1.,-1) for x,y in ln]; nf=cv2.GaussianBlur(rng.normal(size=B.shape).astype(np.float32),(0,0),.9*K,sigmaY=2.6*K); nf/=nf.std(); gB=g(B,1.5*K)
Fm=np.clip((gB+nf*.28-.42)/.25,0,1)*np.clip(gB*6,0,1); koy(np.clip(gr*(1-.75*sh)*(.92+.18*nf[:,:,None].clip(-1,1)),0,255),Fm*.9,0,0)
ob=C.get('OTLAR',[])
for x,y in ln[::int(19*K)]:
    if not ob or rng.random()<.45: continue
    a_,b_,w,h=ob[int(rng.integers(len(ob)))]; z_=rng.uniform(.55,.9); P=ICIM[b_*K:(b_+h)*K,a_*K:(a_+w)*K].astype(np.float32); P=cv2.resize(P,None,fx=z_,fy=z_,interpolation=3); P=P[:,::-1] if rng.integers(2) else P; hh,ww=P.shape[:2]; y2,x2=np.mgrid[0:hh,0:ww]; el=1-((x2-ww/2)/(ww/2))**2-((y2-hh*.5)/(hh*.5))**2; lum=P.mean(2); lh=lum-g(lum,6*K); q_=(np.clip((np.clip(el*1.7+lh/45,0,1)-.35)/.4,0,1)*np.clip(el*5,0,1)).astype(np.float32); X,Y=int(x-ww/2),int(y-hh*.58)
    if X<0 or X+ww>Wp_ or Y+hh>Hp_: continue
    koy(P*(1-.45*float(sh[min(y+6,Hp_-1),x,0]))*.97,q_,X,Y)
qb=1-np.clip(ban*1.3,0,1); OA*=qb; pr=OC*qb[:,:,None]; o3=OA[:,:,None]; Z=np.clip(out*(1-o3)+pr,0,255).astype(np.uint8); r=np.clip((KR*a+out*(1-a))*(1-o3)+pr,0,255).astype(np.uint8)
cv2.imwrite(O+'zemin_tutam.png',Z); cv2.imwrite(O+'r2.jpg',r,[1,92]); np.savez_compressed(O+'on.npz',c=np.clip(pr/np.maximum(o3,1e-3),0,255).astype(np.uint8),a=(OA*255).astype(np.uint8),s=s,ox=ox,oy=oy)
json.dump([[round(q[0]/z+x0),round(q[1]/z+y0-25)] for q in YENI.values()],open(O+'yuva.json','w'))
# yol maskesi + yerlesim olcumu
q=g(out.astype(np.float32),2.5); dd=q[:,:,2]-q[:,:,1]; rm=(dd>C.get('YOLMASKE',14)).astype(np.uint8); 
for y_ in YENI.values(): cv2.ellipse(rm,cv(y_),(RP[0]+8,RP[1]+8),0,0,360,0,-1)
rm=cv2.morphologyEx(rm,2,np.ones((11,11))); nn_,l,st_,_=cv2.connectedComponentsWithStats(rm); rr=np.zeros_like(rm)
for P in D['paths']:
    for x,y in [w2c(*q) for q in P[::12]]+[tuple(q) for q in cl[::20]]:
        X,Y=int(x*K),int(y*K)
        if 0<X<Wp_ and 0<Y<Hp_ and (np.hypot(x-cl[-1,0],y-cl[-1,1])<400 or x<cl[-1,0]): 
            q=l[max(0,Y-14):Y+14,max(0,X-14):X+14]; q=q[q>0]
            if q.size: rr|=(l==np.bincount(q).argmax()).astype(np.uint8)
rr=cv2.morphologyEx(rr,3,np.ones((31,31))); cv2.imwrite(O+'yolmaske.png',rr*255); dr=cv2.distanceTransform(1-rr,2,5); W=2*z; np.save(O+'dr.npy',(dr/W).astype(np.float32)); EL=np.stack([126*W*np.cos(np.linspace(0,6.283,72)),62*W*np.sin(np.linspace(0,6.283,72))],1)
im=np.array(Image.open(R+'assets/kule_gozcu_3.webp').convert('RGBA').resize((int(222*W),int(355*W))))[:,:,3]>120; N=[cv(q) for q in YENI.values()]
for i,(a_,p) in enumerate(zip(YENI,N)):
    q=(EL+p).astype(int); yp=dr[q[:,1].clip(0,Hp_-1),q[:,0].clip(0,Wp_-1)].min()/W; c_=np.zeros_like(im); HH,WW=im.shape; tm=[]
    for b_,o in zip(YENI,N):
        dx,dy=o[0]-p[0],o[1]-p[1]
        if o!=p and np.hypot(dx/(252*W),dy/(124*W))<1: tm.append(b_)
        if dy>0 and abs(dx)<WW and dy<HH: a0,b0=max(0,dx),min(WW,WW+dx); c_[dy:,a0:b0]|=im[:HH-dy,a0-dx:b0-dx]
    print(a_,'yol',round(float(yp),1),'ortme',round(100*float((c_&im).sum()/im.sum())),'degen',tm,'' if yp>=10 and not tm and (c_&im).sum()/im.sum()<=.101 else '<<<')
v=r.copy(); v[rr>0]=(v[rr>0]*.65+np.array([0,0,255])*.35).astype(np.uint8)
for a_,p in zip(YENI,N): cv2.ellipse(v,p,(int(126*W),int(62*W)),0,0,360,(0,255,255),3); cv2.putText(v,a_,p,0,1.4,(0,255,255),3)
cv2.imwrite(O+'olcum.jpg',v[500:1560,900:2500],[1,88])
