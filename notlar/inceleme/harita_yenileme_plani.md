# Harita yenileme planı (N197/N200/N201: 32 harita; durum sütunu)

`python -X utf8 -E araclar/harita_yenileme_durum.py` = nabız satırı; `--yaz` bu tabloyu üretir. Durum: `notlar/inceleme/harita_yenileme_durum.json` (elle: onay/resim/baglama/video/bitti); kroki paketi (ihlalsiz `olcum.json`) varsa otomatik `kroki`. Aşamalar: yok < kroki < onay < resim < baglama < video < bitti.

Sıra ve gün (N197/N201): bölüm 1-4 haritaları önce (s1, s2, s3 tam; s1, s2, s3, s4 dönüş; s4 tam), sonra kalan dönüşler (mevcut G8 ihlali çok olan önce), sonra kalan ilk ziyaretler; günde ≤5 resim (kullanıcının ChatGPT kotası); kroki her zaman ≥1 gün önde, resim onaylanınca video aynı gün. Gün sütunu = en erken resim günü (22.12 başlangıç).

Mevcut G8 = ESKİ resimli haritanın `harita_g8.py` ihlal sayısı (anlık görüntü `harita_yenileme_g8_anlik.json`; kategori: giris=G8a, uzunluk/kavis/kesisme/dugum/alan/avlu=G8b, yuva=G8c). Yeni krokiler (`paket11/s<N>_<tur>`) G8 + yapılabilirlik 8 madde + G8e (dönüş) ihlalsiz ölçülür. Canlı video: yalnız ilk ziyaretlerde var (eski sahne; yeni resim bağlanınca kalkar). Hikâye taslağı: metin kolu g9 (`araclar/hikaye_dolgu.json`, anahtar = 2 x harita), inceleyen onayı bekler.

**harita yenileme %13.5 | kroki 21 onay 1 resim 1 baglama 0 video 0 bitti 0 yok 9 | 32 harita**

| sıra | gün | harita | bölüm | tür | yer (ekran adı) | mevcut G8 ihlal | canlı video | hikâye taslağı | G8g (yol-kale ≥60 px) | durum |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.12 | s1_tam | 1 | tam | Sınır Karakolu | 6 (giris 1, uzunluk 1, kavis 1, alan 1, avlu 1, yuva 1) | var (eski) | g9 taslak (onay bekliyor) | 85.4 px OK | **onay** |
| 2 | 22.12 | s1_donus | 3, 4 | donus | Gözcü Tepesi Harabesi | 2 (giris 1, kavis 1) | yok | g9 taslak (onay bekliyor) | 85.4 px OK | **kroki** |
| 3 | 22.12 | s2_tam | 2 | tam | Yanık Değirmen | 9 (giris 1, uzunluk 1, kavis 1, alan 1, avlu 1, yuva 4) | var (eski) | g9 taslak (onay bekliyor) | 91.0 px OK | **kroki** |
| 4 | 22.12 | s2_donus | 3, 4 | donus | Taşkın Çayırı | 6 (giris 1, uzunluk 1, kavis 1, alan 1, avlu 1, yuva 1) | yok | g9 taslak (onay bekliyor) | 91.0 px OK | **kroki** |
| 5 | 22.12 | s3_tam | 5 | tam | Kuzgun Geçidi | 6 (giris 2, uzunluk 1, kavis 1, kesisme 1, yuva 1) | var (eski) | g9 taslak (onay bekliyor) | 88.6 px OK | **kroki** |
| 6 | 23.12 | s3_donus | 7, 8 | donus | Donmuş Geçit | 6 (giris 2, uzunluk 1, kavis 1, kesisme 1, yuva 1) | yok | g9 taslak (onay bekliyor) | 88.6 px OK | **kroki** |
| 7 | 23.12 | s4_tam | 6 | tam | Taş Köprü | 8 (giris 2, uzunluk 1, kavis 1, kesisme 1, yuva 3) | var (eski) | g9 taslak (onay bekliyor) | 78.9 px OK | **kroki** |
| 8 | 23.12 | s4_donus | 7, 8 | donus | Yıkık Su Kemeri | 10 (giris 2, uzunluk 1, kavis 1, alan 1, avlu 1, yuva 4) | yok | g9 taslak (onay bekliyor) | 78.8 px OK | **kroki** |
| 9 | 23.12 | s15_donus | 31 | donus | Kraliyet Bahçeleri | 15 (giris 2, uzunluk 1, kavis 1, kesisme 2, alan 1, avlu 1, yuva 7) | yok | g9 taslak (onay bekliyor) | 85.2 px OK | **kroki** |
| 10 | 23.12 | s16_donus | 32 | donus | Kemik Ormanı | 15 (giris 2, uzunluk 1, kavis 1, avlu 1, yuva 10) | yok | g9 taslak (onay bekliyor) | 87.5 px OK | **kroki** |
| 11 | 24.12 | s10_donus | 19, 20 | donus | Devlerin Vadisi | 14 (giris 2, uzunluk 1, kavis 1, kesisme 1, alan 1, avlu 1, yuva 7) | yok | g9 taslak (onay bekliyor) | 84.9 px OK | **kroki** |
| 12 | 24.12 | s13_donus | 27, 28 | donus | Demirciler Kasabası | 12 (giris 1, uzunluk 1, kavis 1, avlu 1, yuva 8) | yok | g9 taslak (onay bekliyor) | 86.8 px OK | **kroki** |
| 13 | 24.12 | s5_donus | 11, 12 | donus | Şimşek Sırtı | 11 (giris 1, uzunluk 1, kavis 1, yuva 8) | yok | g9 taslak (onay bekliyor) | 62.2 px OK | **yok** |
| 14 | 24.12 | s8_donus | 16 | donus | Kızıl Pençe Limanı | 11 (giris 2, uzunluk 1, kavis 1, kesisme 2, alan 1, avlu 1, yuva 3) | yok | yok | - | **yok** |
| 15 | 24.12 | s14_donus | 27, 28 | donus | Kristal Uçurumlar | 11 (giris 3, uzunluk 1, kavis 1, kesisme 3, alan 1, avlu 1, yuva 1) | yok | yok | 87.3 px OK | **yok** |
| 16 | 25.12 | s6_donus | 11, 12 | donus | Buzlu Sazlık | 10 (giris 2, uzunluk 1, kavis 1, alan 1, yuva 5) | yok | yok | 84.1 px OK | **yok** |
| 17 | 25.12 | s7_donus | 15 | donus | Kervan Mezarlığı | 9 (giris 2, uzunluk 1, kavis 1, kesisme 1, yuva 4) | yok | yok | 89.8 px OK | **kroki** |
| 18 | 25.12 | s9_donus | 19, 20 | donus | Lav Yarığı | 9 (giris 1, uzunluk 1, kavis 1, alan 1, avlu 1, yuva 4) | yok | yok | 39.7 px IHLAL | **yok** |
| 19 | 25.12 | s11_donus | 23, 24 | donus | Çanlı Manastır | 8 (giris 1, uzunluk 1, kavis 1, alan 1, yuva 4) | yok | yok | - | **yok** |
| 20 | 25.12 | s12_donus | 23, 24 | donus | Kuşatma Hendekleri | 6 (giris 2, uzunluk 1, kavis 1, kesisme 1, yuva 1) | yok | yok | 71.1 px OK | **resim** |
| 21 | 26.12 | s12_tam | 22 | tam | Kuzey Kalesi’nin Düşüşü | 19 (giris 3, uzunluk 1, kavis 1, kesisme 6, alan 1, avlu 1, yuva 6) | var (eski) | yok | 71.1 px OK | **kroki** |
| 22 | 26.12 | s14_tam | 26 | tam | Element Mabedi | 15 (giris 3, uzunluk 1, kavis 1, kesisme 2, alan 1, avlu 1, yuva 6) | var (eski) | yok | 87.3 px OK | **kroki** |
| 23 | 26.12 | s8_tam | 14 | tam | Kızıl Pençe Kalesi | 13 (giris 2, uzunluk 1, kavis 1, kesisme 1, alan 1, avlu 1, yuva 6) | var (eski) | yok | - | **yok** |
| 24 | 26.12 | s6_tam | 10 | tam | Sisli Bataklık | 12 (giris 2, uzunluk 1, kavis 1, kesisme 2, alan 1, avlu 1, yuva 4) | var (eski) | yok | 84.1 px OK | **kroki** |
| 25 | 26.12 | s16_tam | 30 | tam | Kemik Taht | 12 (giris 2, uzunluk 1, kavis 1, alan 1, avlu 1, yuva 6) | var (eski) | g9 taslak (onay bekliyor) | 87.5 px OK | **kroki** |
| 26 | 27.12 | s7_tam | 13 | tam | Yağmacı Kampı | 11 (giris 2, uzunluk 1, kavis 1, alan 1, avlu 1, yuva 5) | var (eski) | yok | 90.0 px OK | **yok** |
| 27 | 27.12 | s15_tam | 29 | tam | Kuzey Kalesi’ni Geri Al | 10 (giris 2, uzunluk 1, kavis 1, avlu 1, yuva 5) | var (eski) | g9 taslak (onay bekliyor) | 85.2 px OK | **kroki** |
| 28 | 27.12 | s5_tam | 9 | tam | Fırtına Tepesi | 9 (giris 1, uzunluk 1, kavis 1, yuva 6) | var (eski) | g9 taslak (onay bekliyor) | 62.2 px OK | **kroki** |
| 29 | 27.12 | s10_tam | 18 | tam | Taş Bekçiler | 9 (giris 2, uzunluk 1, kavis 1, alan 1, avlu 1, yuva 3) | var (eski) | g9 taslak (onay bekliyor) | 84.9 px OK | **kroki** |
| 30 | 27.12 | s13_tam | 25 | tam | Koç ve Kalkan | 9 (giris 1, uzunluk 1, kavis 1, yuva 6) | var (eski) | g9 taslak (onay bekliyor) | 86.8 px OK | **kroki** |
| 31 | 28.12 | s9_tam | 17 | tam | Kül Yağmuru | 8 (giris 1, uzunluk 1, kavis 1, alan 1, avlu 1, yuva 3) | var (eski) | yok | 39.7 px IHLAL | **kroki** |
| 32 | 28.12 | s11_tam | 21 | tam | Fısıltılar Mezarlığı | 5 (giris 1, kavis 1, yuva 3) | var (eski) | yok | - | **yok** |

Notlar: s12 dönüş = N195 denemesi (canlıya DEĞİL, onaysız). Bölüm 3/4 ve seçimli dönüşler (aynı harita iki bölüm) için yol_<bölüm>.json/yuva_<bölüm>.json ayrı yazılır. Yeni dönüş krokileri G8e (tam yolundan yeni kol/değişmiş güzergâh ≥%25) ve dönüşe özel yuva (`s<N>_donus_yuva.json`) içerir.
