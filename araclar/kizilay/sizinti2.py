import sys,glob,numpy as np
from PIL import Image
from scipy import ndimage as ndi
for f in sorted(glob.glob(sys.argv[1]+'/*.png')):
    a=np.array(Image.open(f).convert('RGBA')).astype(int)
    al=a[...,3]>0
    m=al&(np.minimum(a[...,0],a[...,2])-a[...,1]>70)&(a[...,0]>170)&(a[...,2]>150)
    if not m.sum(): continue
    d=ndi.distance_transform_edt(al)
    near=(m&(d<=4)).sum()
    lab,n=ndi.label(m); 
    print(f.split('\\')[-1].split('/')[-1], m.sum(),'yakin(<=4px kenar)',near,'comp',n, 'ornek',[tuple(int(v) for v in ndi.center_of_mass(m,lab,i)[::-1]) for i in range(1,min(n,4)+1)])
