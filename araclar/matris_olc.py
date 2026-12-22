"""N180: durum matrisinin (araclar/durum_matrisi.py) boş hücrelerini dolduran ÖLÇÜM aracı. Oyun kodunu DEĞİŞTİRMEZ.
Her mod kendi kanıtını notlar/inceleme/matris_olc.json'a yazar; durum_matrisi.py bir hücreyi YALNIZ bu dosyada kaydı varsa 'ölç' sayar.
Kullanım (depo kökünden, PYTHONUTF8=1, python -E):
  python araclar/matris_olc.py ses                       226 ses dosyası: LUFS, tepe, sessizlik (soundfile + pyloudnorm; tarayıcısız)
  python araclar/matris_olc.py video                     canli/ acilis/ mp4: ilk kare siyah mı, döngü dikişi (cv2; tarayıcısız)
  python araclar/matris_olc.py kamera [bolum,bolum] [oran,oran]   harita × yakınlaştırma ucu (en uzak/en yakın) × ekran oranı (headless Chrome)
  python araclar/matris_olc.py oran   [oran,oran]        sahne × ekran oranı: görüntü alanı dışına taşan dokunulabilir nesne, siyah şerit
  python araclar/matris_olc.py giris                     savaşta çift dokunma / uzun basma / çok hızlı art arda dokunma: hata, takılı durum
Sonuç deterministiktir (zaman damgası yok); bir mod yalnız kendi anahtarını günceller (başka modlar silinmez).
Sınır: masaüstü Chrome benzetimi; çentik/güvenli alan, gerçek parmak ve 120 Hz cihazda ölçülmez (matriste 'cihaz')."""
import functools, glob, http.server, json, os, socketserver, sys, threading

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CIKTI = os.path.join(KOK, 'notlar', 'inceleme', 'matris_olc.json')
# ANAYASA §2 ekran oranları (durum_matrisi bunu ANAYASA'dan okur; burada varsayılan ad -> boyut)
ORANLAR = {'932x430': (932, 430), '844x390': (844, 390), '667x375': (667, 375), '1024x768': (1024, 768)}

def yukle():
    try: return json.load(open(CIKTI, encoding='utf-8'))
    except Exception: return {}

def yaz(mod, veri):
    j = yukle(); j[mod] = veri
    os.makedirs(os.path.dirname(CIKTI), exist_ok=True)
    json.dump(j, open(CIKTI, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)

# ---------------------------------------------------------------- ses (tarayıcısız)
def ses():
    import numpy as np, soundfile as sf, pyloudnorm as pn
    sonuc = {}
    for f in sorted(glob.glob(os.path.join(KOK, 'ses', '*.mp3'))):
        ad = os.path.basename(f)
        try:
            d, sr = sf.read(f, always_2d=True)
            tepe = float(20 * np.log10(max(1e-9, np.abs(d).max())))
            sure = len(d) / sr
            try: lufs = float(pn.Meter(sr).integrated_loudness(d)) if sure >= 0.4 else None
            except Exception: lufs = None
            bas = int(np.argmax(np.abs(d).max(axis=1) > 0.003)) / sr  # baştaki sessizlik (sn)
            bulgu = []
            if tepe > -0.3: bulgu.append('tepe_kirpilma')
            if lufs is not None and (lufs > -9.5 or lufs < -34): bulgu.append('seviye_aralik_disi')
            if bas > 0.25: bulgu.append('bas_sessizlik')
            sonuc[ad] = {'lufs': None if lufs is None else round(lufs, 1), 'tepe_db': round(tepe, 1), 'sure': round(sure, 2), 'bulgu': bulgu}
        except Exception as e:
            sonuc[ad] = {'bulgu': ['okunamadi:' + type(e).__name__]}
    yaz('ses', sonuc)
    kotu = {k: v['bulgu'] for k, v in sonuc.items() if v['bulgu']}
    print(f'ses: {len(sonuc)} dosya, bulgulu {len(kotu)}'); [print(' ', k, v) for k, v in list(kotu.items())[:15]]

# ---------------------------------------------------------------- video (tarayıcısız)
def video():
    import cv2, numpy as np
    sonuc = {}
    dosyalar = sorted(set(glob.glob(os.path.join(KOK, 'canli', '*.mp4')) + glob.glob(os.path.join(KOK, 'acilis', '*.mp4')) + glob.glob(os.path.join(KOK, 'assets', '*.mp4'))))
    for f in dosyalar:
        ad = os.path.relpath(f, KOK).replace('\\', '/')
        c = cv2.VideoCapture(f)
        if not c.isOpened(): sonuc[ad] = {'bulgu': ['acilamadi']}; continue
        n = int(c.get(cv2.CAP_PROP_FRAME_COUNT)); fps = c.get(cv2.CAP_PROP_FPS)
        ok, ilk = c.read(); farklar = []; onceki = ilk
        for _ in range(12):
            ok2, k = c.read()
            if not ok2: break
            farklar.append(float(np.abs(k.astype('f4') - onceki.astype('f4')).mean())); onceki = k
        c.set(cv2.CAP_PROP_POS_FRAMES, max(0, n - 2)); ok3, son = c.read()
        ort = float(ilk.mean()) if ok else 0.0
        orta = float(np.median(farklar)) if farklar else 0.0
        dikis = float(np.abs(son.astype('f4') - ilk.astype('f4')).mean()) if ok and ok3 else None
        bulgu = []
        amb = os.path.basename(ad).startswith('amb_'); dongu = amb or '_canli' in ad
        if not ok or (ort < 6 and not amb and not ad.startswith('acilis/')): bulgu.append('ilk_kare_siyah')  # ambiyans ADD karışımı koyu, açılış karardan açılır: yanlış alarm değil istisna
        if dongu and dikis is not None and dikis > max(4.0, 3 * orta): bulgu.append('dongu_dikisi')
        sonuc[ad] = {'kare': n, 'fps': round(fps, 1), 'ilk_ort': round(ort, 1), 'ardisik_orta': round(orta, 2), 'dikis': None if dikis is None else round(dikis, 2), 'dongu': dongu, 'bulgu': bulgu}
        c.release()
    yaz('video', sonuc)
    kotu = {k: v['bulgu'] for k, v in sonuc.items() if v['bulgu']}
    print(f'video: {len(sonuc)} dosya, bulgulu {len(kotu)}'); [print(' ', k, v) for k, v in list(kotu.items())[:15]]

# ---------------------------------------------------------------- tarayıcılı modlar
class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class Sunucu(socketserver.ThreadingMixIn, socketserver.TCPServer): daemon_threads = True

def oturum(boy, calis):
    from playwright.sync_api import sync_playwright
    srv = Sunucu(('127.0.0.1', 0), functools.partial(Sessiz, directory=KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    adres = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    kayit = json.load(open(os.path.join(KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        w, h = boy
        ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, service_workers='block'); pg = ctx.new_page(); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
        pg.goto(adres)
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        try: calis(pg, hata)
        finally: br.close(); srv.shutdown()

BATTLE = """(sid)=>{const s=P(); s.snapshot=null; s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te);
 const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}"""
HAZIR = "(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99&&b.minZoom)})()"
KAM = """(z)=>{const b=window.__game.scene.getScene('Battle'), c=b.cameras.main, W=c.width, H=c.height;
 const ucz=(zz)=>{ b.setZoom(zz); const out=[]; const bd=c.getBounds(); let gen=0;
  for (const [sx,sy] of [[0,0],[1,0],[0,1],[1,1],[.5,.5]]) {
    c.scrollX = sx==0?-1e6:sx==1?1e6:bd.centerX-c.width/2/c.zoom; c.scrollY = sy==0?-1e6:sy==1?1e6:bd.centerY-c.height/2/c.zoom;
    c.preRender(); const v=c.worldView; gen=+(v.width*c.zoom/W).toFixed(2);
    const ix=Math.max(0,Math.min(v.right,bd.right)-Math.max(v.x,bd.x)), iy=Math.max(0,Math.min(v.bottom,bd.bottom)-Math.max(v.y,bd.y));
    out.push({sx,sy,disi:+(1-(ix*iy)/(v.width*v.height)).toFixed(3)});
  }
  const Gm=b.genis||{x:0,y:0,w:2304,h:1296}, dw=W/c.zoom, dh=H/c.zoom;
  const sy=Math.max(0,(dw-Gm.w)/2)*c.zoom, su=Math.max(0,(dh-Gm.h)/2)*c.zoom;
  // N117: şerit düz ara zemin dörtgeniyle (setupCamera tablo dalı, derinlik -1100) örtülü mü? örtülüyse 'geçici' (Paket 11c-3 genişletilmiş harita gelene dek), örtüsüzse gerçek kusur
  const zr=b.children.list.find(o=>o.type==='Rectangle'&&o.depth===-1100);
  const ort_yan=!!zr&&zr.width>=dw-1, ort_ust=!!zr&&zr.height>=dh-1;
  return {zoom:+c.zoom.toFixed(3), serit_yan_px:+sy.toFixed(1), serit_ustalt_px:+su.toFixed(1), zemin_yan:ort_yan, zemin_ustalt:ort_ust, genis:gen, disi_en_kotu:Math.max(...out.map(o=>o.disi)), kose:out};
 };
 const r={min:+b.minZoom.toFixed(3), max:+b.maxZoom.toFixed(3), acilis:+(b.acilisZoom||0).toFixed(3), W, H};
 r.tablo=(b.stage.tablo&&b.stage.tablo.img)||''; r.harita=b.stage.harita||b.stage.id;
 {const sp=b.stage.buildSpots, pts=b.paths.flatMap(P=>P.pts||[]); let mn=1e9, yol_en_yakin=[]; 
  for(let i=0;i<sp.length;i++){for(let j=i+1;j<sp.length;j++)mn=Math.min(mn,Math.hypot(sp[i].x-sp[j].x,sp[i].y-sp[j].y));
   yol_en_yakin.push(Math.min(...pts.map(q=>Math.hypot(sp[i].x-q.x,sp[i].y-q.y))));}
  r.yuva={adet:sp.length, en_yakin_ikili:+mn.toFixed(0), yola_en_yakin:+Math.min(...yol_en_yakin).toFixed(0), yola_en_uzak:+Math.max(...yol_en_yakin).toFixed(0)};}
 r.uzak=ucz(b.minZoom);
 // en uzak uçta: kale, kapı ve bütün yuvalar görünüm içinde mi (kamera haritaya ortalanmış)
 b.setZoom(b.minZoom); c.centerOn(b.stage.castle.x, b.stage.castle.y); c.centerOn((c.getBounds().centerX), (c.getBounds().centerY)); c.preRender();
 let v=c.worldView, k=c.zoom; const ic=(p,m=12)=>p.x>=v.x+m/k&&p.x<=v.right-m/k&&p.y>=v.y+m/k&&p.y<=v.bottom-m/k;
 // N117: en uzak uçta ölçüt = yuvaların tamamı menüler (üst 110 + alt 150) arasında kalan pencereye SIĞAR mı (pencere yuva kutusuna ortalı). Kamera haritayı doldurduğunda (N177 en uzak = kapla) harita merkezi pencereyi yuvalardan kaydırır; oyuncu kaydırarak her yere ulaşır, bu yüzden merkez konumu ölçüt olamaz.
 {const sp=b.stage.buildSpots, k2=c.zoom, m=12/k2, dwv=c.width/k2, dhv=(c.height-260)/k2, xs=sp.map(p=>p.x), ys=sp.map(p=>p.y), cx2=(Math.min(...xs)+Math.max(...xs))/2, cy2=(Math.min(...ys)+Math.max(...ys))/2;
  r.uzak.yuva_gorunmeyen=sp.filter(p=>Math.abs(p.x-cx2)>dwv/2-m||Math.abs(p.y-cy2)>dhv/2-m).length;} r.uzak.yuva_toplam=b.stage.buildSpots.length;
 const kp=b.kapi(0); r.uzak.kapi_gorunur=!!(kp&&ic(kp)); r.uzak.kale_gorunur=!!(b.stage.castle&&ic(b.stage.castle,0));
 r.yakin=ucz(b.maxZoom);
 b.setZoom(b.acilisZoom||b.minZoom); c.centerOn(b.stage.castle.x, b.stage.castle.y); c.preRender();
 v=c.worldView; k=c.zoom; r.acilis_yuva_gorunmeyen=b.stage.buildSpots.filter(p=>!ic(p)).length; r.acilis_yuva_toplam=b.stage.buildSpots.length;
 return r; }"""

def bolum_listesi():
    return list(range(1, 33)) + [99, 199]  # 199 = Kızıl Ay (KIZILAY_ID; kk4/n179_kale_yol.py ile aynı başlatma yolu: Battle {stageId:199})

def kamera(sec_bolum, sec_oran):
    j = yukle().get('kamera', {}); bolumler = sec_bolum or bolum_listesi()
    for ad in sec_oran or list(ORANLAR):
        def calis(pg, hata, ad=ad):
            for sid in bolumler:
                try:
                    pg.evaluate(BATTLE, sid); pg.wait_for_function(HAZIR, timeout=60000); pg.wait_for_timeout(600)
                    r = pg.evaluate(KAM, 0)
                    uz, yk = r['uzak'], r['yakin']; bulgu = []
                    if uz['yuva_gorunmeyen']: bulgu.append(f"uzak_uc_yuva_gorunmuyor:{uz['yuva_gorunmeyen']}/{uz['yuva_toplam']}")
                    if not uz['kapi_gorunur']: bulgu.append('uzak_uc_kapi_gorunmuyor')
                    if not uz['kale_gorunur']: bulgu.append('uzak_uc_kale_gorunmuyor')
                    bilgi = []
                    yan = uz.get('serit_yan_px', 0) > 1; ust = uz.get('serit_ustalt_px', 0) > 1
                    if (yan and not uz.get('zemin_yan')) or (ust and not uz.get('zemin_ustalt')): bulgu.append(f"uzak_uc_harita_disi_serit:{uz['serit_yan_px']}/{uz['serit_ustalt_px']}px")  # ara zeminsiz şerit = gerçek kusur
                    elif yan or ust: bilgi.append(f"ara_zemin_serit:{uz['serit_yan_px']}/{uz['serit_ustalt_px']}px")  # düz ara zeminle örtülü (geçici, 11c-3'e kadar); matris_mandal.json olc_ara_zemin_serit ayrı tavan
                    if yk.get('serit_yan_px', 0) > 1: bulgu.append(f"yakin_uc_harita_disi_serit:{yk['serit_yan_px']}px")
                    if r['acilis_yuva_gorunmeyen']: bulgu.append(f"acilis_yuva_gorunmuyor:{r['acilis_yuva_gorunmeyen']}")
                    y = r.get('yuva', {})
                    if y.get('en_yakin_ikili', 999) < 70: bulgu.append(f"yuvalar_ic_ice:{y['en_yakin_ikili']}")
                    if y.get('yola_en_yakin', 999) < 25: bulgu.append(f"yuva_yolun_ustunde:{y['yola_en_yakin']}")
                    if hata: bulgu.append('sayfa_hatasi:' + hata[0][:60]); hata.clear()
                    r['bulgu'] = bulgu; r['bilgi'] = bilgi; j[f'{sid}@{ad}'] = r
                    print(sid, ad, 'min', r['min'], 'max', r['max'], 'uzak.disi', uz['disi_en_kotu'], 'yakin.disi', yk['disi_en_kotu'], bulgu, flush=True)
                except Exception as e:
                    j[f'{sid}@{ad}'] = {'bulgu': ['olculemedi:' + str(e)[:80]]}; print(sid, ad, 'OLCULEMEDI', str(e)[:100], flush=True)
        oturum(ORANLAR[ad], calis); yaz('kamera', j)
    return j

ORAN_JS = """()=>{const g=window.__game, W=g.scale.width, H=g.scale.height, cv=g.canvas.getBoundingClientRect(), out=[];
 for (const sc of g.scene.getScenes(true)) { if (['Arka','Boot'].includes(sc.scene.key)) continue;
  const gez=(o,sbt)=>{ if(!o.visible||!o.input||!o.input.enabled) { if(o.list) o.list.forEach(c=>gez(c,sbt)); return; }
    let b; try{b=o.getBounds();}catch(e){return;} const cam=sc.cameras.main, z=cam.zoom, s=o.scrollFactorX===0;
    const x=s?b.x:(b.x-cam.worldView.x)*z, y=s?b.y:(b.y-cam.worldView.y)*z, w=b.width*(s?1:z), h=b.height*(s?1:z);
    if (w<2||h<2||w>W*1.5) return; out.push({sahne:sc.scene.key,x,y,w,h,s,k:o.texture?.key||''});
    if(o.list) o.list.forEach(c=>gez(c,sbt)); };
  sc.children.list.forEach(o=>gez(o)); }
 const tasan=out.filter(o=>o.s&&(o.x<-4||o.y<-4||o.x+o.w>W+4||o.y+o.h>H+4)).length;
 return {W,H,css:[Math.round(cv.width),Math.round(cv.height)],etkilesimli:out.length,tasan:tasan,
   kucuk:out.filter(o=>o.w*cv.width/W<28||o.h*cv.height/H<28).length}; }"""

def oran(sec_oran):
    j = yukle().get('oran', {})
    for ad in sec_oran or list(ORANLAR):
        def calis(pg, hata, ad=ad):
            def olc(anahtar):
                pg.wait_for_timeout(1500); r = pg.evaluate(ORAN_JS)
                css = r['css']; bulgu = []
                if abs(css[0] / css[1] - r['W'] / r['H']) > 0.02: bulgu.append('canvas_oran_bozuk')
                if r['tasan']: bulgu.append(f"gorus_disi_etkilesimli:{r['tasan']}")
                if hata: bulgu.append('sayfa_hatasi'); hata.clear()
                r['bulgu'] = bulgu; j[f'{anahtar}@{ad}'] = r; print(anahtar, ad, r, flush=True)
            pg.evaluate("()=>{const g=window.__game; window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; P().rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Map',{fade:false});}")
            pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000); olc('Map')
            for sid, an in ((1, 'Battle1'), (32, 'Battle32')):
                pg.evaluate(BATTLE, sid); pg.wait_for_function(HAZIR, timeout=60000); olc(an)
            pg.evaluate("()=>{const h=window.__game.scene.getScene('Hud'); h.openPause()}"); olc('Duraklat')
        oturum(ORANLAR[ad], calis); yaz('oran', j)

GIRIS_DURUM = """()=>{const g=window.__game, b=g.scene.getScene('Battle'), m=g.scene.getScene('Map'), h=g.scene.getScene('Hud'); const o={panel:(document.body.innerText.match(/HATA #\\d+[^\\n]*/g)||[]).length};
 if(g.scene.isActive('Battle')&&b){o.kule=b.towers.filter(Boolean).length;o.altin=b.gold;o.menu=!!b.menu;o.durum=b.state;const c=b.cameras.main;o.kam=[Math.round(c.scrollX),Math.round(c.scrollY),+c.zoom.toFixed(2)];o.hudModal=!!(h&&h.modalOpen);}
 if(g.scene.isActive('Map')&&m){const c=m.cameras.main;o.modal=(m.modal||[]).length;o.kam=[Math.round(c.scrollX),Math.round(c.scrollY),+c.zoom.toFixed(2)];}
 return o}"""
YUVA_EKRAN = """()=>{const b=window.__game.scene.getScene('Battle'), c=b.cameras.main; b.setZoom(b.acilisZoom||b.minZoom); const p=b.stage.buildSpots[0]; c.centerOn(p.x+40,p.y); c.preRender();
 const s=b.worldToScreen(p.x,p.y), cv=window.__game.canvas.getBoundingClientRect(), k=cv.width/window.__game.scale.width; return {x:cv.left+s.x*k, y:cv.top+s.y*k}}"""
KAPAT = "()=>{const g=window.__game, b=g.scene.getScene('Battle'), m=g.scene.getScene('Map'), h=g.scene.getScene('Hud'); if(b&&b.closeMenu)b.closeMenu(); if(b&&b.setState&&b.state!=='idle')b.setState('idle'); if(m&&m.closeModal&&g.scene.isActive('Map'))m.closeModal(); if(h&&h.pencereGizle&&h.modalOpen)try{h.pencereGizle()}catch(e){} }"

def giris():
    """bağlam|eylem anahtarlı kayıt: savas_saha, harita_dunya, harita_pencere, hud_serit x cift_dokunma, uzun_basma, surukleme (+ hizli_art_arda)."""
    sonuc = {}
    def dene(pg, hata, ad, eylem):
        once = pg.evaluate(GIRIS_DURUM); eylem(); pg.wait_for_timeout(900); sonra = pg.evaluate(GIRIS_DURUM); bulgu = []
        if hata: bulgu.append('sayfa_hatasi:' + hata[0][:60]); hata.clear()
        if sonra['panel']: bulgu.append('hata_paneli')
        if sonra.get('kule', 0) - once.get('kule', 0) > 1: bulgu.append('cift_kule')
        if sonra.get('altin', 0) < 0: bulgu.append('eksi_altin')
        if sonra.get('modal', 0) > 1: bulgu.append(f"cift_pencere:{sonra['modal']}")
        for ka in (sonra.get('kam') or []):
            if ka != ka or abs(ka) > 1e6: bulgu.append('kamera_sayisi_bozuk'); break
        sonuc[ad] = {'once': once, 'sonra': sonra, 'bulgu': bulgu}; print(ad, once, sonra, bulgu, flush=True)
        try: pg.evaluate(KAPAT)
        except Exception: pass
    def uzun(pg, x, y, ms=1100):
        pg.mouse.move(x, y); pg.mouse.down(); pg.wait_for_timeout(ms); pg.mouse.up()
    def surukle(pg, x0, y0, x1, y1):
        pg.mouse.move(x0, y0); pg.mouse.down(); pg.mouse.move((x0 + x1) / 2, (y0 + y1) / 2, steps=6); pg.mouse.move(x1, y1, steps=6); pg.mouse.up()
    def savas(pg, hata):
        pg.evaluate(BATTLE, 1); pg.wait_for_function(HAZIR, timeout=60000); pg.wait_for_timeout(8000)
        pg.evaluate("()=>{window.__game.scene.getScene('Battle').gold=9999}")
        pt = pg.evaluate(YUVA_EKRAN); pg.wait_for_timeout(300); pt = pg.evaluate(YUVA_EKRAN)
        dene(pg, hata, 'savas_saha|cift_dokunma', lambda: pg.mouse.dblclick(pt['x'], pt['y']))
        pt = pg.evaluate(YUVA_EKRAN); dene(pg, hata, 'savas_saha|uzun_basma', lambda: uzun(pg, pt['x'], pt['y']))
        pt = pg.evaluate(YUVA_EKRAN)
        def hizli():
            for _ in range(8): pg.mouse.click(pt['x'], pt['y']); pg.wait_for_timeout(40)
        dene(pg, hata, 'savas_saha|hizli_art_arda', hizli)
        dene(pg, hata, 'savas_saha|uzun_basma_bos_zemin', lambda: uzun(pg, 300, 200))
        dene(pg, hata, 'savas_saha|cift_dokunma_bos_zemin', lambda: pg.mouse.dblclick(300, 220))
        dene(pg, hata, 'savas_saha|surukleme', lambda: surukle(pg, 600, 220, 100, 260))
        # HUD şeridi: üst çubuk bölgesi (y=22) üç noktada
        for n, x in (('sol', 60), ('orta', 466), ('sag', 870)):
            dene(pg, hata, f'hud_serit|cift_dokunma_{n}', lambda x=x: pg.mouse.dblclick(x, 22))
            dene(pg, hata, f'hud_serit|uzun_basma_{n}', lambda x=x: uzun(pg, x, 22))
        dene(pg, hata, 'hud_serit|surukleme', lambda: surukle(pg, 466, 22, 466, 300))
        pg.evaluate("()=>{window.__game.scene.getScene('Hud').openPause()}"); pg.wait_for_timeout(1500)
        dene(pg, hata, 'hud_pencere|cift_dokunma', lambda: pg.mouse.dblclick(466, 215))
        pg.evaluate("()=>{window.__game.scene.getScene('Hud').openPause()}"); pg.wait_for_timeout(1500)
        dene(pg, hata, 'hud_pencere|uzun_basma', lambda: uzun(pg, 466, 215))
        pg.evaluate("()=>{window.__game.scene.getScene('Hud').openPause()}"); pg.wait_for_timeout(1500)
        dene(pg, hata, 'hud_pencere|surukleme', lambda: surukle(pg, 466, 300, 466, 100))
    def harita(pg, hata):
        pg.evaluate("()=>{const g=window.__game; window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; P().rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Map',{fade:false});}")
        pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000); pg.wait_for_timeout(4000)
        dene(pg, hata, 'harita_dunya|cift_dokunma', lambda: pg.mouse.dblclick(466, 215))
        dene(pg, hata, 'harita_dunya|uzun_basma', lambda: uzun(pg, 466, 215))
        dene(pg, hata, 'harita_dunya|surukleme', lambda: surukle(pg, 800, 215, 100, 215))
        dene(pg, hata, 'harita_dunya|kaydirma_siniri', lambda: (surukle(pg, 900, 215, 20, 215), surukle(pg, 900, 215, 20, 215), surukle(pg, 20, 100, 20, 420), surukle(pg, 20, 100, 20, 420)))
        pg.evaluate("()=>{window.__game.scene.getScene('Map').settings()}"); pg.wait_for_timeout(2500)
        dene(pg, hata, 'harita_pencere|cift_dokunma', lambda: pg.mouse.dblclick(466, 215))
        pg.evaluate("()=>{window.__game.scene.getScene('Map').settings()}"); pg.wait_for_timeout(2500)
        dene(pg, hata, 'harita_pencere|uzun_basma', lambda: uzun(pg, 466, 215))
        pg.evaluate("()=>{window.__game.scene.getScene('Map').magaza('hazine')}"); pg.wait_for_timeout(3500)
        dene(pg, hata, 'harita_pencere|surukleme', lambda: surukle(pg, 466, 360, 466, 60))
        pg.evaluate("()=>{window.__game.scene.getScene('Map').magaza('hazine')}"); pg.wait_for_timeout(3500)
        dene(pg, hata, 'harita_pencere|kaydirma_siniri', lambda: (surukle(pg, 466, 360, 466, 20), surukle(pg, 466, 360, 466, 20), surukle(pg, 466, 60, 466, 400)))
    oturum(ORANLAR['932x430'], savas); oturum(ORANLAR['932x430'], harita)
    yaz('giris', sonuc)
    kotu = {k: v['bulgu'] for k, v in sonuc.items() if v['bulgu']}
    print(f'giris: {len(sonuc)} ölçüm, bulgulu {len(kotu)}', kotu)

if __name__ == '__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(0)
    liste = lambda i: [x for x in a[i].split(',') if x] if len(a) > i else None
    if a[0] == 'ses': ses()
    elif a[0] == 'video': video()
    elif a[0] == 'kamera': kamera([int(x) for x in liste(1)] if liste(1) else None, liste(2))
    elif a[0] == 'oran': oran(liste(1))
    elif a[0] == 'giris': giris()
    else: print('bilinmeyen mod'); sys.exit(2)
