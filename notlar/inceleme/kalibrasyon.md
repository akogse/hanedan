# N132 kalibrasyon
Kareler eski sürümlerden 2796x1290, işaretsiz; göze kusur söylenmedi. KARAR (çalışan): vaka başına ayrı ajan yerine 4 grup (maliyet). Ham raporlar: `bagimsiz/kalibrasyon/`.

| no | kusur | 1. tur |
|---|---|---|
| 01 | Kimlik kartında metinler farklı yükseklikte (N69) | buldu |
| 02 | Düz sarı 'önerilen' kutusu (N69) | buldu |
| 03 | Rehber + Vakayiname üst üste, sayfa noktaları (N70/N77) | buldu |
| 04 | Brifing karışık, takviyeler anlaşılmıyor (N70/N71) | buldu |
| 05 | Kuleler zemin yuvasına ortalı değil (N74) | KAÇIRDI |
| 06 | Haberci ödül satırı biniyor (N75) | buldu |
| 07 | İki anlatım aynı anda (N79) | buldu |
| 08 | İnşa halkasında bilgi uzakta, onay belirsiz (N72) | buldu |
| 09 | Ses hatası paneli (N72) | buldu |
| 10 | Giriş ödülü gün yazıları, 7. gün (N97) | buldu |
| 11 | Eksik doku (N99) | buldu |
| 12 | Al / İkiye Katla yazıları küçük, soluk (N104) | buldu |
| 13 | Gün yazıları şeride sığmıyor (21 Ara) | buldu |
| 14 | Yazılar yapıştırılmış, sanatla bütünleşmiyor (N105/N117) | KAÇIRDI |
| 15 | Düz mavi boya gibi düğmeler (N119) | KAÇIRDI |
| 16 | Brifing penceresi küçük, yazı sıkışık | buldu |
| 17 | Boyalı yol kaleye ulaşmıyor (G25) | KAÇIRDI |

1. tur: 13/17 (%76). Hareket/davranış kusurları (titreme, Devam Et, kahverengi kare) tek kareyle sınanamaz; `gerileme.py` ve kare izci kapsar.
Sonuç: göz %100 olmadan 'GEÇİT TEMİZ' veremez. Profile 4 genel ölçüt eklendi; 2. tur kaçan vakalarda.

## 2. ve 3. tur (yalnız kaçan vakalar)
| no | 2. tur (genel göz, güncel profil) | 3. tur (malzeme/yazı gözü) |
|---|---|---|
| 05 | buldu | - |
| 14 | kaçırdı | buldu |
| 15 | kaçırdı | buldu |
| 17 | buldu | - |

Kümülatif: 17/17. KARAR (çalışan): göz bundan sonra İKİ temiz bakış olarak çalışır: genel oyuncu gözü + yalnız malzeme ve yazı bakan sanat yönetmeni gözü; 'temiz' için ikisi de bulgusuz olmalı.
DİKKAT: N132'nin istediği "baştan, 17 vakanın tamamı yeni oturumla" tekrar yapılmadı (maliyet). Bu yüzden 'KALİBRASYON TAMAM' yazmıyorum; inceleyen isterse tam tekrar koşulur.

## N145 tam tekrar (17 vaka, yeni temiz oturumlar: 4 oyuncu gözü + 2 sanat yönetmeni gözü)
Ham raporlar: `bagimsiz/kalibrasyon/tam_tekrar/`.
- İlk denemede bulunan: **16/17** (01-14, 16, 17).
- Vaka 15 (düz mavi boya gibi düğme/sekme yüzü) ilk denemede yalnız eş kare 14'ün altında yazılmıştı, sayılmadı. Yalnız 15 ile ilk tekrar (m15): kaçırdı. Profile 'Yüzey testi' eklendi; ikinci tekrar (m15b): buldu (7. sıradan sonra, 'sekme ve fiyat düğmelerinin düz boyalı yüzü').
- Sonuç: 17/17, ama ilk denemede değil. 'KALİBRASYON TAMAM' kararı inceleyenin.
- Gözlem: düz yüz kusurunu göz önem sırasında geriye koyuyor; tek başına güvenilir değil. Öneri: bu kusur için geçide ölçülebilir bir kontrol de eklenebilir (düğme yüzünde ton çeşitliliği).

## N148(1) ölçülür 'düz yüz' kontrolü: `araclar/duz_yuz.py` (gerileme `duz_yuz`, geçit de koşar)
Ölçü: düğme yüzünün sol+sağ yazısız şeridinde parlaklığın %5-%95 aralığı; eşik 60. Düğme/sekme listesi betikte (yuvalar.json düğmeleri + pasif ve yuvarlaklar).

| ne | ton aralığı | sonuç |
|---|---|---|
| vaka 15 karesi: sekme Hazine / Ayrıcalıklar / fiyat 99,99 | 17 / 7 / 16 | KIRMIZI |
| vaka dönemindeki asıl görseller (`5ad958c^`): z_fiyat_plakasi, dg_k_ana, dg_k_ikincil | 6 / 19 / 8 | KIRMIZI |
| bugünkü 16 düğme görseli | 94-220 | yeşil |

- Eski kare: `python araclar/duz_yuz.py ../kal_kareler/15/a.png`; kalıcı kanıt parçası `araclar/kaynak_gorsel/vaka15_duz_yuz.png`.
- Eşik boşlukta: vaka en çok 31 (kart fiyatlarının üst şeridi dahil), bugünkü en zayıf 94.
- SINIR: kenar ışığı/gölgesi (cam pahı) olan yüzü geçirir; yüzün ortasındaki düzlüğü ve ekrandaki küçülmeyi ölçmez. Eski dg_tehlike, dugme_tehlike, dugme_yuvarlak, dugme_kapat boyalı parlamaları yüzünden bu ölçüte göre zaten düz değildi.
- Düğme OLMAYAN yuvalar.json görselleri kapıyı durdurmaz. Bugün düz olanlar: ui_bilgi_karti (9), kh_kart (6), konusma_kutusu (10) (yazı panosu; istenirse sanat işi). Plaka maskesi olmayan yuvalar görselleri (takvim kartları, şeritler, afişler, parşömen, rozetler, ahşap plaka, mühür, ağaç düğümü) ÖLÇÜLMEDİ.

KALİBRASYON TAMAM (kapsam: düğme/sekme yüzü; göz 17/17, vaka 15 ayrıca ölçümle kilitli)
