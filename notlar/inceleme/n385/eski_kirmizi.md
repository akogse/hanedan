# N385: main'deki eski kırmızılar

Taban: origin/main 5d8e7e3b. Sayım kayıtlı tam koşudan (35 bulgu / 322 kontrol). Bölüm numaraları kalın sahiplikte: 7/19/23/28 bulutta, 20/21/24/26/30 n376-kapi'de; o TABLO girdilerine dokunulmadı.

## t_kapi_yol (18 bulgu = 9 bölüm x normal + Kızılay)

Sahne okuması: TABLO'daki F noktası (kırmızı halka) ve yol çizgileri, tarayıcısız, resmin üstüne çizilip bakıldı. Oyun içi ekran görüntüsü değil.
Ölçülen şey F'nin yolun sondan ikinci denetim noktasına kadarki kısmına uzaklığı.

| bölüm (tablo) | ölçü | resimde görülen | sınıf | yapılan |
|---|---|---|---|---|
| 9 (stage5_tam) | 25,6 | yol köprünün ön korkuluğunun altından geçip F'ye korkuluğun ARDINDAN giriyor | gerçek kusur | main'de düzeltilmedi (aşağıya bak) |
| 17 (stage9_tam) | 25,4 | yol ön babanın içine giriyor, F babanın üstünde | gerçek kusur | aynı |
| 31 (stage15_donus) | 24,9 | yol ön babaya/korkuluğa giriyor, F babanın üstünde | gerçek kusur | aynı |
| 13 (stage7_tam) | 25,4 | F köprü merdiveninin dibinde, boyalı yol oraya varıyor; fark yalnız son parçanın boyu | kural ihlali, gözle önemsiz | aynı |
| 15 (stage7_donus) | 24,6 | 13 ile aynı | kural ihlali, gözle önemsiz | aynı |
| 7 (stage3_donus) | 12,2 | F köprü döşemesinde, yol oraya varıyor | sınırda (tavan 12) | bulutta, dokunulmadı |
| 24 (stage12_donus) | 66,0 | çizimim bu haritada güvenilir değil (parçalı doku); bakılmadı | sınıflandırılmadı | n376-kapi |
| 26 (stage14_tam) | 29,4 | boyalı yol köprüye varıyor, denetim noktası kısa kalıyor | kural ihlali | n376-kapi |
| 30 (stage16_tam) | 23,3 | F çevresinde köprü boyalı değil (düz döşeme) | gerçek kusur olabilir; oyunda bakılmadı | n376-kapi |

9/13/15/17/31 neden düzeltilmedi: origin/n376-kapi (a7a9cfca) ve origin/n368-birlestirme (948f4e0d) bu beş haritayı (7 dahil) yeni yerleşimle değiştiriyor
(takim.acik = 1, F bambaşka yerde). O birleşince bu kontrol bu haritaları takım kilidine bırakıyor (n325_kilit.py / n325_takim_test.js).
main'deki eski yerleşimi düzeltmek atılacak iş ve birleşmede çakışma olurdu. Kontrol ve tavan değiştirilmedi, main'de kırmızı kalır.

## Diğer 17 bulgu

| kontrol (bulgu) | sınıf | kanıt | yapılan |
|---|---|---|---|
| tablo_alan_ex_veri (2: stage11_donus, stage16_donus) | bayat araç | harita_genislet.tablolar() 34 girdinin 8'ini okuyor, sonraki girdinin ex'ini öncekine yazıyordu | ayrıştırıcı düzeltildi. **Arkasından 22 yeni bulgu çıkıyor, KARAR GEREKİYOR (aşağıda)** |
| ara_zemin_durumu_guncel (1) | bayat veri (aynı ayrıştırıcı) | 34 tabloyla yeniden üretildi: 38 -> 22 tablo:sınıf | ara_zemin_durumu.json yenilendi. www paketi kapısı hâlâ kapalı (22 > 0) |
| genis_resim_serit_yok (3) | bayat model | oyundaki N292 kilidi (z0 >= W / G.w) serit_olc.py modelinde yoktu | modele eklendi; kilit satırı silinince bulgu geri geliyor (denendi) |
| t3b_boru_yeri (1) | bayat imza | N336'da boruYeri yeniden yazıldı | yeni hali sınayan imzalar (yuva/kule/kapı engeli, örtü puanı, updateGates kullanımı). Statik; davranış sınanmaz |
| envanter_eksilmez (2) | bilerek değiştirme | stage1_tam videosu ve maskesi _genis haliyle değişti (5ea0a2a3) | halef eşlemesi: halef envanterden düşerse yine kırmızı |
| gerileme_listesi_tam (4) | gerçek kayıt eksiği | gerileme.md'de 4 satır yoktu | satırlar eklendi |
| zemin_kucultme_sinirli (1: stage12_donus) | gerçek kusur (yuva 0-1 < 238 birim) | veri | n376-kapi (bölüm 24), dokunulmadı |
| harita_denetim (1) | araç hatası + altında gerçek soru | parçalı doku yüzünden çöküyordu; geniş tuvalde de yanlış alanı ölçüyordu | araç düzeltildi, ölçüm yenilendi. **Mandal aşılıyor, KARAR GEREKİYOR (aşağıda)** |
| t_zoom_uclari (1) | bayat araç | zoom_olcum parçalı dokuyu görmüyordu (None); ayrıca düz ara zemini eski katmanda (-1100) arıyordu, oyunda -1103 | ikisi düzeltildi, koşuda yeşil. Yeşil olması ara zemin OLMADIĞI anlamına gelmiyor (stage14_donus'ta var; onu ara_zemin_durumu.json izliyor) |
| t_alan_ex (1: bölüm 24) | bayat formül | test N260 B+ ve N292 kilidini bilmiyordu | test formülü setupCamera'nın bağımsız aynası yapıldı, tolerans aynı (0,002); koşuda yeşil |

## İnceleyene yazılacaklar (eşik gevşetmek gerekiyor, yapılmadı)

1. tablo_alan_ex_veri: kontrol görsel genişliği = (sw + 2ex) x 2 istiyor. 22 haritada genişlik x 1,6 (ör. 3924 / 2452,5; 3072 / 1920).
   Oyun resmi G.w x G.h'ye gerdiği için yerleşim kaymaz; fark doku netliği (doku <= 4096 sınırı ya da kaynak resim boyu). 1,6'yı kabul etmek mi,
   yoksa bu resimleri 2x'e (parçalı) yeniden bağlamak mı? İddia değiştirilmedi, 22 satır kırmızı.
2. harita_denetim mandalı (22 Ara ayarı; resimlerin çoğu sonradan değişti): ayna 2 > 1, dokusuz 16 > 6, yapistirma 26 > 10;
   plaka 34 = 34; sertlik 1 < 4, yol_sonu 12 < 20, kenar 8 < 19. Artanların gerçek görsel kusur mu, eski kalibrasyonun yeni resme uymaması mı
   olduğuna tek tek BAKILMADI. `--mandal --yeniden` çalıştırılmadı; kontrol kırmızı kalır.
