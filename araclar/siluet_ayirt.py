"""N180 (ANAYASA §0b-2 'siluet'): düşman ve kahraman siluetinin küçük ekranda AYIRT EDİLEBİLİRLİĞİ (kule_ayirt.py kalıbı).
Her düşman türü / kahraman savaşta aynı noktaya konur (durdurulmuş), fon farkından maske alınır; alt-orta hizalı tuvalde ikili SSIM, siluet IoU ve
renk (ton-doygunluk) histogram kesişimi. Üçü de eşiği aşan çift AYIRT EDİLEMEZ; ekrandaki piksel yüksekliği eşiğin altındaysa KÜÇÜK sayılır.
Kullanım: python -E araclar/siluet_ayirt.py [boy,boy..] [--yaz klasor]   (varsayılan 932x430,667x375; chrome + playwright; oyun kodunu değiştirmez)
Sonuç: notlar/inceleme/matris_olc.json['siluet'] (durum_matrisi.py G 'siluet' hücreleri bu kaydı arar). Çıkış 1: ayırt edilemeyen çift ya da küçük varlık var."""
import functools, json, os, sys, threading
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kule_ayirt as KA
import matris_olc as MO
from playwright.sync_api import sync_playwright
KOK = KA.KOK
E_YUK = {'dusman': 36, 'kahraman': 56}

LISTE = """() => { const b = window.__game.scene.getScene('Battle'); return { dusman: Object.keys(Te).filter(k => !Te[k].boss || true), kahraman: Object.keys(he) } }"""
KUR = """async () => { const g = window.__game, b = g.scene.getScene('Battle'); b.paused = true; b.enemies.forEach(e => e.view && e.view.setVisible(false));
  if (b.hero && b.hero.view) b.hero.view.setVisible(false);
  const c = b.cameras.main; c.setZoom(b.acilisZoom || c.zoom); c.centerOn(b.stage.castle.x - 600, b.stage.castle.y); c.preRender(); return true }"""
KOY = """async ([tur, id]) => { const g = window.__game, b = g.scene.getScene('Battle'), wv = b.cameras.main.worldView, k = g.scale.width / wv.width;
  const x = wv.centerX, y = wv.centerY + 40; let o, view;
  if (tur === 'dusman') { o = b.spawnEnemy(id, 0, undefined, 0, 1, true); o.x = x; o.y = y; view = o.view; view.setPosition(x, y); view.setAlpha(1); }
  else { o = new Ms(b, he[id], Ne(0), x, y); view = o.view || o.sprite || o.img; view.setPosition && view.setPosition(x, y); }
  window.__son = { o, tur };
  await new Promise(r => setTimeout(r, 700));
  if (tur === 'dusman') { o.x = x; o.y = y; view.setPosition(x, y); view.setAlpha(1); await new Promise(r => setTimeout(r, 200)); }
  const r = view.getBounds(); return { kutu: [(r.x - wv.x) * k, (r.y - wv.y) * k, r.width * k, r.height * k], W: g.scale.width } }"""
KALDIR = """() => { const s = window.__son; if (!s) return; const b = window.__game.scene.getScene('Battle'); const v = s.o.view || s.o.sprite || s.o.img;
  if (s.tur === 'dusman') { b.enemies = b.enemies.filter(e => e !== s.o); } v && v.destroy && v.destroy(); window.__son = null; }"""

def olc(boy, yaz):
    sonuc = {}; cw, ch = map(int, boy.split('x'))
    def calis(pg, hata):
        pg.evaluate(MO.BATTLE, 32); pg.wait_for_function(MO.HAZIR, timeout=60000); pg.wait_for_timeout(3000)
        pg.evaluate(KUR); ls = pg.evaluate(LISTE); cv = pg.locator('canvas').first
        yol = os.path.join(KOK, 'notlar', 'inceleme', 'kural_denetimi', '_s.png'); os.makedirs(os.path.dirname(yol), exist_ok=True)
        for tur in ('dusman', 'kahraman'):
            ks = {}; yuk = {}
            for id in ls[tur]:
                try:
                    cv.screenshot(path=yol); bg = np.asarray(Image.open(yol).convert('RGB'))
                    r = pg.evaluate(KOY, [tur, id]); pg.wait_for_timeout(300)
                    cv.screenshot(path=yol); img = np.asarray(Image.open(yol).convert('RGB'))
                    h_ = KA.hazir(img, bg, [v * img.shape[1] / r['W'] for v in r['kutu']], 160)
                    if h_: ks[id] = h_; yuk[id] = h_[2][0]
                    else: sonuc[f'{tur}:{id}'] = {'bulgu': ['olculemedi']}
                except Exception as e: sonuc[f'{tur}:{id}'] = {'bulgu': ['olculemedi:' + str(e)[:60]]}
                try: pg.evaluate(KALDIR)
                except Exception: pass
            ts = sorted(ks); en_benzer = {t: (0.0, '') for t in ts}; kotu = collections_set()
            for i, a in enumerate(ts):
                for b_ in ts[i + 1:]:
                    (ia, ma, _), (ib, mb, _) = ks[a], ks[b_]
                    u = (ma | mb).sum(); iou = float((ma & mb).sum() / max(u, 1))
                    ss = KA.ssim(ia * (ma | mb)[..., None], ib * (ma | mb)[..., None]); renk = float(np.minimum(KA.hs(ia, ma), KA.hs(ib, mb)).sum())
                    skor = min(ss / KA.E_SSIM, iou / KA.E_IOU, renk / KA.E_RENK)
                    for x, y in ((a, b_), (b_, a)):
                        if skor > en_benzer[x][0]: en_benzer[x] = (skor, y)
                    if ss > KA.E_SSIM and iou > KA.E_IOU and renk > KA.E_RENK: kotu.add(a); kotu.add(b_)
            for t in ts:
                bulgu = []
                if yuk[t] < E_YUK[tur]: bulgu.append(f'kucuk:{yuk[t]}px')
                if t in kotu: bulgu.append(f'ayirt_edilemez:{en_benzer[t][1]}')
                sonuc[f'{tur}:{t}'] = {'yuk_px': int(yuk[t]), 'en_benzer': en_benzer[t][1], 'benzerlik': round(en_benzer[t][0], 2), 'bulgu': bulgu}
            print(boy, tur, len(ks), 'ölçüldü; bulgulu', sum(1 for t in ts if sonuc[f'{tur}:{t}']['bulgu']), flush=True)
            if yaz and ts:
                os.makedirs(yaz, exist_ok=True); S = 160; sh = Image.new('RGB', (S * len(ts), S))
                for n, t in enumerate(ts): sh.paste(Image.fromarray(ks[t][0].astype(np.uint8)), (n * S, 0))
                sh.save(os.path.join(yaz, f'siluet_{tur}_{boy}.png'))
        os.path.exists(yol) and os.remove(yol)
    MO.oturum((cw, ch), calis)
    return sonuc

def collections_set(): return set()

if __name__ == '__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    yaz = sys.argv[sys.argv.index('--yaz') + 1] if '--yaz' in sys.argv else None
    if yaz: a = [x for x in a if x != yaz]
    boylar = (a[0] if a else '932x430,667x375').split(','); hepsi = {}
    for boy in boylar:
        for k, v in olc(boy, yaz).items(): hepsi[f'{k}@{boy}'] = v
    MO.yaz('siluet', hepsi)
    kotu = {k: v['bulgu'] for k, v in hepsi.items() if v['bulgu']}
    print(f'siluet: {len(hepsi)} ölçüm, bulgulu {len(kotu)}'); [print(' ', k, v) for k, v in sorted(kotu.items())[:25]]
    sys.exit(1 if kotu else 0)
