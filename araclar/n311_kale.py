# N311: yeni avlu icin kaleMax/kaleMin (n277_kale_ara kuraliyla, TABLO metninden). python -X utf8 -E araclar/n311_kale.py <stageN_tur> [ankraj_dx ankraj_dy]
import sys,os,re,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from PIL import Image; import n277_kale_ara as N
KOK=N.KOK; k=sys.argv[1]; s=open(os.path.join(KOK,'kaynak/oyun.js'),encoding='utf-8').read(); i=s.index('  harita_%s: {'%k); b=s[i:s.index('\n  },\n',i)]
av=re.search(r'avlu: \{ dx: (-?\d+), dy: (-?\d+), ankraj: \{ x: ([\d.]+), y: ([\d.]+) \}.*?kapi: \{ x: ([\d.]+), y: ([\d.]+)(?:, gen: [\d.]+)? \}.*?poli: (\[\[.*?\]\]), onsur: \{ img: "[^"]+", x: ([\d.]+), y: ([\d.]+), w: ([\d.]+), h: ([\d.]+)',b)
dx,dy,ax,ay,kx,ky=int(av.group(1)),int(av.group(2)),*map(float,av.group(3,4,5,6)); poli=json.loads(av.group(7)); ox,oy,ow,oh=map(float,av.group(8,9,10,11))
spots=[(float(x),float(y)) for x,y in re.findall(r'b\((-?[\d.]+), ?(-?[\d.]+)\)',re.search(r'spots: \[(.*?)\],\n',b,re.S).group(1))]
pm=re.search(r'paths: \[\[(.*?)\]\],',b,re.S).group(1); paths=[[(float(x),float(y)) for x,y in re.findall(r'b\((-?[\d.]+), ?(-?[\d.]+)\)',P)] for P in re.split(r'\],\s*\[',pm)]
F=(ax+dx,ay+dy); iw=json.load(open(os.path.join(KOK,f'notlar/inceleme/n270/{k.replace("harita_","")}/avlu.json'),encoding='utf-8'))['avlu_ic_genislik_dunya']
sp=np.asarray(Image.open(os.path.join(KOK,'assets/kale_buyuk.webp')).convert('RGBA'))[:,:,3]>40; sp[:int(1200*0.80)]=False; ys,xs=np.nonzero(sp); ys=ys[::37]; xs=xs[::37]
yol=[q for P in paths for q in P if ((q[0]-kx)**2+(q[1]-ky)**2)**0.5>220]
def kontrol(G,F=F):
    L=F[0]-N.KF[0]*G; T0=F[1]-N.KF[1]*G
    n=sum(1 for yy,xx in zip(ys,xs) if (lambda q:N.ic(q,poli) or (ox<=q[0]<=ox+ow and oy<=q[1]<=oy+oh))((L+xx/1200*G,T0+yy/1200*G)))
    if n/len(ys)<0.97: return 'taban avlu disi (<%%97): %.0f%%'%(100*n/len(ys))
    bx0,by0,bx1,by1=L+N.BB[0]*G,T0+N.BB[1]*G,L+N.BB[2]*G,T0+N.BB[3]*G
    for (sx,sy) in spots:
        if bx0<sx+120 and bx1>sx-120 and by0<sy+75 and by1>sy-352: return 'yuva ortusmesi (%d,%d)'%(sx,sy)
    fx0,fy0,fx1,fy1=bx0,T0+0.62*G,bx1,by1
    for (qx,qy) in yol:
        if bx0<=qx<=bx1 and qy>=fy0 and qy<=by1: return 'yol kalenin onunde'
        ddx=max(fx0-qx,0,qx-fx1); ddy=max(fy0-qy,0,qy-fy1)
        if (ddx*ddx+ddy*ddy)**0.5<113: return 'G8g yol mesafesi'
    return None
lo,hi=300.0,2000.0
print('F',F,'ic gen',iw)
if kontrol(lo): print('kaleMax YOK:',kontrol(lo)); sys.exit()
while hi-lo>2:
    mid=(lo+hi)/2
    if kontrol(mid): hi=mid
    else: lo=mid
gmax=int(lo); print('kaleMax',gmax,'sinirlayici',kontrol(gmax+6),'kaleMin',int(0.9*iw/0.95))
for G in (815,940,*[float(a) for a in sys.argv[2:]]): print('G',G,'->',kontrol(G) or 'SIGAR')
