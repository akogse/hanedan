# N209: resim TUVAL kipleri (dunya <-> resim donusumu). Ortak kucuk modul; harita_baglama / harita_denetim / resim_olc_hepsi kullanir.
#   '3x2'  (varsayilan, ESKI): resim = 2304x1536 birimlik tablo; dunya x 0..2304, y -240..1296; 1536x1024 resimde 1,5 birim/px
#                              dunya = (rx*1.5, ry*1.5 - 240)
#   '21x9' (YENI krokiler): 1536x1024 (yine 3:2 PIKSEL orani) tuval 2880x1920 birimi kapsar: dunya x -288..2592, y -432..1488; 0,5333 px/birim
#                              resim_x=(x+288)*0.5333, resim_y=(y+432)*0.5333; orta bant dunya x 0..2304 = px 153,6..1382,4 (%80).
#                              Orta bant disi = yalniz manzara: TABLO ex (mantiksal px, her yana) = 288/1,5 = 192; dikey pay ey = 192/1,5 = 128 (ust ve alt; oyunda ey HENUZ yok).
# Resim hangi piksel boyutunda gelirse gelsin donusum oransaldir (W = resim genisligi).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

class Tuval:
    def __init__(s, ad, x0, y0, w, h):
        s.ad, s.x0, s.y0, s.w, s.h = ad, x0, y0, w, h          # dunya dikdortgeni (birim)
    def birim_px(s, W=1536): return W / s.w                       # px / birim
    def px(s, x, y, W=1536): f = W / s.w; return (x - s.x0) * f, (y - s.y0) * f
    def dunya(s, rx, ry, W=1536): f = s.w / W; return rx * f + s.x0, ry * f + s.y0
    def orta_bant_px(s, W=1536): return (0 - s.x0) * W / s.w, (2304 - s.x0) * W / s.w
    @property
    def ex(s): return int(round(-s.x0 / 1.5))                     # TABLO.ex (mantiksal px, her yana); 3x2 = 0
    @property
    def ey(s): return int(round((-240 - s.y0) / 1.5))             # dikey pay (mantiksal px, ust ve alt)
    @property
    def oran(s): return s.w / s.h

T32 = Tuval('3x2', 0, -240, 2304, 1536)
T219 = Tuval('21x9', -288, -432, 2880, 1920)
KIPLER = {'3x2': T32, '3:2': T32, '21x9': T219, '21:9': T219}

def al(ad):
    if isinstance(ad, Tuval): return ad
    if ad is None: return T32
    try: return KIPLER[str(ad).lower()]
    except KeyError: raise SystemExit('bilinmeyen tuval kipi %r (3x2 | 21x9)' % ad)

def arg_tuval(argv=None):
    """CLI: --tuval 21x9 / --tuval=21x9 (yoksa 3x2)"""
    a = list(argv if argv is not None else sys.argv[1:])
    for i, x in enumerate(a):
        if x == '--tuval' and i + 1 < len(a): return al(a[i + 1])
        if x.startswith('--tuval='): return al(x.split('=', 1)[1])
    return T32

def dusur(a):
    """argv'den --tuval ve degerini cikarir (konumsal arguman ayrimi icin)"""
    out, atla = [], False
    for i, x in enumerate(a):
        if atla: atla = False; continue
        if x == '--tuval': atla = True; continue
        if x.startswith('--tuval='): continue
        out.append(x)
    return out

if __name__ == '__main__':
    for T in (T32, T219):
        print(T.ad, 'birim_px', round(T.birim_px(), 4), 'ex', T.ex, 'ey', T.ey, 'orta bant px', tuple(round(v, 1) for v in T.orta_bant_px()),
              'dunya(0,0)', T.dunya(0, 0), 'dunya(1536,1024)', T.dunya(1536, 1024))
        for p in ((100, 200), (768, 512)):
            q = T.dunya(*p); r = T.px(*q); assert abs(r[0] - p[0]) < 1e-6 and abs(r[1] - p[1]) < 1e-6
    d = T219.dunya(153.6, 102.4); assert abs(d[0]) < 1e-6 and abs(d[1] + 240) < 1e-6, d      # 21:9 orta bant sol-ust = eski tablo (0,-240)
    print('tuval: TAMAM')
