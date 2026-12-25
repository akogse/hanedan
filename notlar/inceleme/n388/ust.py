import numpy as np,json,glob,cv2,os
C={}; 
for f in glob.glob('/tmp/h/sonuc/51805898615/coz-*/kare/*_coz.json'): C[os.path.basename(f)[:4]]=json.load(open(f))
json.dump(C,open('/tmp/h/coz.json','w'))
kare={os.path.basename(f)[:4]:f for f in glob.glob('/tmp/h/sonuc/51797123011/kahraman-*/veri/*_844.jpg')}
o=[]
hs=[f'h{n:02d}{k}' for n in range(1,17) for k in 'td']+['h99t']
for h in hs:
    im=cv2.imread(kare[h]); z=np.load(kare[h][:-3]+'npz'); I=json.loads(str(z['bilgi']))['I']; s=im.shape[1]/z['hud'].shape[1]
    im=cv2.resize(im,None,fx=800/im.shape[1],fy=800/im.shape[1],interpolation=cv2.INTER_AREA); s=800/z['hud'].shape[1]
    X=lambda x,y:(int(((x-I['vx'])*I['z']+I['ox'])*s),int(((y-I['vy'])*I['z']+I['oy'])*s))
    for i,q in enumerate(I['plaka']):
        d=C[h].get(str(i+1)); a=(int(115.5*q[2]*I['z']*s),int(64*q[2]*I['z']*s))
        if d:
            p=X(q[0]+d[0],q[1]+d[1]); cv2.line(im,X(q[0],q[1]),p,(0,255,255),1,cv2.LINE_AA); cv2.ellipse(im,p,a,0,0,360,(60,60,255),2,cv2.LINE_AA)
        else: p=X(q[0],q[1]); cv2.ellipse(im,p,a,0,0,360,(80,255,80),2,cv2.LINE_AA)
        cv2.putText(im,str(i+1),(p[0]-7,p[1]+5),0,.5,(0,0,0),3,cv2.LINE_AA); cv2.putText(im,str(i+1),(p[0]-7,p[1]+5),0,.5,(255,255,255),1,cv2.LINE_AA)
    cv2.putText(im,h,(560,30),0,.8,(0,0,0),4); cv2.putText(im,h,(560,30),0,.8,(255,255,255),2); o.append(im)
H=min(x.shape[0] for x in o); o=[x[:H] for x in o]
while len(o)%9: o.append(o[0]*0)
for s in range(0,len(o),9): cv2.imwrite(f'/tmp/h/ust{s//9}.jpg',np.vstack([np.hstack(o[s+r:s+r+3]) for r in(0,3,6)]),[1,88])
print(len(kare),H)
