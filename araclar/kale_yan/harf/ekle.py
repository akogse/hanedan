"""altin_harfler.png -> assets/rakamlar_altin.webp ikinci sira; RAKAM girdilerini yazar."""
import numpy as np,os,json
from PIL import Image
K=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(os.path.dirname(K))); p=R+'/assets/rakamlar_altin.webp'
a=Image.open(p).convert('RGBA').crop((0,0,2210,191)); h=Image.open(K+'/altin_harfler.png').convert('RGBA'); f=181/259; T=329  # 8'in boyu ve taban cizgisi
KUTU={'K':(330,505,71,329),'M':(616,817,70,329),'B':(928,1092,71,329),'₺':(1204,1349,70,329),'$':(1460,1584,60,339),'€':(1695,1852,70,329),'£':(1964,2105,70,329),'∞':(2216,2387,135,264)}
o=Image.new('RGBA',(2210,404)); o.paste(a,(0,0)); x=4; g={}
for k,(x0,x1,y0,y1) in KUTU.items():
    c=h.crop((x0-3,y0-3,x1+4,y1+4)); w,hh=round(c.width*f),round(c.height*f); o.paste(c.resize((w,hh),Image.LANCZOS),(x,196)); m=round(3*f); w-=2*m; hh-=2*m; g[k]=[x+m,196+m,w,hh,round(w/180,4),round(hh/180,4),round((y1-T)*f/180,4)]; x+=w+2*m+6
o.save(p,lossless=True,method=6); print(json.dumps(g,ensure_ascii=False)[1:-1])
