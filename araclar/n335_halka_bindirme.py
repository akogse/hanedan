# N335: E resimlerde kale takimi halkasi bindirmesi (statik). python -X utf8 -E araclar/n335_halka_bindirme.py
# ham | G946 halka (yesil) + G1100 (sari) ; F = TABLO ankraj. Dunya->px: px=(X+687.375)*s, (Y+720.25)*s, s=W/3678.75
import os,sys,re; import numpy as np; from PIL import Image,ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import n325_tablo as X
K=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); AS=os.path.join(K,'assets')
M={'h05t':('tablo_stage5_tam_e',),'h06t':('tablo_stage6_tam_e',),'h06d':('tablo_stage6_donus_e',),'h12d':('tablo_stage12_donus_e_a','tablo_stage12_donus_e_b'),'h16t':('tablo_stage16_tam_e',)}
S=open(os.path.join(K,'kaynak/oyun.js'),encoding='utf-8').read()
def ank(h):
    k='harita_stage%d_%s'%(int(h[1:3]),'tam' if h[3]=='t' else 'donus'); i=S.index('  %s: {'%k); b=S[i:S.index('\n  },\n',i)]
    return tuple(map(float,re.search(r'ankraj: b\((-?[\d.]+), (-?[\d.]+)\)',b).groups()))
DX,DY=float(os.environ.get('FDX',0)),float(os.environ.get('FDY',0)); SEC=os.environ.get('HARITA')
for h,im in M.items():
    if SEC and h!=SEC: continue
    I=Image.open(os.path.join(AS,im[0]+'.webp')).convert('RGB')
    if len(im)>1:
        J=[I]+[Image.open(os.path.join(AS,n+'.webp')).convert('RGB') for n in im[1:]]
        I=Image.new('RGB',(sum(j.width for j in J),J[0].height)); x=0
        for j in J: I.paste(j,(x,0)); x+=j.width
        I=I.resize((3924,2616))
    s=I.width/3678.75; F=ank(h); F=(F[0]+DX,F[1]+DY); tr=lambda p:np.c_[(p[:,0]+687.375)*s,(p[:,1]+720.25)*s]
    cx,cy=(F[0]+687.375)*s,(F[1]+720.25)*s; R=800*s; box=(int(cx-R),int(cy-R*0.8),int(cx+R),int(cy+R*0.8))
    A=I.crop(box); B=A.copy(); d=ImageDraw.Draw(B)
    for G,c in ((946,(0,255,0)),(1100,(255,230,0))):
        P=tr(X.halka(F,G))-np.array(box[:2]); d.line([tuple(p) for p in P]+[tuple(P[0])],fill=c,width=4)
    d.ellipse((cx-box[0]-8,cy-box[1]-8,cx-box[0]+8,cy-box[1]+8),outline=(255,0,0),width=4)
    o=Image.new('RGB',(A.width*2,A.height)); o.paste(A,(0,0)); o.paste(B,(A.width,0)); o.thumbnail((2000,2000)); o.save(os.path.join(K,'notlar/inceleme/n335/%s_halka_bindirme%s.jpg'%(h,os.environ.get('SON',''))),quality=82); print(h,F,o.size)
