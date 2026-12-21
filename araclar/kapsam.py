# N101/N110: T1–T22 × ekran/durum kapsam tablosu, gerçek sonuç dosyalarından üretilir (elle işaret yok).
# Boş hücre ("—") = denetlenmedi. Harf = denetleyen araç; sonunda "!" = o denetim bulgu verdi.
# G = kalite_gecidi 932x430 TR/EN · B = aynı geçit başka en-boylarda (T13) · E = ek_denetim (EK=1: T4 T5 T6 T9)
# K = kare_izci (pencere açılışı) · D = dogrusal (oyun boyunca izleme) · H = hz_denetimi (T12). Kullanım: python araclar/kapsam.py
import json, os
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GEC = os.path.join(KOK, 'notlar', 'inceleme', 'gecit')
def oku(ad):
    try: return json.load(open(os.path.join(GEC, ad, 'ihlaller.json'), encoding='utf-8'))
    except Exception: return {}
ana = [oku('tr_932x430'), oku('en_932x430')]
BOY = ['667x375', '844x390', '1000x430', '1180x820']
diger = {b: [oku('tr_' + b), oku('en_' + b)] for b in BOY}
try: hz = json.load(open(os.path.join(GEC, 'hz.json'), encoding='utf-8'))
except Exception: hz = {}
ekranlar = list(dict.fromkeys(list(ana[0]) + list(ana[1])))
try: akis = json.load(open(os.path.join(GEC, 'akis_perf.json'), encoding='utf-8'))
except Exception: akis = {}
ekstra = [a for a in akis if a not in ekranlar]
POP_K = set('takvim kahraman canta emanet run ustalik basarim magaza_hazine magaza_ayricalik etkinlik etkinlik_talim ayarlar tac_agaci vakayiname brifing_1'.split())
def ek_oku(ad):
    try: return json.load(open(os.path.join(GEC, ad + '.json'), encoding='utf-8'))
    except Exception: return {}
ekr, web, kyt = ek_oku('ekran_chrome'), ek_oku('ekran_webkit'), ek_oku('ekran_kayit')
def ekran_huc(kaynak, e, t, harf):
    r = [kaynak[d][e] for d in ('tr', 'en') if e in kaynak.get(d, {}) and t in kaynak[d][e]]
    return (harf + ('!' if any(x[t] for x in r) else '')) if len(r) == 2 else ''
D_SAVAS = {'savas', 'yeni_dusman', 'zafer'}
T = ['T%d' % i for i in range(1, 25)]
def huc(e, t):
    v = ''
    if t in ('T1', 'T2', 'T7', 'T10'):
        r = [d[e] for d in ana if e in d and 'ihlal' in d[e]]
        if len(r) == 2: v += 'G' + ('!' if any(x['ihlal'] for x in r) else '')
    if t == 'T23':  # kodla çizilen şekiller sınıflandırıldı: notlar/inceleme/T23_sanat.md
        if all(e in d and 'cizim' in d[e] for d in ana): v += 'C'
    if t in ('T4', 'T5', 'T6', 'T9', 'T24'):
        r = [d[e]['ek'] for d in ana if e in d and t in d[e].get('ek', {})]
        if r: v += 'E' + ('!' if any(x[t] for x in r) else '')
    if t == 'T13':
        r = [(d[e]) for b in BOY for d in diger[b] if e in d and 'ihlal' in d[e]]
        boylar = sum(1 for b in BOY if all(e in d and 'ihlal' in d[e] for d in diger[b]))
        if boylar >= 2: v += 'B%d' % boylar + ('!' if any(x['ihlal'] for x in r) else '')
    if t in ('T3', 'T10') and e in POP_K: v += 'K' if t == 'T3' else ''
    if t in ('T3', 'T8') and e in D_SAVAS: v += 'D'
    if t in ('T3', 'T8'):
        r = [d[e]['perf'] for d in ana if e in d and 'olcum' in d[e].get('perf', {})]
        if len(r) == 2: v += 'P' + ('!' if any(x[t] for x in r) else '')
        a = akis.get(e, {})
        if len(a) == 2: v += 'A' + ('!' if any(x[t] for x in a.values()) else '')
    if t == 'T12' and e in hz.get('ekranlar', []): v += 'H' + ('' if hz.get('gecti') else '!')
    if t in ('T12', 'T14', 'T16', 'T18', 'T19', 'T20', 'T21', 'T22'): v += ekran_huc(ekr, e, t, 'N')
    if t == 'T17': v += ekran_huc(kyt, e, t, 'S')
    if t == 'T15' and ekran_huc(ekr, e, t, 'N'): v += ekran_huc(ekr, e, t, 'N') + '+U'
    if t == 'T11':  # WebKit'te bütün ekran sınıfları koştu; kalan gerçek cihaz kısmı kullanıcıya bağlı
        r = [web[d][e] for d in ('tr', 'en') if e in web.get(d, {})]
        if len(r) == 2: v += 'W' + ('!' if any(any(x.values()) for x in r) else '') + '+U'
    return v or '—'
o = ['# N101 kapsam tablosu (betikle: araclar/kapsam.py)', '',
     'G kalite geçidi 932x430 TR/EN · B geçit başka en-boylarda (sayı = kaç boy) · E ek denetim (giriş, durum, ses, platform) · K kare izci · N ekran denetimi (araclar/ekran_denetimi.py) · S eski/bozuk kayıtla açılış · W WebKit · U gerçek cihaz kısmı kullanıcıya bağlı · D sürekli izleme · P kare izci (her durumda: kare süresi ve ışınlanma) · A akış kare izci (açılış, savaş, harita) · H kare hızı · C kodla çizilen şekil sınıflandırması. "!" bulgu var, "—" denetlenmedi.',
     'Akış satırlarında (açılış, savaş dalgaları, harita hareketi) yalnız T3/T8 sayılır.', '',
     '| ekran/durum | ' + ' | '.join(T) + ' |', '|' + '---|' * (len(T) + 1)]
bos = unlem = 0
for e in ekranlar + ekstra:
    h = [huc(e, t) for t in T]; unlem += sum('!' in x for x in h)
    bos += (h.count('—') if e not in ekstra else [h[2], h[7]].count('—'))  # akış satırları yalnız T3/T8 için sayılır
    o.append(f'| {e} | ' + ' | '.join(h) + ' |')
top = len(ekranlar) * len(T) + len(ekstra) * 2
o.insert(4, f'Dolu hücre: {top - bos} / {top} (%{round(100 * (top - bos) / max(top, 1))}). Bulgulu hücre: {unlem}.')
o += ['', '## T11–T30 durumu (ekran bağımsız)', '', '| sınıf | durum |', '|---|---|',
      '| T11 cihaz yakınlığı | WebKit kurulu, TR tam tur koşuyor. Android benzeticisi YOK: SDK kurulumu ve lisans kabulü kullanıcıya bağlı |',
      '| T12 kare hızı | 30/60/120 Hz\'de aynı yol (araclar/hz_denetimi.py), yalnız savaş; menü animasyonları denetlenmedi |', '| T13 ekran çeşitliliği | 932x430 + 667x375, 844x390, 1000x430, 1180x820 tam geçit sıfır bulgu; 21:9 ve 4:3 oranları bu boyutlarla taklit edildi, gerçek iPad denenmedi |',
      '| T14 kesintiler | arka plana alınca savaş duraklıyor; ana iş parçacığı 5 ve 20 sn bloke edilince (kilit/askıya alma benzeri) düşman yalnız 13 px ilerliyor, yeni dalga üretilmiyor; yön/boyut değişimi savaşı bozmuyor (araclar/kesinti_denetimi.py). Gelen arama sesi, sistem öldürmesi, düşük pil: cihaz gerekir |',
      '| T15 ses oturumu | kullanıcıya bağlı (iPhone) |', '| T16 giriş sınırları | çoklu dokunuş (gerçek dokunma olayları): sıkıştırma sınırda kalıyor, beş parmak ve parmak sırasızlığından sonra işaretçi takılmıyor, pencere açıkken sıkıştırma arkadaki kamerayı oynatmıyor (araclar/cokdokunus_denetimi.py). Android geri tuşu: pencere, rün seçimi, reklam ve bilgi katmanını kapatıyor (tarayıcıda ölçüldü; cihazda denenmedi). Çoklu dokunma denetlenmedi |',
      '| T17 kayıt/sürüm | saat geri alma istismarı kapatıldı. İleri alma sunucusuz engellenemez. 9 bozuk/eski kayıtla açılış temiz (araclar/kayit_denetimi.py) |',
      '| T18 ağ/para | ağ kesilince harita pencereleri hatasız; dosyası inmemiş savaş "Bağlantı bekleniyor + Harita" ekranında bekliyor, bağlantı gelince kendiliğinden açılıp ilerliyor (araclar/cevrimdisi_denetimi.py). Geri Yükle ve UMP/ATT kodu var; gerçek reklam/mağaza kullanıcıya bağlı |', '| T19 uzun oturum | 12 dk / 51 dalga sonsuz modda bellek ve doku sabit; iki sızıntı düzeltildi (araclar/uzun_oturum.py). 10 harita↔savaş geçişinde doku/tween/nesne sabit (araclar/gecis_dongusu.py). Gerçek cihaz ısınması denetlenmedi |',
      '| T20 mağaza uyumu | PrivacyInfo.xcprivacy: CLI şablonu üretmiyor, taslak magaza/ altında, derleme hattına ekleme karar bekliyor (onay_bekleyen.md); Android hedef API: android klasörü henüz yok |',
      '| T21 yerel ayar | İngilizce tekil/çoğul düzeltildi; sayılar yerel binlik ayraçlı (TR 1.234.567, EN 1,234,567; harita çubuğu, ödül sayaçları, savaş altını). Tarih/saat biçimi denetlenmedi |', '| T22 ekonomi | 3 kasa durumu (0 / az / çok) × 10 harcama penceresi, her hedefe dokunuş: para negatif olmuyor, parasızken envanter değişmiyor, ödül kaynağı olmayan pencerede para artmıyor (araclar/ekonomi_denetimi.py). Mağaza: web demosu onay penceresiyle ödül verir, cihazda yalnız mağaza olayı verir (bilinçli). Gerçek StoreKit/Play Billing cihaz gerekir |',
      '| T28 animasyon | 305 sayfa araclar/anim_denetimi.py ile denetlendi (T28_animasyon.md); kenarı kesik olanlar Paket 10 listesinde |',
      '| T25 oyun mantığı | 7 bölüm (1,3,5,9,16,24,32) 3x hızda gerçekten oynandı: altın/can sonlu ve sınırda, düşman konumu sonlu, oyun bitiyor ve endSequence tam 1 kez (araclar/oyun_mantigi.py). Bulunan hata: kale tehlike sesi hiç çalmıyordu (tanımsız maxCastleHp), düzeltildi |', '| T26 metin–mantık | 152 sayı (TR+EN) ve 60 davranış kontrolü (araclar/metin_mantik.py) + elle okuma; uyuşmayan metinler düzeltildi, uygulanmayan 4 etki kodda düzeltildi (T26_metin_mantik.md). Davranış kontrollerinin çoğu kodun varlığına bakar |', '| T27 ses–görüntü | denetlenmedi (kulakla dinleme yok) |', '| T29 hukuk/lisans | ses lisansı 210/210 kayıtlı; yazı tipi (OFL) ve Phaser (MIT) bildirimi dağıtıma eklendi; gizlilik metni veri beyanıyla tutuyor; ad için web araması temiz (resmî tescil sorgusu değil). Ayrıntı: T29_hukuk.md |', '| T30 yayın sonrası | T30-1 hata raporlama UYGULANDI, DSN BEKLİYOR (JS hataları: Sentry zarfı, kişisel veri yok, çevrimdışı kuyruk; yerel sahte alıcıyla doğrulandı: araclar/rapor_denetimi.py; yerel çökme için @sentry/capacitor eklenmedi, aşağıya bak). T30-2 kayıt aynası (Preferences) UYGULANDI, iCloud/Android yedek geri yüklemesi CİHAZDA DOĞRULANACAK (notlar/inceleme/T30_yedek.md) |']
open(os.path.join(KOK, 'notlar', 'inceleme', 'kapsam.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('dolu', top - bos, '/', top, '%%%d' % round(100 * (top - bos) / max(top, 1)), 'bulgulu', unlem)
