# N306 (4): UYARI ciftleri icin oyun-ici DOLU KULE karesi + ust kule gorunurluk (%) + dokunma testi. Kullanim: python -X utf8 -E araclar/n306_uyari_kare.py <harita> a,b [WxH]  (a,b = TABLO yuva no, 1-tabanli)
# Gorunurluk: yalniz ust kule / yalniz alt kule / ikisi (taban karesi: kulesiz) piksel farkindan: gorunur% = |U \\ L| / |U| (U = ust(y kucuk) kule maskesi, L = alt kule maskesi). Dokunma: ust kulenin gorunur agirlik merkezine mouse tikla; towerInfo acildi mi.
# Opsiyonel override: env TASI="no:x,y;no:x,y" (kalici yazim YOK; deneme TABLO override).
import sys,os,json; sys.path.insert(0,os.environ.get('LIBDIR','C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w'))
import lib; from lib import *
import numpy as np
from PIL import Image, ImageDraw
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=os.path.join(KOK,'notlar','inceleme','n306'); os.makedirs(OUT,exist_ok=True)
hm=sys.argv[1]; pair=[int(x) for x in sys.argv[2].split(',')]; w,h=map(int,(sys.argv[3] if len(sys.argv)>3 else '844x390').split('x')); lib.URL='http://127.0.0.1:8796/index.html'
tasi=os.environ.get('TASI','')
etiket=os.environ.get('ETIKET','')
def calis(p,build,tag):
    br,pg,errs=acik(p,w,h)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+hm)
    if tasi:
        pg.evaluate("([key,s])=>{const T=TABLO[key]; for(const m of s.split(';')){const [n,xy]=m.split(':'); const [x,y]=xy.split(','); T.spots[+n-1]=b(+x,+y)}}",['harita_'+hm,tasi])
    savas(pg,sid); pg.wait_for_timeout(2000)
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{}}")
    for i in build: pg.evaluate("([i,t])=>{const b=window.__game.scene.getScene('Battle');b.build(i,t)}",[i[0],i[1]])
    pg.wait_for_timeout(5500)
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); for(const e of (b.enemies||[])) e.sprite&&e.sprite.setVisible&&0}")
    info=pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,k=window.__game.canvas.clientWidth/window.__game.scale.width;return {zoom:c.zoom,sp:b.stage.buildSpots.map(q=>({x:q.x,y:q.y,sx:(q.x-c.worldView.x)*c.zoom*k,sy:(q.y-c.worldView.y)*c.zoom*k}))}}")
    pg.screenshot(path=os.path.join(OUT,f'_{tag}.png')); return br,pg,info
ids=None
with sync_playwright() as p:
    n=len(pair); a,b_=pair
    br,pg,info=calis(p,[],'taban'); sp=info['sp']; br.close()
    ya,yb=sp[a-1]['y'],sp[b_-1]['y']; ust,alt=(a,b_) if ya<yb else (b_,a)   # y kucuk = ust (arkada)
    tur_u,tur_a='archer','ballista'
    br,pg,_=calis(p,[(ust-1,tur_u)],'u'); br.close()
    br,pg,_=calis(p,[(alt-1,tur_a)],'a'); br.close()
    # hepsi dolu (diger plakalar da kule) + dokunma
    tum=[(i,['archer','fire','ballista','frost','storm'][i%5]) for i in range(len(sp))]; tum=[t for t in tum if t[0] not in (ust-1,alt-1)]+[(ust-1,tur_u),(alt-1,tur_a)]
    br,pg,info=calis(p,tum,'dolu')
    A=lambda t:np.asarray(Image.open(os.path.join(OUT,f'_{t}.png')).convert('RGB')).astype(int)
    T,U,L=A('taban'),A('u'),A('a'); mu=(np.abs(U-T).sum(2)>90); ml=(np.abs(L-T).sum(2)>90)
    # yalniz ust/alt plaka cevresi (+-130 px) ile sinirla
    def pencere(m,s,r=130):
        o=np.zeros_like(m); x0,y0=int(s['sx']),int(s['sy']); o[max(0,y0-r*2):y0+r,max(0,x0-r):x0+r]=m[max(0,y0-r*2):y0+r,max(0,x0-r):x0+r]; return o
    su,sa=sp[ust-1],sp[alt-1]; mu=pencere(mu,su); ml=pencere(ml,sa)
    gor=mu&~ml; yuzde=100*gor.sum()/max(1,mu.sum())
    import cv2
    g8=cv2.morphologyEx(gor.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); nL,lab,st,cen=cv2.connectedComponentsWithStats(g8)
    if nL>1:
        k=1+int(np.argmax(st[1:,4])); ys,xs=np.nonzero(lab==k); cx,cy=int(np.median(xs)),int(np.median(ys))   # en buyuk gorunur parca (animasyon/sis kirintisi degil)
        if lab[cy,cx]!=k: i=int(np.argmin((xs-cx)**2+(ys-cy)**2)); cx,cy=int(xs[i]),int(ys[i])
    else: cx,cy=int(su['sx']),int(su['sy'])
    # dokunma testi: towerInfo'yu yakala
    ev=pg.evaluate("()=>{const g=window.__game,b=g.scene.getScene('Battle'); b.menu&&b.closeMenu&&b.closeMenu(); return !!b.menu}")
    pg.mouse.click(cx,cy); pg.wait_for_timeout(800)
    ti=pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); return b.menu?{x:Math.round(b.menu.x),y:Math.round(b.menu.y)}:0}")
    # menu dogru kuleye mi acildi (menu y = kule y-30, yani ust plakanin dunya konumu +-1)
    if ti and abs(ti['x']-su['x'])>3: ti=dict(ti,yanlis_kule=True)
    # alt kule icin referans tik
    ys2,xs2=np.nonzero(ml&~mu); 
    sonuc=dict(harita=hm,cift=[a,b_],ust=ust,alt=alt,ust_xy=[su['x'],su['y']],alt_xy=[sa['x'],sa['y']],gorunur_yuzde=round(yuzde,1),ust_piksel=int(mu.sum()),ortulen_piksel=int((mu&ml).sum()),tik_nokta=[cx,cy],dokunma_towerInfo=ti,zoom=info['zoom'],hukum='KALIR' if yuzde>=58 and ti and not (ti and ti.get('yanlis_kule')) else 'TASINIR',tasi=tasi or None)
    # gorsel: dolu kare + isaretler
    im=Image.open(os.path.join(OUT,'_dolu.png')).convert('RGB'); d=ImageDraw.Draw(im)
    for s,c in ((su,(255,230,0)),(sa,(0,200,255))): d.ellipse([s['sx']-6,s['sy']-6,s['sx']+6,s['sy']+6],outline=c,width=2)
    d.rectangle([cx-4,cy-4,cx+4,cy+4],outline=(255,0,0),width=2)
    d.text((6,h-14),f'{hm} {a}-{b_}: ust kule {yuzde:.0f}% gorunur, tik {"MENU ACILDI" if ti and not ti.get("yanlis_kule") else "UST KULE ACILMADI"} {etiket}',fill=(255,255,255))
    ad=f'{hm}_{a}_{b_}{("_"+etiket) if etiket else ""}'; im.save(os.path.join(OUT,f'uyari_{ad}.jpg'),quality=88); json.dump(sonuc,open(os.path.join(OUT,f'uyari_{ad}.json'),'w'),indent=1)
    print(json.dumps(sonuc)); br.close()
    for t in ('taban','u','a','dolu'): os.remove(os.path.join(OUT,f'_{t}.png'))
