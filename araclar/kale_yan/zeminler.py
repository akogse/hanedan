import cv2,numpy as np,re,sys
s=open('/tmp/th/kaynak/oyun.js').read(); a=s.index('var TABLO = {'); t=s[a:s.index('var TABLO_VIDEO')]; G=dict(re.findall(r'\n  (harita_\w+): \{\n(.*?)\n  \},(?=\n)',t,re.S))
def bilgi(k):
    g=G['harita_'+k]; r=dict(img=re.search(r'img: "(\w+)"',g)[1]); 
    for q in ('ex','ey','y0','sw','sh'):
        m=re.search(r'\n    %s: (-?\d+)'%q,g); r[q]=int(m[1]) if m else 0
    r['spots']=[(float(x),float(y)) for x,y in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',re.search(r'spots: \[([^\n]*)',g)[1])]
    P=re.search(r'paths: \[(.*?)\],?\n',g,re.S)[1]; r['paths']=[[(float(x),float(y)) for x,y in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',p)] for p in P.split('],')]
    m=re.search(r'takim: \{ acik: 1, x: ([\d.]+), y: ([\d.]+), g: ([\d.]+)',g); r['takim']=tuple(map(float,m.groups())); return r
def ciz(k,kutu=None,yol='/tmp/th/assets/'):
    b=bilgi(k); i=cv2.imread(yol+b['img']+'.webp'); W=2304+3*b['ex']; f=i.shape[1]/W; x0=-1.5*b['ex']; y0=-(b['y0']+b['ey'])*1.5; X=lambda x,y:(int((x-x0)*f),int((y-y0)*f))
    for x,y in b['spots']: cv2.ellipse(i,X(x,y+22),(int(126*f),int(68*f)),0,0,360,(0,255,0),max(2,int(3*f)))
    for p in b['paths']:
        q=np.int32([X(*z) for z in p]); cv2.polylines(i,[q],False,(255,0,255),max(2,int(3*f)))
    x,y,g=b['takim']; cv2.circle(i,X(x,y),int(14*f),(0,0,255),-1)
    for v in range(-800,3800,100):
        if v>x0: cv2.line(i,(X(v,0)[0],0),(X(v,0)[0],i.shape[0]),(0,255,255) if v%500==0 else (110,110,110),max(1,int((2 if v%500==0 else 1)*f)))
        if v<2000 and v>y0: cv2.line(i,(0,X(0,v)[1]),(i.shape[1],X(0,v)[1]),(0,255,255) if v%500==0 else (110,110,110),max(1,int((2 if v%500==0 else 1)*f)))
    x1,y1,x2,y2=kutu or (x-700,y-520,x+1150,y+520); a=X(max(x1,x0),max(y1,y0)); c=X(x2,y2); i=i[a[1]:c[1],a[0]:c[0]]; i=cv2.resize(i,(1000,int(1000*i.shape[0]/i.shape[1]))); cv2.putText(i,f'{k} F({x:.0f},{y:.0f}) W{x0:.0f}..{x0+W:.0f}',(10,36),0,1.0,(255,255,255),3); return i
if __name__=='__main__':
    L=[ciz(k) for k in sys.argv[2:]]; h=max(q.shape[0] for q in L); L=[cv2.copyMakeBorder(q,0,h-q.shape[0],0,6,cv2.BORDER_CONSTANT) for q in L]; 
    if len(L)%2: L.append(L[0]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[j:j+2]) for j in range(0,len(L),2)]),[1,88])
