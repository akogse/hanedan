"""Siyah zeminli efekt videosunu (yazıdan-videoya ışık efekti) ADD karışımlı sprite sayfasına çevirir.
kullanım: efekt_siyah.py video.mp4 cikti.webp KARE [--boy 360]
Çıktı: manifest json (frameWidth, frameHeight, frames, ax, ay: tepe karedeki ışık merkezi, sure: ms)."""
import sys, json, subprocess, tempfile, glob
import numpy as np
from PIL import Image
a=sys.argv[1:]; BOY=360
if '--boy' in a: i=a.index('--boy'); BOY=int(a[i+1]); del a[i:i+2]
vid,out,N=a[0],a[1],int(a[2])
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',vid]))
tmp=tempfile.mkdtemp()
subprocess.check_call(['ffmpeg','-v','error','-i',vid,'-vf',f'fps={N}/{dur}','-frames:v',str(N),f'{tmp}/f_%03d.png'])
F=[np.asarray(Image.open(p).convert('RGB')).astype(np.float32) for p in sorted(glob.glob(f'{tmp}/f_*.png'))]
# zemin gürültüsünü bastır: 10'un altı siyah
F=[np.clip((f-10)*255/245,0,255) for f in F]
lum=np.stack([f.max(-1) for f in F])
on=lum.max(0)>12
ys,xs=np.where(on); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
pad=6; y0=max(0,y0-pad); x0=max(0,x0-pad); y1=min(lum.shape[1],y1+pad); x1=min(lum.shape[2],x1+pad)
tepe=int(np.argmax([l.sum() for l in lum])); L=lum[tepe][y0:y1,x0:x1]
yy,xx=np.mgrid[y0:y1,x0:x1]; w=L**2+1e-6
cx=((xx*w).sum()/w.sum()-x0)/(x1-x0); cy=((yy*w).sum()/w.sum()-y0)/(y1-y0)
k=BOY/max(x1-x0,y1-y0); fw=round((x1-x0)*k); fh=round((y1-y0)*k)
cols=min(N,max(1,2048//fw)); rows=(N+cols-1)//cols
sh=Image.new('RGB',(cols*fw,rows*fh),(0,0,0))
for i,f in enumerate(F):
    im=Image.fromarray(f[y0:y1,x0:x1].astype(np.uint8)).resize((fw,fh),Image.LANCZOS)
    sh.paste(im,((i%cols)*fw,(i//cols)*fh))
sh.save(out,'WEBP',quality=88,method=6)
print(json.dumps({"frameWidth":fw,"frameHeight":fh,"frames":N,"ax":round(cx,3),"ay":round(cy,3),"sure":round(dur*1000*0.6)}))
