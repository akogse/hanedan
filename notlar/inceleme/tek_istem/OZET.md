# TEK İSTEM ÖZET TABLO (N289, 3 kolun kartları + G_hedef n277 + E gerçek durumu; G_max = TEK ÖLÇÜ: taban >=%97, gerçek ayak, n289_kale_sinir.py)

Avlu ihtiyacı (kol B formülü): G = 0,9 x G_hedef; ayak izi 0,90G x derinlik 0,33G. Eşik G_max < 0,9 G_hedef. 34 harita.

# N298/N299/N300 GÜNCELLEME (kol A)
KÖPRÜ AYAĞI (kol C n298/koprü_ayagi.md hükümleri): SORUNLU stage10_tam, stage1_donus, stage12_donus; HAFİF stage2_tam, 4_donus, 1_tam, 5_tam, 2_donus, 11_tam, 15_tam, 16_tam; TEMİZ 3_tam, 4_tam, 10_donus, 6_tam, 6_donus.
- ÜRETİME GİRENLER (istemde 'BRIDGE FOOT TRANSITION' + turuncu F çerçeve): h10t (SORUNLU), h11t, h15t (HAFİF), h10d (TEMİZ ama avlu genişlediği için madde yine var), birlesik-2'nin 5 haritası (h14t, h15d, h4d, h13t, h13d: tarama dışı, madde var).
- ÜRETİME GİRMEYEN, DÜZELTME GEREKTİREN (ayrı liste, 'yeni üretim gerekir mi' notu): h1d (stage1_donus, SORUNLU: kale yola değmiyor, parlak mavi ışık izi havada) ve h12d (stage12_donus, SORUNLU: boyalı yol kalenin arkasına gidiyor, 66 birim boşluk; zaten YENİ RESİM BEKLİYOR kapsamında, kroki ile çözülür). h1d için avlu/yuva işi yok: köprü ayağı tek başına bir resim üretimi gerektirir = YENİ ÜRETİM (kullanıcıya sorulacak; harita başına TEK istem kuralı: h1d'nin başka düzeltmesi çıkarsa aynı isteme). HAFİF olup üretime girmeyenler (h2t, h4d*, h1t, h5t, h2d, h16t): görsel kusur küçük, üretim şartı değil; kullanıcı isterse toplu 'köprü ayağı' üretimi.
  (*h4d birlesik-2'de zaten üretimde.)
N299 HAYALET: avlu-4 işaretli resimde kol C hayaleti (yarı saydam) + mavi çerçeve (hayalet ayak izi + köprü uçları zarfı + 6 px pay) + turuncu F; kol C kilidi 4/4 'ayak izi %100 örtüşme, taşma 0'. h13t/h13d: G_sabit yok (G=300 bile sığmıyor): istem 'G700 standardı' kalır; kendi değerlendirmem: hayalet G700 ile avlu ~+211/+83 dünya birimi genişletilir, kale ancak avlu sığdığı kadar oynar (oyunda kaleG = min(G_sabit, G_max)); önce konum düzeltmesi (kol C) bu ZIP'in dışı. h15d G=300 geçersiz (kale sağ kenara dayalı, avlu ~250 birim sola gerek): birlesik-2 h15d avlu işi 'G sola 250' olarak revize edilmeli (bekliyor).
N300b h10t: yuva 1 (S dönemeci üst kıvrım okçu) KALDIRILIR (n300/h10t_tasima.json); yeşil yuva 9'u alevliye yaklaştırma: geçerli en yakın yer yalnız ~50 dünya birimi (27 resim px) ve silinen plakayla çakışıyor, ZIP'e konmadı (inceleyen karar).

# N296 GÜNCELLEME (KULLANICI KARARI: h10t B GÜZEL -> AVLU GENİŞLETME YAPILACAK)
h10t, h11t, h15t, h10d artık 'yalnız avlu' DEĞİL: ÜRETİM listesinde (E_avlu-4.zip; 4 ayrı resim). Toplam ChatGPT üretimi: 9 (ilk) + 6 (ikinci) + 4 (avlu) = 19.
Her istem: yeni sur + kapı + avlu zemini kalenin boyuna göre (0,90G x 0,33G, G = G_hedef: h10t 815, h11t 1030, h15t 960, h10d 940); KALE ÇİZDİRİLMEZ (sprite), avlu zemini BOŞ (FORBIDDEN'da). Girdi E'li onaylı resim (3:2, 1536x1024). h10t B referansı ZIP'te; dört haritanın da B (_AB mavi çerçeveli) referansı ZIP'te (2_referans_B.jpg); istemde YOL BAĞLANTISI maddesi var (kapı yol ucundan uzaklaşıyor: h10t 85, h11t 160, h15t 150 birim; yol çizdirilmez, köprü/merdivenle bağlanır). h02t: avlu genişletme YOK, kart 'TEMİZ' (A: G666, sıcak ışık kalır; kullanıcı teyidi bekleniyor).

# N294 GÜNCELLEME (kullanıcı: grup 5'ten HİÇBİRİ üretilmedi)
h15d, h04d, h13t, h13d (E_grup5/6'dan) artık İLK ÜRETİM: ikinci üretim listesinden çıktı. h99 ve kızılay E ZIP'leri de kullanıcıda, üretilmedi.

## ÜRETİM SAYILARI (N294)
| grup | haritalar | sayı |
|---|---|---|
| BİRLEŞİK TEK İSTEM ZIP, İLK üretim | h03d, h07t, h07d, h09t, h14t, h15d, h04d, h13t, h13d | 9 |
| İKİNCİ ÜRETİM (E üretilmiş + yuva düzeltmesi: kullanıcıya sorulacak) | h03t, h05t, h06t, h06d, h12d, h16t | 6 |
| YALNIZ AVLU/kale boyu (ZIP'lenmez, kullanıcı kararı bekler) | h02t (temiz), h04t (opsiyonel), h10t, h11t, h15t, h10d | 4 (h02t/h04t opsiyonel) |
| KOD-YALNIZ / E ZIP kullanıcıda | h99, kızılay | 2 |
| TEMİZ | h01t, h02t, h01d, h02d | 4 |
| YENİ RESİM BEKLİYOR | h08t, h12t, h05d, h08d, h09d, h11d, h14d, h16d | 8 |
Toplam zorunlu ChatGPT üretimi: 9 (ilk) + 6 (ikinci) = 15; yalnız-avlu 4 (h10t, h11t, h15t, h10d) kullanıcı kabul ederse 19. 'Kale avluya göre küçük kalsın' seçeneğinde 15.

## E (kenar genişletme) GERÇEK DURUM (ESKİ tablo; N294: grup 5/6 hiç üretilmedi)
| durum | haritalar |
|---|---|
| E ÜRETİLDİ ve TABLO'ya BAĞLI | h01t h02t h03t h04t h05t h06t (grup 1-2), h10t h11t (grup 3), h15t h16t h10d h12d (grup 4), h01d h02d h06d |
| E ZIP'i KULLANICIDA, resim dönmedi (bağlı değil) | h15d, h04d, h99, kızılay (E_grup5); h13t, h13d (E_grup6) |
| E ZIP hazır, kullanıcıya VERİLMEDİ | h03d (E_h03d.zip) |
| E yok, düzeltmeyle aynı istemde (ZIP verilmedi) | h07t, h07d, h09t, h14t |
| YENİ RESİM BEKLİYOR | h08t, h12t, h05d, h08d, h09d, h11d, h14d, h16d |

(Kol C kartları: 3d/4d/7d/15d/13d düzeltildi; kol B kartlarında h10t/h11t/h15t/h16t 'ZIP hazır, kullanıcıya verilmedi' yazıyor ama bunlar ÜRETİLDİ ve BAĞLI: kol B güncellemeli.)

## Kategoriler (34 harita)
| kategori | haritalar | sayı |
|---|---|---|
| TEMİZ, hiçbir şey gerekmez | h01t, h02t (yuva karar inceleyende; avlu artık G_max 685 = G_hedef 685), h01d, h02d | 4 |
| KOD-YALNIZ | h99, kızılay (kol C: yan şerit seritYok bayrağıyla çözüldü, yan şerit seritYok ile çözüldü ama h99 için ÜST BANT >=45 dünya br dikey E gerekir (n289/h99_dikey_E.md: 1050x450'de plaka HUD'a taşıyor) -> h99 E hakkı GEREKİR; kızılay için yan şerit E'si kol B kartında; kızılay seritYok ile çözülebilirse E düşer: inceleyen karar) | 2 |
| YENİ RESİM BEKLİYOR | h08t, h12t, h05d, h08d, h09d, h11d, h14d, h16d | 8 |
| BİRLEŞİK TEK İSTEM, E HENÜZ YOK (İLK üretim) | h03d (yuva+E), h07d (yuva+E), h07t (yuva+E), h09t (yuva+E), h14t (yuva+E) | 5 |
| YUVA/AVLU DÜZELTMESİ, E zaten üretilmiş/yolda (İKİNCİ ÜRETİM) | h03t (yuva+avlu küçük), h05t (yuva+avlu), h06t (yuva+avlu), h06d (yuva+avlu), h12d (yuva), h16t (yuva+zemin), h04d (yuva, E yolda), h15d (yuva, E yolda), h10t, h11t, h15t, h10d, h13t, h13d (bu 6: YALNIZ avlu/konum), h04t (yuva TEMİZ, avlu küçük 0,88: opsiyonel) | 15 |

## TOPLAM ChatGPT ÜRETİMİ
- İLK üretim (düzeltme + E tek istemde): 5.
- İKİNCİ ÜRETİM sayılan (aynı resim ikinci kez, kullanıcıya SORULACAK): 14 zorunlu (h03t h05t h06t h06d h12d h16t h04d h15d h10t h11t h15t h10d h13t h13d) + opsiyonel h02t = 15. Bunlardan h04d/h15d/h13t/h13d için E sonucu gelmeden düzeltme istenirse aynı resim iki kez olmasın diye E ZIP'i yoldayken beklenmeli veya E ZIP'i iptal edilip birleşik verilmeli: inceleyen karar.
- Toplam = 5 + 14 = 19 (h02t dahil 20). Yeni resim bekleyen 8 haritada resmin kendisi üretim (sayıya dahil değil); gelince N280 + E + avlu ayrıca değerlendirilir.

## Yalnız KALE BÜYÜKLÜĞÜ için avlu genişletme (yeni üretim yaratanlar)
h04t, h10t, h11t, h13t, h15t, h10d, h13d: yuva düzeltmesi YOK; yalnız avlu/konum için ikinci üretim isteniyor. 'Kale avluya göre biraz küçük kalsın' seçeneğinde bu 7 üretim ORTADAN KALKAR (zorunlu 14 -> 8; toplam 19 -> 13). Beklenen G (= TEK ÖLÇÜ G_max, G_hedef parantezde): h04t 665 (760, oran 0,88), h10t 730 (815, 0,90 sınırda), h11t 920 (1030, 0,89 sınırda), h15t 705 (960, 0,73), h10d 842 (940, 0,90 sınırda), h13t 645 / h13d 635 (G_hedef yok: konum sorunu).
Birleşiklerde avlu ek üretim yaratmaz: h03t 645 (860), h05t 585 (1195), h06t 650 (930), h06d 630 (975).
G_hedef'e oranı >=0,9 olanlar (genişletme GEREKMEZ): h02t 1,00 (685), h09t 0,96, h04d 1,03, h07t/h07d 1,4, h15d 2,3, h14t 1,6, h02d 2,2.
h13t/h13d: G_hedef yok (G=300 bile sığmıyor): önce kale/avlu KONUMU düzeltilmeli; 'küçük kalsın' ile çözülmez.

## Not
N289: h09t ve h13t/h13d avlu poligonları düzeltildi; G_max artık TEK ÖLÇÜ (kol C kuralı, `araclar/n289_kale_sinir.py`; TABLO bağlı 5 haritada kol C kale_g.json; eski ölçü `kale_sinir.kaleMax_eski`). Serbest ankrajlı haritalarda (özellikle h13t/h13d 635/645) on sur kutusu avluya sayıldığı için değer iyimser olabilir: kol C ile göz kontrolü.
