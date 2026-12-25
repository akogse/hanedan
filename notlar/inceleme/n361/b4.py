exec(open('b1.py').read().split("out=I.copy()")[0])
sm=lambda poly,z:g(cv2.fillPoly(np.zeros((1024*K,1536*K),np.float32),[(np.array(poly)*K).astype(np.int32)],1.0),z*K)
# temiz cayir kaynaklari
SR=[(908,655,205,48),(896,424,64,88),(915,668,190,46)]
out=I.copy().astype(np.float32); TON=(ref[None,None]*L[:,:,None])
# tonu gercek cayira yaklastir: genis bulanik cayir (sis/agac haric)
hiT=np.zeros_like(out); wT=np.full((1024*K,1536*K),1e-3,np.float32)
for it in range(1500):
    a,b_,w,h=SR[int(rng.integers(3))]; pw=int(rng.integers(60,min(w,120)+1))*K; ph=min(h,46)*K
    sx=int(rng.integers(a*K,(a+w)*K-pw+1)); sy=int(rng.integers(b_*K,(b_+h)*K-ph+1)); dx=int(rng.integers(930*K,1536*K-20*K)); dy=int(rng.integers(320*K,760*K))
    q=ICIM[sy:sy+ph,sx:sx+pw].astype(np.float32); q=q-g(q,22*K/2); q=q[:,::-1] if rng.integers(2) else q
    e=min(pw,1536*K-dx); q=q[:,:e]; u=np.zeros((ph,pw),np.uint8); u[2:-2,2:-2]=1; f=np.clip(cv2.distanceTransform(u,2,3)/(9*K),0,1)[:,:e]; f=(f*f*(3-2*f))[:,:,None]
    hiT[dy:dy+ph,dx:dx+e]=hiT[dy:dy+ph,dx:dx+e]*(1-f)+q*f; wT[dy:dy+ph,dx:dx+e]=np.maximum(wT[dy:dy+ph,dx:dx+e],f[:,:,0])
n2=g(rng.normal(size=(1024*K,1536*K)).astype(np.float32),30*K); n2/=n2.std()
gr=np.clip(TON*(1+.06*n2[:,:,None])+hiT,0,255)
cv2.fillPoly(m,[np.array([(1300,560),(1420,480),(1535,470),(1535,640),(1420,668),(1250,672)])*K],255); cv2.fillPoly(m,[np.array([(970,330),(1090,325),(1090,470),(970,470)])*K],255)
cv2.fillPoly(m,[np.array([(1122,655),(1150,640),(1215,640),(1275,662),(1275,730),(1115,730)])*K],0)
sd=cv2.distanceTransform(m,2,5)-cv2.distanceTransform(255-m,2,5); M=np.clip((sd+n*9*K)/(12*K)+.5,0,1); M=g(M.astype(np.float32),3*K)[:,:,None]
SC=8; kucuk=lambda q:cv2.resize(q,(1536*K//SC,1024*K//SC),interpolation=cv2.INTER_AREA)
i0=kucuk(I0.astype(np.float32)); wm=1-kucuk(M[:,:,0]); yolr=(kucuk((I0[:,:,2].astype(np.float32)-I0[:,:,1]))>8).astype(np.float32); eng=kucuk((I0.max(2)>150).astype(np.float32))
wm=np.where(wm>.98,1.,0.)*(1-cv2.dilate(yolr,np.ones((5,5))))*(eng<.02); wm[:345*K//SC]=0; wm[720*K//SC:]=0; wm[:,:880*K//SC]=0; wm=wm.astype(np.float32); s_=26*K/SC
i0l=(g(i0*wm[:,:,None],s_)+1e-3*g(i0*wm[:,:,None],s_*4))/(g(wm,s_)+1e-3*g(wm,s_*4)+1e-8)[:,:,None]; grl=g(kucuk(gr.astype(np.float32)),s_)
ds_=cv2.distanceTransform((kucuk(M[:,:,0])>.3).astype(np.uint8),2,5); xs_=np.arange(1536*K//SC)[None]*SC/K; ys_=np.arange(1024*K//SC)[:,None]*SC/K
wt=np.exp(-ds_*SC/K/75)*np.clip((1230-xs_)/120,0,1)*np.clip((ys_-345)/50,0,1); wt=g(wt.astype(np.float32),3)
fark=cv2.resize((i0l-grl).astype(np.float32)*wt[:,:,None],(1536*K,1024*K),interpolation=cv2.INTER_CUBIC); gr=np.clip(gr+fark,0,255)
out=out*(1-M)+gr*M
for k_,y_ in TASI.items():
    if y_ is None: continue
    X,Y=y_; q=out[Y-56:Y+56,X-88:X+88]; gl=np.zeros((112,176),np.float32); cv2.ellipse(gl,(92,61),(77,43),0,0,360,.45,-1); f_=M[Y-56:Y+56,X-88:X+88]
    ton_=np.clip(q[:, :].mean()/I0[Y-56:Y+56,X-88:X+88].mean(),.75,1.05) if f_.max()>.5 else 1
    q=q*(1-g(gl,4)[:,:,None]*f_); out[Y-56:Y+56,X-88:X+88]=q*(1-pm)+kes[k_]*ton_*pm
# yol: haritanin kendi yol seridini kavisle agza tasi
def bez(p0,p1,p2,p3): t=np.linspace(0,1,240)[:,None]; return (1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*p3
DJ=json.load(open('/tmp/p6/d.json'))['stage1_tam']; P0=np.array([[(x-DJ['x0'])*DJ['z'],(y-DJ['y0'])*DJ['z']] for x,y in DJ['paths'][0]])
gray=lambda q:q
# gercek yol merkezini renge gore duzelt (kirmizi-yesil farki)
rg=g((I0[:,:,2].astype(np.float32)-I0[:,:,1]),2*K)
def merkez(P):
    d=np.gradient(P,axis=0); d/=np.hypot(*d.T)[:,None]; nr=np.stack([-d[:,1],d[:,0]],1); o=np.linspace(-16,16,65)
    G_=np.stack([cv2.remap(rg,((P+nr*v)[:,0]*K).astype(np.float32)[None],((P+nr*v)[:,1]*K).astype(np.float32)[None],1)[0] for v in o],1); w=np.clip(G_-4,0,None)+1e-3; c_=(w*o).sum(1)/w.sum(1); c_=np.convolve(np.pad(c_,12,'edge'),np.ones(25)/25,'valid'); return P+nr*c_[:,None]
dd=np.hypot(*(P0-np.array([985,640])).T); e=int(dd.argmin()); Pm=merkez(P0[:e+1]); print('yol ucu',P0[e],Pm[-1])
def esit(P,n_): L_=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.linspace(0,L_[-1],n_); return np.stack([np.interp(t,L_,P[:,0]),np.interp(t,L_,P[:,1])],1),L_[-1]
T_=Pm[-1]-Pm[-6]; T_/=np.hypot(*T_); cl=bez(Pm[-1],Pm[-1]+T_*45,np.array([1076.,632.]),np.array([1101.,582.])); NU=int(170*K); cl,LL=esit(cl,NU)
json.dump([[float(a*2/.8366-684),float(b_*2/.8366-696)] for a,b_ in cl[::12]],open('/tmp/b1/yolson.json','w'))
SP,SL=esit(Pm,int(3000)); q0=int((1-LL/SL)*2999); idx=np.linspace(max(0,q0-150),2999-150 if q0>150 else 2999,NU); SR_=np.stack([np.interp(idx,np.arange(3000),SP[:,0]),np.interp(idx,np.arange(3000),SP[:,1])],1); SR_=SR_[::-1]
nrm=lambda P:(lambda d:np.stack([-d[:,1],d[:,0]],1)/np.hypot(*d.T)[:,None])(np.gradient(P,axis=0))
NV=121; v=np.linspace(-1.5,1.5,NV); hw0=13.; wd=hw0+(33-hw0)*np.clip((np.linspace(0,1,NU)-.35)/.65,0,1)**1.3
sn=nrm(SR_)*-1; strip=cv2.remap(I0,((SR_[None]+sn[None]*(v*hw0)[:,None,None])[:,:,0]*K).astype(np.float32),((SR_[None]+sn[None]*(v*hw0)[:,None,None])[:,:,1]*K).astype(np.float32),2)
cv2.imwrite('strip.png',strip)
# hedefe ters esleme
cn=nrm(cl); X0,X1,Y0,Y1=950*K,1150*K,540*K,700*K; gy,gx=np.mgrid[Y0:Y1,X0:X1].astype(np.float32)/K; best=np.full(gx.shape,1e9,np.float32); U=np.zeros_like(gx); V=np.zeros_like(gx)
for t in range(0,NU,2):
    dx=gx-cl[t,0]; dy=gy-cl[t,1]; d2=dx*dx+dy*dy; w=d2<best; best[w]=d2[w]; U[w]=t; V[w]=((dx*cn[t,0]+dy*cn[t,1])/wd[t])[w]
U=g(U,2); st=strip.astype(np.float32); slo=cv2.GaussianBlur(st,(0,0),6*K,sigmaY=5); shi=st-cv2.GaussianBlur(st,(0,0),5*K)
S_=cv2.remap(slo,U,((V.clip(-1,1)*.8+1.5)/3*(NV-1)).astype(np.float32),1)
Wp=wd[U.astype(int)]; vn=V*Wp/hw0; tr=lambda q,b:np.abs(((q+b)%(4*b))-2*b)-b
vv=tr(vn,.72).astype(np.float32); S_=S_+cv2.remap(shi,U,((vv+1.5)/3*(NV-1)).astype(np.float32),1)*1.15
# uzak uctan sonrasi
al=np.clip((1.12-np.abs(V)+n[Y0:Y1,X0:X1]*.05)/.28,0,1); d_=np.sqrt(best)/wd[U.astype(int)]; al*=np.clip((1.45-d_)/.2,0,1)*np.clip((U-4*K)/(46*K),0,1); al=g(al,1.2)[:,:,None]
E0=sm([(890,590),(985,622),(992,662),(985,690),(890,690)],5)[:,:,None]; out=out*(1-E0)+I0.astype(np.float32)*E0
out[Y0:Y1,X0:X1]=out[Y0:Y1,X0:X1]*(1-al)+S_*al; R=np.zeros((1024*K,1536*K,1),np.float32); R[Y0:Y1,X0:X1]=al
# golge (isik sol ust)
fo=(A>60).astype(np.float32); fo[:int(oy+560*s)]=0
def off(im,dx,dy): return cv2.warpAffine(im,np.float32([[1,0,dx*K],[0,1,dy*K]]),(1536*K,1024*K))
dt=cv2.distanceTransform((fo<.5).astype(np.uint8),2,5).astype(np.float32)/K; ds=g(dt,5*K); gx_=cv2.Sobel(ds,5,1,0); gy_=cv2.Sobel(ds,5,0,1); nn=np.hypot(gx_,gy_)+1e-4
yon=np.clip(((gx_*.45+gy_*.89)/nn-.12)/.45,0,1); yon=g(yon.astype(np.float32),4*K); ic=np.clip(1-dt/1.5,0,1)
sh=np.maximum(np.exp(-(dt/3.5)**2)*.5,np.exp(-(dt/13)**2)*.34)*yon; sh=sh[:,:,None]*(1-.55*R)
out=out*(1-sh)*1.0
out=np.clip(out,0,255); cv2.imwrite('zemin.png',out.astype(np.uint8))
a=(A/255.)[:,:,None]; r=k[:,:,2::-1]*a+out*(1-a)
# on tutamlar (ayri katman)
al8=(A>60); yy8=np.arange(1024*K)[:,None]; bt=np.where(al8.any(0),(1024*K-1)-al8[::-1].argmax(0),-1)
ln=[(x,int(bt[x])) for x in range(1536*K) if bt[x]>oy+640*s and not(ox+300*s<=x<=ox+445*s)]+[(x,int(bt[x])) for x in range(int(ox+284*s),int(ox+300*s)) if bt[x]>0]
kb=k[:,:,2].astype(int); kr=k[:,:,0].astype(int); kg=k[:,:,1].astype(int)
ban=((kb>kr+30)&al8).astype(np.uint8); ban=cv2.morphologyEx(ban,cv2.MORPH_OPEN,np.ones((7,7))); ban=cv2.morphologyEx(ban,cv2.MORPH_CLOSE,np.ones((41,41))); ban=g(cv2.dilate(ban,np.ones((21,21))).astype(np.float32),1.5)
OC=np.zeros_like(out); OA=np.zeros((1024*K,1536*K),np.float32)
def koy(P,a_,X,Y):
    hh,ww=P.shape[:2]; o=OA[Y:Y+hh,X:X+ww]; OC[Y:Y+hh,X:X+ww]=OC[Y:Y+hh,X:X+ww]*(1-a_[:,:,None])+P*a_[:,:,None]; OA[Y:Y+hh,X:X+ww]=a_+o*(1-a_)
B=np.zeros((1024*K,1536*K),np.float32)
for x,y in ln: cv2.circle(B,(int(x),int(y+2*K)),int(3.0*K),1.0,-1)
nf=rng.normal(size=B.shape).astype(np.float32); nf=cv2.GaussianBlur(nf,(0,0),.9*K,sigmaY=2.6*K); nf/=nf.std(); gB=g(B,1.5*K)
Fm=np.clip((gB+nf*.28-.42)/.25,0,1)*np.clip(gB*6,0,1); koy(np.clip(gr*(1-.75*sh)*(.92+.18*nf[:,:,None].clip(-1,1)),0,255),Fm*.9,0,0)
ob=[(962,492,46,26),(1040,676,52,28),(1062,680,40,24)]
for x,y in ln[::int(19*K)]:
    if rng.random()<.45: continue
    a_,b_,w,h=ob[int(rng.integers(3))]; z_=rng.uniform(.55,.9); P=I0[b_*K:(b_+h)*K,a_*K:(a_+w)*K].astype(np.float32); P=cv2.resize(P,None,fx=z_,fy=z_,interpolation=3); P=P[:,::-1] if rng.integers(2) else P
    hh,ww=P.shape[:2]; yy2,xx2=np.mgrid[0:hh,0:ww]; el=1-((xx2-ww/2)/(ww/2))**2-((yy2-hh*.5)/(hh*.5))**2; lum=P.mean(2); lh=lum-g(lum,6*K); q_=(np.clip((np.clip(el*1.7+lh/45,0,1)-.35)/.4,0,1)*np.clip(el*5,0,1)).astype(np.float32)
    X,Y=int(x-ww/2),int(y-hh*.58)
    if X<0 or X+ww>1536*K: continue
    koy(P*(1-.45*float(sh[min(y+6,2047),x,0]))*.97,q_,X,Y)
OA*=1-np.clip(ban*1.3,0,1); OC=np.where(OA[:,:,None]>0,OC,0)
o3=OA[:,:,None]; prem=OC*(1-np.clip(ban*1.3,0,1))[:,:,None]
Z=out*(1-o3)+prem; r=(k[:,:,2::-1]*a+out*(1-a))*(1-o3)+prem
r=np.clip(r,0,255).astype(np.uint8); cv2.imwrite('r2.jpg',r[150*K:760*K,880*K:],[1,93]); cv2.imwrite('zemin_tutam.png',np.clip(Z,0,255).astype(np.uint8))
np.savez_compressed('on.npz',c=np.clip(prem/np.maximum(o3,1e-3),0,255).astype(np.uint8),a=(OA*255).astype(np.uint8))
print('ln',len(ln),ln[:2],ln[-2:],'gB',gB.max(),'Fm',Fm.max(),Fm.mean(),'OA',OA.max(),(OA>.5).sum(),'ban',ban.mean(), 'ban@ln',np.mean([ban[y,x] for x,y in ln]))
