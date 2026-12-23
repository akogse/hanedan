# N265 duzeltme paketi 2: B+ (0,8 + E genisletme) ile madde 1/3 sonucu: sadece KALAN yuvalar duzeltilir; birlesik ZIP (duzeltme + genisletme tek istem)
# python -X utf8 -E araclar/duzeltme2_uret.py
import sys, os, json, cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e_paketi_uret as E, duzeltme2_olc as D2, duzeltme2_min as MN
from PIL import Image
KOK = E.KOK; O2 = os.path.join(KOK, 'notlar', 'inceleme', 'duzeltme_paketi_2'); TB_YENI = dict(img='_yeni', sw=1536.0, sh=1024.0, ex=192.0, ey=128.0, eyb=None, vOy=None, t='')
def isaretle(png, eski_yeni, kal, cikis):
    im = cv2.cvtColor(np.asarray(Image.open(png).convert('RGB').resize((1536, 1024))), cv2.COLOR_RGB2BGR)
    for e, y in eski_yeni:
        x, yy = int(e[0]), int(e[1]); cv2.line(im, (x - 48, yy - 28), (x + 48, yy + 28), (0, 0, 255), 8); cv2.line(im, (x - 48, yy + 28), (x + 48, yy - 28), (0, 0, 255), 8)
        if y: cv2.ellipse(im, (int(y[0]), int(y[1])), (60, 33), 0, 0, 360, (0, 255, 0), 6); cv2.arrowedLine(im, (x, yy), (int(y[0]), int(y[1])), (0, 215, 255), 4, tipLength=0.04)
    cv2.imwrite(cikis, im)
def main():
    T = E.tablo(); VID = E.video_anahtarlari(); sonuc = {}
    # 1) B+ ile duzeltme gereken: h09, s7 (844x390 yuva 1,2 kafa ust cubuga giriyor)
    for ad, key, png, yeni_ad in (('h09', 'stage9_tam', os.path.join(D2.D, 'h09', 'orijinal.png'), 'h09'), ('s7', 'stage7_tam', os.path.join(D2.D, 's7', 'orijinal.png'), 's7')):
        P, Pn, log, r1 = MN.calistir(ad, key, 397)
        if ad == 's7':   # yuva 1 yer bulunamadi: kaldir, yuva 2 asagi
            Pn = P[2:]; log = [(1, [842, 194], None), (2, [993, 193], None)]
        d = os.path.join(O2, ad); os.makedirs(d, exist_ok=True); eski_yeni = [(l[1], l[2]) for l in log]
        isaretle(png, eski_yeni, [], os.path.join(d, ad + '_duzeltme_isaretli.png')); Image.open(os.path.join(d, ad + '_duzeltme_isaretli.png')).resize((1300, 867)).save(os.path.join(d, ad + '_duzeltme_isaretli.jpg'), quality=72)
        yeni_liste = [[round(q[0]), round(q[1])] for q in Pn]
        info = dict(harita=ad, karar='DUZELTME GEREKLI (B+ 0,8 + E): 844x390 acilista yuva 1 ve 2 kafasi ust cubuga girer', hareket=[dict(no=l[0], eski=l[1], yeni=l[2]) for l in log], yuvalar_eski_yeni=[[l[1], l[2]] for l in log], yuva_sayisi=len(Pn),
                    b_plus_sonuc_sonra={s: dict(bad=v['bad'], m3=v['m3px'], z=v['z0']) for s, v in r1.items()}, kural='yalniz kalan yuvalar; SERT mesafe yeni-vs-komsu, yola >=72 px')
        info['kaldirilacak_nesne'] = {'h09': 'Yeni yerler (480,257) ve (1226,259) mezar tasi/toprak yiginina yakin: ustteki tek tek mezar taslari kaldirilsin, duz zemin olsun.', 's7': 'Yeni plaka yok: (842,194) ve (993,193) plakalari KALDIRILIR (yerleri dogal zemin olsun); yuva sayisi 9 (N227 alt siniri).'}[ad]
        json.dump(info, open(os.path.join(d, 'oneri.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        ek_istem = f"DUZELTME KURALI (TEK, bu haritada): yalniz asagidaki yuvalar degisir, geri kalan her sey ayni. " + '; '.join(f"yuva {l[0]}: {l[1]} -> {l[2] if l[2] else 'KALDIR (yeri dogal zemin)'}" for l in log) + f". Yeni plaka yeri: {info['kaldirilacak_nesne']} Plaka resmi: mevcut plakalarla ayni boyut ve stil. Isaretli resim: 5_duzeltme_isaretli.png (kirmizi X = kaldir, yesil halka = yeni yer).\n\nSONRA GENISLETME: duzeltilmis resmi (orta alan) yeni tuvale yerlestirip yan kenarlari asagidaki istemle genislet. Orta alan duzeltmeden sonraki haliyle pikselpiksel ayni kalir.\n\n"
        E.uret(T, VID, 'harita_' + key, adx=ad, ek={'5_duzeltme_isaretli.png': os.path.join(d, ad + '_duzeltme_isaretli.png')}, ek_istem=ek_istem, zipad=ad + '_e_duzeltme')
        sonuc[ad] = info
    # 2) bekleyen v1/v2 resimleri: B+ ile duzeltme GEREKMEZ -> standart E ZIP (bekleyen resimden)
    B = os.path.join(KOK, 'notlar/inceleme/paket11/gelen/bekleyen')
    for ad, f in (('h14d_v2', 'harita14_donus_v2.png'), ('h12t_v1', 'harita12_tam_v1.png'), ('h08t_v1', 'harita08_tam_v1.png')):
        E.uret(T, VID, 'harita_x', src=os.path.join(B, f), tbo=dict(TB_YENI, img=ad), adx=ad, zipad=ad + '_e')
    return sonuc
if __name__ == '__main__': main()
