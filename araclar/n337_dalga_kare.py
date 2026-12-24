# N337: dalga ani: butun yollarda duran dusman + kuleler, kahraman kopruden uzakta (once dusmansiz _kopru karesi). python -X utf8 -E araclar/n337_dalga_kare.py <cikti> <etiket> <sorgu|-> [h12t ...]  (kilit disaridan; env N335_EKRAN)
import sys, os, json, subprocess, time, re
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT, et, sor = sys.argv[1:4]; HL = sys.argv[4:] or ['h12t', 'h99t', 'h08t', 'h05d']; PORT = '8843'; BOS = os.environ.get('N335_BOS') == '1'
EK = [tuple(map(int, e.split('x'))) for e in os.environ.get('N335_EKRAN', '844x390,667x375,1050x450').split(',')]; lib.URL = 'http://127.0.0.1:%s/index.html%s' % (PORT, '' if sor == '-' else sor)
DIZ = """()=>{const b=window.__game.scene.getScene('Battle'),T=Object.keys(Te).filter(i=>!Te[i].boss&&!Te[i].flying&&!Te[i].sampiyon);window.__D=[];
 b.paths.forEach((P,pi)=>{for(let s=60;s<P.length;s+=(s<700?130:210)){const d=b.spawnEnemy(T[(window.__D.length*3)%T.length],pi,null,0,P.length-s,null);d.speed=0;d.hp=d.maxHp*(.4+.08*(window.__D.length%8));window.__D.push([s,d])}});return b.paths.map(p=>Math.round(p.length))}"""
KULE = "()=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};const ids=Object.keys(oe),o=['archer','fire','ballista','frost','storm'];b.stage.buildSpots.forEach((q,i)=>{const t=o[i%5];b.build(i,ids.includes(t)?t:ids[i%ids.length])});b.towers.forEach(t=>t&&t.insaBitir?.())}"
# kahraman koprunun ucundan cekilir: doseme-kopru birlesimi acikta gorunur
KAH = "()=>{const b=window.__game.scene.getScene('Battle'),h=b.hero,x=h.x-420,y=h.y+150;h.moveTo(x,y);return [Math.round(x),Math.round(y)]}"
OLC = """async()=>{const b=window.__game.scene.getScene('Battle'),O=b.children.list.find(c=>c.type==='Image'&&/_onsur$/.test(c.texture?.key??''));if(!O)return null;const im=new Image();im.src=zt[O.texture.key];await im.decode();const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(im,0,0);const D=x.getImageData(0,0,im.width,im.height).data;
 const A=(X,Y)=>{const u=Math.floor((X-O.x)/O.displayWidth*im.width),w=Math.floor((Y-O.y)/O.displayHeight*im.height);return u<0||w<0||u>=im.width||w>=im.height?0:D[(w*im.width+u)*4+3]};
 return window.__D.map(([s,d])=>{const v=d.view;let n=0,k=0;for(let i=0;i<14;i++)for(let j=0;j<20;j++){n++;if(v.depth<O.depth&&A(d.x-30+60*(i+.5)/14,d.y-115+115*(j+.5)/20)>128)k++}return{s,x:Math.round(d.x),y:Math.round(d.y),derinlik:+v.depth.toFixed(1),ort:Math.round(100*k/n)}})}"""
srv = subprocess.Popen([sys.executable, '-X', 'utf8', '-E', '-m', 'http.server', PORT, '--bind', '127.0.0.1'], cwd=KOK, stdout=-3, stderr=-3); time.sleep(1.5); R = {}
try:
  with sync_playwright() as p:
    for h in HL:
      for w, y in EK:
        m = re.fullmatch(r'h(\d+)([td])', h); key = 'harita_stage%d_%s' % (int(m[1]), {'t': 'tam', 'd': 'donus'}[m[2]]); br, pg, errs = acik(p, w, y, 3)
        try:
            sid = pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}", key); savas(pg, sid); pg.wait_for_timeout(1500); r = {}
            pg.evaluate(KULE); r['kah'] = pg.evaluate(KAH); pg.wait_for_timeout(9000); r['kaleG'] = pg.evaluate("()=>window.__game.scene.getScene('Battle').n278Log?.G"); pg.screenshot(path=os.path.join(OUT, f'{h}_{et}_kopru_{w}x{y}.jpg'), type='jpeg', quality=90)
            r['yol'] = pg.evaluate(DIZ); pg.wait_for_timeout(1200); r['dusman'] = pg.evaluate(OLC)
            pg.screenshot(path=os.path.join(OUT, f'{h}_{et}_{w}x{y}.jpg'), type='jpeg', quality=90); r['hata'] = errs[:2]; r['panel'] = pg.evaluate("()=>!!document.getElementById('hataKutu')"); R[f'{h}_{w}x{y}'] = r; print(h, w, json.dumps(r), flush=True); json.dump(R, open(os.path.join(OUT, f'dusman_{et}.json'), 'w'), indent=1)
        finally: br.close()
finally: srv.terminate()
