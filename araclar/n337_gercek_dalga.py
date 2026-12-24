# N337 (goz H4): GERCEK dalga: kule yok, dalga baslar, ilk uc dusman kapiya vardiginda seri kare. python -X utf8 -E araclar/n337_gercek_dalga.py <cikti> <etiket> <sorgu|-> [h12t ...]  (kilit disaridan; env N335_EKRAN)
import sys, os, json, subprocess, time, re
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT, et, sor = sys.argv[1:4]; HL = sys.argv[4:] or ['h12t', 'h99t', 'h08t', 'h05d']; PORT = '8843'; BOS = os.environ.get('N335_BOS') == '1'
EK = [tuple(map(int, e.split('x'))) for e in os.environ.get('N335_EKRAN', '667x375,1050x450').split(',')]; lib.URL = 'http://127.0.0.1:%s/index.html%s' % (PORT, '' if sor == '-' else sor)
KAPIDA = "()=>{const b=window.__game.scene.getScene('Battle');return b.enemies.some(e=>!e.def.flying&&(e.path?.length??b.paths[e.pathIndex??0].length)-e.dist<45)}"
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
            if os.environ.get('N338_KULELI') == '1':   # dolu yuvali gercek dalga: kuleler ates eder, kare saniyeyle alinir (kapiya varan beklenmez)
                pg.evaluate(KULE); pg.evaluate(KAH); pg.wait_for_timeout(3500); pg.evaluate("()=>window.__game.scene.getScene('Battle').startNextWave()")
                for n in range(5): pg.wait_for_timeout(3500 if n else 7000); pg.screenshot(path=os.path.join(OUT, f'{h}_{et}_{w}x{y}_{n}.jpg'), type='jpeg', quality=90)
                r['hata'] = errs[:2]; r['panel'] = pg.evaluate("()=>!!document.getElementById('hataKutu')"); R[f'{h}_{w}x{y}'] = r; print(h, w, json.dumps(r), flush=True); continue
            pg.evaluate(KAH); pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.basarimSay=()=>{};b.startNextWave()/* deneme kaydinda 32 bolum 3 yildizli ama basarimlar bos: 'Ilk Zafer' paneli bu yuzden cikiyordu */;b.setSpeed?.(2)}")
            for n in range(3):
                pg.wait_for_function(KAPIDA, timeout=120000, polling=50); pg.wait_for_timeout(120 + 260 * n); pg.screenshot(path=os.path.join(OUT, f'{h}_{et}_{w}x{y}_{n}.jpg'), type='jpeg', quality=90); pg.wait_for_timeout(1500)
            if os.environ.get('N338_AGIR') == '1':   # can %33 altina GERCEK dusman hasariyla iner (dalga biterse siradaki cagrilir), darbe aninda kare
                pg.wait_for_function("()=>{const b=window.__game.scene.getScene('Battle');if(!b.enemies.length&&!b.waves.spawning)b.startNextWave();return b.castleHp>0&&b.castleHp/b.castleMax<0.33}", timeout=240000, polling=30)
                pg.screenshot(path=os.path.join(OUT, f'{h}_{et}_agir_{w}x{y}.jpg'), type='jpeg', quality=90); r['agir'] = pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');return [b.castleHp,b.castleMax,b.castle.texture.key]}")
            pg.screenshot(path=os.path.join(OUT, f'{h}_{et}_{w}x{y}.jpg'), type='jpeg', quality=90); r['hata'] = errs[:2]; r['panel'] = pg.evaluate("()=>!!document.getElementById('hataKutu')"); R[f'{h}_{w}x{y}'] = r; print(h, w, json.dumps(r), flush=True); json.dump(R, open(os.path.join(OUT, f'dusman_{et}.json'), 'w'), indent=1)
        finally: br.close()
finally: srv.terminate()
