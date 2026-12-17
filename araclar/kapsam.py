# N101: T1–T10 × ekran/durum kapsam tablosu. Boş hücre ("—") = denetlenmedi = geçit geçmedi.
# G = kalite_gecidi (durağan), K = kare_izci (pencere açılışı), D = dogrusal (oyun boyunca sürekli izleme + konsol). Kullanım: python araclar/kapsam.py
import os
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POP = 'takvim kahraman canta emanet run ustalik basarim magaza_hazine magaza_ayricalik etkinlik etkinlik_talim ayarlar tac_agaci brifing vakayiname'.split()
SAVAS = 'savas duraklat yeni_dusman zafer yenilgi sonsuz ogretici diyalog'.split()
YOK = 'acilis giris_adimlari kahraman_detayi ganimet_dolu secim_mabet ikinci_sans kule_menusu final_sahnesi onay_pencereleri reklam_pencereleri'.split()
T = ['T%d' % i for i in range(1, 11)]
def huc(e, t):
    g = e in POP or e in SAVAS[:6]; k = e in POP or e == 'duraklat'; d = e in SAVAS and e != 'yenilgi' and e != 'sonsuz' and e != 'duraklat'
    araclar = {'T1': 'GD', 'T2': 'G', 'T3': 'KD', 'T4': '', 'T5': '', 'T6': '', 'T7': 'G', 'T8': 'D', 'T9': '', 'T10': 'GD'}[t]
    v = ''.join(a for a in araclar if (a == 'G' and g) or (a == 'K' and k) or (a == 'D' and d))
    return v or '—'
o = ['# N101 kapsam tablosu (betikle: araclar/kapsam.py)', '', 'G = kalite_gecidi.py, K = kare_izci.py, D = dogrusal.py (sürekli izleme). "—" = denetlenmedi.',
     'G yalnız 932x430 TR/EN koştu; 844x390 ve 2532x1170 bekliyor. D: TR/EN 1→32 koşuyor. T4 giriş, T5 durum, T6 ses, T9 platform için otomatik denetim HENÜZ YOK.', '',
     '| ekran/durum | ' + ' | '.join(T) + ' |', '|' + '---|' * 11]
bos = 0
for e in POP + SAVAS + YOK:
    h = [huc(e, t) for t in T]; bos += h.count('—'); o.append(f'| {e} | ' + ' | '.join(h) + ' |')
o.insert(4, f'Boş hücre: {bos} / {len(POP + SAVAS + YOK) * 10}. GEÇİT GEÇMEDİ.')
open(os.path.join(KOK, 'notlar', 'inceleme', 'kapsam.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print(bos)
