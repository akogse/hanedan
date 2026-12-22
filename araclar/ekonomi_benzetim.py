# G3: 7 ve 30 günlük ekonomi benzetimi (günlük adımlı, beklenen değer; rastgelelik yok). Oyun kodu ve TABLO/kayıt biçimi DEĞİŞMEZ.
# Sabitler kaynak/oyun.js'ten alınmıştır (satır numaraları notlar/tasarim/ekonomi.md §1). OYUNCU DAVRANIŞI varsayımdır (PROFIL).
# Kullanım: python araclar/ekonomi_benzetim.py [--json dosya]    (çıktı: markdown tablo, stdout)
import sys, json

# ---- oyundan alınan sabitler ----
def fi(tier, sid):                       # oyun.js:25823 bölüm yıldız ödülü (hazine)
    s = 20 + round(sid * 2.5)
    return {1: s, 2: round(s * .8), 3: round(s * 1.2)}.get(tier, 0)
def gi(sid): return 6 + sid               # tekrar zaferi (yeni yıldız yok)
ELMAS = dict(basarim=100, yildiz4=40, yildiz5=100, gunluk=50, haftalik=150, akin=20, bossIlk=100, tacSifir=200, ikinciSans=200)
BOSS = [8, 12, 16, 20, 24, 32]            # BOSS_YENILDI (oyun.js:14334); boss ilk zaferi +100 elmas
EMANET = {'kuzgun_tuyu': 9, 'kurt_disi': 12, 'ejder_kalbi': 13, 'haydut_muhru': 16, 'garrik_baltasi': 20, 'iskar_asasi': 24, 'buz_taci': 28, 'kemik_tac': 32}
TAKVIM = [('hz', 200), ('tk', 'sandik'), ('el', 40), ('tk', 'sur'), ('hz', 400), ('tk', 'bomba'), ('el', 300)]   # oyun.js:15007
MEYDAN = lambda sid: 60 + 8 * sid         # meydanOdul
YILDIZ = [800, 2000, 4500, 9000]          # YILDIZ_BEDEL
EMANET_EL = [600, 1500]                   # KADEME_BEDEL gümüş, altın (bronz 400 hazine)
YUVA3 = 800   # (yetenek ağacı sıfırlama 100 elmas ve taç sıfırlama 200 elmas isteğe bağlı; satın alma değil, listede yok)
REKLAM = dict(min=20, max=40, ilk_cift=3, buyuk_her=10, buyuk=150, yorgun_esik=20, yorgun=(10, 20), gun_sinir=5)   # gun_sinir: herkes için günlük haberci sandığı sınırı (N171: koddaki REKLAM.gunSandikSinir; --sinir 0 = sınırsız eski davranış, --sinir N)
MAGAZA = dict(baslangic=(1500, 1000), p1=600, p3=3200, reklamsiz=1000, muhur=(300, 150, 30))
XP_LV20 = 51000                           # Ne(): 60 başlangıç, x1,35, en çok 20. seviye
EGIT = (40, 50)                           # 40 hazine = 50 XP
HERO_KATILIM = [1, 4, 8, 12]              # VARSAYIM: kahramanların açıldığı bölüm (kat.kilit gerçek değeri ayrıca doğrulanmalı)

# ---- oyuncu profilleri (VARSAYIM; savaş başına süre ≈ 4-5 dk, oturum ≈ 8 dk) ----
PROFIL = {
  'yeni':  dict(oynar=lambda d: d % 7 not in (5, 6), yeni_bolum=0.8, yildiz=2, tekrar=1, gunluk=.6, akin=0, haftalik=.5, meydan=0.0, y45=0.0,
                basarim=(0.15, 8), unvan=(0.08, 4), sandik=2, katla=.4, kayip=.4),
  'orta':  dict(oynar=lambda d: d % 7 != 6, yeni_bolum=1.6, yildiz=3, tekrar=3, gunluk=1, akin=2, haftalik=1, meydan=.5, y45=.25,
                basarim=(0.4, 14), unvan=(0.15, 6), sandik=5, katla=.6, kayip=.15),
  'uzman': dict(oynar=lambda d: True, yeni_bolum=3.0, yildiz=3, tekrar=6, gunluk=1, akin=4, haftalik=1, meydan=.9, y45=1.0,
                basarim=(0.7, 18), unvan=(0.3, 9), sandik=12, katla=.5, kayip=.05),
}
# satın alma senaryosu (gün numarası: 0 tabanlı)
SATIN = {
  'yeni':  [('baslangic', 'boss1')],
  'orta':  [('baslangic', 'boss1'), ('muhur', 2), ('p1', 10)],
  'uzman': [('baslangic', 'boss1'), ('muhur', 1), ('reklamsiz', 3), ('p3', 12)],
}

def benzet(profil, reklam, satin, gun_sayisi=30):
    P = PROFIL[profil]; a = dict(hz=0, el=0)
    ilerleme = 0.0; bolum = 0; takvim_i = 0; sandik_top = 0; basarim = 0.0; unvan = 0.0; y45_say = 0.0
    kaynak = {}; sink_el = {}; sink_hz = {}; alim = []; gunler = []
    tk = dict(sandik=0, sur=0, bomba=0); run = 0; emanet = []; boss1 = None
    # elmas dilek listesi: (ad, bedel, açılma koşulu)
    def liste():
        L = []
        for i, k in enumerate(HERO_KATILIM):
            if bolum >= k:
                for n, c in enumerate(YILDIZ): L.append(('yildiz%d_h%d' % (n + 1, i), c))
        for e, st in EMANET.items():
            if bolum >= st:
                L.append(('emanet_gumus_' + e, EMANET_EL[0])); L.append(('emanet_altin_' + e, EMANET_EL[1]))
        L.append(('yuva3', YUVA3))
        return L
    sahip = set(); ucret_ad = {}
    def kaz(k, tur, n):
        a[tur] += n; kaynak[(k, tur)] = kaynak.get((k, tur), 0) + n
    muhur_gun = None; reklamsiz = False; son_alim_gun = -1
    for d in range(gun_sayisi):
        oynar = P['oynar'](d)
        # abonelik / satın alma
        for k, g in satin:
            if g == 'boss1' and boss1 is not None and boss1 + 0 == d and k not in sahip: g = d
            if g == d and k not in sahip:
                sahip.add(k)
                if k == 'baslangic': kaz('IAP başlangıç', 'el', MAGAZA['baslangic'][0]); kaz('IAP başlangıç', 'hz', MAGAZA['baslangic'][1])
                if k == 'p1': kaz('IAP elmas paketi', 'el', MAGAZA['p1'])
                if k == 'p3': kaz('IAP elmas paketi', 'el', MAGAZA['p3'])
                if k == 'reklamsiz': kaz('IAP habercisiz', 'el', MAGAZA['reklamsiz']); reklamsiz = True
                if k == 'muhur': kaz('IAP mühür (peşin)', 'el', MAGAZA['muhur'][0]); muhur_gun = d
        if muhur_gun is not None and muhur_gun <= d < muhur_gun + MAGAZA['muhur'][2] and d > muhur_gun - 1:
            kaz('IAP mühür (günlük)', 'el', MAGAZA['muhur'][1])
        if oynar:
            # takvim (her giriş günü sıradaki ödül)
            t, v = TAKVIM[takvim_i % 7]; takvim_i += 1
            if t == 'hz': kaz('takvim', 'hz', v)
            elif t == 'el': kaz('takvim', 'el', v)
            else: tk[v] += 1
            # yeni bölümler
            ilerleme += P['yeni_bolum']; zafer_say = 0
            while ilerleme >= 1 and bolum < 32:
                ilerleme -= 1; bolum += 1; zafer_say += 1; sid = bolum
                hz = sum(fi(t, sid) for t in range(1, P['yildiz'] + 1))
                kat = 1 + (P['katla'] if reklam else 0)   # savaş sonu haberci: hazine ×2 (beklenen kat)
                kaz('bölüm ilk zafer', 'hz', hz * kat if False else hz)
                if reklam: kaz('reklam: zafer katlama', 'hz', hz * P['katla'])
                if sid in BOSS:
                    kaz('boss ilk zafer', 'el', ELMAS['bossIlk'])
                    if boss1 is None: boss1 = d + 1       # teklif bir sonraki gün alınır (VARSAYIM)
                if P['meydan']: kaz('meydan okuma', 'hz', MEYDAN(sid) * P['meydan'])
                run += 0.4 + (0.6 if sid in BOSS else 0)
            # tekrar savaşları ve yenilgiler
            for _ in range(P['tekrar']):
                if bolum >= 1:
                    hz = gi(max(1, bolum)); kaz('tekrar zaferi', 'hz', hz * (1 - P['kayip']))
                    kaz('yenilgi tesellisi', 'hz', 0.6 * fi(1, max(1, bolum)) * .5 * P['kayip'])
                    if reklam: kaz('reklam: zafer katlama', 'hz', hz * (1 - P['kayip']) * P['katla'])
                    run += .4 * (1 - P['kayip'])
            # günlük / akın / haftalık
            if bolum >= 3: kaz('günün savaşı', 'hz', 40 * P['gunluk']); kaz('günün savaşı', 'el', ELMAS['gunluk'] * P['gunluk'])
            if bolum >= 6:
                kaz('akın', 'hz', 30 * P['akin']); kaz('akın', 'el', ELMAS['akin'] * P['akin'])
                if d % 7 == 6 or (d == gun_sayisi - 1 and False): kaz('haftalık sefer', 'hz', 150 * P['haftalik']); kaz('haftalık sefer', 'el', ELMAS['haftalik'] * P['haftalik'])
            # 4/5 yıldız (zor modlar): 40 / 100 elmas, bölüm başına en çok 2 ödül
            if d >= 5 and P['y45'] and y45_say < 2 * min(bolum, 32):
                kaz('4-5 yıldız', 'el', 70 * P['y45']); y45_say += P['y45']
            # başarım / unvan
            hed = min(P['basarim'][1], P['basarim'][0] * (d + 1))
            if int(hed) > int(basarim): kaz('başarım', 'el', ELMAS['basarim'] * (int(hed) - int(basarim)))
            basarim = hed
            hed = min(P['unvan'][1], P['unvan'][0] * (d + 1))
            if int(hed) > int(unvan): kaz('unvan', 'el', 150 * (int(hed) - int(unvan)))
            unvan = hed
            # reklam sandığı (haberci); habercisiz: günde en çok 20
            if reklam:
                n = P['sandik']
                if REKLAM['gun_sinir']: n = min(n, REKLAM['gun_sinir'])
                elif reklamsiz: n = min(n, 20)
                for i in range(n):
                    sandik_top += 1; gn = i + 1
                    if sandik_top % REKLAM['buyuk_her'] == 0: el = REKLAM['buyuk']
                    else:
                        el = sum(REKLAM['yorgun']) / 2 if gn > REKLAM['yorgun_esik'] else (REKLAM['min'] + REKLAM['max']) / 2
                        if gn <= REKLAM['ilk_cift']: el *= 2
                    kaz('haberci sandığı (reklam)', 'el', el)
        # ---- harcama ----
        harcadi = False
        # hazine: emanet bronz (400), sonra eğitim (40 / 50 XP) ve ganimet geliştirme (160 civarı, bir kalem olarak 'eğit' içinde sayılır)
        for e, st in EMANET.items():
            if bolum >= st and ('bronz_' + e) not in ucret_ad and a['hz'] >= 400:
                a['hz'] -= 400; ucret_ad['bronz_' + e] = d; sink_hz['emanet bronz'] = sink_hz.get('emanet bronz', 0) + 400; harcadi = True
        if oynar:
            n = int(a['hz'] // EGIT[0])
            if n: a['hz'] -= n * EGIT[0]; sink_hz['eğitim / ganimet'] = sink_hz.get('eğitim / ganimet', 0) + n * EGIT[0]; harcadi = True
        # elmas: öncelik sırası = listedeki sıra; en ucuz karşılanabilir kalemi al
        while True:
            L = [(n, c) for n, c in liste() if n not in ucret_ad]
            # yıldız n yalnız n-1 alınmışsa
            L = [(n, c) for n, c in L if not n.startswith('yildiz') or int(n[6]) == 1 or ('yildiz%d_%s' % (int(n[6]) - 1, n.split('_')[1])) in ucret_ad]
            L = [(n, c) for n, c in L if not n.startswith('emanet_altin') or ('emanet_gumus_' + n[len('emanet_altin_'):]) in ucret_ad]
            ok = [(c, n) for n, c in L if c <= a['el']]
            if not ok: break
            c, n = min(ok); a['el'] -= c; ucret_ad[n] = d; ad = n.split('_')[0] if n.startswith('yildiz') else n.rsplit('_', 1)[0] if n.startswith('emanet') else n
            sink_el[ad] = sink_el.get(ad, 0) + c; alim.append((d + 1, n, c)); harcadi = True; son_alim_gun = d
        L = [(n, c) for n, c in liste() if n not in ucret_ad]
        en_ucuz = min([c for n, c in L] or [0])
        gunler.append(dict(gun=d + 1, bolum=bolum, hz=round(a['hz']), el=round(a['el']), harcadi=harcadi, en_ucuz=en_ucuz, oynar=oynar))
    return dict(kaynak=kaynak, sink_el=sink_el, sink_hz=sink_hz, alim=alim, gunler=gunler, bolum=bolum, run=round(run, 1), tk=tk)

def ozet(profil, reklam, satin_var):
    r = benzet(profil, reklam, SATIN[profil] if satin_var else [])
    out = {}
    for g in (7, 30):
        s = r['gunler'][g - 1]
        top = {'hz': 0, 'el': 0}
        for (k, t), v in r['kaynak'].items(): top[t] += v    # tüm süre (30g); 7g için aşağıda yeniden
        out[g] = s
    # 7 günlük toplamı için ayrı çalıştır
    r7 = benzet(profil, reklam, SATIN[profil] if satin_var else [], 7)
    return r, r7

def kuru_gunler(r):
    """'Hiçbir şey alamıyorum' günü: gün sonunda hazine < 40 ve elmas < en ucuz açık elmas kalemi ve o gün hiçbir alım olmadı; ardışık en uzun dizi."""
    en_uzun = cur = toplam = 0
    for g in r['gunler']:
        kuru = g['oynar'] and not g['harcadi'] and g['hz'] < 40 and g['el'] < g['en_ucuz']
        if kuru: cur += 1; toplam += 1; en_uzun = max(en_uzun, cur)
        else: cur = 0
    return toplam, en_uzun

def alim_boslugu(r):
    """elmas alımları arası en uzun boşluk (gün)."""
    g = [x[0] for x in r['alim']]
    if not g: return len(r['gunler']), None
    ara = [g[0]] + [b - a for a, b in zip(g, g[1:])] + [len(r['gunler']) - g[-1]]
    return max(ara), g[0]

if __name__ == '__main__':
    if '--sinir' in sys.argv: REKLAM['gun_sinir'] = int(sys.argv[sys.argv.index('--sinir') + 1]) or None
    sonuc = {}
    print('| profil | senaryo | gün | bölüm | hazine kazanç | hazine bakiye | elmas kazanç | elmas harcama | elmas bakiye | ilk elmas alımı (gün) | en uzun alımsız aralık (gün) | kuru gün (toplam/en uzun) |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for pr in PROFIL:
        for ad, reklam, satin in (('reklamsız, satın almasız', False, False), ('reklamlı', True, False), ('reklam+satın alma', True, True)):
            for n in (7, 30, 90):
                r = benzet(pr, reklam, SATIN[pr] if satin else [], n)
                hz = sum(v for (k, t), v in r['kaynak'].items() if t == 'hz'); el = sum(v for (k, t), v in r['kaynak'].items() if t == 'el')
                eh = sum(r['sink_el'].values()); son = r['gunler'][-1]; bosluk, ilk = alim_boslugu(r); kg = kuru_gunler(r)
                print('| %s | %s | %d | %d | %d | %d | %d | %d | %d | %s | %s | %d / %d |' % (pr, ad, n, r['bolum'], hz, son['hz'], el, eh, son['el'], ilk, bosluk, kg[0], kg[1]))
                sonuc['%s|%s|%d' % (pr, ad, n)] = dict(bolum=r['bolum'], hz_kazanc=round(hz), el_kazanc=round(el), el_harcama=eh, hz_bakiye=son['hz'], el_bakiye=son['el'], ilk_alim=ilk, bosluk=bosluk, kuru=kg,
                                                      kaynak={('%s/%s' % k): round(v) for k, v in r['kaynak'].items()}, alim=r['alim'][:12])
    if '--json' in sys.argv:
        json.dump(sonuc, open(sys.argv[sys.argv.index('--json') + 1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
