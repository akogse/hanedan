# N336 kareleri (gercek oyun, 3x). kip boru: acilis + tum yuvalar kuleli, rozet kutusunun yuva/kule/HUD ortusmesi; olum: kuleler kurulu, kapida dusmanlar, ucu oldurulur, seri kare; adim: yavaslama bolgesinde tek dusman, kare basina yer degistirme / adim evresi
# python -X utf8 -E araclar/n336_kare.py <boru|olum|adim> <cikti> <etiket> [h11t ...]   (kilit disaridan; env N335_EKRAN)
import sys, os, json, subprocess, time, re
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
KOK = os.environ.get('N336_KOK') or os.path.dirname(os.path.dirname(os.path.abspath(__file__))); kip, OUT, et = sys.argv[1:4]; HL = sys.argv[4:] or ['h11t', 'h15t', 'h10d', 'h04d']; PORT = '8843'; os.makedirs(OUT, exist_ok=True)
EK = [tuple(map(int, e.split('x'))) for e in os.environ.get('N335_EKRAN', '844x390,667x375,1050x450' if kip == 'boru' else '844x390').split(',')]; lib.URL = 'http://127.0.0.1:%s/index.html' % PORT
KULE = "()=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};const ids=Object.keys(oe),o=['archer','fire','ballista','frost','storm'];b.stage.buildSpots.forEach((q,i)=>{const t=o[i%5];b.build(i,ids.includes(t)?t:ids[i%ids.length])});b.towers.forEach(t=>t&&t.insaBitir?.())}"
BORU = """()=>{const b=window.__game.scene.getScene('Battle'),H=window.__game.scene.getScene('Hud'),hud=(x,y)=>{const p=b.worldToScreen(x,y);return Ot(p.x,p.y)},k=(hud(100,0).x-hud(0,0).x)/100;
 const Y=b.stage.buildSpots.map((q,i)=>{const p=hud(q.x,q.y+22);return[p.x-88*k,p.y-(b.towers[i]?230:50)*k,p.x+88*k,p.y+50*k]});
 return H.gates.map(g=>{const x=g.c.x,y=g.c.y,B=[x-68,y-60,x+68,y+98];const o=q=>Math.max(0,Math.min(B[2],q[2])-Math.max(B[0],q[0]))*Math.max(0,Math.min(B[3],q[3])-Math.max(B[1],q[1]));return{gorunur:g.c.visible,x:Math.round(x),y:Math.round(y),yuva:Y.map((q,i)=>[i,Math.round(100*o(q)/((q[2]-q[0])*(q[3]-q[1])))]).filter(q=>q[1]>0)}})}"""
srv = subprocess.Popen([sys.executable, '-X', 'utf8', '-E', '-m', 'http.server', PORT, '--bind', '127.0.0.1'], cwd=KOK, stdout=-3, stderr=-3); time.sleep(1.5); R = {}
try:
  with sync_playwright() as p:
    for h in HL:
      for w, y in EK:
        m = re.fullmatch(r'h(\d+)([td])', h); key = 'harita_stage%d_%s' % (int(m[1]), {'t': 'tam', 'd': 'donus'}[m[2]]); br, pg, errs = acik(p, w, y, 3); K = lambda ek, **a: pg.screenshot(path=os.path.join(OUT, f'{h}_{et}_{ek}_{w}x{y}.jpg'), type='jpeg', quality=90, **a)
        try:
            sid = pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}", key); savas(pg, sid); pg.wait_for_timeout(1500); r = {}
            if kip == 'boru':
                r['bos'] = pg.evaluate(BORU); K('bos'); pg.evaluate(KULE); pg.wait_for_timeout(4000); r['kuleli'] = pg.evaluate(BORU); K('kuleli')
            elif kip == 'olum':
                pg.evaluate(KULE); pg.wait_for_timeout(3500); pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.towers.forEach(t=>t&&(t.update=()=>{}))}")
                r['dusman'] = pg.evaluate("""()=>{const b=window.__game.scene.getScene('Battle'),T=Object.keys(Te).filter(i=>!Te[i].boss&&!Te[i].flying&&!Te[i].sampiyon),P=b.paths[0];window.__D=[];[20,90,160,240,330,430,540,900,1300].forEach((s,i)=>{const d=b.spawnEnemy(T[(i*3)%T.length],0,null,0,P.length-s,null);d.speed=0;d.hp=d.maxHp*.6;window.__D.push(d)});return window.__D.map(d=>[Math.round(d.x),Math.round(d.y)])}""")
                pg.wait_for_timeout(800); K('0sira'); pg.evaluate("()=>[0,2,4].forEach(i=>window.__D[i].takeDamage?window.__D[i].takeDamage(1e9,'gercek'):(window.__D[i].hp=0))")
                for n in range(5): pg.wait_for_timeout(180); K('olum%d' % n)
                r['derinlik'] = pg.evaluate("()=>window.__D.map(d=>[d.alive,d.view?.depth])")
            else:
                r['adim'] = pg.evaluate("""async()=>{const b=window.__game.scene.getScene('Battle'),P=b.paths[0],T=Object.keys(Te).filter(i=>!Te[i].boss&&!Te[i].flying&&!Te[i].sampiyon);b.hero.x=b.hero.guardX=-400;const d=b.spawnEnemy(T[0],0,null,0,P.length-700,null),o=[];window.__d=d;let x=d.x,y=d.y,f=d.walkPhase;for(let i=0;i<8;i++){await new Promise(r=>setTimeout(r,400));const m=Math.hypot(d.x-x,d.y-y),g=(d.walkPhase-f)*(d.def.stride??150);o.push([Math.round(d.x),Math.round(d.y),+m.toFixed(1),+(g/m).toFixed(3)]);x=d.x;y=d.y;f=d.walkPhase}return{tur:T[0],satir:'x,y,yol,adim/yol',o}}""")
                for n in range(6): K('adim%d' % n); pg.wait_for_timeout(150)
            r['hata'] = errs[:2]; r['panel'] = pg.evaluate("()=>!!document.getElementById('hataKutu')"); R[f'{h}_{w}x{y}'] = r; print(h, w, json.dumps(r), flush=True); json.dump(R, open(os.path.join(OUT, f'{kip}_{et}.json'), 'w'), indent=1)
        finally: br.close()
finally: srv.terminate()
