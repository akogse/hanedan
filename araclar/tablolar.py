"""A1 tablo doğrulayıcı (ANAYASA 1 A1): yazi_rolleri, susleme_seviyeleri, malzemeler, hareket, terimler.
Şema, eksik alan ve tablolar arası tutarsızlık denetler. Kullanım: python araclar/tablolar.py  (çıkış 0 = geçerli)
gerileme.py 'tablolar_gecerli' kontrolü bunu çağırır. Veri değişince burası değişmez; kural değişince burası ve ANAYASA kaydı."""
import json, os, re, sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEX = re.compile(r'^#[0-9a-fA-F]{6}$')
AILELER = ('baslik', 'altbaslik', 'govde', 'sayi')

def yukle(ad):
    with open(os.path.join(KOK, 'araclar', ad), encoding='utf-8') as f: return json.load(f)

def metin(yol):
    with open(os.path.join(KOK, yol), encoding='utf-8') as f: return f.read()

def kararli(ad, t, b):
    k = t.get('_kararlar')
    if not isinstance(k, list) or not k: b.append(f'{ad}: _kararlar yok (her tabloda "KARAR (çalışan): ne, neden" satırı şart)'); return
    for x in k:
        if not (isinstance(x, str) and x.startswith('KARAR (çalışan): ') and x.count(';') >= 1 and 'neden' in x):
            b.append(f'{ad}: karar satırı biçimi bozuk (KARAR (çalışan): ne; neden: ...): {str(x)[:60]}')

def yazi_rolleri(b):
    t = yukle('yazi_rolleri.json'); ad = 'yazi_rolleri'
    kararli(ad, t, b)
    for a in ('birim', 'cihazlar', 'okunurluk', 'aileler', 'kural', 'roller', 'plaka_turleri', 'kapsam', 'rolsuz', 'olcum', 'celiski_notu'):
        if a not in t: b.append(f'{ad}: alan yok: {a}')
    if b and any(x.startswith(ad + ': alan yok') for x in b): return
    if set(t['aileler']) != set(AILELER): b.append(f'{ad}: aileler {sorted(t["aileler"])} != {sorted(AILELER)} (en çok 4 aile)')
    k = t['kural']
    for a, v in (('plaka_dikey_en_cok', 0.70), ('plaka_yatay_her_yan_en_az', 0.08), ('rol_boyut_toleransi', 0.05)):
        if k.get(a) != v: b.append(f'{ad}: kural.{a} = {k.get(a)} (ANAYASA/N151: {v})')
    kucuk = [c for c in t['cihazlar'] if c['ad'] == t['okunurluk']['en_kucuk_cihaz']]
    if not kucuk: b.append(f'{ad}: okunurluk.en_kucuk_cihaz cihazlarda yok'); return
    kucuk = kucuk[0]
    for c in t['cihazlar']:
        e = round(min(c['en'] / 1920, c['boy'] / 1080), 4)
        if abs(e - c['pt_birim']) > 1e-4: b.append(f'{ad}: {c["ad"]} pt_birim {c["pt_birim"]} != {e} (min(en/1920, boy/1080))')
    if min(c['pt_birim'] for c in t['cihazlar']) != kucuk['pt_birim']: b.append(f'{ad}: en_kucuk_cihaz gerçekte en küçük ölçekli cihaz değil')
    plaka = t['plaka_turleri']; roller = t['roller']; yuvalar = yukle('yuvalar.json')
    ek = ' '.join(t['eksik_yuva'])
    for pad, p in plaka.items():
        for y in p.get('yuvalar', []):
            if y not in yuvalar and y not in ek: b.append(f'{ad}: plaka_turu {pad} yuvası "{y}" yuvalar.json\'da yok ve eksik_yuva listesinde değil')
    for rad, r in roller.items():
        for a in ('aile', 'taban_birim', 'agirlik', 'renk', 'malzeme', 'buyuk_harf', 'plaka_turu'):
            if a not in r: b.append(f'{ad}: rol {rad}: alan yok: {a}')
        if any(a not in r for a in ('aile', 'taban_birim', 'renk', 'buyuk_harf', 'plaka_turu')): continue
        if r['aile'] not in AILELER: b.append(f'{ad}: rol {rad}: aile {r["aile"]}')
        if not HEX.match(r['renk']): b.append(f'{ad}: rol {rad}: renk {r["renk"]}')
        if r['buyuk_harf'] and r['aile'] != 'baslik': b.append(f'{ad}: rol {rad}: büyük harf yalnız başlık ailesinde (S2)')
        if r['plaka_turu'] not in plaka and r['plaka_turu'] not in ('yok', 'yok_istisna'): b.append(f'{ad}: rol {rad}: plaka_turu {r["plaka_turu"]} tanımsız')
        if r['plaka_turu'] == 'yok' and r['aile'] == 'sayi': b.append(f'{ad}: rol {rad}: plakasız sayı yasak')
        if r['plaka_turu'] == 'yok_istisna' and rad != 'ucan_sayi': b.append(f'{ad}: rol {rad}: plakasız istisnası yalnız ucan_sayi')
        asg = t['aileler'][r['aile']]['asgari_birim']
        if r['taban_birim'] < asg: b.append(f'{ad}: rol {rad}: taban {r["taban_birim"]} < aile asgari {asg}')
        pt = r['taban_birim'] * kucuk['pt_birim']; es = t['okunurluk']['asgari_pt'][r['aile']]
        if pt + 1e-9 < es: b.append(f'{ad}: rol {rad}: {kucuk["ad"]} üstünde {pt:.1f} pt < {es} pt')
    # kapsam: her ARAYUZ_ROL anahtarı bir role ya da rolsüze bağlı, hedef rol var
    kod = metin('kaynak/arayuz.js'); blok = kod[kod.index('const ARAYUZ_ROL'):kod.index('// yazı bloğu')]
    anahtar = set(re.findall(r'^  (\w+): \{', blok, re.M))
    harita = t['kapsam']['arayuz_rol']
    for a in sorted(anahtar - set(harita)): b.append(f'{ad}: kapsam: ARAYUZ_ROL.{a} role eşlenmemiş (kapsam.arayuz_rol ya da rolsuz)')
    for a in sorted(set(harita) - anahtar): b.append(f'{ad}: kapsam: {a} kodda yok (eskimiş eşleme)')
    for a, h in harita.items():
        if h not in roller: b.append(f'{ad}: kapsam: {a} -> {h} rolü yok')
    for kalip, h in t['kapsam']['desen'].items():
        if h.split(' ')[0] not in roller and not h.startswith('('): b.append(f'{ad}: kapsam.desen "{kalip[:40]}" -> {h[:30]} rolü yok')
    kul = set(harita.values())
    for rad in roller:
        if rad not in kul and rad not in str(t['kapsam']['desen'].values()): b.append(f'{ad}: rol {rad} hiçbir koda eşlenmemiş (ölü rol)')
    for r in t['rolsuz']:
        if not r.get('kalip') or not isinstance(r.get('adet'), int): b.append(f'{ad}: rolsuz kaydı eksik: {r}')
    # dosyalar arası: yazı tabanı koddaki YAZI_TABAN ile aynı mı (çelişki notu geçerli kalsın)
    oy = metin('kaynak/oyun.js'); m = re.search(r'const YAZI_TABAN = (\d+)', oy)
    gov = roller.get('govde_metni', {}).get('taban_birim')
    if m and gov and int(m.group(1)) != gov: b.append(f'{ad}: koddaki YAZI_TABAN {m.group(1)} != govde_metni {gov} (tek kaynak ihlali)')
    return plaka, roller

def malzeme_susleme(b):
    m = yukle('malzemeler.json'); s = yukle('susleme_seviyeleri.json'); h = 'malzemeler'
    kararli(h, m, b); kararli('susleme_seviyeleri', s, b)
    eks = set(m.get('ekran_turleri', []))
    if not eks: b.append(f'{h}: ekran_turleri yok'); return
    for a, mm in m.get('ekran_malzeme', {}).items():
        if mm not in m['malzemeler']: b.append(f'{h}: ekran {a} -> bilinmeyen malzeme {mm}')
    for e in sorted(eks - set(m['ekran_malzeme'])): b.append(f'{h}: ekran {e} malzemesiz')
    for mm, v in m['malzemeler'].items():
        for a in ('ad', 'ekran', 'doku', 'aksan', 'ses'):
            if a not in v: b.append(f'{h}: malzeme {mm}: alan yok {a}')
        for e in v.get('ekran', []):
            if e not in eks: b.append(f'{h}: malzeme {mm} bilinmeyen ekran {e}')
            elif m['ekran_malzeme'].get(e) != mm: b.append(f'{h}: ekran {e} iki malzemede ({mm})')
    sv = s.get('seviyeler', {})
    if sorted(sv) != ['0', '1', '2', '3']: b.append(f'susleme_seviyeleri: seviyeler 0-3 olmalı: {sorted(sv)}')
    eo = s.get('ekran_ogeleri', {})
    for e in sorted(eks - set(eo)): b.append(f'susleme_seviyeleri: ekran {e} tabloda yok')
    for e in sorted(set(eo) - eks): b.append(f'susleme_seviyeleri: ekran {e} malzemeler.json ekran_turleri\'nde yok')
    for e, v in eo.items():
        if str(v.get('ekran')) not in sv: b.append(f'susleme_seviyeleri: {e}.ekran seviyesi geçersiz'); continue
        lv = list(v.get('ogeler', {}).values())
        if not lv or any(str(x) not in sv for x in lv): b.append(f'susleme_seviyeleri: {e} öğe seviyesi geçersiz'); continue
        if lv.count(3) > 2: b.append(f'susleme_seviyeleri: {e} ekranında {lv.count(3)} adet seviye-3 öğe (en çok 2)')
        if v['ekran'] > max(lv): b.append(f'susleme_seviyeleri: {e} ekran seviyesi {v["ekran"]} en yüksek öğeden ({max(lv)}) büyük')
        if len(set(lv)) == 1 and len(lv) > 2: b.append(f'susleme_seviyeleri: {e} bütün öğeler aynı seviye (hiyerarşi yok)')

def hareket(b):
    t = yukle('hareket.json'); h = 'hareket'; kararli(h, t, b)
    for a in ('hz_kurali', 'hareketler', 'mevcut_tarama'):
        if a not in t: b.append(f'{h}: alan yok: {a}'); return
    en_az = t['hz_kurali'].get('asgari_ms', 0)
    if t['hz_kurali'].get('birim') != 'ms' or not t['hz_kurali'].get('kare_tabanli_yasak'): b.append(f'{h}: hz_kurali ms ve kare_tabanli_yasak olmalı')
    if en_az < 2 * 1000 / 30 - 7: b.append(f'{h}: asgari_ms {en_az} 30 Hz\'de 2 kareden kısa')
    for ad in ('pencere_acilis', 'pencere_kapanis', 'odul_ucusu', 'dugme_basis', 'dugme_birak'):
        if ad not in t['hareketler']: b.append(f'{h}: S3 hareketi eksik: {ad}')
    for ad, v in t['hareketler'].items():
        s = v.get('sure_ms')
        if not isinstance(s, (int, float)) or s < en_az: b.append(f'{h}: {ad}.sure_ms {s} < asgari {en_az}')
        elif s > 3000: b.append(f'{h}: {ad}.sure_ms {s} > 3000 (arayüz hareketi değil)')
        if not re.match(r'^(Linear|(Sine|Quad|Cubic|Back)\.(In|Out|InOut))$', v.get('egri', '')): b.append(f'{h}: {ad}.egri geçersiz: {v.get("egri")}')
        if 'kare' in json.dumps(v, ensure_ascii=False).lower() and 'frame' not in ad: b.append(f'{h}: {ad} kare cinsinden süre içeriyor')
    if t['hareketler']['dugme_basis']['sure_ms'] > t['hareketler']['dugme_birak']['sure_ms']: b.append(f'{h}: basış, bırakıştan uzun olamaz')
    if t['hareketler']['pencere_kapanis']['sure_ms'] >= t['hareketler']['pencere_acilis']['sure_ms']: b.append(f'{h}: kapanış açılıştan kısa olmalı')

def terimler(b):
    t = yukle('terimler.json'); h = 'terimler'; kararli(h, t, b)
    L = t.get('terimler')
    if not L: b.append(f'{h}: terimler yok'); return
    idler, tr, en = set(), {}, {}
    for x in L:
        for a in ('id', 'tr', 'en', 'yasak_tr', 'yasak_en', 'tanim', 'sizinti'):
            if a not in x: b.append(f'{h}: {x.get("id", "?")}: alan yok {a}')
        if 'id' not in x or 'tr' not in x or 'en' not in x: continue
        if x['id'] in idler: b.append(f'{h}: yinelenen id {x["id"]}')
        idler.add(x['id'])
        for dil, d in (('tr', tr), ('en', en)):
            k = x[dil].lower()
            if k in d: b.append(f'{h}: iki kavram aynı {dil} adı taşıyor: {x[dil]} ({d[k]}, {x["id"]})')
            d[k] = x['id']
        for dil in ('tr', 'en'):
            for y in x.get('yasak_' + dil, []):
                taban = re.sub(r'\s*\(.*\)$', '', y).lower()
                if taban == x[dil].lower(): b.append(f'{h}: {x["id"]}: yasak_{dil} kendi adını içeriyor: {y}')
        if not x.get('tanim'): b.append(f'{h}: {x["id"]}: tanım boş')
    if len(L) < 20: b.append(f'{h}: {len(L)} terim (en az 20 temel kavram beklenir)')

def denetle():
    b = []
    for f in (yazi_rolleri, malzeme_susleme, hareket, terimler):
        try: f(b)
        except FileNotFoundError as e: b.append(f'{f.__name__}: dosya yok: {e.filename}')
        except (KeyError, TypeError, ValueError) as e: b.append(f'{f.__name__}: şema hatası {type(e).__name__}: {e}')
    return b

if __name__ == '__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    sonuc = denetle()
    for x in sonuc: print('KIRMIZI', x)
    print(f'tablolar: {len(sonuc)} bulgu'); sys.exit(1 if sonuc else 0)
