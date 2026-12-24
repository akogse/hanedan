# N333: h10t takimi VARSAYILAN adreste (bayraksiz) acik mi, digerleri kapali mi; acilista avlu dokusu inmiyor mu. python -X utf8 -E araclar/n333_bagli.py <cikti_dizin>   (kilit disaridan). Cikis 0 = temiz
import sys, os, json, subprocess, time
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w'); import lib; from lib import *
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); bul = []; GOR = []
srv = subprocess.Popen([sys.executable, '-X', 'utf8', '-E', '-m', 'http.server', '8843', '--bind', '127.0.0.1'], cwd=KOK, stdout=-3, stderr=-3); time.sleep(1.5)
IST = "()=>window.__game.textures.getTextureKeys().filter(n=>/^avlu_/.test(n))"
try:
  with sync_playwright() as p:
    for key, q, w, h, bek in (('stage10_tam', '', 844, 390, True), ('stage10_tam', '', 667, 375, True), ('stage10_tam', '', 1050, 450, True), ('stage10_donus', '', 844, 390, False), ('stage2_tam', '', 844, 390, False), ('stage10_tam', '?avlutakim=0', 844, 390, False)):
        lib.URL = 'http://127.0.0.1:8843/index.html' + q; br, pg, errs = acik(p, w, h, 3)
        try:
            pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000); once = pg.evaluate(IST); sid = pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{if(haritaTam(bolumBul(i))===key) return i}catch(x){}} return null}", 'harita_' + key); savas(pg, sid); pg.wait_for_timeout(3000)
            r = pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');return {takim:!!b.n325,resim:b.stage.tablo.img,G:Math.round(b.castle.displayWidth),panel:(document.getElementById('hataKutu')?.textContent||'').slice(0,200),eksik:(window.__eksikDoku||[]).filter(k=>!/^[0-9a-f]{8}-[0-9a-f]{4}-/.test(k))}}")
            r.update(acilista=once, savasta=pg.evaluate(IST), hata=errs[:3]); print(key, q, w, json.dumps(r), flush=True); pg.screenshot(path=os.path.join(OUT, f'bagli_{key}{"_eski" if q else ""}_{w}x{h}.jpg'), type='jpeg', quality=90)
            if r['takim'] != bek: bul.append(f'{key}{q} takim {r["takim"]}')
            if once or (not bek and r['savasta']): bul.append(f'{key}{q} gereksiz avlu dokusu {once or r["savasta"]}')
            if errs or r['panel'] or r['eksik']: bul.append(f'{key}{q} hata {errs[:1]} {r["panel"]} {r["eksik"][:3]}')
            if not any(l.startswith('HAVA') for l in GOR):
                GOR.append('HAVA'); print('HAVA', json.dumps(pg.evaluate("()=>{const o={};for(let i=1;i<=60;i++){try{const e=bolumBul(i);if(!e)continue;const h=kaleHavasi({...e,tablo:tabloBul(e)});if(h)(o[h]??=[]).push(haritaTam(e).slice(8)+'(b'+i+')')}catch(x){}}return o}")), flush=True)
        except Exception as x: bul.append(f'{key}{q} {str(x)[:200]}')
        finally: br.close()
finally: srv.kill()
for b in bul: print('BULGU', b)
print('n333 baglama:', len(bul), 'bulgu'); sys.exit(1 if bul else 0)
