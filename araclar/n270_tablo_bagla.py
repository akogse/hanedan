# N270: avlu.json + isik.json -> TABLO.avlu / kaleHava / kaleTint / kaleIsik (oyun.js). Kullanim: python araclar/n270_tablo_bagla.py [harita,...]  (bos = tum avlu_var haritalar; zaten avlu'lu olanlar atlanir)
import json, os, re, sys, glob
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(KOK, 'kaynak', 'oyun.js'); s = open(P, encoding='utf-8').read()
SEC = sys.argv[1].split(',') if len(sys.argv) > 1 else None
YENILE = '--yenile' in sys.argv   # varolan avlu/kaleIsik satirlarini yeniden yaz
SEC = [x for x in (SEC or []) if not x.startswith('--')] or None
r1 = lambda v: round(v, 1)
HAVA = {'kale_buyuk': 'null', 'kale_buyuk_gece': '"gece"', 'kale_buyuk_kis': '"kis"', 'kale_buyuk_firtina': '"firtina"'}
yapilan = []
for f in sorted(glob.glob(os.path.join(KOK, 'notlar/inceleme/n270/*/avlu.json'))):
    j = json.load(open(f, encoding='utf-8')); ad = j['harita']
    if SEC and ad not in SEC: continue
    acik = not j.get('avlu_var')   # acik meydan: yalniz isik (kale yeri degismez)
    key = 'harita_' + ad
    m = re.search(r'(?m)^  ' + key + r': \{\n', s)
    if not m: print('TABLO yok', key); continue
    e = s.index('\n  },\n', m.end()) if '\n  },\n' in s[m.end():] else None
    blok = s[m.end():e]
    if ('    avlu:' in blok or '    kaleIsik:' in blok) and not YENILE: print('zaten', key); continue
    if YENILE: blok = re.sub(r'    avlu: \{[^\n]*\n', '', blok); blok = re.sub(r'    kaleIsik: [^\n]*\n', '', blok)
    if acik: iw = 574; G = 0
    else:
        iw = j['avlu_ic_genislik_dunya']; ko = (j.get('kale_oneri_olcum') or {}).get('kale_oneri')
        G = int(ko['G']) if ko else int(max(250, min(560, round(0.85 * iw / 0.95))))
    if not acik:
      o = j['oneri']; k = j['kapi']; mk = j['on_sur_maske']
      img = os.path.basename(mk['dosya'])[:-5]
    if not acik:
        pl = j['avlu_poligon_dunya']; A = cx = cy = 0
        for i in range(len(pl)):
            x0, y0 = pl[i]; x1, y1 = pl[(i + 1) % len(pl)]; c = x0 * y1 - x1 * y0; A += c; cx += (x0 + x1) * c; cy += (y0 + y1) * c
        A /= 2; cx /= 6 * A; cy /= 6 * A   # N273: kale ayak izi avlu poligonunun merkezine (dx,dy); KF=(0.115,0.915)
        DX = int(max(-250, min(250, cx - (o['ankraj_dunya'][0] + 0.385 * G)))); DY = int(max(-200, min(200, cy - (o['ankraj_dunya'][1] - 0.115 * G))))
    av = '' if acik else '    avlu: { dx: %d, dy: %d, ankraj: { x: %s, y: %s }, kale: %d, kapi: { x: %s, y: %s, gen: %s }, yol: [{ x: %s, y: %s }], poli: %s, onsur: { img: "%s", x: %s, y: %s, w: %s, h: %s } },\n' % (
        DX, DY, r1(o['ankraj_dunya'][0]), r1(o['ankraj_dunya'][1]), G, r1(k['merkez_dunya'][0]), r1(k['merkez_dunya'][1]), r1(k.get('genislik_dunya', 48)), r1(k['dis_nokta_dunya'][0]), r1(k['dis_nokta_dunya'][1]),
        json.dumps([[r1(x), r1(y)] for x, y in j['avlu_poligon_dunya']]), img, r1(mk['dunya_x']), r1(mk['dunya_y']), r1(mk['dunya_w']), r1(mk['dunya_h']))
    ip = os.path.join(os.path.dirname(f), 'isik.json'); ex = ''
    if os.path.exists(ip):
        ij = json.load(open(ip, encoding='utf-8')); v = ij['isik_sinifi']['kale_varyanti_onerisi']; tint = ij['oneri_sinif_varyanti']['kaleTint']; oo = ij['oneri']
        doy = max(-0.4, min(0.5, (oo.get('doygunluk_carpani', 1) - 1) * 0.7)); kon = max(-0.3, min(0.2, (oo.get('kontrast_carpani', 1) - 1) * 0.3))
        blok2 = re.sub(r'    kaleHava: [^\n]*\n', '', blok); blok2 = re.sub(r'    kaleTint: [^\n]*\n', '', blok2)
        ex = '    kaleHava: %s,\n    kaleTint: %s,\n    kaleIsik: { doy: %.2f, kontrast: %.2f },\n' % (HAVA[v], tint, doy, kon)
        blok = blok2
    # img satirindan sonra ekle
    im = re.search(r'    img: "[^"]+",\n', blok)
    blok = blok[:im.end()] + av + ex + blok[im.end():]
    s = s[:m.end()] + blok + s[e:]
    yapilan.append((ad, G))
open(P, 'w', encoding='utf-8').write(s); print(yapilan)
