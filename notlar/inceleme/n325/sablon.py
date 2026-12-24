import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageChops
W,H=1536,1024; s=.76; ox,oy=262,14
T=lambda p:(p[0]*s+ox,p[1]*s+oy)
k=Image.open('/tmp/n315/kale_buyuk.webp').convert('RGBA').resize((912,912),Image.LANCZOS)
bg=(128,128,128)
C=Image.new('RGBA',(W,H),(0,0,0,0)); C.paste(k,(ox,oy),k)
a=Image.new('RGB',(W,H),bg); a.paste(C,(0,0),C); a.save('Avlu_Normal/1_kale.png')
P=[np.array(p,float) for p in [(-50,880),(560,1285),(1375,880),(790,535)]]
def chaikin(p,c):
    o=[]
    for i in range(len(p)):
        x,y=p[i],p[(i+1)%len(p)]; o+= [x+(y-x)*c,y-(y-x)*c]
    return o
r=chaikin(P,.16)
for _ in range(4): r=chaikin(r,.25)
# sik ornekle
q=[]
for i in range(len(r)):
    x,y=r[i],r[(i+1)%len(r)]; n=max(1,int(np.hypot(*(y-x))//6)); q+=[x+(y-x)*t/n for t in range(n)]
q=np.array(q); cen=np.array([647,860]); h=80
front=lambda p:p[1]> 880
opn=lambda p: 118<p[0]<282 and p[1]>930
fl=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(fl); d.polygon([T(p) for p in q],fill=(214,196,150,255))
back=Image.new('RGBA',(W,H),(0,0,0,0)); fr=back.copy(); db,df=ImageDraw.Draw(back),ImageDraw.Draw(fr)
for i in range(len(q)):
    p,n=q[i],q[(i+1)%len(q)]
    if opn(p) or opn(n): continue
    D=df if front(p) else db; col=(60,120,235,255) if front(p) else (40,70,150,255)
    D.polygon([T(p),T(n),T((n[0],n[1]-h)),T((p[0],p[1]-h))],fill=col)
    D.line([T((p[0],p[1]-h)),T((n[0],n[1]-h))],fill=(200,225,255,255),width=5)
b=Image.new('RGBA',(W,H),bg+(255,)); b.alpha_composite(fl); b.alpha_composite(back)
g=C.copy(); g.putalpha(g.getchannel('A').point(lambda v:int(v*.62))); b.alpha_composite(g); b.alpha_composite(fr)
d=ImageDraw.Draw(b); 
pts=[p for p in q if opn(p)]; 
pts.sort(key=lambda p:p[0])
for e in (pts[0],pts[-1]): 
    x,y=T(e); d.rectangle((x-13,y-h*s-26,x+13,y+6),fill=(255,150,20,255))
b.convert('RGB').save('Avlu_Normal/2_yerlesim.png')
im=Image.open('/tmp/gelen10/harita10_tam_avlu_duzeltilmis.png').convert('RGB').crop((1020,330,1420,620)); im.resize((1200,870),Image.LANCZOS).save('Avlu_Normal/3_duvar_dokusu.png')
print([tuple(np.round(T(e)).tolist()) for e in (pts[0],pts[-1])], T(q.min(0)),T(q.max(0)))
b2=Image.new('RGBA',(W,H),bg+(255,)); b2.alpha_composite(fl); b2.alpha_composite(back); b2.alpha_composite(fr)
d=ImageDraw.Draw(b2)
for e in (pts[0],pts[-1]):
    x,y=T(e); d.rectangle((x-13,y-h*s-26,x+13,y+6),fill=(255,150,20,255))
b2.convert('RGB').save('Avlu_Normal/1_avlu_hatti.png')
import os; os.path.exists('Avlu_Normal/1_kale.png') and os.remove('Avlu_Normal/1_kale.png')
