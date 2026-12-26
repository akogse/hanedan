import sys; sys.path.insert(0,'/tmp/h'); from oturt import *
def yama(i,f,x0,y0,kutu,kay,yum=18):
    """kutu (dunya x0,y0,x1,y1) icine (kay dx,dy) uzagindaki ayni topragi yumusak kenarla koyar"""
    px=lambda x,y:(int((x-x0)*f),int((y-y0)*f)); a=px(*kutu[:2]); b=px(*kutu[2:]); d=(int(kay[0]*f),int(kay[1]*f)); src=i[a[1]+d[1]:b[1]+d[1],a[0]+d[0]:b[0]+d[0]].copy(); m=np.zeros(src.shape[:2],np.float32); p=int(yum*1.6*f); cv2.rectangle(m,(p,p),(m.shape[1]-p,m.shape[0]-p),1.,-1); m=cv2.GaussianBlur(m,(0,0),yum*.8*f)[...,None]; i[a[1]:b[1],a[0]:b[0]]=(src*m+i[a[1]:b[1],a[0]:b[0]]*(1-m)).astype(np.uint8)
IS={'23':('/tmp/h/ky/es/11_ea.webp',(1200,742,.70),(-319.5,-453),'firtina'),'22':('/tmp/h/ky/es/12_8f.webp',(1235,697,.69),None,'gun'),'28':('/tmp/th/assets/tablo_stage14_donus_g.webp',(1440,737,.72),None,'mor')}
import re
t=open('/tmp/th/kaynak/oyun.js').read()
def kok(k):
    g=t[t.index(f'harita_{k}: {{',t.index('var TABLO')):][:900]; ex=int((re.search(r'ex: (\d+)',g) or [0,0])[1]); ey=int((re.search(r'ey: (\d+)',g) or [0,0])[1]); return ex,ey
for no,k in (('23','stage11_donus'),('22','stage12_tam'),('28','stage14_donus')):
    yol,(mx,my,s),_,ad=IS[no]; i=cv2.imread(yol); ex,ey=213,142; f=i.shape[1]/(2304+3*ex); x0,y0=-1.5*ex,-(160+ey)*1.5; print(no,k,i.shape,ex,ey,round(f,3))
    if no=='23': yama(i,f,x0,y0,(1235,690,1470,860),(250,0)); yama(i,f,x0,y0,(1105,672,1262,822),(-128,0),14)
    if no=='22': yama(i,f,x0,y0,(1205,600,1480,780),(-190,-13),14)
    r=oturt(i,mx,my,s,f,x0,y0,ad); cv2.imwrite(f'/tmp/h/ky/o{no}.jpg',r,[1,94]); p=lambda x,y:(int((x-x0)*f),int((y-y0)*f)); a=p(mx-230,my-230); b=p(mx+560,my+260); c=r[max(0,a[1]):b[1],a[0]:b[0]]; cv2.imwrite(f'/tmp/h/ky/oz{no}.jpg',cv2.resize(c,(1400,int(c.shape[0]*1400/c.shape[1])),interpolation=3),[1,92])
