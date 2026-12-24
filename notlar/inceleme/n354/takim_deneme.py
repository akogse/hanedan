# N316 (GitHub Actions): headless Chromium ile oyunu yerel sunucuda acar; her harita icin 844x390 ve 1050x450 BOS (acilis) ve DOLU (tum yuvalara kule) kare + kale3x kirpma + kale F/G/kamera JSON.
# Kullanim (CI): python araclar/n316_kare_ci.py <cikti_dizin> <port> <harita_anahtari...>   (ornek: stage10_tam stage4_donus); sunucu onceden acik olmali.
import sys, os, json, io
from playwright.sync_api import sync_playwright
from PIL import Image
OUT = sys.argv[1]; PORT = sys.argv[2]; KEYS = sys.argv[3:]
URL = f"http://127.0.0.1:{PORT}/index.html" + os.environ.get("SIS_QS", "")
import sys as _s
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
    br = pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    ctx = br.new_context(viewport={"width": w, "height": h}, device_scale_factor=2, service_workers="block")
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
    pg.add_init_script("localStorage.setItem('hanedan-kusatmasi-save-v1',%s)" % json.dumps(json.dumps(SAVE)))
    pg.goto(URL)
    ok(pg, "window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", 120000)
    ok(pg, "window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", 200000)
    return br, pg, errs


def savas(pg, sid):
    pg.evaluate("""(sid)=>{const s=P(); s.rehber={ilk:1,z1:1,z2:1,z3:1,z8:1,hz:1,el:1}; s.seenTowers=Object.keys(oe); s.seenEnemies=s.seenEnemies||[]; Object.defineProperty(s.seenEnemies,"includes",{value:()=>true,enumerable:false,configurable:true}); j(); seferKur(); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); Object.getPrototypeOf(g.scene.getScene('Hud')).modal=function(){return Promise.resolve();}; g.scene.start('Battle',{stageId:sid}); }""", sid)
    r = ok(pg, BAT, 120000)
    pg.wait_for_timeout(1500)
    return r


KALE = """()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,k=b.castle;
 const f=b.game.canvas.clientWidth/b.scale.gameSize.width, z=c.zoom*f, o=c.getWorldPoint(0,0), zz=c.zoom; const x0=(k.x-k.originX*k.displayWidth-o.x)*z, y0=(k.y-k.originY*k.displayHeight-o.y)*z;
 return {F:[k.x,k.y],G:k.displayWidth,zoom:zz,olcek:f,kutu:[x0,y0,k.displayWidth*z,k.displayHeight*z],plaka:b.stage.buildSpots.length,kule:b.towers.length}}"""


KULE = "()=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};const ids=Object.keys(oe),o=['archer','fire','ballista','frost','storm'];b.stage.buildSpots.forEach((q,i)=>{const t=o[i%5];b.build(i,ids.includes(t)?t:ids[i%ids.length])});b.towers.forEach(t=>t&&t.insaBitir?.())}"
with sync_playwright() as p:
  for w,h in [tuple(map(int,e.split("x"))) for e in os.environ["EK"].split(",")]:
    br,pg,errs=acik(p,w,h); print(w,h,'acildi',flush=True)
    print(json.dumps(pg.evaluate("()=>{const r={};for(let i=1;i<=100;i++){try{const e=bolumBul(i);if(e)r[i]=haritaTam(e)}catch(x){}}return r}")),flush=True)
    pg.screenshot(path=f"{OUT}/acilis_{w}.jpg",type="jpeg",timeout=180000,quality=88)
    for key in KEYS:
      sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+key)
      T=json.loads(os.environ['TK']).get(key)
      if T: pg.evaluate("([k,t])=>{const T=TABLO['harita_'+k];T.takim=t;}",[key,T])
      savas(pg,sid); pg.wait_for_timeout(1500); pg.screenshot(path=f"{OUT}/{key}_{w}_bos.jpg",type="jpeg",quality=90,timeout=180000); pg.evaluate(KULE); pg.wait_for_timeout(14000)
      pg.screenshot(path=f"{OUT}/{key}_{w}.jpg",type="jpeg",timeout=180000,quality=90)
      print(key,w,sid,json.dumps(pg.evaluate(KALE)),errs[:2],flush=True)
    br.close()
