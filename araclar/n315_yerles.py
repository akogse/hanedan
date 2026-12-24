# N315: kale ayak izini BOYALI avlu zemini poligonuna gore yerlestir. python -X utf8 -E araclar/n315_yerles.py <stageN_tur> [G_ust]
# F (kopru ayagi) avlu kapisi esigine <= R br; G en buyuk: ayak izi (sprite alt %38 opak) >= %90 zemin poligonu icinde. Cikti: en iyi F,G, ayak izi/zemin dolulugu.
import sys,os,re,json; import numpy as np; from PIL import Image
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); k=sys.argv[1]; Gust=float(sys.argv[2]) if len(sys.argv)>2 else 1100; R=float(os.environ.get('R','20'))
s=open(os.path.join(KOK,'kaynak/oyun.js'),encoding='utf-8').read(); i=s.index('  harita_%s: {'%k); b=s[i:s.index('\n  },\n',i)]
m=re.search(r'avlu: \{ dx: (-?\d+), dy: (-?\d+), ankraj: \{ x: ([\d.]+), y: ([\d.]+) \}.*?kapi: \{ x: ([\d.]+), y: ([\d.]+).*?poli: (\[\[.*?\]\])',b)
dx,dy,ax,ay,kx,ky=map(float,m.group(1,2,3,4,5,6)); poli=np.array(json.loads(m.group(7))); F0=(ax+dx,ay+dy)
KF=(0.115,0.915); sp=np.asarray(Image.open(os.path.join(KOK,'assets/kale_buyuk.webp')).convert('RGBA'))[:,:,3]>40
ys,xs=np.nonzero(sp); sel=(ys>1200*0.62); ys=ys[sel][::29]; xs=xs[sel][::29]; u=xs/1200.0; v=ys/1200.0
class _P:
    def __init__(s,poly): s.p=poly
    def contains_points(s,pts):
        x=pts[:,0]; y=pts[:,1]; c=np.zeros(len(pts),bool); n=len(s.p); j=n-1
        for i in range(n):
            xi,yi=s.p[i]; xj,yj=s.p[j]; c^=((yi>y)!=(yj>y))&(x<(xj-xi)*(y-yi)/(yj-yi+1e-12)+xi); j=i
        return c
P=_P(poli); xmin,ymin=poli.min(0); xmax,ymax=poli.max(0)
gx,gy=np.meshgrid(np.arange(xmin,xmax,6),np.arange(ymin,ymax,6)); zem=P.contains_points(np.c_[gx.ravel(),gy.ravel()]); zpts=np.c_[gx.ravel(),gy.ravel()][zem]
def olc(F,G):
    L=F[0]-KF[0]*G; T=F[1]-KF[1]*G; pts=np.c_[L+u*G,T+v*G]; ic=P.contains_points(pts).mean()
    # zemin dolulugu: ayak izi taban kutusu icindeki zemin noktalari
    fx=L+u*G; fy=T+v*G; 
    from scipy.spatial import cKDTree
    d,_=cKDTree(np.c_[fx,fy]).query(zpts); dol=(d<14).mean()
    return ic,dol
# esik adaylari: kapi merkezine en yakin zemin sinir noktalari (poligon kenari uzerinde 5 br adim)
bd=[]
for a,c in zip(poli,np.roll(poli,-1,0)):
    n=int(np.hypot(*(c-a))/5)+1
    for t in np.linspace(0,1,n,endpoint=False): bd.append(a+(c-a)*t)
bd=np.array(bd); dk=np.hypot(bd[:,0]-kx,bd[:,1]-ky); esik=bd[np.argsort(dk)[:60]]
best=None
for G in np.arange(Gust,350,-20):
    for e in esik[::6]:
        for ddx in range(-int(R),int(R)+1,10):
            for ddy in range(-int(R),int(R)+1,10):
                F=(e[0]+ddx,e[1]+ddy)
                if np.hypot(ddx,ddy)>R: continue
                ic,dol=olc(F,G)
                if ic>=0.90 and (best is None or G>best[0] or (G==best[0] and dol>best[3])): best=(G,F,ic,dol)
    if best and best[0]==G: break
print(k,'eski F',F0,'kapi',(kx,ky),'-> en iyi G %.0f F (%.0f,%.0f) ic %.2f zemin dolulugu %.2f'%(best[0],best[1][0],best[1][1],best[2],best[3]) if best else 'YOK','| eski G dolulugu',[round(x,2) for x in olc(F0,815)])
