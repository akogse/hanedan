import re,json,math,numpy as np
from PIL import Image
from tablo import R,s,olc as tam_olc
B=json.load(open('bilgi.json'))
im=np.array(Image.open(R+'/assets/kule_gozcu_3.webp').convert('RGBA').resize((111,178)))[:,:,3]>120; S_=im.sum()
def olc1(P,i,alive):
    p=P[i]; c=np.zeros_like(im)
    for k in alive:
        q=P[k]
        if k==i or (q[1],k)<(p[1],i): continue
        dx,dy=(q[0]-p[0])//2,(q[1]-p[1])//2
        if abs(dx)>=111 or dy>=178: continue
        x0,x1=max(0,dx),min(111,111+dx); c[dy:178,x0:x1]|=im[0:178-dy,x0-dx:x1-dx]
    return 100*(c&im).sum()/S_
def asim(P,alive): return [max(0,olc1(P,i,alive)-14.5) for i in range(len(P))]
def coz(k,yaz=True):
    name='harita_'+k; i=s.index(f'\n  {name}: {{'); t=s[i:s.index('\n  }},'.replace('}}','}'),i)]
    P=[(int(a),int(b)) for a,b in re.findall(r'b\((-?\d+), (-?\d+)\)',re.search(r'\n    spots: \[(.*?)\]',t,re.S)[1])]
    E=list(P); mine=B[k]['mine']
    paths=[np.array([(float(a),float(b)) for a,b in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',q)]) for q in re.findall(r'\[b\([^\[\]]*\)\]',re.search(r'\n    paths: \[.*\],',t)[0])]
    N=np.vstack([a+(b-a)*np.linspace(0,1,5)[:,None] for q in paths for a,b in zip(q,q[1:])])
    yol=lambda p:float(np.hypot(*(N-p).T).min())
    d=[yol(p) for j,p in enumerate(E) if j not in mine]; lo,hi=min(d),max(d)
    z=B[k]['z']; img=np.array(Image.open(f'{R}/assets/{z[0]}.webp').convert('RGB'),float); sc=z[5]/z[3]
    def yama(p):
        x,y=int((p[0]-z[1])*sc),int((p[1]+22-z[2])*sc); rx,ry=int(115*sc),int(62*sc)
        if x-rx<0 or y-ry<0 or x+rx>=img.shape[1] or y+ry>=img.shape[0]: return None
        yy,xx=np.mgrid[-ry:ry,-rx:rx]; m=(xx/rx)**2+(yy/ry)**2<=1; q=img[y-ry:y+ry,x-rx:x+rx][m]
        return np.r_[q.mean(0),q.std(0),np.percentile(q,97,0)-q.mean(0)]
    Y=[yama(p) for p in E]; Y=[v for v in Y if v is not None]
    esik=max([min(np.linalg.norm(a-b) for j,b in enumerate(Y) if j!=n) for n,a in enumerate(Y)])*.9
    T=re.search(r'takim: \{ acik: 1, x: ([\d.]+), y: ([\d.]+), g: ([\d.]+)',t); H=re.search(r'kahraman: \{ x: ([\d.]+), y: ([\d.]+) \}',t)
    C=re.search(r'\n    castle: b\((-?\d+), (-?\d+)\)',t)
    xs=[p[0] for p in E]; ys=[p[1] for p in E]
    def uygun(p,j,P,alive):
        if any(math.hypot(p[0]-P[m][0],2*(p[1]-P[m][1]))<238 for m in alive if m!=j): return False
        if not(min(xs)-90<=p[0]<=max(xs)+90 and min(ys)-70<=p[1]<=max(ys)+70): return False
        if not(lo-4<=yol(p)<=hi+4): return False
        if T:
            x,y,g=map(float,T.groups())
            if x-.1*g-110<p[0]<x+g+110 and y-.9*g<p[1]<y+.15*g+55: return False
        elif C and math.hypot(p[0]-int(C[1]),p[1]-int(C[2]))<320: return False
        if H and math.hypot(p[0]-float(H[1]),2*(p[1]+22-float(H[2])))<170: return False
        v=yama(p)
        return v is not None and min(np.linalg.norm(v-b) for b in Y)<=esik
    alive=list(range(len(P))); tasinan={}; silinen=[]
    for tur in range(30):
        a=[0]*len(P)
        for j in alive: a[j]=max(0,olc1(P,j,alive)-14.5)
        top=sum(a)
        if top==0: break
        kotu=[j for j in alive if a[j]>0]
        aday=set(kotu)|{m for j in kotu for m in alive if m!=j and P[m][1]>=P[j][1] and abs(P[m][0]-P[j][0])<222 and P[m][1]-P[j][1]<355}
        aday-=set(mine)
        best=None
        for j in aday:
            for dx in range(-256,257,16):
                for dy in range(-192,193,16):
                    q=(E[j][0]+dx,E[j][1]+dy); yerd=math.hypot(dx,dy)
                    eski=P[j]; P[j]=q
                    # hizli on eleme
                    yakin=[m for m in alive if abs(P[m][0]-q[0])<222 and abs(P[m][1]-q[1])<355 or abs(P[m][0]-eski[0])<222 and abs(P[m][1]-eski[1])<355]
                    yeni=top+sum(max(0,olc1(P,m,alive)-14.5)-a[m] for m in yakin)
                    if yeni<top-1 and (best is None or (yeni,yerd)<best[:2]) and uygun(q,j,P,alive): best=(yeni,yerd,j,q)
                    P[j]=eski
        if best: P[best[2]]=best[3]; tasinan[best[2]]=best[3]; continue
        for j in aday:
            for x in range(min(xs)-90,max(xs)+91,16):
                for y in range(min(ys)-70,max(ys)+71,16):
                    q=(x,y); eski=P[j]; P[j]=q
                    if uygun(q,j,P,alive):
                        yakin=[m for m in alive if abs(P[m][0]-q[0])<222 and abs(P[m][1]-q[1])<355 or abs(P[m][0]-eski[0])<222 and abs(P[m][1]-eski[1])<355]
                        yeni=top+sum(max(0,olc1(P,m,alive)-14.5)-a[m] for m in yakin)
                        yerd=math.hypot(x-E[j][0],y-E[j][1])
                        if yeni<top-1 and (best is None or (yeni,yerd)<best[:2]): best=(yeni,yerd,j,q)
                    P[j]=eski
        if best: P[best[2]]=best[3]; tasinan[best[2]]=best[3]; continue
        # yer yok: kaldirinca asimi en cok azaltan yuva
        def kalan(m): v=[x for x in alive if x!=m]; return sum(max(0,olc1(P,x,v)-14.5) for x in v)
        m=min(aday or kotu,key=kalan); alive.remove(m); silinen.append(m); tasinan.pop(m,None)
    return E,P,alive,tasinan,silinen
if __name__=='__main__':
    son=json.load(open('coz.json'))
    for k in ['stage99_tam','stage14_donus']:
        E,P,alive,tas,sil=coz(k); Q=[P[j] for j in alive]; mx=max(tam_olc(Q))
        son[k]=dict(E=E,Q=Q,sil=sil,tas={str(j):v for j,v in tas.items()},once=max(tam_olc(E)),sonra=mx)
        print(k,'en cok',son[k]['once'],'->',mx,'| yuva',len(E),'->',len(Q),'| tasinan',{j:(v[0]-E[j][0],v[1]-E[j][1]) for j,v in tas.items()},'| kalkan',sil,flush=True)
    json.dump(son,open('coz.json','w'))
