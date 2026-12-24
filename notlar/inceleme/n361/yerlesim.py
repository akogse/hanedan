import cv2,numpy as np,json
from PIL import Image
W=.8366; z=cv2.imread('zemin.png').astype(np.float32); z=cv2.GaussianBlur(z,(0,0),2.5); d=z[:,:,2]-z[:,:,1]
# boyali yol: kirmizi-yesil farki, yol icinden baslayan bolge
m=((d>14)&(z[:,:,2]<200)).astype(np.uint8); m[:660]=0; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((11,11)))
n,l,s,c=cv2.connectedComponentsWithStats(m); r=np.zeros_like(m)
for sx,sy in ((860,1330),(1350,960),(1754,960),(2100,1250),(1580,712),(200,1330)):
    q=l[sy-20:sy+20,sx-20:sx+20]; q=q[q>0]
    if q.size: r|=(l==np.bincount(q).argmax()).astype(np.uint8)
PL=json.load(open('plaka_simdi.json'))
for p in PL: cv2.ellipse(r,tuple(p),(84,52),0,0,360,0,-1)
r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((31,31))); cv2.imwrite('yolmaske.png',r*255)
dt=cv2.distanceTransform(1-r,2,5)
RX,RY,PAY=106,52,10   # en genis kule ayak izi (maden_3 +-124 birim), 2x tuval
t=np.linspace(0,2*np.pi,72); EL=np.stack([RX*np.cos(t),RY*np.sin(t)],1)
def yol(p): q=(EL+p).astype(int); return dt[q[:,1].clip(0,2047),q[:,0].clip(0,3071)].min()-PAY
im=np.array(Image.open('/home/claude/hanedan/assets/kule_gozcu_3.webp').convert('RGBA').resize((int(222*W),int(355*W))))[:,:,3]>120
H,Wd=im.shape; AR=im.sum()
def ort(P):
    o=[]
    for i,p in enumerate(P):
        c=np.zeros_like(im)
        for j,q in enumerate(P):
            if q[1]>p[1]:
                dx,dy=int(q[0]-p[0]),int(q[1]-p[1])
                if abs(dx)<Wd and dy<H:
                    a=max(0,dx);b=min(Wd,Wd+dx); c[dy:,a:b]|=im[:H-dy,a-dx:b-dx]
        o.append(100*(c&im).sum()/AR)
    return np.array(o)
if __name__=='__main__':
    ad='A B C E F G H I J K L'.split(); P0=np.array([(1438,678),(1892,712),(1564,806),(1552,1034),(1196,1028),(1010,1176),(1440,1200),(1258,1376),(1716,1312),(1950,1180),(1900,938)],float)
    P=np.array([(1431,664),(1928,712),(1574,832),(1574,1062),(1190,1050),(1040,1200),(1430,1272),(1250,1384),(1756,1342),(1985,1158),(1914,940)],float)
    P=P.round(); print({a:tuple(map(int,p)) for a,p in zip(ad,P)}); print('yola pay px(2x)',[int(yol(p)+PAY) for p in P]); print('ortme',ort(P).round()); json.dump({a:[int(v) for v in p] for a,p in zip(ad,P)},open('yer.json','w'))
    v=cv2.imread('zemin.png'); v[r>0]=(v[r>0]*.6+np.array([0,0,255])*.4).astype(np.uint8)
    for a,p in zip(ad,P): cv2.ellipse(v,(int(p[0]),int(p[1])),(RX,RY),0,0,360,(0,255,255),4); cv2.putText(v,a,(int(p[0])-15,int(p[1])+15),0,1.6,(0,255,255),4)
    cv2.imwrite('kare/yy.jpg',v[560:1560,700:2400])
