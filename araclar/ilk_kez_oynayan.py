# N153: ilk kez oynayan anlaşılırlık ölçümü (headless). (a) boş yuva: kurulabilir/kurulamaz belirginlik oranı,
# (c) dalga düğmesi: dalga sürerken "Dalgayı başlat" yazmaz, sayaç dalga başlayınca artar,
# (e) harita: dinlenen görünümde düğme madalyonu kesik değil, (g) sıradaki bölüm nabız atar, geçilen yol sakin.
# gerileme.py bu işlevleri t_anlasilirlik_savas / t_anlasilirlik_harita olarak çağırır; tek başına: python araclar/ilk_kez_oynayan.py
ORAN_EN_AZ = 1.8      # kurulabilir yuva alfası / kurulamaz yuva alfası
BELIRGIN_EN_AZ = 0.75  # kurulabilir yuvanın mutlak alfası
B = "window.__game.scene.getScene('Battle')"
H = "window.__game.scene.getScene('Hud')"
M = "window.__game.scene.getScene('Map')"

def otur(pg, al):
    """deger yumusak gecisle degisir: yavas makinede yarim kalmasin diye duruncaya kadar beklenir (en cok 40 sn)"""
    pg.wait_for_timeout(2500); v = pg.evaluate(al); ayni = 0
    for _ in range(40):
        k0 = pg.evaluate("()=>window.__game.loop.frame"); pg.wait_for_timeout(1000)
        if pg.evaluate("()=>window.__game.loop.frame") <= k0: continue
        y = pg.evaluate(al); ayni = ayni + 1 if abs(y - v) < 0.005 else 0; v = y
        if ayni >= 3: break
    return v

def savas(pg):
    out = []
    pg.evaluate("()=>{const s=P(); s.snapshot=null; s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:5});}")
    pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99&&window.__game.scene.isActive('Hud'))})()", timeout=90000)
    pg.wait_for_timeout(2500)
    al = f"()=>{{const b={B}; const v=b.spotImgs.filter((im,i)=>im&&im.visible&&!b.towers[i]).map(im=>im.alpha/(im.kokA||1)); return v.length?v.reduce((a,c)=>a+c)/v.length:-1}}"
    pg.evaluate(f"()=>{{{B}.gold=500}}"); yuksek = otur(pg, al)
    pg.evaluate(f"()=>{{{B}.gold=0}}"); dusuk = otur(pg, al)
    if yuksek < BELIRGIN_EN_AZ: out.append(f'kurulabilir yuva sönük (alfa {yuksek:.2f} < {BELIRGIN_EN_AZ})')
    if dusuk <= 0 or yuksek / max(dusuk, 1e-3) < ORAN_EN_AZ: out.append(f'kurulabilir/kurulamaz yuva oranı {yuksek:.2f}/{dusuk:.2f} < {ORAN_EN_AZ}')
    pg.evaluate(f"()=>{{{B}.gold=300}}")
    # dalga başlamadan: "Dalgayı başlat", sayaç 0
    ilk = pg.evaluate(f"()=>[{H}.waveYazi, {H}.waveText.text]")
    if not ilk[0] or 'ağır' in ilk[0] or not ilk[1].strip().startswith('0'): out.append(f'dalga öncesi düğme/sayaç beklenmedik: {ilk}')
    pg.evaluate(f"()=>{{{B}.startNextWave()}}"); pg.wait_for_timeout(1200)
    sayac = pg.evaluate(f"()=>{H}.waveText.text")
    if not sayac.strip().startswith('1'): out.append(f'dalga başlayınca sayaç artmadı: {sayac!r}')
    # düğme tekrar görününce (çağırma açık) dalga sürüyor: "başlat" yazmamalı, "çağır" yazmalı
    try:
        # oyun saatiyle 40 sn: ekran karti olmayan makinede saniyede 1 kareden az cizilir, duvar saati yaniltir. Sahneler 33 ms adimla ilerletilir.
        for _ in range(60):
            if pg.evaluate(f"()=>{H}.waveGor===true"): break
            pg.evaluate("()=>{const g=window.__game; let z=g.loop.time; for(let i=0;i<20;i++){z+=33; g.scene.update(z,33)} g.loop.time=z}")
            pg.wait_for_timeout(60)
        else: raise RuntimeError('40 sn oyun suresinde gorunmedi')
        yaz = pg.evaluate(f"()=>{H}.waveYazi")
        if 'başlat' in yaz.lower() or 'start' in yaz.lower() or not ('çağır' in yaz.lower() or 'call' in yaz.lower()): out.append(f'dalga sürerken düğme yazısı yanlış: {yaz!r}')
    except Exception: out.append('dalga sürerken düğme hiç görünmedi (çağırma yolu yok)')
    return out

def harita(pg):
    out = []
    pg.evaluate("()=>{const g=window.__game; window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; P().rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; P().snapshot=null; for(let i=1;i<=40;i++){ if(i<18) P().bestStars[i]=3; else delete P().bestStars[i]; } P().mapSeen=18; j(); g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Map');}")
    pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000)
    # harita odaklanan bölüme kayarken ölçülmez: kayma bitene kadar beklenir (bulutta 0,9 sn'lik kayma 5 sn'yi buluyordu)
    onceki = None
    for _ in range(40):
        pg.wait_for_timeout(1500); simdi = pg.evaluate(f"()=>{M}.world.x")
        if onceki is not None and abs(simdi - onceki) < 0.01: break
        onceki = simdi
    # (e) kesik düğüm: ekranın sol kenarını (x=0) kesen madalyon ya da yıldız şeridi olmamalı (şeridin yarısı ~105 birim)
    kes = pg.evaluate(f"()=>{{const s={M}; const r=[]; for(const [id,n] of s.nodes){{ if(id>32||!n.visible||n.alpha<0.05) continue; const x=n.x*s.world.scaleX+s.world.x, hw=105*(n.taban||1)*s.world.scaleX; if(x-hw<-1&&x+hw>1) r.push(id)}} return r}}")
    # dar ekranda (genislik/yukseklik < 2) seridin siginmadigi yer olabilir: orada yalniz madalyon (62 birim) olculur
    if pg.evaluate("innerWidth/innerHeight<2"): kes = pg.evaluate(f"()=>{{const s={M}; const r=[]; for(const [id,n] of s.nodes){{ if(id>32||!n.visible||n.alpha<0.05) continue; const x=n.x*s.world.scaleX+s.world.x, hw=50*(n.taban||1)*s.world.scaleX; if(x-hw<-1&&x+hw>1) r.push(id)}} return r}}")
    if kes: out.append(f'sol kenarda kesik düğmeler: {kes}')
    # alttaki beş yer birbirine değmez, sıradaki bölümün madalyonu hiçbirinin altında kalmaz
    tas = pg.evaluate(f"()=>{{const s={M}, y=Object.entries(s.anaYer), r=[]; for(let i=0;i<y.length;i++)for(let k=i+1;k<y.length;k++)if(Math.abs(y[i][1].x-y[k][1].x)<(y[i][1].w+y[k][1].w)/2-24)r.push(y[i][0]+'-'+y[k][0]); const n=s.nodes.get(s.siradaki); if(n){{const nx=n.x*s.world.scaleX+s.world.x, ny=n.y*s.world.scaleY+s.world.y; for(const [k,q] of y)if(Math.abs(nx-q.x)<q.w/2+40&&Math.abs(ny-q.y)<q.h/2+40)r.push('bölüm '+s.siradaki+' / '+k)}} return r}}")
    if tas: out.append(f'alt yerler çakışıyor: {tas}')
    # (g) sıradaki bölüm nabız atar: iki örnekte madalyon ölçeği farklı
    ol = f"()=>{{const s={M}; const n=s.nodes.get(s.siradaki); if(!n) return -1; const im=n.list.find(o=>o.texture&&/^stage_madalyonu/.test(o.texture.key)); return im?im.scaleX:-2}}"
    # yavas makinede (bulut, saniyede 1 kareden az) nabiz da yavas ilerler: sabit 0,9 sn yerine en cok 25 sn orneklenir
    orn = [pg.evaluate(ol)]
    for _ in range(50):
        pg.wait_for_timeout(450); orn.append(pg.evaluate(ol))
        if len(orn) > 2 and min(orn) > 0 and (max(orn) - min(orn)) / min(orn) >= 0.02: break
    a, b, c = min(orn), max(orn), orn[-1]
    if min(a, b, c) <= 0: out.append(f'sıradaki bölüm madalyonu bulunamadı ({a},{b},{c})')
    elif (max(a, b, c) - min(a, b, c)) / min(a, b, c) < 0.02: out.append(f'sıradaki bölüm nabız atmıyor ({a:.3f},{b:.3f},{c:.3f})')
    return out

if __name__ == '__main__':
    import json, os, sys, functools, http.server, socketserver, threading
    from playwright.sync_api import sync_playwright
    kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    class S(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), functools.partial(S, directory=kok)); srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    kayit = json.load(open(os.path.join(kok, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        pg = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block').new_page()
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(kayit)))
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/' + os.environ.get('HTML', 'index.html'))
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        r = harita(pg) + savas(pg)
        br.close()
    print('\n'.join(r) or 'temiz'); sys.exit(1 if r else 0)
