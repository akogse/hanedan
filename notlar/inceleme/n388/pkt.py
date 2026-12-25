import json,re,os,shutil,cv2,numpy as np,sys
from PIL import Image
sys.path.insert(0,'/tmp/p9'); 
R='/tmp/th'; s=open(R+'/kaynak/oyun.js').read(); t0=s.index('var TABLO')
AG=json.load(open(R+'/araclar/n382/kopru_agzi.json')); C=json.load(open('/tmp/h/coz.json'))
O='/tmp/h/paket26'; shutil.rmtree(O,ignore_errors=True); os.makedirs(O)
def tab(k):
    i=s.index(f'harita_{k}: {{',t0); g=s[i:s.index('\n  },',i)]
    f=lambda a,d=None:(lambda m:float(m[1]) if m else d)(re.search(r'\b%s: (-?[\d.]+)'%a,g))
    ex,ey,eyb=f('ex'),f('ey'),f('eyb'); eyb=ey if eyb is None else eyb
    W=2304+2*ex*1.5; H=(1024+ey+eyb)*1.5; X0=-ex*1.5; Y0=-(160+ey)*1.5
    sp=[(float(a),float(b)) for a,b in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',re.search(r'\bspots: \[(.*?)\]',g,re.S)[1])]
    pa=re.search(r'\bpaths: \[(.*?)\]\]',g,re.S)[1]; P=[[(float(a),float(b)) for a,b in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',q)] for q in pa.split('], [')]
    tk=re.search(r'takim: \{[^\n]*?\bg: ([\d.]+)',g); hv=re.search(r'takim: \{[^\n]*?hava: "(\w+)"',g)
    return dict(W=W,H=H,X0=X0,Y0=Y0,sp=sp,P=P,g=float(tk[1]),img=re.search(r'img: "(\w+)"',g)[1],kh=re.search(r'kaleHava: "(\w+)"',g))
def resim(a):
    if os.path.exists(f'{R}/assets/{a}.webp'): return cv2.imread(f'{R}/assets/{a}.webp')
    return np.hstack([cv2.imread(f'{R}/assets/{a}_{q}.webp') for q in 'ab'])
if __name__=='__main__':
    for k,h in (('stage6_tam','h06t'),('stage6_donus','h06d'),('stage10_tam','h10t'),('stage10_donus','h10d'),('stage11_tam','h11t'),('stage12_donus','h12d'),('stage14_donus','h14d'),('stage16_tam','h16t')):
        T=tab(k); print(h,T['W'],T['H'],T['g'],T['img'],T['kh'] and T['kh'][1],AG[h],len(T['sp']),[p[-1] for p in T['P']])
