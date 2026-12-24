import os,cv2,numpy as np,subprocess
from PIL import Image
R='/home/claude/hanedan'; G='/tmp/b1/oyun'; os.system(f'rm -rf {G}; mkdir -p {G}/assets {G}/canli')
for f in os.listdir(R):
    if f not in('assets','canli','.git','notlar','teslim'): os.symlink(f'{R}/{f}',f'{G}/{f}')
for d in('assets','canli'):
    for f in os.listdir(f'{R}/{d}'): os.symlink(f'{R}/{d}/{f}',f'{G}/{d}/{f}')
Z=cv2.imread('/tmp/b1/zemin_tutam.png'); a=cv2.imread(f'{R}/assets/tablo_stage1_tam_e_a.webp'); b=cv2.imread(f'{R}/assets/tablo_stage1_tam_e_b.webp'); I=np.hstack([a,b]); H,W=I.shape[:2]
lo=cv2.resize(I,(Z.shape[1],Z.shape[0]),interpolation=cv2.INTER_AREA); d=cv2.absdiff(lo,Z).max(2); m=(d>5).astype(np.uint8); m=cv2.dilate(m,np.ones((9,9))); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),4); m=cv2.resize(m,(W,H))[:,:,None]
N=np.clip(I*(1-m)+cv2.resize(Z,(W,H),interpolation=cv2.INTER_CUBIC)*m,0,255).astype(np.uint8)
def yaz(p,i,**k): os.path.lexists(p) and os.remove(p); Image.fromarray(i).save(p,**k)
yaz(f'{G}/assets/tablo_stage1_tam_e_a.webp',N[:,:a.shape[1],::-1],quality=90); yaz(f'{G}/assets/tablo_stage1_tam_e_b.webp',N[:,a.shape[1]:,::-1],quality=90)
# on katman: otlar on sur dokusuna
z=np.load('/tmp/b1/on.npz'); import json; p=json.load(open('/tmp/p6/plan.json'))['stage1_tam']; s,ox,oy=p['s']*2,p['ox']*2+7,p['oy']*2+20
M=np.float32([[s,0,ox],[0,s,oy]]); c=cv2.warpAffine(z['c'],M,(1536,1024),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP).astype(float); al=cv2.warpAffine(z['a'],M,(1536,1024),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)/255.
for f,(x,y,w,h) in {'avlu_on':(492,620,752,332),'avlu_arka':(284,368,960,588)}.items():
    t=np.array(Image.open(f'{R}/assets/{f}.webp').convert('RGBA')).astype(float); q=al[y:y+h,x:x+w,None]; col=c[y:y+h,x:x+w,::-1]; A=t[:,:,3:]/255; oa=q+A*(1-q); rgb=(col*q+t[:,:,:3]*A*(1-q))/np.maximum(oa,1e-3)
    yaz(f'{G}/assets/{f}.webp',np.dstack([rgb,oa*255]).clip(0,255).astype(np.uint8),quality=92)
# video maskesi: degisen yer + kale kapali
k=cv2.imread(f'{R}/canli/tablo_stage1_tam_genis_maske.png',-1); print('maske',k.shape,k.dtype)
json.dump(dict(mh=k.shape),open('/tmp/b1/mk.json','w'))
Zs=cv2.resize(Z,(1536,1024),interpolation=cv2.INTER_AREA); Is=cv2.resize(I,(1536,1024),interpolation=cv2.INTER_AREA); dd=(cv2.absdiff(Zs,Is).max(2)>8).astype(np.uint8)
ka=np.zeros((1024,1536),np.uint8); kt=json.load(open('/tmp/p6/plan.json'))['stage1_tam']['kutu']; ka[kt[1]:kt[3],kt[0]:kt[2]]=1; dd=cv2.morphologyEx(dd,cv2.MORPH_OPEN,np.ones((5,5)))|ka; dd=cv2.dilate(dd,np.ones((61,61)))
c=dd[111:913,166:1370]; c=cv2.resize(c,(k.shape[1],k.shape[0]),interpolation=0); k=k.copy(); print('maske once',(k[:,:,3]>30).mean()); k[:,:,3]=(k[:,:,3]*(1-c)); k[c>0,:3]=0; print('sonra',(k[:,:,3]>30).mean())
p_=f'{G}/canli/tablo_stage1_tam_genis_maske.png'; os.remove(p_); cv2.imwrite(p_,k)

os.remove(f'{G}/kaynak'); os.system(f'cp -r {R}/kaynak {G}/kaynak'); q=open(f'{G}/kaynak/oyun.js',encoding='utf8').read(); i=q.index('var KTXT')
for f in('avlu_on','avlu_arka'):
    k_=f'"assets/{f}.webp":'; j=q.index(k_,i); q=q[:j]+f'"assets/{f}_yok.webp":'+q[j+len(k_):]
open(f'{G}/kaynak/oyun.js','w',encoding='utf8').write(q)


# oyun derlenmis index.html'den acilir
os.remove(f'{G}/assets/kale_buyuk.webp'); os.system(f'cp /tmp/b1/kale_buyuk.webp {G}/assets/')
import re
q=open(f'{R}/index.html',encoding='utf8').read(); os.path.lexists(f'{G}/index.html') and os.remove(f'{G}/index.html')
for f in('avlu_on','avlu_arka','kale_buyuk'):
    q,n_=re.subn(r'"assets/%s\.webp\?v=\w+":\["assets/ktx/%s\.ktx2[^\]]*\],'%(f,f),'',q); print('ktx',f,n_)
SL=json.load(open('/tmp/b1/yuva.json'))
i=q.index('stage1_tam_e",'); i=q.index('spots: [',i); e=q.index(']',i); q=q[:i]+'spots: ['+', '.join('b(%d, %d)'%tuple(b_) for a_,b_ in SL if b_)+q[e:]
k_='zk = KAIDE.doku(e.stage, M) ? null'; print('taban',q.count(k_)); q=q.replace(k_,'zk = KAIDE.doku(e.stage, M) || e.stage?.tablo?.plakaBoyali ? null')
k_='if (TB?.plakaBoyali) y.setAlpha(0.55);'; print('cift desen',q.count(k_)); q=q.replace(k_,'if (TB?.plakaBoyali) y.setAlpha(0);')
# yol sonu boyali yolun ortasindan kopru agzi ortasina
i=q.index('stage1_tam_e",'); i=q.index('paths: [[',i)+9; e=q.index(']]',i); pt=[tuple(map(float,m_)) for m_ in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',q[i:e])]; ys=json.load(open('/tmp/b1/yolson.json')); n_=min(range(len(pt)),key=lambda n:(pt[n][0]-ys[0][0])**2+(pt[n][1]-ys[0][1])**2)
pt=pt[:n_]+[tuple(p_) for p_ in ys]; q=q[:i]+', '.join('b(%d, %d)'%(round(a_),round(b_)) for a_,b_ in pt)+q[e:]; print('yol sonu',pt[-3:])
# KALE TUR: dalga basi kamera turu kaleyi ekrandan kesmez
k_='kis = (py, cy) => (N270AVLU.turEski ? cy : Math.max('; print('tur',q.count(k_)); q=q.replace(k_,'kUst = this.castle ? this.castle.y - this.castle.originY * this.castle.displayHeight - 14 / z + H / 2 / z : 1 / 0,\n      kis = (py, cy) => (N270AVLU.turEski ? cy : Math.min(Math.max(kUst, home[1]), Math.max(')
k_='Math.min(py + H / 2 / z - lo, cy)));'; print(q.count(k_)); q=q.replace(k_,'Math.min(py + H / 2 / z - lo, cy))));')
k_='let hy = N270AVLU.turEski ? home[1] : Math.min('; print(q.count(k_)); q=q.replace(k_,'let hy = N270AVLU.turEski ? home[1] : Math.min(Math.max(kUst, home[1]), ')
open(f'{G}/index.html','w',encoding='utf8').write(q)

os.system(f'cd {G} && patch -p1 -s index.html < /tmp/b1/ipad.patch && echo ipad ok')
