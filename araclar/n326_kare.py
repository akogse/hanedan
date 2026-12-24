# N326: ?avlutakim=1 ile gercek oyundan deviceScaleFactor 3 kareler (buyutme YOK): dolu kule 3 ekran + kale kirpmasi; 844x390'da sira kareleri (kahraman durusu, dusman kopru ucunda/ustunde, ikisi birlikte) + agir hasar.
# python -X utf8 -E araclar/n326_kare.py <h10t> [cikti_dizin]     (ortak tarayici kilidi disaridan alinir)
import sys, os, json, subprocess, time, re
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *; from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); h = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(KOK, 'notlar/inceleme/n326'); PORT = '8843'
m = re.fullmatch(r'h(\d+)([td])', h); key = 'harita_stage%d_%s' % (int(m.group(1)), {'t': 'tam', 'd': 'donus'}[m.group(2)]); lib.URL = 'http://127.0.0.1:%s/index.html?avlutakim=1' % PORT
srv = subprocess.Popen([sys.executable, '-X', 'utf8', '-E', '-m', 'http.server', PORT, '--bind', '127.0.0.1'], cwd=KOK, stdout=-3, stderr=-3); time.sleep(1.5)
B = """()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,k=b.castle,H=b.scale.height,wv=c.worldView,o=b.game.canvas.getBoundingClientRect().height/H,z=c.zoom*o,G=k.displayWidth,T=b.n325,q=AVLUTAKIM.BB,X=k.x-k.originX*G,Y=k.y-k.originY*G,S=(x,y)=>[Math.round((x-wv.x)*z),Math.round((y-wv.y)*z)],A=b.n278AV,vx=c.midPoint.x-c.width/c.zoom/2,vy=c.midPoint.y-c.height/c.zoom/2;
const s=n278KaleOlcek(A.F,A.KF,c.width,c.height,c.zoom,vx,vy,MENU_UST,MENU_ALT,b.scale.displaySize.height,null,null,A.BB);
const KU=(q)=>[q.x-q.originX*q.displayWidth,q.y-q.originY*q.displayHeight,q.displayWidth,q.displayHeight],TL={arka:T?.arka,on:T?.on,dir:T?.dir,kale:k};
return {harita:haritaTam(b.stage).slice(7),takim_dunya:T&&{...Object.fromEntries(Object.entries(TL).map(([a,q])=>[a,KU(q)])),doku:Object.fromEntries(Object.entries(TL).map(([a,q])=>[a,q.texture.key])),d:Object.fromEntries(Object.entries(TL).map(([a,q])=>[a,q.depth])),Fy:T.F.y,resim:[-687.375,-698.25,3678.75,2452.5],ekran:[wv.x,wv.y,wv.width,wv.height]},resim:b.stage.tablo.img,F:[k.x,k.y],G:Math.round(G),G_max:Math.round(s.G),sinir:s.bagli,L:Object.fromEntries(Object.entries(s.L).map(([a,v])=>[a,Math.round(v)])),derinlik:T&&{arka:Math.round(T.arka.depth),kale:Math.round(k.depth),dir:T.dir.depth,on:Math.round(T.on.depth)},tint:T&&[k.tintTopLeft,T.arka.tintTopLeft,T.on.tintTopLeft],kutu_css:[...S(X+q[0]*G,Y+q[1]*G),...S(X+q[2]*G,Y+q[3]*G)],kahraman:[Math.round(b.hero.x),Math.round(b.hero.y)],F_css:S(k.x,k.y),z,kule:b.towers.filter(Boolean).length,yuva:b.stage.buildSpots.length,yol_uzunluk:Math.round(b.paths[0].length)}}"""
R = {}
try:
  with sync_playwright() as p:
    for w, hh in ((844, 390), (667, 375), (1050, 450)):
        br, pg, errs = acik(p, w, hh, 3)
        try:
            sid = pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}", key); savas(pg, sid); pg.wait_for_timeout(1200)
            pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};const ids=Object.keys(oe),o=['archer','fire','ballista','frost','storm'];b.stage.buildSpots.forEach((q,i)=>{const t=o[i%5];b.build(i,ids.includes(t)?t:ids[i%ids.length])})}"); pg.wait_for_timeout(4000)
            r = pg.evaluate(B); f = os.path.join(OUT, f'{h}_oyun_{w}x{hh}.jpg'); pg.screenshot(path=f, type='jpeg', quality=90); x0, y0, x1, y1 = r['kutu_css']
            kir = lambda src, ad, sol=70: Image.open(src).crop((max(0, 3 * (x0 - sol)), max(0, 3 * (y0 - 12)), min(3 * w, 3 * (x1 + 15)), min(3 * hh, 3 * (y1 + 20)))).save(os.path.join(OUT, ad), quality=92)
            kir(f, f'{h}_kale3x_{w}x{hh}.jpg')
            if w == 844:
                t = os.path.join(OUT, '_t.jpg')
                pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.towers.forEach(t=>t&&(t.update=()=>{}));b.waves.start(0)}"); pg.wait_for_timeout(7000)
                for ad, uz, kah in (('sira1_dusman_kopru_ucu', [300, 235], 0), ('sira2_dusman_kopru_ustu', [215, 150, 90], 0), ('sira3_birlikte', [235, 170], 1)):
                    r[ad] = pg.evaluate("""([uz,kah])=>{const b=window.__game.scene.getScene('Battle'),P=b.paths[0],en=b.enemies.filter(e=>e.alive&&!e.flying);b.scene.resume();b.hero.view.setVisible(!!kah);b.hero.birakHepsi();b.hero.engaged=null;
                      en.forEach((e,i)=>{e.view.setVisible(i<uz.length);if(i<uz.length){e.path=P;e.dist=P.length-uz[i];e.lane=0;const q=P.at(e.dist);e.x=q.x;e.y=q.y;e.view.setPosition(q.x,q.y).setDepth(q.y)}});
                      if(kah){const q=P.at(P.length-300);b.hero.x=b.hero.guardX=q.x;b.hero.y=b.hero.guardY=q.y;b.hero.view.setPosition(q.x,q.y).setDepth(q.y)} b.scene.pause();
                      return {dusman:en.slice(0,uz.length).map(e=>[Math.round(e.x),Math.round(e.y),Math.round(e.view.depth)]),kahraman:kah?[Math.round(b.hero.x),Math.round(b.hero.y),Math.round(b.hero.view.depth)]:null}}""", [uz, kah]); pg.wait_for_timeout(400)
                    pg.screenshot(path=t, type='jpeg', quality=92); kir(t, f'{h}_{ad}.jpg')
                r['kilit_sahne'] = 'sira kareleri elle dizilir: gizlenen figurun can cubugu ekranda kalir (oyun hatasi degil); dogal kosu ayri'
                os.remove(t)
            if w != 844:   # hasar karesi diger iki ekranda (goz v2: yalniz 844'te vardi)
                pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.castleHp=Math.max(1,Math.round(b.castleMax*.2));b.updateCastleDamage()}"); pg.wait_for_timeout(2500); t = os.path.join(OUT, '_t.jpg'); pg.screenshot(path=t, type='jpeg', quality=92); kir(t, f'{h}_hasar_{w}x{hh}.jpg'); os.remove(t)
            r['hata'] = errs[:3]; R[f'{w}x{hh}'] = r; print(w, hh, json.dumps(r), flush=True); json.dump(R, open(os.path.join(OUT, h + '_kare.json'), 'w'), indent=1)
        finally: br.close()
  # DOGAL KOSU (844x390): kulesiz gercek 1. dalga; konum/gorunurluk/hiz ELLENMEZ. Kareler: dusman kopruye 450 br kala, kahramanla dovus, kale agir hasar (yalniz kale cani %34'e cekilir, gecisi dusmanin kendi vurusu yapar)
    br, pg, errs = acik(p, 844, 390, 3)
    try:
        savas(pg, sid); pg.wait_for_timeout(1200); D = {'kareler': []}; t = os.path.join(OUT, '_t.jpg')
        pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.basarimSay=()=>{};b.castleHp=Math.round(b.castleMax*.34);b.waves.start(0)}")
        DUR = """()=>{const b=window.__game.scene.getScene('Battle');if(!b||!b.castle)return null;const L=b.paths[0].length,e=b.enemies.filter(e=>e.alive&&!e.flying);return {kalan:Math.round(Math.min(...e.map(q=>L-q.dist),9999)),can:b.castleHp,doku:b.castle.texture.key,kah:[Math.round(b.hero.x),Math.round(b.hero.y),b.hero.alive,Math.round(b.hero.hp)],dovus:!!b.hero.engaged,dusman:e.length,hiz:b.time.timeScale}}"""
        al = {'dogal1_yaklasma': lambda q: q['kalan'] < 450, 'dogal2_dovus': lambda q: q['dovus'], 'dogal3_kopru': lambda q: q['kalan'] < 180, 'dogal4_hasar': lambda q: q['doku'].endswith('_hasar')}; t0 = time.time(); kut = R['844x390']['kutu_css']
        while al and time.time() - t0 < 240:
            q = pg.evaluate(DUR)
            if not q: break
            for ad in [a for a, f in al.items() if f(q)]:
                if ad == 'dogal4_hasar': pg.wait_for_timeout(2500); q = pg.evaluate(DUR)
                del al[ad]; pg.screenshot(path=t, type='jpeg', quality=92); x0, y0, x1, y1 = kut
                Image.open(t).crop((max(0, 3 * (x0 - 90)), max(0, 3 * (y0 - 12)), min(2532, 3 * (x1 + 15)), min(1170, 3 * (y1 + 20)))).save(os.path.join(OUT, f'{h}_{ad}.jpg'), quality=92); D['kareler'].append([ad, round(time.time() - t0), q])
            pg.wait_for_timeout(250)
        D['alinamayan'] = list(al); D['hata'] = errs[:3]; R['dogal'] = D; print('dogal', json.dumps(D), flush=True); json.dump(R, open(os.path.join(OUT, h + '_kare.json'), 'w'), indent=1); os.path.exists(t) and os.remove(t)
    finally: br.close()
finally: srv.kill()
