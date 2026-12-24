import sys,os,json; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
from PIL import Image
KD='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/t270/notlar/inceleme/n289/isik/'; os.makedirs(KD,exist_ok=True)
# python n289_isik.py harita etiket '{"tint":16752768,"doy":0.1,"kon":0,"hava":"gece","js":"..."}' ...  (cok varyant: her biri ayri arguman)
hm=sys.argv[1]; tag=sys.argv[2]; V=[json.loads(a) for a in sys.argv[3:]] or [{}]
lib.URL='http://127.0.0.1:8796/index.html'
SET="""(o)=>{const g=window.__game,b=g.scene.getScene('Battle'),t=b.stage.tablo,c=b.castle;
 if(o.hava!==undefined){t.kaleHava=o.hava; const key=o.hava?'kale_buyuk_'+o.hava:'kale_buyuk'; if(b.textures.exists(key)){b.kaleHava=key;c.setTexture(key)}}
 if('tint' in o)t.kaleTint=o.tint; if('doy' in o||'kon' in o)t.kaleIsik={doy:o.doy||0,kontrast:o.kon||0};
 try{c.preFX&&c.preFX.clear()}catch(e){} c.kiOk=false; b.kaleTint();
 if(o.js){(new Function('b','c','t',o.js))(b,c,t)}
 const k=g.canvas.getBoundingClientRect().width/g.scale.width,cm=b.cameras.main,v=cm.worldView,z=cm.zoom*k;const r=c.getBounds();
 return {x:(r.x-v.x)*z,y:(r.y-v.y)*z,w:r.width*z,h:r.height*z}}"""
with sync_playwright() as p:
    br,pg,errs=acik(p,844,390)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+hm)
    savas(pg,sid); pg.wait_for_timeout(2500)
    for i,v in enumerate(V):
        r=pg.evaluate(SET,v); pg.wait_for_timeout(400)
        pad=30; x=max(0,r['x']-pad); y=max(0,r['y']-pad); w=min(844-x,r['w']+2*pad); h=min(390-y,r['h']+2*pad)
        pg.screenshot(path=KD+f'{hm}_{tag}{i}.png',clip=dict(x=x,y=y,width=w,height=h)); print(i,v,[round(q) for q in (x,y,w,h)])
    if '--tam' in os.environ.get('ARGS',''): pass
    br.close()
