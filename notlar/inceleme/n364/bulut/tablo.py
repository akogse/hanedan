import re,sys,numpy as np
from PIL import Image
R='/home/user/hanedan-n336'
s=open(R+'/kaynak/oyun.js',encoding='utf-8').read()
im=np.array(Image.open(R+'/assets/kule_gozcu_3.webp').convert('RGBA').resize((222,355)))[:,:,3]>120
def harita():
    for m in re.finditer(r'\n  (harita_\w+): \{',s):
        i=m.start(); j=s.index('\n  },',i); t=s[i:j]
        q=re.search(r'\n    spots: \[(.*?)\]',t,re.S)
        if q: yield m[1],[(int(float(a)),int(float(b))) for a,b in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',q[1])]
def olc(P):
    o=[0]*len(P)
    for i,p in enumerate(P):
        c=np.zeros((355,222),bool)
        for k,q in enumerate(P):
            if k==i or (q[1],k)<(p[1],i): continue
            dx,dy=q[0]-p[0],q[1]-p[1]
            if abs(dx)>=222 or dy>=355: continue
            x0,x1=max(0,dx),min(222,222+dx); c[dy:355,x0:x1]|=im[0:355-dy,x0-dx:x1-dx]
        o[i]=round(100*float((c&im).sum()/im.sum()))
    return o
if __name__=='__main__':
    n=0;kotu=[]
    for k,P in harita():
        o=olc(P); a=[(i,v) for i,v in enumerate(o) if v>15]; n+=1
        if a: kotu.append((k,len(P),max(o),a))
    print('harita',n,'asan',len(kotu))
    for k,l,mx,a in kotu: print(k,'yuva',l,'en cok',mx,'asanlar',a)
