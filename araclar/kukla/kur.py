import cv2,numpy as np,glob,re,os,shutil
D='/tmp/h/kukla/'; shutil.rmtree(D+'v2',ignore_errors=True); os.makedirs(D+'v2')
def yol(P,n,v=6.68):
    P=np.array(P,float); L=[0]+list(np.cumsum(np.hypot(*np.diff(P,axis=0).T))); s=np.minimum(np.arange(n)*v,L[-1]); return np.stack([np.interp(s,L,P[:,0]),np.interp(s,L,P[:,1])],1)
F={k:sorted(glob.glob(D+f'f2/{k}_*.jpg')) for k in 'abc'}
Q={'a':yol([(610,893),(850,872),(920,770),(935,480)],len(F['a'])),'b':yol([(1385,430),(1400,690)],len(F['b']))}
j=[];x=[];y=[]
for l in open(D+'cek2.log'):
    m=re.match(r"c (\d+) .*?(\d+), (\d+), \d+\]",l)
    if m: j.append(int(m[1]));x.append(int(m[2]));y.append(int(m[3]))
n=len(F['c']); Q['c']=np.stack([np.interp(range(n),j,x),np.interp(range(n),j,y)],1)
W,H=512,288; i=0; oz=[]
for k in 'abc':
    q=Q[k]; q=np.stack([np.convolve(np.pad(q[:,z],6,'edge'),np.ones(13)/13,'valid') for z in (0,1)],1)
    if k=='c': q[:,0]-=40
    for f,(a,b) in zip(F[k],q):
        im=cv2.imread(f); cx=.72*a+430; cy=.72*b+192-60; x0=min(max(0,cx-W/2),2520-W); y0=min(max(0,cy-H/2),1080-H); A=np.float32([[2.5,0,-2.5*x0],[0,2.5,-2.5*y0]]); c=cv2.warpAffine(im,A,(1280,720),flags=cv2.INTER_CUBIC); cv2.imwrite(f'{D}v2/{i:03d}.jpg',c,[1,95]); i+=1
        oz.append((k,c))
print({k:len(v) for k,v in F.items()},i); z={k:[c for kk,c in oz if kk==k] for k in 'abc'}
s=[z['a'][8],z['a'][20],z['a'][45],z['a'][65],z['b'][10],z['b'][28],z['c'][12],z['c'][32],z['c'][38],z['c'][42],z['c'][46],z['c'][54]]
cv2.imwrite(D+'v2.jpg',np.vstack([np.hstack([cv2.resize(t,(640,360)) for t in s[r:r+4]]) for r in (0,4,8)]))
