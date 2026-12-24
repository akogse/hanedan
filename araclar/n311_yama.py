# N311: yeni 1536x1024 avlu resmi -> mevcut E asset'ine YAMA (yalniz avlu bolgesi + kaldirilan plaka; geri kalan 2x dokulu eski asset korunur). python -X utf8 -E araclar/n311_yama.py <h10t|h10d>
import sys,os,json; import numpy as np
from PIL import Image, ImageDraw, ImageFilter
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YAMA={'h11t':dict(asset='tablo_stage11_tam_e',yeni='harita11_tam_avlu_duzeltilmis.png',poly=[(930,340),(1536,340),(1536,710),(930,710)],elips=[]),
      'h15t':dict(asset='tablo_stage15_tam_e',yeni='harita15_tam_avlu_duzeltilmis.png',poly=[(930,300),(1536,300),(1536,710),(930,710),(930,300)],elips=[(735,447,110,75)]),
      'h10t':dict(asset='tablo_stage10_tam_e',yeni='harita10_tam_avlu.png',poly=[(1020,330),(1440,330),(1440,640),(1000,640),(940,600),(940,520),(1020,500)],elips=[(755,468,75,50)]),
      'h10d':dict(asset='tablo_stage10_donus_e',yeni='harita10_donus_avlu.png',poly=[(1000,330),(1450,330),(1450,640),(960,640),(930,610),(930,540),(1000,500)],elips=[])}
k=sys.argv[1]; y=YAMA[k]; SP=os.environ.get('N311','C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n311'); SG='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n312_gelen'
ap=os.path.join(KOK,'assets',y['asset']+'.webp'); old=Image.open(ap).convert('RGB'); W,H=old.size; s=W/1536.0
new=Image.open(os.path.join(SG if k in ('h11t','h15t') else SP,y['yeni'])).convert('RGB').resize((W,H),Image.LANCZOS)
m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m); d.polygon([(x*s,yy*s) for x,yy in y['poly']],fill=255)
for cx,cy,rx,ry in y['elips']: d.ellipse([(cx-rx)*s,(cy-ry)*s,(cx+rx)*s,(cy+ry)*s],fill=255)
m=m.filter(ImageFilter.GaussianBlur(26))
os.makedirs(os.path.join(SP,'yedek'),exist_ok=True); old.save(os.path.join(SP,'yedek',y['asset']+'_eski.png'))
out=Image.composite(new,old,m); out.save(ap,quality=90,method=4); print(k,'yama yazildi',ap,out.size)
