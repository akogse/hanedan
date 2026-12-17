# N101: T1–T30 × ekran/durum kapsam tablosu. Boş hücre ("—") = denetlenmedi = geçit geçmedi.
# G = kalite_gecidi (durağan), K = kare_izci (pencere açılışı), D = dogrusal (oyun boyunca sürekli izleme + konsol). Kullanım: python araclar/kapsam.py
import os
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POP = 'takvim kahraman canta emanet run ustalik basarim magaza_hazine magaza_ayricalik etkinlik etkinlik_talim ayarlar tac_agaci brifing vakayiname'.split()
SAVAS = 'savas duraklat yeni_dusman zafer yenilgi sonsuz ogretici diyalog'.split()
YOK = 'acilis giris_adimlari kahraman_detayi ganimet_dolu secim_mabet ikinci_sans kule_menusu final_sahnesi onay_pencereleri reklam_pencereleri'.split()
T = ['T%d' % i for i in range(1, 23)]
def huc(e, t):
    g = e in POP or e in SAVAS[:6]; k = e in POP or e == 'duraklat'; d = e in SAVAS and e != 'yenilgi' and e != 'sonsuz' and e != 'duraklat'
    araclar = {'T1': 'GD', 'T2': 'G', 'T3': 'KD', 'T4': '', 'T5': '', 'T6': '', 'T7': 'G', 'T8': 'D', 'T9': '', 'T10': 'GD'}.get(t, '')
    v = ''.join(a for a in araclar if (a == 'G' and g) or (a == 'K' and k) or (a == 'D' and d))
    return v or '—'
o = ['# N101 kapsam tablosu (betikle: araclar/kapsam.py)', '', 'G = kalite_gecidi.py, K = kare_izci.py, D = dogrusal.py (sürekli izleme). "—" = denetlenmedi.',
     'G yalnız 932x430 TR/EN koştu; 844x390 ve 2532x1170 bekliyor. D: TR/EN 1→32 koşuyor. T4 giriş, T5 durum, T6 ses, T9 platform için otomatik denetim HENÜZ YOK.', '',
     '| ekran/durum | ' + ' | '.join(T) + ' |', '|' + '---|' * 23]
bos = 0
for e in POP + SAVAS + YOK:
    h = [huc(e, t) for t in T]; bos += h.count('—'); o.append(f'| {e} | ' + ' | '.join(h) + ' |')
o.insert(4, f'Boş hücre: {bos} / {len(POP + SAVAS + YOK) * 22}. GEÇİT GEÇMEDİ.')
o += ['', '## T11–T30 durumu (ekran bağımsız)', '', '| sınıf | durum |', '|---|---|',
      '| T11 cihaz yakınlığı | WebKit kurulu, TR tam tur koşuyor. Android benzeticisi YOK: SDK kurulumu ve lisans kabulü kullanıcıya bağlı |',
      '| T12 kare hızı | denetlenmedi |', '| T13 ekran çeşitliliği | yalnız 932x430; diğer oranlar bekliyor |',
      '| T14 kesintiler | arka plana alınca savaş duraklıyor (düzeltildi, Chromium). Arama/sistem öldürmesi: cihaz gerekir |',
      '| T15 ses oturumu | kullanıcıya bağlı (iPhone) |', '| T16 giriş sınırları | Android geri tuşu eklendi (düzeltildi; cihazda denenmedi). Çoklu dokunma denetlenmedi |',
      '| T17 kayıt/sürüm | saat geri alma istismarı kapatıldı. İleri alma sunucusuz engellenemez. Eski derleme kayıtları denetlenmedi |',
      '| T18 ağ/para | Geri Yükle ve UMP/ATT kodu var; gerçek reklam/mağaza kullanıcıya bağlı |', '| T19 uzun oturum | denetlenmedi |',
      '| T20 mağaza uyumu | PrivacyInfo.xcprivacy depoda yok (denetlenecek); Android hedef API: android klasörü henüz yok |',
      '| T21 yerel ayar | İngilizce tekil/çoğul düzeltildi. Sayı biçimi denetlenmedi |', '| T22 ekonomi | denetlenmedi |',
      '| T23 sanat tutarlılığı | denetlenmedi |', '| T24 derinlik/sıralama | denetlenmedi |', '| T25 oyun mantığı | denetlenmedi |', '| T26 metin–mantık | KISMEN: takviye sayıları (+150 altın, +5 can), mağaza paket içerikleri ve bonus yüzdeleri (TL ve USD) kodla tutuyor. Kule/kahraman yetenek metinleri ölçülmedi |', '| T27 ses–görüntü | denetlenmedi (kulakla dinleme yok) |', '| T28 animasyon | denetlenmedi |', '| T29 hukuk/lisans | ses lisansı kaydı notlar/ticari_sesler.txt; yazı tipi, marka adı, gizlilik metni uyumu denetlenmedi |', '| T30 yayın sonrası | KULLANICI KARARI: notlar/inceleme/T30_secenekler.md |']
open(os.path.join(KOK, 'notlar', 'inceleme', 'kapsam.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print(bos)
