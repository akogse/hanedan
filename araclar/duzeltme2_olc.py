# N265: duzeltme paketi 2: B+ (0,8, genis_resim kapisi) ile sekiz duzeltme haritasi x 3 ekran: mevcut yuvalar / duzeltme paketi 1 yuvalari
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e_paketi_uret as E, bplus_model as M
K = 0.5333; KOK = E.KOK; D = os.path.join(KOK, 'notlar', 'inceleme', 'duzeltme_paketi_1')
HARITA = {'h09': 'stage9_tam', 'h11': 'stage11_tam', 's6d': 'stage6_donus', 's7': 'stage7_tam', 's16t': 'stage16_tam', 'h14d_v2': 'stage14_donus', 'h12t_v1': 'stage12_tam', 'h08t_v1': 'stage8_tam'}
KALE_PX = {'h14d_v2': (1130, 640), 'h12t_v1': (150, 730), 'h08t_v1': (378, 709)}   # bekleyen v1/v2 resimlerinde kale girisi (1536 px, gozle); digerleri TABLO castle
TB_YENI = dict(sw=1536.0, sh=1024.0, ex=192.0, ey=128.0, eyb=None)   # bekleyen v1/v2 resimleri: 21:9 tuval (ex 192, ey 128) olarak baglanacak
def w(p): return (p[0] / K - 288, p[1] / K - 432)
def yuvalar(ad, yer=None):
    o = json.load(open(os.path.join(D, ad if yer is None else yer, 'oneri.json'), encoding='utf-8')); return [w(q['xy']) for q in o['kalan']] + [w(q) for q in o['yeni']]
def oku(T, key, spots, gx):
    return M.tum(T, 'harita_' + key, spots=spots, alan=(min(q[1] for q in spots) - 275, max(q[1] for q in spots) + 100), gx=gx)
if __name__ == '__main__':
    T = E.tablo(); out = {}
    for ad, key in HARITA.items():
        gx = 397 if ad in KALE_PX else json.load(open(os.path.join(KOK, 'notlar/inceleme/e_paketi', key, 'genislesme.json'), encoding='utf-8'))['yan_dunya_birimi']
        tbo = TB_YENI if ad in KALE_PX else None
        cs = w(KALE_PX[ad]) if ad in KALE_PX else None
        eski = M.tum(T, 'harita_' + key, castle=cs, gx=gx, tb=tbo); yeni = M.tum(T, 'harita_' + key, spots=yuvalar(ad), castle=cs, alan=(min(q[1] for q in yuvalar(ad)) - 275, max(q[1] for q in yuvalar(ad)) + 100), gx=gx, tb=tbo)
        out[ad] = dict(key=key, gx=gx, eski=eski, yeni=yeni)
        print(ad, key, 'gx', gx)
        for s in eski: print('   ', s, 'mevcut bad', eski[s]['bad'], 'm3', eski[s]['m3px'], 'span/band', eski[s]['span'], eski[s]['band'], '| paket1 bad', yeni[s]['bad'], 'm3', yeni[s]['m3px'], 'span/band', yeni[s]['span'], yeni[s]['band'], 'z', yeni[s]['z0'])
    json.dump(out, open(os.path.join(KOK, 'notlar/inceleme/duzeltme_paketi_2_hesap.json'), 'w', encoding='utf-8'), indent=1)
