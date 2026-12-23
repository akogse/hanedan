# N280: yuva yerlesimi icin OYUNCU GOZU verisi: yol kapsama isi haritasi, yuva basina kapsama, gereksiz/eksik yuva adaylari.
# Kullanim: python -X utf8 -E araclar/n280_kapsama.py [anahtar ...]   (bos = TABLO'nun hepsi; 'kroki:s9_donus' = harita_paket kroki spec'i)
# Cikti: notlar/inceleme/n280/veri/<harita>.json + notlar/inceleme/n280/veri.md
# Menzil: okcu SEV.1 (oyun.js oe); elips |dx|,|dy*1.15| <= r (yuva_yarar ile ayni). Maden yuvalari (TABLO mines) sayilmaz.
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yuva_yarar as Y, harita_denetim as HD
KOK = HD.KOK; HAT = Y.HAT; CIKTI = os.path.join(KOK, 'notlar', 'inceleme', 'n280')
KORUMASIZ_MIN = 150.0      # birim: kapsama 0 olan ardisik yol parcasi bu uzunluktan buyukse 'korumasiz'
DUSUK_KAPSAMA = 6.0       # % : yuva okcu1 kapsama bunun altinda (ve tek-kapsama <%TEK) -> gereksiz aday
TEK = 1.5                  # % : yalniz bu yuvanin kapsadigi yol (cikarsa kaybolan) bunun altindaysa 'yerine baskasi var'
ORTUSME = 0.97             # yuvanin kapsadigi hucrelerin baska yuvalarca da kapsanan orani -> gereksiz aday
YOL_UZAK = 300.0           # yola menzil-elips uzakligi bunu asarsa 'yol disi/cikmaz'
KAPI_ONU = 350.0           # yol sonu (kale kapisi) onu: bu uzunlukta kapsama <=1 ise eksik aday
def d_kroki(ad):
    import harita_paket as HP, re
    m = re.match(r's(\d+)_(tam|donus)$', ad); h, tur = int(m.group(1)), m.group(2)
    S, V, kat = HP.spec_yukle(h, tur); yol = HP.yollar(S, V)
    ozel = bool(V.get('kollar') or V.get('kollar_ek')) and not S.get('yuva_birlesik')
    f = os.path.join(HP.TASARIM, f's{h}_donus_yuva.json' if tur == 'donus' and ozel else f's{h}_yuva.json')
    sp = [tuple(q) for q in json.load(open(f))] if os.path.exists(f) else []
    return dict(paths=[[(round(x), round(y)) for x, y in c[::12]] + [tuple(map(round, c[-1]))] for c in yol.values()], spots=sp, mines=[], ankraj=tuple(S['ankraj']), alan=[-100, 1300], tur=tur, no=h)
def kapsar(sx, sy, x, y, r): return (x - sx) ** 2 + ((y - sy) * HAT) ** 2 <= r * r
def analiz(d, mr, yasak=()):
    r = mr['archer'][0]; pts = Y.yol_noktalari(d, 8.0); mines = set(d.get('mines') or [])
    sp = [(i, s) for i, s in enumerate(d['spots']) if i not in mines]
    hucre = {}
    for x, y, pi in pts: hucre.setdefault(Y._hucre(x, y), (x, y))
    kap = {c: [i for i, (sx, sy) in sp if kapsar(sx, sy, x, y, r)] for c, (x, y) in hucre.items()}
    toplam = len(hucre); H = Y.HUCRE
    isi = [(round(x), round(y), len(kap[Y._hucre(x, y)])) for x, y, pi in pts]   # (a) yol boyunca 8 birim ornek, n = kapsayan yuva sayisi
    yuvalar = []   # (b)
    for i, (sx, sy) in sp:
        mine = {c for c, l in kap.items() if i in l}; tek = {c for c in mine if kap[c] == [i]}; diger = {c for c in mine if len(kap[c]) > 1}
        ort = {}
        for c in mine:
            for j in kap[c]:
                if j != i: ort[j] = ort.get(j, 0) + 1
        jm = max(ort, key=ort.get) if ort else None
        yuvalar.append(dict(no=i + 1, x=sx, y=sy, kapsama_pct=round(100 * len(mine) / toplam, 1), tek_kapsama_pct=round(100 * len(tek) / toplam, 1), ortusme_orani=round(len(diger) / max(1, len(mine)), 2),
                            en_ortusen_komsu=(jm + 1) if jm is not None else None, yola_uzaklik=round(Y.en_yakin_yol(pts, sx, sy)), yol_birim=len(mine) * H))
    gereksiz = []   # (c)
    for y_ in yuvalar:
        ned = []; yedek = y_['tek_kapsama_pct'] < TEK
        if y_['kapsama_pct'] < DUSUK_KAPSAMA and yedek: ned.append(f"dusuk kapsama %{y_['kapsama_pct']} (tek %{y_['tek_kapsama_pct']})")
        if y_['ortusme_orani'] >= ORTUSME and y_['kapsama_pct'] > 0 and yedek: ned.append(f"kapsama %{int(y_['ortusme_orani'] * 100)} baska yuvalarla ortusuyor (komsu {y_['en_ortusen_komsu']}, tek %{y_['tek_kapsama_pct']})")
        if y_['yola_uzaklik'] > YOL_UZAK: ned.append(f"yola {y_['yola_uzaklik']} birim: yol disi/cikmaz")
        if ned: gereksiz.append(dict(no=y_['no'], x=y_['x'], y=y_['y'], nedenler=ned, tek_kapsama_pct=y_['tek_kapsama_pct']))
    kor = []; cur = []   # korumasiz parcalar (ardisik n==0)
    def kapat():
        nonlocal cur
        if len(cur) * 8 >= KORUMASIZ_MIN: kor.append(dict(x0=cur[0][0], y0=cur[0][1], x1=cur[-1][0], y1=cur[-1][1], uzunluk=len(cur) * 8, orta=cur[len(cur) // 2]))
        cur = []
    for k, (x, y, n) in enumerate(isi):
        if n == 0 and (not cur or math.hypot(x - cur[-1][0], y - cur[-1][1]) < 40): cur.append((x, y))
        else:
            kapat()
            if n == 0: cur.append((x, y))
    kapat()
    hedef = [dict(tur='korumasiz', x=k['orta'][0], y=k['orta'][1], uzunluk=k['uzunluk']) for k in kor]   # (d)
    for p in d['paths']:
        c = Y.TY.catmull(p) if len(p) > 3 else p; son = c[-1]; yak = [(x, y, n) for x, y, n in isi if math.hypot(x - son[0], y - son[1]) <= KAPI_ONU]
        if yak and sum(n for *_, n in yak) / len(yak) < 1.0: hedef.append(dict(tur='kapi_onu_zayif', x=round(son[0]), y=round(son[1]), uzunluk=KAPI_ONU))
    for x, y, t in Y.kavsak_donemec(d):
        n = len(kap.get(Y._hucre(x, y), []))
        if n <= 1: hedef.append(dict(tur=t + '_az_kapsamli', x=x, y=y, uzunluk=0, n=n))
    ymin, ymax = (d.get('alan') or [-100, 1300]); ymin = max(ymin, 29); ymax = min(ymax, 1296)
    eksik = []
    for h in hedef:
        en = None
        for x in range(115, 2304 - 114, 12):
            for y in range(int(ymin) + 29, int(ymax) - 77, 12):
                if not kapsar(x, y, h['x'], h['y'], r): continue
                if any(math.sqrt(((x - qx) / (Y.PLAKA_W + Y.PAY)) ** 2 + ((y - qy) / (Y.PLAKA_H + Y.PAY)) ** 2) < 1.0 for _, (qx, qy) in sp): continue
                if Y.en_yakin_yol(pts, x, y) < 110: continue
                if any(math.hypot(x - q[0], y + 24 - q[1]) < q[2] for q in yasak): continue
                if d.get('ankraj') and math.hypot(x - d['ankraj'][0], y - d['ankraj'][1]) < 220: continue
                yeni = sum(1 for c, l in kap.items() if not l and kapsar(x, y, hucre[c][0], hucre[c][1], r))
                if en is None or yeni > en[0]: en = (yeni, x, y)
        eksik.append(dict(h, bos_zemin_var=en is not None, aday=dict(x=en[1], y=en[2], yeni_hucre_kapsama=en[0], yeni_birim=en[0] * H) if en else None))
    ozet = dict(yuva=len(sp), kapsama_min=min((y_['kapsama_pct'] for y_ in yuvalar), default=0), kapsama_ort=round(sum(y_['kapsama_pct'] for y_ in yuvalar) / max(1, len(yuvalar)), 1), korumasiz_parca=len(kor), korumasiz_birim=sum(k['uzunluk'] for k in kor), gereksiz_aday=len(gereksiz), eksik_aday=len(eksik), eksik_bos_yok=sum(1 for e in eksik if not e['bos_zemin_var']), yol_birim=toplam * H, menzil=r)
    return dict(ozet=ozet, yuvalar=yuvalar, isi=isi[::3], korumasiz=kor, gereksiz_aday=gereksiz, eksik_aday=eksik)
def main():
    a = sys.argv[1:]; mr = Y.menziller(); dd = HD.veri(); os.makedirs(os.path.join(CIKTI, 'veri'), exist_ok=True)
    yas = json.load(open(os.path.join(KOK, 'araclar', 'tablo_yasak.json'), encoding='utf-8'))
    anahtar = sorted(a or list(dd), key=lambda k: (0 if any(f'stage{n}_' in k for n in (2, 3, 4)) else 1, k))
    mdf = os.path.join(CIKTI, 'veri.md'); satir = {}
    if os.path.exists(mdf):
        for l in open(mdf, encoding='utf-8'):
            if l.startswith('| ') and not l.startswith('| harita') and not l.startswith('|---'): satir[l.split('|')[1].strip()] = l.rstrip('\n')
    for k in anahtar:
        try:
            d = d_kroki(k.split(':', 1)[1]) if k.startswith('kroki:') else dd[k]
            r = analiz(d, mr, yas.get(k, []))
            json.dump(dict(harita=k, **r), open(os.path.join(CIKTI, 'veri', k.replace(':', '_') + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
            o = r['ozet']; satir[k] = f"| {k} | {o['yuva']} | %{o['kapsama_min']} / %{o['kapsama_ort']} | {o['korumasiz_parca']} ({o['korumasiz_birim']} br) | {o['gereksiz_aday']} | {o['eksik_aday']} ({o['eksik_bos_yok']} bos zemin yok) |"
            print(satir[k], flush=True)
        except Exception as e: print(k, 'HATA', repr(e)[:150])
    L = ['# N280 veri ozeti (otomatik: araclar/n280_kapsama.py)', '', f'Menzil: okcu SEV.1 elips (|dx|,|dy*{HAT}|<=r). Esikler: korumasiz >= {KORUMASIZ_MIN:.0f} br kapsama 0; gereksiz: kapsama <%{DUSUK_KAPSAMA:.0f} / ortusme >=%{ORTUSME*100:.0f} / yola >{YOL_UZAK:.0f} br; eksik: korumasiz parca ortasi, kapi onu {KAPI_ONU:.0f} br, kavsak/donemec n<=1; bos zemin = plaka cakismaz, yasak daire disi, yola >=110, ankrajdan >=220.', '',
         '| harita | yuva sayisi | kapsama min/ort | korumasiz parca | gereksiz aday | eksik aday |', '|---|---|---|---|---|---|'] + [satir[k] for k in sorted(satir)]
    open(mdf, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
if __name__ == '__main__': main()
