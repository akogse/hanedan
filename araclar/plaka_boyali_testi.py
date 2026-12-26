# N186: TABLO.plakaBoyali kod yolu sentetik testi (tek başsız tarayıcı, BelowNormal). Sahte bayrakla: sprite sayısı, yuva etkileşimi; bayrak kapalıyken aynı davranış.
# Kullanım: python -E araclar/plaka_boyali_testi.py   (çıkış 1 = başarısız)   gerileme.py t_plaka_boyali aynı testi çalıştırır
import functools, json, os, sys, threading
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K, zoom_olcum as Z
try:
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
except Exception: pass
OLC = """()=>{const b=window.__game.scene.getScene('Battle'); const sp=b.children.list.filter(o=>o.texture&&/^kule_zemin/.test(o.texture.key)&&o.depth<9999);
 const n=b.stage.buildSpots.length, im=b.spotImgs.filter(x=>x&&x.active&&x.visible).length;
 const s0=b.stage.buildSpots[0], hit=b.hitSpot(s0.x,s0.y+20); b.insaDokun(0);
 return {bayrak:!!b.stage.tablo.plakaBoyali, plakaSprite:sp.length, yuva:n, kaide:!!b.stage.tablo.kaide?.acik, spotImg:im, hit0:hit, alfa:b.spotImgs[0].alpha, doku:b.stage.buildSpots.every((_,i)=>b.spotImgs[i]?.texture.key==='z_insa_halkasi'), kokA:b.spotImgs[0].kokA??1, tablo:!!b.stage.tablo}}"""
def kos(pg, bayrak, sid=24):
    pg.evaluate("(f)=>{for(const k of Object.keys(TABLO)) TABLO[k].plakaBoyali=f?true:undefined;}", bayrak)
    pg.evaluate(Z.BASLAT, sid); pg.wait_for_function(Z.BEKLE, timeout=60000); pg.wait_for_timeout(1500)
    return pg.evaluate(OLC)
def calistir():
    hata = []
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    kayit = json.load(open(os.path.join(K.KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=1, service_workers='block'); pg = ctx.new_page(); pe = []
        pg.on('pageerror', lambda e: pe.append(str(e)[:150]))
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        hata += degerlendir(pg, pe)
        br.close()
    srv.shutdown()
    return hata, None

def degerlendir(pg, pe=()):
    """hazır sayfada (oyun açık) bayraklı/bayraksız koşar; gerileme.py aynı sayfayı verir"""
    hata = []
    kapali = kos(pg, False); acik = kos(pg, True); kapali2 = kos(pg, False)
    if not kapali['tablo']: hata.append('sahne tek tablo değil')
    # N335: cizilmis kaide acik olan haritada duz plaka hic cizilmez (kaide onun yerine gecer)
    if kapali['plakaSprite'] != (0 if kapali['kaide'] else kapali['yuva']): hata.append(f'bayrak kapalı: plaka sprite {kapali["plakaSprite"]} != yuva {kapali["yuva"]} (davranış değişmiş)')
    if acik['plakaSprite'] != 0: hata.append(f'bayrak açık: {acik["plakaSprite"]} plaka sprite çizilmiş (0 beklenir)')
    if acik['spotImg'] != acik['yuva'] or acik['hit0'] != 0: hata.append(f'bayrak açık: yuva işareti/hit bozuk {acik}')
    if not acik['doku']: hata.append('bayrak açık: yuva işareti içi boş altın halka değil (N379: taş desenli eski işaret boyalı plakada çift desen yapıyor)')
    if not (acik['alfa'] > 0 and acik['kokA'] > 0): hata.append(f'bayrak açık: yuva halkası görünmüyor {acik}')
    if kapali2['plakaSprite'] != kapali['plakaSprite'] or kapali2['spotImg'] != kapali['spotImg']: hata.append('bayrak geri kapatılınca davranış aynı değil')
    if pe: hata.append('pageerror: ' + pe[0])
    return hata
if __name__ == '__main__':
    h, r = calistir(); [print('HATA', x) for x in h]; sys.exit(1 if h else 0)
