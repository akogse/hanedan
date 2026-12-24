# N186: oyun alanı bandı (TABLO.alan) >1030 birim olan haritalar için seçenek tablosu + öneri; --yaz ile önerilen alan ve exHedef TABLO'ya VERİ olarak yazılır.
# Seçenekler (her biri 4 ekran sınıfında 'yan düz şerit px / üst-alt kesik %'): mevcut | A alan daraltma | C yerleşim <=1030 (varsayımsal bant) | B yalnız ex | A+ex.
# Kullanım: python -E araclar/harita_alan_oneri.py [--yaz-md] [--yaz]     (--yaz-md: notlar/inceleme/onay_bekleyen.md bölümü; --yaz: oyun.js TABLO alan + exHedef)
# exHedef: PLANLANAN yan genişletme (mantıksal px); render'ı DEĞİŞTİRMEZ (ex yalnız genişletilmiş görsel bağlanınca yazılır, harita_genislet.py). Yürüyüş/yuva/zor verisine dokunulmaz.
import json, math, os, re, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harita_denetim as HD, harita_genislet as HG, tablo_yerlesim as TY
SIN = ('4x3_1024x768', '16x9_960x540', '844x390', '21x9_1000x430')
ESIK = 1030
KARAR = {'harita_stage14_donus': ([60, 1110], 200)}   # koordinatör kararı (N186): s14 dönüş = alan [60,1110] + ex 200

def icerik_bandi(d):
    """alan daraltma: yuvalar (-120/+60) + üstten giren kol başlangıcı (<120 ise); alttan girenin harita altı kısmı menü arkasında kalabilir. 10'a yuvarlanır."""
    ys = [q[1] for q in d['spots']]; ust = min(ys) - 120; alt = max(ys) + 60
    for p in d['paths']:
        if 0 <= p[0][1] < 120 and p[0][0] > 0: ust = min(ust, max(p[0][1] + 26, 0))   # üst kol: başlangıçtan 26 birim sonrası görünür
    # yuva alt/üst payı kamera menüsü için HG formülünde ayrıca var; burada yalnız oyun içeriği
    return [int(math.floor(ust / 10) * 10), int(math.ceil(alt / 10) * 10)]

def gizli_yol(d, alan):
    """daraltılan banda göre harita içinde (0<x<2304) bandın dışında kalan yol uzunluğu (birim; en çok yol)"""
    en = 0
    for p in d['paths']:
        P = TY.catmull(p); m = (P[:, 0] > 0) & (P[:, 0] < 2304) & ((P[:, 1] > alan[1]) | (P[:, 1] < alan[0]))
        if m.sum() > 1: en = max(en, float(np.hypot(*np.diff(P[m], axis=0).T).sum()))
    return round(en)

def sonuc(alan, ex):
    return [(round(HG.sinif_hesap(s, alan, ex)['yan_px']), round(HG.sinif_hesap(s, alan, ex)['kesik'] * 100, 1)) for s in SIN]

def min_ex(alan, sinif='844x390'):
    for ex in range(0, 520, 8):
        if HG.sinif_hesap(sinif, alan, ex)['yan_px'] <= 0.5: return ex
    return 520

def hesapla():
    V = HD.veri(); out = {}
    for k, d in V.items():
        a0, a1 = d['alan']
        if a1 - a0 <= ESIK or d['ex']: continue
        A = icerik_bandi(d)
        if A[1] - A[0] > ESIK: A = [A[0], A[0] + ESIK] if False else A
        mid = (a0 + a1) / 2; C = [int(mid - ESIK / 2), int(mid + ESIK / 2)]
        exB = min_ex(d['alan']); exA = min_ex(A)
        sec = {'mevcut': (d['alan'], 0), 'A alan daraltma': (A, 0), 'C yerleşim <=1030': (C, 0), 'B yalnız ex': (d['alan'], exB), 'A + ex': (A, exA)}
        res = {n: dict(alan=al, ex=ex, sonuc=sonuc(al, ex)) for n, (al, ex) in sec.items()}
        gz = gizli_yol(d, A); a_bant = A[1] - A[0]
        # öneri: A+ex (yürüyüş verisine dokunmaz); A bandı hâlâ >1030 ise ya da gizli yol >450 ise uyarı
        uyari = []
        if a_bant > ESIK: uyari.append(f'A bandı {a_bant} >1030: yuva dağılımı geniş, yerleşim (C) gerekebilir')
        if gz > 450: uyari.append(f'bandın dışında {gz} birim yol kalır (menü arkası)')
        if k in KARAR:
            A, exA = KARAR[k]; res['A + ex'] = dict(alan=A, ex=exA, sonuc=sonuc(A, exA)); gz = gizli_yol(d, A); a_bant = A[1] - A[0]; uyari = [f'KARAR: koordinatör; A bandı {a_bant} (>1030) ama ex {exA} ile 19,5:9 şeritsiz'] + ([f'bandın dışında {gz} birim yol kalır (menü arkası)'] if gz > 450 else [])
        out[k] = dict(no=d['no'], tur=d['tur'], alan=d['alan'], A=A, exA=exA, exB=exB, gizli=gz, secenekler=res, oneri=dict(alan=A, ex=exA), uyari=uyari)
    return out

def md(o):
    L = ['', '## Tasarım kararı: oyun alanı bandı >1030 birim olan TÜM haritalar (N186, `python -E araclar/harita_alan_oneri.py --yaz-md`)', '',
         'Her hücre: yan düz şerit px / üst-alt kesik % (4:3, 16:9, 19,5:9, 21:9 sırasıyla; ölçü `harita_genislet.sinif_hesap`). **Karar (s14 dönüş): alan [60,1110] + ex 200**; aşağıdaki öneri aynı kuralla (A + en küçük ex ile 19,5:9 şeritsiz) her harita için hesaplandı. C = varsayımsal yeniden yerleşim bandı (bot32 gerektirir); yürüyüş/yuva/zor verisine hiçbir seçenek dokunmaz (C hariç, o önerilmedi).', '',
         '| harita | seçenek | alan | ex | 4:3 | 16:9 | 19,5:9 | 21:9 |', '|---|---|---|---|---|---|---|---|']
    for k, r in sorted(o.items(), key=lambda kv: (kv[1]['tur'], kv[1]['no'])):
        for n, s in r['secenekler'].items():
            L.append(f"| {k.replace('harita_', '')} | {'**' + n + ' (ÖNERİ)**' if n == 'A + ex' else n} | {s['alan']} | {s['ex']} | " + ' | '.join(f'{a} / {b}' for a, b in s['sonuc']) + ' |')
    L += ['', '| harita | öneri alan | öneri exHedef | bandın dışında kalan yol (birim) | uyarı |', '|---|---|---|---|---|']
    for k, r in sorted(o.items(), key=lambda kv: (kv[1]['tur'], kv[1]['no'])):
        L.append(f"| {k.replace('harita_', '')} | {r['oneri']['alan']} | {r['oneri']['ex']} | {r['gizli']} | {'; '.join(r['uyari']) or '-'} |")
    L += ['', 'Uygulama: öneri VERİ olarak TABLO girdisine yazılır: `alan` (kamera hemen kullanır) ve `exHedef` (planlanan genişletme; render değişmez, ex yalnız genişletilmiş görsel gelince `harita_genislet.py` ile yazılır). Eski davranış: `exHedef` yoksa hiçbir şey değişmez. Karşı ölçü: oyun içi 19,5:9 karesinde alt kol girişi 1:1 (bölüm 14, 24, 28: `notlar/inceleme/paket11/11c2/alan_kareleri/`).', '']
    return '\n'.join(L)

def yaz_tablo(o):
    f = os.path.join(HD.KOK, 'kaynak', 'oyun.js'); s = open(f, encoding='utf-8').read(); n = 0
    for k, r in o.items():
        m = re.search(r'\n  ' + k + r': \{\n(.*?)\n  \},', s, re.S)
        blk = m.group(1); yeni = re.sub(r'    alan: \[(-?\d+), (-?\d+)\],', f"    alan: [{r['oneri']['alan'][0]}, {r['oneri']['alan'][1]}],", blk)
        yeni = re.sub(r'\n    exHedef: \d+,', '', yeni)
        if r['oneri']['ex']: yeni = re.sub(r'(    alan: \[[^\]]*\],)', r'\1' + f"\n    exHedef: {r['oneri']['ex']}, // N186: planlanan yan genişletme (mantıksal px); render DEĞİŞMEZ, ex genişletilmiş görselle yazılır", yeni, 1)
        if yeni != blk: s = s.replace(blk, yeni, 1); n += 1
    open(f, 'w', encoding='utf-8').write(s); return n

if __name__ == '__main__':
    o = hesapla()
    for k, r in sorted(o.items(), key=lambda kv: (kv[1]['tur'], kv[1]['no'])): print(k, r['alan'], '->', r['A'], 'ex', r['exA'], 'gizli', r['gizli'], r['uyari'])
    if '--yaz-md' in sys.argv:
        p = os.path.join(HD.KOK, 'notlar', 'inceleme', 'onay_bekleyen.md'); t = open(p, encoding='utf-8').read()
        i = t.find('\n## Tasarım kararı: oyun alanı bandı >1030')
        if i >= 0: t = t[:i]
        open(p, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n' + md(o))
    if '--yaz' in sys.argv: print('TABLO güncellenen girdi:', yaz_tablo(o))
