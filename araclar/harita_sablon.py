# G8f ÇEŞİTLİLİK denetimi + dağılım tablosu (harita × şablon × kale konumu × giriş).
# Kullanım: python -X utf8 -E araclar/harita_sablon.py [--yaz]   (tablo: notlar/inceleme/harita_sablon_tablosu.md)
# Girdi: araclar/harita_tasarim/s<N>.json 'sablon' (A..K), 'kale_konum' (sag orta|sag ust|ust orta|merkez tepe), 'giris' (serbest metin; denetim girişi kollardan KENDİ türetir).
# Kurallar (ANAYASA G8f): art arda (bölüm sırasıyla) aynı şablon yok; şablon başına <=4 harita; kale konumu >=4 farklı; giriş türü dağılımı (>=3 tür).
# Not: giriş = yol başlangıcı: y<300 sol-üst köşe, y>780 sol-alt köşe, aksi sol. Saf üst/alt kenar girişi N202 (HUD bandından görünme) ile çelişir, bu yüzden köşe girişleri kullanılır.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harita_paket as HP
SABLON_AD = {'A': 'kemer', 'B': 'nehir boyu + köprü darboğazı', 'C': 'sarmal', 'D': 'serpantin', 'E': 'iki giriş Y birleşme', 'F': 'kıyı/uçurum kenarı', 'G': 'halka', 'H': 'sokaklar/tarla sınırları', 'I': 'labirent bahçe/mezar sıraları', 'J': 'bataklık adaları', 'K': 'vadi tabanı geniş S + yan kol', 'L': 'dikey zikzak (kolonlar)'}
VARSAYILAN = {1: dict(sablon='A', kale_konum='sag orta')}   # s1 onaylı: dosyasına dokunulmaz
# Henüz yeniden çizilmemiş haritaların PLANI (N206 örnek atama + kalanlar); spec'e 'sablon' yazılınca gerçek değer plana üstün gelir. 'ust orta'/'merkez tepe' konumları G8b alan >=%85 ile çelişir
# (yol+yuva x-kapsamı kale ankrajına kadar; kale sol/orta ise sağdaki kapsam %85'in altında kalır): bu iki konum ancak yolun/kolun kalenin sağından geçmesiyle kurulur (planlı).
PLAN = {6: ('J', 'ust orta'), 7: ('G', 'sag orta'), 8: ('F', 'ust orta'), 9: ('I', 'sag orta'), 10: ('K', 'sag ust'), 11: ('E', 'sag ust'), 12: ('D', 'sag orta'), 14: ('F', 'merkez tepe'), 15: ('I', 'ust orta'), 16: ('G', 'merkez tepe')}
BOLUM = {'tam': {1: 1, 2: 2, 3: 5, 4: 6, 5: 9, 6: 10, 7: 13, 8: 14, 9: 17, 10: 18, 11: 21, 12: 22, 13: 25, 14: 26, 15: 29, 16: 30},
         'donus': {1: 3, 2: 3, 3: 7, 4: 7, 5: 11, 6: 11, 7: 15, 8: 16, 9: 19, 10: 19, 11: 23, 12: 23, 13: 27, 14: 27, 15: 31, 16: 32}}
def giris_turu(c):
    y = c[0][1]
    if y < -50 and c[0][0] > 0: return 'üst kenar'   # N211: giris_ust_alt_kabul (s4/s5)
    if y > 1000 and c[0][0] > 0: return 'alt kenar'
    return 'sol-üst' if y < 300 else 'sol-alt' if y > 780 else 'sol'
def satirlar():
    out = []
    for h in range(1, 17):
        f = os.path.join(HP.TASARIM, f's{h}.json'); v = VARSAYILAN.get(h, {})
        S = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else None
        sab = (S or {}).get('sablon') or v.get('sablon'); kon = (S or {}).get('kale_konum') or v.get('kale_konum'); plan = False
        if not sab and h in PLAN: sab, kon = PLAN[h]; plan = True
        for tur in ('tam', 'donus'):
            try: yol = HP.yollar(S, S[tur])
            except Exception: yol = {}
            gir = sorted({giris_turu(c) for c in yol.values()})
            out.append(dict(ad=f's{h}_{tur}', h=h, tur=tur, bolum=BOLUM[tur][h], sablon=sab, konum=kon, giris=gir, plan=plan))
    return out
def denetle(L):
    ih = []
    if any(not r['sablon'] or not r['konum'] for r in L): ih.append('sablon/kale_konum eksik: ' + ', '.join(sorted({f's{r["h"]}' for r in L if not r['sablon'] or not r['konum']})))
    sira = sorted(L, key=lambda r: (r['bolum'], r['h'], r['tur']))
    for a, b in zip(sira, sira[1:]):
        if a['sablon'] and a['sablon'] == b['sablon'] and a['h'] != b['h']: ih.append(f'art arda aynı şablon {a["sablon"]}: {a["ad"]} (böl {a["bolum"]}) -> {b["ad"]} (böl {b["bolum"]})')
    sayi = {}
    for r in L: sayi[r['sablon']] = sayi.get(r['sablon'], 0) + 1
    for s, n in sayi.items():
        if s and n > 4: ih.append(f'şablon {s} {n} haritada (>4)')
    k = {r['konum'] for r in L if r['konum']}
    if len(k) < 4: ih.append(f'kale konumu {len(k)} farklı (<4): {sorted(k)}')
    g = {x for r in L for x in r['giris']}
    if len(g) < 3: ih.append(f'giriş türü {len(g)} (<3): {sorted(g)}')
    return ih, sayi, k, g
def tablo(L, ih, sayi):
    t = ['# Harita şablon tablosu (G8f; `python -X utf8 -E araclar/harita_sablon.py --yaz` üretir)', '',
         'Giriş = yol başlangıcı (sol / sol-üst köşe / sol-alt köşe); dönüşte ek kol girişleri dahil. Saf üst/alt kenar girişi N202 HUD denetimiyle çelişir (yol HUD bandının altından görünür olur), köşe girişleri kullanılır.', '',
         '| harita | bölüm | şablon | kale konumu | giriş(ler) |', '|---|---|---|---|---|']
    for r in sorted(L, key=lambda r: (r['bolum'], r['h'], r['tur'])):
        t.append(f'| {r["ad"]} | {r["bolum"]} | {r["sablon"] or "-"} {SABLON_AD.get(r["sablon"], "")}{" (plan)" if r.get("plan") else ""} | {r["konum"] or "-"}{" (plan)" if r.get("plan") else ""} | {", ".join(r["giris"]) if not r.get("plan") else "-"} |')
    t += ['', 'Şablon sayıları: ' + ', '.join(f'{s or "-"}={n}' for s, n in sorted(sayi.items(), key=lambda x: str(x[0]))), '', 'Denetim: ' + ('ihlal yok' if not ih else '; '.join(ih))]
    return '\n'.join(t) + '\n'
if __name__ == '__main__':
    L = satirlar(); ih, sayi, k, g = denetle(L)
    print('G8f:', 'ihlal yok' if not ih else ih, '| şablon', dict(sayi), '| kale', sorted(k), '| giriş', sorted(g))
    if '--yaz' in sys.argv: open(os.path.join(HP.KOK, 'notlar', 'inceleme', 'harita_sablon_tablosu.md'), 'w', encoding='utf-8').write(tablo(L, ih, sayi))
    sys.exit(1 if ih else 0)
