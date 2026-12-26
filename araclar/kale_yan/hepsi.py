import sys,re,os; sys.path.insert(0,'/tmp/h'); import cv2,json
from zeminler import G
from gen2 import gen
K='/tmp/th/araclar/kale_yan/'; Y=json.load(open(K+'yer.json')); Y.update(stage11_donus={'F':[1200,742]},stage12_tam={'F':[1235,697]},stage14_donus={'F':[1440,737]})
for k in [x[7:] for x in G if 'takim: { acik: 1' in G[x]]:
    g=re.sub(r'\n    yan:[^\n]*','',G['harita_'+k]); img=re.search(r'\n    img: "(\w+)"',g) or re.search(r'img: "(\w+)"',g); src=K+f'kay_{k}.webp' if k in Y else '/tmp/th/assets/'+img[1]+'.webp'
    if not os.path.exists(src): print('YOK',k,src); continue
    if os.path.exists(f'/tmp/h/gy/{k}.png'): continue
    m=re.search(r'takim: \{ acik: 1, x: ([\d.]+), y: ([\d.]+)',g); F=Y[k]['F'] if k in Y else ((float(m[1]),float(m[2])) if m else (9999,9999))
    try: o,(X0,Y0,f)=gen(cv2.imread(src),k,74,F,52)
    except Exception as e: print('HATA',k,repr(e)[:150],flush=True); continue
    cv2.imwrite(f'/tmp/h/gy/{k}.png',o); p=lambda x,y:(max(0,int((x-X0)*f)),max(0,int((y-Y0)*f))); a=p(-200,-60); b=p(2500,1300); c=cv2.resize(o[a[1]:b[1],a[0]:b[0]],(1100,554),interpolation=cv2.INTER_AREA); cv2.putText(c,k,(10,34),0,1,(255,255,255),2); cv2.imwrite(f'/tmp/h/gy/{k}_k.jpg',c,[1,90]); print('ok',k,flush=True)
