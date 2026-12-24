# N316 (GitHub Actions): headless Chromium ile oyunu yerel sunucuda acar; her harita icin 844x390 ve 1050x450 BOS (acilis) ve DOLU (tum yuvalara kule) kare + kale3x kirpma + kale F/G/kamera JSON.
# Kullanim (CI): python araclar/n316_kare_ci.py <cikti_dizin> <port> <harita_anahtari...>   (ornek: stage10_tam stage4_donus); sunucu onceden acik olmali.
import sys, os, json, io
from playwright.sync_api import sync_playwright
from PIL import Image
OUT = sys.argv[1]; PORT = sys.argv[2]; KEYS = sys.argv[3:]
URL = f"http://127.0.0.1:{PORT}/index.html" + os.environ.get("SIS_QS", "")
SIS = os.environ.get("SIS") == "1"   # N326: video/sis katmani kenar olcumu (video gorunur - gizli fark goruntusu, kenar gradyani)
import numpy as np
SAVE = {"version": 1, "lang": "tr", "identity": "commander", "kingdom": "Kuzeyhan", "hero": "aldric", "ilkKahraman": "aldric", "katilan": ["aldric", "sarya", "velmora", "thorgar"],
        "bestStars": {str(i): 3 for i in range(1, 33)}, "tutorialDone": {k: True for k in ["basics", "burn", "combo", "spell", "hero", "mine", "flying", "branch", "rally", "fusion"]}, "introDone": True, "mapSeen": 40,
        "rehber": {"ilk": 1, "z1": 1, "z2": 1, "z3": 1, "z4": 1, "z8": 1, "hz": 1, "el": 1, "z5": 1, "z6": 1, "z7": 1, "z9": 1}, "sefer": 2, "yildiz3": 1, "seenTowers": [], "perdeGor": {str(i): 1 for i in range(1, 9)}}
BAT = "(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()"


def ok(pg, c, to=200000):
    try:
        pg.wait_for_function(c, timeout=to)
        return True
    except Exception:
        return False


def acik(pw, w, h):
    br = pw.chromium.launch(args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=1, service_workers="block")
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
    pg.add_init_script("localStorage.setItem('hanedan-kusatmasi-save-v1',%s)" % json.dumps(json.dumps(SAVE)))
    pg.goto(URL)
    ok(pg, "window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", 120000)
    ok(pg, "window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", 200000)
    return br, pg, errs


def savas(pg, sid):
    pg.evaluate("""(sid)=>{const s=P(); s.rehber={ilk:1,z1:1,z2:1,z3:1,z8:1,hz:1,el:1}; s.seenTowers=Object.keys(oe); s.seenEnemies=s.seenEnemies||[]; Object.defineProperty(s.seenEnemies,"includes",{value:()=>true,enumerable:false}); j(); seferKur(); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); Object.getPrototypeOf(g.scene.getScene('Hud')).modal=function(){return Promise.resolve();}; g.scene.start('Battle',{stageId:sid}); }""", sid)
    r = ok(pg, BAT, 120000)
    pg.wait_for_timeout(1500)
    return r


KALE = """()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,k=b.castle;
 const f=b.game.canvas.clientWidth/b.scale.gameSize.width, z=c.zoom*f, o=c.getWorldPoint(0,0), zz=c.zoom; const x0=(k.x-k.originX*k.displayWidth-o.x)*z, y0=(k.y-k.originY*k.displayHeight-o.y)*z;
 return {F:[k.x,k.y],G:k.displayWidth,zoom:zz,olcek:f,kutu:[x0,y0,k.displayWidth*z,k.displayHeight*z],plaka:b.stage.buildSpots.length,kule:b.towers.length}}"""

os.makedirs(OUT, exist_ok=True)
R = {}
with sync_playwright() as p:
    for key in KEYS:
        for (w, h) in ((844, 390), (1050, 450)):
            ad = f"{key}_{w}x{h}"
            r = {}
            try:
                br, pg, errs = acik(p, w, h)
                sid = pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}", 'harita_' + key)
                if sid is None:
                    r['hata'] = 'harita bulunamadi'
                    br.close()
                    R[ad] = r
                    continue
                savas(pg, sid)
                pg.wait_for_timeout(2500)
                if SIS:
                    A = np.asarray(Image.open(io.BytesIO(pg.screenshot(type='png'))).convert('RGB')).astype(float)
                    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); if(b.tabloVideoObj) b.tabloVideoObj.setVisible(false)}")
                    pg.wait_for_timeout(300)
                    B = np.asarray(Image.open(io.BytesIO(pg.screenshot(type='png'))).convert('RGB')).astype(float)
                    D = np.abs(A - B).sum(axis=2)
                    D[:int(h * 0.12)] = 0; D[int(h * 0.82):] = 0   # ust/alt HUD bandi disarida
                    for _ in range(2):
                        D = (D + np.roll(D, 1, 0) + np.roll(D, -1, 0) + np.roll(D, 1, 1) + np.roll(D, -1, 1)) / 5
                    Lm = A.mean(axis=2); dy_ = np.abs(np.diff(Lm, axis=0))[:, int(w * 0.15):int(w * 0.85)].mean(axis=1); lo, hi = int(h * 0.15), int(h * 0.82)
                    yr = int(np.argmax(dy_[lo:hi])) + lo; med = float(np.median(dy_[lo:hi])) + 1e-6
                    Dp = D[:, int(w * 0.15):int(w * 0.85)].mean(axis=1); dd_ = np.abs(np.diff(Dp)); yv = int(np.argmax(dd_[lo:hi])) + lo
                    yat = {'kare_yatay_y': yr, 'kare_yatay_oran': round(float(dy_[yr] / med), 1), 'fark_yatay_y': yv, 'fark_yatay_g': round(float(dd_[yv]), 2)}
                    gy, gx = np.gradient(D); M = np.hypot(gx, gy); my, mx = np.unravel_index(np.argmax(M), M.shape)
                    r['sis'] = {'video_var': bool(pg.evaluate("()=>!!window.__game.scene.getScene('Battle').tabloVideoObj")), 'fark_ort': round(float(D.mean()), 2), 'fark_maks': round(float(D.max()), 1), 'kenar_maks': round(float(M.max()), 2), 'kenar_yer': [int(mx), int(my)], 'kenar_p99': round(float(np.percentile(M, 99.9)), 2), **yat}
                    Image.fromarray(np.clip(D * 2, 0, 255).astype('uint8')).save(os.path.join(OUT, ad + '_videofark.jpg'), quality=85)
                    pg.screenshot(path=os.path.join(OUT, ad + '_bos.jpg'), type='jpeg', quality=85)
                    r['hata'] = errs[:3]; br.close(); R[ad] = r; json.dump(R, open(os.path.join(OUT, 'kare.json'), 'w'), indent=1); print(ad, json.dumps(r['sis']), flush=True); continue
                r['bos'] = pg.evaluate(KALE)
                pg.screenshot(path=os.path.join(OUT, ad + '_bos.jpg'), type='jpeg', quality=85)
                kb = r['bos']['kutu']
                pad = 20
                x0 = max(0, kb[0] - pad)
                y0 = max(0, kb[1] - pad)
                clip = {"x": x0, "y": y0, "width": min(w - x0, kb[2] + 2 * pad), "height": min(h - y0, kb[3] + 2 * pad)}
                if clip['width'] > 20 and clip['height'] > 20:
                    im = Image.open(io.BytesIO(pg.screenshot(clip=clip, type='png'))).convert('RGB')
                    im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS)
                    im.save(os.path.join(OUT, ad + '_kale3x.jpg'), quality=88)
                ids = pg.evaluate("Object.keys(oe)")
                order = ['archer', 'fire', 'ballista', 'frost', 'storm']
                n = pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};return b.stage.buildSpots.length}")
                for i in range(n):
                    t = order[i % 5]
                    t = t if t in ids else ids[i % len(ids)]
                    pg.evaluate("([i,t])=>{const b=window.__game.scene.getScene('Battle');b.build(i,t)}", [i, t])
                pg.wait_for_timeout(4500)
                r['dolu'] = pg.evaluate(KALE)
                pg.screenshot(path=os.path.join(OUT, ad + '_dolu.jpg'), type='jpeg', quality=85)
                r['hata'] = errs[:3]
                br.close()
            except Exception as e:
                r['istisna'] = str(e)[:300]
            R[ad] = r
            json.dump(R, open(os.path.join(OUT, 'kare.json'), 'w'), indent=1)
            print(ad, json.dumps({k: v for k, v in r.items() if k != 'bos'})[:240], flush=True)
