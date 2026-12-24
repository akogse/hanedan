# N335: avlu.onsur (on sur parcasi) kahramani/dusmani orter mi? Kahramanin ILK durma yerinde sprite'inin onsur'un arkasinda kalan payi + yolun son 600 biriminde dusman boyu bir kutunun ortulme payi. python -X utf8 -E araclar/n335_onsur.py <cikti> <etiket> [h02t ...]   (kilit disaridan)
import sys, os, json, subprocess, time, re
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT, et = sys.argv[1:3]; HL = sys.argv[3:] or ['h02t', 'h03t', 'h04t', 'h10t', 'h11t', 'h15t', 'h10d', 'h04d']; PORT = '8843'; lib.URL = 'http://127.0.0.1:%s/index.html' % PORT
OLC = """async()=>{const b=window.__game.scene.getScene('Battle'),h=b.hero,O=b.children.list.find(c=>c.type==='Image'&&/_onsur$/.test(c.texture?.key??'')),v=h.view.getBounds(),S=h.img??h.view,B=S.getBounds();
 const r={kahraman:[h.x,h.y].map(Math.round),kahDerinlik:h.view.depth,onsur:O&&{key:O.texture.key,depth:O.depth},kutu:[B.x,B.y,B.width,B.height].map(Math.round),yolSonu:b.paths.map(p=>{const q=p.at(p.length);return[Math.round(q.x),Math.round(q.y)]}),
 kapida:b.paths[0].length-b.paths[0].nearest(h.x,h.y).dist};
 if(!O){r.ort=null;return r}
 const im=new Image();im.src=zt[O.texture.key];await im.decode();const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(im,0,0);const D=x.getImageData(0,0,im.width,im.height).data;
 const A=(X,Y)=>{const u=Math.floor((X-O.x)/O.displayWidth*im.width),w=Math.floor((Y-O.y)/O.displayHeight*im.height);return u<0||w<0||u>=im.width||w>=im.height?0:D[(w*im.width+u)*4+3]};
 const pay=(X,Y,g,y,der)=>{let n=0,k=0;for(let i=0;i<14;i++)for(let j=0;j<20;j++){n++;if(der<O.depth&&A(X-g/2+g*(i+.5)/14,Y-y+y*(j+.5)/20)>128)k++}return +(100*k/n).toFixed(1)};
 r.ort=pay(h.x,h.y,60,150,h.view.depth);r.bas=pay(h.x,h.y-105,40,45,h.view.depth);
 const P=b.paths[0];r.dusman=[];for(let s=600;s>=0;s-=50){const q=P.at(P.length-s);r.dusman.push([s,pay(q.x,q.y,60,130,q.y)])}
 return r}"""
srv = subprocess.Popen([sys.executable, '-X', 'utf8', '-E', '-m', 'http.server', PORT, '--bind', '127.0.0.1'], cwd=KOK, stdout=-3, stderr=-3); time.sleep(1.5); R = {}
try:
  with sync_playwright() as p:
    for h in HL:
        m = re.fullmatch(r'h(\d+)([td])', h); key = 'harita_stage%d_%s' % (int(m[1]), {'t': 'tam', 'd': 'donus'}[m[2]]); br, pg, errs = acik(p, 844, 390, 3)
        try:
            sid = pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}", key); savas(pg, sid); pg.wait_for_timeout(1500)
            f = os.path.join(OUT, f'{h}_{et}_844x390.jpg'); pg.screenshot(path=f, type='jpeg', quality=90); r = pg.evaluate(OLC)
            e = pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,v=c.worldView,o=b.game.canvas.getBoundingClientRect().height/b.scale.height;return [(b.hero.x-v.x)*c.zoom*o,(b.hero.y-v.y)*c.zoom*o]}"); r['ekran'] = [round(q) for q in e]
            I = Image.open(f); x, y = e[0] * 3, e[1] * 3; I.crop((int(x - 160), int(y - 170), int(x + 160), int(y + 70))).resize((640, 480), 3).save(os.path.join(OUT, f'{h}_{et}_kahraman.jpg'), quality=90)
            r['hata'] = errs[:2]; R[h] = r; print(h, json.dumps(r), flush=True); json.dump(R, open(os.path.join(OUT, f'onsur_{et}.json'), 'w'), indent=1)
        finally: br.close()
finally: srv.terminate()
