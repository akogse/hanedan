from PIL import Image,ImageDraw,ImageFilter,ImageChops
import numpy as np
A=Image.open('/tmp/avlu_gelen/avlu_normal.png').convert('RGBA'); k=Image.open('/tmp/n315/kale_buyuk.webp').convert('RGBA').resize((912,912),Image.LANCZOS)
K=Image.new('RGBA',A.size,(0,0,0,0)); K.paste(k,(262,14))
line=[(497,789),(530,798),(585,821),(650,849),(680,861),(710,863),(740,854),(770,842),(830,821),(903,802),(903,792),(928,777),(953,792),(953,790),(970,783),(1046,764),(1046,749),(1071,737),(1097,751),(1100,737),(1115,729),(1137,691),(1160,684),(1177,663),(1175,638),(1198,624),(1224,640),(1260,640),(1260,990),(497,990)]
def mask(ps):
    m=Image.new('L',(A.width*4,A.height*4),0); d=ImageDraw.Draw(m)
    for p in ps: d.polygon([(x*4,y*4) for x,y in p],fill=255)
    return m.resize(A.size,Image.LANCZOS)
pil=[(436,760),(478,733),(527,760),(524,780),(499,792),(499,872),(436,872)]
def takim(pillar=True):
    m=mask([line]+([pil] if pillar else [])); f=A.copy(); f.putalpha(ImageChops.multiply(A.getchannel('A'),m))
    t=A.copy(); t.alpha_composite(K); t.alpha_composite(f); return t
def tint(im,c):
    a=np.asarray(im).astype(float); a[:,:,:3]*=c; return Image.fromarray(a.clip(0,255).astype('uint8'),'RGBA')
def koy(zemin,t,W,fx,fy,S=2.5,crop=None):  # W: kale 1200px genisligi, zemin px
    s=W/912*S; z=zemin.resize((int(zemin.width*S),int(zemin.height*S)),Image.LANCZOS).convert('RGBA')
    r=t.resize((round(t.width*s),round(t.height*s)),Image.LANCZOS); z.alpha_composite(r,(0,0)) if 0 else None
    L=Image.new('RGBA',z.size,(0,0,0,0)); L.paste(r,(round(fx*S-375*s),round(fy*S-868*s))); z.alpha_composite(L)
    return z.convert('RGB').crop([int(v*S) for v in crop]) if crop else z.convert('RGB')
if __name__=='__main__':
    g=Image.new('RGBA',A.size,(96,110,80,255))
    o=Image.new('RGB',(1000*2,960))
    for i,p in enumerate([True,False]):
        b=g.copy(); b.alpha_composite(takim(p)); o.paste(b.convert('RGB').crop((270,20,1270,980)),(i*1000,0))
    o.save('t1.jpg',quality=90)
    z=Image.open('/tmp/rv2/h10t/h10t/1_resim.png')
    koy(z,tint(takim(),(.86,.76,.62)),358,1066,566,crop=(980,170,1420,640)).save('t2.jpg',quality=90)
