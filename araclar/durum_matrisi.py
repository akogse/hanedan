"""N180 / ANAYASA §0b TAMLIK YÖNTEMİ: DURUM MATRİSİ üreticisi. Kapsam akıldan değil KODDAN türetilir.
Girdi : kaynak/oyun.js (+arayuz.js)  sahneler, pencereler, düğmeler, girdi işleyicileri, haritalar (TABLO), varlıklar (oe/Te/kahraman/ganimet/ambiyans/ses/video)
        ANAYASA.md §0b-1 / §0b-2 / §2 (eksenlerin kendisi: hâl, eylem, cihaz koşulu, ekran oranları ANAYASA'dan OKUNUR; yeni bir eksen değeri
        yazılırsa tanımı yoksa 'bilinmeyen' sayılır ve hücreleri BOŞ çıkar -> kural kitabı büyürse matris kendiliğinden kırmızı olur)
        araclar/gerileme.py (kontrol adları), araclar/kalite_gecidi.py (ekran listesi, geçit sınıfları), araclar/*.py (ölçüm araçları),
        notlar/inceleme/matris_olc.json (araclar/matris_olc.py ÖLÇÜM KANITI: hücre ancak kaydı varsa 'ölç' sayılır)
Çıktı : notlar/inceleme/durum_matrisi.md (özet + önceliklendirme)  ve  notlar/inceleme/durum_matrisi.json (makinece okunur, tüm hücreler)
Kullanım: python -E araclar/durum_matrisi.py [--yaz]   (varsayılan: yalnız özet satırı; --yaz: dosyaları üretir). Deterministik: zaman damgası yok.
Hücre durumu: 'kapsanan' (en az bir GEÇERLİ kontrol: ölç/imza/arac/goz/cihaz), 'bos' (kontrol yok ya da adı geçersiz), 'na' (uygulanamaz, nedeniyle).
Kontrol gösterimi: k:ad = araclar/gerileme.py kontrolü ('t_' ile başlayan = tarayıcıda ölçer, diğerleri kaynak imzası)  g:sinif = kalite_gecidi bulgu sınıfı
  a:yol = ölçüm aracı/dosya (elle koşulan; geçide bağlı değil)  m:mod = matris_olc.py kanıtı  z:ID = bağımsız göz sorusu (kullanici_goz_profili.md)  c:ID = cihaz (gerçek cihaz/insan).
Sayım kuralı: 'boş' = kapsanan olmayan. Yalnız göz/cihaz etiketi olan hücreler 'zayıf' ayrıca raporlanır (otomatik ölçüm yok)."""
import collections, glob, json, os, re, sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def yol(*p): return os.path.join(KOK, *p)
_o = {}
def oku(d):
    if d not in _o:
        try:
            with open(yol(d), encoding='utf-8') as f: _o[d] = f.read()
        except Exception: _o[d] = ''
    return _o[d]
def joku(d):
    try: return json.load(open(yol(d), encoding='utf-8'))
    except Exception: return {}

# ============================================================== 1. KODDAN ÇIKARIM
def sahne_araliklari(s):
    L = s.split('\n'); bas = []
    for i, l in enumerate(L):
        m = re.match(r'^class \w+ extends Phaser\.Scene', l)
        if m:
            ad = re.search(r'super\("(\w+)"\)', '\n'.join(L[i:i + 120]))
            bas.append((i, ad.group(1) if ad else '?'))
    out = {}
    for k, (i, ad) in enumerate(bas): out[ad] = (i, bas[k + 1][0] if k + 1 < len(bas) else len(L))
    return L, out

def yontemler(L, a, b):
    cur = None; m = {}
    for l in L[a:b]:
        x = re.match(r'^  ([A-Za-z_0-9]+)\(.*\) \{$', l)
        if x: cur = x.group(1); m[cur] = []
        elif cur: m[cur].append(l)
    return {k: '\n'.join(v) for k, v in m.items()}

def blok(s, bas, kapa=r'\n\};'):
    i = s.find(bas)
    if i < 0: return ''
    m = re.search(kapa, s[i:]); return s[i:i + (m.start() if m else 50000)]

def cikar():
    s = oku('kaynak/oyun.js') + '\n' + oku('kaynak/arayuz.js')
    oy = oku('kaynak/oyun.js'); L, ar = sahne_araliklari(oy); X = {}
    X['sahneler'] = sorted(ar)
    X['yontem'] = {ad: yontemler(L, a, b) for ad, (a, b) in ar.items()}
    # --- girdi işleyicileri: sahne bazında sayım
    desen = {'pointerdown': r'"pointerdown"', 'pointermove': r'"pointermove"', 'pointerup': r'"pointerup"', 'wheel': r'"wheel"', 'pinch': r'\bpinch\b',
             'drag': r'\bdrag\b|setDraggable|"drag"', 'zoom': r'setZoom\(|zoomTo\(', 'geri_tusu': r'backButton', 'gorunurluk': r'visibilitychange|"hidden"|"blur"|appStateChange',
             'yeniden_boyut': r'"resize"|orientation', 'cift_dokunma': r'dblclick|doubletap|ciftDokun', 'uzun_basma': r'uzunBasma|longpress|holdTime|basiliTut', 'klavye': r'"keydown'}
    X['isleyici'] = {}
    for h, rx in desen.items():
        d = {}
        for ad, (a, b) in ar.items():
            n = len(re.findall(rx, '\n'.join(L[a:b])))
            if n: d[ad] = n
        glob_n = len(re.findall(rx, oy)) - sum(d.values())
        if glob_n > 0: d['(sahne dışı)'] = glob_n
        X['isleyici'][h] = d
    # --- haritalar
    tablo = blok(oy, 'var TABLO = {')
    X['tablo'] = sorted(set(re.findall(r'\n  (harita_[a-z0-9_]+): \{', tablo)))
    sefer = blok(oy, '  SEFER = {', r'\n  \},')
    X['bolumler'] = sorted(int(x) for x in re.findall(r'\n    (\d+): \{', sefer)) + [99]
    X['hava_kale'] = sorted(re.findall(r'assets/(kale_buyuk_(?:gece|kis|firtina))\.webp', ' '.join(os.listdir(yol('assets'))) and ' '.join('assets/' + f for f in os.listdir(yol('assets')))))
    X['kizilay'] = 'KIZILAY_ID' in oy
    kz = re.search(r'var KIZILAY_ID = (\d+)', oy)
    if kz: X['bolumler'] = X['bolumler'] + [int(kz.group(1))]
    # --- varlıklar
    X['kule'] = sorted(re.findall(r'\n  ([A-Za-z0-9_]+): \{', blok(oy, 'var oe = {')))
    X['dusman'] = sorted(set(re.findall(r'"?id"?: "(\w+)",\s+"?nameKey"?: "enemy\.\1"', oy)))
    X['kahraman'] = sorted(set(re.findall(r'^ganimet_([a-z]+)_(?:silah|zirh|tilsim)', ' '.join(os.listdir(yol('assets'))).replace(' ', '\n'), re.M)))
    X['ganimet'] = sorted(f[:-5] for f in os.listdir(yol('assets')) if f.startswith('ganimet_') and f.endswith('.webp'))
    X['ambiyans'] = sorted(os.path.basename(f)[:-4] for f in glob.glob(yol('canli', 'amb_*.mp4')))
    X['video'] = sorted(os.path.relpath(f, KOK).replace('\\', '/') for f in glob.glob(yol('canli', '*.mp4')) + glob.glob(yol('acilis', '*.mp4')))
    X['ses'] = sorted(os.path.basename(f) for f in glob.glob(yol('ses', '*.mp3')))
    X['ktx'] = set(re.findall(r'"assets/([a-z0-9_]+)\.webp":"assets/ktx/', oy))
    X['anim_sayfa'] = sorted(f[5:-5] for f in os.listdir(yol('assets')) if f.startswith('anim_') and f.endswith('.webp'))
    ilk = re.findall(r'new(Towers|Enemies): \[([^\]]*)\]', oy)[:4]
    X['ilk_kule'] = sorted({x for t, v in ilk if t == 'Towers' for x in re.findall(r'"(\w+)"', v)})
    X['ilk_dusman'] = sorted({x for t, v in ilk if t == 'Enemies' for x in re.findall(r'"(\w+)"', v)})
    # --- gerileme / geçit adları
    g = oku('araclar/gerileme.py')
    X['kontrol_adlari'] = set(re.findall(r"(?:^|\n)\s*(?:@kontrol|var|yok|ana)\('([a-z0-9_]+)'", g)) | set(re.findall(r"\('(t_[a-z0-9_]+)',", g))
    X['tarayici_kontrol'] = set(re.findall(r"\('(t_[a-z0-9_]+)',", g))
    kg = oku('araclar/kalite_gecidi.py')
    i = kg.find('HARITA = ['); j = kg.find('\n]', i)
    X['gecit_harita'] = re.findall(r"\('([a-z0-9_]+)', ", kg[i:j])
    i = kg.find('SAVAS = ['); j = kg.find('\n]', i)
    X['gecit_savas'] = re.findall(r"\('([a-z0-9_]+)', \d+,", kg[i:j])
    X['gecit_sinif'] = set(re.findall(r"'(\w+)'", (re.search(r"SINIFLAR = \[([^\]]*)\]", kg) or [0, ''])[1]))
    X['gecit_diller'] = re.search(r"DILLER = \(sys\.argv\[1\] if len\(sys\.argv\) > 1 else '([^']*)'", kg).group(1).split(',') if 'DILLER =' in kg else []
    X['gecit_boylar'] = re.search(r"BOYLAR = \(sys\.argv\[2\] if len\(sys\.argv\) > 2 else '([^']*)'", kg).group(1).split(',') if 'BOYLAR =' in kg else []
    X['profil_idleri'] = set(re.findall(r'(?m)^([POT]\d+)\b', oku('notlar/kullanici_goz_profili.md')))
    X['kayit'] = joku('araclar/kalite_kayit.json')
    X['yuvalar'] = joku('araclar/yuvalar.json')
    return X

# ============================================================== 2. EKSENLER (ANAYASA'DAN OKUNUR)
HAL_TANIM = {  # ANAYASA belirteci -> eksen değerleri
    'boş/dolu': ['bos', 'dolu'], 'kısa/uzun TR-EN': ['kisa_tr', 'uzun_tr', 'kisa_en', 'uzun_en'], 'küçük/büyük sayı': ['kucuk_sayi', 'buyuk_sayi'],
    'kilitli/açık': ['kilitli', 'acik'], 'animasyon ortası': ['anim_orta']}
EYLEM_TANIM = {
    'dokunma': ['dokunma'], 'sürükleme': ['surukleme'], 'iki parmak yakın/uzak UÇLARI': ['pinch_yakin_uc', 'pinch_uzak_uc'], 'kaydırma sınırları': ['kaydirma_siniri'],
    'çift dokunma': ['cift_dokunma'], 'uzun basma': ['uzun_basma'], 'geri tuşu': ['geri_tusu'], 'arka plan/ön plan': ['arka_plan', 'on_plan'], 'bildirim': ['bildirim'], 'ekran çevirme': ['ekran_cevirme']}
CIHAZ_TANIM = {'çentik iki yanda': ['centik_sol', 'centik_sag'], '30/60/120 Hz': ['hz30', 'hz60', 'hz120'], 'düşük bellek': ['dusuk_bellek'], 'çevrimdışı': ['cevrimdisi']}

def eksenler():
    a = oku('ANAYASA.md'); e = {'kaynak': 'ANAYASA.md §0b-1, §2'}
    satir = re.search(r'1\. \*\*Durum matrisi[^\n]*', a)
    s = satir.group(0) if satir else ''
    def liste(rx): m = re.search(rx, s); return [t.strip() for t in re.split(r',\s*(?![^()]*\))', m.group(1))] if m else []
    e['hal_belirtec'] = liste(r'her hâl \(([^)]*)\)'); e['eylem_belirtec'] = liste(r'her oyuncu eylemi \(([^)]*)\)'); e['cihaz_belirtec'] = liste(r'her cihaz koşulu \(([^)]*)\)')
    # ekran oranları §2: 932×430 + 844×390 + 16:9 (667×375) + iPad 4:3
    p2 = re.search(r'Her ekran: ([^\n]*)', a); oran = []
    if p2:
        oran = [f'{w}x{h}' for w, h in re.findall(r'(\d{3,4})×(\d{3})', p2.group(1))]
        if 'iPad' in p2.group(1): oran.append('1024x768')
    e['oranlar'] = oran
    bil = []
    def coz(bel, tanim):
        out = []
        for t in bel:
            if t in tanim: out += tanim[t]
            elif t.startswith('4 ekran oranı'): continue  # oranlar §2'den gelir
            else: out.append('bilinmeyen:' + t); bil.append(t)
        return out
    e['hal'] = coz(e['hal_belirtec'], HAL_TANIM); e['eylem'] = coz(e['eylem_belirtec'], EYLEM_TANIM); e['cihaz'] = coz(e['cihaz_belirtec'], CIHAZ_TANIM); e['bilinmeyen'] = bil
    return e

# ============================================================== 3. SATIRLAR (kodun kendisinden)
# ekran satırı: (id, sahne, grup, yontem(Map/Hud/... yöntem adı) ) — geçit adları koddan; kod-tek satırlar yöntem varlığı doğrulanarak
GEC_YONTEM = {  # geçit ekran adı -> (sahne, yöntem)
    'harita': ('Map', 'create'), 'takvim': ('Map', 'takvimAc'), 'kahraman': ('Map', 'heroPanel'), 'canta': ('Map', 'cantaPanel'), 'canta_dolu': ('Map', 'cantaPanel'),
    'emanet': ('Map', 'sanSalonu'), 'run': ('Map', 'sanSalonu'), 'ustalik': ('Map', 'sanSalonu'), 'basarim': ('Map', 'sanSalonu'), 'run_sec': ('Map', 'sanSalonu'),
    'magaza_hazine': ('Map', 'magaza'), 'magaza_ayricalik': ('Map', 'magaza'), 'magaza_teklif': ('Map', 'magaza'), 'magaza_teklif_doldu': ('Map', 'magaza'),
    'zafer_teklifi': ('Map', 'zaferTeklifi'), 'etkinlik': ('Map', 'etkinlikler'), 'etkinlik_kilit': ('Map', 'etkinlikler'), 'etkinlik_talim': ('Map', 'etkinlikler'), 'ayarlar': ('Map', 'settings'),
    'tac_agaci': ('Map', 'tacAgaci'), 'brifing_1': ('Map', 'stagePanel'), 'brifing_5': ('Map', 'stagePanel'), 'brifing_16': ('Map', 'stagePanel'), 'brifing_32': ('Map', 'stagePanel'),
    'vakayiname': ('Map', 'vakayiname'), 'detay_aldric': ('Map', 'heroDetay'), 'detay_sarya': ('Map', 'heroDetay'), 'detay_thorgar': ('Map', 'heroDetay'), 'detay_velmora': ('Map', 'heroDetay'),
    'guc': ('Map', 'gucPanel'), 'mini_ors': ('Map', 'miniOrs'), 'mini_okcu': ('Map', 'miniOkcu'), 'mini_mahzen': ('Map', 'miniMahzen'), 'secim': ('Map', 'secimPanel'),
    'reklam': ('Map', 'openModal'), 'murekkep': ('Map', 'inkPanel'),
    'savas': ('Battle', 'create'), 'duraklat': ('Hud', 'openPause'), 'yeni_dusman': ('Hud', 'newEnemyCard'), 'zafer': ('Hud', 'raporPanel'), 'zafer_basarim': ('Hud', 'raporPanel'),
    'yenilgi': ('Hud', 'raporPanel'), 'sonsuz': ('Battle', 'create'), 'perde_karti': ('Hud', 'perdeKart'), 'emanet_toreni': ('Hud', 'emanetToreni'), 'kisla_bilgi': ('Hud', 'towerInfo'),
    'dal_bilgi': ('Hud', 'towerInfo'), 'konusma': ('Hud', 'dialogue'), 'sonsuz_son': ('Hud', 'sonsuzSon'), 'kule_bilgi': ('Hud', 'towerInfo'), 'ikinci_sans': ('Hud', 'ikinciSansSor'),
    'kule_menu': ('Battle', 'openTowerMenu'), 'kur_menu': ('Battle', 'openBuildMenu'), 'kur_secili': ('Battle', 'openBuildMenu')}
# kod-tek satırlar (geçit listesinde karşılığı yok): (id, sahne, yöntem)
KOD_TEK = [('acilis_ana', 'Opening', 'anaSahne'), ('acilis_bilgi', 'Opening', 'anaBilgiPenceresi'), ('acilis_video', 'Opening', 'playIntro'),
           ('intro_kimlik', 'Intro', 'stepIdentity'), ('intro_ad', 'Intro', 'stepName'), ('intro_kahraman', 'Intro', 'stepHero'),
           ('harita_vaka_tomari', 'Map', 'vakaTomari'), ('harita_rehber', 'Map', 'rehberKontrol'), ('harita_faz2_penceresi', 'Map', 'phase2Popup'), ('harita_toast', 'Map', 'toast'),
           ('savas_kule_karti', 'Hud', 'towerCard'), ('savas_mabet_secimi', 'Hud', 'mabetSecimi'), ('savas_ogretici', 'Hud', 'startBasicsTutorial'), ('savas_boss_seridi', 'Hud', 'showBoss'),
           ('savas_dal_seridi', 'Hud', 'showBranchStrip'), ('savas_ust_cubuk', 'Hud', 'buildTopBar'), ('savas_dalga_dugmesi', 'Hud', 'buildWaveButton'), ('savas_kahraman_paneli', 'Hud', 'buildHeroPanel'),
           ('savas_dalga_uyarisi', 'Hud', 'dalgaUyari'), ('savas_duyuru', 'Hud', 'duyuru'), ('savas_toast', 'Hud', 'toast'), ('savas_bomba_dugmesi', 'Hud', 'bombaDugmesi'), ('savas_boru', 'Hud', 'boruYeri')]
# ilk 10 dk: (satır, ilk10dk.md içinde aranan anahtar sözcük) -> sözcük belgede yoksa satır öncelik 0 olmaz (belgeden türetme)
ILK10_ANAHTAR = [('acilis_ana', 'BAŞLA'), ('acilis_video', 'video'), ('acilis_bilgi', 'BAŞLA'), ('savas', 'Savaş'), ('yeni_dusman', 'yeni düşman'), ('konusma', 'Konsey'), ('savas_ogretici', 'Öğretici'),
                 ('kur_menu', 'Kışla'), ('kule_menu', 'yükseltme'), ('savas_dalga_dugmesi', 'dalga'), ('savas_ust_cubuk', 'Savaş'), ('savas_kule_karti', 'kule'), ('savas_kahraman_paneli', 'kahraman'),
                 ('zafer', 'ZAFER'), ('perde_karti', 'perde'), ('intro_kimlik', 'kimlik'), ('intro_ad', 'krallık adı'), ('intro_kahraman', 'kahraman'), ('harita', 'Harita'),
                 ('harita_rehber', 'rehber'), ('brifing_1', 'brifing'), ('savas_boru', 'boru'), ('savas_toast', 'ödül'), ('savas_dalga_uyarisi', 'dalga'), ('harita_vaka_tomari', 'Vakayiname')]

def satirlar(X):
    doc = oku('notlar/tasarim/ilk10dk.md'); ilk10 = {a for a, k in ILK10_ANAHTAR if k.lower() in doc.lower()}
    gec = set(X['gecit_harita']) | set(X['gecit_savas']); R = []
    for ad in sorted(gec):
        sahne, y = GEC_YONTEM.get(ad, ('?', None))
        R.append({'id': ad, 'sahne': sahne, 'yontem': y, 'gecit': True, 'ilk10': ad in ilk10 or ad == 'savas'})
    for ad, sahne, y in KOD_TEK:
        var = y in X['yontem'].get(sahne, {})
        R.append({'id': ad, 'sahne': sahne, 'yontem': y, 'gecit': False, 'ilk10': ad in ilk10, 'kodda_yok': not var})
    bilinen = {(r['sahne'], r['yontem']) for r in R}
    # kodda bulunup listede olmayan pencere yöntemleri: otomatik satır (yeni pencere eklenince matris kendiliğinden büyür)
    for sahne in ('Map', 'Hud', 'Intro', 'Opening', 'Battle'):
        for y, g in X['yontem'].get(sahne, {}).items():
            if (sahne, y) in bilinen or y in ('constructor', 'create', 'init', 'preload', 'update', 'arkaHazirsa', 'openModal'): continue
            if re.search(r'this\.openModal\(|this\.modal\(|this\.pencereAc\(', g) and not y.startswith('open'):
                R.append({'id': f'{sahne.lower()}_{y}_yeni', 'sahne': sahne, 'yontem': y, 'gecit': False, 'ilk10': False, 'yeni_bulundu': True})
    GEC_ICINDE = {'savas_ust_cubuk': 'savas', 'savas_dalga_dugmesi': 'savas', 'savas_kahraman_paneli': 'savas', 'savas_boru': 'savas'}  # HUD parçaları 'savas' geçit karesinde görünür ve ölçülür
    for r in R:
        if r['id'] in GEC_ICINDE and GEC_ICINDE[r['id']] in gec: r['gecit'] = True; r['gecit_ici'] = GEC_ICINDE[r['id']]
    for r in R:
        g = X['yontem'].get(r['sahne'], {}).get(r['yontem'] or '', '')
        r['dugme'] = len(re.findall(r'Dugme\(|MenuDugme\(|menuDugme\(|\bF\(|setInteractive\(', g)) if g else None
        r['pencere'] = bool(re.search(r'openModal|modal\(|pencereAc', g)) or r['id'] in ('duraklat', 'zafer', 'yenilgi', 'konusma')
    return sorted(R, key=lambda r: r['id'])

# ============================================================== 4. KONTROL GEÇERLİLİĞİ
class Kanit:
    def __init__(s, X):
        s.X = X; s.olc = {} if os.environ.get('MATRIS_KANITSIZ') == '1' else joku('notlar/inceleme/matris_olc.json')
    def gecerli(s, c):
        """-> (geçerli, tür)"""
        t, _, a = c.partition(':'); X = s.X
        if t == 'k': return a in X['kontrol_adlari'], ('olc' if a in X['tarayici_kontrol'] else 'imza')
        if t == 'g': return a in X['gecit_sinif'] or a == '*', 'olc'
        if t == 'a': return os.path.exists(yol(a)), 'arac'
        if t == 'z': return a in X['profil_idleri'], 'goz'
        if t == 'c': return a in X['profil_idleri'], 'cihaz'
        if t == 'm': return a.split('/')[0] in s.olc and bool(s.olc[a.split('/')[0]]), 'olc'
        return False, ''

def hucre(K, id, aile, satir, sutun, ctl, oncelik, na=None, not_=''):
    h = {'id': id, 'aile': aile, 'satir': satir, 'sutun': sutun, 'oncelik': oncelik}
    if na: h.update(durum='na', neden=na); return h
    gecerli = []; gecersiz = []; turler = []
    for c in ctl:
        ok, t = K.gecerli(c)
        (gecerli if ok else gecersiz).append(c)
        if ok: turler.append(t)
    h['durum'] = 'kapsanan' if gecerli else 'bos'
    h['kontrol'] = gecerli
    if gecersiz: h['gecersiz'] = gecersiz
    if turler: h['tur'] = 'olc' if 'olc' in turler else 'imza' if 'imza' in turler else 'arac' if 'arac' in turler else 'goz' if 'goz' in turler else 'cihaz'
    if not_: h['not'] = not_
    return h

# ============================================================== 5. KURALLAR (hücre -> kontrol)
PARA_EKRAN = {'harita', 'kahraman', 'canta', 'canta_dolu', 'guc', 'tac_agaci', 'takvim', 'emanet', 'run', 'ustalik', 'basarim', 'run_sec', 'magaza_hazine', 'magaza_ayricalik', 'magaza_teklif',
              'magaza_teklif_doldu', 'zafer_teklifi', 'zafer', 'zafer_basarim', 'yenilgi', 'etkinlik', 'etkinlik_kilit', 'etkinlik_talim', 'savas', 'sonsuz', 'sonsuz_son'}
LISTE_EKRAN = {'canta', 'canta_dolu', 'emanet', 'run', 'ustalik', 'basarim', 'run_sec', 'magaza_hazine', 'magaza_ayricalik', 'magaza_teklif', 'magaza_teklif_doldu', 'vakayiname', 'etkinlik', 'etkinlik_kilit',
               'etkinlik_talim', 'takvim', 'kahraman', 'tac_agaci', 'secim', 'harita', 'mini_ors', 'mini_okcu', 'mini_mahzen', 'zafer_teklifi'}
BOS_VARYANT = {'canta': 'canta (boş) ↔ canta_dolu', 'canta_dolu': 'canta_dolu', 'magaza_teklif': 'magaza_teklif ↔ magaza_teklif_doldu', 'magaza_teklif_doldu': 'magaza_teklif_doldu',
               'zafer_teklifi': 'P().magaza={} (teklif yok)', 'mini_ors': 'P().mini={}', 'mini_okcu': 'P().mini={}', 'mini_mahzen': 'P().mini={}'}
KILIT_EKRAN = {'harita', 'brifing_1', 'brifing_5', 'brifing_16', 'brifing_32', 'kahraman', 'detay_aldric', 'detay_sarya', 'detay_thorgar', 'detay_velmora', 'tac_agaci', 'emanet', 'run', 'ustalik',
               'basarim', 'run_sec', 'magaza_ayricalik', 'etkinlik', 'etkinlik_kilit', 'etkinlik_talim', 'mini_ors', 'mini_okcu', 'mini_mahzen', 'vakayiname', 'kur_menu', 'kule_menu', 'kur_secili', 'takvim', 'guc',
               'savas_kule_karti', 'savas_mabet_secimi', 'secim', 'intro_kahraman'}
SAYI_YOK = {'ayarlar', 'konusma', 'perde_karti', 'yeni_dusman', 'acilis_ana', 'acilis_bilgi', 'acilis_video', 'intro_kimlik', 'intro_ad', 'intro_kahraman', 'harita_toast', 'savas_toast',
            'savas_duyuru', 'harita_rehber', 'harita_vaka_tomari', 'emanet_toreni', 'ikinci_sans', 'duraklat', 'murekkep', 'reklam'}

PARA_VAR = lambda i: i in PARA_EKRAN

def kural_hal(r, hal, X, mr):
    """hâl hücresi: (ctl, na_nedeni)"""
    i = r['id']; gec = r['gecit']; c = []
    gec_dil = lambda d: gec and d in X['gecit_diller']
    if hal in ('bos', 'dolu') and i not in LISTE_EKRAN and not i.startswith('savas'):
        if hal == 'bos' and not r['pencere'] and not gec: return [], 'tek durumlu (liste/boş durum yok)'
    if hal == 'dolu':
        if gec: c += ['g:*', 'k:t_eksik_doku']
        if i == 'harita': c += ['k:t_anlasilirlik_harita']
    elif hal == 'bos':
        if i in BOS_VARYANT: c += ['g:*']
        if i == 'harita': c += ['a:araclar/kayit_denetimi.py', 'a:araclar/ilk_kez_oynayan.py']
        if i in ('savas', 'savas_ust_cubuk'): c += ['a:araclar/ilk10dk_olc.py']
        if i in ('intro_kimlik', 'intro_ad', 'intro_kahraman', 'acilis_ana'): c += ['a:araclar/ilk10dk_olc.py']
        if i in ('ayarlar', 'duraklat', 'zafer', 'zafer_basarim', 'yenilgi', 'sonsuz', 'brifing_1', 'brifing_5', 'brifing_16', 'brifing_32', 'detay_aldric', 'detay_sarya', 'detay_thorgar', 'detay_velmora', 'guc', 'konusma', 'perde_karti', 'yeni_dusman', 'ikinci_sans', 'kule_bilgi', 'kisla_bilgi', 'dal_bilgi', 'emanet_toreni', 'sonsuz_son', 'murekkep', 'reklam', 'run_sec', 'kur_secili', 'kur_menu', 'kule_menu') or r['sahne'] == 'Hud' and not gec:
            return [], 'tek durumlu (boş durum yok)'
    elif hal in ('kisa_tr', 'kisa_en'):
        d = hal[-2:]
        if gec_dil(d): c += ['g:tasma', 'k:ceviri_esit']
        if r['sahne'] == 'Opening' or r['sahne'] == 'Intro': c += ['a:araclar/ilk10dk_olc.py'] if d == 'tr' else []
    elif hal in ('uzun_tr', 'uzun_en'):
        if gec_dil(hal[-2:]) and varyant_var('uzun'): c += ['g:*', 'a:araclar/kalite_kayit_uzun.json']
    elif hal == 'kucuk_sayi':
        if i in SAYI_YOK: return [], 'ekranda sayı yok'
        if i == 'harita': c += ['a:araclar/kayit_denetimi.py']
        if gec and varyant_var('kilitli'): c += ['g:*', 'a:araclar/kalite_kayit_kilitli.json']
        if i in ('savas', 'savas_ust_cubuk', 'savas_dalga_dugmesi', 'savas_kule_karti'): c += ['a:araclar/ilk10dk_olc.py']
    elif hal == 'buyuk_sayi':
        if i in SAYI_YOK: return [], 'ekranda sayı yok'
        if gec and i in PARA_EKRAN and any(isinstance(v, (int, float)) and v >= 99999 for v in (X['kayit'].get('treasure'), X['kayit'].get('diamonds'))): c += ['g:tasma', 'g:plakasiz_sayi']
        if i in ('zafer', 'zafer_basarim'): c += ['g:tasma']
    elif hal == 'kilitli':
        if i not in KILIT_EKRAN: return [], 'kilit kavramı yok'
        if gec and varyant_var('kilitli'): c += ['g:*', 'a:araclar/kalite_kayit_kilitli.json']
        if i == 'etkinlik_kilit' and gec: c += ['g:*']  # F54: gate ekranı kilitli kartları (progress yok) koşar
        if i == 'harita': c += ['k:t_anlasilirlik_harita']
        if i in ('kahraman', 'detay_aldric', 'detay_sarya', 'detay_thorgar', 'detay_velmora'): c += ['k:kahraman_rozet_kilitli']
        if i in ('harita', 'tac_agaci', 'brifing_1', 'kahraman'): c += ['k:kilit_acilis']
    elif hal == 'acik':
        if i not in KILIT_EKRAN: return [], 'kilit kavramı yok'
        if gec: c += ['g:*']
    elif hal == 'anim_orta':
        if r['sahne'] == 'Map' and r['pencere'] and gec: c += ['k:t_titreme', 'a:araclar/kare_izci.py']
        elif r['sahne'] in ('Hud', 'Battle') and gec: c += ['a:araclar/dogrusal.py', 'a:araclar/kare_izci.py']
        elif r['sahne'] in ('Opening', 'Intro'): c += ['a:araclar/akis_perf.py']
        elif i == 'harita': c += ['a:araclar/akis_perf.py']
    elif hal.startswith('bilinmeyen:'): pass
    return c, None

def kural_oran(r, oran, X, mr, cihaz):
    c = []; i = r['id']
    if oran in ('centik_sol', 'centik_sag'): return ['k:b4_guvenli_alan', 'c:T13'], None
    if oran in X['gecit_boylar'] and r['gecit']: return ['g:*', 'k:b4_guvenli_alan'], None
    ev = mr.get('oran', {})
    if oran in ('932x430', '844x390', '667x375', '1024x768'):
        harita_anahtar = {'harita': 'Map', 'savas': 'Battle1', 'duraklat': 'Duraklat', 'sonsuz': 'Battle32'}.get(i)
        if harita_anahtar and f'{harita_anahtar}@{oran}' in ev: return ['m:oran'], None
    return c, None

def kural_eylem(ctx, e, X):
    """bağlam × eylem: (ctl, na)"""
    sahne = {'opening': 'Opening', 'intro': 'Intro', 'harita_dunya': 'Map', 'harita_pencere': 'Map', 'savas_saha': 'Battle', 'savas_menu': 'Battle', 'hud_serit': 'Hud', 'hud_pencere': 'Hud'}[ctx]
    isl = X['isleyici']
    var = lambda h: isl.get(h, {}).get(sahne, 0) > 0
    if e == 'surukleme' and not var('drag') and not var('pointermove'): return [], f'{sahne} sahnesinde sürükleme işleyicisi yok'
    if e in ('pinch_yakin_uc', 'pinch_uzak_uc') and not var('pinch'): return [], f'{sahne} sahnesinde iki parmak işleyicisi yok'
    if e == 'kaydirma_siniri' and not (var('drag') or var('wheel')): return [], f'{sahne} sahnesinde kaydırma yok'
    if ctx in ('savas_menu', 'hud_serit', 'hud_pencere') and e in ('surukleme', 'pinch_yakin_uc', 'pinch_uzak_uc', 'kaydirma_siniri'): return [], 'menü/şerit üstünde sahne hareketi yok (dokunma arkadaki sahneye geçmemeli: dokunma hücresinde)'
    c = []
    ek = 'a:araclar/ek_denetim.py'
    if e == 'dokunma':
        if ctx in ('harita_pencere', 'hud_pencere', 'hud_serit', 'savas_menu'): c += [ek, 'a:araclar/dokunma_olcu.py']
        if ctx == 'harita_dunya': c += ['k:t_anlasilirlik_harita', 'a:araclar/dokunma_olcu.py']
        if ctx == 'savas_saha': c += ['k:t_anlasilirlik_savas', 'k:boru_menu_gizli']
        if ctx in ('opening', 'intro'): c += ['a:araclar/ilk10dk_olc.py']
    elif e == 'surukleme':
        if ctx == 'savas_saha': c += ['a:araclar/cokdokunus_denetimi.py', 'a:araclar/akis_perf.py']
        if ctx == 'harita_dunya': c += ['a:araclar/akis_perf.py']
        if giris_var(ctx, 'surukleme'): c += ['m:giris']
    elif e == 'pinch_yakin_uc' or e == 'pinch_uzak_uc':
        c += ['k:uzaklasma', 'a:araclar/cokdokunus_denetimi.py']
    elif e == 'kaydirma_siniri':
        if ctx == 'savas_saha': c += ['a:araclar/cokdokunus_denetimi.py']
        if giris_var(ctx, 'kaydirma_siniri'): c += ['m:giris']
    elif e in ('cift_dokunma', 'uzun_basma'):
        if giris_var(ctx, e): c += ['m:giris']
    elif e == 'geri_tusu':
        c += ['k:geri_tusu_bagli', 'k:geri_ust_katman']
        if ctx in ('harita_pencere', 'hud_pencere'): c += ['k:t_geri_tusu']
        if ctx in ('opening', 'intro'): c = []
    elif e in ('arka_plan', 'on_plan'):
        c += ['k:dongu_bekcisi', 'k:isaretci_sifirla', 'a:araclar/kesinti_denetimi.py']
        if ctx in ('harita_pencere', 'hud_pencere'): c += ['k:doku_birakma_destroy']
    elif e == 'bildirim':
        c += ['k:bildirim_pencere_bekler', 'c:T14']
    elif e == 'ekran_cevirme':
        c += ['k:b4_guvenli_alan', 'c:T13']
    return c, None

def giris_var(ctx, e):
    """matris_olc.py giris kanıtında '<bağlam>|<eylem>...' anahtarı var mı (savas_menu, savas_saha ölçümünün içinde açılır)"""
    ctx = 'savas_saha' if ctx == 'savas_menu' else ctx
    j = joku('notlar/inceleme/matris_olc.json').get('giris', {})
    return any(k.startswith(f'{ctx}|{e}') for k in j)

# ============================================================== 6. MATRİS ÜRETİMİ
def siluet_var(tur, id):
    j = joku('notlar/inceleme/matris_olc.json').get('siluet', {})
    return any(k.startswith(f'{tur}:{id}@') and 'olculemedi' not in ''.join(v.get('bulgu', [])) for k, v in j.items())

def varyant_var(v):
    """kalite_gecidi içerik varyantı koşulmuş mu (mandal dosyasında '<dil>+<v>_<boy>' anahtarı)"""
    return any(('+' + v + '_') in k for k in joku('araclar/gecit_mandal.json'))

def uret():
    X = cikar(); E = eksenler(); R = satirlar(X); K = Kanit(X); mr = K.olc; H = []
    ek = lambda *a, **k: H.append(hucre(K, *a, **k))
    # ---- A: ekran/pencere × hâl
    for r in R:
        for hal in E['hal']:
            ctl, na = kural_hal(r, hal, X, mr)
            ek(f"A|{r['id']}|{hal}", 'A ekran×hâl', r['id'], {'hal': hal}, ctl, 0 if r['ilk10'] else 1, na=na)
    # ---- B: ekran × ekran oranı / çentik
    for r in R:
        for o in E['oranlar'] + [x for x in E['cihaz'] if x.startswith('centik')]:
            ctl, na = kural_oran(r, o, X, mr, E['cihaz'])
            ek(f"B|{r['id']}|{o}", 'B ekran×oran', r['id'], {'oran': o}, ctl, 0 if r['ilk10'] else 1, na=na)
    # ---- H: ekran (düğmeli) × düğme özelliği
    for r in R:
        if not r['dugme'] and not r['gecit']: continue
        for ozellik, ctl in (('hedef_boyu', ['a:araclar/dokunma_olcu.py', 'a:araclar/ek_denetim.py']), ('basis_ses_geri_bildirim', ['a:araclar/ek_denetim.py', 'k:s4_ses_en_cok_3']),
                             ('cift_tetik_ve_basili_takilma', ['a:araclar/cokdokunus_denetimi.py', 'a:araclar/ek_denetim.py']), ('plaka_yazi_oturma', ['g:yuva', 'g:dugme_cerceve'])):
            ok = r['gecit'] or (ozellik == 'hedef_boyu' and r['dugme'])
            ek(f"H|{r['id']}|{ozellik}", 'H düğme', r['id'], {'ozellik': ozellik}, ctl if ok else [], 0 if r['ilk10'] else 1)
    # ---- C: sahne × cihaz koşulu (sistem)
    BAT = {'Battle', 'Hud'}
    for sah in X['sahneler']:
        if sah in ('Arka',): continue
        for cz in [c for c in E['cihaz'] if not c.startswith('centik')]:
            ctl = []
            if cz.startswith('hz'): ctl = ['a:araclar/hz_denetimi.py', 'c:T12'] if sah in BAT else ['c:T12']
            elif cz == 'dusuk_bellek': ctl = ['a:araclar/cihaz_matris.py', 'a:araclar/gpu_doku.py'] if sah in ('Opening', 'Map', 'Battle', 'Hud') else []
            elif cz == 'cevrimdisi': ctl = ['a:araclar/cevrimdisi_denetimi.py'] if sah in ('Map', 'Battle', 'Hud') else ['k:sw_capacitor'] if sah in ('Opening', 'Boot') else []
            ek(f"C|{sah}|{cz}", 'C sahne×cihaz', sah, {'cihaz': cz}, ctl, 0 if sah in ('Opening', 'Boot', 'Battle', 'Hud', 'Intro', 'Map') else 1)
    # ---- D: bağlam × eylem
    for ctx in ('opening', 'intro', 'harita_dunya', 'harita_pencere', 'savas_saha', 'savas_menu', 'hud_serit', 'hud_pencere'):
        for e in E['eylem']:
            ctl, na = kural_eylem(ctx, e, X)
            ek(f"D|{ctx}|{e}", 'D bağlam×eylem', ctx, {'eylem': e}, ctl, 0, na=na)
    # ---- I: arka plan / ön plan (uygulama yaşam döngüsü) × alt sistem
    ALT = [('savas_duraklatma', ['k:dongu_bekcisi', 'a:araclar/kesinti_denetimi.py'], ['k:dongu_bekcisi', 'a:araclar/kesinti_denetimi.py']),
           ('ses_muzik_sfx', ['k:bekciler_kurulu'], ['k:ses_resume_reddi', 'k:bekciler_kurulu', 'c:T15']),
           ('zamanlayici_oyun_saati', ['a:araclar/kesinti_denetimi.py'], ['a:araclar/kesinti_denetimi.py', 'k:gunluk_odul_saat']),
           ('video_ve_ambiyans', [], ['k:uygulama_siyah_video']),
           ('kayit_yazma_geri_yukleme', ['k:kayit_aynasi'], ['k:kayit_onar', 'k:kayit_aynasi', 'a:araclar/kayit_denetimi.py']),
           ('pencere_ve_perde_durumu', ['a:araclar/kesinti_denetimi.py'], ['a:araclar/kesinti_denetimi.py']),
           ('isaretci_takili_basili', [], ['k:isaretci_sifirla']),
           ('reklam_satin_alma_yarida', ['c:T18'], ['c:T18', 'k:giris_odulu_reklamsiz']),
           ('bildirim_seridi_basarim', ['k:bildirim_pencere_bekler'], ['k:bildirim_pencere_bekler'])]
    for ad, arka, on in ALT:
        ek(f'I|{ad}|arka_plan', 'I yaşam döngüsü', ad, {'gecis': 'arka_plan'}, arka, 0 if ad in ('savas_duraklatma', 'ses_muzik_sfx', 'video_ve_ambiyans') else 1)
        ek(f'I|{ad}|on_plan', 'I yaşam döngüsü', ad, {'gecis': 'on_plan'}, on, 0 if ad in ('savas_duraklatma', 'ses_muzik_sfx', 'video_ve_ambiyans') else 1)
    # ---- E: harita × kamera ucu × ekran oranı
    kam = mr.get('kamera', {}); ILK_B = {1, 2}
    for b in X['bolumler']:
        for uc in ('uzak', 'yakin'):
            for o in E['oranlar']:
                ek(f'E|{b}|{uc}|{o}', 'E kamera ucu', f'bolum_{b}', {'uc': uc, 'oran': o}, ['m:kamera'] if f'{b}@{o}' in kam and uc in kam[f'{b}@{o}'] else [], 0 if b in ILK_B else 1)
    # ---- F: harita görseli × 4 kontrol (§0b-2): kapı-yol, kenar/harita dışı, yuva düzeni, iki kale görünümü
    kapi_ev = mr.get('kapi_yol', {})
    tab_kam = collections.defaultdict(dict)  # tablo anahtarı -> {oran: kayıt}
    for k, v in kam.items():
        bo, _, orn = k.partition('@')
        if isinstance(v, dict) and v.get('tablo') is not None: tab_kam[v['tablo'] or ('bolum_' + bo)][orn] = v
    for t in X['tablo'] + ['harita_stage99_canli']:
        m = re.match(r'harita_stage(\d+)_(tam|donus|canli)', t); n = m.group(1) if m else t
        ilk = n in ('1', '2'); ev = tab_kam.get(t.replace('harita_', 'tablo_'), ((tab_kam.get('bolum_99') or {}) if n == '99' else {}))
        kenar = ['m:kamera'] if all(o in ev for o in E['oranlar']) else []
        ek(f'F|{t}|kapi_yol', 'F harita', t, {'kontrol': 'kapi_yol'}, ['m:kapi_yol'] if t in kapi_ev else [], 0 if ilk else 1)
        ek(f'F|{t}|kenar_harita_disi', 'F harita', t, {'kontrol': 'kenar_harita_disi'}, kenar, 0 if ilk else 1)
        ek(f'F|{t}|yuva_duzeni', 'F harita', t, {'kontrol': 'yuva_duzeni'}, ['m:kamera'] if any('yuva' in v for v in ev.values()) else [], 0 if ilk else 1)
        ek(f'F|{t}|iki_kale_gorunumu', 'F harita', t, {'kontrol': 'iki_kale_gorunumu'}, ['m:kale_gorunum'] if t in mr.get('kale_gorunum', {}) else [], 0 if ilk else 1)
    # ---- G: varlık × kendi kontrolleri (§0b-2)
    ktx = X['ktx']; ilkk = set(X['ilk_kule']); ilkd = set(X['ilk_dusman']); anim = X['anim_sayfa']
    def sikistirma(anahtar): return ['a:araclar/ktx_olcum.py'] if anahtar in ktx else []
    for k in X['kule']:
        o = 0 if k in ilkk else 1; sayfa = [a for a in anim if k in a or ('kule_' + k) in a]
        ek(f'G|kule|{k}|siluet_ayirt', 'G varlık', f'kule_{k}', {'kontrol': 'siluet_ayirt'}, ['a:araclar/kule_ayirt.py'], o)
        ek(f'G|kule|{k}|ayak_noktasi', 'G varlık', f'kule_{k}', {'kontrol': 'ayak_noktasi'}, ['k:anim_tanim_kilidi'] if sayfa else [], o)
        ek(f'G|kule|{k}|kenar_dolgusu', 'G varlık', f'kule_{k}', {'kontrol': 'kenar_dolgusu'}, ['a:araclar/anim_denetimi.py'] if sayfa else [], o)
        ek(f'G|kule|{k}|sikistirma_izi', 'G varlık', f'kule_{k}', {'kontrol': 'sikistirma_izi'}, ['a:araclar/ktx_olcum.py'] if ktx else [], o)
        ek(f'G|kule|{k}|dongu_dikisi', 'G varlık', f'kule_{k}', {'kontrol': 'dongu_dikisi'}, ['a:araclar/anim_denetimi.py'] if sayfa else [], o)
        ek(f'G|kule|{k}|kozmetik_gorunum', 'G varlık', f'kule_{k}', {'kontrol': 'kozmetik_gorunum'}, ['k:kozmetik_kurallari', 'a:araclar/kule_siluet.py'], 1)
    for d in X['dusman']:
        o = 0 if d in ilkd else 1; sayfa = [a for a in anim if d.lower() in a.replace('_', '').lower() or d.lower() in a.lower()]
        ek(f'G|dusman|{d}|siluet', 'G varlık', f'dusman_{d}', {'kontrol': 'siluet'}, ['m:siluet'] if siluet_var('dusman', d) else [], o)
        ek(f'G|dusman|{d}|ayak_noktasi', 'G varlık', f'dusman_{d}', {'kontrol': 'ayak_noktasi'}, ['k:anim_tanim_kilidi'], o)
        ek(f'G|dusman|{d}|kapi_noktasi', 'G varlık', f'dusman_{d}', {'kontrol': 'kapi_noktasi'}, ['m:kapi_yol'] if mr.get('kapi_yol') else [], o)
        ek(f'G|dusman|{d}|kenar_dolgusu', 'G varlık', f'dusman_{d}', {'kontrol': 'kenar_dolgusu'}, ['a:araclar/anim_denetimi.py'], o)
        ek(f'G|dusman|{d}|sikistirma_izi', 'G varlık', f'dusman_{d}', {'kontrol': 'sikistirma_izi'}, ['a:araclar/ktx_olcum.py'] if ktx else [], o)
        ek(f'G|dusman|{d}|dongu_dikisi', 'G varlık', f'dusman_{d}', {'kontrol': 'dongu_dikisi'}, ['a:araclar/anim_denetimi.py'], o)
        ek(f'G|dusman|{d}|vurus_ses_uyumu', 'G varlık', f'dusman_{d}', {'kontrol': 'vurus_ses_uyumu'}, ['k:ses_kahraman'] if False else [], o)
    for h in X['kahraman']:
        o = 0 if h in ('aldric', 'sarya') else 1
        ek(f'G|kahraman|{h}|siluet', 'G varlık', f'kahraman_{h}', {'kontrol': 'siluet'}, ['m:siluet'] if siluet_var('kahraman', h) else [], o)
        ek(f'G|kahraman|{h}|ayak_noktasi', 'G varlık', f'kahraman_{h}', {'kontrol': 'ayak_noktasi'}, ['k:anim_tanim_kilidi'], o)
        ek(f'G|kahraman|{h}|dongu_dikisi', 'G varlık', f'kahraman_{h}', {'kontrol': 'dongu_dikisi'}, ['a:araclar/anim_denetimi.py'], o)
        ek(f'G|kahraman|{h}|ses_seviyesi', 'G varlık', f'kahraman_{h}', {'kontrol': 'ses_seviyesi'}, ['m:ses', 'k:ses_kahraman'], o)
        ek(f'G|kahraman|{h}|kozmetik_gorunum', 'G varlık', f'kahraman_{h}', {'kontrol': 'kozmetik_gorunum'}, ['k:kozmetik_kurallari'], 1)
    for gz in X['ganimet']:
        ek(f'G|ganimet|{gz}|kenar_dolgusu_boyut', 'G varlık', gz, {'kontrol': 'kenar_dolgusu_boyut'}, ['a:araclar/ktx_olcum.py'] if gz in ktx else [], 1)
    for a in X['ambiyans']:
        ek(f'G|ambiyans|{a}|dongu_dikisi', 'G varlık', a, {'kontrol': 'dongu_dikisi'}, ['m:video'] if f'canli/{a}.mp4' in mr.get('video', {}) else [], 1)
        ek(f'G|ambiyans|{a}|dokunma_engellemez', 'G varlık', a, {'kontrol': 'dokunma_engellemez'}, ['k:ambiyans_dokunmaz', 'k:ambiyans_etkilesimli'], 1)
        ek(f'G|ambiyans|{a}|dosya_biçim', 'G varlık', a, {'kontrol': 'dosya_bicim'}, ['k:ambiyans_dosyalari', 'k:ambiyans_webm'], 1)
    for v in X['video']:
        if '/amb_' in v: continue
        o = 0 if v == 'acilis/giris.mp4' else 1
        ek(f'G|video|{v}|ilk_kare_ve_dikis', 'G varlık', v, {'kontrol': 'ilk_kare_ve_dikis'}, ['m:video'] if v in mr.get('video', {}) else [], o)
        ek(f'G|video|{v}|oynat_siyah_degil', 'G varlık', v, {'kontrol': 'oynat_siyah_degil'}, ['k:uygulama_siyah_video'], o)
    for s in X['ses']:
        o = 0 if re.match(r'(click|build|altin|arrow|muzik_harita|bolum_baslangic)', s) else 1
        ek(f'G|ses|{s}|seviye_lufs_tepe', 'G varlık', s, {'kontrol': 'seviye_lufs_tepe'}, ['m:ses'] if s in mr.get('ses', {}) else [], o)
        ek(f'G|ses|{s}|lisans', 'G varlık', s, {'kontrol': 'lisans'}, ['k:ses_lisansli'], o)
        ek(f'G|ses|{s}|kodda_cagriliyor', 'G varlık', s, {'kontrol': 'kodda_cagriliyor'}, ['k:eksik_dosya'], o)
    return X, E, R, H

# ============================================================== 7. ÇIKTI
def ozet(H):
    t = collections.Counter(h['durum'] for h in H)
    zayif = sum(1 for h in H if h['durum'] == 'kapsanan' and h.get('tur') in ('goz', 'cihaz'))
    eski = (joku('araclar/matris_eski_kume.json') or {}).get('kimlikler', [])
    es = set(eski); ys = set((joku('araclar/matris_yeni_kume.json') or {}).get('kimlikler', []))
    return {'toplam': len(H) - t['na'], 'kapsanan': t['kapsanan'], 'bos': t['bos'], 'na': t['na'], 'zayif': zayif, 'hucre_ham': len(H),
            'bos_eski': sum(1 for h in H if h['durum'] == 'bos' and h['id'] in es), 'bos_yeni': sum(1 for h in H if h['durum'] == 'bos' and h['id'] in ys),
            'hucre_yeni': sum(1 for h in H if h['id'] not in es and h['id'] in ys),
            # N193: yeni küme DONDURULDU (matris_yeni_kume.json); bundan sonra eklenen hücreler 3. küme (ek)
            'bos_yeni_k': sum(1 for h in H if h['durum'] == 'bos' and h['id'] in ys), 'bos_ek': sum(1 for h in H if h['durum'] == 'bos' and h['id'] not in es and h['id'] not in ys),
            'hucre_ek': sum(1 for h in H if h['id'] not in es and h['id'] not in ys)}

def bos_say(H=None):
    if H is None: H = uret()[3]
    return ozet(H)['bos']

AGIRLIK = {'E': 0, 'F': 1, 'D': 2, 'I': 3, 'B': 4, 'A': 5, 'C': 6, 'H': 7, 'G': 8}
def md(X, E, R, H):
    o = ozet(H); L = []
    L.append('# Durum matrisi (ANAYASA §0b-1 / §0b-2) — OTOMATİK ÜRETİLDİ, elle düzenlenmez')
    L.append(f'\n**MATRİS: toplam hücre {o["toplam"]} / boş hücre {o["bos"]}**  (kapsanan {o["kapsanan"]}, bunun {o["zayif"]} tanesi yalnız göz/cihaz etiketi = zayıf; uygulanamaz {o["na"]}, ham {o["hucre_ham"]})')
    L.append(f'\n**Ayrı mandal (N117):** eski küme (araclar/matris_eski_kume.json, {o["hucre_ham"] - o["hucre_yeni"]} ham hücre) boş {o["bos_eski"]}; sonradan eklenen {o["hucre_yeni"]} ham hücre boş {o["bos_yeni"]}. Toplam tavan gevşetilmez: üç sayı ayrı ayrı yalnız düşer (matris_mandal.json bos_hucre_eski / bos_hucre_yeni / bos_hucre_ek). Yeni küme dondu (matris_yeni_kume.json, 234 ham); sonradan eklenen {o["hucre_ek"]} ham hücre (etkinlik_kilit, F54 ekranı) boş {o["bos_ek"]}.')
    L.append('Yeni hücrelerin kaynağı (n117 birleşik durum, eski küme = kol-matris b36c3f0): ogretici_1..6 ve harita_ilk/ilk2/bas/dar/devam ekranları (A hâl ×11, B oran ×6, H düğme ×4 = 231 ham hücre; N174 geçit sürücüsü + F30, kol-takim hattı) ve G|ambiyans|amb_koyu_toz_kul (3 hücre; kol-p11b N182). Boş yeni hücre: A ×66, B ×22 ekran hücreleri ve 1 ambiyans döngü dikişi = 89; kapsanan 123, uygulanamaz 22.')
    L.append('\nÜretici: `python -E araclar/durum_matrisi.py --yaz` (deterministik). Ölçüm kanıtı: `araclar/matris_olc.py` -> `matris_olc.json`. Tavan: `araclar/matris_mandal.json` (boş hücre sayısı artamaz; gerileme `matris_bos_hucre_tavani`).')
    L.append('\nKural: hücre ancak GEÇERLİ bir kontrole bağlıysa kapsanır; kontrol adı yoksa/dosya yoksa/ölçüm kaydı yoksa hücre BOŞ. `k:` kaynak imzası (kod duruyor mu), `k:t_` tarayıcı ölçümü, `g:` kalite geçidi, `a:` elle koşulan araç (geçide bağlı değil), `m:` matris_olc kanıtı, `z:` göz sorusu, `c:` cihaz.')
    L.append('\n## Eksenler (ANAYASA\'dan okundu)')
    L.append(f'- hâl: {", ".join(E["hal"])}\n- eylem: {", ".join(E["eylem"])}\n- cihaz: {", ".join(E["cihaz"])}\n- ekran oranı (§2): {", ".join(E["oranlar"])}')
    if E['bilinmeyen']: L.append(f'- **TANIMSIZ ANAYASA belirteçleri (hücreleri boş çıkar):** {E["bilinmeyen"]}')
    L.append('\n## Koddan çıkarılanlar')
    L.append(f'- sahneler ({len(X["sahneler"])}): {", ".join(X["sahneler"])}')
    L.append(f'- ekran/pencere satırı: {len(R)} (geçitte {sum(1 for r in R if r["gecit"])}, geçitte karşılığı olmayan kod ekranı {sum(1 for r in R if not r["gecit"])}); düğme çağrısı sayılan satır: {sum(1 for r in R if r["dugme"])}, toplam düğme çağrısı {sum(r["dugme"] or 0 for r in R)}')
    L.append('- girdi işleyicileri (sahne: sayı): ' + '; '.join(f'{h}={d}' for h, d in sorted(X['isleyici'].items()) if d))
    L.append(f'- haritalar: bölüm {len(X["bolumler"])} (+Kızıl Ay: {X["kizilay"]}), tablo görseli {len(X["tablo"])} ({", ".join(t.replace("harita_stage", "") for t in X["tablo"][:6])}…), kale hava görünümü {X["hava_kale"]}')
    L.append(f'- varlık: kule {len(X["kule"])}, düşman {len(X["dusman"])}, kahraman {len(X["kahraman"])}, ganimet görseli {len(X["ganimet"])}, ambiyans {len(X["ambiyans"])}, video {len(X["video"])}, ses {len(X["ses"])}, animasyon sayfası {len(X["anim_sayfa"])}')
    L.append(f'- geçit: diller {X["gecit_diller"]}, boylar {X["gecit_boylar"]} (ANAYASA §2 dört oran ister: {E["oranlar"]})')
    L.append('\n## Aile özeti')
    L.append('| aile | toplam | kapsanan | boş | uygulanamaz | zayıf (yalnız göz/cihaz) | ölç/imza/araç |\n|---|---|---|---|---|---|---|')
    for a in sorted({h['aile'] for h in H}, key=lambda a: AGIRLIK.get(a[0], 9)):
        s = [h for h in H if h['aile'] == a]; c = collections.Counter(h['durum'] for h in s); tr = collections.Counter(h.get('tur') for h in s if h['durum'] == 'kapsanan')
        L.append(f'| {a} | {len(s) - c["na"]} | {c["kapsanan"]} | {c["bos"]} | {c["na"]} | {sum(1 for h in s if h["durum"] == "kapsanan" and h.get("tur") in ("goz", "cihaz"))} | {tr["olc"]}/{tr["imza"]}/{tr["arac"]} |')
    L.append('\n## Öncelik 0: oyuncunun İLK 10 DAKİKADA gördüğü hücreler (`notlar/tasarim/ilk10dk.md` + `acilisHedef()` akışından: ' + ', '.join(sorted(r['id'] for r in R if r['ilk10'])) + '; kamera/harita: bölüm 1-2; varlık: ilk kule/düşman)')
    p0 = [h for h in H if h['oncelik'] == 0]; c0 = collections.Counter(h['durum'] for h in p0)
    L.append(f'\nÖncelik-0 toplam {len(p0) - c0["na"]}, kapsanan {c0["kapsanan"]}, **boş {c0["bos"]}**.\n')
    L.append('### Öncelik-0 boş hücreler (satır başına eksik eksen değerleri)')
    g = collections.defaultdict(list)
    for h in p0:
        if h['durum'] == 'bos': g[(h['aile'], h['satir'])].append('/'.join(str(v) for v in h['sutun'].values()))
    for (a, s), v in sorted(g.items(), key=lambda kv: (AGIRLIK.get(kv[0][0][0], 9), kv[0][1])): L.append(f'- [{a}] {s}: {", ".join(v)}')
    L.append('\n## Öncelik 1: diğer boş hücreler (aile × satır, değer sayısı; tam liste JSON\'da)')
    g = collections.defaultdict(lambda: [0, set()])
    for h in H:
        if h['oncelik'] == 1 and h['durum'] == 'bos': g[h['aile']][0] += 1; g[h['aile']][1].add(h['satir'])
    for a, (n, s) in sorted(g.items(), key=lambda kv: AGIRLIK.get(kv[0][0], 9)): L.append(f'- {a}: {n} boş hücre, {len(s)} satır')
    # satır bazlı en çok boş olanlar
    L.append('\n### En çok boş hücresi olan satırlar (öncelik 1; ilk 25)')
    c = collections.Counter((h['aile'], h['satir']) for h in H if h['oncelik'] == 1 and h['durum'] == 'bos')
    for (a, s), n in sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[:25]: L.append(f'- [{a}] {s}: {n}')
    L.append('\n## Zayıf kapsam (yalnız göz/cihaz etiketi; otomatik ölçüm yok)')
    z = collections.Counter(h['aile'] for h in H if h['durum'] == 'kapsanan' and h.get('tur') in ('goz', 'cihaz'))
    L.append(', '.join(f'{a}: {n}' for a, n in sorted(z.items())) or 'yok')
    L.append('\n## Uygulanamaz hücrelerin nedenleri (denetlenebilir; yeni neden = elle gözden geçir)')
    n = collections.Counter(h['neden'] for h in H if h['durum'] == 'na')
    for k, v in sorted(n.items(), key=lambda kv: (-kv[1], kv[0])): L.append(f'- {v}× {k}')
    L.append('\n## Geçersiz kontrol bağlantıları (adı/dosyası yok; hücre BOŞ sayıldı)')
    gv = collections.Counter(c for h in H for c in h.get('gecersiz', []))
    for k, v in sorted(gv.items()): L.append(f'- {k} ({v} hücre)')
    if not gv: L.append('yok')
    return '\n'.join(L) + '\n'

def yaz():
    X, E, R, H = uret()
    with open(yol('notlar/inceleme/durum_matrisi.md'), 'w', encoding='utf-8', newline='\n') as f: f.write(md(X, E, R, H))
    cikti = {'ozet': ozet(H), 'eksenler': {k: E[k] for k in ('hal', 'eylem', 'cihaz', 'oranlar', 'bilinmeyen')}, 'satirlar': R,
             'hucreler': [{k: v for k, v in h.items()} for h in sorted(H, key=lambda h: h['id'])]}
    with open(yol('notlar/inceleme/durum_matrisi.json'), 'w', encoding='utf-8', newline='\n') as f: json.dump(cikti, f, ensure_ascii=False, indent=0, sort_keys=True)
    return ozet(H)

if __name__ == '__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    o = yaz() if '--yaz' in sys.argv else ozet(uret()[3])
    print(f'MATRİS: toplam {o["toplam"]} hücre / boş {o["bos"]} hücre  (kapsanan {o["kapsanan"]}, zayıf {o["zayif"]}, uygulanamaz {o["na"]})')
