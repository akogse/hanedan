import json,re,sys,numpy as np
sys.path.insert(0,'/tmp/th/araclar/n389'); from nesne import B as NES, EK
from yerlestir import SABIT
src=open('/tmp/th/kaynak/oyun.js',encoding='utf8').read()
kah=json.load(open('/tmp/h/kahyeni.json')) if 0 else {}
def blok(sp):
    t='b(%d, %d), b(%d, %d), b(%d, %d)'%tuple(v for p in sp[:3] for v in p); i=src.find('spots: ['+t); 
    if i<0: return None
    a=src.rfind('\n  }',0,i); a=max(a,src.rfind('\n  harita_',0,i)); return src[a:i+6000]
def sil(x,y,uz,X,Y):
    t=280 if uz else 175
    return ((np.abs(X-x)<72)&(Y>y-t)&(Y<y+30))|((((X-x)/108)**2+((Y-y-20)/52)**2)<1)|(uz&(np.abs(X-x)<84)&(Y>y-t)&(Y<y-150))
def ort(p,q):  # p arkada, q onde
    if q[1]<=p[1] or abs(p[0]-q[0])>215 or q[1]-p[1]>360: return 0
    X,Y=np.meshgrid(np.arange(-110,110,10),np.arange(-175,75,10)); A=sil(0,0,False,X,Y); return (A&sil(q[0]-p[0],q[1]-p[1],True,X,Y)).sum()/A.sum()
def haz(b,et='once'):
    d=json.load(open(f'/tmp/h/kah/{et}_{b}_844x390.json')); vx,vy,z,W=d['v']; k=1688/W*z
    a,ry,rh,F=NES[b]; hx,hy=(d['hero'][0]-vx)*k,(d['hero'][1]-vy)*k
    F=[e for e in F if not(30<=e[2]<=45 and 55<=e[3]<=70 and e[1]>300 and e[0]>200 and abs(e[0]-hx)<120 and abs(e[1]-hy)<130)]+list(EK.get(b,[]))+SABIT
    Q=np.concatenate([(lambda p:(p[:-1]*(1-t)+p[1:]*t).reshape(-1,2))(np.array(p,float)) for p in d['yol'] if len(p)>1 for t in [np.linspace(0,1,8)[:,None,None]]])
    Q=(Q-[vx,vy])*k; Q=Q[(Q[:,0]>-60)&(Q[:,0]<1750)]
    def E(x,y): return (x-vx)*k,(y+25-vy)*k
    def bos(x,y):
        x,y=E(x,y); v=Q-[x,y]; r=np.hypot(v[:,0],v[:,1])+1e-6; return float((r-a*ry/np.hypot(ry*v[:,0]/r,a*v[:,1]/r)).min())-rh
    def engel(x,y): x,y=E(x,y); return any(((x-e[0])/(e[2]+a-6))**2+((y-e[1])/(e[3]+ry-6))**2<1 for e in F)
    def ic(x,y): x,y=E(x,y); return 140<=x<=1560 and 208<=y<=725
    return d,k,bos,engel,ic
def topl(S): return {i:max([ort(S[i],S[j]) for j in range(len(S)) if j!=i]+[0]) for i in range(len(S))}
if __name__=='__main__':
    CIK={}
    for b in map(int,sys.argv[1:] or [x for x in NES if x<99 and x!=31]):
        d,k,bos,engel,ic=haz(b); S=[tuple(p) for p in d['spots']]; o=topl(S); m0=max(o.values())
        if m0<.25: continue
        bl=blok(S); by=None if bl is None else bool(re.search(r'\n    plakaBoyali: true',bl[:bl.find('spots: [')])); hero=d['hero']
        def hk(p): # kahramani orten kule
            return p[1]>hero[1]-25 and abs(p[0]-hero[0])<140 and p[1]-hero[1]<270 or np.hypot((p[0]-hero[0])/115.5,(p[1]+25-hero[1])/64)<1.75
        def cak(p,q): return ((p[0]-q[0])/240)**2+((p[1]-q[1])/140)**2<1
        S1=list(S); deg={}
        for tur in range(8):
            o=topl(S1); i=max(o,key=o.get)
            if o[i]<.2: break
            j=max((q for q in range(len(S1)) if q!=i),key=lambda q:ort(S1[i],S1[q])); en=None
            for t in (i,j):
                x0,y0=S[t]; dig=[S1[q] for q in range(len(S1)) if q!=t]
                for dx in range(-260,261,10):
                    for dy in range(-260,261,10):
                        p=(x0+dx,y0+dy); uz=np.hypot(dx,dy)
                        if uz>270 or not ic(*p): continue
                        if any(cak(p,q) for q in dig) or engel(*p): continue
                        g=bos(*p)
                        if not 7<=g<=44 or hk(p): continue
                        oo=max([ort(p,q) for q in dig]+[ort(q,p) for q in dig])
                        c=uz+max(0,oo-.12)*1800
                        if oo<o[i]-.05 and (en is None or c<en[0]): en=(c,t,p,oo)
            if not en: break
            S1[en[1]]=en[2]; deg[en[1]+1]=[list(S[en[1]]),list(en[2]),round(float(en[3]),2)]
        o1=topl(S1); CIK[b]=dict(boyali=by,once=round(float(m0),2),sonra=round(float(max(o1.values())),2),deg=deg); print(b,CIK[b],flush=True)
    json.dump(CIK,open('/tmp/h/kuleyeni.json','w'))
