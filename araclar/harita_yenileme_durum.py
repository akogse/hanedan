# N200/N197: harita yenileme planı (32 satır) + durum. Nabız için TEK SATIR:  python -X utf8 -E araclar/harita_yenileme_durum.py
#   --yaz   notlar/inceleme/harita_yenileme_plani.md tablosunu yeniden üretir
#   --g8yenile   harita_g8.hepsi() ile mevcut (eski resimli) G8 anlık görüntüsünü tazeler (notlar/inceleme/harita_yenileme_g8_anlik.json)
# Durum kaynağı: notlar/inceleme/harita_yenileme_durum.json  {"s1_tam": "onay", ...}; yazılmayan: kroki paketi (olcum.json, ihlal yok) varsa 'kroki', yoksa 'yok'.
# Aşamalar (sıralı): yok < kroki < onay < resim < baglama < video < bitti.  % ilerleme = aşama sırası toplamı / (32 x 6).
import json, os, re, sys, datetime
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASAMA = ['yok', 'kroki', 'onay', 'resim', 'baglama', 'video', 'bitti']
DURUM = os.path.join(KOK, 'notlar', 'inceleme', 'harita_yenileme_durum.json'); G8F = os.path.join(KOK, 'notlar', 'inceleme', 'harita_yenileme_g8_anlik.json')
PLAN = os.path.join(KOK, 'notlar', 'inceleme', 'harita_yenileme_plani.md'); PAKET = os.path.join(KOK, 'notlar', 'inceleme', 'paket11')
TAM_B = {1: [1], 2: [2], 3: [5], 4: [6], 5: [9], 6: [10], 7: [13], 8: [14], 9: [17], 10: [18], 11: [21], 12: [22], 13: [25], 14: [26], 15: [29], 16: [30]}
DON_B = {1: [3, 4], 2: [3, 4], 3: [7, 8], 4: [7, 8], 5: [11, 12], 6: [11, 12], 7: [15], 8: [16], 9: [19, 20], 10: [19, 20], 11: [23, 24], 12: [23, 24], 13: [27, 28], 14: [27, 28], 15: [31], 16: [32]}
BASLA = datetime.date(2026, 12, 22); GUNLUK = 5

def adlar():
    s = open(os.path.join(KOK, 'kaynak', 'oyun.js'), encoding='utf-8').read(); o = {}
    for k in ('stage', 'donus'):
        for h in range(1, 17):
            m = re.findall(r'"' + k + r'\.' + str(h) + r'": "([^"]+)"', s); o[(k, h)] = m[0] if m else '?'
    return o

def g8_anlik():
    if '--g8yenile' in sys.argv:
        sys.path.insert(0, os.path.join(KOK, 'araclar')); import harita_denetim as HD, harita_g8 as G
        orig = HD.HG.tablolar
        class D(dict):
            def __missing__(s, k): return dict(alan=None, sw=None, ex=0)
        HD.HG.tablolar = lambda: D(orig())
        r = G.hepsi(); out = {k: dict(tur=v['tur'], toplam=v['toplam'], ihlal={c: n for c, n in v['ihlal'].items() if n}) for k, v in r.items()}
        json.dump(out, open(G8F, 'w', encoding='utf-8'), ensure_ascii=False)
    return json.load(open(G8F, encoding='utf-8'))

def satirlar():
    g8 = g8_anlik(); ad = adlar(); st = json.load(open(DURUM, encoding='utf-8')) if os.path.exists(DURUM) else {}
    try: dolgu = json.load(open(os.path.join(KOK, 'araclar', 'hikaye_dolgu.json'), encoding='utf-8'))
    except Exception: dolgu = {}
    rows = []
    for h in range(1, 17):
        for tur in ('tam', 'donus'):
            a = f's{h}_{tur}'; k = f'harita_stage{h}_{tur}'; g = g8.get(k, {})
            olc = os.path.join(PAKET, a, 'olcum.json'); kr = 'yok'
            if os.path.exists(olc):
                kr = 'kroki' if not json.load(open(olc, encoding='utf-8')).get('ihlal') else 'yok'
            d = st.get(a, kr)
            if ASAMA.index(d) < ASAMA.index(kr): d = kr
            cv = os.path.exists(os.path.join(KOK, 'canli', f'harita_stage{h}_{"donus_" if tur == "donus" else ""}canli.mp4'))
            rows.append(dict(ad=a, h=h, tur=tur, yer=ad[('donus' if tur == 'donus' else 'stage', h)], bolum=(DON_B if tur == 'donus' else TAM_B)[h], g8=g.get('toplam'), g8k=g.get('ihlal', {}),
                             canli=cv, hikaye=('g9 taslak (onay bekliyor)' if 'g9' in dolgu.get(str(2 * h), {}) else 'yok'), durum=d))
    # sıra (N197): bölüm 1-4 (s1,s2,s3 tam; s1,s2 dönüş) -> s3 dönüş, s4 -> kalan dönüşler (G8 ihlali çok olan önce) -> kalan ilk ziyaretler
    ilk = ['s1_tam', 's1_donus', 's2_tam', 's2_donus', 's3_tam', 's3_donus', 's4_tam', 's4_donus']
    kalan = sorted([r for r in rows if r['ad'] not in ilk], key=lambda r: (r['tur'] != 'donus', -(r['g8'] or 0)))
    byad = {r['ad']: r for r in rows}; sira = [byad[a] for a in ilk] + kalan
    for i, r in enumerate(sira): r['sira'] = i + 1; r['gun'] = (BASLA + datetime.timedelta(days=i // GUNLUK)).strftime('%d.%m')
    return sira

def ozet(rows):
    n = {a: sum(1 for r in rows if r['durum'] == a) for a in ASAMA}
    pct = 100.0 * sum(ASAMA.index(r['durum']) for r in rows) / (len(rows) * (len(ASAMA) - 1))
    return f"harita yenileme %{pct:.1f} | " + ' '.join(f'{a} {n[a]}' for a in ASAMA[1:] + ASAMA[:1]) + f' | {len(rows)} harita'

def g8g_sutun(ad):
    """G8g (N241): yol kale kutusundan >= 60 px; spec yoksa '-'"""
    import re, harita_paket as HP
    m = re.match(r's(\d+)_(tam|donus)$', ad)
    try:
        S, V, kat = HP.spec_yukle(int(m.group(1)), m.group(2)); r = HP.g8g_olc(S, HP.yollar(S, V))
        return f"{r['min_px']} px {'OK' if r['uygun'] else 'IHLAL'}"
    except Exception: return '-'

def md(rows):
    L = ['# Harita yenileme planı (N197/N200/N201: 32 harita; durum sütunu)', '',
         '`python -X utf8 -E araclar/harita_yenileme_durum.py` = nabız satırı; `--yaz` bu tabloyu üretir. Durum: `notlar/inceleme/harita_yenileme_durum.json` (elle: onay/resim/baglama/video/bitti); kroki paketi (ihlalsiz `olcum.json`) varsa otomatik `kroki`. Aşamalar: yok < kroki < onay < resim < baglama < video < bitti.', '',
         'Sıra ve gün (N197/N201): bölüm 1-4 haritaları önce (s1, s2, s3 tam; s1, s2, s3, s4 dönüş; s4 tam), sonra kalan dönüşler (mevcut G8 ihlali çok olan önce), sonra kalan ilk ziyaretler; günde ≤5 resim (kullanıcının ChatGPT kotası); kroki her zaman ≥1 gün önde, resim onaylanınca video aynı gün. Gün sütunu = en erken resim günü (22.12 başlangıç).', '',
         'Mevcut G8 = ESKİ resimli haritanın `harita_g8.py` ihlal sayısı (anlık görüntü `harita_yenileme_g8_anlik.json`; kategori: giris=G8a, uzunluk/kavis/kesisme/dugum/alan/avlu=G8b, yuva=G8c). Yeni krokiler (`paket11/s<N>_<tur>`) G8 + yapılabilirlik 8 madde + G8e (dönüş) ihlalsiz ölçülür. Canlı video: yalnız ilk ziyaretlerde var (eski sahne; yeni resim bağlanınca kalkar). Hikâye taslağı: metin kolu g9 (`araclar/hikaye_dolgu.json`, anahtar = 2 x harita), inceleyen onayı bekler.', '',
         '**' + ozet(rows) + '**', '',
         '| sıra | gün | harita | bölüm | tür | yer (ekran adı) | mevcut G8 ihlal | canlı video | hikâye taslağı | G8g (yol-kale ≥60 px) | durum |', '|---|---|---|---|---|---|---|---|---|---|---|']
    for r in rows:
        k = ', '.join(f'{c} {n}' for c, n in r['g8k'].items()) if r['g8k'] else ''
        L.append(f"| {r['sira']} | {r['gun']} | {r['ad']} | {', '.join(map(str, r['bolum']))} | {r['tur']} | {r['yer']} | {r['g8'] if r['g8'] is not None else '?'}{' (' + k + ')' if k else ''} | {'var (eski)' if r['canli'] else 'yok'} | {r['hikaye']} | {g8g_sutun(r['ad'])} | **{r['durum']}** |")
    L += ['', 'Notlar: s12 dönüş = N195 denemesi (canlıya DEĞİL, onaysız). Bölüm 3/4 ve seçimli dönüşler (aynı harita iki bölüm) için yol_<bölüm>.json/yuva_<bölüm>.json ayrı yazılır. Yeni dönüş krokileri G8e (tam yolundan yeni kol/değişmiş güzergâh ≥%25) ve dönüşe özel yuva (`s<N>_donus_yuva.json`) içerir.']
    return '\n'.join(L) + '\n'

if __name__ == '__main__':
    r = satirlar()
    if '--yaz' in sys.argv: open(PLAN, 'w', encoding='utf-8').write(md(r))
    print(ozet(r))
