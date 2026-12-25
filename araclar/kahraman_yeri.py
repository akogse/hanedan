# N386: kahraman yerini olcuyle secer (ve kapiya ayni olcuyu verir).
#   topla: python -X utf8 araclar/kahraman_yeri.py topla <dizin> <harita ...>     (tarayici; harita x 5 ekran -> <dizin>/<h>_<en>.npz)
#   sec:   python -X utf8 araclar/kahraman_yeri.py sec <dizin> [--yaz tablo.json] [--uygula <harita ...>]
# Kurallar (667x375, 844x390, 932x430, 1050x450, 1194x834'te AYNI ANDA): ayak halkasi yoldan ve yuva plakasindan (>= 1,7) uzak; govde yolun
# ustunde degil; govde + tac/can cubugu + halka kale siluetine, buton/simge/rozete degmez, ekran icinde; onundeki 3. seviye kule govdeyi ortmez;
# uygun noktalardan kopru agzina en yakini (boyali sahne ogesinin ustu cezali).
import sys, os, json, math, glob
import numpy as np

EKRANLAR = ((667, 375), (844, 390), (932, 430), (1050, 450), (1194, 834))
HALKA_RX, HALKA_RY = 45, 22     # ayak halkasi yaricapi (dunya)
HALKA_YOL = 70                  # halka merkezi - yol orta cizgisi en az
YOL_YARI = 45                   # boyali yol yari genisligi
GOVDE_YOL = 0.10                # govde kutusunun yola binen payi en cok
PLAKA_UZ = 1.7
PLAKA_A, PLAKA_B = 115.5, 64
KALE_PAY = 0.01                 # govde/cubuk/halka kutularinin kale siluetine binen payi en cok
KULE_PAY = 0.15                 # onundeki kulenin govdeyi ortme payi en cok
HUD_PAY = 8                     # buton/simge ile arada en az (844x390 pikseli)

def yol_uzakligi(yollar, q):
    """q: (N,2) dunya noktalari -> en yakin yol orta cizgisine uzaklik"""
    A = np.concatenate([np.array(p, float)[:-1] for p in yollar]); B = np.concatenate([np.array(p, float)[1:] for p in yollar])
    d = B - A; L = (d * d).sum(1) + 1e-9; en = np.full(len(q), 1e9)
    for i in range(0, len(q), 256):
        v = q[i:i + 256, None, :] - A[None]; t = np.clip((v * d[None]).sum(2) / L, 0, 1)
        en[i:i + 256] = np.sqrt(((v - t[:, :, None] * d[None]) ** 2).sum(2)).min(1)
    return en

class Ekran:
    """bir ekrandaki engeller. S: z vx vy ox oy, hud kale kule(bool), kuleler=[(x0,y0,x1,y1 ekran, y_dunya)], plaka, yollar, govde/cubuk/halka (kahramana gore dunya kutulari)"""
    def __init__(s, S):
        import cv2
        s.__dict__.update(S); s.H, s.W = s.hud.shape
        r = max(1, int(round(HUD_PAY * s.H / 390)))
        s.hudg = cv2.dilate(s.hud.astype(np.uint8), np.ones((2 * r + 1,) * 2, np.uint8)).astype(bool)
        s.I = {k: np.pad(getattr(s, k).astype(np.int32).cumsum(0).cumsum(1), ((1, 0), (1, 0))) for k in ('hudg', 'kale')}
    def kutu(s, P, k):
        x0, y0, x1, y1 = k
        return ((P[0] + x0 - s.vx) * s.z + s.ox, (P[1] + y0 - s.vy) * s.z + s.oy, (P[0] + x1 - s.vx) * s.z + s.ox, (P[1] + y1 - s.vy) * s.z + s.oy)
    def pay(s, ad, b):
        x0, y0 = max(0, int(b[0])), max(0, int(b[1])); x1, y1 = min(s.W, int(math.ceil(b[2]))), min(s.H, int(math.ceil(b[3])))
        if x1 <= x0 or y1 <= y0: return 0.0
        I = s.I[ad]; return float(I[y1, x1] - I[y0, x1] - I[y1, x0] + I[y0, x0]) / ((x1 - x0) * (y1 - y0))
    def kusurlar(s, P):
        k = []; hx, hy = P[0], P[1] + s.halka[1]
        uz = min(math.hypot((hx - q[0]) / (PLAKA_A * q[2]), (hy - q[1]) / (PLAKA_B * q[2])) for q in s.plaka)
        if uz < PLAKA_UZ: k.append(f'yuvaya yakin {uz:.2f}')
        kutular = dict(govde=s.kutu(P, s.govde), cubuk=s.kutu(P, s.cubuk), halka=s.kutu(P, (-HALKA_RX, s.halka[1] - HALKA_RY, HALKA_RX, s.halka[1] + HALKA_RY)))
        for ad, b in kutular.items():
            if b[0] < 3 or b[1] < 3 or b[2] > s.W - 3 or b[3] > s.H - 3: k.append(f'{ad} ekran disinda'); continue
            f = s.pay('kale', b)
            if f > KALE_PAY: k.append(f'{ad} kalede %{f * 100:.0f}')
            if s.pay('hudg', b) > 0: k.append(f'{ad} buton/simgede')
        d = yol_uzakligi(s.yollar, np.array([[hx, hy]]))[0]
        if d < HALKA_YOL: k.append(f'halka yolda {d:.0f}')
        g = s.govde; q = np.stack(np.meshgrid(np.linspace(g[0], g[2], 8), np.linspace(g[1], g[3], 14)), -1).reshape(-1, 2) + P
        f = float((yol_uzakligi(s.yollar, q) < YOL_YARI).mean())
        if f > GOVDE_YOL: k.append(f'govde yolda %{f * 100:.0f}')
        b = kutular['govde']; x0, y0, x1, y1 = max(0, int(b[0])), max(0, int(b[1])), min(s.W, int(b[2])), min(s.H, int(b[3]))
        if x1 > x0 and y1 > y0:
            on = np.zeros((y1 - y0, x1 - x0), bool)
            for r in s.kuleler:
                if r is None or r[4] <= P[1]: continue
                a0, b0, a1, b1 = max(x0, int(r[0])), max(y0, int(r[1])), min(x1, int(r[2])), min(y1, int(r[3]))
                if a1 > a0 and b1 > b0: on[b0 - y0:b1 - y0, a0 - x0:a1 - x0] |= s.kule[b0:b1, a0:a1]
            if on.mean() > KULE_PAY: k.append(f'kule arkasinda %{on.mean() * 100:.0f}')
        return k

# ------------------------------------------------------------------ topla
def topla(dizin, haritalar):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import harita_kapisi as K
    from playwright.sync_api import sync_playwright
    os.makedirs(dizin, exist_ok=True); srv = K.sunucu(); url = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    JS = f"""()=>{{const b={K.B},h=b.hero,v=h.view; const g=h.img.getBounds(); return {{x:h.x,y:h.y,govde:[g.x-h.x,g.y-h.y,g.right-h.x,g.bottom-h.y],
      takim:b.stage.tablo?.takim||null, aday:b.stage.tablo?.avlu?.kahraman||null, mouth:b.castle?[b.castle.x,b.castle.y,b.castle.displayWidth]:null}}}}"""
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        for w, h in sorted(EKRANLAR, key=lambda e: e[0] != 844):      # once 844: goz taramasi icin
            kalan = [m for m in haritalar if not os.path.exists(f'{dizin}/{m}_{w}.npz')]
            if not kalan: continue
            ctx = None
            for no, m in enumerate(kalan):
                if no and no % 10 == 0 and ctx: ctx.close(); ctx = None     # bellek birikmesin
                for deneme in (1, 2):     # ayni sayfada sonraki savas bazen dusuyor: taze sayfayla bir kez daha
                  try:
                    if not ctx: ctx, pg, hata = K.ac(br, w, h, url)
                    sid = pg.evaluate(K.JS_SID, K.anahtar(m))
                    if sid is None: raise RuntimeError('harita hicbir bolumde yok')
                    K.savas_ac(pg, sid)
                    for bekle in range(40):     # boyali resim tembel yuklenir: ekranda duz dolgu kaldikca bekle
                        pg.wait_for_timeout(700)
                        k_ = K.kare(pg)[::4, ::4].reshape(-1, 3); _, say = np.unique(k_, axis=0, return_counts=True)
                        if say.max() < 0.2 * len(k_) and not pg.evaluate(f"()=>{K.B}.load.isLoading()"): break
                    else: raise RuntimeError('boyali resim yuklenmedi')
                    pg.wait_for_timeout(500); pg.evaluate(K.JS_DUR)
                    I = pg.evaluate(K.JS_BILGI); R = pg.evaluate(JS)
                    T = K.goster(pg); HUD = K.simge_ekle(K.fark(K.goster(pg, hud=True), T, 40), I); KALE = K.buyuk_parcalar(K.fark(T, K.goster(pg, kale=False)))
                    # 3. seviye kule kutusu (kapinin kule maskelerinden olculdu: yuvaya gore x +-103, y -297..62 dunya; saydam koseler icin daraltilmis)
                    z_ = I['z']; kule = np.zeros(HUD.shape, bool); r = []
                    for q in I['yuva']:
                        x0, y0 = (q[0] - 80 - I['vx']) * z_ + I['ox'], (q[1] - 260 - I['vy']) * z_ + I['oy']; x1, y1 = (q[0] + 80 - I['vx']) * z_ + I['ox'], (q[1] + 55 - I['vy']) * z_ + I['oy']
                        r.append([x0, y0, x1, y1, q[1]]); kule[max(0, int(y0)):max(0, int(y1)), max(0, int(x0)):max(0, int(x1))] = True
                    gri = np.asarray(T, np.float32).mean(2).astype(np.uint8)
                    from PIL import Image
                    Image.fromarray(T).save(f'{dizin}/{m}_{w}.jpg', quality=85)      # bos zemin karesi (gozle bakmak icin)
                    np.savez_compressed(f'{dizin}/{m}_{w}.npz', hud=HUD, kale=KALE, kule=kule, gri=gri, bilgi=json.dumps(dict(I=I, R=R, kuleler=r, sid=sid)))
                    print(m, w, 'tamam', flush=True); break
                  except Exception as e:
                    print(m, w, 'HATA', str(e).split('\n')[0][:150], flush=True)
                    if ctx:
                        try: ctx.close()
                        except Exception: pass
                    ctx = None
            if ctx: ctx.close()
        br.close()

# ------------------------------------------------------------------ sec
def yukle(f):
    z = np.load(f); B = json.loads(str(z['bilgi'])); I, R = B['I'], B['R']
    hx, hy = I['halka'][0] - R['x'], I['halka'][1] - R['y']
    if I['cubuk']:
        c0, c1, c2, c3 = I['cubuk']; cub = (min(c0 - R['x'], -26), c1 - 50 - R['y'], max(c2 - R['x'], 26), c3 - R['y'])
    else: cub = (-45, -170, 45, -110)
    g = R['govde']; gw = g[2] - g[0]; gh = g[3] - g[1]
    govde = (g[0] + .2 * gw, g[1] + .08 * gh, g[2] - .2 * gw, min(g[3], hy + 5))      # resmin saydam payi disinda
    E = Ekran(dict(z=I['z'], vx=I['vx'], vy=I['vy'], ox=I['ox'], oy=I['oy'], hud=z['hud'], kale=z['kale'], kule=z['kule'], kuleler=B['kuleler'],
                   plaka=I['plaka'], yollar=I['yollar'], govde=govde, cubuk=cub, halka=(hx, hy)))
    E.gri = z['gri']; E.simdi = (R['x'], R['y']); E.kale_k = R['mouth']
    return E

def agiz(E):
    """kopru agzi (dunya): kale gorselinde (0,129, 0,920); kopru ayagi (0,115, 0,915) kale konumu"""
    x, y, G = E.kale_k
    return np.array((x + .014 * G, y + .005 * G))

def ceza(E, P):
    b = E.kutu(P, (-HALKA_RX, E.halka[1] - HALKA_RY - 40, HALKA_RX, E.halka[1] + HALKA_RY))
    m = E.gri[max(0, int(b[1])):max(0, int(b[3])) + 1, max(0, int(b[0])):max(0, int(b[2])) + 1]
    return float(m.std()) if m.size else 60.0

def sec(dizin, m, koru=False):
    E = [yukle(f'{dizin}/{m}_{w}.npz') for w, _ in EKRANLAR if os.path.exists(f'{dizin}/{m}_{w}.npz')]
    if len(E) < len(EKRANLAR): return dict(durum='olculemedi', ekran=len(E))
    simdi = E[1].simdi; eski = {f'{e.W}': e.kusurlar(np.array(simdi)) for e in E}; eski = {k: v for k, v in eski.items() if v}
    if koru and not eski: return dict(durum='korundu', x=round(simdi[0]), y=round(simdi[1]))
    M = agiz(E[1]); aday = []
    for dx in range(-700, 301, 10):
        for dy in range(-300, 501, 10):
            aday.append((math.hypot(dx, dy), M[0] + dx, M[1] + dy))
    aday.sort(); en = None; sayac = 0
    for d, x, y in aday:
        if en and d > en[0]: break
        P = np.array((x, y))
        if any(e.kusurlar(P) for e in E): continue
        s = ceza(E[1], P); c = d + 6 * max(0.0, s - 24)
        if en is None or c < en[0]: en = (c, x, y, d, s)
        sayac += 1
        if sayac > 500: break
    if not en: return dict(durum='uygun yer yok', eski=eski, x=round(simdi[0]), y=round(simdi[1]))
    return dict(durum='secildi', x=round(en[1]), y=round(en[2]), uzaklik=round(en[3]), eski_x=round(simdi[0]), eski_y=round(simdi[1]), eski_kusur=eski)

def main(a):
    if a[0] == 'topla': return topla(a[1], a[2:])
    dizin = a[1]; yaz = a[a.index('--yaz') + 1] if '--yaz' in a else None
    haritalar = sorted({os.path.basename(f).rsplit('_', 1)[0] for f in glob.glob(f'{dizin}/*.npz')})
    MAIN = 'h01d h01t h02t h03t h04t h08t h02d h05d h10t h10d h99t h04d h12t h13t'.split()    # main'deki haritalar: yalniz bozuksa degisir
    T = json.load(open(yaz)) if yaz and os.path.exists(yaz) else {}
    for m in haritalar:
        T[m] = r = sec(dizin, m, koru=m in MAIN)
        print(m, r['durum'], r.get('x'), r.get('y'), 'eski kusur:' if r.get('eski_kusur') else '', str(r.get('eski_kusur') or r.get('eski') or '')[:200], flush=True)
    if yaz: json.dump(T, open(yaz, 'w'), indent=1, sort_keys=True)

if __name__ == '__main__': main(sys.argv[1:])
