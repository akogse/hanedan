# TABLO denge alanlarini yazar: python3 denge_yaz.py stage2_donus altin=1.4375 can=.9 ...
import re,sys
p='/tmp/th/kaynak/oyun.js'; s=open(p,'rb').read().decode(); k=sys.argv[1]; i=s.index(f'harita_{k}: {{',s.index('var TABLO')); e=s.index('\n  },',i); g=s[i:e]
for a in sys.argv[2:]:
    n,v=a.split('='); g2,c=re.subn(r'(\n    %s: )-?[\d.]+'%n,r'\g<1>'+v,g)
    if c==0: g2=re.sub(r'(\n    img: "[^"]+",)',r'\1\n    %s: %s,'%(n,v),g,count=1); c='eklendi'
    g=g2; print(k,n,v,c)
s=s[:i]+g+s[e:]; open(p,'wb').write(s.encode())
