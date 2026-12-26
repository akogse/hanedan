"""Yandan kapili kale (kale_yan): hal gorselleri + harita basina zemin (golge, temiz yol ucu) ve gecis katmani.
python3 araclar/kale_yan/uret.py hal | python3 araclar/kale_yan/uret.py harita stage12_tam ..."""
import cv2,numpy as np,sys,os
from PIL import Image
KOK=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); A=KOK+'/assets/'; KY=KOK+'/araclar/kale_yan/'; N=1536
def oku(p): return np.array(Image.open(p).convert('RGBA'))[...,[2,1,0,3]]
def yaz(p,i,q=92): Image.fromarray(i[...,[2,1,0,3]] if i.shape[2]==4 else i[...,::-1]).save(p,quality=q,method=6)
def hal():
    H={k:oku(KY+k+'.webp') for k in ('kale_yan','kale_yan_gece','kale_yan_firtina','kale_yan_hafif','kale_yan_hasar')}; g=H['kale_yan'].astype(np.float32)
    ad={'kale_yan':'kale_yan','kale_yan_gece':'kale_yan_gece','kale_yan_firtina':'kale_yan_firtina','kale_yan_hafif':'kale_yan_hasar_hafif','kale_yan_hasar':'kale_yan_hasar'}
    for k,v in ad.items(): yaz(A+v+'.webp',H[k])
    # hava + hasar: hasarin gunduze gore farki havali kaleye tasinir (karartma oranla, alev isigi toplamayla)
    for h in ('gece','firtina'):
        for q,v in (('kale_yan_hafif','hasar_hafif'),('kale_yan_hasar','hasar')):
            b=H['kale_yan_'+h].astype(np.float32); d=H[q].astype(np.float32); fark=cv2.GaussianBlur(np.abs(d[...,:3]-g[...,:3]).max(-1),(0,0),2.5); m=np.clip((fark-14)/22,0,1)[...,None]
            sic=np.clip((d[...,2]-d[...,0]-95)/60,0,1)*np.clip((d[...,2]-170)/50,0,1); sic=cv2.GaussianBlur(sic.astype(np.float32),(0,0),1.5)[...,None]
            ton=(cv2.GaussianBlur(b[...,:3],(0,0),14)+12)/(cv2.GaussianBlur(g[...,:3],(0,0),14)+12); c=d[...,:3]*ton*(1-sic)+d[...,:3]*sic
            o=b.copy(); o[...,:3]=b[...,:3]*(1-m)+c*m; yaz(A+f'kale_yan_{v}_{h}.webp',o.clip(0,255).astype(np.uint8))
# harita: kaynak zemin, agiz (dunya), kale genisligi g (dunya), yamalar [(kutu),(kayma),yumusaklik]
HRT={
 'stage11_donus':dict(img='tablo_stage11_donus_f',kay='kay_stage11_donus',ex=213,ey=142,F=(1200,742),g=1075,yama=[((1235,690,1470,860),(250,0),18),((1105,672,1262,822),(-128,0),14)]),
 'stage12_tam':dict(img='tablo_stage12_tam_e',kay='kay_stage12_tam',ex=213,ey=142,F=(1235,697),g=1060,yama=[((1205,600,1480,780),(-190,-13),14)]),
 'stage14_donus':dict(img='tablo_stage14_donus_g',kay='kay_stage14_donus',ex=213,ey=142,F=(1440,737),g=1106,yama=[]),
}
def ek():
    import json,re; t=open(KOK+'/kaynak/oyun.js',encoding='utf-8').read(); t=t[t.index('var TABLO = {'):]
    for k,v in json.load(open(KY+'yer.json')).items():
        g=t[t.index(f'  harita_{k}: {{'):]; g=g[:g.index('\n  },')]; q=lambda n:int((re.search(r'\n    %s: (-?\d+)'%n,g) or [0,0])[1])
        HRT[k]=dict(img=re.search(r'\n    img: "(\w+)"',g)[1],kay='kay_'+k,ex=q('ex'),ey=q('ey'),y0=q('y0'),F=tuple(v['F']),g=v['g'],yama=v.get('yama',[]))
def harita(k,seed=3,golge=.55):
    h=HRT[k]; i=oku(KY+h['kay']+'.webp')[...,:3].copy(); H,W=i.shape[:2]; f=W/(2304+3*h['ex']); x0,y0=-1.5*h['ex'],-(h.get('y0',160)+h['ey'])*1.5
    for kutu,kd,yum in h['yama']:
        p=lambda x,y:(int((x-x0)*f),int((y-y0)*f)); a=p(*kutu[:2]); b=p(*kutu[2:]); d=(int(kd[0]*f),int(kd[1]*f)); src=i[a[1]+d[1]:b[1]+d[1],a[0]+d[0]:b[0]+d[0]].copy(); m=np.zeros(src.shape[:2],np.float32); q=int(yum*1.6*f); cv2.rectangle(m,(q,q),(m.shape[1]-q,m.shape[0]-q),1.,-1); m=cv2.GaussianBlur(m,(0,0),yum*.8*f)[...,None]; i[a[1]:b[1],a[0]:b[0]]=(src*m+i[a[1]:b[1],a[0]:b[0]]*(1-m)).astype(np.uint8)
    mx,my=h['F']; a=h['g']/N*f; M=np.float32([[a,0,(mx-x0)*f-66*a],[0,a,(my-y0)*f-1126*a]]); al=cv2.warpAffine(oku(KY+'kale_yan.webp')[...,3],M,(W,H),flags=cv2.INTER_AREA if a<.7 else cv2.INTER_LINEAR).astype(np.float32)/255
    dolu=al>.5; var=dolu.any(0); alt=np.where(var,H-1-dolu[::-1].argmax(0),-1); Y=np.arange(H)[:,None]; X=np.arange(W)[None].astype(np.float32); d=(alt[None]-Y).astype(np.float32); d[:,~var]=-1e6; u=a/.93
    ton=lambda dx,dy,b:cv2.GaussianBlur(cv2.warpAffine(al,np.float32([[1,0,dx],[0,1,dy]]),(W,H)),(0,0),b); G=1-golge*np.clip(.75*ton(0,5*u,7*u)+.55*ton(26*u,16*u,24*u),0,1); z=i.astype(np.float32)*G[...,None]*np.array((1.0,.985,.97),np.float32)**(1-G)[...,None]
    yaz(A+h['img']+'.webp',z.clip(0,255).astype(np.uint8),93)
    gri=cv2.cvtColor(i,cv2.COLOR_BGR2GRAY).astype(np.float32); ay=gri-cv2.GaussianBlur(gri,(0,0),9*u); ay/=ay.std()+1e-3; rg=np.random.default_rng(seed); n1=cv2.GaussianBlur(rg.standard_normal((H,W)).astype(np.float32),(0,0),16*u); n1/=n1.std(); n2=cv2.GaussianBlur(rg.standard_normal((H,W)).astype(np.float32),(0,0),3.2*u); n2/=n2.std()
    T=np.clip(((15+6*n1+4.5*n2+3*ay)*u-d)/(9*u),0,1); T=T*T*(3-2*T)*(d>-2)*(al>0)
    cx=(X-(mx-x0)*f)/a+66; cy=(Y-(my-y0)*f)/a+1126; gx=np.broadcast_to((2*(mx-x0)*f-X).astype(np.float32),(H,W)).copy(); gy=np.broadcast_to(Y.astype(np.float32),(H,W)).copy(); yol=cv2.remap(i,gx,gy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)*.94
    ag=((cy>1099)&(cy<1118))|((cx>121)&(cy>1099)&(cy<1149)); q=np.clip(((190+30*n1+30*n2+16*ay)-cx)/80,0,1)*ag*(cx>=65); q=cv2.GaussianBlur((q*q*(3-2*q)).astype(np.float32),(0,0),1.6)*(al>0)*.88
    S=1-(1-T)*(1-q); c=(z*.9*(T*(1-q))[...,None]+yol*q[...,None])/np.maximum(S,1e-3)[...,None]; ys,xs=np.where(S>.01); X0,X1,Y0,Y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; X1+=(-(X1-X0))%4; Y1+=(-(Y1-Y0))%4
    o=np.dstack([c,S*255]).clip(0,255).astype(np.uint8)[Y0:Y1,X0:X1]; yaz(A+f'gecis_{k}.webp',o,88); open(KY+'gecis_yer.txt','a').write('%s %.1f %.1f %.1f %.1f\n'%(k,x0+X0/f,y0+Y0/f,(X1-X0)/f,(Y1-Y0)/f)); print(k,'gecis: { x: %.1f, y: %.1f, w: %.1f, h: %.1f }'%(x0+X0/f,y0+Y0/f,(X1-X0)/f,(Y1-Y0)/f),o.shape)
if __name__=='__main__':
    ek()
    hal() if sys.argv[1]=='hal' else [harita(k) for k in sys.argv[2:]]
