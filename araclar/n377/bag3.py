import cv2,numpy as np,json,sys,re,subprocess
sys.path.insert(0,'/tmp/p9'); from plan import *
from PIL import Image
W_='/tmp/wz/'; SON=json.load(open('/tmp/t9/son.json')); g=lambda v,z:cv2.GaussianBlur(v,(0,0),z); K=2
src=open(W_+'kaynak/oyun.js','rb').read().decode(); crlf='\r\n' in src; S=src.replace('\r\n','\n')
HV={'stage7_tam':'','stage7_donus':'gece','stage9_tam':'firtina'}; KD={'stage7_tam':'0xb09a88','stage7_donus':'0x8a8ea6','stage9_tam':'0xb8b4b0'}
rng=np.random.default_rng(7)
for key,v in SON.items():
    ad=v['ad']; I=cv2.resize(cv2.imread(f'/tmp/t9/in/{P[key]["ad"]}_genis.png'),(3072,2048),interpolation=cv2.INTER_LANCZOS4).astype(np.float32); s=v['s']*K; Fx,Fy=v['Fp'][0]*K,v['Fp'][1]*K; ox,oy=round(Fx-367.2*s),round(Fy-847.4*s)
    c=np.array(takim(P[key]['h']).resize((round(1536*s),round(1024*s)),1)); A=np.zeros((2048,3072),np.uint8); h,w=c.shape[:2]; sy=max(0,-oy); sx=max(0,-ox); A[max(oy,0):oy+h,max(ox,0):ox+w]=c[sy:,sx:,3][:2048-max(oy,0),:3072-max(ox,0)]
    al=A>60; fo=al.astype(np.float32); fo[:max(0,int(oy+560*s))]=0
    dt=cv2.distanceTransform((fo<.5).astype(np.uint8),2,5)/K; q=g(dt,10); gX,gY=cv2.Sobel(q,5,1,0),cv2.Sobel(q,5,0,1); nn=np.hypot(gX,gY)+1e-4; yon=g(np.clip(((gX*.45+gY*.89)/nn-.12)/.45,0,1).astype(np.float32),8)
    ag=np.zeros_like(fo); cv2.ellipse(ag,(int(Fx),int(Fy+14*K)),(int(34*K),int(26*K)),0,0,360,1.,-1); ag=g(ag,8)
    sh=(np.maximum(np.exp(-(dt/3)**2)*.5,np.exp(-(dt/11)**2)*.34)*yon)*(1-.6*ag); I=np.clip(I*(1-sh[:,:,None]),0,255)
    out=I.astype(np.uint8); Image.fromarray(out[:,:,::-1]).save(W_+f'assets/tablo_{key}_g.webp',quality=92,method=5)
    # on katman: zeminin kendi dokusu sur dibine duzensiz tirmanir
    bt=np.where(al.any(0),2047-al[::-1].argmax(0),-1); B=np.zeros((2048,3072),np.float32)
    x0,x1=int(ox+445*s),int(ox+1246*s)
    for x in list(range(x0,min(x1,3071)))+list(range(int(ox+284*s),int(ox+300*s))):
        if bt[x]>oy+640*s: cv2.circle(B,(x,int(bt[x]+3)),6,1.,-1)
    nf=cv2.GaussianBlur(rng.normal(size=B.shape).astype(np.float32),(0,0),1.8,sigmaY=5); nf/=nf.std(); gB=g(B,3); Fm=np.clip((gB+nf*.26-.42)/.25,0,1)*np.clip(gB*6,0,1)
    M=np.float32([[s,0,ox],[0,s,oy]]); f=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP; koy=cv2.warpAffine(Fm,M,(1536,1024),flags=f); lift=np.roll(I,-10,0); pr=cv2.warpAffine(lift*(.9+.1*nf[:,:,None].clip(-1,1)),M,(1536,1024),flags=f)
    for n,(x,y,w,h) in {'on':(492,620,752,332),'arka':(284,368,960,588)}.items():
        a=koy[y:y+h,x:x+w]*255*(1 if n=='on' else 0); Q=np.dstack([pr[y:y+h,x:x+w][:,:,::-1],a]).clip(0,255).astype(np.uint8); Q[a<2]=0; Image.fromarray(Q).save(W_+f'assets/zemin_{n}_{ad}.webp',quality=92,method=5)
    if f'tablo_{key}_g:' not in S: S=S.replace('    tablo_stage13_tam_f: ',f'    tablo_{key}_g: "assets/tablo_{key}_g.webp",\n    tablo_stage13_tam_f: ',1)
    if f'zemin_on_{ad}:' not in S: S=S.replace('    zemin_on_cimen: "assets/zemin_on_cimen.webp",\n',f'    zemin_on_cimen: "assets/zemin_on_cimen.webp",\n    zemin_arka_{ad}: "assets/zemin_arka_{ad}.webp",\n    zemin_on_{ad}: "assets/zemin_on_{ad}.webp",\n',1)
    i=S.index(f'\n  harita_{key}: {{'); e=S.index('\n  },',i); t=S[i:e]; zor=re.search(r'\n    zor: ([\d.]+)',t).group(1); ek=''.join(q for q in re.findall(r'\n    (?:ortamYok)[^\n]*',t)); b=lambda q:'b(%d, %d)'%tuple(q)
    isik=re.search(r'\n    kaleIsik: [^\n]*',t).group(0); tint=re.search(r'\n    kaleTint: [^\n]*',t).group(0)
    yol='], ['.join(', '.join(b(q) for q in Q) for Q in v['yol']); ys=[q[1] for Q in v['yol'] for q in Q]+[q[1] for q in v['yuva']]
    HZ='' if key=='stage7_tam' else '\n    huzmeYok: 1, // gece ve sulu karda gunes huzmesi yok'
    t=f'''
  harita_{key}: {{
    img: "tablo_{key}_g", // N377: genisletilmis plakasiz resim (n375)
    kaleHava: "{HV[key]}",{tint}{isik}{ek}
    sw: 1536,
    sh: 1024,
    y0: 160,
    ey: 305.5,
    ex: 458.25,
    kaide: {{ acik: 1, tint: {KD[key]} }},
    kamera: {{ acik: 1 }},
    takim: {{ acik: 1, x: {v['F'][0]}, y: {v['F'][1]}, g: {v['G']}, ust: 1, eski: [], zemin: "{ad}", kahraman: {{ x: {v['kah'][0]}, y: {v['kah'][1]} }} }},
    seritYok: true,{HZ}
    atesYok: 1,
    paths: [[{yol}]],
    alan: [-290, 1140],
    spots: [{', '.join(b(q) for q in v['yuva'])}],
    zor: {zor},
    castle: {b(v['F'])},
    ankraj: {b(v['F'])},
    kale: 440,'''
    S=S[:i]+t+S[e:]
S=S.replace('if (this.textures.exists("isik_huzmesi")) {','if (this.textures.exists("isik_huzmesi") && !this.stage.tablo?.huzmeYok) {')
open(W_+'kaynak/oyun.js','wb').write((S.replace('\n','\r\n') if crlf else S).encode())
print(subprocess.run(['python3','kaynak/derle.py'],cwd=W_,capture_output=True,text=True).stdout[-60:])
