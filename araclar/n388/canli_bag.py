# N388: yeni resimli haritalara eski canli videoyu geri baglar; resmin degistigi yerde maske kapanir
import re,cv2,numpy as np,subprocess,os
R='/tmp/th/'; p=R+'kaynak/oyun.js'; s=open(p,'rb').read().decode()
T=re.search(r'(?:var|const|let) TABLO_VIDEO = \{',s) or re.search(r'TABLO_VIDEO = \{',s); V=dict((a,(b,c)) for a,b,c in re.findall(r'\n  (stage\w+): \["([^"]+)", "([^"]+)"\]',s))
E={'stage6_tam':'stage6_tam_e','stage10_tam':'stage10_tam_e','stage12_donus':'stage12_donus_e','stage16_tam':'stage16_tam_e'}
def rd(a):
    f=R+f'assets/tablo_{a}.webp'
    if os.path.exists(f): return cv2.imread(f)
    return np.hstack([cv2.imread(R+f'assets/tablo_{a}_{q}.webp') for q in 'ab'])
ek=[]
for k,o in E.items():
    if o not in V: print(k,'eski video yok:',[v for v in V if v.startswith(k)]); continue
    i=s.index(f'harita_{k}: {{',s.index('var TABLO = {')); g=s[i:s.index('\n  },',i)]; fl=lambda a:float((re.search(r'\n    %s: (-?[\d.]+)'%a,g) or [0,0])[1]); ex,ey=fl('ex'),fl('ey'); vo=fl('vOy')
    N=cv2.resize(cv2.imread(R+f'assets/tablo_{k}_g.webp'),(1536,1024),interpolation=3); W=1536+2*ex; H=1024+2*ey; PX,PY=fl('genis_resim')/1.5,fl('genis_resim_y')/1.5; box=[round(PX/W*1536),round(PY/H*1024),round((W-PX)/W*1536),round((H-PY)/H*1024)]
    O=rd(o); m=cv2.imread(R+V[o][1],-1); tam=o.endswith('_e')
    n=N[box[1]:box[3],box[0]:box[2]]
    if tam: O=cv2.resize(O,(1536,1024),interpolation=3)[box[1]:box[3],box[0]:box[2]]
    else: O=cv2.resize(O[:round(O.shape[1]*2/3)],(n.shape[1],n.shape[0]),interpolation=3)
    d=cv2.GaussianBlur(np.abs(n.astype(np.float32)-O).max(2),(0,0),3); ka=cv2.dilate((d>20).astype(np.uint8),np.ones((9,9),np.uint8)); ka=cv2.resize(ka,(m.shape[1],m.shape[0]),interpolation=0); ka=1-cv2.GaussianBlur(ka.astype(np.float32),(0,0),3); ka=np.where(ka>.97,1,ka*.9)
    a0=(m[:,:,3] if m.ndim==3 and m.shape[2]==4 else (m if m.ndim==2 else m[:,:,0])).astype(np.float32)
    if m.ndim==3 and m.shape[2]==4: m=m.copy(); m[:,:,3]=(a0*ka).astype(np.uint8)
    else: m=(m.astype(np.float32)*(ka if m.ndim==2 else ka[:,:,None])).astype(np.uint8)
    y=f'canli/tablo_{k}_g_maske.png'; cv2.imwrite(R+y,m); ek.append(f'  {k}_g: ["{V[o][0]}", "{y}"],'); print(k,'ex',ex,'ey',ey,'vOy',vo,'maske acik once %.3f sonra %.3f'%((a0>20).mean(),((a0*ka)>20).mean()),m.shape)
if ek and 'stage6_tam_g: ["canli' not in s:
    j=T.end(); s=s[:j]+'\n  // N388: yuvasiz resimler, maske = degismeyen yerler\n'+'\n'.join(ek)+s[j:]
s=re.sub(r', tablo: \{ img: "tablo_stage10_tam_t" \}','',s)
s=s.replace('[975, 495, 16742938], [1140, 645, 16742938], ','')
open(p,'wb').write(s.encode())
