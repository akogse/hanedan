# N202: kale sprite'i icin TABLO.kaleTint onerisi. Her TABLO haritasinda (bolum) kale kutusunun 1.5 kati halkasindaki
# (kale ayak izi haric) tablo piksellerinin ortalama luminansi + rengi olculur; kale sprite'inin (alfa>0.5) ortalamasina
# gore tint = clamp(hedef/kale) bulunur (Phaser tint yalniz koyultur, <=1). Onceki/sonraki luminans orani raporlanir.
# Kullanim: python -X utf8 -E araclar/kale_tint.py [--geo-yenile] [--oran=1.25] [--sid=1-40]
#   geometri (kale kutusu, dunya->resim eslemesi) tek basliksiz tarayicida (BelowNormal) olculur, notlar/inceleme/kale_tint_geo.json'a yazilir;
#   cikti: notlar/inceleme/kale_tint.md. Oyun kodu degismez; TABLO.kaleTint DEGERLERINI elle yazmak icin oneri uretir.
import functools, json, os, sys, threading
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K, zoom_olcum as Z
try:
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
except Exception: pass
KOK = K.KOK
GEO = os.path.join(KOK, 'notlar', 'inceleme', 'kale_tint_geo.json')
MD = os.path.join(KOK, 'notlar', 'inceleme', 'kale_tint.md')
arg = lambda ad, vars_: next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--' + ad + '=')), vars_)
ORAN = float(arg('oran', '1.10'))      # hedef: kale luminansi / cevre luminansi (1.0-1.5 araliginda)
SID = arg('sid', '1-40')
GUC = float(arg('guc', '0.5'))       # N208: cevre renk sicakligina cekme gucu (0=kale kendi tonu, 1=tam cevre rengi)
LUM = np.array([0.2126, 0.7152, 0.0722])
OLC = """()=>{const b=window.__game.scene.getScene('Battle'), TB=b.stage.tablo, G=b.genis; if(!TB||!b.castle) return null;
 const c=b.castle, bb=c.getBounds(), tx=b.textures.get(TB.img).source[0];
 return {sid:b.stage.id, hava:b.stage.hava??null, img:TB.img, kaleHavaTB:('kaleHava' in TB)?TB.kaleHava:'__yok', kaleTexKey:c.texture.key, ayna:!!b.kaleAyna, tint:c.tintTopLeft, isTint:c.isTinted,
  kaleTintTB:TB.kaleTint??null, G:{x:G.x,y:G.y,w:G.w,h:G.h}, tex:[tx.width,tx.height], bounds:[bb.x,bb.y,bb.width,bb.height], dispW:c.displayWidth, dispH:c.displayHeight}}"""

def geo_olc():
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    kayit = json.load(open(os.path.join(KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    out = []
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=1, service_workers='block'); pg = ctx.new_page()
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
        pg.goto((os.environ.get('OLC_URL') or f'http://127.0.0.1:{srv.server_address[1]}') + '/index.html')   # N209: OLC_URL = resim_olc_hepsi kaplama sunucusu
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        a, b = (SID.split('-') + [SID])[:2] if '-' in SID else (SID, SID)
        for sid in range(int(a), int(b) + 1):
            try:
                pg.evaluate(Z.BASLAT, sid); pg.wait_for_function(Z.BEKLE, timeout=60000); pg.wait_for_timeout(1200)
                r = pg.evaluate(OLC)
            except Exception as e:
                print('atlandi', sid, str(e)[:70]); continue
            if r: r['bolum'] = sid; out.append(r); print(sid, r['img'], r['kaleTexKey'], flush=True)
        br.close()
    srv.shutdown()
    json.dump(out, open(GEO, 'w'), ensure_ascii=False, indent=1)
    return out

def yukle(ad):
    p = os.path.join(KOK, 'assets', ad + '.webp')
    return Image.open(p).convert('RGBA')

def lum(rgb): return float(np.dot(rgb, LUM))

def analiz(g):
    tab = np.asarray(yukle(g['img']).convert('RGB'), float)          # (H,W,3)
    H, W = tab.shape[:2]
    gx, gy, gw, gh = g['G']['x'], g['G']['y'], g['G']['w'], g['G']['h']
    bx, by, bw, bh = g['bounds']
    sx, sy = W / gw, H / gh
    # kale kutusu resim pikselinde
    x0, y0, x1, y1 = (bx - gx) * sx, (by - gy) * sy, (bx + bw - gx) * sx, (by + bh - gy) * sy
    cx, cy, w, h = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0), (y1 - y0)
    # kale sprite'i: asil doku, alfa maskesi kutuya olceklenir (aynali ise cevrilir)
    ks = yukle(g['kaleTexKey'].replace('assets/', ''))
    if g['ayna']: ks = ks.transpose(Image.FLIP_LEFT_RIGHT)
    kw, kh = max(1, int(round(w))), max(1, int(round(h)))
    ksr = np.asarray(ks.resize((kw, kh), Image.LANCZOS), float)
    a = ksr[..., 3] / 255.0
    m = a > 0.5
    kpix = ksr[..., :3][m]
    krgb = kpix.mean(0)
    # halka: kutunun 1.5 kati, kale ayak izi (alfa>0.05) haric; resim disina tasan kisim atlanir
    ox0, oy0 = int(round(cx - 0.75 * w)), int(round(cy - 0.75 * h)); ow, oh = int(round(1.5 * w)), int(round(1.5 * h))
    maske = np.ones((oh, ow), bool)
    ix, iy = int(round(cx - w / 2)) - ox0, int(round(cy - h / 2)) - oy0
    ayak = np.zeros((oh, ow), bool); ayak[max(0, iy):iy + kh, max(0, ix):ix + kw][:min(kh, oh - max(0, iy)), :min(kw, ow - max(0, ix))] = (a > 0.05)[:min(kh, oh - max(0, iy)), :min(kw, ow - max(0, ix))]
    maske &= ~ayak
    ys, xs = np.mgrid[0:oh, 0:ow]; gx_, gy_ = xs + ox0, ys + oy0
    icer = (gx_ >= 0) & (gx_ < W) & (gy_ >= 0) & (gy_ < H)
    maske &= icer
    piks = tab[gy_[maske], gx_[maske]]
    if len(piks) < 50: return None
    ring = piks.mean(0)
    rp90 = float(np.percentile(piks @ LUM, 90))
    Lr, Lk = lum(ring), lum(krgb)
    # hedef: luminans = ORAN*Lr; renk: cevre renk sicakligi yarim guc (kalenin kendi tonu tamamen silinmesin)
    s = min(1.0, ORAN * Lr / Lk)
    wk = (ring / max(Lr, 1e-6)) / (krgb / max(Lk, 1e-6))           # kanal basina renk uyum carpani
    wk = np.power(wk, GUC)
    t = s * wk
    t = t * (s / max(lum(krgb * t) / Lk, 1e-6))                     # luminans olcegini geri esitle
    if t.max() > 1: t = t / t.max()                                 # tint 1'i asamaz
    t = np.clip(t, 0.2, 1.0)
    sonra = krgb * t
    tint = (int(round(t[0] * 255)) << 16) | (int(round(t[1] * 255)) << 8) | int(round(t[2] * 255))
    kp90 = float(np.percentile(kpix @ LUM, 90)); kp90s = float(np.percentile((kpix * t) @ LUM, 90))
    return dict(p90_once=kp90 / rp90, p90_sonra=kp90s / rp90, ring=ring, krgb=krgb, Lr=Lr, Lk=Lk, once=Lk / Lr, sonra=lum(sonra) / Lr, tint=tint, t=t,
                rb_ring=ring[0] / max(ring[2], 1e-6), rb_kale=krgb[0] / max(krgb[2], 1e-6), rb_sonra=sonra[0] / max(sonra[2], 1e-6),
                halka_px=int(maske.sum()))

def main():
    if '--geo-yenile' in sys.argv or not os.path.exists(GEO): geos = geo_olc()
    else: geos = json.load(open(GEO, encoding='utf-8'))
    gor = set(); sat = []; ayr = {}
    for g in geos:
        if g['isTint'] and g['kaleTintTB'] is None: pass
        key = (g['img'], g['kaleTexKey'], g['ayna'])
        if key in gor: ayr[key].append(g['bolum']); continue
        gor.add(key); ayr[key] = [g['bolum']]
        r = analiz(g)
        sat.append((g, key, r))
    L = ['# kale_tint: kale sprite\'i ortam isigi uyumu (otomatik: araclar/kale_tint.py)', '',
         f'Hedef luminans orani kale/cevre = {ORAN} (okunur aralik 1.0-1.5). Halka = kale kutusunun 1.5 kati, kale ayak izi haric tablo pikselleri.',
         'Phaser tint yalniz koyultur (kanal <= 1); kale cevreden zaten koyuysa tint 0xffffff (degisiklik yok). "once/sonra" = kale luminansi / cevre luminansi.',
         'p90 = kale / cevre 90. yuzdelik luminans orani (parlak vurgularin oyuncak gorunumu icin). ',
         'Mevcut havasi tinti (gece/kis/firtina, doku yoksa) kaleTint ile CARPILIR. Olcum kale_buyuk ana dokusu uzerindendir (hasar varyantlari ayni ton).', '',
         '| bolum(ler) | tablo | kale dokusu | cevre lum | kale lum | once | sonra | p90 once | p90 sonra | R/B cevre | R/B kale | R/B sonra | oneri kaleTint |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for g, key, r in sat:
        bol = ','.join(map(str, ayr[key]))
        if r is None: L.append(f'| {bol} | {g["img"]} | {g["kaleTexKey"]} | halka bos | | | | | | | | | - |'); continue
        t = f'0x{r["tint"]:06x}' if r['tint'] != 0xffffff else '0xffffff (degisme)'
        L.append(f'| {bol} | {g["img"]} | {g["kaleTexKey"]} | {r["Lr"]:.0f} | {r["Lk"]:.0f} | {r["once"]:.2f} | {r["sonra"]:.2f} | {r["p90_once"]:.2f} | {r["p90_sonra"]:.2f} | {r["rb_ring"]:.2f} | {r["rb_kale"]:.2f} | {r["rb_sonra"]:.2f} | {t} |')
    L += ['', 'Not: bolum 24 (harita_stage12_donus, DENEME) icin deger TABLO\'ya yazildi; digerleri yalniz oneri (onay sonrasi).']
    open(MD, 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('\n'.join(L))
if __name__ == '__main__': main()
