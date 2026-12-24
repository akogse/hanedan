# N315 madde 3b: kale AYAK IZI boyali avlu ZEMIN poligonuna gore (TABLO.avlu.poli) dogru yerde mi? python -X utf8 -E araclar/n315_kilit.py <stageN_tur>|hepsi [G ...]
# kural: (a) ayak izi (sprite alt %38 opak) >= %90 zemin poligonu ICINDE (on sur kutusu sayilmaz), (b) zeminin >= %60'i ayak izi ile dolu (14 br icinde), (c) kopru ucu F zemin siniri ile <= 20 br ve kapi merkezine <= 150 br.
# G verilmezse TABLO.avlu.kaleG; birden fazla G (ekrana gore kucuk G) verilirse hepsi sinanir.
import sys,os,re,json; import numpy as np; from PIL import Image
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); KF=(0.115,0.915)
class _P:
    def __init__(s,poly): s.p=poly
    def contains_points(s,pts):
        x=pts[:,0]; y=pts[:,1]; c=np.zeros(len(pts),bool); n=len(s.p); j=n-1
        for i in range(n):
            xi,yi=s.p[i]; xj,yj=s.p[j]; c^=((yi>y)!=(yj>y))&(x<(xj-xi)*(y-yi)/(yj-yi+1e-12)+xi); j=i
        return c
def _tb(k):
    s=open(os.path.join(KOK,'kaynak/oyun.js'),encoding='utf-8').read(); i=s.index('  harita_%s: {'%k); b=s[i:s.index('\n  },\n',i)]
    m=re.search(r'avlu: \{ dx: (-?\d+), dy: (-?\d+), ankraj: \{ x: ([\d.]+), y: ([\d.]+) \}.*?kapi: \{ x: ([\d.]+), y: ([\d.]+).*?poli: (\[\[.*?\]\])',b)
    if not m: return None
    g=re.search(r'kaleG: (\d+)',b)
    dx,dy,ax,ay,kx,ky=map(float,m.group(1,2,3,4,5,6)); return dict(F=(ax+dx,ay+dy),kapi=(kx,ky),poli=np.array(json.loads(m.group(7))),G=float(g.group(1)) if g else None)
_sp=None
def kontrol(k,Gler=None,F=None):
    global _sp
    t=_tb(k)
    if t is None: return True,'avlu yok (kapsam disi)'
    if _sp is None:
        sp=np.asarray(Image.open(os.path.join(KOK,'assets/kale_buyuk.webp')).convert('RGBA'))[:,:,3]>40; ys,xs=np.nonzero(sp); sel=ys>1200*0.62; _sp=(xs[sel][::29]/1200.0,ys[sel][::29]/1200.0)
    u,v=_sp; P=_P(t['poli']); F=F or t['F']; poli=t['poli']
    gx,gy=np.meshgrid(np.arange(poli[:,0].min(),poli[:,0].max(),6),np.arange(poli[:,1].min(),poli[:,1].max(),6)); zp=np.c_[gx.ravel(),gy.ravel()]; zp=zp[P.contains_points(zp)]
    from scipy.spatial import cKDTree
    out=[]; ok=True
    for G in (Gler or [t['G']]):
        L=F[0]-KF[0]*G; T=F[1]-KF[1]*G; fp=np.c_[L+u*G,T+v*G]; ic=P.contains_points(fp).mean(); dol=(cKDTree(fp).query(zp)[0]<14).mean()
        out.append('G%.0f ic %%%.0f dolu %%%.0f'%(G,100*ic,100*dol)); ok&=(ic>=0.90 and dol>=0.60)
    bd=[]
    for a,c in zip(poli,np.roll(poli,-1,0)):
        n=int(np.hypot(*(c-a))/4)+1
        for q in np.linspace(0,1,n,endpoint=False): bd.append(a+(c-a)*q)
    dsin=np.hypot(*(np.array(bd)-np.array(F)).T).min(); dk=np.hypot(F[0]-t['kapi'][0],F[1]-t['kapi'][1])
    ok&=(dsin<=20 and dk<=150); out.append('F-zemin siniri %.0f br, F-kapi %.0f br'%(dsin,dk))
    return ok,'; '.join(out)
if __name__=='__main__':
    ks=sys.argv[1:]; Gl=[float(x) for x in ks if re.fullmatch(r'\d+',x)]; ks=[x for x in ks if not re.fullmatch(r'\d+',x)]
    if ks==['hepsi']: ks=['stage4_donus','stage10_tam','stage10_donus','stage11_tam','stage15_tam']
    bad=0
    for k in ks:
        ok,tx=kontrol(k,Gl or None); print('%s: %s -> %s'%(k,tx,'TEMIZ' if ok else 'BULGU')); bad+=not ok
    sys.exit(1 if bad else 0)
