import sys,json,cv2,numpy as np; sys.path.insert(0,'/tmp/avlu_gelen')
from PIL import Image
import tak
D=json.load(open('/tmp/p6/d.json')); N=tak.takim()
P={"stage1_tam":((1925,698),1050,None,[]),"stage1_donus":((1915,690),1040,"gece",[]),"stage2_donus":((1945,560),1010,"firtina",[]),
"stage6_tam":((2085,678),900,"firtina",[]),"stage6_donus":((2090,690),895,"kar",[]),"stage12_donus":((1795,655),1037,"kar",[6]),"stage16_tam":((1960,605),980,"gece",[5])}
kd=Image.open('/tmp/v4/kaide.png').convert('RGBA'); kd=kd.crop(kd.getchannel('A').getbbox())
out={}; c=[]
for k,(F,G,hv,at) in P.items():
    d=D[k]; f=lambda p:((p[0]-d['x0'])*d['z'],(p[1]-d['y0'])*d['z'])
    allp=np.array([q for p in d['paths'] for q in p]); allp=allp[allp[:,0]<F[0]+30] if k!="stage5_tam" else allp
    t=Image.open(f'/tmp/hava/takim_{hv}.png').convert('RGBA') if hv else N
    s=G*d['z']/912; t=t.resize((round(t.width*s),round(t.height*s)),1); fx,fy=f(F); ox,oy=round(fx-375*s),round(fy-868*s)
    L=Image.new('L',(1536,1024),0); L.paste(t.getchannel('A'),(ox,oy)); A=np.array(L)>60
    keep=[]
    for n,q in enumerate(d['spots'],1):
        x,y=f(q); y+=8; dist=np.hypot(allp[:,0]-q[0],allp[:,1]-q[1]).min(); cov=A[max(0,int(y-22)):int(y+22),max(0,int(x-44)):int(x+44)].mean()
        r="CIK" if n in at else "UZAK" if dist>300 else "KALE" if cov>.03 else ""
        if r: print(k,n,q,round(dist),round(float(cov),2),r)
        else: keep.append((round(x),round(y)))
    i=Image.open(f'/tmp/p6/{k}.png').convert('RGBA'); kk=kd.resize((90,round(90*kd.height/kd.width)),3)
    for x,y in keep: i.alpha_composite(kk,(x-45,y-kk.height//2))
    b=Image.new('RGBA',i.size,(0,0,0,0)); b.paste(t,(ox,oy)); i.alpha_composite(b); i.convert('RGB').save(f'/tmp/p6/M_{k}.jpg',quality=90)
    ys,xs=np.where(A); out[k]=dict(F=[round(fx),round(fy)],G=G,Fw=F,yuva=keep,kutu=[int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())],s=s,ox=ox,oy=oy); print(k,out[k]['F'],out[k]['kutu'],len(keep))
    m=cv2.imread(f'/tmp/p6/M_{k}.jpg'); cv2.putText(m,k,(20,40),0,1.2,(255,255,255),3); c.append(cv2.resize(m,(1000,667),interpolation=3))
json.dump(out,open('/tmp/p6/plan.json','w'))
c=c+[np.zeros_like(c[0])]*(len(c)%2)
cv2.imwrite("/tmp/p6/PL.jpg",np.vstack([np.hstack(c[r*2:r*2+2]) for r in range(len(c)//2)]),[1,86])
