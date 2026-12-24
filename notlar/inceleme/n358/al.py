import re,json,cv2,numpy as np
s=open('kaynak/oyun.js',encoding='utf8').read(); i=s.index('var TABLO = {')
b=lambda t:[[float(x),float(y)] for x,y in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',t)]
D={}
for k in "stage1_tam stage1_donus stage2_donus stage5_tam stage6_tam stage6_donus stage12_donus stage16_tam stage7_tam stage7_donus stage9_tam stage15_donus".split():
    m=re.search(r'\n  harita_'+k+r': \{(.*?)\n  \},',s[i:],re.S)[1]
    g=lambda n:float(re.search(r'\n\s+'+n+r': ([\d.]+)',m)[1])
    pt=re.search(r'\n    paths: (.*)',m)[1]; img=re.search(r'img: "([^"]+)"',m)[1]
    import os
    f=f'assets/{img}.webp'
    I=cv2.imread(f) if os.path.exists(f) else np.hstack([cv2.imread(f'assets/{img}_a.webp'),cv2.imread(f'assets/{img}_b.webp')])
    D[k]=dict(ex=g('ex'),ey=g('ey'),paths=[b(p) for p in re.split(r'\], \[',pt)],spots=b(re.search(r'\n    spots: (.*)',m)[1])); print(k,I.shape,g('ex'),g('ey'),[len(p) for p in D[k]['paths']],[p[-1] for p in D[k]['paths']])
    ex,ey=g('ex'),g('ey'); W=2304+3*ex; h=I.shape[0]*1536/I.shape[1]; T=cv2.resize(I,(1536,round(h)),interpolation=3); cv2.imwrite(f'/tmp/p6/{k}.png',T)
    z=1536/W; y0=-ey*1.5-240 if ex>400 else None
    D[k].update(z=z,x0=-ex*1.5,y0=y0,h=T.shape[0])
json.dump(D,open('/tmp/p6/d.json','w'))
