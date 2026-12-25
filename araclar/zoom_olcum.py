# N177: savaş kamerası yakınlaştırma uçları ölçümü (headless). Kullanım: python araclar/zoom_olcum.py [bolumler] [--kare]
# Her ekran sınıfı x bölüm için: en uzak/varsayılan/en yakın ölçek, harita dışı taşma (dünya birimi ve ekran px), doku 1:1 ölçeği.
# Çıktı: JSON satırları (stdout) + notlar/inceleme/zoom_olcum.json; --kare ile n177_*.jpg kareleri.
import json, os, sys, functools, threading
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K
KOK = K.KOK
ARG = [a for a in sys.argv[1:] if not a.startswith('--')] if __name__ == '__main__' else []
KARE = '--kare' in sys.argv and __name__ == '__main__'
def _bolumler(t):
    o = []
    for x in t.split(','):
        if '-' in x: a, b = x.split('-'); o += range(int(a), int(b) + 1)
        else: o.append(int(x))
    return o
BOLUM = _bolumler(ARG[0]) if ARG else [1, 14, 32]
SINIF = {'932x430': (932, 430, 3), '844x390': (844, 390, 3), '16x9_960x540': (960, 540, 2), '4x3_1024x768': (1024, 768, 2)}
SEC = ARG[1].split(',') if len(ARG) > 1 else list(SINIF)
CIK = os.path.join(KOK, 'notlar', 'inceleme', 'kullanici_gorsel')
ETIKET = next((a.split('=')[1] for a in sys.argv if a.startswith('--etiket=')), 'once')
OLC = """(sid)=>{const b=window.__game.scene.getScene('Battle'), c=b.cameras.main, G=b.genis, TB=b.stage.tablo;
 // N385: parcali tuval (N269) oyundaki gibi parcalarin toplam genisligiyle olculur
 const pr=TB?.genis_parcalar?.length>1&&TB.genis_parcalar.every(q=>b.textures.exists(q.img))?TB.genis_parcalar.map(q=>b.textures.get(q.img).source[0]):null;
 const tx=pr?{width:pr.reduce((a,s)=>a+s.width,0),height:pr[0].height}:TB&&b.textures.exists(TB.img)?b.textures.get(TB.img).source[0]:null;
 const W=c.width,H=c.height;
 const gor=(z)=>{const Gm=G||{x:0,y:0,w:2304,h:1296};
 const dw=W/z, dh=H/z, ox=Math.max(0,(dw-Gm.w)/2), oy=Math.max(0,(dh-Gm.h)/2);
   // kamera sınırı görüşü haritaya kenetler; görüş haritadan genişse/uzunsa her yanda ox/oy dünya birimi harita dışı görünür
   return {z:+z.toFixed(4), gorus:[+dw.toFixed(0),+dh.toFixed(0)], disYanDunya:+ox.toFixed(1), disYanPx:+(ox*z).toFixed(1), disYanOran:+(ox*z/W).toFixed(3), disUstAltPx:+(oy*z).toFixed(1)}};
 const r={sid,W,H,dpr:window.devicePixelRatio,tablo:!!TB,G:G&&{x:G.x,y:G.y,w:G.w,h:G.h},tex:tx&&[tx.width,tx.height],texSw:TB&&TB.sw,minZoom:b.minZoom,acilis:b.acilisZoom??null,kapla:b.kaplaZoom,maxZoom:b.maxZoom,z0:c.zoom,alanY:b.alanY??null,menu:[typeof MENU_UST!=='undefined'?MENU_UST:null,typeof MENU_ALT!=='undefined'?MENU_ALT:null],re:2304,ue:1296,araZemin:b.children.list.some(o=>o.type==='Rectangle'&&(o.depth===-1103||o.depth===-1100)),dsw:b.scale.displaySize.width};
 r.birebirOlcek = tx&&G ? tx.width/G.w/((b.scale.displaySize.width/W)*Math.max(1,window.devicePixelRatio||1)) : null;
 r.docuBirebir = tx&&G ? tx.width/G.w : null;  // doku pikseli / dünya birimi = 1:1 ölçek (tuval pikseli = doku pikseli)
 r.uzak=gor(b.minZoom); r.varsayilan=gor(r.acilis??r.z0); r.yakin=gor(b.maxZoom);
 b.setZoom(r.z0); b.sinirKur(); c.centerOn(2304/2,1296/2); return r}"""
BASLAT = "(sid)=>{const s=P(); s.snapshot=null; if(window.__OLC_SECIM) s.secim=Object.assign({},s.secim||{},window.__OLC_SECIM); try{seferKur()}catch(e){console.error(e)} s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}"
BEKLE = "(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()"

def sinif_olc(br, adres, kayit, ad, sids, kare=False, etiket='once'):
    """Bir ekran sınıfında verilen bölümleri ölçer (yeni bağlam açar/kapatır). Var olmayan bölüm atlanır."""
    w, h, dpr = SINIF[ad]
    out = []
    ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=dpr, service_workers='block'); pg = ctx.new_page()
    pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
    pg.goto(adres)
    pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
    pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
    for sid in sids:
        try:
            pg.evaluate(BASLAT, sid)
            pg.wait_for_function(BEKLE, timeout=60000); pg.wait_for_timeout(2500)
        except Exception as e:
            print(json.dumps({'sid': sid, 'sinif': ad, 'atlandi': str(e)[:80]}), flush=True); continue
        r = pg.evaluate(OLC, sid); r['sinif'] = ad; out.append(r); print(json.dumps(r, ensure_ascii=False), flush=True)
        if kare:
            from PIL import Image
            for ust in ('uzak', 'varsayilan', 'yakin'):
                z = r[ust]['z']
                pg.evaluate(f"()=>{{const b=window.__game.scene.getScene('Battle'); b.setZoom({z}); b.cameras.main.centerOn(1152,648)}}"); pg.wait_for_timeout(700)
                png = os.path.join(CIK, '_z.png'); pg.locator('canvas').first.screenshot(path=png)
                im = Image.open(png).convert('RGB')
                yol = os.path.join(CIK, f'n177_b{sid}_{ad}_{ust}_{etiket}.jpg')
                for sc in (1.0, 0.9, 0.8, 0.7):
                    im2 = im if sc == 1 else im.resize((int(im.width * sc), int(im.height * sc)))
                    for q in (80, 68, 56):
                        im2.save(yol, 'JPEG', quality=q)
                        if os.path.getsize(yol) <= 500_000: break
                    if os.path.getsize(yol) <= 500_000: break
                os.remove(png)
    ctx.close()
    return out

def main():
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=KOK))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    adres = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    kayit = json.load(open(os.path.join(KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    sonuc = []
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        for ad in SEC:
            sonuc += sinif_olc(br, adres, kayit, ad, BOLUM, KARE, ETIKET)
        br.close()
    json.dump(sonuc, open(os.path.join(KOK, 'notlar', 'inceleme', f'zoom_olcum_{ETIKET}.json'), 'w'), ensure_ascii=False, indent=1)
if __name__ == '__main__': main()
