# N310: oyun-ici kare + sabit dugme adayi (f ust-bant orta yesil, mevcut sag-alt sari) + G_sabit kale kutusu (cyan) + portre/buyu kumesi (kirmizi). python n310_kare.py <stageN_tur> [WxH]
import sys,os,json; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
from PIL import Image, ImageDraw
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=os.path.join(KOK,'notlar','inceleme','n310'); lib.URL='http://127.0.0.1:8796/index.html'
key=sys.argv[1]; w,h=map(int,(sys.argv[2] if len(sys.argv)>2 else '844x390').split('x'))
GS=json.load(open(os.path.join(KOK,'notlar/inceleme/n299/g_sabit.json'))); G=GS[key]['G_sabit'] or 813
KF=(0.115,0.915); BB=(0.0333,0.0258,0.9942,0.96)
JS="""()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,v=c.worldView,k=window.__game.canvas.clientWidth/window.__game.scale.width;return {z:c.zoom*k,vx:v.x,vy:v.y,F:[b.castle.x,b.castle.y],W:window.__game.scale.width,s:window.__game.canvas.clientHeight/1080}}"""
with sync_playwright() as p:
    br,pg,errs=acik(p,w,h)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+key)
    savas(pg,sid); pg.wait_for_timeout(3500); r=pg.evaluate(JS); f=os.path.join(OUT,'_k.png'); pg.screenshot(path=f); br.close()
im=Image.open(f).convert('RGB'); d=ImageDraw.Draw(im); os.remove(f); s=r['s']; W=r['W']; z=r['z']
def D(rc,c,t):
    d.rectangle([rc[0]*s,rc[1]*s,rc[2]*s,rc[3]*s],outline=c,width=2); d.text((rc[0]*s+3,rc[1]*s+2),t,fill=c)
D((1010-245,5,1010+245,105),(0,255,0),'f: ust-bant orta (aday)')
D((W-527,940,W-37,1050),(255,230,0),'mevcut sag-alt')
D((10,793,933,1076),(255,60,60),'portre+buyu')
F=r['F']; Gg=G; L=F[0]-KF[0]*Gg; T=F[1]-KF[1]*Gg
a=((L+BB[0]*Gg-r['vx'])*z,(T+BB[1]*Gg-r['vy'])*z); b=((L+BB[2]*Gg-r['vx'])*z,(T+BB[3]*Gg-r['vy'])*z)
d.rectangle([a[0],a[1],b[0],b[1]],outline=(0,255,255),width=2); d.text((a[0]+3,a[1]+2),'kale G_sabit=%s'%G,fill=(0,255,255))
im.save(os.path.join(OUT,f'{key}_{w}x{h}.jpg'),quality=88); print(key,r,G)
