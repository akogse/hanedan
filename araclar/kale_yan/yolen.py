import sys; sys.path.insert(0,'/tmp/h'); import cv2,numpy as np,re
from zeminler import G
import zeminler as Z
s=Z.s; out=[]
for k in G:
    k=k[7:]
    if 'takim: { acik: 1' not in G['harita_'+k]: continue
    g=G['harita_'+k]; g=re.sub(r'\n    yan:[^\n]*','',g); img=(re.search(r'\n    img: "(\w+)"',g) or re.search(r'img: "(\w+)"',g))[1]; q=lambda n:int((re.search(r'\n    %s: (-?\d+)'%n,g) or [0,0])[1]); ex,ey,y0=q('ex'),q('ey'),q('y0')
    i=cv2.imread('/tmp/th/assets/'+img+'.webp')
    if i is None: continue
    f=i.shape[1]/(2304+3*ex); X0,Y0=-1.5*ex,-(y0+ey)*1.5; L=cv2.cvtColor(cv2.GaussianBlur(i,(0,0),2.2*f),cv2.COLOR_BGR2LAB).astype(np.float32)
    P=re.search(r'paths: \[(.*?)\],?\n',g,re.S)[1].split('],')[0]; p=np.array([(float(a),float(b)) for a,b in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',P)]); W=[]
    for a in range(6,len(p)-8,2):
        d=p[a+1]-p[a-1]; d/=np.hypot(*d)+1e-6; n=np.array((-d[1],d[0])); t=np.arange(-130,131,2); xy=((p[a]+n*t[:,None]-(X0,Y0))*f).astype(int)
        if (xy<0).any() or (xy[:,0]>=i.shape[1]).any() or (xy[:,1]>=i.shape[0]).any(): continue
        c=L[xy[:,1],xy[:,0]]; o=c[abs(t)<8].mean(0); dis=np.vstack([c[(t<-95)],c[(t>95)]]).mean(0); v=dis-o; u=np.hypot(*v[1:]) ; N=np.linalg.norm(v)
        if N<9: continue
        r=((c-o)@v)/(N*N); m=65; l=m
        while l>0 and r[l-1]<.5: l-=1
        h=m
        while h<len(t)-1 and r[h+1]<.5: h+=1
        W.append((h-l)*2)
    if W: out.append((round(float(np.median(W))),k,len(W)))
for z in sorted(out): print(z)
