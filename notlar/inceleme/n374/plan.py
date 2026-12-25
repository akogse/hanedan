import cv2,numpy as np,json
from PIL import Image
A='/tmp/wz/assets/'; W0=3679.; Z=1536/W0; X0=-(W0-2304)/2; Y0=(1920/2-432)-1024/Z/2; k=Z/.53333
old=lambda x,y:((x/.533333-288-X0)*Z,(y/.533333-432-Y0)*Z)
P={
'stage7_tam':dict(ad='harita13_t',no=13,h='',F=(118,470),s=.45,spots=[(608,310),(470,530),(736,421),(943,389),(580,653),(743,709),(955,714),(1130,712),(395,690),(1172,208)]),
'stage7_donus':dict(ad='harita15_d',no=15,h='_gece',F=(112,466),s=.445,spots=[(588,302),(440,525),(705,419),(945,398),(553,652),(707,713),(895,714),(1075,714),(385,690),(1165,205)]),
'stage9_tam':dict(ad='harita17_t',no=17,h='_firtina',F=(112,655),s=.5,spots=[(1226,238),(1122,394),(1265,388),(1331,563),(1210,642),(455,745),(605,706),(919,734),(1062,727),(660,330),(830,330)])}
def takim(h):
    T=Image.new('RGBA',(1536,1024)); ac=lambda f:Image.open(A+f+h+'.webp').convert('RGBA'); T.alpha_composite(ac('avlu_arka'),(284,368)); T.alpha_composite(ac('kale_buyuk').resize((912,912),1),(262,14)); T.alpha_composite(ac('avlu_dir'),(308,640)); T.alpha_composite(ac('avlu_on'),(492,620)); return T
im=Image.open('/home/claude/hanedan/assets/kule_gozcu_3.webp').convert('RGBA')
if __name__=='__main__':
  for key,p in P.items():
    r=cv2.imread(f'/tmp/p6/{key}.png')[:1024]; w,h=round(1536*k),round(1024*k); ox,oy=[round(v) for v in old(0,0)]; c=np.full((1024,1536,3),128,np.uint8); c[oy:oy+h,ox:ox+w]=cv2.resize(r,(w,h),interpolation=cv2.INTER_AREA); cv2.imwrite(f'/tmp/p9/{key}_s.png',c); 
    if key=='stage7_tam': print('kutu',ox,oy,w,h,'k',k,'G',{q:round(P[q]['s']*912/.53333) for q in P})
    s=p['s']*k; F=old(*p['F']); C=takim(p['h']); C=C.resize((round(1536*s),round(1024*s)),1); v=Image.fromarray(c[:,:,::-1]).convert('RGBA'); v.alpha_composite(Image.new('RGBA',(1,1))); pos=(round(F[0]-367.2*s),round(F[1]-847.4*s)); L=Image.new('RGBA',(1536,1024)); L.paste(C,pos); v.alpha_composite(L); a=np.array(v.convert('RGB'))[:,:,::-1].copy(); np.save(f'/tmp/p9/{key}_a.npy',np.array(L)[:,:,3])
    v=Image.fromarray(a[:,:,::-1]).convert('RGBA'); R=k*.53333; t=im.resize((round(222*R),round(355*R)),1)
    for x,y in sorted(p['spots'],key=lambda q:q[1]):
        X,Y=old(x,y); d=Image.new('RGBA',(1536,1024)); d.paste(t,(round(X-111*R),round(Y-(280+25)*R))); v.alpha_composite(d)
    a=np.array(v.convert('RGB'))[:,:,::-1].copy()
    for i,(x,y) in enumerate(p['spots']): X,Y=old(x,y); cv2.ellipse(a,(round(X),round(Y)),(round(126*R),round(62*R)),0,0,360,(0,255,0),2); cv2.putText(a,str(i+1),(round(X)-6,round(Y)+6),0,.6,(0,255,0),2)
    # telefon gorus alani 2.33 ve 2.16
    for or_,col in((2.333,(0,255,255)),(2.164,(255,255,0))): vh=1536/or_; b=old(0,832 if key!='stage9_tam' else 835)[1]; cv2.rectangle(a,(2,round(b-vh)),(1533,round(b)),col,2); hs=1536/2.333/1080 if or_>2.2 else vh/1080; cv2.line(a,(0,round(b-vh+130*hs)),(1030,round(b-vh+130*hs)),col,1)
    cv2.imwrite(f'/tmp/h/pl_{key}.jpg',a,[1,90])
