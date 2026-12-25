# N388: ChatGPT'nin yuvasiz haritalarini baglar (resim + temas golgesi + sur dibi sacagi + TABLO). python3 bag8.py <resim_dizini>
import sys,re,json,os,cv2,numpy as np; sys.path.insert(0,'/tmp/p9'); from plan import takim; from PIL import Image
R='/tmp/th'; p=R+'/kaynak/oyun.js'; S=open(p,'rb').read().decode(); AG=json.load(open(R+'/araclar/n382/kopru_agzi.json')); TAS=json.load(open('/tmp/h/coz.json')); g=lambda v,z:cv2.GaussianBlur(v,(0,0),z); K=2; rng=np.random.default_rng(7)
M=[('10','stage6_tam','h06t','firtina','{ acik: 1, tint: 0xa6a68c }'),('12','stage6_donus','h06d','kis','{ acik: 1, tint: 0xa9b9d2 }'),('18','stage10_tam','h10t','','{ acik: 1, tint: 0xc6a684 }'),('20','stage10_donus','h10d','kis','{ acik: 1, tint: 0xc6d0e0 }'),
 ('21','stage11_tam','h11t','gece','{ acik: 1, tint: 0x86a098 }'),('24','stage12_donus','h12d','kis','{ acik: 1, tint: 0xa2b2ce }'),('28','stage14_donus','h14d','firtina',None),('30','stage16_tam','h16t','gece','{ acik: 1, tint: 0xa08cac }')]
def al(g_,a,d=None): m=re.search(r'\n    %s: (-?[\d.]+)'%a,g_); return float(m[1]) if m else d
PLAN={}
SEC=sys.argv[2].split(',') if len(sys.argv)>2 else [m[0] for m in M]
YALNIZ='golge' in sys.argv      # yalniz resim+golge yenilenir
if 'plan' in sys.argv: PLAN={q:json.load(open(f'{R}/notlar/inceleme/n388/plan_{q}.json')) for q in SEC}
M+=[('19','stage9_donus','h09d','','{ acik: 1, tint: 0x8e7c7a }'),('26','stage14_tam','h14t','','{ acik: 1, tint: 0xb8ac96 }')]
from math import hypot
def egri(p,n=10):
    p=np.array(p,float); q=np.r_[[2*p[0]-p[1]],p,[2*p[-1]-p[-2]]]; o=[]
    for i in range(1,len(q)-2):
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*q[i])+(q[i+1]-q[i-1])*t+(2*q[i-1]-5*q[i]+4*q[i+1]-q[i+2])*t*t+(3*q[i]-q[i-1]-3*q[i+1]+q[i+2])*t**3))
    return o+[p[-1]]
for no,k,h,hv,kd in M:
    if no not in SEC: continue
    t0=S.index('var TABLO = {'); i=S.index(f'harita_{k}: {{',t0); e=S.index('\n  },',i); t=S[i:e]
    pl=PLAN.get(no)
    if pl:
        if pl['kutu']: NX,NY,NW=pl['kutu']; t=re.sub(r'\n    (ex|ey|eyb|y0): [^\n]*','',t); t=t.replace('\n    sw:',f"\n    ex: {round(-NX/1.5,2)},\n    exr: {round((NW-2304+NX)/1.5,2)},\n    ey: {round(-NY/1.5-160,2)},\n    eyb: {round((NW/1.5*1024/1536*1.0)-1024-(-NY/1.5-160),2)},\n    y0: 160,\n    sw:",1)
        AG[h]=[round(pl['F'][0]),round(pl['F'][1])]; kx,ky=round(pl['F'][0]-.014*pl['g']),round(pl['F'][1]-.005*pl['g']); t=re.sub(r'(takim: \{[^\n]*?)x: -?[\d.]+, y: -?[\d.]+, g: [\d.]+',r'\g<1>x: %d, y: %d, g: %d'%(kx,ky,pl['g']),t); t=re.sub(r'\n    (castle|ankraj): b\([^)]*\)',r'\n    \1: b(%d, %d)'%(kx,ky),t)
    ex,ey=al(t,'ex'),al(t,'ey'); eyb=al(t,'eyb',ey); W=2304+3*ex; H=(1024+ey+eyb)*1.5; X0=-1.5*ex; Y0=-(160+ey)*1.5; q=1536/W; qy=1024/H
    G=float(re.search(r'takim: \{[^\n]*?\bg: ([\d.]+)',t)[1]); F=((AG[h][0]-X0)*q,(AG[h][1]-Y0)*qy); sc=G/912*q
    I=cv2.resize(cv2.imread(f'{sys.argv[1]}/harita{no}_{"yeni" if pl else "yuvasiz"}.png'),(3072,2048),interpolation=cv2.INTER_LANCZOS4).astype(np.float32); s=sc*K; Fx,Fy=F[0]*K,F[1]*K; ox,oy=round(Fx-375*s),round(Fy-868*s)
    c=np.array(takim('_'+hv if hv else '').resize((round(1536*s),round(1024*s)),1)); A=np.zeros((2048,3072),np.uint8); hh,ww=c.shape[:2]; sy,sx=max(0,-oy),max(0,-ox); bl=c[sy:,sx:,3][:2048-max(oy,0),:3072-max(ox,0)]; A[max(oy,0):max(oy,0)+bl.shape[0],max(ox,0):max(ox,0)+bl.shape[1]]=bl
    a_=A>60; fo=a_.astype(np.float32); fo[:max(0,int(oy+560*s))]=0
    dt=cv2.distanceTransform((fo<.5).astype(np.uint8),2,5)/K; Q=g(dt,10); gX,gY=cv2.Sobel(Q,5,1,0),cv2.Sobel(Q,5,0,1); nn=np.hypot(gX,gY)+1e-4; yon=g(np.clip(((gX*.45+gY*.89)/nn-.12)/.45,0,1).astype(np.float32),8)
    ag=np.zeros_like(fo); cv2.ellipse(ag,(int(Fx),int(Fy+14*K)),(int(34*K),int(26*K)),0,0,360,1.,-1); ag=g(ag,8); sh=(np.maximum(np.exp(-(dt/3)**2)*.5,np.exp(-(dt/11)**2)*.34)*yon)*(1-.6*ag); I=np.clip(I*(1-sh[:,:,None]),0,255)
    Image.fromarray(I.astype(np.uint8)[:,:,::-1]).save(R+f'/assets/tablo_{k}_g.webp',quality=92,method=5)
    bt=np.where(a_.any(0),2047-a_[::-1].argmax(0),-1); B=np.zeros((2048,3072),np.float32)
    for x in list(range(int(ox+445*s),min(int(ox+1246*s),3071)))+list(range(int(ox+284*s),int(ox+300*s))):
        if bt[x]>oy+640*s: cv2.circle(B,(x,int(bt[x]+3)),6,1.,-1)
    nf=cv2.GaussianBlur(rng.normal(size=B.shape).astype(np.float32),(0,0),1.8,sigmaY=5); nf/=nf.std(); gB=g(B,3); Fm=np.clip((gB+nf*.26-.42)/.25,0,1)*np.clip(gB*6,0,1)
    Mt=np.float32([[s,0,ox],[0,s,oy]]); f=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP; koy=cv2.warpAffine(Fm,Mt,(1536,1024),flags=f); pr=cv2.warpAffine(np.roll(I,-10,0)*(.9+.1*nf[:,:,None].clip(-1,1)),Mt,(1536,1024),flags=f); ad='y'+h
    for n,(x,y,w,hq) in {'on':(492,620,752,332),'arka':(284,368,960,588)}.items():
        al_=koy[y:y+hq,x:x+w]*255*(1 if n=='on' else 0); Z=np.dstack([pr[y:y+hq,x:x+w][:,:,::-1],al_]).clip(0,255).astype(np.uint8); Z[al_<2]=0; Image.fromarray(Z).save(R+f'/assets/zemin_{n}_{ad}.webp',quality=92,method=5)
    if YALNIZ: print(no,'golge yenilendi',G); continue
    # yol kuyrugu: paketteki CYAN egrisiyle ayni
    m1=np.array((F[0]-63*sc,F[1]-30*sc)); m2=np.array((F[0]+63*sc,F[1]+25*sc)); mid=(m1+m2)/2; pa=re.search(r'\n    paths: \[(.*?)\]\]',t,re.S); px=lambda z:np.array(((z[0]-X0)*q,(z[1]-Y0)*qy)); wd=lambda z:(z[0]/q+X0,z[1]/qy+Y0); yn=[]
    for y_ in pa[1].split('], ['):
        if pl:
            P=[(float(a),float(b)) for a,b in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',y_)]; w0=pl['yol'][0]; j=min(range(len(P)//2,len(P)),key=lambda j:hypot(P[j][0]-w0[0],P[j][1]-w0[1])) if no=='26' else min(range(len(P)),key=lambda j:hypot(P[j][0]-w0[0],P[j][1]-w0[1])); yn.append(', '.join('b(%d, %d)'%tuple(np.round(z)) for z in P[:j]+list(egri(pl['yol'],6)))); continue
        P=[px((float(a),float(b))) for a,b in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',y_)]
        on=[z for z in P if np.hypot(*(z-mid))>=95]; bas,ony=on[-1],on[-3]
        if no=='28': cr=px((1120,540)); on=[z for z in P if np.hypot(*(z-cr))>28 or True]; j=min(range(len(P)),key=lambda j:np.hypot(*(P[j]-cr))); on=P[:j+1]; bas=cr+(30,2); ony=cr; on.append(bas)
        n_=np.array([m2[1]-m1[1],-(m2[0]-m1[0])]); n_/=np.hypot(*n_); n_=n_ if n_[1]>0 else -n_; y1=bas-ony; y1/=max(1,np.hypot(*y1)); L=np.hypot(*(mid-bas)); u=np.linspace(0,1,14)[:,None]; kv=(1-u)**3*bas+3*(1-u)**2*u*(bas+y1*L*.4)+3*(1-u)*u*u*(mid+n_*L*.38)+u**3*(mid-n_*8*q/.4175)
        yn.append(', '.join('b(%d, %d)'%tuple(np.round(wd(z))) for z in on[:-1]+list(kv)))
    t=t[:pa.start()]+'\n    paths: [['+'], ['.join(yn)+']]'+t[pa.end():]
    if pl: t=re.sub(r'\n    spots: \[.*?\]',lambda m_:'\n    spots: ['+', '.join('b(%d, %d)'%tuple(z) for z in pl['sp'])+']',t,count=1,flags=re.S)
    elif h not in('h06t','h06d','h14d'):
        ms=re.search(r'\n    spots: \[(.*?)\]',t,re.S); L=[(float(a),float(b)) for a,b in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',ms[1])]; L=[(x+TAS[h].get(str(i_+1),[0,0])[0],y+TAS[h].get(str(i_+1),[0,0])[1]) for i_,(x,y) in enumerate(L)]
        t=t[:ms.start()]+'\n    spots: ['+', '.join('b(%d, %d)'%z for z in L)+']'+t[ms.end():]
    t=re.sub(r'\n    img: "[^"]+",?[^\n]*',f'\n    img: "tablo_{k}_g", // N388: yuvasiz resim (n388 paketi)',t,count=1); t=re.sub(r'\n    genis_parcalar: [^\n]*','',t); t=re.sub(r'\n    plakaBoyali: true,?[^\n]*','',t)
    if kd: t=re.sub(r'\n    kaide: \{[^\n]*','',t); t=t.replace('\n    img:',f'\n    kaide: {kd},\n    img:',1)
    t=re.sub(r'(takim: \{[^\n]*?)zemin: "[^"]*"',r'\1zemin: "%s"'%ad,t); 
    if f'zemin: "{ad}"' not in t: t=re.sub(r'(takim: \{ acik: 1,)',r'\1 zemin: "%s",'%ad,t,count=1)
    S=S[:i]+t+S[e:]
    if f'tablo_{k}_g:' not in S: S=S.replace('    tablo_stage7_tam_g: ',f'    tablo_{k}_g: "assets/tablo_{k}_g.webp",\n    tablo_stage7_tam_g: ',1)
    if f'zemin_on_{ad}:' not in S: S=S.replace('    zemin_on_cimen: "assets/zemin_on_cimen.webp",\n',f'    zemin_on_cimen: "assets/zemin_on_cimen.webp",\n    zemin_arka_{ad}: "assets/zemin_arka_{ad}.webp",\n    zemin_on_{ad}: "assets/zemin_on_{ad}.webp",\n',1)
    print(no,h,'G',G,'F',np.round(F),'plaka',('plakaBoyali' in t),re.search(r'takim: \{[^\n]*',t)[0][:120])
open(p,'wb').write(S.encode())
