# N376 OLCUM KAPISI: oyunun CIZDIGI kareden harita olcumu. Tek ihlalde cikis 1.
# Kullanim: python -X utf8 araclar/harita_kapisi.py <harita ...>          (h07t, h05d, h99t, stage7_tam, kizilay_tam)
#           python -X utf8 araclar/harita_kapisi.py --bagli               (butun bagli haritalar: TABLO.takim.acik)
#           python -X utf8 araclar/harita_kapisi.py --bagli --yalniz-bayat (yalniz kaydi eskimis olanlari olcer)
#           python -X utf8 araclar/harita_kapisi.py --denetle             (tarayicisiz: her bagli haritanin guncel ve gecen kaydi var mi)
#   ek: --kare <dizin> (bindirmeli kareler)  --rapor <dosya.md>  --ekran 844x390,667x375
#       --boz kule_yolda|kule_ortme|kahraman_yuva|kahraman_dugme|kahraman_kale|kale_kaydir|kale_yukari|yol_kaydir|altin  (bilerek bozar; kayit YAZMAZ)
# Cikis: 0 = hepsi olculdu ve gecti, 1 = en az bir ihlal, 2 = ihlal yok ama OLCULEMEYEN olcu var (yesil DEGIL).
# Kayit: araclar/harita_kapisi_sonuc.json (harita basina girdi parmak izi). derle.py ve gerileme.py bu kaydi zorunlu denetler.
#
# Olcum kaynagi: ekran goruntusu. Nesne maskeleri = nesne gorunur/gizli iki karenin farki (oyunun cizdigi piksel).
# Yol boyasi = kahraman/kule/HUD gizliyken alinan zemin karesinde renk+doku siniflandirmasi; oyunun yurudugu yol yalniz
# siniflandiriciya ornek verir ve "dusman boyada mi" sorusunun konusudur. Ayirt edilemezse (kar, gece) "olculemiyor".
import hashlib, io, json, math, os, re, sys, threading, functools, http.server, socketserver

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KAYIT = os.path.join(KOK, 'araclar', 'harita_kapisi_sonuc.json')
SURUM = 2   # 2: yandan kapili kalede agiz noktasi
EKRANLAR = [(667, 375), (844, 390), (1050, 450), (1194, 834)]
# kopru ucunun iki yan diregi arasi (ic taban koseleri), kale_buyuk.webp kesirleri x0,y0,x1,y1 (1:1 bakilarak olculdu: 1200 px'de (96,1086)-(212,1122))
OBEK = 6
# TABLO.altin baslangic altininin CARPANIDIR (altin = startGold x altin). 360 / 1400 gibi mutlak sayi yazilirsa oyun bozulur.
ALTIN_CARPAN = (0.5, 3.0)
KOPRU_AGZI = (0.080, 0.905, 0.177, 0.935)
# yandan kapili kale (TABLO.yan, 14 harita): agiz solda. Kullanici onayi 27 Ara 19:37 ("dogru yone baksin"); yalniz bakilan nokta, esikler ayni.
# kale_yan.webp (1536) pikselinden: arka diregin ic taban kosesi y 1101, on diregin basliginin alti y 1151 (arada gorunen aciklik); orta = oyunun KALE_YAN.agiz noktasi
KOPRU_AGZI_YAN = (62 / 1536, 1101 / 1536, 62 / 1536, 1151 / 1536)
KAPI_YAN = (430 / 1536, 1108 / 1536, 66 / 1536, 1126 / 1536)   # oyundaki KALE_YAN.kapi ve KALE_YAN.agiz
# ---- esikler (N376 maddesi; gevsetilmez)
AGIZ_KAYMA = 0.10      # |yol merkezi - agiz ortasi| / agiz genisligi
AGIZ_DOLU = 0.90       # agiz genisliginin yolla dolu orani
TABAN_PAY = 10.0       # en genis kule tabani - yol boyasi, dunya birimi
ORTME = 0.10           # bir kulenin onundekiler tarafindan ortulme orani
KH_HUD = 0.02          # kahraman pikselinin HUD altinda kalan orani
KH_KULE = 0.10         # kahraman pikselinin kule altinda kalan orani
TEPE_HUD = 0.005       # kale/kule tepesinin HUD ile ortusen orani
DUSMAN_ORAN, DUSMAN_SERI = 0.05, 60.0   # yol boyasi disinda yuruyen oran / kesintisiz boy (dunya)
# siniflandirici guvenilirlik tabani: altinda yol olculeri "olculemiyor"
TNR_TABAN, TPR_TABAN = 0.80, 0.70
HALKA_UZ = 1.7          # N380: kahraman ayak halkasi merkezi her yuvadan elips uzakligi >= 1,7 (1 = plaka kenari)
PLAKA_A, PLAKA_B = 115.5, 64.0   # plaka yari eksenleri (oyunun zeminSigdir olcusu 231x128); cizilen nesnenin kuculme orani uygulanir
CUBUK_KALE = 0.02       # N380: tac + can cubugu kutusunun kale gorseline (kopru ayagi/flama) binen payi en cok
AGIZ_PX = 1.5           # yol maskesi kenarinin piksel belirsizligi (agiz olcusunde)
GEN_TAVAN = 170.0       # yol maskesi dikine genisligi (%75) bundan buyukse maske cayira tasmistir: olculemiyor (kopru agzi ~80-105)
YOL_OLCULERI = ('agiz', 'taban_yol', 'kahraman', 'dusman_boyada')
# N384 (inceleyenin gozle yakaladiklari)
KALE_BOY = 0.9          # cizilen kale genisligi >= takim.g x 0,9 (kadraja sigmayan kaleyi oyun 200 birime kadar kucultur: 'ekranda kale yok')
YUVA_PAY = 1.0          # yuva plakasinin alt kenari ekran altindan en az bir yari yukseklik (halka payi) yukarida
YUVA_HUD = 0.02         # yuva elipsinin HUD/dugme altinda kalan payi en cok
FIGUR_YUVA = 0.04       # kahraman cizimi (govde+halka) bos yuva elipsine binen payi en cok
FIGUR_YOL = 0.05        # kahraman cizimin dusman yolu seridine binen payi EN AZ
YOL_EN = 90             # boyali yolun dunya birimi genisligi (figur olcusu)
SIMGE_PAY = 8           # simge/HUD ile kale arasinda en az bu kadar piksel (844x390 olceginde; degmek de kusur)
SIMGE_KALE = 40         # HUD simgesi ile kale cizimi ortusen piksel en cok
OLCULER = ('altin', 'kahraman_yeri', 'kale_boy', 'yuva_kadraj', 'figur', 'simge_kale','agiz', 'taban_yol', 'ortme', 'kahraman', 'halka', 'cubuk', 'kale_hud', 'kule_hud', 'dusman_boyada')
BASLIK = {'kahraman_yeri': 'kahraman yeri', 'kale_boy': 'kale boyu', 'yuva_kadraj': 'yuva kadrajda', 'figur': 'kahraman-yuva/yol (cizim)', 'simge_kale': 'simge-sur','altin': 'baslangic altini', 'agiz': 'yol-kopru agzi', 'taban_yol': 'kule tabani-yol', 'ortme': 'kule ortmesi', 'kahraman': 'kahraman', 'halka': 'ayak halkasi-yuva', 'cubuk': 'tac/cubuk-kale', 'kale_hud': 'kale tepesi-HUD', 'kule_hud': 'kule tepesi-HUD', 'dusman_boyada': 'dusman boyada'}

def oku(p):
    with open(os.path.join(KOK, p), encoding='utf-8') as f: return f.read()

def tablolar():
    t = oku('kaynak/oyun.js'); a = t.index('var TABLO = {'); t = t[a:t.index('var TABLO_VIDEO')]
    return dict(re.findall(r'\n  (harita_\w+): \{\n(.*?)\n  \},(?=\n)', t, re.S))

def bagli_haritalar():
    return [k for k, g in tablolar().items() if re.search(r'takim: \{ acik: 1', g)]

def anahtar(ad):
    m = re.fullmatch(r'h(\d\d)([td])', ad)
    if m: return 'harita_stage%d_%s' % (int(m.group(1)), 'tam' if m.group(2) == 't' else 'donus')
    return ad if ad.startswith('harita_') else 'harita_' + ad

def kisa(k):
    m = re.fullmatch(r'harita_stage(\d+)_(tam|donus)', k)
    return 'h%02d%s' % (int(m.group(1)), m.group(2)[0]) if m else k[7:]

_dosya = {}
def dosya_ozeti(p):
    if p not in _dosya:
        with open(p, 'rb') as f: _dosya[p] = hashlib.md5(f.read()).hexdigest()
    return _dosya[p]

def parmak_izi(k):
    """haritanin olcumu etkileyen girdileri: TABLO satiri, resmi/katmanlari, kale+kule gorselleri, kopru agzi, bu betik"""
    g = tablolar().get(k, '')
    h = hashlib.md5(('%d|%s|' % (SURUM, g)).encode('utf-8'))
    adlar = set(re.findall(r'"((?:tablo|zemin)_\w+)"', g))
    z = re.search(r'zemin: "(\w+)"', g)
    if z: adlar |= {'zemin_arka_' + z.group(1), 'zemin_on_' + z.group(1)}
    a = os.path.join(KOK, 'assets')
    for f in sorted(os.listdir(a)):
        ad, uz = os.path.splitext(f)
        if uz == '.webp' and (ad in adlar or ad.startswith(('kale_buyuk', 'avlu_', 'kule_'))): h.update((f + dosya_ozeti(os.path.join(a, f))).encode())
    y = json.loads(oku('araclar/yuvalar.json'))
    h.update(json.dumps(y.get('kale_buyuk')).encode())
    h.update(oku('araclar/harita_kapisi.py').replace('\r', '').encode('utf-8'))
    h.update(oku('araclar/kahraman_yeri.py').replace('\r', '').encode('utf-8'))
    return h.hexdigest()[:16]

def kayit_oku():
    return json.loads(oku('araclar/harita_kapisi_sonuc.json')) if os.path.exists(KAYIT) else {}

def altin_carpani(k):
    m = re.search(r'(?m)^    altin: ([\d.]+)', tablolar().get(k, ''))
    return float(m.group(1)) if m else 1.0

def altin_bozuk(k):
    c = altin_carpani(k)
    return None if ALTIN_CARPAN[0] <= c <= ALTIN_CARPAN[1] else f'TABLO.altin {c:g} beklenen carpan araligi {ALTIN_CARPAN[0]:g}-{ALTIN_CARPAN[1]:g} disinda'

def denetle():
    r = kayit_oku(); kirmizi, olculemez = [], []
    for k in tablolar():     # tarayicisiz: bagli olsun olmasin her harita
        x = altin_bozuk(k)
        if x: kirmizi.append(f'{kisa(k)}: {x}')
    for k in bagli_haritalar():
        e = r.get(k)
        if not e: kirmizi.append(f'{kisa(k)}: kapi kaydi yok (olculmedi)')
        elif e['iz'] != parmak_izi(k): kirmizi.append(f'{kisa(k)}: kayit eski (girdi degisti, yeniden olc)')
        elif e['cikis'] == 1: kirmizi.append(f'{kisa(k)}: ihlal ({", ".join(e["ihlal"])})')
        elif e['cikis'] == 2: olculemez.append(f'{kisa(k)}: olculemiyor ({", ".join(e["olculemez"])})')
    for x in kirmizi + olculemez: print('BULGU', x)
    n = len(bagli_haritalar())
    print(f'harita kapisi: {n} bagli harita, {len(kirmizi)} kirmizi, {len(olculemez)} olculemeyen')
    return 1 if kirmizi else 2 if olculemez else 0

# ---------------------------------------------------------------- tarayici
SAVE = {"version": 1, "lang": "tr", "identity": "commander", "kingdom": "Kuzeyhan", "hero": "aldric", "ilkKahraman": "aldric", "katilan": ["aldric", "sarya", "velmora", "thorgar"],
        "bestStars": {str(i): 3 for i in range(1, 33)}, "tutorialDone": {k: True for k in ["basics", "burn", "combo", "spell", "hero", "mine", "flying", "branch", "rally", "fusion"]}, "introDone": True, "mapSeen": 40,
        "rehber": {"ilk": 1, "z1": 1, "z2": 1, "z3": 1, "z4": 1, "z5": 1, "z6": 1, "z7": 1, "z8": 1, "z9": 1, "hz": 1, "el": 1, "vaka": 1}, "sefer": 2, "yildiz3": 1, "seenTowers": [], "perdeGor": {str(i): 1 for i in range(1, 9)}}
B = "window.__game.scene.getScene('Battle')"
JS_SID = """(key)=>{seferKur(); for(let i=1;i<=120;i++){try{const e=bolumBul(i); if(e&&haritaTam(e)===key) return i}catch(x){}}
 for(const k in SEFER){const s=SEFER[k]; if(!s.s) continue; for(const h of s.s){P().secim={...(P().secim||{}),[k]:h}; j(); seferKur(); for(let i=1;i<=32;i++){try{if(haritaTam(bolumBul(i))===key) return i}catch(x){}}}}
 try{if(haritaTam(bolumBul(KIZILAY_ID))===key) return KIZILAY_ID}catch(x){} return null}"""
JS_BASLA = """(sid)=>{const s=P(); s.seenTowers=Object.keys(oe); s.seenEnemies=s.seenEnemies||[]; try{Object.defineProperty(s.seenEnemies,"includes",{value:()=>true,enumerable:false,configurable:true})}catch(e){}
 const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.getScene('Hud').sys.settings.visible=true; Object.getPrototypeOf(g.scene.getScene('Hud')).modal=function(){return Promise.resolve();}; g.scene.start('Battle',{stageId:sid}); }"""
JS_HAZIR = f"(()=>{{const b={B}; return !!(b&&b.sys.isActive()&&b.castle&&b.hero&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)}})()"
JS_KAM = f"()=>{{const b={B},c=b.cameras.main; return [c.worldView.x,c.worldView.y,c.zoom,b.castle.displayWidth].map(v=>Math.round(v*10))+''}}"
JS_BILGI = f"""()=>{{const b={B},c=b.cameras.main,k=b.castle,cv=window.__game.canvas.getBoundingClientRect(),sc=cv.width/window.__game.scale.width;
 return {{s:sc,z:c.zoom*sc,vx:c.worldView.x,vy:c.worldView.y,ox:cv.left,oy:cv.top,
  yollar:b.paths.map(p=>{{const o=[];for(let d=0;d<=p.length;d+=8){{const q=p.at(d);o.push([q.x,q.y])}}return o}}),
  simge:(()=>{{const h=window.__game.scene.getScene('Hud'),w=h&&h.wavePreview; if(!w||!w.visible||!w.active) return []; const m=h.cameras.main;
    return w.list.filter(o=>o.visible&&o.getBounds&&(o.type==='Arc'||o.texture?.key==='brf_madalyon_dusman')).map(o=>{{const r=o.getBounds(); return [(r.x-m.worldView.x)*m.zoom*sc+cv.left,(r.y-m.worldView.y)*m.zoom*sc+cv.top,r.width*m.zoom*sc,r.height*m.zoom*sc]}})}})(),
  yuva:b.stage.buildSpots.map(q=>[q.x,q.y]), gtak:b.stage.tablo?.takim?.g||0, kale:{{x:k.x,y:k.y,w:k.displayWidth,h:k.displayHeight,ox:k.originX,oy:k.originY,flip:k.flipX,d:k.depth,yan:!!KALE_YAN.sec(b.stage.tablo)}},
  kahraman:[b.hero.view.x,b.hero.view.y], halka:[b.hero.view.x,b.hero.view.y+4*b.hero.view.scaleY],
  plaka:b.stage.buildSpots.map((q,i)=>{{const kd=b.kaideler?.[i]; if(kd) return [kd.x,kd.y,kd.displayWidth/252]; const s=b.spotImgs?.[i]; if(s&&s.active&&s.alpha>0.05&&s.displayWidth>190) return [s.x,s.y,Math.min(1,s.displayWidth/230)]; return [q.x,q.y+22,1]}}),
  cubuk:(()=>{{const h=b.hero; if(!h.img) return null; const ck='bar_cerceve_dost', K=BAR_KANAL[ck], B=11; const ust=figurUstu(h.view,h.img)-4-(B/(K[3]-K[2]))*(1-K[2]); return cubukKutu(h.x,ust,90,B,K)}})(), tipler:Object.keys(oe).filter(t=>oe[t].implemented&&t!=='mine')}}}}"""
JS_DUR = f"""()=>{{const b={B},g=window.__game; b.tabloVideoObj?.video?.pause?.(); b.bars?.setVisible(false); b.scene.pause(); g.scene.getScene('Hud').scene.pause();}}"""
JS_KARE = "()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(1))))"
# ne: {hud, kahraman, kuleler:[i..] | null(hepsi gizli), kale}
JS_GOSTER = f"""(n)=>{{const b={B},g=window.__game; g.scene.getScene('Hud').sys.settings.visible=!!n.hud;
 b.hero.view.setVisible(!!n.kahraman); const kendi=new Set(b.towers.map(t=>t&&t.sprite)); b.__once&&b.children.list.forEach(o=>{{if(!b.__once.has(o)&&!kendi.has(o)) o.setVisible(false)}}); b.towers.forEach((t,i)=>{{t?.sprite?.setVisible(n.kuleler.includes(i))}});
 b.castle.setVisible(n.kale!==false); b.n325?.dik?.setVisible(n.kale!==false);}}"""
JS_KUR = f"""(tip)=>{{const b={B}; b.gold=999999; b.basarimSay=()=>{{}}; b.mey=null; b.__once=new Set(b.children.list);
 b.stage.buildSpots.forEach((q,i)=>{{ if(b.towers[i]) return; b.build(i,tip); const t=b.towers[i]; if(!t) return; t.insaBitir?.(); t.level=3; t.applyArt(); }});
 b.tweens.timeScale=30; b.time.timeScale=30; b.anims.globalTimeScale=4; return b.towers.filter(Boolean).length}}"""
JS_KURULDU = f"()=>{{const b={B};return b.towers.every(t=>!t||(!t.insaGr&&!b.tweens.isTweening(t.sprite)))}}"
JS_DERINLIK = f"()=>{B}.towers.map(t=>t&&t.sprite?[t.sprite.depth,t.sprite.y]:null)"

def boz_uygula(pg, k, tur):
    """bilerek bozulmus harita (kapi kanit testi). TABLO bellekte degistirilir; dosyaya dokunulmaz."""
    js = {
        'kule_yolda': "(t)=>{const p=t.paths[0]; t.spots[0]={x:p[Math.floor(p.length*0.55)].x,y:p[Math.floor(p.length*0.55)].y}}",
        'kule_ortme': "(t)=>{t.spots[1]={x:t.spots[0].x+20,y:t.spots[0].y+110}}",
        'kahraman_yuva': "(t)=>{const q=t.spots[0]; t.takim.kahraman={x:q.x,y:q.y}}",
        'kale_kaydir': "(t)=>{if(t.takim.x==null){const p=t.paths[0].at(-1); t.takim.x=p.x; t.takim.y=p.y} t.takim.x-=50; t.takim.y-=80}",
        'yol_kaydir': "(t)=>{t.paths=t.paths.map(p=>p.map((q,i)=>{const f=i/(p.length-1), a=Math.max(0,Math.min(1,(f-0.3)/0.08,(0.62-f)/0.08)); return {x:q.x,y:q.y-170*a}}))}",
        'kahraman_dugme': None,
        'kahraman_kale': "(t)=>{const p=t.paths[0].at(-1); const q=t.takim.x==null?p:t.takim; t.takim.kahraman={x:q.x+90,y:q.y-90}}",
        'kale_yukari': "(t)=>{if(t.takim.x==null){const p=t.paths[0].at(-1); t.takim.x=p.x; t.takim.y=p.y} t.takim.y-=420}",
        'altin': "(t)=>{t.altin=360}",
    }[tur]
    if js: pg.evaluate(f"(k)=>{{({js})(TABLO[k])}}", k)

# ---------------------------------------------------------------- goruntu
def kare(pg):
    import numpy as np
    from PIL import Image
    pg.evaluate(JS_KARE)
    return np.asarray(Image.open(io.BytesIO(pg.screenshot(type='png', timeout=120000))).convert('RGB'))

def goster(pg, hud=False, kahraman=False, kuleler=(), kale=True):
    pg.evaluate(JS_GOSTER, dict(hud=hud, kahraman=kahraman, kuleler=list(kuleler), kale=kale))
    return kare(pg)

def fark(a, b, esik=18, ac=3):
    import numpy as np, cv2
    m = (np.abs(a.astype(np.int16) - b.astype(np.int16)).max(axis=2) > esik).astype(np.uint8)
    if ac: m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((ac, ac), np.uint8))
    return m.astype(bool)

def buyuk_parcalar(m, oran=0.04):
    import numpy as np, cv2
    n, lb, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    if n <= 1: return m
    en = st[1:, cv2.CC_STAT_AREA].max()
    return np.isin(lb, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] >= oran * en])

def yol_maskesi(zemin, yol_px, z, haric):
    """zemin karesinde boyali yol. yol_px: yurunen yol noktalari (ekran px). haric: ornek alinmayacak pikseller.
    Donus: (maske, yola uzaklik, tpr, tnr, gen) ; gen = maskenin yol dikine genisliginin %75'lik degeri (dunya birimi)"""
    import numpy as np, cv2
    H, W = zemin.shape[:2]
    lab = cv2.cvtColor(zemin, cv2.COLOR_RGB2LAB).astype(np.float32)
    L = lab[:, :, 0]; s = max(1.0, 7 * z)
    mu = cv2.GaussianBlur(L, (0, 0), s); tex = np.sqrt(np.maximum(cv2.GaussianBlur(L * L, (0, 0), s) - mu * mu, 0))
    yumus = cv2.GaussianBlur(lab, (0, 0), max(0.7, 3 * z))
    F = np.dstack([yumus[:, :, 0] * 0.6, yumus[:, :, 1] * 2.0, yumus[:, :, 2] * 2.0, tex * 1.2]).astype(np.float32)
    cizgi = np.ones((H, W), np.uint8)
    for P in yol_px:
        for a, b in zip(P[:-1], P[1:]): cv2.line(cizgi, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), 0, 1)
    d = cv2.distanceTransform(cizgi, cv2.DIST_L2, 5) / z     # dunya birimi
    poz = (d <= 14) & ~haric; neg = (d >= 90) & (d <= 260) & ~haric
    if poz.sum() < 80 or neg.sum() < 200: return None, d, 0.0, 0.0, 0.0
    rng = np.random.default_rng(376)
    def sec(m, n=6000):
        i = np.flatnonzero(m.ravel()); return F.reshape(-1, 4)[rng.choice(i, min(n, i.size), replace=False)]
    def model(x, K=5):
        # kosegen kovaryansli karisim modeli (EM, numpy; bu makinedeki cv2'de ml yok). Tohum sabit: ayni kare ayni sonuc.
        x = x.astype(np.float64); r_ = np.random.default_rng(376)
        means = x[[r_.integers(len(x))]]
        for _ in range(K - 1):
            d2 = ((x[:, None] - means[None]) ** 2).sum(2).min(1); means = np.vstack([means, x[r_.choice(len(x), p=d2 / d2.sum())]])
        cov = np.repeat(np.maximum(x.var(0), 6.0)[None], K, 0); wg = np.full(K, 1.0 / K)
        def bilesen(y):
            return -0.5 * (((y[:, None, :] - means[None]) ** 2 / cov[None]).sum(2) + np.log(cov).sum(1)[None]) + np.log(wg + 1e-9)[None]
        for _ in range(30):
            q = bilesen(x); q = np.exp(q - q.max(1, keepdims=True)); q /= q.sum(1, keepdims=True); nk = q.sum(0) + 1e-9
            means = (q.T @ x) / nk[:, None]; cov = np.maximum((q.T @ (x * x)) / nk[:, None] - means ** 2, 6.0); wg = nk / len(x)
        def logp(y):
            q = bilesen(y); mx = q.max(1, keepdims=True); return (mx + np.log(np.exp(q - mx).sum(1, keepdims=True)))[:, 0]
        return logp
    lp, ln = model(sec(poz)), model(sec(neg))
    X = F.reshape(-1, 4).astype(np.float64); r = np.empty(X.shape[0])
    for i in range(0, X.shape[0], 100000): r[i:i + 100000] = lp(X[i:i + 100000]) - ln(X[i:i + 100000])
    post = 1 / (1 + np.exp(-np.clip(r.reshape(H, W), -30, 30)))
    post = cv2.GaussianBlur(post.astype(np.float32), (0, 0), max(0.8, 3 * z))
    # komsuluk tutarli ikinci gecis (GrabCut): renk olasiligi tohum, kesin zemin yoldan 90 birimden uzak
    gc = np.where(post > 0.5, cv2.GC_PR_FGD, cv2.GC_PR_BGD).astype(np.uint8); gc[d > 90] = cv2.GC_BGD; gc[(d <= 8) & (post > 0.8)] = cv2.GC_FGD
    cv2.setRNGSeed(376); bm, fm = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(cv2.cvtColor(zemin, cv2.COLOR_RGB2BGR), gc, None, bm, fm, 4, cv2.GC_INIT_WITH_MASK)
    m = ((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD)).astype(np.uint8)
    e = lambda u: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (max(3, int(u * z) | 1),) * 2)
    m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, e(14)), cv2.MORPH_CLOSE, e(30))
    n, lb, st, _ = cv2.connectedComponentsWithStats(m, 8)
    tut = [i for i in range(1, n) if ((lb == i) & (d <= 40)).sum() > (35 * z) ** 2]
    m = np.isin(lb, tut) & (d <= 200)
    tpr = float(m[(d <= 4) & ~haric].mean()) if ((d <= 4) & ~haric).any() else 0.0
    tnr = float(1 - (post[neg] > 0.5).mean())     # RENK ayrimi (GrabCut oncesi): maske uzakta zaten zorla zemin, oradan olculmez
    # genislik: boyali yol bir SERIT olmali; maske cayira tasmissa serit genisler -> yol olculeri guvenilmez
    gen = []; adim = np.arange(1, int(260 * z) + 1)
    for P in yol_px:
        for i in range(2, len(P) - 2, 3):
            q = P[i]; t = P[i + 2] - P[i - 2]; t = t / (np.linalg.norm(t) + 1e-9); nr = np.array([-t[1], t[0]])
            x0, y0 = int(q[0]), int(q[1])
            if not (0 <= x0 < W and 0 <= y0 < H) or haric[y0, x0] or not m[y0, x0]: continue
            top = 1
            for yon in (1, -1):
                r = q[None] + yon * nr[None] * adim[:, None]; ic = (r[:, 0] >= 0) & (r[:, 0] < W) & (r[:, 1] >= 0) & (r[:, 1] < H)
                v = np.zeros(len(adim), bool); v[ic] = m[r[ic, 1].astype(int), r[ic, 0].astype(int)]
                top += int(np.argmin(v)) if not v.all() else len(v)
            gen.append(top / z)
    return m, d, tpr, tnr, float(np.percentile(gen, 75)) if gen else 0.0

def _kahraman_yeri():
    sys.path.insert(0, os.path.join(KOK, 'araclar')); import kahraman_yeri
    return kahraman_yeri

def simge_ekle(hud, I):
    # dusman onizleme simgeleri koyu: fark maskesine girmiyordu (N384 21/30 'simge sura biniyor' bu yuzden kacti)
    import numpy as np, cv2
    m = hud.astype(np.uint8)
    for x, y, w, h in I.get('simge', []): cv2.ellipse(m, (int(x + w / 2), int(y + h / 2)), (max(1, int(w / 2)), max(1, int(h / 2))), 0, 0, 360, 1, -1)
    return m.astype(bool)

def sonuc(durum, deger, not_=''):
    return dict(d=durum, v=deger, n=not_)

def savas_ac(pg, sid):
    """savasi ac, acilis kamerasi ve kale boyu oturana kadar bekle"""
    pg.evaluate(JS_BASLA, sid)
    pg.wait_for_function(JS_HAZIR, timeout=150000)
    onceki, ayni = None, 0
    for _ in range(40):
        pg.wait_for_timeout(500); c = pg.evaluate(JS_KAM)
        ayni = ayni + 1 if c == onceki else 0; onceki = c
        if ayni >= 4: break

def olc_ekran(pg, k, sid, w, h, tipler, boz, kare_dizin):
    import numpy as np, cv2
    savas_ac(pg, sid)
    if boz == 'kahraman_dugme':   # sol alttaki portre dugmesinin altina
        pg.evaluate(f"([x,y])=>{{const b={B},q=b.cameras.main.getWorldPoint(x*window.__game.scale.width/innerWidth,y*window.__game.scale.height/innerHeight); b.hero.x=q.x; b.hero.y=q.y; b.hero.guardX=q.x; b.hero.guardY=q.y; b.hero.view.setPosition(q.x,q.y)}}", [55, h - 25])
        pg.wait_for_timeout(100)
    # baslangic altini: oyunun savasi actigi andaki kasa (kule kurmadan once)
    al = pg.evaluate(f"()=>{{const b={B}; return {{kasa:b.gold, taban:b.stage.startGold, carpan:b.stage.tablo?.altin??1}}}}")
    kurulan = pg.evaluate(JS_KUR, tipler[0])
    pg.wait_for_function(JS_KURULDU, timeout=170000); pg.wait_for_timeout(600)
    pg.evaluate(JS_DUR)
    I = pg.evaluate(JS_BILGI)
    z, vx, vy, ox, oy = I['z'], I['vx'], I['vy'], I['ox'], I['oy']
    px = lambda q: np.array([(q[0] - vx) * z + ox, (q[1] - vy) * z + oy])
    n = len(I['yuva'])
    T = goster(pg)                                             # zemin: kale var, kahraman/kule/HUD yok
    H, W = T.shape[:2]
    HUD = simge_ekle(fark(goster(pg, hud=True), T, 40), I)
    KH = buyuk_parcalar(fark(goster(pg, kahraman=True), T), 0.15)
    KALE = buyuk_parcalar(fark(T, goster(pg, kale=False)))
    kuleler = [fark(goster(pg, kuleler=[i]), T) for i in range(n)]
    kuleler = [buyuk_parcalar(m) for m in kuleler]
    der = pg.evaluate(JS_DERINLIK)
    uzun = None
    if tipler[1] != tipler[0]:                                  # en yuksek tip: tepe ve ortme icin ayrica
        savas_ac(pg, sid)     # sayfa ayni, savas bastan: cizilen kuleyi yok etmek cizimi cokertiyordu
        pg.evaluate(JS_KUR, tipler[1]); pg.wait_for_function(JS_KURULDU, timeout=170000); pg.wait_for_timeout(600); pg.evaluate(JS_DUR)
        T2 = goster(pg); uzun = [buyuk_parcalar(fark(goster(pg, kuleler=[i]), T2)) for i in range(n)]
    # kasa = startGold x carpan + kayittaki bonuslar (yer bonusu); bonus payi 250
    bek = (al['taban'] * ALTIN_CARPAN[0], al['taban'] * ALTIN_CARPAN[1] + 250)
    R = {'altin': sonuc('gecti' if ALTIN_CARPAN[0] <= al['carpan'] <= ALTIN_CARPAN[1] and bek[0] <= al['kasa'] <= bek[1] else 'ihlal', al, '' if al['carpan'] == 1 else f"carpan {al['carpan']:g}")}
    # ---- kale geometrisi ve kopru agzi (KOPRU_AGZI: kale gorseli kesirleri, CIZILEN sprite donusumuyle)
    y = json.loads(oku('araclar/yuvalar.json')); ka = I['kale']; yan = ka.get('yan'); kp = KOPRU_AGZI_YAN if yan else KOPRU_AGZI; kb = KAPI_YAN if yan else y['kale_buyuk'][0]
    def kale_nokta(fx, fy):
        fx_ = (1 - fx) if ka['flip'] else fx
        return px((ka['x'] - ka['ox'] * ka['w'] + fx_ * ka['w'], ka['y'] - ka['oy'] * ka['h'] + fy * ka['h']))
    P1, P2 = kale_nokta(kp[0], kp[1]), kale_nokta(kp[2], kp[3]); kapi, ayak = kale_nokta(kb[0], kb[1]), kale_nokta(kb[2], kb[3])
    Gpx = ka['w'] * z
    # ---- yol
    yol_px = [np.array([px(q) for q in p]) for p in I['yollar']]
    kalın = cv2.dilate(KALE.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    haric = kalın | HUD
    for q in I['yuva']:
        c = px((q[0], q[1] + 22)); e = np.zeros((H, W), np.uint8); cv2.ellipse(e, (int(c[0]), int(c[1])), (int(110 * z), int(62 * z)), 0, 0, 360, 1, -1); haric |= e.astype(bool)
    yol, mesafe, tpr, tnr, gen = yol_maskesi(T, yol_px, z, haric)
    guven = yol is not None and tnr >= TNR_TABAN and tpr >= TPR_TABAN and gen <= GEN_TAVAN
    gv = f'yol ayirt: tpr {tpr:.2f} tnr {tnr:.2f} genislik {gen:.0f}'
    if yol is None: yol = np.zeros((H, W), bool)
    # yuva altlari siniflandirmaya girmez (plaka boyasi karisir); orada yol = dusman yolunun olculen genislikteki koridoru.
    # Yoksa yuvasi yolun ortasinda olan kule 'uzak' olculur (kanit kosusu --boz kule_yolda bunu yakaladi)
    kor = np.zeros((H, W), np.uint8)
    for p_ in yol_px: cv2.polylines(kor, [p_.astype(np.int32)], False, 1, max(3, int(min(gen or 80, 100) * z * 0.8)))
    yol_taban = yol | (kor.astype(bool) & haric & ~kalın & ~HUD)
    icinde = lambda q: 0 <= q[0] < W and 0 <= q[1] < H
    # agiz
    agiz_cizgi = None
    wpx = float(np.linalg.norm(P2 - P1)); m_ = (P2 - P1) / wpx; u = (ayak - kapi) / np.linalg.norm(ayak - kapi); orta = (P1 + P2) / 2
    ts = np.arange(-1.5 * wpx, 1.5 * wpx + 0.5, 1.0); prof = []; gor = True
    icinde = lambda q: 0 <= q[0] < W and 0 <= q[1] < H
    # kale gorselinin BITTIGI yerden olc: her t icin agiz dogrusundan disari ilk kale-disi piksel (en cok 0,08 G), oradan 1..5 px
    bas = np.zeros(len(ts))
    for i_, t_ in enumerate(ts):
        for dlt in np.arange(0.0, 0.08 * Gpx, 1.0):
            q = orta + u * dlt + m_ * t_
            if not icinde(q) or not KALE[int(q[1]), int(q[0])]: break
        bas[i_] = dlt
    for ek_ in (1.0, 2.0, 3.0, 4.0, 5.0):
        q = orta[None] + u[None] * (bas + ek_)[:, None] + m_[None] * ts[:, None]
        ic = (q[:, 0] >= 0) & (q[:, 0] < W - 0.5) & (q[:, 1] >= 0) & (q[:, 1] < H - 0.5)
        if not ic[np.abs(ts) <= wpx / 2].all(): gor = False
        v = np.zeros(len(ts)); v[ic] = yol[q[ic, 1].astype(int), q[ic, 0].astype(int)]; prof.append(v)
        if ek_ == 3.0: agiz_cizgi = q[np.abs(ts) <= wpx / 2]
    r = np.median(np.array(prof), axis=0) > 0.5
    ic = np.abs(ts) <= wpx / 2; dolu = float(r[ic].mean())
    # agizla ortusen yol parcalarinin agirlik merkezi
    lbl = np.cumsum(np.r_[r[0], r[1:] & ~r[:-1]]) * r
    sec = np.isin(lbl, [i for i in np.unique(lbl[ic]) if i])
    kay = abs(float(ts[sec].mean())) / wpx if sec.any() else None
    if not guven: R['agiz'] = sonuc('olculemez', None, gv)
    elif not gor: R['agiz'] = sonuc('olculemez', None, 'kopru agzi ekran disinda')
    elif r.mean() > 0.92: R['agiz'] = sonuc('olculemez', dict(dolu=round(dolu, 2)), 'yol kenari ayirt edilemiyor (agzin 3 kati boyunca kesintisiz)')
    else:
        # olcum belirsizligi: yol maskesi kenari +-AGIZ_PX piksel. Deger esigin bu bandinda ise ne yesil ne kirmizi: olculemiyor
        err = AGIZ_PX / wpx; val = dict(kayma=None if kay is None else round(kay, 2), dolu=round(dolu, 2))
        # bilgi (hukme girmez): kaleyi yola ortalayan dunya kaymasi + yol/agiz genisligi (dunya)
        if sec.any(): i_ = m_ * float(ts[sec].mean()) / z; val['kale_kay'] = [round(float(i_[0]), 1), round(float(i_[1]), 1)]; val['yol_en'] = round(float(sec.sum()) / z); val['agiz_en'] = round(wpx / z)
        if kay is None or kay > AGIZ_KAYMA + err or dolu < AGIZ_DOLU - 2 * err: R['agiz'] = sonuc('ihlal', val)
        elif kay > AGIZ_KAYMA or dolu < AGIZ_DOLU: R['agiz'] = sonuc('olculemez', val, f'sinirda (olcum belirsizligi +-{err:.2f})')
        else: R['agiz'] = sonuc('gecti', val)
    # kule tabani - yol
    mes_px = cv2.distanceTransform((~yol_taban).astype(np.uint8), cv2.DIST_L2, 5)
    taban, elips, yok_, kac = [], [], [], []
    for i, m in enumerate(kuleler):
        ys, xs = np.nonzero(m)
        if len(ys) < 30: q_ = px((I['yuva'][i][0], I['yuva'][i][1])); yok_.append(f'G{i + 1} ekran({q_[0]:.0f},{q_[1]:.0f})'); continue
        alt = np.percentile(ys, 99.5); yuk = alt - ys.min(); b_ = ys >= alt - 0.2 * yuk
        x0, x1 = np.percentile(xs[b_], 2), np.percentile(xs[b_], 98); cx, rx = (x0 + x1) / 2, (x1 - x0) / 2; ry = rx * 0.44
        e = np.zeros((H, W), np.uint8); cv2.ellipse(e, (int(round(cx)), int(round(alt - ry))), (max(2, int(round(rx))), max(2, int(round(ry)))), 0, 0, 360, 1, -1)
        elips.append((int(round(cx)), int(round(alt - ry)), int(round(rx)), int(round(ry))))
        if e.any():
            d_ = float(mes_px[e.astype(bool)].min()) / z; taban.append((d_, i + 1))
            if d_ < TABAN_PAY:      # bilgi (hukme girmez): yoldan uzaga dogru birim yon
                gy_, gx_ = np.gradient(cv2.GaussianBlur(mes_px, (0, 0), 6)); k_ = e.astype(bool) & (mes_px < 14 * z); v_ = np.array([gx_[k_].sum(), gy_[k_].sum()]); v_ = v_ / (np.linalg.norm(v_) + 1e-6)
                kac.append(f'G{i + 1}>{v_[0] * (TABAN_PAY + 3 - d_):.0f},{v_[1] * (TABAN_PAY + 3 - d_):.0f}')
    if not guven: R['taban_yol'] = sonuc('olculemez', None, gv)
    elif len(taban) < n: R['taban_yol'] = sonuc('olculemez', None, f'{n - len(taban)}/{n} kule ekran disinda/cizilmedi: ' + ' '.join(yok_))
    else:
        ihl = [f'G{i} {d:.0f}' for d, i in taban if d < TABAN_PAY]
        R['taban_yol'] = sonuc('ihlal' if ihl else 'gecti', round(min(taban)[0], 1), ' '.join(ihl + kac))
    # kule ortmesi: her kulenin piksellerinden onundekilerin (daha derin) ve onundeki kalenin kapattigi oran
    def ortme(masks, dr):
        o = []
        for i, m in enumerate(masks):
            if m.sum() < 30 or not dr[i]: continue
            on = np.zeros((H, W), bool)
            for j, mj in enumerate(masks):
                if j != i and dr[j] and (dr[j][0], dr[j][1], j) > (dr[i][0], dr[i][1], i): on |= mj
            if ka['d'] > dr[i][0]: on |= KALE
            o.append((float((m & on).sum()) / float(m.sum()), i + 1))
        return o
    ot = ortme(kuleler, der) + (ortme(uzun, der) if uzun else [])
    ihl = sorted({f'G{i} %{v * 100:.0f}' for v, i in ot if v > ORTME})
    R['ortme'] = sonuc('ihlal' if ihl else 'gecti' if ot else 'olculemez', round(max(ot)[0], 3) if ot else None, ' '.join(ihl[:6]))
    # kale tepesi / kule tepeleri HUD disinda
    def tepe(m):
        ys = np.nonzero(m)[0]
        if len(ys) < 30: return None
        ust = ys.min(); t = m & (np.arange(H)[:, None] <= ust + 0.15 * (ys.max() - ust))
        return float((t & HUD).sum()) / float(t.sum()), int(ust)
    kt = tepe(KALE)
    if kt is None: R['kale_hud'] = sonuc('ihlal', None, 'kale ekranda cizilmedi')
    else: R['kale_hud'] = sonuc('ihlal' if kt[0] > TEPE_HUD or kt[1] <= 0 else 'gecti', dict(hud=round(kt[0], 3), ust_px=kt[1]), 'ekran ustunde kesik' if kt[1] <= 0 else '')
    tp = [(tepe(m), i + 1) for i, m in enumerate(uzun or kuleler)]
    ihl = [f'G{i} ekranda yok' if t is None else f'G{i} ' + ('kesik' if t[1] <= 0 else f'HUD %{t[0] * 100:.0f}') for t, i in tp if t is None or t[0] > TEPE_HUD or t[1] <= 0]
    for t, i in tp:
        if t is None: q_ = px(I['yuva'][i - 1]); ihl = [x + f' (yuva ekran {q_[0]:.0f},{q_[1]:.0f})' if x == f'G{i} ekranda yok' else x for x in ihl]
    R['kule_hud'] = sonuc('ihlal' if ihl else 'gecti', round(max([t[0] for t, _ in tp if t] or [0]), 3), ' '.join(ihl[:6]))
    # N380: ayak halkasi yuvadan uzak; tac + can cubugu kale gorseline (kopru ayagi, flama) binmez
    hx, hy = I['halka']
    uz = [(math.hypot((hx - q[0]) / (PLAKA_A * q[2]), (hy - q[1]) / (PLAKA_B * q[2])), i + 1) for i, q in enumerate(I['plaka'])]
    en = min(uz)
    R['halka'] = sonuc('gecti' if en[0] >= HALKA_UZ else 'ihlal', round(en[0], 2), ' '.join(f'G{i} {d:.2f}' for d, i in sorted(uz) if d < HALKA_UZ))
    if I['cubuk'] is None: R['cubuk'] = sonuc('olculemez', None, 'kahraman gorseli yok')
    else:
        c0, c1, c2, c3 = I['cubuk']; ox_ = (c0 + c2) / 2
        M_ = np.zeros((H, W), np.uint8)
        for d0, d1 in (((c0, c1), (c2, c3)), ((ox_ - 26, c1 - 50), (ox_ + 26, c1))):    # cubuk, ustunde tac (oyunun cubukAyir olcusu)
            a_, b_ = px(d0), px(d1); cv2.rectangle(M_, (int(a_[0]), int(a_[1])), (int(b_[0]), int(b_[1])), 1, -1)
        kb_ = float((M_.astype(bool) & KALE).sum()) / max(1.0, float(M_.sum()))
        R['cubuk'] = sonuc('gecti' if kb_ <= CUBUK_KALE else 'ihlal', round(kb_, 3))
    # N384: kale boyu, yuva kadraji, kahraman cizimi, simge-sur
    if I['gtak']:
        or_ = I['kale']['w'] / I['gtak']
        R['kale_boy'] = sonuc('gecti' if or_ >= KALE_BOY else 'ihlal', round(float(or_), 2), '' if or_ >= KALE_BOY else f"cizilen {I['kale']['w']:.0f} / takim {I['gtak']:.0f}")
    else: R['kale_boy'] = sonuc('gecti', 1)
    kotu_, figur_ = [], []
    ysK, xsK = np.nonzero(KH)
    for i, q in enumerate(I['plaka']):
        c_ = px((q[0], q[1])); a_, b_ = PLAKA_A * q[2] * z, PLAKA_B * q[2] * z
        e_ = np.zeros((H, W), np.uint8); cv2.ellipse(e_, (int(c_[0]), int(c_[1])), (max(2, int(a_ * .9)), max(2, int(b_ * .9))), 0, 0, 360, 1, -1); e_ = e_.astype(bool)
        if c_[1] + b_ * (1 + YUVA_PAY) > H or c_[0] - a_ < 0 or c_[0] + a_ > W: kotu_.append(f'G{i + 1} ekran kenarinda')
        elif (e_ & HUD).sum() > YUVA_HUD * max(1, e_.sum()): kotu_.append(f'G{i + 1} dugme/HUD altinda')
        if len(ysK) and (KH & e_).sum() > FIGUR_YUVA * len(ysK): figur_.append(f'G{i + 1} uzerinde')
    R['yuva_kadraj'] = sonuc('ihlal' if kotu_ else 'gecti', len(kotu_), ' '.join(kotu_[:6]))
    if len(ysK) >= 30:
        ser = np.zeros((H, W), np.uint8)
        for p_ in yol_px: cv2.polylines(ser, [p_.astype(np.int32)], False, 1, max(3, int(YOL_EN * z)))
        oy_ = float((KH & ser.astype(bool)).sum()) / max(1, KH.sum())    # butun cizim: yol govdenin arkasindan gecse de 'yolun ustunde'
        if oy_ < FIGUR_YOL: figur_.append(f'yolun disinda %{oy_ * 100:.0f}')   # 2 Oca (kullanici): kahraman yolun ustunde nobet tutar
        R['figur'] = sonuc('ihlal' if figur_ else 'gecti', len(figur_), ' '.join(figur_[:6]))
    else: R['figur'] = sonuc('olculemez', None, 'kahraman cizimi bulunamadi')
    r_ = max(1, int(round(SIMGE_PAY * H / 390)))
    sk_ = int((cv2.dilate(HUD.astype(np.uint8), np.ones((2 * r_ + 1,) * 2, np.uint8)).astype(bool) & KALE).sum())
    R['simge_kale'] = sonuc('ihlal' if sk_ > SIMGE_KALE else 'gecti', sk_)
    # N386: kahraman yeri, yer secen aracla (kahraman_yeri.py) AYNI olcu
    ysB, xsB = np.nonzero(KH)
    if len(ysB) < 30 or I['cubuk'] is None: R['kahraman_yeri'] = sonuc('olculemez', None, 'kahraman cizimi yok')
    else:
        KY = _kahraman_yeri(); hx_, hy_ = I['kahraman']; hk = I['halka'][1] - hy_
        dun = lambda qx, qy: ((qx - ox) / z + vx - hx_, (qy - oy) / z + vy - hy_)
        g0, g1 = dun(xsB.min(), ysB.min()), dun(xsB.max(), ysB.max()); c0, c1, c2, c3 = I['cubuk']
        birlik = np.zeros((H, W), bool); kutu_ = []
        for i, m in enumerate(uzun or kuleler):
            ys_, xs_ = np.nonzero(m); birlik |= m
            kutu_.append((xs_.min(), ys_.min(), xs_.max() + 1, ys_.max() + 1, I['yuva'][i][1]) if len(ys_) >= 30 else None)
        E_ = KY.Ekran(dict(z=z, vx=vx, vy=vy, ox=ox, oy=oy, hud=HUD, kale=KALE, kule=birlik, kuleler=kutu_, plaka=I['plaka'], yollar=I['yollar'],
                           govde=(g0[0], g0[1], g1[0], min(g1[1], hk + 5)), cubuk=(min(c0 - hx_, -26), c1 - 50 - hy_, max(c2 - hx_, 26), c3 - hy_), halka=(0, hk)))
        ku_ = E_.kusurlar(np.array((hx_, hy_)))
        R['kahraman_yeri'] = sonuc('ihlal' if ku_ else 'gecti', len(ku_), '; '.join(ku_[:5]))
    # kahraman: yol / plaka / kule / dugme altinda degil
    neden, ayak_px = [], None
    ys, xs = np.nonzero(KH)
    if len(ys) < 30: neden.append('ekranda gorunmuyor')
    else:
        hud = float((KH & HUD).sum()) / float(KH.sum())
        if hud > KH_HUD: neden.append(f'dugme/HUD altinda %{hud * 100:.0f}')
        ky = px(I['kahraman'])[1]
        on = np.zeros((H, W), bool)
        for masks in (kuleler, uzun or []):
            for j, mj in enumerate(masks):
                if der[j] and der[j][1] > I['kahraman'][1]: on |= mj
        kk = float((KH & on).sum()) / float(KH.sum())
        if kk > KH_KULE: neden.append(f'kule altinda %{kk * 100:.0f}')
        ayak_px = px(I['kahraman'])
        for i, q in enumerate(I['yuva']):
            if ((I['kahraman'][0] - q[0]) / 100) ** 2 + ((I['kahraman'][1] - q[1] - 22) / 55) ** 2 <= 1: neden.append(f'plaka G{i + 1} ustunde')
        e = np.zeros((H, W), np.uint8); cv2.ellipse(e, (int(ayak_px[0]), int(ayak_px[1])), (max(3, int(32 * z)), max(2, int(14 * z))), 0, 0, 360, 1, -1)
        e = e.astype(bool) & ~kalın
        yo = float(yol[e].mean()) if e.any() else 0.0
        if guven and yo < 0.3: neden.append(f'yolun disinda, boya %{yo * 100:.0f}')
    if neden: R['kahraman'] = sonuc('ihlal', len(neden), '; '.join(neden))
    elif not guven: R['kahraman'] = sonuc('olculemez', None, 'yol ustunde mi olculemiyor (' + gv + '); HUD/kule/plaka temiz')
    else: R['kahraman'] = sonuc('gecti', 0)
    # dusman yolun boyasinda
    top, dis, seri, en = 0, 0, 0.0, 0.0; disarida = []
    ky_ = cv2.dilate(KALE.astype(np.uint8), np.ones((int(30 * z) | 1,) * 2, np.uint8)).astype(bool)
    yakin = cv2.dilate(yol.astype(np.uint8), np.ones((max(3, int(10 * z) | 1),) * 2, np.uint8)).astype(bool)
    for p in yol_px:
        seri = 0.0
        for q in p:
            if not icinde(q) or ky_[int(q[1]), int(q[0])]: seri = 0.0; continue
            top += 1
            if yakin[int(q[1]), int(q[0])]: seri = 0.0
            else: dis += 1; seri += 8; en = max(en, seri); disarida.append(q)
    oran = dis / top if top else 1.0
    if tnr < TNR_TABAN or gen > GEN_TAVAN: R['dusman_boyada'] = sonuc('olculemez', None, gv)
    elif not top: R['dusman_boyada'] = sonuc('olculemez', None, 'yol ekranda yok')
    elif tpr < TPR_TABAN: R['dusman_boyada'] = sonuc('olculemez', round(oran, 3), gv + f'; disarida oran {oran:.2f} (boya mi siniflandirici mi ayrilamadi)')
    else: R['dusman_boyada'] = sonuc('ihlal' if oran > DUSMAN_ORAN or en > DUSMAN_SERI else 'gecti', round(oran, 3), f'en uzun {en:.0f}' if en else '')
    # ---- bindirmeli kare
    if kare_dizin:
        goster(pg, hud=True, kahraman=True, kuleler=range(n))
        O = cv2.cvtColor(kare(pg), cv2.COLOR_RGB2BGR).copy()
        cv2.drawContours(O, cv2.findContours(yol.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)[0], -1, (255, 255, 0), 1)
        for p in yol_px:
            for a, b in zip(p[:-1], p[1:]): cv2.line(O, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), (255, 0, 255), 1)
        for cx, cy, rx, ry in elips: cv2.ellipse(O, (cx, cy), (rx, ry), 0, 0, 360, (255, 255, 255), 1)
        cv2.line(O, tuple(int(v) for v in P1), tuple(int(v) for v in P2), (0, 0, 255), 2)
        if agiz_cizgi is not None: cv2.polylines(O, [agiz_cizgi.astype(np.int32)], False, (0, 165, 255), 1)
        for q in disarida: cv2.circle(O, (int(q[0]), int(q[1])), 2, (0, 0, 255), -1)
        for y_, (o, v) in enumerate((o, R[o]) for o in OLCULER):
            if v['d'] != 'gecti': cv2.putText(O, f"{o}: {v['d']} {v['n']}"[:90], (6, 66 + 13 * y_), 0, 0.36, (0, 0, 255) if v['d'] == 'ihlal' else (0, 220, 255), 1)
        cv2.imwrite(os.path.join(kare_dizin, f'{kisa(k)}_{w}x{h}{"_" + boz if boz else ""}.jpg'), O, [cv2.IMWRITE_JPEG_QUALITY, 82])
        # yuva cozucunun (n382/yuva_coz.py) girdisi: kapinin gordugu maskeler
        np.savez_compressed(os.path.join(kare_dizin, f'{kisa(k)}_{w}x{h}.npz'), yol=yol_taban, hud=HUD, kale=KALE, kah=KH, kule=np.stack(kuleler), uzun=np.stack(uzun or kuleler), bilgi=json.dumps(dict(I=I, der=der, kd=I['kale']['d'])))
    return R

def sunucu():
    class Sessiz(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
        def handle(self):
            try: super().handle()
            except (ConnectionError, OSError): pass
    class S(socketserver.ThreadingMixIn, socketserver.TCPServer):
        daemon_threads = True
        def handle_error(self, *a): pass
    srv = S(('127.0.0.1', 0), functools.partial(Sessiz, directory=KOK))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv

def ac(br, w, h, url):
    ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1, service_workers='block')
    pg = ctx.new_page(); hata = []
    pg.on('pageerror', lambda e: hata.append(str(e.stack or e)[:900]))
    pg.add_init_script("localStorage.setItem('hanedan-kusatmasi-save-v1',%s)" % json.dumps(json.dumps(SAVE)))
    pg.goto(url)
    pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=150000)
    pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=200000)
    return ctx, pg, hata

def kule_sec(br, url, k):
    """oyunun cizdigi kulelerden en genis tabanli ve en yuksek tip (her tip bir yuvaya kurulup maskesi olculur)"""
    import numpy as np
    ctx, pg, _ = ac(br, 1194, 834, url)
    try:
        sid = pg.evaluate(JS_SID, k); pg.evaluate(JS_BASLA, sid); pg.wait_for_function(JS_HAZIR, timeout=150000); pg.wait_for_timeout(2500)
        tipler = pg.evaluate(JS_BILGI)['tipler']; olcu = {}
        for bas in range(0, len(tipler), 6):
            gr = tipler[bas:bas + 6]
            pg.evaluate(JS_BASLA, sid); pg.wait_for_function(JS_HAZIR, timeout=150000); pg.wait_for_timeout(2000)
            pg.evaluate(f"(g)=>{{const b={B}; b.gold=999999; b.basarimSay=()=>{{}}; b.mey=null; b.__once=new Set(b.children.list); g.forEach((t,i)=>{{try{{b.build(i,t); const q=b.towers[i]; q.insaBitir?.(); q.level=3; q.applyArt()}}catch(e){{}}}}); b.tweens.timeScale=30; b.time.timeScale=30}}", gr)
            pg.wait_for_function(JS_KURULDU, timeout=170000); pg.wait_for_timeout(600); pg.evaluate(JS_DUR)
            T = goster(pg); z = pg.evaluate(JS_BILGI)['z']
            for i, t in enumerate(gr):
                m = buyuk_parcalar(fark(goster(pg, kuleler=[i]), T)); ys, xs = np.nonzero(m)
                if len(ys) < 100: continue
                alt = np.percentile(ys, 99.5); b_ = ys >= alt - 0.2 * (alt - ys.min())
                olcu[t] = ((np.percentile(xs[b_], 98) - np.percentile(xs[b_], 2)) / z, (alt - ys.min()) / z)
        genis = max(olcu, key=lambda t: olcu[t][0]); uzun = max(olcu, key=lambda t: olcu[t][1])
        print('kule tipleri (taban, yukseklik; dunya):', {t: (round(float(a)), round(float(b))) for t, (a, b) in olcu.items()}, '-> en genis', genis, 'en yuksek', uzun, flush=True)
        return genis, uzun
    finally: ctx.close()

def ozet(olcum):
    ihl = sorted({o for R in olcum.values() for o, v in R.items() if o != 'hata' and v['d'] == 'ihlal'})
    olz = sorted({o for R in olcum.values() for o, v in R.items() if o != 'hata' and v['d'] == 'olculemez'} - set(ihl))
    hata = sorted({R['hata'] for R in olcum.values() if 'hata' in R})
    if hata: olz.append('kosu: ' + hata[0])
    return dict(cikis=1 if ihl else 2 if olz else 0, ihlal=ihl, olculemez=olz)

def olc(haritalar, ekranlar=EKRANLAR, boz=None, kare_dizin=None, kaydet=True, ilerleme=None):
    from playwright.sync_api import sync_playwright
    if not os.path.exists(os.path.join(KOK, 'index.html')): raise SystemExit('index.html yok: once python kaynak/derle.py')
    if kare_dizin: os.makedirs(kare_dizin, exist_ok=True)
    srv = sunucu(); url = f'http://127.0.0.1:{srv.server_address[1]}/index.html'; S = {}
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        t_ = os.environ.get('KAPI_TIPLER')      # parcali kosu: tip secimi bir kez yapilir ('en_genis,en_yuksek')
        tipler = tuple(t_.split(',')) if t_ else kule_sec(br, url, haritalar[0])
        # sayfa boy basina bir kez acilir; haritalar 6'lik obekler halinde kosulur ki yarida kesilen kosuda biten kayitlar kalsin
        for bas in range(0, len(haritalar), OBEK):
            obek = haritalar[bas:bas + OBEK]; olcum = {k: {} for k in obek}
            for w, h in ekranlar:
                ac_ = None
                for k in obek:
                    if ilerleme: ilerleme()
                    for deneme in (1, 2):
                        try:
                            if boz and ac_: ac_[0].close(); ac_ = None
                            if not ac_: ac_ = ac(br, w, h, url)
                            ctx, pg, hata = ac_; hata.clear()
                            if boz: boz_uygula(pg, k, boz)
                            sid = pg.evaluate(JS_SID, k)
                            if sid is None: raise RuntimeError('harita hicbir bolumde yok')
                            R = olc_ekran(pg, k, sid, w, h, tipler, boz, kare_dizin)
                            panel = pg.evaluate("()=>(document.body.innerText.match(/HATA #\\d+[^\\n]*(\\n[^\\n]*){0,6}/g)||[]).slice(0,2)")
                            if hata or panel: R['hata'] = 'oyun hatasi: ' + (hata + panel)[0][:900]; ctx.close(); ac_ = None
                            olcum[k][f'{w}x{h}'] = R; break
                        except Exception as e:
                            olcum[k][f'{w}x{h}'] = {'hata': str(e).split('\n')[0][:160]}
                            if ac_:
                                try: ac_[0].close()
                                except Exception: pass
                                ac_ = None
                if ac_: ac_[0].close()
            for k in obek:
                S[k] = dict(iz=parmak_izi(k), olcum=olcum[k], **ozet(olcum[k]))
                print(f"{kisa(k)}: cikis {S[k]['cikis']} ihlal={S[k]['ihlal']} olculemez={S[k]['olculemez']}", flush=True)
                for e, R in olcum[k].items():
                    for o, v in R.items():
                        if o == 'hata': print(f'   {e} KOSU HATASI {v}')
                        elif v['d'] != 'gecti': print(f"   {e} {o}: {v['d']} {v['v']} {v['n']}", flush=True)
            if kaydet and not boz and len(ekranlar) == len(EKRANLAR):
                r = kayit_oku(); r.update({k: S[k] for k in obek})
                with open(KAYIT, 'w', encoding='utf-8', newline='\n') as f: json.dump(r, f, indent=0, ensure_ascii=False, sort_keys=True)
        br.close()
    srv.shutdown()
    return S

def rapor(dosya, haritalar):
    r = kayit_oku()
    kisalt = {'gecti': 'ok', 'ihlal': 'IHLAL', 'olculemez': 'olculemiyor'}
    def hucre(e, o):
        d = {}
        for ek, R in e['olcum'].items():
            v = R.get(o); d.setdefault(v['d'] if v else 'olculemez', []).append(ek.split('x')[0])
        if 'ihlal' in d: return 'IHLAL ' + '/'.join(d['ihlal'])
        if 'olculemez' in d: return 'olculemiyor ' + '/'.join(d['olculemez'])
        return 'ok'
    s = ['| harita | ' + ' | '.join(BASLIK[o] for o in OLCULER) + ' | cikis |', '|' + '---|' * (len(OLCULER) + 2)]
    for k in haritalar:
        e = r.get(k)
        s.append(f'| {kisa(k)} | ' + (' | '.join(hucre(e, o) for o in OLCULER) + f" | {e['cikis']} |" if e else 'olculmedi |' * len(OLCULER) + ' - |'))
    s += ['', '## Ayrintilar (gecmeyen her olcu)', '']
    for k in haritalar:
        e = r.get(k)
        if not e or e['cikis'] == 0: continue
        s.append(f'### {kisa(k)}')
        for o in OLCULER:
            sat = [f"{ek}: {kisalt[R[o]['d']]}{'' if R[o]['v'] is None else ' ' + json.dumps(R[o]['v'])} {R[o]['n']}".rstrip() for ek, R in e['olcum'].items() if o in R and R[o]['d'] != 'gecti']
            if sat: s.append(f'- {BASLIK[o]}: ' + '; '.join(sat))
        s += [f"- kosu hatasi {ek}: {R['hata']}" for ek, R in e['olcum'].items() if 'hata' in R]
    with open(dosya, 'w', encoding='utf-8', newline='\n') as f: f.write('\n'.join(s) + '\n')

def main():
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    a = sys.argv[1:]
    def al(ad):
        if ad in a:
            i = a.index(ad); v = a[i + 1]; del a[i:i + 2]; return v
    kare_dizin, rap, ek, boz = al('--kare'), al('--rapor'), al('--ekran'), al('--boz')
    if '--denetle' in a: return denetle()
    ekranlar = [tuple(map(int, e.split('x'))) for e in ek.split(',')] if ek else EKRANLAR
    hl = [anahtar(x) for x in a if not x.startswith('--')]
    if '--bagli' in a: hl = bagli_haritalar()
    if not hl: print(__doc__ or 'kullanim: harita_kapisi.py <harita ...> | --bagli | --denetle'); return 1
    olculecek = hl
    if '--yalniz-bayat' in a:
        r = kayit_oku(); olculecek = [k for k in hl if r.get(k, {}).get('iz') != parmak_izi(k)]
    S = olc(olculecek, ekranlar, boz, kare_dizin) if olculecek else {}
    if rap: rapor(rap, hl)
    r = kayit_oku(); c = [(S.get(k) or r.get(k) or {'cikis': 1})['cikis'] for k in hl]
    cik = 1 if 1 in c else 2 if 2 in c else 0
    print(f'harita kapisi: {len(hl)} harita, {c.count(1)} ihlalli, {c.count(2)} olculemeyen, {c.count(0)} gecti -> cikis {cik}')
    return cik

if __name__ == '__main__':
    sys.exit(main())
