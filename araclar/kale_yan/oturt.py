import cv2,numpy as np,sys
K=cv2.imread('/mnt/user-data/uploads/dfc69958-image.png',-1)
def lab(i): return cv2.cvtColor(i[...,:3].astype(np.float32)/255,cv2.COLOR_BGR2LAB)
def hava(kale,ad):
    """gunduz kalesini havanin rengine ceker: tas tek duze sogur ve islanir, ates/pencere isigi sicak kalir"""
    if not ad: return kale
    P={'firtina':(-17,.56,-2.6,-5.0,1.14),'gece':(-24,.72,1.0,-13,1.06),'mor':(-11,.70,5.5,-9.0,1.06),'gun':(-6,.86,2.2,3.5,1.04)}[ad]; L=lab(kale); o=L.copy()
    isik=np.clip((L[...,2]-38)/14,0,1)*np.clip((L[...,0]-52)/14,0,1); isik=np.clip(cv2.GaussianBlur(isik,(0,0),5)*1.6,0,1); w=1-.85*isik
    o[...,0]=((L[...,0]-45)*P[4]+45+P[0]*(L[...,0]/60).clip(0,1.15))*w+L[...,0]*(1-w); o[...,1]=(L[...,1]*P[1]+P[2])*w+L[...,1]*(1-w); o[...,2]=(L[...,2]*P[1]+P[3])*w+L[...,2]*(1-w)
    r=(cv2.cvtColor(o.astype(np.float32),cv2.COLOR_LAB2BGR).clip(0,1)*255).astype(np.uint8); return np.dstack([r,kale[...,3]])
def oturt(harita,mx,my,s,f,x0,y0,ad,golge=.55,seed=3):
    """harita: tablo pikseli; (mx,my) agiz dunya; s olcek; f px/dunya; (x0,y0) tablonun sol ust dunya koordinati"""
    H,W=harita.shape[:2]; a=s*f; M=np.float32([[a,0,(mx-x0)*f-66*a],[0,a,(my-y0)*f-1126*a]]); k=hava(K,ad).astype(np.float32); k[...,:3]*=k[...,3:]/255; k=cv2.warpAffine(k,M,(W,H),flags=cv2.INTER_AREA if a<.7 else cv2.INTER_LINEAR); al=k[...,3]/255
    # sur dibi egrisi: her sutunda en alttaki dolu piksel
    dolu=al>.5; var=dolu.any(0); alt=np.where(var,H-1-dolu[::-1].argmax(0),-1); Y=np.arange(H)[:,None]; d=(alt[None]-Y).astype(np.float32); d[:,~var]=-1e6
    g=harita.astype(np.float32); u=a/.93
    # 1) golge: temas golgesi + sag alta dusen yumusak golge
    ton=lambda dx,dy,b:cv2.GaussianBlur(cv2.warpAffine(al,np.float32([[1,0,dx],[0,1,dy]]),(W,H)),(0,0),b)
    G=1-golge*np.clip(.75*ton(0,5*u,7*u)+.55*ton(26*u,16*u,24*u),0,1); z=g*G[...,None]*np.array((1.0,.985,.97),np.float32)**(1-G)[...,None]
    r=k[...,:3]+z*(1-al[...,None])
    # 2) topragin surun dibine tirmanmasi: haritanin kendi dokusu, dokunun parlakligina gore tirtikli kenar
    gri=cv2.cvtColor(harita,cv2.COLOR_BGR2GRAY).astype(np.float32); ay=gri-cv2.GaussianBlur(gri,(0,0),9*u); ay/=ay.std()+1e-3; rg=np.random.default_rng(seed); n1=cv2.GaussianBlur(rg.standard_normal((H,W)).astype(np.float32),(0,0),16*u); n1/=n1.std(); n2=cv2.GaussianBlur(rg.standard_normal((H,W)).astype(np.float32),(3.0*u,9*u)[0:0] or (0,0),3.2*u); n2/=n2.std()
    kal=(15+6*n1+4.5*n2+3*ay)*u; T=np.clip((kal-d)/(9*u),0,1); T=T*T*(3-2*T)*(d>-2)*(al>0)
    zem=z*.9
    # 3) kopru agzi: yolun camuru dosemenin ustune dogru dagilir
    X=np.arange(W)[None].astype(np.float32); cx=(X-(mx-x0)*f)/a+66; cy=(Y-(my-y0)*f)/a+1126   # kale gorseli koordinati
    pass
    r=r*(1-T[...,None])+zem*T[...,None]
    # agizdaki camur: yolun agiz disindaki temiz dokusu, agiz cizgisine gore aynalanir
    ax=(mx-x0)*f; gx=np.broadcast_to((2*ax-X).astype(np.float32),(H,W)); gy=np.broadcast_to(Y.astype(np.float32),(H,W)); ay_=cv2.remap(harita,gx.copy(),gy.copy(),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    ag=((cy>1099)&(cy<1118))|((cx>121)&(cy>1099)&(cy<1149)); q=np.clip(((190+30*n1+30*n2+16*ay)-cx)/80,0,1)*ag*(cx>=65); q=cv2.GaussianBlur((q*q*(3-2*q)).astype(np.float32),(0,0),1.6)*(al>0)*.88; r=r*(1-q[...,None])+ay_*.94*q[...,None]
    return r.clip(0,255).astype(np.uint8)
