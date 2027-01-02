# N130-A gerileme kilidi: düzeltilmiş her kusur için bir kontrol. Düzeltme kaybolursa (birleştirme, geri alma) kırmızı yanar.
# Kullanım: python araclar/gerileme.py            (statik + tek headless oturum; çıkış 0 = temiz, 1 = bulgu)
#           python araclar/gerileme.py --statik   (tarayıcısız)
#           python araclar/gerileme.py --sec ad,ad  (yalnız bu kontroller)
# Yeni bir kusur düzeltildiğinde buraya kontrolü, notlar/inceleme/gerileme.md'ye satırı eklenir.
import functools, hashlib, json, os, re, struct, subprocess, sys, threading

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def yol(*p): return os.path.join(KOK, *p)

_onbellek = {}
def oku(d):
    if d not in _onbellek:
        with open(yol(d), encoding='utf-8') as f: _onbellek[d] = f.read()
    return _onbellek[d]

# oyun kodu: bileşen dosyası + oyun.js (gövde aramaları ikisinde de çalışır)
def oyun(): return oku('kaynak/arayuz.js') + oku('kaynak/oyun.js')

def govde(bas):
    """oyun.js içinde `bas` regex'iyle başlayan tanımın gövdesi: aynı girintideki kapanış parantezine kadar."""
    m = re.search(r'(?m)^([ \t]*)' + bas, oyun())
    if not m: return ''
    s = re.compile(r'(?m)^' + m.group(1) + r'\}[;,)]?[ \t]*$').search(oyun(), m.end())
    return oyun()[m.start():s.end() if s else len(oyun())]

STATIK = []  # (ad, kusur, fn)  fn() -> bulgu listesi

def kontrol(ad, kusur):
    def sar(fn):
        STATIK.append((ad, kusur, fn)); return fn
    return sar

def var(ad, kusur, *desenler, yer=None, dosya='kaynak/oyun.js'):
    """Düzeltmenin imzası kaynakta durmalı (yer: yalnız o tanımın gövdesinde aranır)."""
    def fn():
        metin = govde(yer) if yer else oyun() if dosya == 'kaynak/oyun.js' else ''.join(map(oku, dosya)) if isinstance(dosya, tuple) else oku(dosya)
        if yer and not metin: return [f'tanım bulunamadı: {yer}']
        return [f'imza yok ({yer or dosya}): {d}' for d in desenler if not re.search(d, metin)]
    STATIK.append((ad, kusur, fn))

def yok(ad, kusur, *desenler, yer=None, dosya='kaynak/oyun.js'):
    """Kusurun imzası kaynağa geri dönmemeli."""
    def fn():
        metin = govde(yer) if yer else oyun() if dosya == 'kaynak/oyun.js' else oku(dosya)
        if yer and not metin: return [f'tanım bulunamadı: {yer}']
        out = []
        for d in desenler:
            m = re.search(d, metin)
            if m: out.append(f'kusur geri geldi ({yer or dosya}): {m.group(0)[:100]}')
        return out
    STATIK.append((ad, kusur, fn))

var('reklam_demo_magazada_yok', 'N165: magaza derlemesinde Demo reklam penceresi acilmamali (kopru yoksa false)', r'HK_ORTAM\?\.dagitim\) return Promise\.resolve\(!1\)', yer=r'function reklamIzle')
var('can_bari_tepede', 'Can barı sabit yükseklikteydi; büyük figürlerin (Garrik, askerler) kafasını örtüyordu', r'figurUstu\(s\.view, s\.body', r'figurUstu\(s\.view, s\.img', yer=r'drawBars\(\) \{')
yok('can_bari_sabit_boy', 'Aynı kusur: bar yüksekliği birime göre elle yazılmış sayı', r's\.y - \(s\.boss \?', r's\.y - \(a \?', yer=r'drawBars\(\) \{')

var('kule_dokunma_resme_gore', 'N249: kule dokunma bölgesi sabit kutuydu (±80 x -172..+70) ve ilk dizin kazanıyordu; sık yuvada üstteki kule alttakinin dokunuşunu çalıyor, 370 birimlik kulenin tepesi dokunulmuyordu. Şimdi resim boyuna göre, en öndeki (en büyük y) aday seçilir',
    r'Math\.min\(0\.46 \* sp\.displayWidth, 105\)', r'sp\.originY \* sp\.displayHeight', r'let p = s\.y \* 1000 \+ i', yer=r'hitTower\(e, t\) \{')
yok('kule_dokunma_ilk_dizin', 'N249: hitTower findIndex ile ilk dizini seçmemeli (üstteki yuvanın kulesi alttakinin dokunuşunu çalar)', r'findIndex\(\(s\) => s && Math\.abs\(s\.x - e\)', yer=r'hitTower\(e, t\) \{')

var('dalga_dugmesi_yuva_oncelik', 'N255: Dalgayı Başlat düğmesinin dokunma alanı altındaki yuva/kule dokunmasını yutuyordu (h09 yuva 6: menü yerine dalga başlıyordu); çakışmada yuva/kule öncelikli', r'b\.hitTower\(wp\.x, wp\.y\) >= 0 \|\| b\.hitSpot\(wp\.x, wp\.y\) >= 0\) return void b\.tap', yer=r'buildWaveButton\(\) \{')
var('genis_resim_kapisi', 'N264/G11: B+ (zoom gevsetme) yalniz TABLO.genis_resim (eGen) bayrakli haritada acilir; kapi: en genis ekranda gorunen dunya + 40 resmin icinde', r'function n260Kapi\(TB, G, W, H\)', r'Wx / zt \+ 40 > G\.w', r'let n260K = n260Kapi\(this\.stage\.tablo, G, W, H\)', r'TB0\?\.ex && !n260K \? W / G\.w : 0')
var('genis_resim_video_pad', 'N264/E paketi: genisletilmis resimde video+maske eski orta alanda kalir (vx = G.x + pad, vw = G.w - 2*pad)', r'vx = gv \? G\.x \+ vp : G\.x \+ exw', r'vw = gv \? G\.w - 2 \* vp : re')
@kontrol('genis_resim_serit_yok', 'N264/G11: genis_resim bayrakli her haritada, B+ acikken 3 ekranda ve en genis ekranda resim disi gorunen alan 0 olmali (araclar/serit_olc.py --analitik --kapi)')
def _():
    r = subprocess.run([sys.executable, '-X', 'utf8', yol('araclar', 'serit_olc.py'), '--analitik', '--kapi'], capture_output=True, text=True, encoding='utf-8')
    return [] if r.returncode == 0 else [l for l in (r.stdout + r.stderr).splitlines() if 'BULGU' in l or 'Error' in l][:6] or ['serit_olc cikis ' + str(r.returncode)]
var('avlu_kapali_bayrak', 'N270/G10b: TABLO.avlu bayrakli haritada kale boyali avlunun icinde (ankraj = TABLO.avlu.ankraj), on sur parcasi kale ustune, yol kapida biter; ?avlu=0 eski yerlesim', r'var N270AVLU = ', r'AV = TB\?\.avlu && !N270AVLU\.kapali', r'if \(AV\) return new ks\(\[\.\.\.yeni, \.\.\.AV\.yol, D\]\)', r'\.setDepth\(700\)')
@kontrol('avlu_kilidi', 'N270/G10b: kale ayak izi avlu poligonu icinde / on surun arkasinda, kapi-yol ucu <=20 (avlu.json ile), on sur parcasi kapiyi ortmuyor (araclar/avlu_kilit.py)')
def _():
    r = subprocess.run([sys.executable, '-X', 'utf8', yol('araclar', 'avlu_kilit.py')], capture_output=True, text=True, encoding='utf-8')
    return [] if r.returncode == 0 else [l for l in (r.stdout + r.stderr).splitlines() if 'BULGU' in l or 'Error' in l][:6] or ['avlu_kilit cikis ' + str(r.returncode)]
var('kale_dyn_bayrak', 'N278: kale gorseli boyu calisma aninda ekrandan hesaplanir (n278KaleOlcek; ?kale_dyn=0 kapatir; oyun mantigi sabit)', r'function n278KaleOlcek\(', r'kale_dyn', r'this\.n278Kale\(\)')
var('kale_sabit_bayrak', 'N299: kale boyu harita basina SABIT (TABLO.avlu.kaleG); n278KaleOlcek yalniz guvenlik kiskaci min(kaleG, ekran siniri); ?kale_sabit=0 eski kaleMax', r'kaleSabitKapali', r'kale_sabit', r'AV\.kaleG')
@kontrol('hayalet_kilidi', 'N299: hayaletin ayak izi avlu istemi cercevesinde >= %90 (araclar/n299_hayalet_kilit.py)')
def _():
    r = subprocess.run([sys.executable, '-X', 'utf8', yol('araclar', 'n299_hayalet_kilit.py')], capture_output=True, text=True, encoding='utf-8')
    return [] if r.returncode == 0 else [l for l in (r.stdout + r.stderr).splitlines() if 'BULGU' in l][:6] or ['hayalet kilidi cikis ' + str(r.returncode)]
@kontrol('kale_dyn_birim', 'N278: n278KaleOlcek tepe HUD alti >= 8 px, kenar icinde, kmax ustune cikmaz; 10 ekran orani (araclar/n278_kale_test.js)')
def _():
    r = subprocess.run(['node', yol('araclar', 'n278_kale_test.js')], capture_output=True, text=True, encoding='utf-8')
    return [] if r.returncode == 0 else [l for l in (r.stdout + r.stderr).splitlines() if 'BULGU' in l][:6] or ['n278 test cikis ' + str(r.returncode)]
# ---------------------------------------------------------------- pencereler, tween, doku
var('brifing_tween_hedefsiz', 'Savaş öncesi pencere kapanınca düğmenin nabzı silinmiş nesnede sürüyordu', r't\.once\("destroy", \(\) => sc\.tweens\.killTweensOf\(sb\)\)', dosya='kaynak/ana_ekran.js')
yok('brifing_tween_hedefsiz_2', 'Aynı kusur: hedefsiz tween korumasız geziliyor', r'tw\.targets\.(some|every|forEach|map)\(')
var('solarak_sil_ic_tween', 'Kapanan pencerede iç nesnelerin döngülü tween\'i birikiyordu', r'o\.list\?\.slice\(\)\.forEach\(bitir\), sc\.tweens\.killTweensOf\(o\), o\.destroy\(\)', r'onComplete: \(\) => bitir\(o\)', yer=r'function solarakSil\(')
var('doku_birakma_destroy', 'Kapanan pencerenin dokusu solma bitmeden bırakılıyordu (glTexture)', r'solarakSil\(this, this\.modal\)', r'o\.once\("destroy", \(\) => --n \|\| birak\(\)\)', yer=r'closeModal\(\) \{')
yok('doku_birakma_sure', 'Doku sabit süreyle (260 ms) bırakılıyordu', r'sayfaBirak\([^\n]*\)\), \d{2,}\)', yer=r'closeModal\(\) \{')
var('doku_sekme_koru', 'Mağazada sekme değişince kayıp görsel kutusu', r'agirAcik\.filter\(\(k\) => !yeni\.includes\(k\)\)', yer=r'closeModal\(\) \{')
var('pencere_tek_hareket', 'N100: pencereler açılırken titriyordu', r'this\._aciliyor = !0', r'this\.acilisTw\?\.remove\(\)', yer=r'pencereAc\(\) \{')
var('pencere_sigdir_kilidi', 'N100: açılış sürerken yeniden sığdırma pencereyi oynatıyordu', r'if \(this\._aciliyor\) return;', yer=r'pencereSigdir\(\) \{')
var('bildirim_pencere_bekler', 'Başarım şeridi açık pencerenin / ZAFER tacının üstüne iniyordu', r'settings\.key === "Hud"\) return;')
var('geri_ust_katman', 'N102: Android geri tuşu üstteki katmanı kapatmıyordu', r'USTKAT\.pop\(\)', yer=r'function geriTusu\(')
var('geri_tusu_bagli', 'Android geri tuşu dinlenmiyor', r'addListener\?\.\("backButton", geriTusu\)')
var('rehber_tek_sira', 'N79: iki rehber anlatımı üst üste açılıyordu', r'this\.modal\.length \|\| this\.rehberAcik\) return void')
var('rehber_vaka_tek', 'N77: Vakayiname kendiliğinden açılıyordu; artık tek cümle + mühür', r'"rh\.vaka"', r'anahtar = "vaka"')

# ---------------------------------------------------------------- arka plan / ses / kayıt
var('dongu_bekcisi', 'N84: arka plandan dönünce Devam Et / Savaşa Başla çalışmıyordu', r'oyun\.loop\.sleep\(\), oyun\.loop\.wake\(\)', yer=r'function donguBekcisi\(')
var('isaretci_sifirla', 'N84: takılı işaretçi', r'pointers\?\.forEach\(\(q\) => q\.reset\?\.\(\)\)', yer=r'function donguBekcisi\(')
var('bekciler_kurulu', 'Ses/döngü bekçisi kurulmuyor', r'donguBekcisi\(e\),', r'sesBekcisi\(e\),')
var('ses_resume_reddi', 'N72: iOS "Failed to start the audio device" hata paneli', r'p\.catch\(', yer=r'function sesBekcisi\(')
var('gunluk_odul_saat', 'N102: saat geri alınınca günlük ödül yeniden veriliyordu', r'!\(t\.takvim\?\.son >= gunTarih\(\)\)', yer=r'function takvimHazir\(')
var('kayit_onar', 'G20: bozuk/eski kayıt açılışı kilitliyordu; yedeklenir', r'kayitOnar\(\{ \.\.\.Dt\(\), \.\.\.ham \}\)', r'hanedan-kusatmasi-save-v1-bozuk')
var('kayit_aynasi', 'N113: kayıt Preferences aynasından geri yüklenmiyor', r'Plugins\?\.Preferences')
var('hata_raporu', 'N113: otomatik hata raporu (çevrimdışı kuyruk)', r'hk-rapor-kuyruk')
var('kale_uyarisi', 'T25: kale tehlike sesi hiç çalmıyordu (maxCastleHp)', r'this\.castleHp <= this\.castleMax \* 0\.3')
yok('kale_uyarisi_2', 'Tanımsız alan adı', r'\.maxCastleHp\b')
var('boss_cubugu_sizinti', 'T19: boss çubuğu her boss için Graphics sızdırıyordu', r'this\.bossFill\?\.destroy\(\)')
var('kus_tween_sizinti', 'T19: kuş kanat tween\'i kuş silinince kalıyordu', r'f: d\.frames \* 40, duration: n, onUpdate: \(\) => u\.active')
var('en_tekil', 'N102: İngilizcede "1 days / 1 stars"', r'\(wave\|star\|day\|tower\|level\)s', yer=r'function m\(')
var('gecis_siyah', 'N76: sahne geçişinde kahverengi kare', r'backgroundColor: "#000000"')
var('bayrak_kipi', '2 Oca: bayrak dikme kipinde yola uzak dokunuş yutuluyor, menzil halkası ekranda kalıyor, kule/yuva/kahraman açılmıyordu', r'if \(this\.state === "rally" && this\.tryRally\(e, t\)\) return;', r'this\.setState\("idle"\);\s*return !1;')

@kontrol('kilitli_kule_metni', '2 Oca: 1. bölümde henüz açılmamış kuleden (Ejder Ocağı) söz eden yükleme ipucu ve düşman kartı')
def _():
    o = oku('kaynak/oyun.js'); out = []
    AC = {'Ejder Oca': 2, 'Ayaz': 3, 'Balista': 5, 'Hanedan Madeni': 6, 'Fırtına': 7, 'Kartal': 9, 'Simyacı': 10, 'rün': 5}
    ilk = lambda a: re.search(r'  "%s": "([^"]*)"' % re.escape(a), o)
    for b, yd in re.findall(r'(?m)^    (\d+): \{ h: \d+, yd: \[([^\]]+)\]', o):
        for d in re.findall(r'"(\w+)"', yd):
            m = ilk('enemy.%s.desc' % d)
            out += ['%s kartı (bölüm %s) %s kulesini anlatıyor, o %d. bölümde açılır' % (d, b, k, n) for k, n in AC.items() if m and k != 'rün' and k in m.group(1) and int(b) < n]
    l = json.loads(re.search(r'var YUK_IPUCU = (\[[^\]]*\])', o).group(1))
    for i, b in enumerate(l):
        m = ilk('yuk.ip.%d' % i)
        if not m: out.append('yuk.ip.%d yok' % i); continue
        out += ['ipucu %d (%d. bölümden) %s anlatıyor, o %d. bölümde açılır' % (i, b, k, n) for k, n in AC.items() if re.search(r'\b' + k, m.group(1)) and b < n]
    if ilk('yuk.ip.%d' % len(l)): out.append('YUK_IPUCU eksik')
    return out

@kontrol('kahraman_yolda', '2 Oca: kahraman savaş başında yolun dışında, otların içinde duruyordu (TABLO.takim.kahraman yola en çok 45 birim)')
def _():
    o = oku('kaynak/oyun.js'); i = o.index('var TABLO = {'); T = o[i:o.index('var TABLO_VIDEO = {')]; out = []; n = 0
    for ad, g in re.findall(r'(?s)\n  (harita_\w+): \{(.*?)\n  \},', T):
        k = re.search(r'\n    takim: \{.*?kahraman: \{ x: (-?\d+), y: (-?\d+) \}', g); y = re.search(r'\n    paths: (\[\[.*?\]\]),?\n', g, re.S)
        if not k or not y: continue
        n += 1; p = [(float(a), float(b)) for a, b in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)', y.group(1))]
        u = min(((a - int(k.group(1))) ** 2 + (b - int(k.group(2))) ** 2) ** .5 for a, b in p)
        if u > 45: out.append('%s: kahraman yola %d birim uzakta' % (ad, u))
    return out if n > 25 else ['yalnız %d harita okunabildi' % n]

var('ogretici_doku_bekler', 'N99: öğretici kartında eksik doku (siyah kare)', r'await dokuHazir\(this, \[t\]\)', yer=r'async messageCard\(')
var('eksik_doku_kaydi', 'N99: eksik doku kalıcı denetimi', r'window\.__eksikDoku', r'MissingTexture')

# ---------------------------------------------------------------- yazı sistemi
@kontrol('yazi_en_kucuk_boy', 'N105: okuma boyunun altında yazı')
def _():
    out = []
    for ad in ('OKUMA_PX', 'YAZI_TABAN'):
        m = re.search(r'(?:var|const) ' + ad + r' = (\d+)', oyun())
        if not m or int(m.group(1)) < 39: out.append(f'{ad} < 39')
    if 'Math.max(YAZI_TABAN, Math.round(e * YK))' not in govde(r'function z\('): out.append('z() taban boyu uygulamıyor')
    if not re.search(r'fz\.call\(this, okunur\(px\)', oyun()): out.append('setFontSize okunur() süzgecinden geçmiyor')
    if 'return px >= 39 ? px : 39;' not in govde(r'function okunur\('): out.append('okunur() 39 tabanı yok')
    return out

var('yazi_rol_sistemi', 'N117: yazılar "yapıştırılmış" duruyordu (rol başına dolgu/kontur/gölge)', r'function yaziRol\(t, renk\)', r'altin: \[', r'murekkep: \[', r'return yaziRol\(this, renk\)')
var('cumle_ici_sayi', 'N91: cümle içindeki sayı altın rakam görseliyle yazılıyordu', r'function cumleMi\(')
var('hasar_sayisi_topla', 'N94: hasar sayıları iç içe biniyordu', r'ayni\.deger \+= ')
var('rakam_tek_cizim', 'H2: hasar rakamları her vuruşta 6 kez çiziliyordu', r't\._bicim === anahtar\) return t\.setText')
var('dul_satir', 'N119: son satırda tek kelime', r'function dulsuz\(')

@kontrol('ceviri_esit', 'N105/P11: İngilizce ekranda Türkçe (ya da eksik) metin')
def _():
    def anahtarlar(ad):
        m = re.search(r'(?m)^var ' + re.escape(ad) + r' = \{$', oyun())
        s = re.compile(r'(?m)^\};?$').search(oyun(), m.end())
        return set(re.findall(r'(?m)^  "([^"]+)":', oyun()[m.end():s.start()]))
    tr, en = anahtarlar('$t'), anahtarlar('Ls')
    out = [f'EN eksik: {k}' for k in sorted(tr - en)[:10]] + [f'TR eksik: {k}' for k in sorted(en - tr)[:10]]
    if len(tr) < 500: out.append(f'sözlük okunamadı ({len(tr)})')
    return out

@kontrol('emoji_yok', 'N97: emoji/özel simge iOS\'ta renkli kutu çıkıyor')
def _():
    emoji = re.compile(u'[\u2139\u2300-\u23ff\u25a0-\u27bf\u2b00-\u2bff\U0001F000-\U0001FAFF]')
    out = []
    for m in re.finditer(r'(?m)^  "([^"]+)": "((?:[^"\\]|\\.)*)"', oyun()):
        e = emoji.search(m.group(2))
        if e: out.append(f'{m.group(1)}: {e.group()}')
    return out[:10]

@kontrol('yakinda_yok', 'N112: "YAKINDA" yazısı (yarım özellik)')
def _():
    return [f'{m.group(1)}: {m.group(2)[:60]}' for m in re.finditer(r'(?m)^  "([^"]+)": "((?:[^"\\]|\\.)*)"', oyun())
            if re.search(r'YAKINDA|Yakında\b|[Cc]oming [Ss]oon|COMING SOON', m.group(2))]

var('metin_kod_tutarli', 'N127/T26: metinde yazıp kodda uygulanmayan etkiler', r'"run\.etkisiz"', r'"run\.yalnizMuhafiz"', r'"hud\.branchLocked"')

# ---------------------------------------------------------------- düğme / görsel (kodla çizim yerine sanat)
var('dugme_F_gorsel', 'N97: F() düğmeleri kodla çiziliyordu', r'"dugme_yuvarlak"', r'"dg_ana" : "dg_k_ikincil"', yer=r'function Dugme\(')
yok('dugme_F_cizim', 'F() yine graphics ile çiziyor', r'add\.graphics\(\)', yer=r'function Dugme\(')
var('menu_dugme_gorsel', 'N88: menü düğmeleri kodla çiziliyordu', r'"dugme_tehlike" : birincil \? "dugme_ana" : "dugme_ikin', yer=r'function menuDugme\(')
var('muhur_gorseli', 'Ödül mührü kodla çizim yerine alindi_muhru', r'M\("alindi_muhru"\)\) return', yer=r'function muhur\(')
var('bildirim_muhru', 'N88: yeni işareti tek görsel', r'"bildirim_muhru" : "kizil_muhur_mektup"')
var('menu_ad_plakasi', 'N91: ana menü adı plakasız, şövalyeye biniyordu', r'add\.image\(-40, 34, "menu_ad_plakasi"\)')
var('takviye_karti', 'N93: takviyeler çizilmiş kartında durur', r'sec \? "brf_takviye_karti_secili" : "brf_takviye_karti"', dosya='kaynak/ana_ekran.js')
var('bilgi_karti', 'N87: kule bilgisi kodla çizilmiş kutu', r'add\.image\(0, 0, "ui_bilgi_karti"\)')
var('kimlik_plakasi', 'N80/N88: kimlik kartında kodla geçiş', r'nineslice\(0, ust, "kimlik_metin_plakasi"')
var('sayfa_cevirme', 'N77-3: Vakayiname sayfa geçişi kötüydü', r'"efx_sayfa_cevir"', r'Ie\("sayfa_cevir"')
var('vaka_tomari', 'N77-2: yeni sayfa bildirimi kaba', r'"efx_vaka_yazildi"')
var('kilit_acilis', 'P6: kilit açılışı animasyonsuz', r'"efx_kilit_acilis"')
var('ad_alani_gorsel', 'N128: ad ekranında görsel yazı alanı', r'#nameInput[^}]*ui_yazi_alani\.webp', dosya='kaynak/sablon.html')

@kontrol('kodla_cizilen_yedek', 'N87: görsel yoksa dikdörtgen çizen yedek dallar')
def _():
    return [m.group(0)[:100] for m in re.finditer(r'M\("(?:panel_kucuk|konusma_kutusu|ui_bilgi_karti)"\)\s*\?[^\n;]*:\s*[\w.]*add\.(?:rectangle|graphics)\(', oyun())]

@kontrol('zorunlu_gorsel_denetimi', 'N87: derle.py eksik görselde durmalı')
def _():
    return [] if "assert not eksik" in oku('kaynak/derle.py') else ['derle.py eksik görsel denetimi yok']

# ---------------------------------------------------------------- Giriş Ödülü
@kontrol('giris_odulu_kart_boyu', 'Giriş Ödülü: gün yazısı altın şeride sığmıyordu (kart 1.25 büyütüldü)')
def _():
    g = govde(r'takvimAc\(\) \{'); out = []
    for ad, en_az in (('PW', 1840), ('PH', 780), ('KW', 240), ('KH', 304)):
        m = re.search(r'\b' + ad + r' = (\d+)', g)
        if not m or int(m.group(1)) < en_az: out.append(f'{ad} < {en_az} ({m.group(1) if m else "yok"})')
    m = re.search(r'm\("takvim\.gun"[^\n]*?z\(bu \? (\d+) : (\d+)', g)
    if not m or max(int(m.group(1)), int(m.group(2))) * 1.08 > 39: out.append('gün yazısı okuma boyundan büyük istenmiş: şeritten taşar')
    if not re.search(r'sigdir\(this\.add\.text\([^\n]*"takvim\.gun"', g): out.append('gün yazısı sigdir ile şeride sığdırılmıyor')
    if 'takvim.ad.' not in g: out.append('kart altı kısa ad yok (P12 ritim)')
    return out

var('giris_odulu_muhur_anim', 'N128: muhur_basma animasyonu bağlı değil', r'sayfaIste\(this, \["efx_muhur_basma"\]', yer=r'takvimAc\(\) \{')
var('giris_odulu_muhur_oynar', 'N128: mühür basma videosu oynatılmıyor', r'p9Efx\(this, "efx_muhur_basma"', r'Ie\("muhur_basma"', yer=r'takvimAn\(')
var('giris_odulu_reklamsiz', 'N104: reklam gelmezse düğme sessizce ölüydü', r'katla\.setEnabled\(!1\)', r'"takvim\.reklamYok"', yer=r'takvimAc\(\) \{')
var('giris_odulu_ikon_dugme', 'N97: "İkiye katla" simgesi emoji yerine görsel', r'"takvim\.katla"[^\n]*icon: [^\n}]*"ikon_oynat"')

# ---------------------------------------------------------------- oynanış yerleşimi
var('boyut_takvim_perde', 'N90: Giriş Ödülü rehberin hemen ardından açılıyordu', r'!this\.rehberGosterildi && takvimHazir\(\)')

# ---------------------------------------------------------------- hukuk / mağaza / derleme
var('lisans_font', 'T29: Crimson Text OFL bildirimi dağıtımda yoktu', r'SIL Open Font License', r'Crimson Text Project Authors', dosya='kaynak/sablon.html')
var('lisans_phaser', 'T29: Phaser MIT bildirimi dağıtımda yoktu', r'MIT License \(MIT\)', r'Phaser Studio', dosya='kaynak/sablon.html')
var('lisans_basis', 'T29/A5: Basis Universal (Apache-2.0) atfı dağıtımda yoktu', r'Basis Universal transcoder', r'Binomial LLC', r'Apache License, Version 2\.0', dosya='kaynak/sablon.html')
var('lisans_dagitimda', 'Lisans bildirimi index.html\'e girmemiş', r'SIL Open Font License', r'Phaser Studio', dosya='index.html')
var('ios_hedef', 'N65: iOS derleme hedefi', r"platform :ios, '15\.0'", dosya='codemagic.yaml')
var('ios_sifreleme', 'N65-3: şifreleme beyanı', r'ITSAppUsesNonExemptEncryption bool false', dosya='codemagic.yaml')
var('ios_uiscene', 'N67: iOS 27 açılışta çöküyordu (UIScene)', r'class SceneDelegate', r'UISceneDelegateClassName', dosya='codemagic.yaml')
var('ios_privacy', 'T20: PrivacyInfo.xcprivacy derlemeye girmiyor', r'PrivacyInfo\.xcprivacy ios/App/App/', dosya='codemagic.yaml')
var('sw_capacitor', 'N52: uygulama kabuğunda servis çalışanı kaydediliyordu', r'!window\.Capacitor', dosya='kaynak/sablon.html')
var('siyah_acilis', 'N69: uygulamada açılış zemini siyah', r"isNativePlatform\?\.\(\)\) document\.documentElement\.style\.setProperty\('--bg', '#000000'\)", dosya='kaynak/sablon.html')

# ---------------------------------------------------------------- N138: karanlık desen yasakları (destan_tasarimi.md §12)
def _satis_metni():
    """oyun.js'deki mağaza/reklam/sezon metinleri + sezon mantığı."""
    return '\n'.join(l for l in oyun().split('\n') if re.match(r'\s*"(mg|reklam|sezon|sancak|ferman|uyelik|teklif)\.', l)) + '\n' + oku('kaynak/ekonomi_sezon.js')

@kontrol('kd_son_sans', '§12: "son şans" baskısı')
def _():
    m = re.search(r'(?i)son şans|son fırsat|son saat|kaçırma|kaçırmadan|acele et|sadece bugün|tükeniyor|last chance|hurry|don.t miss|only today|running out', _satis_metni())
    return [f'baskı ifadesi: {m.group(0)}'] if m else []

@kontrol('kd_cift_birim', '§12: kafa karıştıran çift para birimi (satışta yalnız mevcut elmas/hazine)')
def _():
    out = []
    g = govde(r'var MAGAZA = ')
    fazla = set(re.findall(r'(\w+):', re.sub(r'"[^"]*"', '""', g))) - {'baslangic', 'p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'ayr', 'reklamsiz', 'muhur', 'ad', 'elmas', 'hazine', 'bonus', 'fiyat', 'tr', 'en', 'gunluk', 'gun'}
    if not g or fazla: out.append(f'MAGAZA tanımında beklenmeyen alan: {sorted(fazla)}')
    birim = set(re.findall(r'kayit\.(\w+) = \(kayit\.\1 \?\? 0\) \+', oku('kaynak/ekonomi_sezon.js'))) - {'diamonds', 'treasure'}
    if birim: out.append(f'sezonda yeni birim: {sorted(birim)}')
    return out

yok('kd_sans_kutusu', '§12: sezon/üyelik ödülünde şans kutusu', r'Math\.random', r'crypto\.getRandomValues', dosya='kaynak/ekonomi_sezon.js')
yok('kd_sahte_sayim', '§12: sahte geri sayım (mağaza penceresinde kendi kendine işleyen sayaç)', r'setInterval', r'setTimeout', r'time\.addEvent', yer=r'magaza\(sekme')

@kontrol('kd_sezon_testleri', '§12: gerçek geri sayım, şanssız ödül, geriye dönük açılış (birim testleri)')
def _():
    r = subprocess.run(['node', '--test', yol('araclar', 'ekonomi_testi.js')], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return [] if r.returncode == 0 else ['node --test araclar/ekonomi_testi.js kırmızı']

@kontrol('yazilmis_rakip', 'N140: oyuncu geçmişinden ad alan/direnç kazanan düşman (patent riski) geri gelmesin')
def _():
    r = subprocess.run(['node', '--test', yol('araclar', 'rakip_test.js')], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return [] if r.returncode == 0 else ['node --test araclar/rakip_test.js kırmızı']

@kontrol('kd_sezon_adi', 'N140-8: sezon kartının adı Sefer Sancağı; "Ferman" kural moduna ait')
def _():
    m = re.search(r'(?i)sefer fermanı|campaign decree|URUNLER\.ferman|"ferman_s', oku('kaynak/ekonomi_sezon.js') + oyun() + oku('magaza/metinler.md'))
    return [f'eski sezon adı: {m.group(0)}'] if m else []

@kontrol('kd_sezon_kapali', 'N138: sezon/üyelik oyuncuya kapalı')
def _():
    ac = [d for d in ('kaynak/oyun.js', 'kaynak/derle.py', 'index.html') if re.search(r'EkonomiSezon|ekonomi_sezon|kozmetik\.js|var Kozmetik\b|Kozmetik\.ACIK = ', oku(d))]
    return [f'kapalı modül bağlanmış: {ac}'] if ac else []

@kontrol('gelir_kurallari', 'N142: teklif (48 sa, bir kez), son direniş sıralama modlarında kapalı, uzak ayar ağsız')
def _():
    r = subprocess.run(['node', '--test', yol('araclar', 'gelir_testi.js')], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return [] if r.returncode == 0 else ['node --test araclar/gelir_testi.js kırmızı']

@kontrol('sahte_profil_yasagi', 'N144: sıralama/lig/ittifak/sohbet kaydı \'gercek\' bayrağı olmadan oyuncu gibi görünemez (birim testleri, sahte db)')
def _():
    r = subprocess.run(['node', '--test', yol('sunucu', 'test', 'dunya.test.js')], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return [] if r.returncode == 0 else ['node --test sunucu/test/dunya.test.js kırmızı']

@kontrol('kozmetik_kurallari', 'N143: sahiplik, güç yalnız seferde ve en çok %8, kapalı (birim testleri)')
def _():
    r = subprocess.run(['node', '--test', yol('araclar', 'kozmetik_testi.js')], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return [] if r.returncode == 0 else ['node --test araclar/kozmetik_testi.js kırmızı']

@kontrol('hanedan_rutbesi', 'N142-8: rütbe yalnız statü (güç vermez), oyuncuya kapalı')
def _():
    r = subprocess.run(['node', '--test', yol('araclar', 'rutbe_testi.js')], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return [] if r.returncode == 0 else ['node --test araclar/rutbe_testi.js kırmızı']

@kontrol('yorum_nobeti', 'N142-7: yorum nöbeti sayımı ve artış uyarısı (örnek veri, ağsız)')
def _():
    r = subprocess.run([sys.executable, yol('araclar', 'yorum_testi.py')], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return [] if r.returncode == 0 else ['python araclar/yorum_testi.py kırmızı']

@kontrol('derleme_guncel', 'Birleştirmede index.html eski kalır: kaynaktaki düzeltme oyuna gitmez')
def _():
    def izli(m):
        t = yol(m.group(1))
        if not os.path.exists(t): return m.group(0)
        with open(t, 'rb') as f: return '"' + m.group(1) + '?v=' + hashlib.md5(f.read()).hexdigest()[:8] + '"'
    yv = json.loads(oku('araclar/yuvalar.json')); yv.pop('_aciklama', None)
    kod = 'const YUVALAR = ' + json.dumps(yv, separators=(',', ':')) + ';\n' + oku('kaynak/arayuz.js') + oku('kaynak/vakayiname.js') + oku('kaynak/boss.js') + '\n' + oku('kaynak/duello.js') + '\n' + oku('kaynak/saatli.js') + '\n' + oku('kaynak/lig.js') + '\n' + oku('kaynak/ittifak.js') + '\n' + oku('kaynak/hesap.js') + '\n' + oku('kaynak/ana_ekran.js') + '\n' + oku('kaynak/pencereler.js') + '\n' + oku('kaynak/ogretici.js') + '\n' + oku('kaynak/gelir.js') + oku('kaynak/hikaye.js').replace('if (typeof module !== "undefined") module.exports = Hikaye;', '') + oku('kaynak/hikaye_ekran.js') + '\n' + oku('kaynak/analitik.js') + '\n' + oku('kaynak/oyun.js')
    sys.path.insert(0, yol('kaynak')); sys.dont_write_bytecode = True
    import kozmetik_liste
    kod = kozmetik_liste.satir(yol()) + kod
    bek = oku('kaynak/sablon.html').replace('/*OYUN_KODU*/', re.sub(r'"((?:assets|ses|canli|acilis)/[^"?]+)"', izli, kod))
    return [] if bek == oku('index.html') else ['index.html kaynakla uyuşmuyor: python kaynak/derle.py']

@kontrol('paket_kullanilan', 'Mağaza paketinde savaş haritasının dosyası eksik kalır (araclar/paket_kullanilan.json eski)')
def _():
    kul = set(json.loads(oku('araclar/paket_kullanilan.json'))['dosyalar']); k = oku('kaynak/oyun.js')
    yol_ = dict(re.findall(r'\b(tablo_\w+): "(assets/[^"]+)"', k))
    i = k.index('var TABLO = {') if 'var TABLO = {' in k else 0
    ist = set(re.findall(r'img: "(tablo_\w+)"', k[i:]))
    return ['pakette yok: ' + yol_[a] for a in sorted(ist) if a in yol_ and yol_[a] not in kul]

@kontrol('isik_karisim', 'Siyah zeminli ışık resmi (z_isik) toplamalı karışım olmadan çizilince arkasında kare iz kalıyor')
def _():
    out = []
    for f in sorted(os.listdir(yol('kaynak'))):
        if not f.endswith('.js'): continue
        sat = oku('kaynak/' + f).split('\n')
        for n, l in enumerate(sat):
            for q in re.finditer(r'add\.image\([^"]*"z_isik"\)', l):
                if 'BlendModes.ADD' not in l[q.end():] and 'BlendModes.ADD' not in (sat[n + 1] if n + 1 < len(sat) else ''): out.append(f'{f}:{n + 1}')
    return out

@kontrol('eksik_dosya', 'Koddaki görsel/ses yolu dosyasız (eksik doku, sessiz an)')
def _():
    yollar = set(re.findall(r'"((?:assets|ses|canli|acilis)/[^"?{}]+\.\w+)"', oyun()))
    yollar |= set(re.findall(r'url\((assets/[^)]+)\)', oku('kaynak/sablon.html')))
    ktx = re.search(r'(?m)^var KTX = (\{.*?\});', oyun())
    ktx = json.loads(ktx.group(1)) if ktx else {}
    # sıkıştırılmış karşılığı olan sayfanın webp'si depoda tutulmaz (N85)
    return [f'yok: {p}' for p in sorted(yollar) if not os.path.exists(yol(ktx.get(p.replace('assets/k/', 'assets/'), p)))][:20]

@kontrol('ses_kahraman', 'N106/N108: kahraman yetenek sesleri ve İngilizce replikler eksikti')
def _():
    out = [f'yok: ses_kahraman_{k}_yetenek' for k in ('aldric', 'sarya', 'velmora', 'thorgar') if not os.path.exists(yol('ses', f'ses_kahraman_{k}_yetenek.mp3'))]
    n = len([f for f in os.listdir(yol('ses')) if f.endswith('_en.mp3')])
    if n < 24: out.append(f'İngilizce replik {n}/24')
    return out

@kontrol('ses_lisansli', 'T29: ticari kaydı olmayan ses dosyası')
def _():
    k = oku('notlar/ticari_sesler.txt')
    return [f'kayıtsız: ses/{f}' for f in sorted(os.listdir(yol('ses'))) if f.endswith('.mp3') and f[:-4] not in k][:10]

def webp_boyut(p):
    with open(p, 'rb') as f: b = f.read(32)
    if b[:4] != b'RIFF': return None
    t = b[12:16]
    if t == b'VP8X': return (1 + int.from_bytes(b[24:27], 'little'), 1 + int.from_bytes(b[27:30], 'little'))
    if t == b'VP8L':
        v = int.from_bytes(b[21:25], 'little'); return ((v & 0x3fff) + 1, ((v >> 14) & 0x3fff) + 1)
    if t == b'VP8 ': return (struct.unpack('<H', b[26:28])[0] & 0x3fff, struct.unpack('<H', b[28:30])[0] & 0x3fff)
    return None

@kontrol('efekt_sayfalari', 'N128: efekt sayfası eski/küçük kalırsa kareler kayar')
def _():
    out = []
    for ad, w, h, n in re.findall(r'et\.(efx_\w+) = \{ url: "[^"]+", frameWidth: (\d+), frameHeight: (\d+), frames: (\d+)', oyun()):
        p = yol('assets', ad + '.webp')
        boy = os.path.exists(p) and webp_boyut(p)
        if not boy: out.append(f'{ad}: sayfa yok'); continue
        if (boy[0] // int(w)) * (boy[1] // int(h)) < int(n) or boy[0] % int(w) or boy[1] % int(h): out.append(f'{ad}: {boy} {w}x{h}x{n} kare tutmuyor')
    return out

@kontrol('gizlilik_destek', 'N60: destek adresi gizlilik sayfasında yok')
def _():
    return [] if re.search(r'mailto:|@', oku('gizlilik.html')) else ['gizlilik.html destek e-postası yok']

var('uzaklasma', 'N73-2: savaşta iki parmakla uzaklaşılamıyordu', r'this\.minZoom = Math\.min\(zc, z0\)')
var('boru_menu_gizli', 'Dalga borusu açık kule menüsünün düğmelerini örtüyordu', r'Math\.hypot\(gx - mo\.x, gy - mo\.y\) < mr\) s\.c\.setVisible\(!1\)')
var('fuzyon_kilidi', 'Birleşme sırasında ikinci füzyon/satış oyunu çökertiyordu', r's\.birlesiyor = p\.birlesiyor = !0', r'if \(this\.towers\[e\]\?\.birlesiyor\) return')
var('brf_zemin_cerceve', 'N93: pencere zemini çerçeveye taşıyordu', r'a\.width \* 0\.112 \* r')
var('uygulama_siyah_video', 'N69: uygulamada video sessiz / açılışta siyah dışında görüntü', r'setMute\(!uygulamaMi\(\)\)', r'if \(uygulamaMi\(\)\) \{\s*\n\s*\(Ge\(this\), this\.cameras\.main\.setBackgroundColor\("#000000"\)')
var('destek_dugmesi', 'N60/N62: destek e-postası / geri bildirim', r'function destekAc\(', r'DESTEK_EPOSTA = "[^"]+@')

# ---------------------------------------------------------------- tur 3 bağımsız göz: savaş, mini oyun, sonuç ekranları
var('t3b_krem_govde', 'Krem gövde yazısı altın sanılıp paragrafa gradyan biniyordu', r'doy >= 0\.5 && d >= 0\.2\) return "altin"')
var('t3b_cok_satir_duz', 'Çok satırlı altın yazıda renk gradyanı paragrafın tümüne biniyordu', r'getWrappedText\([^\n]*\)\.length > 1')
var('t3b_dugme_kontur', 'Düğme etiketinde her yüzde aynı kalın siyah kontur', r'const DUGME_KONTUR', r't\.__konturRenk = DUGME_KONTUR\[renk\]')
var('t3b_dugme_orta', 'Küçük düğmede yazı plakanın altında kalıyordu', r'orta0 = g\.height / 2 - 3\.5')
var('t3b_dalga_onizleme', 'Dalga önizleme madalyonları bilgi kartının altından taşıyordu', r'setVisible\(gor && !this\.infoCard\)')
# N385: N336'da boruYeri yeniden tasarlandi (ekran konumu {x,y}; yuva/kule, HUD ve diger kapilar engel). Imza yeni hali sinar.
var('t3b_boru_yeri', 'Boru düğmesi kulenin / kışlanın / yuvanın üstüne biniyordu',
    r'\.\.\.e\.stage\.buildSpots\.map\(', r'e\.towers\[n\] \? \d+ : \d+', r'this\.gates\.filter\(\(o\) => o !== g && o\.yer\)',
    r'for \(let q of engel\) ortu \+= ', r'puan: ortu \* 10 \+ ', r'!en \|\| en\.ortu > 0', r'e\.paths\[g\.path\]\.at\(d\)', yer=r'boruYeri\(g\) \{')
var('t3b_boru_yeri', 'Boru düğmesi yeri boruYeri yerine sabit hesaplanıyor', r'let \{ x: gx, y: gy \} = this\.boruYeri\(s\);', yer=r'updateGates\(\) \{')
var('t3b_boru_perde', 'Boru ikinci şans karartmasının ve bilgi kartının üstünde kalıyordu', r'!this\.sansAcik && !this\.infoCard')
yok('t3b_kodla_bayrak', 'Yol girişinde kodla çizilmiş üçgen bayrak', r'fillTriangle\(p\.x \+ 42')
yok('t3b_kodla_iz', 'Kaymış menünün izi kodla çizilmiş düz daire dizisiydi', r'g\.fillCircle\(px, py, rr\)')
var('t3b_bilgi_menzil', 'Bilgi kartı açıkken seçili yapı sahada belli değildi', r'this\.bilgiMenzili = this\.b\.rangeCircle')
var('t3b_kur_fiyat', 'Onaylarken fiyat kayboluyordu', r'm\("hud\.kur"\) \+ " " \+ l')
var('t3b_mini_plaka', 'Mini oyun yönergesi / sayacı resmin üstünde plakasızdı', r'this\.miniPlaka\(t, ipucu\)', r'etk\.okcu\.ipucu', r'etk\.mahzen\.ipucu')
var('t3b_yildiz_nedeni', '3 yıldızlı zaferde boş 4./5. yuvanın nedeni yazmıyordu', r'end\.yildizKahramanca')
var('t3b_zirh_onerisi', 'Aldric Balista derken öneri listesinde Balista yoktu', r'zirh: \["velmora", \["ballista"')

# ---------------------------------------------------------------- görsel kilidi (birleştirmede eski dosya geri gelirse)
KILIT = 'araclar/gerileme_kilit.json'
KILITLI_GORSEL = (
    ['assets/anim_kh_zafer_%s.webp' % k for k in ('aldric', 'sarya', 'thorgar', 'velmora')]
    + ['assets/ktx/anim_kh_zafer_%s.ktx2' % k for k in ('aldric', 'sarya', 'thorgar', 'velmora')]
    + ['assets/anim_boss_ulu_kurt_saldiri.webp', 'assets/kl/anim_boss_ulu_kurt_saldiri.webp', 'assets/ktx/anim_boss_ulu_kurt_saldiri.ktx2', 'assets/ktx/kl/anim_boss_ulu_kurt_saldiri.ktx2', 'assets/efx_muhur_basma.webp']
    + ['assets/%s.webp' % k for k in ('alindi_muhru', 'dg_k_ana', 'dg_k_ikincil', 'dg_k_pasif', 'dg_k_tehlike', 'ikon_hazine_kucuk', 'ikon_hilal_kizil', 'ikon_ok_sag', 'ikon_ok_sol', 'ikon_soru', 'logo_seffaf', 'muhur_bos', 'nokta_bos', 'nokta_dolu', 'ogretici_iz', 'ui_yazi_alani', 'yetenek_bag_bos', 'yetenek_bag_dolu', 'yetenek_dugum_bos', 'yetenek_dugum_dolu', 'yetenek_dugum_siradaki')])
# N146(2): animasyon kusurları; sayfa + küçük kopyalar kilitli, silinen eski KTX2 geri gelmemeli (kilitte None)
N146 = ('dusman_kurt_olum', 'boss_goblin_sefi_olum', 'boss_iskar_olum', 'dusman_gargoyle_olum', 'boss_kemik_krali_yetenek', 'boss_garrik_saldiri')
KILITLI_GORSEL += [p for k in N146 for d in ('', 'k/', 'kl/') for p in ('assets/%sanim_%s.webp' % (d, k), 'assets/ktx/%sanim_%s.ktx2' % (d, k))]
KILITLI_ANIM = ['anim_kh_zafer_%s' % k for k in ('aldric', 'sarya', 'thorgar', 'velmora')] + ['anim_boss_ulu_kurt_saldiri']

def md5(p):
    with open(yol(p), 'rb') as f: return hashlib.md5(f.read()).hexdigest()

def anim_tanimi(ad):
    m = re.search(r'\{[^{}]*url: "assets/' + ad + r'\.webp",[^{}]*\}', oyun())
    return re.sub(r'\s+', '', m.group(0)) if m else None

def kilit_durumu():
    return {'gorsel': {p: md5(p) if os.path.exists(yol(p)) else None for p in KILITLI_GORSEL}, 'anim': {a: anim_tanimi(a) for a in KILITLI_ANIM}}

@kontrol('gorsel_kilidi', 'N128/N129: yenilenen görsel (zafer sayfaları, ulu kurt, Paket 10) eski hâline döndü')
def _():
    k = json.loads(oku(KILIT))
    out = []
    for p in KILITLI_GORSEL:
        if p not in k['gorsel']: out.append(f'kilitte yok: {p}')
        elif k['gorsel'][p] is None:  # yenilemede silinen eski sıkıştırılmış kopya geri gelmemeli
            if os.path.exists(yol(p)): out.append(f'silinen eski kopya geri gelmiş: {p}')
        elif not os.path.exists(yol(p)): out.append(f'dosya yok: {p}')
        elif md5(p) != k['gorsel'][p]: out.append(f'değişmiş: {p} (bilerek yenilendiyse: gerileme.py --kilitle)')
    return out

@kontrol('anim_tanim_kilidi', 'N128/N129: kare boyu / ayak hizası eski değere dönerse figür sıçrar')
def _():
    k = json.loads(oku(KILIT))
    return [f'{a}: tanım değişmiş ya da yok (bilerek ise --kilitle)' for a in KILITLI_ANIM if not anim_tanimi(a) or anim_tanimi(a) != k['anim'].get(a)]

# ---------------------------------------------------------------- N131: yazılı kurallar (tablo: notlar/inceleme/testsiz_kurallar.md)
def tavan(ad, kusur, desen, en_cok):
    """Mandal: kuralı çiğneyen kalıbın sayısı artamaz. Azaldıysa sayı buradan düşürülür."""
    def fn():
        n = len(re.findall(desen, oyun()))
        return [f'{desen}: {n} > tavan {en_cok}'] if n > en_cok else []
    STATIK.append((ad, kusur, fn))

@kontrol('sabit_fiyat_metni', 'N171: kodda/harness çiziminde sabit "$" ya da "₺" fiyat metni (fiyat HER ZAMAN mağazadan yerel gelir; ANAYASA 7)')
def _sabit_fiyat_metni():
    out = []
    h = oku('araclar/kizilay_arayuz.py')
    if re.search(r"Satın Al\s*·\s*\$", h) or 'taslakUsd.toFixed' in h: out.append("kizilay_arayuz.py: sabit dolar fiyatı çiziyor")
    for d in ('kaynak/oyun.js', 'kaynak/arayuz.js', 'kaynak/kozmetik.js'):
        m = re.search(r'["\']Satın Al\s*·\s*[$₺]', oku(d))
        if m: out.append(f'{d}: sabit fiyatlı satın al metni: {m.group(0)}')
    return out

@kontrol('panel_zemini_var', 'N166: modal pencere yarı saydam (açılış hareketi sürerken) çekilmiş kare; panel zemini yok sanılıyor / harita yazı arkasından sızıyor')
def _panel_zemini_var():
    g = oku('araclar/kalite_gecidi.py'); out = []
    for d in (r'MODAL_HAZIR\s*=', r"'zemin_yok'", r'wait_for_function\(MODAL_HAZIR'):
        if not re.search(d, g): out.append(f'geçit imzası yok: {d}')
    ar = oku('kaynak/oyun.js')
    if not re.search(r'brf_zemin', ar): out.append('us(): panel koyu zemini (brf_zemin) yok')
    return out

# N134-2 arayüz takımı: ekranda yazı yalnız kaynak/arayuz.js bileşenleriyle kurulur. Hedef 0; o zamana kadar mandal:
# sayı artarsa KIRMIZI, azalırsa tavan aynı işlemde indirilir (inmeyen tavan da KIRMIZI).
ARAYUZ_TAVAN = 218

def bilesen_disi_yazi():
    desen = re.compile(r'\badd\s*\.\s*(?:text|bitmapText)\s*\(|\bmake\s*\.\s*text\s*\(')
    return sum(len(desen.findall(oku('kaynak/' + f))) for f in sorted(os.listdir(yol('kaynak'))) if f.endswith('.js') and f != 'arayuz.js')

@kontrol('arayuz_mandal', 'N134: bileşen dışında serbest add.text (Plaka/Kurdele/Dugme/Kutu/Panel/Muhur kullanılır; uçan sayı: UcanSayi)')
def _():
    n = bilesen_disi_yazi()
    if n > ARAYUZ_TAVAN: return [f'bileşen dışı add.text {n} > tavan {ARAYUZ_TAVAN} (yeni yazı bileşenle kurulur)']
    if n < ARAYUZ_TAVAN: return [f'bileşen dışı add.text {n} < tavan {ARAYUZ_TAVAN}: gerileme.py ARAYUZ_TAVAN = {n} yap']
    return []

# Kural 5 / N80 / P1: görsel olan kodla çözülmez (bugünkü kullanım tavan; yenisi eklenemez)
tavan('kod_cizimi_graphics', 'Kural 5: kodla yeni çizim (graphics) eklendi', r'(?:add|make)\.graphics\(', 148)
tavan('kod_cizimi_sekil', 'Kural 5: kodla yeni şekil (rectangle/circle/...) eklendi', r'add\.(?:rectangle|circle|ellipse|triangle|line|star|polygon)\(', 93)
yok('kod_cizimi_zemin', 'Kural 5: düz renk zeminli yazı etiketi', r'backgroundColor:(?!\s*"#000000")[^,\n}]*')
tavan('buyuk_harf_yerelsiz', 'T21/N83: yerelsiz toUpperCase (i → I, İ kaybolur)', r'\.toUpperCase\(\)', 4)
yok('sayi_cihaz_yereli', 'T21: sayı biçimi oyunun diline değil cihaza bağlı', r'toLocaleString\(\s*\)')
var('sayi_binlik', 'N105: binlik ayırıcı TR "." EN ","', r'toLocaleString\(Ue\(\)\)', yer=r'function sayiYaz\(')
var('yazi_cozunurluk', 'N117: yazı dokusu cihaz piksel oranında üretilmiyor (bulanık)', r'\.setResolution\(')
yok('tekrar_dene_yok', 'P8: oyuncuya "Tekrar dene" ekranı', r'"(?:[^"\\\n]|\\.)*(?:[Tt]ry [Aa]gain|[Tt]ekrar [Dd]ene(?!y))(?:[^"\\\n]|\\.)*"')
var('dugme_tepkisi', 'P9/O3: düğme dokununca basılma ve ses vermiyor', r'"pointerdown"', r'V\("click"', yer=r'function Dugme\(')
var('dugme_tepkisi_menu', 'P9/O3: menü düğmesi tepkisiz', r'"pointerdown"', r'V\("click"', yer=r'function menuDugme\(')

@kontrol('emoji_kodda_yok', 'N97/P1: sözlük dışında, koddaki bir metinde emoji/özel simge')
def _():
    emoji = re.compile(u'[\u2139\u2300-\u23ff\u25a0-\u27bf\u2b00-\u2bff\U0001F000-\U0001FAFF]')
    out = [f'oyun.js: {m.group(0)[:60]}' for m in re.finditer(r'"(?:[^"\\\n]|\\.)*"', oyun()) if emoji.search(m.group(0))]
    # bugün kalan 10: görseli varsa gizlenen kapatma/hilal karakterleri ve sv_el yokken çizilen ok (yenisi eklenemez)
    return [f"emoji/simge sayısı {len(out)} > tavan 10; son: {out[-1]}"] if len(out) > 10 else []

@kontrol('ses_cagri_dosyali', 'N106: kodda çağrılan sesin dosyası yok (sessiz an)')
def _():
    var_ = {f.rsplit('.', 1)[0] for f in os.listdir(yol('ses'))}
    ad = set(re.findall(r'(?<![\w.$])(?:V|Ie)\("([a-z0-9_]+)"\s*[,)]', oyun()))
    if len(ad) < 20: return [f'ses çağrıları okunamadı ({len(ad)})']
    return [f'sessiz: {a}' for a in sorted(ad) if a not in var_ and 'ses_' + a not in var_ and not any(v.startswith(a + '_') for v in var_)]

@kontrol('metin_mantik', 'N127/T26: ekrandaki sayı/vaat koddaki değerle tutmuyor (araclar/metin_mantik.py, node ister)')
def _():
    r = subprocess.run([sys.executable, yol('araclar', 'metin_mantik.py')], capture_output=True, cwd=KOK, timeout=120, env={**os.environ, 'PYTHONIOENCODING': 'utf-8'})
    return [] if r.returncode == 0 else (r.stdout + r.stderr).decode('utf-8', 'replace').strip().splitlines()[-6:]

# A1 tabloları (ANAYASA 1): yazı rolleri, süsleme, malzeme, hareket, terim; şema + tablolar arası tutarlılık (araclar/tablolar.py)
@kontrol('tablolar_gecerli', 'A1: tasarım sistemi tabloları (yazi_rolleri, susleme_seviyeleri, malzemeler, hareket, terimler) şemaya ve birbirine uymuyor')
def _():
    import importlib.util
    sp = importlib.util.spec_from_file_location('tablolar', yol('araclar', 'tablolar.py'))
    mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
    return mod.denetle()[:8]

# Kural 1 ve 4a: hiçbir efekt/görsel/ses sessizce düşmez; Dokunulmayacaklar: denge zorlukları
ENVANTER = 'araclar/kural_envanteri.json'
def envanter_durumu():
    s = oyun() + oku('kaynak/sablon.html')
    return {'dosya': sorted(set(re.findall(r'(?:assets|ses|canli|acilis)/[\w./-]+\.(?:webp|png|jpg|mp3|mp4|webm)', s))),
            'efekt_ses': sorted(set(re.findall(r'\b(?:efx|anim)_\w+', s)) | set(re.findall(r'(?<![\w.$])(?:V|Ie)\("([a-z0-9_]+)"\s*[,)]', s))),
            'zor': re.findall(r'(?m)^\s+zor: ([\d.]+),', oyun())}

# N385: BILEREK degistirilen varlik -> halefi. Eski adin eksikligi yalniz halefi hala envanterdeyse kabul edilir (5ea0a2a3, N205/N228: stage1_tam yeni resim).
ENVANTER_YERINE = {'assets/vakayiname_cerceve.webp': 'assets/vakayiname_cerceve_genis.webp', 'canli/tablo_stage1_tam.mp4': 'canli/tablo_stage1_tam_genis.mp4', 'canli/tablo_stage1_tam_maske.png': 'canli/tablo_stage1_tam_genis_maske.png', 'assets/hud_kaynak_plakasi.webp': 'assets/hud_kaynak_plakasi_kisa.webp'}

@kontrol('envanter_eksilmez', 'Kural 1/4a: eski sürümde olan efekt, görsel ya da ses yenisinde yok')
def _():
    eski, yeni = json.loads(oku(ENVANTER)), envanter_durumu()
    return [f'eksildi ({k}): {x} (bilerek ise --kilitle)' for k in ('dosya', 'efekt_ses') for x in sorted(set(eski[k]) - set(yeni[k])) if not (ENVANTER_YERINE.get(x) in yeni[k])][:20]

def tablo_spots(o):
    """Her harita satiri icin (ad, spots dizisinin ici). Dizi KENDI kapanisinda biter (parantez eslemesi): satir sonu yorumu ya da ic ice dizi sonrakinin noktalarini yuva saymaz."""
    out = []
    basl = [(m.start(), m.group(1)) for m in re.finditer(r'(?m)^  (harita_\w+): \{\r?\n    img: "\w+"', o)]
    for k, (i, ad) in enumerate(basl):
        son = basl[k + 1][0] if k + 1 < len(basl) else len(o)
        m = re.search(r'\n    spots: \[', o[i:son])
        if not m: continue
        j = i + m.end(); d = 1; q = j
        while q < son and d:
            c = o[q]
            d += (c == '[') - (c == ']')
            q += 1
        out.append((ad, o[j:q - 1]))
    return out

@kontrol('zemin_kucultme_sinirli', 'N152-4: kule/yuva zemini komşuya değmesin diye %15\'ten fazla KÜÇÜLTÜLMEZ (kaide ≈ inşa yuvası); çakışma yuva aralığıyla çözülür')
def _():
    o = oyun(); out = []
    m = re.search(r'var ZEMIN_MIN_K = ([\d.]+);', o)
    if not m or float(m.group(1)) < 0.85: out.append('ZEMIN_MIN_K yok ya da 0,85\'in altında')
    for c in re.findall(r'zeminSigdir\([^;]*\)', o):
        if 'ZEMIN_MIN_K' not in c and not c.startswith('zeminSigdir(spots'): out.append('zeminSigdir sabit alt sınırla çağrılıyor: ' + c[:80])
    # TABLO.spots: elips uzaklığı (yükseklik/genişlik 0,62/1,35; en geniş zemin ≈ 277 birim) 238'in altına inen yuva çifti
    for ad, seg in tablo_spots(o):
        pts = [(int(x), int(y)) for x, y in re.findall(r'b\((-?\d+), (-?\d+)\)', seg)]
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                if ((pts[i][0] - pts[j][0]) ** 2 + ((pts[i][1] - pts[j][1]) / (0.62 / 1.35)) ** 2) ** 0.5 < 238: out.append(f'{ad}: yuva {i}-{j} aralığı 238 birimin altında')
    return out[:20]

var('sahne_temiz', '30 Ara: savaş ve savaş arayüzü her açılışta sıfırlanır; önceki savaştan ipucu, duyuru sırası ya da eşya gücü taşınmaz', r'super\("Battle"\);\s+sahneIlk\(this\);\s+\}\s+init\(e\) \{\s+sahneTemiz\(this\);', r'super\("Hud"\);\s+sahneIlk\(this\);\s+\}\s+init\(e\) \{\s+sahneTemiz\(this\);')

var('yer_menzil', '30 Ara: yola uzak kule yerinde menzil yolun yarısını görüyordu, kışla askeri yola yetişmiyordu', r'this\.lv\.range \* this\.yerK \* \(this\.s\.menzilCarpani', r'defaultRally\(a, i, this\.lv\.range \* this\.yerK\)')

@kontrol('denge_zor_kilidi', 'Dokunulmayacaklar: bölüm zorluk (zor) değerleri değişti')
def _():
    return [] if json.loads(oku(ENVANTER))['zor'] == envanter_durumu()['zor'] else ['zor değerleri kilitten farklı (inceleyen onayıyla: --kilitle)']

var('kayit_anahtari', 'Dokunulmayacaklar: kayıt anahtarı değişirse eski ilerleme kaybolur', r'KAYIT = "hanedan-kusatmasi-save-v1",', r'getItem\("hanedan-kusatmasi-save-v1"\)', r'setItem\("hanedan-kusatmasi-save-v1", JSON')

@kontrol('cam_kapsami', 'N122: cam parşömen/kurdele/madalyon/mühür gibi malzemeye uygulanmış')
def _():
    m = re.search(r'(?ms)^DUGME = \{.*?\}\s*$', oku('araclar/cam_uret.py'))
    if not m: return ['cam listesi (DUGME) okunamadı']
    return [f'cam listesinde: {a}' for a in re.findall(r"'(\w+)': \(", m.group(0)) if re.search(r'parsomen|tomar|kurdele|madalyon|muhur|vakayiname|mektup', a)]

# mağaza, reklam, gizlilik
@kontrol('gecis_reklami_yok', 'N141: zorunlu (bölüm arası geçiş) reklam kalktı; kod, birim kimliği ya da yorum geri gelmemeli')
def _():
    desen = r'(?i)interstitial|gecisReklam|gecisGerekli|gecisZaman|reklam\.gecis|HanedanReklam\??\.gecis|ge[çc]i[şs] reklam|3940256099942544/(4411468910|1033173712)'
    dosyalar = ['kaynak/' + d for d in sorted(os.listdir(yol('kaynak'))) if d.endswith(('.js', '.html'))] + ['index.html', 'codemagic.yaml', 'capacitor.config.json']
    out = []
    for d in dosyalar:
        m = re.search(desen, oku(d))
        if m: out.append(f'{d}: {m.group(0)}')
    return out

@kontrol('habercisiz_testleri', 'N141: Habercisiz Krallık sahibine anında ödül, günlük sınır korunur (birim testleri)')
def _():
    r = subprocess.run(['node', '--test', yol('araclar', 'habercisiz_testi.js')], capture_output=True, text=True, encoding='utf-8', errors='replace')
    return [] if r.returncode == 0 else ['node --test araclar/habercisiz_testi.js kırmızı']

@kontrol('reklam_izin_sirasi', 'N58: önce AB onay formu, sonra iOS izleme izni; reddedilirse kişiselleştirilmemiş')
def _():
    g = govde(r'async function reklamBaslat\(')
    a, b = g.find('showConsentForm'), g.find('requestTrackingAuthorization')
    return [] if 0 <= a < b and 'npa: !kisisel' in g else ['onay sırası ya da npa bozuk']

var('puan_penceresi', 'N62: puanlama en çok 3 kez, 30 gün arayla, ilk oturumda değil', r'>= 3', r'30 \* 864e5', r'PUAN_ILK_OTURUM', r'requestReview', yer=r'function puanSor\(')
var('magaza_sartlari', 'N58: olasılıklar, geri yükleme, koşullar ve gizlilik bağlantısı (Apple)', r'm\("gan\.olasilik"\)', r'Odeme\.geriYukle\(\)', r'stdeula', r'gizlilik\.html')
var('demo_uygulamada_yok', 'N118/N103: "Demo: örnek fiyatlar" gerçek uygulamada görünüyor', r'demoOdeme\(\) && [^\n]*"mg\.demo"')
yok('dsn_kodda_yok', 'N113: Sentry DSN koda gömülmüş', r'https://[0-9a-f]{16,}@[\w.-]+/\d+')
var('rapor_anonim', 'N113: hata raporunda IP/konum çıkarımı açık', r'infer_ip: "never"', r'geo: \{\}')
yok('rapor_replay_yok', 'N113: oturum tekrarı (replay) eklendi', r'replayIntegration|@sentry/replay')

@kontrol('eklenti_surumu_sabit', 'N58: mağaza/reklam eklentisi sürümü sabit değil (^ ya da ~)')
def _():
    d = json.loads(oku('package.json'))['dependencies']
    return [f'{a}: {d.get(a, "yok")}' for a in ('@capacitor-community/admob', '@capacitor-community/in-app-review', 'cordova-plugin-purchase') if not re.fullmatch(r'\d+\.\d+\.\d+', d.get(a, ''))]

var('ios_xcode_sabit', 'N65: xcode "latest" bırakılmış', r'xcode: 27\.\d+', dosya='codemagic.yaml')
var('ios_testflight_bekleme', 'N66: submit_to_testflight false olmalı', r'submit_to_testflight: false', dosya='codemagic.yaml')
var('acilis_zemini_native', 'N69: iOS/Android açılış görseli siyah değil', r'Splash\.imageset', r'windowSplashScreenBackground', dosya=("codemagic.yaml","araclar/android_hazirla.sh"))

@kontrol('akis_magaza_sikistir_yok', 'N54: magaza_sikistir.py (kalite kaybı) bir iş akışında çağrılıyor')
def _():
    d = ['codemagic.yaml'] + ['.github/workflows/' + f for f in os.listdir(yol('.github', 'workflows'))]
    return [f for f in d if re.search(r'(?m)^[^#\n]*magaza_sikistir', oku(f))]

@kontrol('kirp_ktx', 'yalniz KTX2 sayfanin kare yerlesimi kaydi yok/uyusmuyor: animasyon yanlis dilimlenir')
def _():
    import struct
    o = oyun()
    def tablo(ad): return json.loads(re.search(r'(?m)^var %s = (.*);\r?$' % ad, o).group(1))
    kirp, ktx = tablo('KIRP'), tablo('KTX')
    d4 = lambda v: (v + 3) // 4 * 4
    out = []
    for u, fw, fh, n in re.findall(r'url: "([^"]+\.webp)",\s*frameWidth: (\d+),\s*frameHeight: (\d+),\s*(?:endFrame: \d+,\s*)?frames: (\d+)', o):
        fw, fh, n = int(fw), int(fh), int(n)
        if u not in ktx or os.path.isfile(yol(u)) or not os.path.isfile(yol(ktx[u])):
            continue
        with open(yol(ktx[u]), 'rb') as f:
            w, h = struct.unpack('<II', f.read(28)[20:28])
        if u in kirp:
            if (d4(kirp[u][3]), d4(kirp[u][4])) != (d4(w), d4(h)):
                out.append(u + ': KIRP boyutu KTX2 ile uyusmuyor')
        else:
            s, r = w // fw, h // fh
            if not (s and r and d4(s * fw) == w and d4(r * fh) == h and s * r >= n):
                out.append(u + ': KIRP kaydi yok')
    return out[:12]


# N153: inceleyenin taze göz bulguları (savaş / harita / zafer)
var('yuva_belirgin', 'N153-a: boş taş yuvalar savaşta hep aynı baskınlıkta (yalnız kurulabilirken belirgin olmalı)', r'yuvaBelirgin\(\)', r'altin >= enAz \? 0\.8 : 0\.4', r'tutorial === "basics"')
var('hud_kale_serbest', 'N153-b: hız/duraklat düğmeleri kalenin üstüne biniyor', r'HX = \[US \+ UB / 2, US \+ UB \* 1\.5 \+ 8\]')
var('dalga_dugme_anlam', 'N153-c: dalga sürerken düğme hâlâ "Dalgayı başlat"', r'dugmeYazisi\(e\)', r'"hud\.callNext"', r'Sonraki dalgayı çağır \+\{n\}', r'Call next wave \+\{n\}')
var('can_bari_okunur', 'N153-d: düşman can çubuğu telefonda okunmuyor (8 px)', r'dusman: 12, elit: 12', r'130 : 90')
var('harita_kesik_dugum', 'N153-e: harita kenarında kesik bölüm düğümü', r'dugumKesmesiz\(sc, odak\)', r'this\.dugumKesmesiz\(Phaser\.Math\.Clamp')
var('cag_plakali', 'N153-f: "3. ÇAĞ" yazısı plakasız havada', r'Plaka\(this, 0, 96, "agac_ad_plakasi", G\(m\("era\.3"\)\)')
var('siradaki_belirgin', 'N153-g: sıradaki bölüm belirgin değil / geçilen yol noktaları baskın', r'rs\) this\.tweens\.add\(\{ targets: y, scale: y\.scale \* 1\.07', r'tur === "acik" \? 21 : 15', r'tur === "gecti" \? im\.setAlpha\(0\.8\)')
var('zafer_duzen', 'N153-h..l: zafer ekranı (başlık ortalı, etiketsiz sayı, iki bilgi ayrı öğe, puan tek satır, seviye hizası)', r'KA = 236', r'sayi = sy && "\+" \+ sy', r'ipucu \? \[\[ipucu', r'this\.add\.text\(SVX, BY')

def _ilk_kez(ad):
    import ilk_kez_oynayan as I
    return lambda pg, o: getattr(I, ad)(pg)

# süreç kuralları (dosyadan okunabilenler)
@kontrol('gerileme_listesi_tam', 'N130-A: kontrolün notlar/inceleme/gerileme.md satırı yok')
def _():
    md = oku('notlar/inceleme/gerileme.md')
    return [f'satır yok: {a}' for a, _k, _f in STATIK + TARAYICI if f'`{a}`' not in md]

@kontrol('yuva_gecitte', 'N130-B: yuva kuralı geçitten düşmüş')
def _():
    g = oku('araclar/kalite_gecidi.py')
    y = json.loads(oku('araclar/yuvalar.json'))
    out = [f'geçitte yok: {d}' for d in ('yuva_denetle(d, ekle)', 'gerileme.calistir()', 'cam_uret.denetle()', 'sys.exit(1)') if d not in g]
    return out + ([f'yuvalar.json küçülmüş ({len(y)})'] if len(y) < 20 else [])

@kontrol('gecit_cozunurluk', 'N130-C: geçit görüntüsü cihaz çözünürlüğünde değil')
def _():
    g = oku('araclar/kalite_gecidi.py')
    return [] if "'932x430,844x390'" in g and 'device_scale_factor=3' in g else ['932x430 @3x (2796x1290) varsayılanı yok']

@kontrol('test_uc_hata', 'N53: test pageerror yanında oyunun HATA panelini de saymalı')
def _():
    return [f'{d}: {x} toplanmıyor' for d in ('araclar/gerileme.py', 'araclar/kalite_gecidi.py') for x in ('pageerror', 'HATA #') if x not in oku(d)]

@kontrol('bagimsiz_goz_sarti', 'N131/N132: kalibrasyonsuz ve bağımsız rapor olmadan "GEÇİT TEMİZ" yazılmış')
def _():
    p = yol('notlar', 'inceleme', 'onay_bekleyen.md')
    if not os.path.exists(p) or not re.search(r'(?m)^[#*\- ]*GEÇİT TEMİZ', oku('notlar/inceleme/onay_bekleyen.md')): return []
    out = []
    d = yol('notlar', 'inceleme', 'bagimsiz')
    if not os.path.isdir(d) or not os.listdir(d): out.append('notlar/inceleme/bagimsiz/ raporu yok')
    k = yol('notlar', 'inceleme', 'kalibrasyon.md')
    if not os.path.exists(k) or 'KALİBRASYON TAMAM' not in oku('notlar/inceleme/kalibrasyon.md'): out.append('KALİBRASYON TAMAM yok')
    return out

var('dagitim_isareti', 'N148-3: mağaza paketi dağıtım diye işaretlenmiyor (demo ödeme açık kalır)', r'dagitim:1', dosya='araclar/www_hazirla.js')

@kontrol('ucan_saldiri_yok', 'N148-4: uçan düşman engellenemez, saldırı animasyonu hiç oynamaz; kayıtlı olmamalı')
def _():
    o = oyun()
    ucan = [a for blok, a in re.findall(r'(flying: !0,(?:(?!flying)[\s\S]){0,200}?art: "(\w+)")', o)]
    ucan += re.findall(r'"flying": !0[^\n]*?"art": "(\w+)"', o)
    if not ucan: return ['uçan düşman bulunamadı']
    return [f'{a}_saldiri kayıtlı' for a in ucan if re.search(rf'(?m)^\s+{a}_saldiri: ', o)]

@kontrol('duz_yuz', 'N119/N148: düğme/sekme yüzü düz boya (göz kalibrasyonda kaçırdı)')
def _():
    import duz_yuz
    return [f'{ad}: {ne} (ton aralığı {t}, eşik {duz_yuz.ESIK})' for ad, ne, t in duz_yuz.denetle()]

@kontrol('harita_kapisi', 'N376: bagli harita OYUNUN CIZDIGI karede olcum kapisindan gecmeden acik (yol-kopru agzi, kule tabani/ortmesi, kahraman, kale/kule tepesi-HUD, dusman yol boyasinda; araclar/harita_kapisi.py)')
def _():
    r = subprocess.run([sys.executable, '-X', 'utf8', yol('araclar', 'harita_kapisi.py'), '--denetle'], capture_output=True, text=True, encoding='utf-8')
    return [] if r.returncode == 0 else [l for l in (r.stdout + r.stderr).splitlines() if 'BULGU' in l] or ['harita_kapisi cikis ' + str(r.returncode)]

def statik(sec=None):
    bulgu = []
    for ad, kusur, fn in STATIK:
        if sec and ad not in sec: continue
        try: r = fn()
        except Exception as e: r = [f'kontrol çalışmadı: {type(e).__name__}: {e}']
        bulgu += [(ad, kusur, x) for x in r]
    return bulgu

# ---------------------------------------------------------------- görsel denetim 21 Ara (brifing, harita, savaş menüleri)
var('brf_tam_boy', 'Savaş öncesi pencere tam boy açılır; yazılar okuma boyunun altına inmez', r'\(t\.ustPay = 18\), \(t\.ustGizle = !0\)', dosya='kaynak/ana_ekran.js')
var('yukleme_tween', '30 Ara: ipucu solarken yükleme biterse silinmiş levha boylanıyor, oyuncuya hata kutusu çıkıyordu', r'ipSay\.remove\(\), this\.tweens\.killAll\(\), ogeler\.forEach')
var('halka_menu_hud', 'Kule menüsü HUD düğmelerinin altında kalıyordu; bağlantı düz çizgiydi', r'for \(let \[c0, d0, c1, d1\] of yasak\)', r'"nokta_dolu"\)\.setDisplaySize', yer=r'class Zt \{')
yok('harita_disi_dikissiz', 'Harita dışı karartması/aynası dikey şeritler bırakıyordu (N177: tablo kamerasında gradyan dörtgen ve aynalı dolgu kaldırıldı)', r'k\.fillGradientStyle\(0, 0, 0, 0, \.\.\.al\)', r'ex = Math\.max\(60, \(W / uzak')
var('titresim_anahtari_kodda', 'N177/B13.1: titreşim anahtarı: We() kapalıyken çıkmalı, ayar düğmesi hk-ses içine kaydetmeli', r'if \(Ee\.haptik === !1\) return;', r'Ee\.haptik = !Ee\.haptik\), sesKaydet\(\)', r'typeof e\.haptik === "boolean"')
var('tarayici_hissi_css', 'N177: sablon.html tarayıcı hissi CSS/meta/jest engelleri eksik', r'overscroll-behavior: none', r'-webkit-touch-callout: none', r'-webkit-user-drag: none', r'-webkit-tap-highlight-color: transparent', r'user-select: none', r'touch-action: none', r'user-scalable=no', r'gesturestart', r'contextmenu', dosya='kaynak/sablon.html')
var('zoom_uclari_kod', 'N177: en uzak = harita ekranı doldurur (kaplaZoom), en yakın = doku 1:1; sınırda lastik; ara zemin düz renk', r'this\.minZoom = Math\.min\(zc, z0\)', r'this\.maxZoom = Math\.max\(z0, bire\)', r'haritaKenarRengi\(key\)', r'lastikOtur\(\) \{', r'e > this\.maxZoom\) i = ')
var('bilgi_karti_kapat', 'Kule bilgi kartında kapatma düğmesi yoktu', r'ds\(this, CW / 2 - 44', yer=r'towerInfo\(e\) \{')

# ---------------------------------------------------------------- tarayıcı (tek headless oturum)
M = "window.__game.scene.getScene('Map')"

def b_acilis(pg, o):
    return []  # hata paneli / pageerror / eksik doku her adımdan sonra genel olarak toplanır

TAKVIM_AC = 'window.takvimHazir=()=>!0; P().takvim={gun:0,son:""}; s.takvimAc()'

def b_yazi_boyu(pg, o):
    # 39 punto kurali Crimson Text'in gorunen boyudur; Texturina ('Govde') ayni puntoda daha iridir (kucuk harf 0.50 / 0.42)
    out = []
    for ad, js in (('ayarlar', 's.settings()'), ('brifing', 's.stagePanel(ce.find(e=>e.id===5))'), ('takvim', TAKVIM_AC), ('kahraman', 's.heroDetay("aldric")')):
        o.ac(pg, js)
        k = pg.evaluate(f"""()=>{{const s={M}, out=[]; const gez=(n)=>{{ if(!n.visible) return; if(n.list) return n.list.forEach(gez); if(n.type==='Text' && n.text.trim() && parseFloat(n.style.fontSize)*(/Govde/.test(n.style.fontFamily)?0.5/0.42:1)<39) out.push(n.text.slice(0,30)+' '+n.style.fontSize); }}; (s.modal??[]).forEach(gez); return out.slice(0,4)}}""")
        out += [f'{ad}: {x}' for x in k]
    return out

def b_hiza(pg, o):
    # ayni tip ve boydaki her yazinin taban cizgisi ayni olculur (tuval havuzu hatasi, 28 Ara) ve ayni satirdaki ayni tur yazilar tek boydadir
    out = []
    for ad, js in (('emanetler', 's.sanSalonu()'), ('kahraman', 's.heroPanel()'), ('basarimlar', 's.sanSalonu("ganimet")'), ('emanetler 2', 's.sanSalonu()'), ('pazar', 's.magaza("pazar")'), ('etkinlikler', 's.etkinlikler()'), ('ayarlar', 's.settings()'), ('brifing', 's.stagePanel(ce.find(e=>e.id===5))')):
        o.ac(pg, js); pg.wait_for_timeout(1200)
        k = pg.evaluate(f"""()=>{{const s={M}, tip={{}}, sat={{}}, out=[]; const gez=l=>l.forEach(n=>{{ if(!n.active||n.visible===false) return; if(n.type==='Text'&&n.text.trim()){{ const m=n.style.metrics, q=n.getWorldTransformMatrix(); (tip[n.style._font]??={{}})[m.ascent.toFixed(1)]=n.text.slice(0,20); (sat[[Math.round(q.ty/2),n.style.fontSize,n.originY,n.style.fontStyle,n.style.color]]??=[]).push(n); }} n.list&&gez(n.list); }}); gez(s.modal??[]); for(const f in tip) if(Object.keys(tip[f]).length>1) out.push('taban '+f.slice(0,24)+' '+JSON.stringify(tip[f])); for(const f in sat){{ const b=sat[f].map(n=>n.scaleY); if(Math.max(...b)-Math.min(...b)>0.02&&Math.min(...b)>0.5&&Math.max(...b)<=1) out.push('boy '+sat[f].map(n=>n.text.slice(0,14)+':'+n.scaleY.toFixed(2)).join(', ')); }} return out.slice(0,4)}}""")
        out += [f'{ad}: {x}' for x in k]
    # odul kartinda sayi bolunmez: 45,2K karti "+45" / ",2K Hazine" gosteriyordu (28 Ara)
    out += pg.evaluate("""()=>[7,950,1234,45200,190000,1500000,2.5e9].flatMap(n=>['treasure','diamonds'].map(t=>{const y=yi({[t]:n})[1],a=(y.match(ODUL_SAYI)||[''])[0],b=sayiYaz(n);return a===b&&!/^[.,\\d]/.test(y.replace(ODUL_SAYI,'').trim())?0:`odul karti: ${b} -> ${a}`})).filter(Boolean)""")
    return out

def b_titreme(pg, o):
    out = []
    # arka plan dosyalari inmeden acilan pencerenin yerinde once 'yukleniyor' kutusu durur: o ayri penceredir, olcume karismaz
    pg.wait_for_function('()=>ARKA.hazir', timeout=120000)
    for ad, js in (('ayarlar', 's.settings()'), ('brifing', 's.stagePanel(ce.find(e=>e.id===5))'), ('takvim', TAKVIM_AC)):
        o.kapat(pg)
        iz = pg.evaluate(f"""()=>new Promise(bit=>{{const s={M}; {js}; const iz=[]; let n=0; const kare=()=>{{ const k=(s.modal??[]).slice(1).find(x=>x.setScale&&x.active); if(k) iz.push([k.x,k.y,k.scaleX]); if(++n<45) requestAnimationFrame(kare); else bit(iz); }}; requestAnimationFrame(kare); }})""")
        if len(iz) < 10: out.append(f'{ad}: pencere izlenemedi'); continue
        for i, adi, esik in ((0, 'x', 0.5), (1, 'y', 0.5), (2, 'ölçek', 0.001)):
            bolen = abs(iz[-1][2]) or 1 if i == 2 else 1
            f = [(b[i] - a[i]) / bolen for a, b in zip(iz, iz[1:])]
            yonler = [d > 0 for d in f if abs(d) > esik]
            donus = sum(1 for a, b in zip(yonler, yonler[1:]) if a != b)
            if donus > 0: out.append(f'{ad}: {adi} {donus} kez yön değiştirdi')
    return out

def b_tween_sizinti(pg, o):
    # sahnesi kalmamış (silinmiş) nesneyi hâlâ döndüren tween = sızıntı
    yetim = f"()=>{M}.tweens.getTweens().filter(t=>t.targets?.some(x=>x&&x.type&&!x.scene)).length"
    out = []
    for ad, js in (('kahraman', 's.heroDetay("aldric")'), ('takvim', TAKVIM_AC), ('brifing', 's.stagePanel(ce.find(e=>e.id===5))')):
        o.ac(pg, js); o.kapat(pg); pg.wait_for_timeout(900)
        # kapanis animasyonu oyun saatiyle biter: yavas cizen makinede 0,9 sn'de bir kare bile gecmiyordu
        pg.evaluate(f"()=>{{const s={M}; let z=window.__game.loop.time; for(let i=0;i<60;i++){{z+=33; s.sys.step(z,33)}}}}")
        n = pg.evaluate(yetim)
        if n:
            kim = pg.evaluate(f"()=>{M}.tweens.getTweens().flatMap(t=>(t.targets??[]).filter(x=>x&&x.type&&!x.scene).map(x=>x.type+':'+(x.texture?.key??x.text??'?')+' sure '+t.duration+' '+JSON.stringify((t.data??[]).map(q=>q.key)))).join('; ')")
            out.append(f'{ad} kapanınca {n} yetim tween: {kim}')
    return out

def b_doku_birakma(pg, o):
    out = []
    for js in ('s.heroDetay("aldric")', 's.magaza("hazine")', 's.vakayiname()'):
        o.ac(pg, js)
        # yavaş kare taklidi: kapanış başlar, döngü 700 ms uyur; pencere hâlâ duruyorken dokusu silinmiş olmamalı
        k = pg.evaluate(f"""()=>new Promise(bit=>{{const s={M}, g=window.__game, solan=[...(s.modal??[])]; s.closeModal(); g.loop.sleep(); setTimeout(()=>{{ const out=[]; const gez=(n)=>{{ if(!n.active) return; if(n.list) return n.list.forEach(gez); const k=n.texture&&n.texture.key; if(n.type!=='Text'&&n.type!=='Graphics'&&k!==undefined && (k==='__MISSING'||!n.texture.source?.length)) out.push(n.type); }}; solan.forEach(gez); g.loop.wake(); bit(out.slice(0,3)); }}, 700); }})""")
        out += [f'{js}: solan pencerenin dokusu erken bırakıldı ({x})' for x in k]
        pg.wait_for_timeout(900)
    return out

def b_brifing_tween(pg, o):
    # listede hedefsiz (durdurulup atılmış) tween varken brifing kapanınca hata çıkmamalı
    o.ac(pg, 's.stagePanel(ce.find(e=>e.id===5))')
    pg.evaluate(f"""()=>{{const s={M}, asil=s.tweens.getTweens; s.tweens.getTweens=function(){{return [...asil.call(this),{{targets:null,remove(){{}}}}]}}; s.closeModal(); window.__geri=()=>{{s.tweens.getTweens=asil}};}}""")
    pg.wait_for_timeout(900)
    pg.evaluate("()=>window.__geri()")
    return []

def b_takvim_kart(pg, o):
    o.ac(pg, TAKVIM_AC)
    r = pg.evaluate(f"""()=>{{const s={M}, out=[]; const hepsi=[]; const gez=(n)=>{{ if(n.list) return n.list.forEach(gez); hepsi.push(n); }}; (s.modal??[]).forEach(gez);
      const kart=hepsi.filter(n=>/^takvim_gun_karti/.test(n.texture?.key??'')); const gun=hepsi.filter(n=>n.type==='Text'&&/^(\\d+\\. Gün|Day \\d+)$/.test(n.text));
      if(kart.length!==7||gun.length!==7) return ['kart '+kart.length+' gün yazısı '+gun.length];
      kart.forEach((k,i)=>{{const a=k.getBounds(), b=gun[i].getBounds(); if(k.displayWidth<239||k.displayHeight<303) out.push('kart küçük '+Math.round(k.displayWidth)+'x'+Math.round(k.displayHeight));
        const merkez=(b.centerY-a.y)/a.height, en=b.width/a.width;
        if(merkez<0.05||merkez>0.24||en>0.62) out.push((i+1)+'. gün yazısı şerit dışında (yükseklik '+merkez.toFixed(2)+', en '+en.toFixed(2)+')'); }});
      return out.slice(0,4)}}""")
    return r

def b_muhur_basma(pg, o):
    o.ac(pg, TAKVIM_AC)
    pg.wait_for_function("window.__game.textures.exists('efx_muhur_basma')", timeout=30000)
    var_ = pg.evaluate(f"""()=>new Promise(bit=>{{const s={M}, kap=s.modal[1]; s.takvimAn(kap,0,-30,{{treasure:200}},1,[0,0]); setTimeout(()=>{{ const bul=(n)=>n.texture?.key==='efx_muhur_basma'||(n.list??[]).some(bul); bit(bul(kap)); }},120); }})""")
    return [] if var_ else ['ödül alınca mühür basma animasyonu oynamadı']

def b_geri_tusu(pg, o):
    o.ac(pg, 's.settings()'); pg.evaluate("()=>window.geriTusu()"); pg.wait_for_timeout(600)
    n = pg.evaluate(f"()=>{M}.modal?.length??0")
    return ['geri tuşu açık pencereyi kapatmadı'] if n else []

def b_eksik_doku(pg, o):
    for js in ('s.sanSalonu("emanet")', 's.cantaPanel()', 's.magaza("ayricalik")', 's.tacAgaci()', 's.etkinlikler()'):
        o.ac(pg, js)
    return []

_MG_YAZI = """()=>{const out=[], gez=(n)=>{ if(n.visible===false) return; if(n.type==='Text') out.push(n.text); (n.list??[]).forEach(gez); };
  window.__game.scene.getScene('Map').modal.forEach(gez); return out}"""

def b_magaza_demo(pg, o):
    # N148-3: mağaza paketinde demo etiketi ve örnek fiyat yok; fiyat mağazadan yerel gelir
    ornek = ('₺', '$2.99', '$4.99', '$9.99', '$19.99', '$39.99', '$6.99')
    out = []
    def bak(durum, beklenen):
        for js in ('s.magaza("hazine")', 's.magaza("ayricalik")', 'P().teklif={ilkAn:Date.now(),enGec:Date.now(),saat:48,gosterildi:!1}; s.zaferTeklifi()'):
            o.ac(pg, 'P().magaza={}; ' + js)
            y = ' | '.join(pg.evaluate(_MG_YAZI))
            if re.search(r'Demo[:\s]', y): out.append(f'{durum}: demo yazısı görünüyor')
            if any(x in y for x in ornek): out.append(f'{durum}: koddaki örnek fiyat görünüyor')
            if beklenen not in y: out.append(f'{durum}: "{beklenen}" fiyatı yok')
            o.kapat(pg)
    try:
        pg.evaluate("()=>{window.__ort=window.HK_ORTAM; window.HK_ORTAM={...window.__ort, dagitim:1}}")
        bak('mağaza paketi, fiyat gelmedi', '…')
        pg.evaluate("""()=>{window.HK_ORTAM=window.__ort; window.Capacitor={isNativePlatform:()=>true,getPlatform:()=>'ios'};
          window.CdvPurchase={Platform:{APPLE_APPSTORE:'a',GOOGLE_PLAY:'g'},store:{get:()=>({pricing:{price:'€7,77'}})}}}""")
        bak('uygulama', '€7,77')
    finally:
        pg.evaluate("()=>{window.HK_ORTAM=window.__ort; delete window.Capacitor; delete window.CdvPurchase}")
    return out

def b_ogretici_kart(pg, o):
    # N99: henüz yüklenmemiş dokuyu gösteren öğretici kartı
    pg.evaluate("()=>{const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:5});}")
    pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&window.__game.scene.isActive('Hud'))})()", timeout=90000)
    pg.wait_for_timeout(2500)
    pg.evaluate("()=>{window.__game.scene.getScene('Hud').messageCard('deneme','kule_ejder_2')}")
    pg.wait_for_timeout(3000)
    return []

# N143: kozmetik gücü gerçek savaşta. Modül sayfaya yalnız bu test için eklenir; döngü uyutulur, savaş sabit adımla yürür.
_KOZ_JS = """async ([ayar, giyin]) => {
  const g = window.__game, K = window.Kozmetik, B = g.scene.getScene('Battle'), P0 = Object.getPrototypeOf(B);
  // önceki koşu, savaş kurulur kurulmaz oyun saatini uyuttu: arayüz sahnesi açılmayı bekliyor olabilir. Önce açılsın, sonra ikisi birlikte kapansın.
  g.loop.wake(); for (let i = 0; i < 100 && g.scene.isActive('Battle') && !g.scene.isActive('Hud'); i++) await new Promise(r => setTimeout(r, 50));
  g.scene.getScenes(true).forEach(x => x.scene.key !== 'Arka' && g.scene.stop(x.scene.key));
  await new Promise(r => setTimeout(r, 300));
  localStorage.clear(); it('tr'); const s = P();
  // P() bellekteki kayıttır: her koşu aynı kayıtla başlar
  window.__kozTaban ??= JSON.stringify(s); for (const k of Object.keys(s)) delete s[k]; Object.assign(s, JSON.parse(window.__kozTaban));
  Object.assign(s, { lang: 'tr', identity: 'commander', kingdom: 'Test', sefer: 2, hero: 'velmora', mapSeen: 40 });
  s.bestStars = {}; for (let i = 1; i <= 32; i++) s.bestStars[i] = 3;
  s.rehber = { ilk: 1, z1: 1, z2: 1, z3: 1, z8: 1, hz: 1, el: 1 }; s.seenTowers = Object.keys(oe); s.seenEnemies = Object.keys(Te);
  s.tutorialDone = { basics: 1, hero: 1, spell: 1, rally: 1, branch: 1, combo: 1, burn: 1, mine: 1, flying: 1, fusion: 1 };
  s.perdeGor = { 1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 1 };
  if (giyin) { for (const u of K.URUNLER) K.satinAlindi(s, u.id); K.setKusan(s, 'kizil_ay'); }
  j();
  const H = g.scene.getScene('Hud'), HP = Object.getPrototypeOf(H), modal = HP.modal; HP.modal = () => Promise.resolve();
  const zar = Math.random, tohumla = (k = 0) => { let t = 12345 + k * 7919; Math.random = () => ((t = (t * 1664525 + 1013904223) >>> 0) / 4294967296); Phaser.Math.RND.sow(['koz']); };
  const create = P0.create; let hazir = false;
  P0.create = function (...a) { tohumla(); create.apply(this, a); g.loop.sleep(); hazir = true; };
  // efekt ve ses savaş zarından (Math.random) pay alır, saldırı sayfası inmişse atış gecikir: ikisi de inen dosyaya bağlı.
  // Test ikisini de susturur; savaş kuralları aynen çalışır.
  const sesV = window.V, sesIe = window.Ie; window.V = window.Ie = () => {};
  const bos = () => new Proxy(function () {}, { get: (h, k) => (k === 'then' ? undefined : bos()), apply: () => bos() });
  try {
    tohumla();
    g.scene.start('Battle', { stageId: 9, ...ayar });
    for (let i = 0; i < 900 && !hazir; i++) await new Promise(r => setTimeout(r, 100));
    if (!hazir) return { hata: 'savaş açılmadı' };
    const sc = g.scene.getScene('Battle');
    tohumla();
    sc.ikinciSans = true; sc.zincir = 0; sc.zSon = undefined; sc.zMax = 0; sc.elitSay = 0;
    sc.fx = bos();
    const turler = K.KULELER;
    turler.forEach((t, i) => i < sc.stage.buildSpots.length && sc.placeTower(i, t, 1));
    for (const t of sc.towers) if (t) t.playAttack = () => 0;
    const atis = {}, iz = [], once = new Map();
    let dusman = 0;
    for (let n = 0; n < 1500 && !sc.ended; n++) {
      if (!sc.waves.spawning && !sc.enemies.length && sc.waves.index + 1 < sc.waves.total) sc.startNextWave();
      // oyun saati de sabit adımla: döngü uyurken time.now donar ve önceki koşudan kalan an farkı sonuca karışır
      tohumla(n + 1); sc.time.now = 1e7 + n * 50; sc.paused = false; sc.speed = 1 / (window.OYUN_TEMPO || 1); sc.update(1e7 + n * 50, 50);
      // atışta atanan bekleme (yalnız yükseldiği adım)
      for (const t of sc.towers) if (t && t.def.id !== 'barracks') { if (t.cd > (once.get(t) ?? Infinity) + 1e-9) atis[t.def.id] = Math.max(atis[t.def.id] ?? 0, t.cd / t.lv.rate); once.set(t, t.cd); }
      dusman = Math.max(dusman, sc.enemies.length);
      if (n % 25 === 0) iz.push([sc.gold, sc.castleHp, sc.kills, sc.enemies.length, Math.round(sc.enemies.reduce((a, e) => a + e.dist + e.hp, 0))].join(':'));
    }
    const asker = sc.towers.find(t => t && t.def.id === 'barracks')?.soldiers[0]?.rate ?? null;
    return { iz: iz.join(' '), kale: sc.castleMax, atis, asker, dusman, oldurme: sc.kills, koz: sc.koz };
  } finally { window.V = sesV; window.Ie = sesIe; P0.create = create; HP.modal = modal; Math.random = zar; }
}"""

def _fark(a, b):
    for k in a:
        if a[k] != b[k]:
            if k != 'iz': return f'{k}: {a[k]} / {b[k]}'
            x, y = a[k].split(), b[k].split()
            i = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), min(len(x), len(y)))
            return f'iz[{i}]: {x[i:i+1]} / {y[i:i+1]}'

def b_kozmetik_guc(pg, o):
    pg.evaluate("()=>{ window.__kozAsil = window.Kozmetik; }")
    pg.add_script_tag(path=yol('kaynak', 'kozmetik.js'))
    pg.evaluate("()=>{ window.__kozAcik = Kozmetik.ACIK; Kozmetik.ACIK = true; }")
    out = []
    def kos(ayar, giyin):
        r = pg.evaluate(_KOZ_JS, [ayar, giyin])
        if r.get('hata'): raise RuntimeError(r['hata'])
        return r
    # ısınma: bölümün sayfaları savaş sırasında da iner; ilk koşular eksik kare sayısıyla farklı yürüyebilir.
    # Kozmetiksiz koşu art arda iki kez aynı çıkınca karşılaştırma tabanı olur.
    def taban(ayar):
        once = kos(ayar, False)
        for _ in range(6):
            pg.wait_for_timeout(2000)
            r = kos(ayar, False)
            if r == once: return r
            fark, once = _fark(once, r), r
        out.append(f'{ayar}: aynı tohum aynı sonucu vermiyor, karşılaştırma geçersiz ({fark})')
        return once
    try:
        rekabet = [('günlük', {'gunluk': 'cam', 'etk': 'gunluk'}), ('haftalık', {'gunluk': 'devler', 'etk': 'haftalik', 'kurallar': ['devler', 'akin']}),
                   ('akın', {'gunluk': 'akin', 'etk': 'akin', 'kurallar': ['akin']}), ('sonsuz', {'stageId': 99}), ('Kızıl Ay', {'stageId': 199}),
                   ('lig', {'mod': 'lig'}), ('sıralı/boss', {'sirali': True}), ('demir', {'mod': 'demir'})]
        for ad, ayar in rekabet:
            a, b = taban(ayar), kos(ayar, True)
            if not a['oldurme']: out.append(f'{ad}: savaş yürümedi (öldürme yok)')
            if a != b or b['koz'] is not None: out.append(f'{ad}: kozmetik sonucu değiştirdi ({_fark(a, b)})')
        a, b = taban({}), kos({}, True)
        if not b['koz'] or a['iz'] == b['iz']: out.append('sefer: kozmetik kancası çalışmıyor')
        oran = {'kale': b['kale'] / a['kale'], **{t: a['atis'][t] / b['atis'][t] for t in b['atis'] if b['atis'].get(t) and a['atis'].get(t)}}
        if a['asker']: oran['kışla'] = a['asker'] / b['asker']
        asan = {k: round(v, 4) for k, v in oran.items() if v > 1.08 + 1e-9}
        if asan: out.append(f'sefer: artış %8 üstünde: {asan}')
        print('  kozmetik sefer oranları:', {k: round(v, 4) for k, v in oran.items()}, 'güç', b['koz'])
    finally:
        pg.evaluate("()=>{ Kozmetik.ACIK = window.__kozAcik; window.Kozmetik = window.__kozAsil; Math.random && localStorage.clear(); window.__game.loop.wake(); }")
    return out

def b_g1_ilk_savas_oncesi(pg, o):
    """G1: (a) acilisHedef durum tablosu; (b) temiz kayıtla açılış <=8 sn ve BAŞLA'dan sonra Intro görülmeden Battle; ilk savaştan önce görülen ekran <=1 (Opening)."""
    out = []
    r = pg.evaluate("""()=>{const s=P(), y={identity:s.identity, bs:{...s.bestStars}}, g=()=>acilisHedef()[0]; const o={};
      s.identity=null; s.bestStars={}; o.yeni=g(); o.bekler0=ilkSecimBekler(); s.bestStars={1:3}; o.zafer=g(); o.bekler1=ilkSecimBekler(); s.identity='commander'; o.eski=g(); o.bekler2=ilkSecimBekler();
      s.identity=y.identity; s.bestStars=y.bs; return o}""")
    if r['yeni'] != 'Battle' or r['bekler0']: out.append(f"yeni oyuncu hedefi {r['yeni']} (Battle olmalı)")
    if r['zafer'] != 'Intro' or not r['bekler1']: out.append(f"1. zaferden sonra hedef {r['zafer']} (Intro olmalı)")
    if r['eski'] != 'Map' or r['bekler2']: out.append(f"kimlikli eski kayıt hedefi {r['eski']} (Map olmalı)")
    def bekle(p_, kosul, sn):
        """duvar saatiyle sn kadar bekler; ekran kartsiz makinede (saniyede 1 kareden az) oyun saatini 33 ms adimlarla ilerletir, yoksa gecis animasyonlari bitmeden sure doluyordu"""
        for _ in range(int(sn / .4)):
            if p_.evaluate(kosul): return
            p_.evaluate("()=>{const g=window.__game; if(!g?.loop?.time||!g.scene)return; let z=g.loop.time; for(let i=0;i<8;i++){z+=33; g.scene.update(z,33)}}")
            p_.wait_for_timeout(400)
        raise RuntimeError(f'{sn} sn icinde olmadi: {kosul[:90]}; acik sahneler ' + str(p_.evaluate("()=>window.__game?.scene?.getScenes(true).map(s=>s.scene.key)")))
    ctx = pg.context.browser.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); p2 = ctx.new_page()
    try:
        p2.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.clear();localStorage.setItem('hk-dil','tr')}window.__sah=[];setInterval(()=>{const g=window.__game;{const o=g?.scene?.getScene('Opening');if(o?.sys?.events&&!o.__say){o.__say=1;window.__oyunMs=0;o.sys.events.on('update',(z,d)=>window.__oyunMs+=d)}}if(g&&g.scene)for(const sc of g.scene.getScenes(true))if(!window.__sah.includes(sc.scene.key))window.__sah.push(sc.scene.key)},50)")
        p2.goto(pg.url)
        bekle(p2, "!!(window.__game&&window.__game.scene.getScene('Opening')?.baslaGor===true)", 90)
        # ekran kartsiz makinede (saniyede 10 kareden az) duvar saati cizim hizini olcer: orada acilisin gercekten ilerledigi sure (animasyonlara verilen adimlarin toplami) sayilir
        SAAT = "()=>{const g=window.__game,o=g.scene.getScene('Opening');return g.loop.actualFps<10?(window.__oyunMs||0):performance.now()}"
        t = p2.evaluate(SAAT)
        yavas = pg.evaluate("()=>window.__game.loop.actualFps<10") if 'pg' in dir() else False  # ekran kartsiz makine: sureler olculemez, telefonda olculur (yapi denetimi g1_acilis_8sn'de)
        if t > 8000 and not yavas: out.append(f'ilk açılışta BAŞLA istemi {t/1000:.1f} sn > 8 sn')
        xy = p2.evaluate("""()=>{const g=window.__game,o=g.scene.getScene('Opening'),b=o.gecT.getBounds(),r=document.querySelector('canvas').getBoundingClientRect(),k=r.width/g.scale.width;return [r.left+(b.x+b.width/2)*k,r.top+(b.y+b.height/2)*k]}""")
        p2.mouse.click(*xy)
        bekle(p2, "(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&window.__game.scene.isActive('Battle'))})()", 120)
        sah = [k for k in p2.evaluate("window.__sah") if k not in ('Arka', 'Hud', 'Vinyet', 'Battle', 'Boot')]
        if sah != ['Opening']: out.append(f'ilk savaştan önce görülen ekranlar {sah}: yalnız Opening (<=1) olmalı')
        if not p2.evaluate("()=>P().acilisGoruldu===true"): out.append('acilisGoruldu yazılmadı')
        p2.reload()
        bekle(p2, "!!(window.__game&&window.__game.scene.getScene('Opening')?.waiting===true)", 90)
        t2 = p2.evaluate(SAAT)
        if p2.evaluate("()=>!!window.__game.scene.getScene('Opening').intro"): out.append('ikinci açılışta video yine oynadı')
        if t2 > 5000 and not yavas: out.append(f'ikinci açılışta BAŞLA {t2/1000:.1f} sn (video yok, <=5 beklenir)')
    finally:
        ctx.close()
    return out

def b_tarayici_hissi(pg, o):
    r = pg.evaluate("""()=>{const b=getComputedStyle(document.body), h=getComputedStyle(document.documentElement), c=getComputedStyle(document.querySelector('canvas')); const v=document.querySelector('meta[name=viewport]').content;
      return {ta:b.touchAction, us:b.userSelect, tc:b.webkitTouchCallout, th:b.webkitTapHighlightColor, ob:h.overscrollBehaviorY, ud:c.webkitUserDrag, v, ctx:(()=>{const e=new MouseEvent('contextmenu',{cancelable:true,bubbles:true}); document.querySelector('canvas').dispatchEvent(e); return e.defaultPrevented})()}}""")
    out = []
    if r['ta'] != 'none': out.append(f'touch-action {r["ta"]}')
    if r['us'] != 'none': out.append(f'user-select {r["us"]}')
    if r['ob'] != 'none': out.append(f'overscroll-behavior {r["ob"]}')
    if 'rgba(0, 0, 0, 0)' not in r['th'] and 'transparent' not in r['th']: out.append(f'tap-highlight {r["th"]}')
    if 'user-scalable=no' not in r['v'] or 'maximum-scale=1' not in r['v']: out.append('viewport yakınlaşmayı kapatmıyor')
    if not r['ctx']: out.append('contextmenu engellenmiyor')
    return out

def _zoom_bulgu(r, ad):
    out = []
    sid = f'{ad} b{r["sid"]}'
    if not r['tablo']: return [f'{sid}: tablo yok']
    if r['uzak']['disYanPx'] > 0.5 and not r['araZemin']: out.append(f'{sid}: en uzakta harita dışı {r["uzak"]["disYanPx"]} px/yan, ara zemin yok')
    if r['uzak']['disYanPx'] > 0.5 and r['minZoom'] >= r['kapla'] - 0.001: out.append(f'{sid}: kapla sınırında dış şerit var')
    if r['maxZoom'] > max(r['birebirOlcek'], r['acilis']) + 0.002: out.append(f'{sid}: en yakın {r["maxZoom"]:.3f} > doku 1:1 {r["birebirOlcek"]:.3f}')
    if r['uzak']['disUstAltPx'] > 0.5 and not r['araZemin']: out.append(f'{sid}: üst/alt dış şerit, ara zemin yok')
    return out

def b_zoom_uclari(pg, o):
    # 932x430 (bu sayfa, bölüm 1/14/28) + 844x390 ve 4:3 1024x768 (yeni bağlam, bölüm 1/14)
    import zoom_olcum as Z
    out = []
    for sid in (1, 14, 28):
        pg.evaluate(Z.BASLAT, sid)
        pg.wait_for_function(Z.BEKLE, timeout=90000); pg.wait_for_timeout(2500)
        out += _zoom_bulgu(pg.evaluate(Z.OLC, sid), '932x430')
    adres = pg.url.split('#')[0].split('?')[0]
    kayit = json.load(open(yol('araclar', 'kalite_kayit.json'), encoding='utf-8'))
    for ad in ('844x390', '4x3_1024x768'):
        for r in Z.sinif_olc(pg.context.browser, adres, kayit, ad, (1, 14)):
            out += _zoom_bulgu(r, ad)
    return out

def b_kapi_yol(pg, o):
    """N179: 34 harita x iki kale görünümü: köprü ayağı yol çizgisine <=12 birim, kale yolun ucunu örter, yama yok, yürüme çizgisi kapıdan geçer"""
    import n179_kale_yol as N
    try: return N.bulgular(N.olc_hepsi(pg))
    finally: N.hazirla(pg, 'normal')

def b_plaka_boyali(pg, o):
    import plaka_boyali_testi as PB
    return PB.degerlendir(pg)

# N387 (inceleyen karari, 25.12): doku yogunlugu "tam 2x" istenmiyor; EKRANDA bir resim pikseli <= 1,3 cihaz pikseli.
# Gerekce: oyun resmi G.w x G.h dunya dikdortgenine gerer, keskinligi ekrandaki buyutme belirler; 1,6x resimler 932x430 DPR 3'te en cok 0,91'e duser (yakin kareler notlar/inceleme/n385/n387).
# En uzak acilis olcegi ust siniri zc = max(W/G.w, H/G.h); en yakin zoom oyunda doku 1:1'de kesilir.
NET_TAVAN = 1.3
NET_EKRANLAR = ((2796, 1290), (2732, 2048))   # cihaz pikseli: 932x430 DPR 3, 1366x1024 DPR 2

def _resim_olcusu(sw, sh, ex, ey, eyb, gen, yuk):
    """-> (ekranda bir resim pikselinin kapladigi en cok cihaz pikseli, yatay/dikey yogunluk farki orani)"""
    k = 2304 / sw; gw, gh = (sw + 2 * ex) * k, (sh + ey + eyb) * k
    dx, dy = gen / gw, yuk / gh
    return max(max(W / gw, H / gh) for W, H in NET_EKRANLAR) / min(dx, dy), abs(dx / dy - 1)

@kontrol('tablo_alan_ex_veri', 'N186/N387: ekranda bir resim pikseli <=1,3 cihaz pikseli, resim TABLO ex/ey ile orantili (gerilmemis); alan bandı >1030 olan haritada exHedef kararı kayıtlı')
def _():
    import harita_genislet as HG
    from PIL import Image
    out = []
    net, gerilme = _resim_olcusu(1536, 1024, 458.25, 305.5, 305.5, 3924, 2616); assert net <= NET_TAVAN and gerilme < 0.01
    assert _resim_olcusu(1536, 1024, 458.25, 305.5, 305.5, 1962, 1308)[0] > NET_TAVAN   # yari cozunurluk yakalanir
    assert _resim_olcusu(1536, 1024, 200, 0, 0, 3072, 2048)[1] > 0.01                   # ex payi resimde yoksa yakalanir
    s = oku('kaynak/oyun.js')
    for k, d in HG.tablolar().items():
        ims = [Image.open(yol('assets', f + '.webp')).size for f in (d['parcalar'] or [d['img']])]   # N269: parcali tuvalde genislik parcalarin toplami
        net, gerilme = _resim_olcusu(d['sw'], d['sh'], d['ex'], d['ey'], d['eyb'], sum(w for w, _h in ims), ims[0][1])
        if net > NET_TAVAN: out.append(f'{k}: ekranda bir resim pikseli {net:.2f} cihaz pikseli (> {NET_TAVAN})')
        if gerilme > 0.01: out.append(f'{k}: resim TABLO olcusune gore {100 * gerilme:.1f}% gerilmis (ex/ey/eyb ile doku boyu uyusmuyor)')
        a = d['alan']
        if a and a[1] - a[0] > 1030 and not d['ex']:
            m = re.search(r'\n  ' + k + r': \{\n.*?\n  \},', s, re.S)
            if not (m and re.search(r'\n    exHedef: \d+,', m.group(0))): out.append(f'{k}: alan bandı {a[1] - a[0]} > 1030 ve exHedef kararı yok (harita_alan_oneri.py --yaz)')
    return out

def b_kalkan_duvari(pg, o):
    import kalkan_duvari_testi as KD
    return KD.degerlendir(pg)

def _acilis_olcegi(r):
    """setupCamera acilis olceginin bagimsiz aynasi: N177 (zc/band) + N225 (ex) + N260 B+ yuva acikligi + N292 (W / genislik kilidi)"""
    W, H, Gw, Gh, gx, gy, bp = r['W'], r['H'], r['gw'], r['gh'], r['gx'], r['gy'], r['bp']
    ust_alt = r['menu'][0] + r['menu'][1]
    zc = max(W / Gw, H / Gh); sig = (H - ust_alt) / max(1, r['alan'][1] - r['alan'][0])
    acik = bool(bp) and gx > 0
    if acik:
        for Wx in (W, H * 21 / 9, H * 1050 / 450):
            zt = bp * max(Wx / (Gw - 2 * gx), H / (Gh - 2 * gy))
            if Wx / zt + 40 > Gw or H / zt > Gh: acik = False
    z = zc if 1 - sig / zc <= 0.05 or r['seritYok'] else max(zc * 0.8, sig, W / Gw if r['ex'] and not acik else 0)
    if acik:
        a = min(y + 22 - 316 for y in r['yuva']); b = max(y + 22 + 53 for y in r['yuva'])
        if r['kale'] is not None: b = max(b, r['kale'] + 58)
        zr = (H - ust_alt) / max(1, b - a)
        z = min(z, max(bp * max(W / (Gw - 2 * gx), H / (Gh - 2 * gy)), min(zc, zr)))
        z = max(z, W / Gw + 0.0005)
    return z

def b_alan_ex(pg, o):
    """alan bandı verisi kameraya aynen uygulanır: TABLO.alan = alanY ve açılış ölçeği setupCamera formülü (harita_genislet aynası) ile eşit; exHedef render'ı değiştirmez"""
    import zoom_olcum as Z
    out = []
    for sid in (24, 28):
        pg.evaluate(Z.BASLAT, sid); pg.wait_for_function(Z.BEKLE, timeout=90000); pg.wait_for_timeout(1500)
        r = pg.evaluate("""()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,TB=b.stage.tablo; return {W:c.width,H:c.height,alan:TB.alan,alanY:b.alanY,z0:b.acilisZoom,ex:TB.ex||0,exHedef:TB.exHedef??null,gw:b.genis.w,img:TB.img,gh:b.genis.h,gx:+(TB.genis_resim??TB.eGen)||0,gy:+(TB.genis_resim_y??TB.eGenY)||0,bp:N260.bplus,menu:[MENU_UST,MENU_ALT],seritYok:!!TB.seritYok,yuva:b.stage.buildSpots.map(q=>q.y),kale:TB.castle?TB.castle.y:null}}""")
        if r['alanY'] != r['alan']: out.append(f'bölüm {sid}: alanY {r["alanY"]} != TABLO.alan {r["alan"]}')
        z = _acilis_olcegi(r)
        if abs(z - r['z0']) > 0.002: out.append(f'bölüm {sid}: açılış ölçeği {r["z0"]:.4f} != formül {z:.4f}')
        if r['exHedef'] is not None and r['gw'] != 2304 + 2 * r['ex'] * 1.5: out.append(f'bölüm {sid}: exHedef var ama harita genişliği {r["gw"]} (ex={r["ex"]}) değişmiş')
    return out

TARAYICI = [  # (ad, kusur, fn) — sıra önemli: savaş en sonda
    ('t_acilis', 'Açılışta hata paneli / eksik doku', b_acilis),
    ('t_yazi_boyu', 'N105: pencerelerde 39 punto altı yazı', b_yazi_boyu),
    ('t_titreme', 'N100: pencere açılış titremesi', b_titreme),
    ('t_hiza', 'Yan yana yazılar farklı yükseklikte / boyda', b_hiza),
    ('t_tween_sizinti', 'Kapanan pencerede döngülü tween birikmesi', b_tween_sizinti),
    ('t_doku_birakma', 'Solan pencerenin dokusu erken bırakılıyor', b_doku_birakma),
    ('t_brifing_tween', 'Brifing kapanırken hedefsiz tween hatası', b_brifing_tween),
    ('t_takvim_kart', 'Giriş Ödülü kart boyu / gün yazısı şeritte', b_takvim_kart),
    ('t_muhur_basma', 'Giriş Ödülü mühür basma animasyonu', b_muhur_basma),
    ('t_geri_tusu', 'Android geri tuşu pencereyi kapatmıyor', b_geri_tusu),
    ('t_eksik_doku', 'Pencerelerde eksik doku / HATA paneli', b_eksik_doku),
    ('t_magaza_demo', 'N148-3: mağaza paketinde demo etiketi / örnek fiyat', b_magaza_demo),
    ('t_kozmetik_guc', 'N143: rekabette kozmetik gücü sıfır, seferde en çok %8', b_kozmetik_guc),
    ('t_ogretici_kart', 'N99: öğretici kartında siyah kare', b_ogretici_kart),
    ('t_anlasilirlik_harita', 'N153-e/g: haritada kesik düğme, sıradaki bölüm nabzı (ilk kez oynayan)', lambda pg, o: __import__('ilk_kez_oynayan').harita(pg)),
    ('t_g1_ilk_savas_oncesi', 'G1: ilk savaştan önce <=1 ekran, ilk açılışta BAŞLA <=8 sn, ikinci açılışta video yok', b_g1_ilk_savas_oncesi),
    ('t_tarayici_hissi', 'N177: tarayıcı hissi (lastik kayma, uzun basış menüsü, mavi vurgu, çift dokunuş yakınlaşması, sağ tık) computed style', b_tarayici_hissi),
    ('t_zoom_uclari', 'N177: en uzakta harita dışı piksel 0 (ara zemin yoksa), en yakında ölçek <= doku 1:1', b_zoom_uclari),

    ('t_kapi_yol', 'N179: kapı-yol mesafesi >12 birim, kale yolun ucundan önce durmuş ya da yama geri gelmiş (34 harita x 2 kale görünümü)', b_kapi_yol),
    ('t_plaka_boyali', 'N186: TABLO.plakaBoyali true iken kule_zemin plaka sprite çizilmez, yuva etkileşimi kalır; kapalıyken davranış aynı', b_plaka_boyali),
    ('t_kalkan_duvari', 'N189: Kalkan Duvarı hasar alınca can barı çizimi (drawBars/figurUstu) çökmez: duvarın img çıpası var', b_kalkan_duvari),
    ('t_alan_ex', 'N186: TABLO.alan kameraya aynen uygulanır (alanY, açılış ölçeği formülü); exHedef render\'ı değiştirmez', b_alan_ex),
    ('t_anlasilirlik_savas', 'N153-a/c: yuva belirginliği, dalga düğmesi/sayaç durumu (ilk kez oynayan)', lambda pg, o: __import__('ilk_kez_oynayan').savas(pg)),
]

class Harita:
    def hazir(self, pg):
        pg.evaluate("()=>{const g=window.__game; window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; P().rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; j(); g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Map');}")
        pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000)
        pg.wait_for_timeout(2500)
    def kapat(self, pg):
        pg.evaluate(f"()=>{M}.closeModal()"); pg.wait_for_timeout(400)
    def ac(self, pg, js):
        self.kapat(pg)
        pg.evaluate(f"()=>{{const s={M}; {js}}}")
        pg.wait_for_function(f"!{M}.load.isLoading()", timeout=60000)
        pg.wait_for_timeout(900)

def tarayici(sec=None):
    istenen = [t for t in TARAYICI if not sec or t[0] in sec]
    if not istenen: return []
    import http.server, socketserver
    from playwright.sync_api import sync_playwright

    class Sessiz(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
        def handle(self):
            try: super().handle()
            except (ConnectionError, OSError): pass
    class Sunucu(socketserver.ThreadingMixIn, socketserver.TCPServer):
        daemon_threads = True
        def handle_error(self, *a): pass
    srv = Sunucu(('127.0.0.1', 0), functools.partial(Sessiz, directory=KOK))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    kayit = json.load(open(yol('araclar', 'kalite_kayit.json'), encoding='utf-8'))
    bulgu = []
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=2, service_workers='block')
        pg = ctx.new_page(); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(kayit)))
        def topla(ad, kusur):
            panel = pg.evaluate("()=>(document.body.innerText.match(/HATA #\\d+[^\\n]*/g)||[]).slice(0,2)")
            eksik = pg.evaluate("()=>(window.__eksikDoku||[]).splice(0).filter(k=>!/^[0-9a-f]{8}-/.test(k)).slice(0,3)")
            for x in hata[:3]: bulgu.append((ad, kusur, 'sayfa hatası: ' + x))
            for x in panel: bulgu.append((ad, kusur, 'HATA paneli: ' + x))
            for x in eksik: bulgu.append((ad, kusur, 'eksik doku: ' + x))
            hata.clear()
            return bool(panel)
        def ac():
            pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
            pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
            pg.wait_for_function("ARKA.hazir&&window.__game.textures.exists('kule_zemin')", timeout=150000)
        o = Harita()
        try:
            ac()
            topla('t_acilis', 'Açılışta hata paneli / eksik doku')
            o.hazir(pg)
            for ad, kusur, fn in istenen:
                try: bulgu += [(ad, kusur, x) for x in fn(pg, o)]
                except Exception as e: bulgu.append((ad, kusur, 'kontrol çalışmadı: ' + str(e).split('\n')[0][:160]))
                try:
                    if topla(ad, kusur): ac(); o.hazir(pg)
                except Exception as e: bulgu.append((ad, kusur, 'sayfa yanıt vermiyor: ' + str(e)[:120]))
        except Exception as e:
            bulgu.append(('t_acilis', 'Oyun açılmıyor', str(e).split('\n')[0][:200] + ' | ' + ' ; '.join(hata[:2])))
        br.close()
    srv.shutdown()
    return bulgu

# ---------------------------------------------------------------- bağımsız göz tur 2 (notlar/inceleme/bagimsiz/tur2.md)
var('t2_zafer_cozunurluk', 'Zafer figürü video çözünürlüğünün yarısında kesilmişti (bulanık)', r'kh_zafer_aldric: \{[^}]*bodyHeight: 6\d\d', r'kh_zafer_sarya: \{[^}]*bodyHeight: 6\d\d', r'kh_zafer_velmora: \{[^}]*bodyHeight: 6\d\d', r'kh_zafer_thorgar: \{[^}]*bodyHeight: 6\d\d')
var('t2_canta_yuva', 'Çanta yuvaları düz kod kutusuydu', r'"kare_yuva"\)\.setDisplaySize\(160, 150\)', r'sayfaIste\(this, \["kare_yuva"\]', yer=r'cantaPanel\(h0')
var('t2_ondalik', 'Atış süresi noktalı yazılıyordu; halka bilgisi ile kart farklı birimdeydi', r'atisYaz\(n\.rate\)', r'atisYaz\(t\.rate\)')
var('t2_kule_adi', 'Kule adı haritada çıplak ve iki kez yazılıyordu', r'menu\?\.adlar \?\? \[\]\) q\.setVisible\(!1\)', r'this\.adlar\.unshift\(pl\)')
var('t2_bilgi_onizleme', 'Bilgi kartının altından dalga simgeleri sızıyordu', r'wavePreview\?\.setVisible\(!1\)', r'wavePreview\?\.setVisible\(!0\)')
var('t2_kahraman', 'Çanta düğmesi çerçeveye biniyor, seçili olmayanlar kilitli gibi karanlıktı', r'olcek = Math\.min\(1, 680 / KH\)', r'setTint\(14737632\)', yer=r'heroPanel\(\) \{')
var('t2_kartlar', 'Etkinlik/mağaza kartları düz kod dikdörtgeniydi', r'us\(this, KW, KH(?:, !1)?\)', r'us\(this, CW, CH(?:, !1)?\)\.setPosition')
var('t2_emanet_plaka', 'Kazanılmamış emanet boş ya da anlaşılmaz kart olarak duruyordu', r'"emanet_muhurlu", 1\), 196\)')
var('t2_yeni_dusman', 'Başlık ve ad farklı taban çizgisindeydi', r'l\.setY\(dy \+ taban\(d\)')
var('t2_zafer_bosluk', 'Deneyim çubuğu SONRAKİ tacına değiyordu', r'HY0 = 191', r'BYB = PY0 \+ PH0 / 2 - 108')
var('t2_kitap', 'Kitap ekranının yanlarında yarım harita görünüyordu', r'"brf_zemin"\)\.setDisplaySize\(T \* 1\.2')
var('t2_dalga_sayac', 'Dalga sayacı plakasızdı', r's\.plaka\?\.setVisible\(n > 0\)')
yok('t2_anahtar_artik', 'Aç/kapa anahtarının yanında kesim artığı (eski KTX2 geri dönmesin)', r'ktx/kh_anahtar_yatak\.ktx2')

yok('t2_sutun_nabiz_eski', 'Sağ sütun nabzı mutlak ölçekle büyüyor', r'targets: c, scale: 1\.04')

@kontrol('t2_bulut_dikisi', 'Kenar bulut şeridi döşenince dikdörtgen yamalar görünüyordu (dikişli resim)')
def _():
    from PIL import Image, ImageChops, ImageStat
    out = []
    for n in (1, 2):
        im = Image.open(yol('assets', f'dunya_bulut_on_{n}.webp')).convert('RGBA'); w, h = im.size
        fark = ImageStat.Stat(ImageChops.difference(im.crop((0, 0, 1, h)), im.crop((w - 1, 0, w, h))).getchannel('A')).mean[0]
        if fark > 10: out.append(f'dunya_bulut_on_{n}: sol/sağ kenar farkı {fark:.0f}')
    return out

var('t2_dalga_dugmesi', 'Geri sayımlı "Dalgayı Başlat" levhası sağdan taşıyordu ve "Sn" yazıyordu', r'Math\.min\(O - 282, O - 40 - this\.waveBtn\.gen / 2\)', r'\(ve\|ile\|veya\|sn\)')

var('t2_konusma_oku', 'Konuşma devam oku çerçevenin iç kenarına biniyordu', r'"ikon_oynat"\)\.setDisplaySize\(36, 41\)')
var('t2_yildiz_yuva', 'Kazanılan yıldız boş yuvadan ayırt edilmiyordu', r'q < y \? "ikon_yildiz_hud" : "ikon_yildiz_bos"', dosya='kaynak/pencereler.js')
var('t2_soluk_yazi', 'Boş rün yuvası ve kademe yazısı soluktu', r'm\("kp\.runTak"\), 32, "#f4dc90"', r'kd \? "#9fd0ff" : "#e9e1cc"', dosya='kaynak/pencereler.js')
var('t2_ayricalik_karti', 'Ayrıcalık kartında başlık ve görsel çerçeve pervazına biniyordu', r'CY - CH / 2 \+ \(uyg \? 84 : 100\), G\(m\("mg\."', r'CW - \(uyg \? \(dar')
var('t2_gecit_ortu', 'Geçit kareleri arasında reklam örtüsü açık kalıp sonraki ekranları örtüyordu', r'USTKAT\.splice\(0\)\.forEach', dosya='araclar/kalite_gecidi.py')
var('t3_bulut_gizlenmez', 'Pencere açılınca kenar bulutları gizlenip harita katmanları dikdörtgen dikiş olarak açılıyordu', r'b\.manzara = !0', r'o\.depth < 100 && !o\.manzara')
yok('t3_pencere_golgesi', 'Pencere altında/sağında düz karartma dikdörtgeni taşıyordu', r'fillRoundedRect\(-a / 2 \+ 10, -i / 2 \+ 14, a, i, 18\), n\.add\(\[o, us\(')
var('t3_magaza_sekme', 'Mağazada seçili sekme ayırt edilmiyordu', r'b\.setAlpha\(k === sekme \? 1 : 0\.62\)')
var('t3_konusma_ok', 'Konuşma devam oku metnin son harflerine biniyordu', r'ortaW = Math\.max\(240 \* S, gercekW \+ 84 - 30 \* S\)')
var('t3_takvim_al', 'Giriş ödülünde "Al" pasif gri düğmeydi', r'm\("takvim\.al"\), \(\) => al\(!1\), "gold"\)')
var('t3_ayarlar_duzen', 'Ayarlar düğme süsleri birbirine ve pencereye biniyordu', r'\["music", "sfx", "haptik"\]\.forEach', dosya='kaynak/pencereler.js')
var('t3_canta_muhur', 'Çantada "yeni" mührü boş kırmızı daireydi', r'bildirimMuhru\(this, S / 2 - 16, -S / 2 \+ 16, 17, "!"\)')
var('kule_menu_tek_bekler', 'Kuleye dokununca menü kendini sonsuz açıp donduruyordu', r'gerek\.length && !beklendi', r'openTowerMenu\(e, t, !0\)')
var('yazi_dokunma_alani', 'Yazı ekrana çıkarken genişletilmiş dokunma alanı küçülüyor, ilk dokunuş boşa gidiyordu', r'\(this\.renderer = null\), \(this\.input = null\)')
var('yazi_bir_kez', 'Yazı her ayarda yeniden çizilip dokunuşta donduruyordu', r'if \(ctx\._yalnizOlcu\) return', r'function glifCiz', r'willReadFrequently: !0')
yok('gri_kopyasiz', 'Kilitli simge grisi her karede ekranı kopyalatıyordu', r'preFX\.addColorMatrix')
var('t4_bos_halka', 'Yetenek sekmesi ne işe yaradığı anlaşılmayan boş halkalarla doluydu', r'"yetenek_kart_" \+ d', r'yetenek_tas_dolu', dosya='kaynak/pencereler.js')
var('t3_run_sec_bilgi', 'Rün seçiminde rakamın anlamı ve etki yazmıyordu', r'm\("gan\.seviye", \{ n: q\.s \}\)', r'm\("run\." \+ q\.t \+ "\.d"')
var('t3_kus_lekesi', 'Haritadaki kuş sürüsü mor haleli leke gibi duruyordu', r'setAlpha\(0\.9\)\.setTint\(0x3a2e24\)')
var('t3_demirci_unvan', 'Thorgar kartında öteki kahramanlar gibi "ustası" yoktu', r'"Demirci ustası · büyüye')

# ---------------------------------------------------------------- bağımsız göz tur 3 (tur3_g1/g2/g3.md): harita, brifing, menü ve pencereler
var('t3_rozet_kilit', 'Açık/tamamlanmış bütün bölüm rozetlerinde rakamın üstünde asma kilit vardı (else zinciri kopmuştu)', r'"dugumNoDuz", \{ kok: \[0\.5, 0\.5\] \}\),\s*\);\s*else n\.add\(de\(this\.add\.image\(0, 0, "ikon_kilit"\)')

# ---------------------------------------------------------------- G1 ilk 10 dakika (N171 Kol D): ilk savaştan önce <=1 ekran, açılış <=8 sn
var('g1_yeni_oyuncu_dogrudan_savasa', 'G1: yeni oyuncu ilk savaştan önce kimlik/ad/kahraman ekranı görüyordu (açılıştan sonra 3 ekran)',
    r'if \(P\(\)\.identity\) return \["Map", \{ fade: !0 \}\];', r'ilkSecimBekler\(\) \? \["Intro", \{ fade: !0 \}\] : \["Battle", \{ stageId: 1 \}\]', yer=r'function acilisHedef\(')
var('g1_secim_zaferden_sonra', 'G1: kimlik/ad/kahraman seçimi 1. zaferden sonra, harita açılmadan önce sorulmalı (kimlik yoksa)', r'if \(ilkSecimBekler\(\)\) return void this\.scene\.start\("Intro"', yer=r'create\(e\) \{\n    // G1')
var('g1_kimlik_sonda_yazilir', 'G1: kimlik seçimin başında yazılırsa yarım kalan seçim sonsuza dek atlanır (kimlik = seçim bitti işareti)', r'this\.kimlikSecim = t', r'P\(\)\.identity = this\.kimlikSecim')
yok('g1_kimlik_erken_yazim', 'G1: kimlik adımında P().identity yazılmamalı', r'\(\(P\(\)\.identity = t\), j\(\), this\.stepName\(\)\)')
var('g1_eski_kayit_haritaya', 'G1: kimliği olan eski kayıt Harita\'ya gider (seçim atlanır)', r'if \(P\(\)\.identity\) return \["Map"')
var('g1_sonraki_bolum_kapisi', 'G1: zaferde "Sonraki" düğmesi seçimi atlayıp 2. savaşa geçmemeli', r'ilkSecimBekler\(\) \? haritayaGec\(this\.b')
yok('g1_intro_eski_cagri', 'G1: reset/açılış doğrudan Intro başlatmamalı (acilisHedef kullanılır)', r'scene\.start\("Intro"\)')
@kontrol('g1_acilis_8sn', 'G1: ilk açılışta BAŞLA istemi video üstünde erken (<=8 sn); video hızlandırılmaz/kesilmez; sonraki açılışlarda video oynamaz (acilisGoruldu)')
def _():
    o = oyun(); out = []
    if 'ACILIS_HIZ' in o or 'setPlaybackRate' in govde(r'  playIntro\(\) \{'): out.append('açılış videosu hızlandırılıyor (sanat bütünlüğü: yasak)')
    if re.search(r'getCurrentTime\(\) >= e\.getDuration\(\) - 1', o): out.append('açılış videosunun sonu atlanıyor (yasak)')
    if not re.search(r'targets: s, alpha: 0\.9, delay: ([0-9]|[1-9]\d\d|1\d\d\d), duration: \d+, onComplete: \(\) => \(this\.baslaGor = !0\)', o): out.append('video üstü BAŞLA istemi (baslaGor) yok ya da gecikmesi 2 sn üstü')
    if 'this.baslaKap?.emit("pointerup")' not in o: out.append('erken BAŞLA dokunuşu doğrudan savaşa geçmiyor')
    if not re.search(r'if \(d\?\.bekle \|\| P\(\)\.acilisGoruldu\)', o) or 'P().acilisGoruldu = !0' not in o: out.append('video yalnız ilk açılışta oynamıyor (acilisGoruldu)')
    return out

# ---------------------------------------------------------------- ANAYASA kapsam kontrolleri (notlar/inceleme/anayasa_kapsam.md; A0)
# BEKLEYEN: bugün GERÇEKTEN karşılanmayan ANAYASA maddeleri. Kontrol yazıldı, madde henüz karşılanmıyor: bekleyen sayılır (kırmızı değil).
# Kurallar: (1) karşılanmaya başlayan madde bu listeden SİLİNİR (aksi halde kırmızı), (2) listeye yeni ad EKLENEMEZ (BEKLEYEN_TAVAN artamaz),
# (3) hedef 0. Değer = ANAYASA aşaması (hangi aşamada kapanacağı).
BEKLEYEN = {
    
    'a1_ekonomi_tablosu': 'A1', 
    'a4_yeni_baslayan_bot': 'A4',
    'a5_hesap_silme_istemci': 'A5', 'a5_sohbet_istemci': 'A5', 'a5_uzaktan_kapatma_istemci': 'A5', 'a5_surum_tutarli': 'A5',
    'g7_yerel_kayit_imzasi': 'A5',
}
BEKLEYEN_TAVAN = 7  # N183: duz_ara_zemin eklendi (inceleyen kararı, B görselleri gelince silinir, tavan 8'e iner); N177: b13_titresim_ayari karşılandı (Ayarlar > Titreşim, We() kapalıyken çıkar); N173 Kol F: s4_ses_en_cok_3 karşılandı (V() varsayılanı 3)

DAGITIM_KAPILI = {'duz_ara_zemin'}   # N183: mağaza/TestFlight modunda bekleyen sayılmaz, KIRMIZI
DAGITIM = '--dagitim' in sys.argv or os.environ.get('HK_DAGITIM') == '1'

def ana(ad, kusur, fn):
    """fn() -> sorun listesi. ad BEKLEYEN'deyse sorun olması beklenir; sorun kalmadıysa kayıt silinmeli (kırmızı)."""
    def sar():
        sorun = fn()
        if ad in BEKLEYEN and not (DAGITIM and ad in DAGITIM_KAPILI):
            return [] if sorun else [f'artık karşılanıyor: gerileme.py BEKLEYEN listesinden {ad} satırını sil (tavan düşer)']
        return sorun
    STATIK.append((ad, kusur, sar))

def _ara_zemin():
    import harita_genislet as HG
    rows, ara = HG.durum()
    return [f'ara zemin kullanan: {x}' for x in ara]
ana('duz_ara_zemin', 'N183: savaş haritasında kenar-renk düz ara zemin (geçici) görünüyor: B (genişletilmiş harita) gelmeden mağaza derlemesine girmemeli; `python araclar/gerileme.py --dagitim` KIRMIZI', _ara_zemin)

@kontrol('ara_zemin_durumu_guncel', 'N183: araclar/ara_zemin_durumu.json (www_hazirla.js kapısı) tablo/alan verisinden eski kalmış')
def _():
    import harita_genislet as HG
    rows, ara = HG.durum()
    try: d = json.load(open(HG.OZEL_DOSYA, encoding='utf-8'))
    except Exception: return ['ara_zemin_durumu.json yok: python araclar/harita_genislet.py --durum --yaz']
    return [] if d.get('ara_zemin_kullanan') == ara else ['ara_zemin_durumu.json eski: python araclar/harita_genislet.py --durum --yaz']

@kontrol('harita_denetim', 'N184: harita denetimi (ayna/tekrar, yol kenarı, düz yol, plaka karşıtlığı, yol sonu, ekran kenarı) mandalı: bulgu sayısı artamaz, azalınca mandal iner; ölçüm bayatsa kırmızı')
def _():
    import harita_denetim as HD
    try: o = json.load(open(HD.OLCUM, encoding='utf-8')); m = json.load(open(HD.MANDAL, encoding='utf-8'))
    except Exception: return ['harita_denetim_olcum.json / mandal yok: python -E araclar/harita_denetim.py --mandal']
    if o.get('damga') != HD.damga(): return ['harita denetim ölçümü BAYAT (görsel/TABLO/eşik değişti): python -E araclar/harita_denetim.py --mandal']
    out = []
    for k, n in o['say'].items():
        t = m['say'].get(k, 0)
        if n > t: out.append(f'harita denetimi {k}: {n} > mandal {t} (yeni bozulma)')
        elif n < t: out.append(f'harita denetimi {k}: {n} < mandal {t}: python -E araclar/harita_denetim.py --mandal ile mandalı indir')
    return out

@kontrol('plaka_boyali_kodu', 'N186: setupBattle yuva döngüsünde TABLO.plakaBoyali bayrağı kule_zemin sprite çizimini atlar (yuva işareti = içi boş altın halka; N366/N379)')
def _():
    o = oyun()
    return [] if (re.search(r'if \(TB\?\.plakaBoyali \|\| kd\) \{\s*y\.destroy\(\);[^}]*?"z_insa_halkasi"', o) and re.search(r'if \(TB && !TB\.plakaBoyali && M\("kule_zemin"\)\)', o)) else ['plakaBoyali kod yolu yok/bozuk']

@kontrol('harita_baglama_sentetik', 'N184: dönen harita görselini oyuna bağlama betiği (3:2 oturt/kırp, plaka <=12 ve yol ekseni <=16 birim sapma ölçümü, tolerans dışında ayrı veri) sentetik testi')
def _():
    import harita_baglama as HB
    return [] if HB.sentetik(True) == 0 else ['harita_baglama sentetik testi başarısız']

@kontrol('harita_genislet_sentetik', 'N183: genişletme birleştirme betiği (orta alan piksel piksel aynı, dikiş yok) sentetik testi')
def _():
    import harita_genislet as HG
    return [] if HG.sentetik(True) == 0 else ['sentetik birleştirme testi başarısız']


def _var(*d): return [f'yok: {x}' for x in d if not os.path.exists(yol(x))]

def _json_oku(d):
    try:
        with open(yol(d), encoding='utf-8') as f: return json.load(f), []
    except FileNotFoundError: return None, [f'yok: {d}']
    except Exception as e: return None, [f'okunamadı: {d}: {e}']

@kontrol('bekleyen_tavan', 'ANAYASA §0.3: bekleyen madde sayısı artamaz, hedef 0')
def _():
    return [f'BEKLEYEN {len(BEKLEYEN)} > tavan {BEKLEYEN_TAVAN}: yeni madde bekleyene eklenemez'] if len(BEKLEYEN) > BEKLEYEN_TAVAN else (
        [f'BEKLEYEN {len(BEKLEYEN)} < tavan {BEKLEYEN_TAVAN}: BEKLEYEN_TAVAN = {len(BEKLEYEN)} yap'] if len(BEKLEYEN) < BEKLEYEN_TAVAN else [])

# --- A1 tabloları ve belgeler (ANAYASA §1 A1, S2, S3, G1, G3, H1, H3)
for _ad, _d, _k in (('a1_yazi_rolleri', 'araclar/yazi_rolleri.json', 'S2/A1: yazı rolleri tablosu'), ('a1_susleme_seviyeleri', 'araclar/susleme_seviyeleri.json', 'A1: süsleme seviyeleri tablosu'),
                    ('a1_malzemeler', 'araclar/malzemeler.json', 'A1/S4: malzeme tablosu'), ('a1_hareket', 'araclar/hareket.json', 'S3: hareket dili süre tablosu'),
                    ('a1_terimler', 'araclar/terimler.json', 'H3: terim sözlüğü')):
    ana(_ad, _k + ' yazılı ve geçerli JSON', (lambda d: lambda: _json_oku(d)[1])(_d))
for _ad, _d, _k in (('a1_dunya_kitabi', 'notlar/tasarim/dunya_kitabi.md', 'H1/H2: dünya kitabı ve ad tablosu'), ('a1_ilk10dk', 'notlar/tasarim/ilk10dk.md', 'G1: ilk 10 dakika senaryosu'),
                    ('a1_ekonomi_tablosu', 'notlar/tasarim/ekonomi_tablosu.md', 'G3: kaynak giriş/çıkış tablosu ve 7/30 günlük benzetim'), ('a2_paket11_listesi', 'notlar/inceleme/paket11/liste.md', 'A2: Paket 11 ana listesi'),
                    ('a5_uyum_listesi', 'magaza/uyum_listesi.md', 'Bölüm 9: mağaza uyum listesi'), ('a5_marka', 'magaza/marka.md', 'Bölüm 11: marka araması sonucu'),
                    ('a5_lisanslar', 'lisanslar.md', 'Bölüm 11: yazı tipi/ses/görsel lisans kaynakları')):
    ana(_ad, _k + ' dosyası var ve boş değil', (lambda d: lambda: _var(d) or ([f'boş: {d}'] if os.path.getsize(yol(d)) < 200 else []))(_d))

def _rol_ailesi():
    j, s = _json_oku('araclar/yazi_rolleri.json')
    if s: return s
    aile = set()
    def gez(x):
        if isinstance(x, dict):
            for k, v in x.items():
                if k in ('aile', 'ailesi') and isinstance(v, str): aile.add(v)
                gez(v)
        elif isinstance(x, list):
            for v in x: gez(v)
    gez(j)
    return [f'rol ailesi {len(aile)} (1..4 olmalı)'] if not 1 <= len(aile) <= 4 else []
ana('a1_rol_ailesi', 'S2: en çok 4 rol ailesi (başlık, alt başlık, gövde, sayı)', _rol_ailesi)

ana('a4_yeni_baslayan_bot', 'G2: ikinci bot (ilk kez oynayan: sistemleri geç keşfeden, rastgele kule seçen) yazılı', lambda: _var('araclar/bot_yeni_baslayan.py'))
ana('a5_kullanim_kosullari', 'Bölüm 7/11: Kullanım Koşulları (EULA) sayfası yayında ve oyundan bağlı', lambda: _var('kosullar.html'))

def _ses3():
    o = oyun(); v = re.search(r'\(t\.maxLive \?\? (\d+)\)', o)
    if not v: return ['V() içinde maxLive varsayılanı bulunamadı']
    out = [f'maxLive varsayılanı {v.group(1)} > 3'] if int(v.group(1)) > 3 else []
    out += [f'maxLive {x} > 3' for x in sorted(set(re.findall(r'maxLive: *(\d+)', o)), key=int) if int(x) > 3]
    return out
ana('s4_ses_en_cok_3', 'S4/T27: aynı anda aynı sesten en çok 3 örnek (varsayılan ve her çağrı)', _ses3)

S4_MALZEME_SESLERI = ['parsomen_acilis', 'parsomen_kapanis', 'sandik_mentese_sikke', 'sandik_kapak_kapanis', 'sancak_acilis', 'demir_levha_tik', 'deri_hisirti',
                      'ahsap_kazik', 'tas_adim', 'kadife_hisirti', 'sikke_dokum', 'elmas_cingirti', 'plaka_yerlesme', 'tas_kaydirma']
@kontrol('s4_malzeme_sesleri', 'N173 S4: malzeme sesleri (parşömen, sandık, deri, taş, kadife, sikke...) dosyası var, tabloya bağlı, kodda çağrılıyor')
def _():
    o = oyun(); out = []
    for a in S4_MALZEME_SESLERI:
        if not os.path.exists(yol('ses', a + '.mp3')): out.append(f'ses/{a}.mp3 yok')
        elif f'"ses/{a}.mp3"' not in o: out.append(f'{a}: ses tablosuna bağlı değil')
        if o.count('"' + a + '"') < 1: out.append(f'{a}: çağrılmıyor')
    return out

# --- S2 / H2 / H7 / B7: metin kuralları (mandal: tavan = bugünkü sayı, artamaz, hedef 0)
def _tablo(ad):
    m = re.search(r'(?m)^var ' + re.escape(ad) + r' = \{$', oyun()); s = re.compile(r'(?m)^\};?$').search(oyun(), m.end())
    return dict(re.findall(r'(?m)^  "([^"]+)": "((?:[^"\\]|\\.)*)",?$', oyun()[m.end():s.start()]))

H2_TAVAN = 0  # N171 Kol B: ad tablosu uygulandı, artık 0 (artamaz)
@kontrol('h2_ad_politikasi', 'H2: lakap/yer adı dile göre ÇEVRİLİR ve her yerde aynı: TR metinde "Redclaw", EN metinde "Kızıl Pençe" yok (mandal)')
def _():
    tr, en = _tablo('$t'), _tablo('Ls')
    n = sum(1 for v in tr.values() if re.search(r'Redclaw', v)) + sum(1 for v in en.values() if re.search(r'Kızıl Pençe|Kizil Pence', v))
    if n > H2_TAVAN: return [f'H2: yanlış dilde lakap/yer adı {n} > tavan {H2_TAVAN}']
    return [f'H2: {n} < tavan {H2_TAVAN}: gerileme.py H2_TAVAN = {n} yap'] if n < H2_TAVAN else []

# --- H2 ad tutarlılığı (dünya kitabı §6 onaylı tablo): yasak biçimler + izinli adlar, TR ve EN
AD_YASAK_TR = [  # TR metinde İngilizce lakap/yer adı, eski yazım, yanlış ek, I./II. Çağ
    (r'Redclaw|Ironshield|Ravenseye|Anvilfist', 'EN lakap TR metinde'),
    (r'Aylık Mühür|Mühür etkin|Aylık Muhur', 'abonelik adı "Hanedan Üyeliği" (mühür = Ferman ödülü)'),
    (r'\bSir\b|\bSor [A-ZİÇŞĞÜÖ]|\bSır [A-ZİÇŞĞÜÖ]', '"Sir"/"Sor" yerine "Sör" (TR)'),
    (r'Kuzgunların Geçidi|Kuzgun Geçit\b', 'Kuzgun Geçidi tek ad'),
    (r'\b(Misty|Swamp|Marsh|Fortress|Keep|Raven Pass|Pass of Ravens|Stone Bridge|Bone Throne|Raider Camp)\b', 'EN yer adı TR metinde'),
    (r'\b(I|II|III)\. Çağ', 'Çağ "1./2./3." yazılır'),
    (r'Kızıl Pençe(?:\'|nin|nun|ın|un)', 'Kızıl Pençe + ek: Kale adı ek almaz, "Kızıl Pençe Kalesi’nin" yazılır'),
    (r'Kızıl Pençe [Kk]alesi\'', 'kesme ’ olmalı'),
]
AD_YASAK_EN = [
    (r'Kızıl|Pençe|Demirkalkan|Kuzgungöz|Örsyumruk|Sör\b', 'TR lakap EN metinde'),
    (r'Monthly Seal|Seal active|Monthly Muhur', 'subscription name is "Dynasty Membership"'),
    (r'\bSor [A-Z]|\bSır [A-Z]', '"Sor/Sır Aldric" yanlış: EN "Sir"'),
    (r'Pass of Ravens|Raven\'?s Pass|Misty Swamp|Redclaw.s (Keep|Fortress|castle)|Redclaw Fortress|Redclaw Castle|Elemental Temple', 'yer adı tek biçim'),
    (r'\bÇağ\b', 'Çağ EN metinde "Age"'),
]
AD_IZINLI = {  # anahtar -> (TR, EN) tam değer; kişi adı aynı, lakap/yer çevrilir
    'stage.3': ('Kuzgun Geçidi', 'Raven Pass'), 'vaka.3': ('Kuzgun Geçidi', 'Raven Pass'),
    'stage.6': ('Sisli Bataklık', 'Misty Marsh'), 'vaka.6': ('Sisli Bataklık', 'Misty Marsh'),
    'stage.4': ('Taş Köprü', 'Stone Bridge'), 'vaka.4': ('Taş Köprü', 'Stone Bridge'),
    'stage.7': ('Yağmacı Kampı', 'Raider Camp'), 'vaka.7': ('Yağmacı Kampı', 'Raider Camp'),
    'stage.8': ('Kızıl Pençe Kalesi', 'Redclaw Keep'), 'vaka.8': ('Kızıl Pençe Kalesi', 'Redclaw Keep'),
    'stage.10': ('Taş Bekçiler', 'Stone Sentinels'), 'vaka.10': ('Taş Bekçiler', 'Stone Sentinels'),
    'stage.16': ('Kemik Taht', 'Bone Throne'), 'vaka.16': ('Kemik Taht', 'Bone Throne'),
    'donus.8': ('Kızıl Pençe Limanı', 'Redclaw Harbor'), 'donus.13': ('Bin Örs Şehri', 'City of a Thousand Anvils'),
    'mg.muhur': ('Hanedan Yemini', 'Dynasty Oath'),
    'hero.aldric': ('Sör Aldric Demirkalkan', 'Sir Aldric Ironshield'),
    'hero.sarya': ('Sarya Kuzgungöz', 'Sarya Ravenseye'),
    'hero.thorgar': ('Thorgar Örsyumruk', 'Thorgar Anvilfist'),
    'speaker.garrik': ('Garrik Kızıl Pençe', 'Garrik Redclaw'), 'enemy.garrik': ('Garrik Kızıl Pençe', 'Garrik Redclaw'),
    'stage.7.event': ('Kızıl Pençe karargâhı kuşatılıyor.', 'Laying siege to Redclaw’s camp.'),
    'map.eraLocked': ('2. Çağ için {n} yıldız gerekli.', '{n} stars are needed for Age II.'),
}
def _ad_tutarliligi():
    out = []
    tr, en = _tablo('$t'), _tablo('Ls')
    for dil, tab, yasak in (('TR', tr, AD_YASAK_TR), ('EN', en, AD_YASAK_EN)):
        for k, v in tab.items():
            for d, ne in yasak:
                if re.search(d, v): out.append(f'{dil} {k}: {ne} ({re.search(d, v).group(0)})')
            if re.search(r"[A-Za-zÇĞİÖŞÜçğıöşü]'[A-Za-zÇĞİÖŞÜçğıöşü]", v): out.append(f'{dil} {k}: düz kesme (\'), ’ olmalı')
            if re.match(r'(stage|vaka|donus)\.\d+$', k) and re.match(r'The\s', v): out.append(f'{dil} {k}: yer adı "The" ile başlamaz')
    for k, (t, e) in AD_IZINLI.items():
        if tr.get(k) != t: out.append(f'TR {k}: {tr.get(k)!r} != tablo {t!r}')
        if en.get(k) != e: out.append(f'EN {k}: {en.get(k)!r} != tablo {e!r}')
    # üç kaynak: hikaye32.py (hy/olay/vaka metinleri buradan üretilir), vakayiname.js, sunucu dunya.js
    sys.path.insert(0, yol('araclar'))
    try:
        import importlib; h = importlib.import_module('hikaye32')
        for n, v in h.H.items():
            for kis in ('pre', 'post'):
                for i, (_sp, t, e) in enumerate(v[kis]):
                    for d, ne in AD_YASAK_TR:
                        if re.search(d, t): out.append(f'hikaye32 TR hy.{n}.{kis}.{i}: {ne}')
                    for d, ne in AD_YASAK_EN:
                        if re.search(d, e): out.append(f'hikaye32 EN hy.{n}.{kis}.{i}: {ne}')
        for kaynak in (h.OLAY, h.VAKA):
            for n, (t, e) in kaynak.items():
                for d, ne in AD_YASAK_TR:
                    if re.search(d, t): out.append(f'hikaye32 TR {n}: {ne}')
                for d, ne in AD_YASAK_EN:
                    if re.search(d, e): out.append(f'hikaye32 EN {n}: {ne}')
    except Exception as x: out.append(f'hikaye32 okunamadı: {x}')
    for f in sorted(os.listdir(yol('magaza'))):  # mağaza metinleri kullanıcıya görünür (ürün kimliği muhur serbest)
        if f.endswith('.md') and re.search(r'Aylık Mühür|Monthly Seal', oku('magaza/' + f)): out.append(f'magaza/{f}: abonelik adı "Hanedan Üyeliği / Dynasty Membership"')
    for f in ('kaynak/vakayiname.js', 'sunucu/functions/cekirdek/dunya.js'):
        t = oku(f)
        for d, ne in AD_YASAK_TR[:2]:
            if re.search(d, t): out.append(f'{f}: {ne}')
    return out

@kontrol('ad_tutarliligi', 'H2: ad tablosu (dünya kitabı §6): TR/EN yasak biçim (Redclaw TR, Kızıl Pençe EN, Sir, Kuzgunların Geçidi, Misty Swamp, baştaki The, II. Çağ, düz kesme) yok, izinli adlar tabloyla aynı')
def _():
    return _ad_tutarliligi()

H7_TAVAN = 1
H7_KELIME = r'\b(kanlı|kan\s+gölü|kana\s+bula|bağırsak|işkence|salak|aptal|gerizekalı|lanet\s+olsun|bok\b|siktir|blood-?soaked|gore\b|bloody|stupid|idiot|moron|damn|shit|fuck)'
@kontrol('h7_ton', 'H7: şiddet kanlı değil, alay ve argo yok (TR/EN metin tablolarında yasak sözcük; mandal)')
def _():
    n = sum(1 for t in (_tablo('$t'), _tablo('Ls')) for v in t.values() if re.search(H7_KELIME, v, re.I))
    if n > H7_TAVAN: return [f'H7: yasak sözcük geçen metin {n} > tavan {H7_TAVAN}']
    return [f'H7: {n} < tavan {H7_TAVAN}: gerileme.py H7_TAVAN = {n} yap'] if n < H7_TAVAN else []

B7_TAVAN = 0
@kontrol('b7_sabit_fiyat_yok', 'Bölüm 7: oyun metninde sabit fiyat yazısı yok (fiyat mağazadan gelir; mandal)')
def _():
    n = sum(1 for t in (_tablo('$t'), _tablo('Ls')) for v in t.values() if re.search(r'[₺$€£]\s?\d|\d[\d.,]*\s?(TL|₺|USD|EUR|\$)(?![A-Za-z])', v))
    if n > B7_TAVAN: return [f'sabit fiyat yazısı {n} > tavan {B7_TAVAN}']
    return [f'{n} < tavan {B7_TAVAN}: gerileme.py B7_TAVAN = {n} yap'] if n < B7_TAVAN else []

yok('b7_sans_kutusu_yok', 'Bölüm 7: şans kutusu yok (her şey doğrudan ve içeriği görünerek satılır)', r'(?i)\b(gacha|loot ?box|mystery ?box|sans_kutusu|sansKutusu|gizemli ?sand[ıi]k)\b')

BUYUK_TAVAN = 9
@kontrol('s2_buyuk_harf', 'S2: büyük harf yalnız başlıkta (kodda toUpperCase/toLocaleUpperCase çağrı sayısı tavandan fazla olamaz; hangi yazının başlık olduğu göz)')
def _():
    n = len(re.findall(r'to(?:Locale)?UpperCase\(', oyun()))
    if n > BUYUK_TAVAN: return [f'büyük harfe çevirme {n} > tavan {BUYUK_TAVAN}']
    return [f'{n} < tavan {BUYUK_TAVAN}: gerileme.py BUYUK_TAVAN = {n} yap'] if n < BUYUK_TAVAN else []

# --- G6 / G7 / G5
var('g6_yenilgide_ilerleme', 'G6: yenilgide de küçük ilerleme (teselli hazinesi + kahraman deneyimi)', r'e\.teselli = hz', r'heroXpReward\(e\.victory\)')
ana('g7_yerel_kayit_imzasi', 'G7: yerel kayıt imzalı (kurcalama/saat istismarı)', lambda: [] if re.search(r'crypto\.subtle|digest\(|hmac|sha256', oku('kaynak/oyun.js'), re.I) else ['kayıt yazımında imza/özet yok'])

# --- Bölüm 4: güvenli alan
@kontrol('b4_guvenli_alan', 'Bölüm 4: çentik/Dinamik Ada sağda ve solda, alt çubuk: viewport-fit=cover ve safe-area-inset (sol, sağ, alt) kullanımı')
def _():
    h = oku('kaynak/sablon.html') + oyun(); out = []
    if 'viewport-fit=cover' not in h: out.append('viewport-fit=cover yok')
    for k in ('left', 'right', 'bottom'):
        if not re.search(r'safe-area-inset-' + k, h): out.append(f'safe-area-inset-{k} kullanılmıyor')
    return out

# --- Bölüm 8: sunucu, hesap, sohbet, sır
@kontrol('b8_kurallar_istemci_yazamaz', 'Bölüm 8: sunucu otoritesi: Firestore kurallarında istemci yazması yalnız kendi cihaz kaydı ve engelli listesi (puan, lig, ittifak, boss, sohbet, ödül yazılamaz)')
def _():
    out, yigin, d = [], [], 0
    for sat in oku('sunucu/firestore.rules').splitlines():
        s = sat.split('//')[0]
        m = re.match(r'\s*match\s+(/\S+)\s*\{', s)
        if m: yigin.append((m.group(1), d))
        if re.search(r'\ballow\b[^;]*\b(create|update|write)\b', s):
            yol_ = ''.join(p for p, _ in yigin)
            if not re.search(r'/(engelli|cihaz)/', yol_ + '/'): out.append(f'istemci yazabiliyor: {yol_}')
        d += s.count('{') - s.count('}')
        while yigin and d <= yigin[-1][1]: yigin.pop()
    return out
@kontrol('b8_kural_test_dosyalari', 'Bölüm 8: sunucu kural/servis testleri depoda')
def _():
    return _var('sunucu/test/kurallar.test.mjs', 'sunucu/test/servis.test.js', 'sunucu/test/dunya.test.js', 'sunucu/test/cekirdek.test.js')
@kontrol('b8_sohbet_sunucu', 'Bölüm 8 (Apple 1.2/Play UGC): sohbet sunucuda küfür filtresi TR/EN, şikâyet, engelle, rapor kuyruğu, hesap silme işlevleri var')
def _():
    s = oku('sunucu/functions/cekirdek/sohbet.js') + oku('sunucu/functions/servis/sohbet.js'); i = oku('sunucu/functions/index.js'); out = []
    for k, d in (('küfür filtresi', r'(?i)k[uü]f[uü]r|yasak|profan|kelime'), ('şikâyet', r'(?i)[sş]ikayet|sikâyet|report'), ('engelle', r'(?i)engel|block')):
        if not re.search(d, s): out.append(f'sunucu/sohbet: {k} yok')
    if not re.search(r'(?i)hesap\w*[Ss]il|deleteAccount|hesapSil', i + oku('sunucu/functions/servis/hesap.js')): out.append('sunucu: hesap silme işlevi yok')
    if not re.search(r'(?i)\btr\b[\s\S]*\ben\b|dil', s): out.append('sohbet filtresi dil ayrımı yok')
    return out
ana('a5_hesap_silme_istemci', 'Bölüm 8 (Apple 5.1.1(v), Play): hesap ve veri silme oyunun İÇİNDEN', lambda: [] if re.search(r'(?i)hesap\w*[Ss]il|deleteAccount|hesabi_sil|"settings\.(delete|hesapSil)', oyun() + oku('kaynak/sunucu/istemci.js')) else ['istemcide hesap silme çağrısı/düğmesi yok'])
ana('a5_sohbet_istemci', 'Bölüm 8: sohbette şikâyet et ve engelle istemci arayüzü', lambda: [] if re.search(r'(?i)sohbet\w*\.(sikayet|engelle|report|block)|"(chat|sohbet)\.(report|sikayet|block|engelle)', oyun() + oku('kaynak/sunucu/istemci.js')) else ['istemcide sohbet şikâyet/engelle arayüzü yok'])

@kontrol('sir_yok', 'Bölüm 8: anahtar, sertifika, gizli bilgi depoya girmez (izlenen metin dosyalarında bilinen sır kalıpları)')
def _():
    ls = subprocess.run(['git', 'ls-files'], cwd=KOK, capture_output=True, text=True, encoding='utf-8').stdout.splitlines()
    kal = re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH |ENCRYPTED )?PRIVATE KEY-----|AIza[0-9A-Za-z_\-]{35}|AKIA[0-9A-Z]{16}|sk_live_[0-9A-Za-z]{16,}|xox[abp]-[0-9A-Za-z\-]{20,}|gh[pousr]_[0-9A-Za-z]{36}|"private_key"\s*:\s*"-----BEGIN')
    out = []
    for f in ls:
        if f.endswith(('.png', '.webp', '.jpg', '.jpeg', '.mp3', '.ogg', '.wav', '.ktx2', '.mp4', '.woff2', '.ttf', '.zip', '.lock', 'package-lock.json')): continue
        p = yol(f)
        if not os.path.isfile(p) or os.path.getsize(p) > 3_000_000: continue
        try: t = open(p, encoding='utf-8', errors='ignore').read()
        except Exception: continue
        m = kal.search(t)
        if m: out.append(f'{f}: {m.group(0)[:24]}…')
    for f in ls:
        if re.search(r'(?i)(^|/)(\.env(\..*)?|.*\.(p12|pfx|jks|keystore|pem)|google-services\.json|GoogleService-Info\.plist|serviceAccount.*\.json)$', f): out.append(f'gizli dosya türü izleniyor: {f}')
    return out

# --- Bölüm 10: uzaktan kapatma; Bölüm 12: sürüm kuralı
ana('a5_uzaktan_kapatma_istemci', 'Bölüm 10: her çevrimiçi özellik ve teklif Remote Config ile güncelleme beklemeden kapatılabilir (istemci uzak ayarı çekiyor)',
    lambda: [] if len(re.findall(r'uzakAyarUygula\(', oyun() + oku('kaynak/sunucu/istemci.js') + oku('kaynak/gelir.js'))) > 1 and re.search(r'(?i)fetchAndActivate|remote-?config|uzakAyarCek', oyun() + oku('kaynak/sunucu/istemci.js')) else ['istemci uzak ayarı çekmiyor (uzakAyarUygula çağrılmıyor)'])
@kontrol('b10_uzak_anahtar_sablonu', 'Bölüm 10: Remote Config şablonunda çevrimiçi ana anahtarı ve teklif anahtarı tanımlı')
def _():
    j, s = _json_oku('sunucu/remoteconfig.template.json')
    if s: return s
    p = j.get('parameters', {})
    return [f'şablonda yok: {k}' for k in ('cevrimici_acik', 'gelir', 'icerik') if k not in p]

def _surum():
    pk = json.loads(oku('package.json'))['version']; mm = '.'.join(pk.split('.')[:2]); out = []
    cm = re.search(r'MARKETING_VERSION = ([0-9.]+);', oku('codemagic.yaml')); vn = re.search(r'versionName \\?"([0-9.]+)', oku('codemagic.yaml'))
    for ad, v in (('iOS MARKETING_VERSION', cm and cm.group(1)), ('Android versionName', vn and vn.group(1))):
        if not v: out.append(f'{ad} bulunamadı')
        elif '.'.join(v.split('.')[:2]) != mm: out.append(f'{ad} {v} != package.json {pk}')
    for ad, t in (('TR', _tablo('$t')), ('EN', _tablo('Ls'))):
        m = re.search(r'(\d+\.\d+)', t.get('settings.version', ''))
        if not m or m.group(1) != mm: out.append(f'{ad} settings.version {t.get("settings.version")} != package.json {pk}')
    return out
ana('a5_surum_tutarli', 'Bölüm 12: sürüm numarası tek kural (anlamlı sürüm + derleme no): package.json, mağaza sürümü ve ayarlar ekranı aynı', _surum)
var('b12_derleme_no', 'Bölüm 12: her derleme numaralanır (PROJECT_BUILD_NUMBER)', r'agvtool new-version -all "\$PROJECT_BUILD_NUMBER"', r'versionCode \$PROJECT_BUILD_NUMBER', dosya=("codemagic.yaml","araclar/android_hazirla.sh"))

# --- Bölüm 13: erişilebilirlik
def _titresim():
    o = oyun()
    if not re.search(r'navigator\.vibrate|Haptics', o): return []
    t = _tablo('$t')
    return [] if any(re.search(r'(?i)titre|vibrat|haptic', k + v) for k, v in t.items() if k.startswith('settings.')) else ['kodda titreşim var, ayarlarda kapatma anahtarı yok']
ana('b13_titresim_ayari', 'Bölüm 13: titreşim ayarlardan kapatılabilir', _titresim)
@kontrol('b13_dil_ayri', 'Bölüm 13: cihaz dili ile oyun dili ayrı seçilebilir (ayarlarda dil seçimi + cihaz dili yalnız ilk varsayılan)')
def _():
    o = oyun(); out = []
    if '"settings.language"' not in o: out.append('ayarlarda dil seçimi yok')
    if not re.search(r'navigator\.language', o): out.append('cihaz dilinden ilk varsayılan yok')
    return out

# --- A0: geçidin kendisi (kalite_gecidi.py her sınıfta çıkış kodu 1, mandal artamaz)
@kontrol('a0_gecit_siniflari', 'A0: kalite_gecidi.py her bulgu sınıfında (taşma, binişme, kenar, yuva, eksik doku, küçük yazı, kontrast, düğme-çerçeve, plakasız sayı, rol boyutu) çıkış kodu 1 verir; mandal dosyası eksiksiz')
def _():
    g = oku('araclar/kalite_gecidi.py'); out = []
    for s in ('tasma', 'binisme', 'kenar', 'yuva', 'eksik_doku', 'kucuk', 'kontrast', 'dugme_cerceve', 'plakasiz_sayi', 'rol_boyutu', 'zemin_yok', 'simge', 'kesik'):
        if f"'{s}'" not in re.search(r"SINIFLAR = \[[^\]]*\]", g).group(0): out.append(f'SINIFLAR içinde yok: {s}')
    if 'mandal_asan' not in g or 'sys.exit(1)' not in g: out.append('çıkış kodu mantığı eksik')
    j, s = _json_oku('araclar/gecit_mandal.json')
    if s: return out + s
    for dilboy in ('tr_932x430', 'en_932x430'):
        for k in re.search(r"SINIFLAR = \[([^\]]*)\]", g).group(1).replace("'", '').replace(' ', '').split(','):
            v = j.get(dilboy, {}).get(k)
            if not isinstance(v, int) or v < 0: out.append(f'mandal eksik/geçersiz: {dilboy}.{k}')
    return out

@kontrol('a0_mandal_davranisi', 'A0: mandal artamaz (aşan kırmızı), azalınca tavan iner; düğme-çerçeve ve plakasız sayı ölçümleri sentetik girdiyle doğru')
def _():
    import importlib, tempfile, contextlib, io
    sys.path.insert(0, yol('araclar'))
    out = []
    try: kg = importlib.import_module('kalite_gecidi')
    except Exception as e: return [f'kalite_gecidi içe alınamadı: {type(e).__name__}: {e}']
    gec = os.path.join(tempfile.mkdtemp(), 'm.json'); kg.MANDAL = gec; sus = io.StringIO(); kur_ort = os.environ.pop('MANDAL_KUR', None)  # kurulum kipi sentetik sınamayı bozmasın (sonda geri konur)
    json.dump({'x_1x1': {'tasma': 3, 'kucuk': 2}}, open(gec, 'w'))
    k = kg.mandal_degerlendir({'x_1x1': {'tasma': 4, 'kucuk': 2}}, True)
    if k != [('x_1x1', 'tasma', 4, 3)]: out.append(f'tavan aşımı kırmızı vermedi: {k}')
    with contextlib.redirect_stdout(sus): k = kg.mandal_degerlendir({'x_1x1': {'tasma': 1, 'kucuk': 2}}, True)
    if k or json.load(open(gec))['x_1x1']['tasma'] != 1: out.append('azalan sayı tavanı indirmedi')
    k = kg.mandal_degerlendir({'x_1x1': {'tasma': 2, 'kucuk': 2}}, True)
    if not k: out.append('indirilen tavan sonradan artabiliyor')
    k = kg.mandal_degerlendir({'y_1x1': {'tasma': 1}}, True)
    if not k: out.append('kayıtsız dil_boy tavanı 0 sayılmıyor')
    kutu = lambda key, x, y, w, h, metin='': {'key': key, 'x': x, 'y': y, 'w': w, 'h': h, 'metin': metin, 'alfa': 1, 'sx': 1, 'tur': 'Image'}
    bulunan = []
    ekle = lambda tur, o, ek='': bulunan.append(tur)
    panel = kutu('panel_buyuk', 100, 50, 400, 300)  # iç dikdörtgen: x 122..478, y 68..332
    kg.dugme_cerceve({'W': 900, 'H': 430, 'ust': [panel, kutu('dg_k_x', 110, 200, 150, 60)]}, ekle)
    if bulunan != ['dugme_cerceve']: out.append(f'çerçeveye binen düğme yakalanmadı: {bulunan}')
    bulunan.clear(); kg.dugme_cerceve({'W': 900, 'H': 430, 'ust': [panel, kutu('dg_k_x', 200, 200, 150, 60)]}, ekle)
    if bulunan: out.append(f'içerideki düğme yanlış yakalandı: {bulunan}')
    bulunan.clear(); kg.plakasiz_sayi({'W': 900, 'H': 430, 'ust': [kutu('', 300, 100, 30, 30, '12')]}, ekle)
    if bulunan != ['plakasiz_sayi']: out.append(f'plakasız sayı yakalanmadı: {bulunan}')
    bulunan.clear(); kg.plakasiz_sayi({'W': 900, 'H': 430, 'ust': [kutu('z_fiyat_plakasi', 280, 90, 80, 50), kutu('', 300, 100, 30, 30, '12')]}, ekle)
    if bulunan: out.append(f'plakalı sayı yanlış yakalandı: {bulunan}')
    if kur_ort is not None: os.environ['MANDAL_KUR'] = kur_ort
    return out

@kontrol('anayasa_kapsam_dolu', 'ANAYASA §0.3: her madde kapsam tablosunda; kontrol sütunu boş değil, adı geçen kontrol/dosya gerçekten var')
def _():
    if not os.path.exists(yol('notlar/inceleme/anayasa_kapsam.md')): return ['anayasa_kapsam.md yok']
    k = oku('notlar/inceleme/anayasa_kapsam.md'); out = []
    ids = ['S%d' % i for i in range(1, 7)] + ['G%d' % i for i in range(1, 8)] + ['H%d' % i for i in range(1, 8)]
    satirlar = {}
    for s in k.splitlines():
        h = [c.strip() for c in s.strip().strip('|').split('|')]
        if s.startswith('|') and len(h) >= 4 and re.match(r'^([SGH]\d+|B\d+\.\d+)\b', h[0]): satirlar[h[0].split(' ')[0]] = h
    for i in ids:
        if i not in satirlar: out.append(f'kapsam tablosunda yok: {i}')
    for n in (4, 7, 8, 9, 10, 11, 12, 13, 14):
        if not any(a.startswith(f'B{n}.') for a in satirlar): out.append(f'kapsam tablosunda yok: Bölüm {n}')
    adlar = {a for a, _, _ in STATIK} | {a for a, _, _ in TARAYICI}
    siniflar = set(re.search(r"SINIFLAR = \[([^\]]*)\]", oku('araclar/kalite_gecidi.py')).group(1).replace("'", '').replace(' ', '').split(','))
    for a, h in satirlar.items():
        if h[1] in ('', '—', '-'): out.append(f'kontrol sütunu boş: {a}')
        for t in re.findall(r'`([^`]+)`', h[1]):
            t = t.split(' ')[0]
            if t.startswith('gecit.'):
                if t[6:] not in siniflar: out.append(f'{a}: geçit sınıfı yok: {t}')
            elif '/' in t or re.search(r'\.(py|js|mjs|json|md|html)$', t):
                if not os.path.exists(yol(t)): out.append(f'{a}: dosya yok: {t}')
            elif re.fullmatch(r'[a-z0-9_]+', t) and t not in adlar: out.append(f'{a}: kontrol yok: {t}')
    return out

# ---------------------------------------------------------------- N164 paket 11a: panel gölgesi ve ambiyanslar
var('panel_golge_dilim', 'Panel gölgesi 9 dilim çizgileri araclar/paket11a_isle.py ölçüsünden (L225 R202 T260 B262, görsel 627) kaymış: köşe/kenar dikişi görünür (karşı ölçü: her pencere boyunda dikişsiz)', r'PANEL_GOLGE = \{ sol: 225, sag: 202, ust: 260, alt: 262, ic: \[104\.5, 102\.5, 185\.5, 177\]', dosya='kaynak/arayuz.js')
var('panel_golge_sinirsiz', 'Gölge getBounds\'a katılırsa pencereSigdir/tam ekran denetimi pencereyi küçültür ve bütün pencereler kayar (karşı ölçü: gölge nesnesi getBounds = void 0)', r'n\.getBounds = void 0', dosya='kaynak/arayuz.js')
yok('panel_golge_kod_golgesi', 'us() altına eski kodla çizilen kayık siyah dikdörtgen gölge geri gelirse gölge ikilenir (karşı ölçü: gölge yalnız panelGolge)', r'fillStyle\(0, 0\.(?:45|5)\), \w\.fillRoundedRect\([^;]*\), \w\.add\(\[\w, us\(')
var('panel_golge_kartsiz', 'Mağaza/ödül kartları gölgesiz kalmalı (us(..., !1)); kartlara gölge eklenirse ızgara kirlenir ve doku yükü artar', r'us\(this, CW, CH, !1\)')
var('ambiyans_dokunmaz', 'Ambiyans dokunmayı engellemez (input açılmaz), ADD karışım, pencere kapanınca yok edilir: hayalet video bellekte kalıp sızıntı yapar / düğmeleri örter (karşı ölçü: PERF=1 bellek, kapanışta sc._amb boş)', r'setBlendMode\(Phaser\.BlendModes\.ADD\)\.setAlpha\(0\)\.setVisible\(!1\)', r'if \(!this\._ambKal \|\| this\._amb\?\.ambTur !== this\._ambKal\) ambiyansBirak\(this\)', r'ambiyansBirak\(this\);\s*\n\s*solarakSil\(this, s\)')
yok('ambiyans_etkilesimli', 'Ambiyans videosu etkileşimli yapılırsa pencerenin düğmelerini yutar', r'ambiyansKur[\s\S]{0,900}setInteractive')
yok('ambiyans_webm', 'Ambiyans webm/VP9 geri gelirse iOS WebView oynatamaz (KARAR N167-3: tek biçim mp4)', r'canli/amb_[a-z_]+\.webm')
@kontrol('ambiyans_dosyalari', 'Ambiyans mp4 dosyaları (H.264, amb_uret.yml) eksik/yeniden adlanmış: video 404 olur, ekran ambiyanssız kalır (karşı ölçü: dosya var, döngü ilk-son kare farkı kaynakla aynı)')
def _():
    return [f'eksik: canli/{a}.mp4' for a in ('amb_altin_huzme', 'amb_kul', 'amb_mum_isigi', 'amb_toz') if not os.path.exists(yol('canli', a + '.mp4'))] + ([] if os.path.exists(yol('assets', 'ui', 'panel_golge.webp')) else ['eksik: assets/ui/panel_golge.webp'])

# ---------------------------------------------------------------- N179: kale kapısı yolun bittiği yerde
yok('kale_yolu_yamasi', 'N179: kale ile boyalı yol arasındaki boşluk doku yamasıyla (kaleYolu şeridi) kapatılıyordu; kale yolun ucuna oturmalı, yama geri gelmemeli', r'kaleYolu\(TB', r'kale_yolu_"', r'this\.kaleYolu')
var('kale_ankraj_tablosu', 'N179: her tek tablo haritanın köprü ayağı yolun kendi üzerindeki `ankraj` noktasıdır (araclar/n179_ankraj.py); ankrajsız harita kaleyi yolun sonundan 70 birim önceye koyup kapı-yol boşluğu bırakır', r'ank = TB\?\.ankraj', r'let F = ank \? \{ x: ank\.x, y: ank\.y \}')
@kontrol('kale_ankraj_her_haritada', 'N179: TABLO girişlerinden birinde `ankraj` yok (34 harita: 32 bölüm + Sonsuz + Kızıl Ay)')
def _():
    t = oku('kaynak/oyun.js'); a = t.index('var TABLO = {'); t = t[a:t.index('var TABLO_VIDEO')]
    girisler = re.findall(r'\n  (harita_\w+): \{\n(.*?)\n  \},(?=\n)', t, re.S)
    return [f'ankraj yok: {k}' for k, g in girisler if 'ankraj: b(' not in g] + ([] if len(girisler) == 34 else [f'harita sayısı {len(girisler)} != 34'])
@kontrol('kale_kapi_yuvalar', 'N179: kale görselinin kapı eşiği ve köprü ayağı araclar/yuvalar.json kale_buyuk / kale_kizilay (tek kaynak); iki görünümde aynı olmalı')
def _():
    y = json.loads(oku('araclar/yuvalar.json')); out = []
    for k in ('kale_buyuk', 'kale_kizilay'):
        if k not in y or len(y[k][0]) != 4: out.append(f'yuvalar.json {k} yok/biçim bozuk')
    if not out and max(abs(a - b) for a, b in zip(y['kale_buyuk'][0], y['kale_kizilay'][0])) > 0.02: out.append('iki kale görünümünün kapı/ayak noktası %2 den fazla ayrışmış')
    return out

def calistir(yalniz_statik=False, sec=None):
    # N376: tarayicili kosuda eskimis harita kapisi kayitlari once yeniden olculur; hukum asagidaki statik `harita_kapisi` kontrolunde
    if not yalniz_statik and (not sec or 'harita_kapisi' in sec):
        subprocess.run([sys.executable, '-X', 'utf8', yol('araclar', 'harita_kapisi.py'), '--bagli', '--yalniz-bayat'])
    bulgu = statik(sec)
    if not yalniz_statik: bulgu += tarayici(sec)
    return bulgu

if __name__ == '__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    a = sys.argv[1:]
    if '--kilitle' in a:
        with open(yol(KILIT), 'w', encoding='utf-8') as f: json.dump(kilit_durumu(), f, indent=1)
        with open(yol(ENVANTER), 'w', encoding='utf-8') as f: json.dump(envanter_durumu(), f, indent=1)
        print('kilit yazıldı:', KILIT, ENVANTER); sys.exit(0)
    sec = a[a.index('--sec') + 1].split(',') if '--sec' in a else None
    if '--parca' in a:   # N388: i/n -> denetimler n makineye bolunur (bulut)
        i_, n_ = map(int, a[a.index('--parca') + 1].split('/')); sec = [k[0] for q, k in enumerate(list(STATIK) + list(TARAYICI)) if q % n_ == i_]
        print('parca', i_, n_, len(sec), flush=True)
    bulgu = calistir('--statik' in a, sec)
    for ad, kusur, x in bulgu: print(f'KIRMIZI {ad}: {kusur} -> {x}')
    n = len([1 for k in STATIK if not sec or k[0] in sec]) + (0 if '--statik' in a else len([1 for k in TARAYICI if not sec or k[0] in sec]))
    print(f'gerileme: {len(bulgu)} bulgu / {n} kontrol')
    sys.exit(1 if bulgu else 0)
