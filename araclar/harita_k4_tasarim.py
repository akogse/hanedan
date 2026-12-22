# Kroki-kolu (kol-harita) tasarım tanımları: python -X utf8 -E araclar/harita_k4_tasarim.py s10 [s15 ...]  -> araclar/harita_tasarim/s<N>.json güncellenir (yuvalar silinir), sonra harita_paket.py ile üretilir.
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harita_k4_yol import *
ORMAN_UST = lambda r, y=(30, 70, 80, 50, 70, 80, 60): dict(ad='orman_ust', tip='poly', nokta=[[0, -240], [2304, -240], [2304, 30], [1700, 70], [1450, 80], [1200, 50], [900, 70], [500, 60], [200, 80], [0, 60]], renk=r, engel='plaka')
ORMAN_ALT = lambda r: dict(ad='orman_alt', tip='poly', nokta=[[0, 1010], [500, 1000], [1000, 1020], [1500, 1005], [1900, 1015], [2304, 1005], [2304, 1296], [0, 1296]], renk=r, engel='plaka')
TEPE_UST = dict(ad='kale_tepesi_dis_sur', tip='poly', nokta=[[1940, 208], [2304, 208], [2304, 737], [2020, 737], [1970, 540], [1940, 340]], renk=[110, 100, 105], engel='plaka')   # ankraj y=640
TEPE_ORTA = dict(ad='kale_tepesi_dis_sur', tip='poly', nokta=[[1960, 100], [2304, 100], [2304, 1005], [2000, 1005], [2030, 700], [1960, 420]], renk=[110, 100, 105], engel='plaka')   # ankraj y=760
def elips(ad, cx, cy, rx, ry, renk, engel='kacin'): return dict(ad=ad, tip='elips', nokta=[cx, cy, rx, ry], renk=renk, engel=engel)
def rect(ad, x0, y0, x1, y1, renk, engel='plaka'): return dict(ad=ad, tip='rect', nokta=[x0, y0, x1, y1], renk=renk, engel=engel)
def poly(ad, pts, renk, engel='plaka'): return dict(ad=ad, tip='poly', nokta=[list(p) for p in pts], renk=renk, engel=engel)

def s10():
    ana = ease_yol([(-100, 330), (470, 770), (1120, 235), (1640, 775)], 60) + [(1705, 765), (1765, 738), (1825, 695), (1880, 640)]
    k = indeks(ana, 930, 450)
    jx, jy = ana[k]
    bas = yol_noktalari([(-100, 935), (560, 935, 200), (jx - 40, jy + 130, 200), (jx, jy)], 115)
    arazi = [ORMAN_UST([40, 62, 40]), ORMAN_ALT([40, 62, 40]), TEPE_UST,
             elips('dev_kalintisi_basi', 1610, 185, 130, 75, [120, 120, 115]),
             elips('dev_ayak_cukuru', 1010, 830, 100, 60, [80, 84, 70])]
    return dict(n=10, ankraj=[1880, 640], ana=ana, arazi=arazi, k=k, bas=bas, tam_odak=[1480, 120, 1740, 250])

def uygula(d, sablon, konum, giris, arazi_en=None, yol_en=None, donus_yol_en=None, tohum=600, donus_odak=None, yuva_cv_min=None, ek=None):
    kollar = {'ana': [list(p) for p in d['ana']]}
    alan = dict(ankraj=list(d.get('ankraj', [1880, 760])), kollar=kollar, arazi=d['arazi'], sablon=sablon, kale_konum=konum, giris=giris, yuva_deneme=tohum)
    if arazi_en: alan['arazi_en'] = arazi_en
    if yol_en: alan['yol_en'] = yol_en
    if yuva_cv_min: alan['yuva_cv_min'] = yuva_cv_min
    jx, jy = d['ana'][d['k']]
    tam = dict(odak=d['tam_odak']); don = dict(odak=donus_odak or d['tam_odak'], kollar_ek={d.get('ad', 'yan'): dict(bas=[list(p) for p in d['bas']], katil=d['k'])}, yasak_daire=[[jx, jy, 252]])
    if donus_yol_en: don['yol_en'] = donus_yol_en
    alan['tam'] = tam; alan['donus'] = don
    if ek: alan.update(ek)
    yaz(d['n'], **alan)

def uygula_s10():
    d = s10()
    uygula(d, 'K', 'sag ust', 'tam: sol; donus: sol + sol-alt kose (yan kol)',
      arazi_en="an old stone-ruin valley of the forgotten giants and the temple of the Stone Sentinels: dark forest fills the top edge and the bottom edge; weathered winged gargoyle statues stand on tall plinths among broken pillars on the open valley floor; in the upper right, above the castle road, lies the colossal fallen head of a giant statue half-buried in the earth (calm ground around it, plates avoid it); in the low centre a huge footprint hollow. The road enters at the left edge at middle height and runs through the valley floor in one wide soft S: down to the low ground at the lower left, up the long slope to a ridge in the upper middle, down again to the low ground at the lower right and up the last rise to the castle courtyard: ONE continuous road, no junctions, no crossings; the open ground in the road's bends is calm ground where the tower plates go. Right third: the castle's rise and courtyard.",
      yol_en="ONE road arm enters from outside the picture at the LEFT edge (middle height), sweeps in one wide soft S through the valley floor (down to the lower left, up to a ridge in the upper middle, down to the lower right) and rises to the courtyard on the upper right; no junctions, no forks, no crossings",
      donus_yol_en="TWO road arms: the main S road enters at the LEFT edge (middle height) as before; a second arm enters at the LOWER-LEFT corner, runs east along the bottom of the valley, curves up the slope and joins the main road on its long rise in a soft Y; both continue as one road down to the castle; no crossings")
if __name__ == '__main__':
    for a in sys.argv[1:]: globals()['uygula_' + a]()
