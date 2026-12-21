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
