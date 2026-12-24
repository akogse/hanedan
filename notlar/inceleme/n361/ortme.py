import numpy as np,json,cv2,glob
from PIL import Image
R='/home/claude/hanedan/assets/'
f=[p for p in glob.glob(R+'**/kule_gozcu_3.*',recursive=True) if p.endswith(('webp','png'))][0]
im=np.array(Image.open(f).convert('RGBA').resize((222,355)))[:,:,3]>120; im[-75:]=im[-75:]  # taban dahil
E0=[[806,512],[966,828],[760,638],[1040,682],[1383,828],[1624,716],[1652,585],[1184,514],[1206,375],[1220,240],[1558,216],[1047,87]]
Y={tuple(a):b for a,b in json.load(open('yuva.json'))}; N=[Y.get(tuple(p),p) for p in E0]; N=[p for p in N if p]
def olc(S):
    S=sorted(S,key=lambda p:p[1]); o=[]
    for i,p in enumerate(S):
        c=np.zeros((1700,2400),bool)
        for q in S[i+1:]:
            x,y=q[0]-111+100,q[1]-280+400; c[y:y+355,x:x+222]|=im
        x,y=p[0]-111+100,p[1]-280+400; o.append(round(100*float((c[y:y+355,x:x+222]&im).sum()/im.sum())))
    return o
print('eski',olc(E0)); print('yeni',olc(N))
