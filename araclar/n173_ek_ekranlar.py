# N173 Kol G: geçit listesinde OLMAYAN ekranlar (açılış, giriş/kimlik, öğretici adımları, boş durumlar, kalabalık savaş, öğretici kartları)
# + pencere açılış/kapanış çalışma anı hata turu (pageerror + oyunun HATA paneli + konsol hatası).
# Kullanım: python araclar/n173_ek_ekranlar.py [tr,en] [932x430,844x390] [ekran|hata|hepsi]
# Çıktı: notlar/inceleme/gecit/n173_<dil>_<boy>/<ad>.jpg (kutusuz tam çözünürlük) + olcu.json; hata turu: n173_hata.json
import json, os, sys, functools, threading
argv = sys.argv; sys.argv = ['x']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K
from playwright.sync_api import sync_playwright
from PIL import Image
DILLER = (argv[1] if len(argv) > 1 else 'tr,en').split(',')
BOYLAR = (argv[2] if len(argv) > 2 else '932x430,844x390').split(',')
MOD = argv[3] if len(argv) > 3 else 'hepsi'
CIK = os.path.join(K.KOK, 'notlar', 'inceleme', 'gecit')
PANEL = "()=>(document.body.innerText.match(/HATA #\\d+[^\\n]*/g)||[]).slice(0,3)"
KAYIT = json.load(open(os.path.join(K.KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
DURDUR = "const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));"
SAVAS_AC = "(sid)=>{const s=P(); s.snapshot=null; const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}"
SAVAS_HAZIR = "(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()"
HARITA_REH = "()=>{window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; P().rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; j(); " + DURDUR + " g.scene.start('Map');}"
HARITA_TAZE = "()=>{window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; " + DURDUR + " g.scene.start('Map');}"
HARITA_HAZIR = "window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()"
KONSOL_YOK = ('favicon', 'Autoplay', 'AudioContext', 'was not allowed to start')
KAPAT = "{const s=%s; if (typeof USTKAT !== 'undefined') USTKAT.splice(0).forEach(u => u.acik() && u.kapat()); s.closeModal();}" % K.M

class Sayfa:
    def __init__(self, br, dil, boy, kayit, adres):
        cw, ch = map(int, boy.split('x'))
        self.ctx = br.new_context(viewport={'width': cw, 'height': ch}, device_scale_factor=3, service_workers='block'); self.pg = self.ctx.new_page()
        self.hata = []; self.konsol = []
        self.pg.on('pageerror', lambda e: self.hata.append(str(e)[:200]))
        self.pg.on('console', lambda m: m.type == 'error' and not any(s in m.text for s in KONSOL_YOK) and self.konsol.append(m.text[:200]))
        self.pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang=dil))))
        self.pg.goto(adres)
        self.pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        self.pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        self.pg.evaluate(K.YAMA)

def ekran_turu(br, adres, dil, boy):
    klasor = os.path.join(CIK, f'n173_{dil}_{boy}'); os.makedirs(klasor, exist_ok=True); olcu = {}
    def tur(kayit, adimlar):
        S = Sayfa(br, dil, boy, kayit, adres); pg = S.pg
        def cek(ad, bek=1800, js=None):
            try:
                if js: pg.evaluate(js)
                pg.wait_for_timeout(bek); png = os.path.join(klasor, '_t.png'); pg.locator('canvas').first.screenshot(path=png)
                d = pg.evaluate(K.OLC); ihl, kucuk, cizim = K.denetle(d); panel = pg.evaluate(PANEL)
                olcu[ad] = {'ihlal': ihl, 'kucuk': kucuk, 'hata': S.hata[:3], 'konsol': S.konsol[:3], 'panel': panel}; S.hata.clear(); S.konsol.clear()
                Image.open(png).convert('RGB').save(os.path.join(klasor, ad + '.jpg'), quality=86); os.remove(png)
                print(dil, boy, ad, {t: sum(1 for v in ihl if v['tur'] == t) for t in {v['tur'] for v in ihl}}, 'panel', len(panel), flush=True)
            except Exception as e: print(dil, boy, ad, 'CEKILEMEDI', str(e)[:150], flush=True); olcu[ad] = {'cekilemedi': str(e)[:200]}
        try: adimlar(pg, cek)
        except Exception as e: print(dil, boy, 'TUR HATA', str(e)[:200], flush=True)
        S.ctx.close()

    def acilis_taze(pg, cek):
        cek('acilis_bekle', 2500)
        pg.evaluate("()=>{" + DURDUR + " g.scene.start('Intro',{})}")
        pg.wait_for_function("window.__game.scene.isActive('Intro')", timeout=30000)
        cek('giris_kimlik', 3500)
        cek('giris_isim', 1800, "()=>{const s=window.__game.scene.getScene('Intro'); s.kimlikSecim='commander'; s.stepName()}")
        cek('giris_kahraman', 3500, "()=>{window.__game.scene.getScene('Intro').stepHero()}")
        pg.evaluate(HARITA_TAZE); pg.wait_for_function(HARITA_HAZIR, timeout=60000); pg.wait_for_timeout(5000)
        cek('harita_ilk', 2500)
        pg.evaluate(HARITA_REH); pg.wait_for_function(HARITA_HAZIR, timeout=60000); pg.wait_for_timeout(4000)
        for ad, js in [('bos_canta', 's.cantaPanel()'), ('bos_kahraman', 's.heroPanel()'), ('bos_vakayiname', 's.vakayiname()'), ('bos_basarim', 's.sanSalonu("basarim")'), ('bos_magaza', 's.magaza("hazine")'), ('bos_takvim', 'window.takvimHazir=()=>!0; s.takvimAc()'), ('bos_ayarlar', 's.settings()'), ('bos_tac_agaci', 's.tacAgaci()'), ('bos_emanet', 's.sanSalonu("emanet")'), ('bos_etkinlik', 's.etkinlikler()')]:
            try:
                pg.evaluate(f"()=>{{{KAPAT} const s={K.M}; {js}}}")
                pg.wait_for_function(f"(()=>{{const s={K.M}; return s.modal?.length>0 && !s._aciliyor}})()", timeout=8000)
            except Exception: pass
            cek(ad, 2500)
        pg.evaluate(f"()=>{{{KAPAT}}}")
        pg.evaluate(SAVAS_AC, 1); pg.wait_for_function(SAVAS_HAZIR, timeout=90000); pg.wait_for_timeout(2500)
        B = K.B
        cek('perde_ve_diyalog', 3500)
        for _ in range(30):
            if pg.evaluate(f"()=>!!{K.H}.tut"): break
            try: pg.locator('canvas').first.click(position={'x': 460, 'y': 215})
            except Exception: pass
            pg.wait_for_timeout(1500)
        cek('ogretici_1', 1500)
        cek('ogretici_2_menu', 1500, f"()=>{{{B}.openBuildMenu(1)}}")
        cek('ogretici_3_secili', 1500, f"()=>{{{B}.openBuildMenu(1,'archer')}}")
        cek('ogretici_4_kuruldu', 2500, f"()=>{{{B}.gold=999; {B}.build(1,'archer')}}")
        cek('ogretici_5_kisla', 2500, f"()=>{{{B}.openBuildMenu(2)}}")
        cek('ogretici_6_dalga', 2500, f"()=>{{{B}.build(2,'barracks'); {B}.startNextWave()}}")
        cek('savas_ilk_dalga', 9000)
    tur({'version': 1, 'acilisGoruldu': True}, acilis_taze)

    def dolu(pg, cek):
        H, B = K.H, K.B
        pg.evaluate(HARITA_REH); pg.wait_for_function(HARITA_HAZIR, timeout=60000); pg.wait_for_timeout(4000)
        for ad, anahtar in [('ogr_dal', 'tut.branch'), ('ogr_fuzyon', 'tut.fusion'), ('ogr_maden', 'tut.mine'), ('ogr_ucan', 'tut.flying'), ('ogr_ates', 'tut.burn'), ('ogr_kombo', 'tut.combo'), ('ogr_buyu', 'tut.spell')]:
            pg.evaluate(SAVAS_AC, 17); pg.wait_for_function(SAVAS_HAZIR, timeout=90000); pg.wait_for_timeout(3000)
            cek(ad, 1800, f"()=>{{const h={H}; h.tut=null; h.messageCard(m('{anahtar}'), 'kule_gozcu_dal_keskin')}}")
        pg.evaluate(SAVAS_AC, 32); pg.wait_for_function(SAVAS_HAZIR, timeout=90000); pg.wait_for_timeout(3000)
        pg.evaluate(f"()=>{{const b={B}, h={H}; h.tut=null; b.gold=999999; b.stage.buildSpots.forEach((_,i)=>{{try{{b.build(i,i%2?'archer':'barracks')}}catch(e){{}}}}); for(let i=0;i<4;i++) b.startNextWave()}}")
        cek('savas_kalabalik', 14000); cek('savas_kalabalik_2', 6000)
    tur(KAYIT, dolu)
    json.dump(olcu, open(os.path.join(klasor, 'olcu.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def hata_turu(br, adres, dil, boy):
    S = Sayfa(br, dil, boy, KAYIT, adres); pg = S.pg; sonuc = []
    def kontrol(ad, tur):
        pg.wait_for_timeout(700)
        panel = pg.evaluate(PANEL); h = S.hata[:]; kn = S.konsol[:]; S.hata.clear(); S.konsol.clear()
        sonuc.append({'dil': dil, 'boy': boy, 'pencere': ad, 'tur': tur, 'pageerror': h, 'panel': panel, 'konsol': kn})
        print(dil, boy, ad, tur, 'pageerror', len(h), 'panel', len(panel), 'konsol', len(kn), flush=True)
    pg.evaluate(HARITA_REH); pg.wait_for_function(HARITA_HAZIR, timeout=60000); pg.wait_for_timeout(4000)
    M = K.M
    for ad, js in K.HARITA:
        if not js: continue
        for tur in ('ac_kapat_1', 'ac_kapat_2'):
            try:
                pg.evaluate(f"()=>{{{KAPAT} const s={M}; {js}}}"); pg.wait_for_timeout(1800 if tur == 'ac_kapat_1' else 300); kontrol(ad, tur + '_acik')
                pg.evaluate(f"()=>{{{KAPAT}}}"); kontrol(ad, tur + '_kapali')
            except Exception as e: sonuc.append({'dil': dil, 'boy': boy, 'pencere': ad, 'tur': tur, 'acilmadi': str(e)[:160]}); print(dil, boy, ad, 'ACILMADI', str(e)[:100], flush=True)
    for ad, js in [('ayarlar', 's.settings()'), ('magaza', 's.magaza("hazine")'), ('tac_agaci', 's.tacAgaci()'), ('galeri_kahraman', 's.heroPanel()')]:
        try:
            for _ in range(6):
                pg.evaluate(f"()=>{{const s={M}; {js}}}"); pg.wait_for_timeout(120)
                pg.evaluate(f"()=>{{{KAPAT}}}"); pg.wait_for_timeout(80)
            kontrol(ad, 'hizli_6x')
        except Exception as e: sonuc.append({'dil': dil, 'boy': boy, 'pencere': ad, 'tur': 'hizli', 'acilmadi': str(e)[:160]})
    for sid, ad, js in [(5, 'duraklat', 'h.openPause()'), (16, 'kule_kart', 'b.gold=9999; b.build(0,"archer"); setTimeout(()=>h.towerInfo(b.towers[0]),2500)'), (5, 'ikinci_sans', 'h.ikinciSansSor(()=>{})'), (5, 'konusma', 'h.dialogue(hikaye(5).pre)'), (5, 'yeni_dusman', 'h.newEnemyCard("armoredBandit")')]:
        try:
            pg.evaluate(SAVAS_AC, sid); pg.wait_for_function(SAVAS_HAZIR, timeout=90000); pg.wait_for_timeout(2500)
            pg.evaluate(f"()=>{{const h={K.H}, b={K.B}; h.tut=null; {js}}}"); pg.wait_for_timeout(3500); kontrol(ad, 'savas_acik')
            pg.evaluate(f"()=>{{const h={K.H}; try{{h.closePause&&h.closePause(); h.resume&&h.resume()}}catch(e){{}}}}"); kontrol(ad, 'savas_kapat')
        except Exception as e: sonuc.append({'dil': dil, 'boy': boy, 'pencere': ad, 'tur': 'savas', 'acilmadi': str(e)[:160]}); print(dil, boy, ad, 'ACILMADI', str(e)[:100], flush=True)
    S.ctx.close(); return sonuc

def main():
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=os.environ.get('N173_KOK', K.KOK))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    adres = f'http://127.0.0.1:{srv.server_address[1]}/index.html'; hepsi = []
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        for dil in DILLER:
            for boy in BOYLAR:
                if MOD in ('ekran', 'hepsi'): ekran_turu(br, adres, dil, boy)
                if MOD in ('hata', 'hepsi') and boy == BOYLAR[0]: hepsi += hata_turu(br, adres, dil, boy)
        br.close()
    if hepsi: json.dump(hepsi, open(os.path.join(CIK, os.environ.get('N173_HATA_AD', 'n173_hata.json')), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    srv.shutdown()

if __name__ == '__main__': main()
