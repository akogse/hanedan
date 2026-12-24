import json, numpy as np
from PIL import Image, ImageDraw
S='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/'
H=[('h05d','stage5_donus',''),('h08d','stage8_donus',''),('h08t','stage8_tam',''),('h09d','stage9_donus',''),('h11d','stage11_donus',''),('h14d','stage14_donus',''),('h16d','stage16_donus',''),('h99t','stage99_tam',''),('h12t','stage12_tam','')]
P=(('avlu_arka',284,368,960,588),('kale_buyuk',262,14,912,912),('avlu_on',492,620,752,332))
for h,st,hv in H:
    R=Image.open(f'assets/tablo_{st}.webp').convert('RGB'); t=json.load(open(f'{S}ko10/notlar/inceleme/n328/{st}_takim.json')); G=t['G']; F=t['F_dunya']
    im=R.resize((1536,1024)) if R.size!=(1536,1024) else R; OL=1203/1536*3678.75/1536; k=G/912/OL; ux=(.115*912+262)*k; uy=(.915*912+14)*k
    fx,fy=F[0]/1.5,(F[1]+240)/1.5; T=im.copy(); A=np.zeros((1024,1536),bool); Z=A.copy()
    for n,x,y,w,hh in P:
        a=Image.open(f'assets/{n}.webp').convert('RGBA').resize((round(w*k),round(hh*k)),1); o=(round(fx-ux+x*k),round(fy-uy+y*k)); L=Image.new('RGBA',(1536,1024)); L.paste(a,o); T.paste(L,(0,0),L); m=np.asarray(L)[...,3]>=250; A|=m
        if n=='avlu_arka': Z=m
    # halka: E tuvali -> dunya -> px
    pts=[((x-166)/.7832,(y-111)/.7832) for x,y in t['halka_E_tuval_px']]
    I=Image.new('L',(1536,1024));ImageDraw.Draw(I).polygon(pts,fill=1);q=np.asarray(I)>0
    d=im.copy();ImageDraw.Draw(d).line(pts+pts[:1],fill=(0,90,255),width=3); d2=T.copy();ImageDraw.Draw(d2).line(pts+pts[:1],fill=(0,90,255),width=2)
    x0=int(min(max(0,min(p[0] for p in pts)-90),1536-820)); y0=int(max(0,fy-uy-10)); w=Image.new('RGB',(1640,620))
    w.paste(d.crop((x0,y0,x0+820,y0+620)),(0,0)); w.paste(d2.crop((x0,y0,x0+820,y0+620)),(820,0)); w.save(f'{S}n328/engel_{h}.jpg',quality=88)
    print(h,'G',G,'halka px',q.sum(),'arka zeminiyle opak %%%.1f'%(100*(q&Z).sum()/q.sum()),'takimla opak %%%.1f'%(100*(q&A).sum()/q.sum()),R.size)
