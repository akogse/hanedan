import cv2,numpy as np,json,sys,re,os,subprocess
sys.path.insert(0,'/tmp/p9'); from plan import *
R=k*.53333; W=k*.53333   # px / dunya birimi
d=json.load(open('/tmp/p6/d.json')); w2=lambda x,y:(x/Z+X0,y/Z+Y0); g=lambda v,z:cv2.GaussianBlur(v,(0,0),z)
KAY={'stage7_tam':-9.5,'stage7_donus':-11,'stage9_tam':0}
KAH={'stage7_tam':(398,556),'stage7_donus':(385,550),'stage9_tam':(797,646)}
AD={'stage7_tam':'h07t','stage7_donus':'h07d','stage9_tam':'h09t'}
def esit(P,ad):
    P=np.array(P,float); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.arange(0,L[-1],ad); t=np.r_[t,L[-1]]; return np.stack([np.interp(t,L,P[:,0]),np.interp(t,L,P[:,1])],1)
def yum(P,n):
    k_=np.ones(2*n+1)/(2*n+1); o=P.copy(); q=np.pad(P,((n,n),(0,0)),'reflect',reflect_type='odd'); return np.stack([np.convolve(q[:,i],k_,'valid') for i in(0,1)],1)
SON={}
for key,p in P.items():
    im0=cv2.imread(f'/tmp/t9/{key}.jpg'); f=im0.astype(np.float32); q=g(f,2.2)
    lum=q.sum(2); rd=q[:,:,2]*1.6-q[:,:,0]*.6; skor=g(rd,1.5)
    s=p['s']*k; F=np.array(old(*p['F'])); u=np.array([126.,55.]); u/=np.hypot(*u); F=F+u*KAY[key]
    a=F+np.array([312-375,838-868])*s; b=F+np.array([438-375,893-868])*s; m=(a+b)/2; n=np.array([-u[1],u[0]]); son=[m+n*34,m+n*16,m,m-n*10]
    yol=[]
    for j,PP in enumerate(d[key]['paths']):
        v=d[key]; O=np.array([old((x-v['x0'])*v['z'],(y-v['y0'])*v['z']) for x,y in PP]); 
        if key!='stage9_tam':
            if j==0: O=np.vstack([[(-14,548),(0,553),(90,582),(175,632),(255,690),(335,724)],O[(np.arange(len(O))>5)&((O[:,0]>430)|(np.arange(len(O))>len(O)//2))]])
            else: O=np.vstack([[(904,-14),(903,8),(912,45),(900,85),(868,120)],O[O[:,1]>140]]) 
        else: O=np.vstack([[(-14,257),(80,258)],O[O[:,0]*0+np.arange(len(O))>2]])
        # sona yakin eski ucu kes
        ds=np.hypot(*(O-(m+n*40)).T); half=len(O)//2; e=half+int(ds[half:].argmin()); O=O[:max(half,e-2)]
        Q=yum(esit(O,4),6)
        for it in range(3):
            D_=np.gradient(Q,axis=0); D_/=np.hypot(*D_.T)[:,None]+1e-6; N=np.stack([-D_[:,1],D_[:,0]],1); o=np.linspace(-22,22,89)
            G_=np.stack([cv2.remap(skor,(Q+N*w)[:,0].astype(np.float32)[None],(Q+N*w)[:,1].astype(np.float32)[None],1)[0] for w in o],1); base=np.percentile(G_,20,axis=1,keepdims=True); tp=np.percentile(G_,92,axis=1,keepdims=True); w=np.clip(G_-(base+.45*(tp-base)),0,None)*np.exp(-(o/14)**2); c=(w*o).sum(1)/(w.sum(1)+1e-3); c=np.convolve(np.pad(c,9,'edge'),np.ones(19)/19,'valid'); c[(Q[:,0]<6)|(Q[:,1]<6)]*=0; Q=yum(Q+N*c.clip(-9,9)[:,None],3)
        Q=np.vstack([Q,son]); Q=yum(esit(Q,3),5); Q=np.vstack([Q,[m-n*8]]); yol.append(esit(Q,6))
    # olcum: yol maskesi = cizgi etrafinda boya
    rm=np.zeros((1024,1536),np.uint8)
    for Q in yol: cv2.polylines(rm,[Q.astype(np.int32)],False,1,{'stage7_tam':40,'stage7_donus':46,'stage9_tam':42}[key])
    dt=cv2.distanceTransform(1-rm,2,5); t=np.linspace(0,6.28,72); EL=np.stack([126*W*np.cos(t),62*W*np.sin(t)],1); mk=np.array(im.resize((int(222*W),int(355*W))))[:,:,3]>120; S=[np.array(old(*q)) for q in p['spots']]; HH,WW=mk.shape
    kb=np.roll(np.load(f'/tmp/p9/{key}_a.npy'),(round(u[1]*KAY[key]),round(u[0]*KAY[key])),(0,1)); dk=cv2.distanceTransform((kb<=60).astype(np.uint8),2,5)
    def bedel(i,c,Sx):
        q=(EL+c).astype(int); y=dt[q[:,1],q[:,0]].min()/W; e=max(0,13-y)*30+max(0,6-dk[q[:,1],q[:,0]].min())*30
        for j,o_ in enumerate(Sx):
            if j==i: continue
            dx,dy=o_-c; e+=max(0,1.06-np.hypot(dx/(252*W),dy/(124*W)))*900
            for A_,B_ in ((c,o_),(o_,c)):
                ex,ey=(B_-A_).round().astype(int)
                if ey>0 and abs(ex)<WW and ey<HH: a0,b0=max(0,ex),min(WW,WW+ex); e+=max(0,(mk[:HH-ey,a0-ex:b0-ex]&mk[ey:,a0:b0]).sum()/mk.sum()-.08)*3000
        return e
    S0=[c.copy() for c in S]
    for tur in range(4):
        for i in range(len(S)):
            if bedel(i,S[i],S)<1: continue
            en=(1e9,None)
            for dx in range(-60,61,4):
                for dy in range(-48,49,4):
                    c=S0[i]+(dx,dy); e=bedel(i,c,S)+np.hypot(dx,dy)*.25
                    if e<en[0]: en=(e,c)
            S[i]=en[1]
    print(key,'kayan',[(i+1,(S[i]-S0[i]).round().tolist()) for i in range(len(S)) if np.hypot(*(S[i]-S0[i]))>1])
    ov=im0.copy()
    for i,c in enumerate(S):
        q=(EL+c).astype(int); y=dt[q[:,1],q[:,0]].min()/W; cc=np.zeros_like(mk); tm=[]
        for j,o_ in enumerate(S):
            dx,dy=(o_-c).round().astype(int)
            if j!=i and np.hypot(dx/(252*W),dy/(124*W))<1: tm.append(j+1)
            if dy>0 and abs(dx)<WW and dy<HH: a0,b0=max(0,dx),min(WW,WW+dx); cc[dy:,a0:b0]|=mk[:HH-dy,a0-dx:b0-dx]
        kt=np.load(f'/tmp/p9/{key}_a.npy'); kb=np.roll(kt,(round(u[1]*KAY[key]),round(u[0]*KAY[key])),(0,1)); kal=int((kb[q[:,1],q[:,0]]>60).sum()); print(key,i+1,'yol',round(float(y),1),'ortme',round(100*(cc&mk).sum()/mk.sum()),'degen',tm,'kaleye',kal,'<<<' if y<10 or tm or (cc&mk).sum()/mk.sum()>.1 or kal else '')
        cv2.ellipse(ov,tuple(int(z) for z in c),(int(126*W),int(62*W)),0,0,360,(0,255,0),2)
    for Q in yol: cv2.polylines(ov,[Q.astype(np.int32)],False,(255,0,255),2)
    cv2.line(ov,tuple(int(z) for z in a),tuple(int(z) for z in b),(0,255,255),3); cv2.imwrite(f'/tmp/t9/{key}_y.jpg',ov,[1,90])
    SON[key]=dict(F=[round(z) for z in w2(*F)],G=round(p['s']*912/.53333),yol=[[[round(z) for z in w2(*q)] for q in Q] for Q in yol],yuva=[[round(w2(*c)[0]),round(w2(*c)[1]-25)] for c in S],kah=[round(z) for z in w2(*KAH[key])],Fp=F.tolist(),s=s,ad=AD[key])
json.dump(SON,open('/tmp/t9/son.json','w')); print({q:(v['F'],v['G'],v['kah'],[len(y) for y in v['yol']]) for q,v in SON.items()})
