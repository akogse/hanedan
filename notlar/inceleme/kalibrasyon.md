# N132 kalibrasyon — YENİDEN AÇIK (N151)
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

## N151 YENİ VAKALAR (22 Ara) — kalibrasyon YENİDEN AÇIK (N151)
Önceki kapanış satırı N151 ile geçersizdir: göz ve geçit 'yazı yuvadan büyük / plakasız sayı' sınıfını yakalamıyordu. Kaynak kareler `notlar/inceleme/kullanici_gorsel/` 05, 14, 16 (2796x1290). Çıplak 1:1 kırpıklar (ipucu yazısı yok): `bagimsiz/kalibrasyon/n151/k1..k6`. Eşlik eden ham özet: `bagimsiz/kalibrasyon/n151/raporlar.md`.
NOT: görevdeki '22' plakası (sol büyü ikonunun altı) 05/14/16 karelerinde GÖRÜNMÜYOR (ikon altında plaka yok); bu vaka eklenemedi, '22' görünen kare verilirse k7 olarak eklenir.

| no | kare/kırpık | beklenen bulgu | oyuncu gözü 1. tur | sanat yön. 1. tur | oyuncu 2. tur | sanat 2. tur |
|---|---|---|---|---|---|---|
| k1 | 05 üst çubuk (k1_ust_cubuk) | '27', '99.999', '0 / 11' rakamı mavi iç yuvadan büyük, üst-alt-yan kenara değiyor | buldu | buldu | - | - |
| k2 | 14 '11 DALGA' (k2_dalga_hap) | Hap yazısı iç yuvayı dolduruyor, kenara değiyor | KAÇIRDI (yalnız 'önizlemeye biniyor') | KAÇIRDI (yalnız 'büyük/ağır') | buldu | buldu |
| k3 | 14 takviye fiyatı (k3_takviye_fiyat) | Fiyat plakasında ikon+rakam sıkışık/bitişik | buldu | buldu | - | - |
| k4 | 14 'İzle' (k4_izle) | 'İzle' plakada kesik/taşıyor, plaka içi dengesiz | KAÇIRDI (yalnız renk/simge farkı) | KAÇIRDI (yalnız 'ortalı değil') | buldu | buldu |
| k5 | 14 '1.000.010', '20 Mn' (k5_plakasiz_sayi) | Plakasız, havada duran sayı | buldu | KAÇIRDI (yalnız 'farklı font') | - | buldu |
| k6 | 16 kule kartı kapat (k6_kapat_dugmesi) | Kapat düğmesi çerçeve köşesine biniyor | buldu | buldu | - | - |

İlk deneme: oyuncu gözü 4/6, sanat yönetmeni 3/6; iki göz birlikte 4/6 (k2 ve k4'ü ikisi de kaçırdı). 'Temiz' için ikisi de bulgusuz olmalı kuralıyla ilk deneme BAŞARISIZ.
Neden kaçtı: k2/k4 'bu plaka çirkin/üstüne biniyor/ortalı değil' diye genel okundu; yazının İÇ YUVAYA oranı (harf yüksekliği %, yan boşluk %) ölçülmedi, 'kesik/kenara değiyor' sınıfı ayrı madde olarak yoktu. k5'te sanat gözü yalnız yazı tipine baktı, plakanın varlığını sormadı (profilde 'plakasız sayı' sorusu yoktu). Oyuncu gözü bunu 'havada yüzen yazı' (P2) ile yakaladı.
Düzeltme: profile 'Yüzey/yuva testi — yazı yuvası' satırı eklendi (a: yazı yuvadan büyük mü, b: yuva içi boşluk/dengesiz mi, c: plakasız sayı).
Tekrar (profil güncel, yeni temiz bağlam, tüm 3 kare): oyuncu 6/6, sanat 6/6 (k2, k4 ve k5 dahil).
Gözlem: tekrar 'ilk deneme' sayılmaz; 2. denemede kusurları buldular ama aynı turda diğer kusurlarla birlikte çok yüksek sayıda (oyuncu 19+14+16, sanat 55 madde) bulgu üretti, k2/k4 sınırda ölçümler (%71) olarak yazıldı. Geçide ölçülebilir kontrol (yazı/yuva oranı, plakasız sayı) hâlâ gerekli: N151-(1) yuvalar.json kapsamı.
Karar: kalibrasyon YENİDEN AÇIK; geçit bu sınıfı ölçene ve göz yeni karelerde ilk denemede bulana kadar kapanmaz.

## N177/N178 (22 Ara): yakınlaştırma uçları vakası (kalibrasyon vakası k8, açık)
Kullanıcı (TestFlight 10.4): uzaklaşınca kenarlarda 'ızgara ızgara, yukarıdan aşağı çizgiler, buğulu, düşük kalite'. Göz turu bulmadı: tur ekran listesi savaşı YALNIZ varsayılan kamerada (z=açılış) çekiyordu; pinch ile ulaşılan en uzak/en yakın durum hiçbir ekran listesinde yoktu (kalite_gecidi SAVAS durumları kamerayı hiç oynatmaz). Varsayılan karede şerit 246 px ve koyu olduğundan 'kenar karartması' gibi okunuyor, gözün 'kusur' demesi için ipucu yok. Düzeltme: göz profiline 'Yakınlaştırma uçları' maddesi eklendi (`notlar/kullanici_goz_profili.md`). ÖNERİ: göz turu ekran listesine her ekran sınıfı (932x430, 844x390, 16:9, 4:3) için savaşta en uzak + en yakın durum karesi eklensin (`araclar/zoom_olcum.py --kare` üretir); bunlar için ayrı kalibrasyon vakası (aynalı şerit karesi, k8) tur 1'de ilk denemede bulunana kadar kapanış yok. Ölçülebilir karşılık: gerileme `t_zoom_uclari`, `harita_disi_dikissiz`.

