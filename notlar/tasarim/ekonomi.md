# Ekonomi tablosu (ANAYASA G3, T22)

Kapsam: oyundaki her kaynağın girişi, çıkışı ve 7/30(/90) günlük benzetimi; enflasyon ve çıkmaz (softlock) incelemesi.
Kod KAYNAK: `kaynak/oyun.js` (satır numaraları 22 Ara 2026 itibarıyla), `kaynak/gelir.js`, `kaynak/ekonomi_sezon.js`, `kaynak/fermanlar.js`.
Benzetim: `araclar/ekonomi_benzetim.py` (günlük adımlı, beklenen değer, rastgelelik yok; `python araclar/ekonomi_benzetim.py [--json dosya]`).
KURAL: bu belge ve betik oyun kodunu, `TABLO.zor` ve kayıt biçimini DEĞİŞTİRMEZ. Denge değişiklikleri §5'te yalnız ÖNERİDİR.

KARAR (çalışan): benzetim oyuncu davranışını tahmin eder; bu yüzden sayılar "kesin" değil "sıra büyüklüğü ve yön"dür. Oyun içi sabitler koddan alındı (doğru), oyuncu davranışı parametre olarak betiğin başında (varsayım). Neden: gerçek oyuncu verisi (kapalı test) yok; betik veri gelince yalnız PROFIL tablosu değiştirilerek yeniden koşulur.

## 1. Kaynaklar: giriş / çıkış tablosu

Kalıcı (kayıttaki) kaynaklar: **hazine** (`treasure`), **elmas** (`diamonds`), **Taç Puanı** (türetilir), **rün**, **demir tozu** (`toz`), **ganimet** (çanta), **emanet**, **kahraman XP**, **takviye stoku** (`tkStok`), **mühür** (iki ayrı şey, bkz. 1.8). Yalnız savaşta yaşayan: **altın**.

### 1.1 Hazine (`treasure`, TR "Krallık Hazinesi")
| | miktar | koşul | kod |
|---|---|---|---|
| GİRİŞ bölüm yıldızı | s = 20 + round(2,5·bölüm); 1★ s, 2★ 0,8·s, 3★ 1,2·s (yeni yıldız başına; 3★ ilk zafer toplamı 3·s: b1 66, b8 120, b16 180, b32 300) | her yeni yıldız seviyesinde bir kez | `fi` 25823, 27609 |
| GİRİŞ tekrar zaferi | 6 + bölüm (b1 7 … b32 38) | yeni yıldız yoksa her zafer | `gi` 25840 |
| GİRİŞ yenilgi | 0,6·s·(geçilen dalga/toplam) | günlük ve sonsuzda yok | 27621 |
| GİRİŞ meydan okuma | 60 + 8·bölüm (toplam 6.144) | 3★ sonrası bir kez, başarılınca | `meydanOdul` 14998 |
| GİRİŞ günün savaşı / haftalık / akın | 40 / 150 / 30 | günde 1 / haftada 1 / 4 saatlik dilimde 1 (`AKIN_SAAT=4`) | 27655-27664 |
| GİRİŞ takvim | 200, 400 (7 günlük döngüde) | her giriş günü | `TAKVIM` 15007 |
| GİRİŞ ganimet eritme | 40·(kalite+1)·seviye (+ toz) | isteğe bağlı | `ganimetEritDeger` 15353 |
| GİRİŞ reklam: zafer ödülü katlama | ×2 (ilk seferde ×3) | oyuncu izlerse | `REKLAM.ganimetKat/ilkKatlamaKat` 28035-28048, 28098 |
| GİRİŞ IAP: Başlangıç Paketi | 1.000 | tek sefer | `MAGAZA.baslangic` 28001 |
| ÇIKIŞ emanet bronz kademe | 400 (8 emanet) | isteğe bağlı | `KADEME_BEDEL` 14980 |
| ÇIKIŞ kahraman eğitimi | 40 hazine = 50 XP (20. seviyeye ≈ 51.000 XP ≈ 41.000 hazine / kahraman) | isteğe bağlı | 18475, `Ne` 11791 |
| ÇIKIŞ ganimet geliştirme | 80·(kalite+1)·1,35^(sv-1), en çok 10. seviye (toz indirimi) | isteğe bağlı | `ganimetBedel` 15318 |
| ÇIKIŞ takviye | Hazine Sandığı 120, Sur Taşı 150 (günlük biri haberciyle bedava) | brifingte seçime bağlı | `TAKVIYE` 15010, 18030 |
| Sınır | taban 0 (negatif olamaz: tüm harcama yolları `< bedel` denetler, 18241, 18478, 18741, 18030) | | T22 |

### 1.2 Elmas (`diamonds`)
| | miktar | koşul | kod |
|---|---|---|---|
| GİRİŞ boss ilk zafer | 100 (8, 12, 16, 20, 24, 32) | bir kez | `ELMAS.bossIlk` 27636 |
| GİRİŞ 4★ / 5★ | 40 / 100 (32 bölüm × 2 = 4.480) | zor modlarda | `fi` 25830 |
| GİRİŞ başarım | 100 × 20 = 2.000 (+1 Taç Puanı) | bir kez | `basarimKontrol` 15087 |
| GİRİŞ unvan | 150 × 9 = 1.350 | güç eşiği: 2k, 4k, 7k, 10k, 14k, 19k, 25k, 32k, 40k | `UNVAN` 4496, 18416 |
| GİRİŞ günün savaşı / haftalık / akın | 50 / 150 / 20 | yukarıdaki gibi | `ELMAS` 28021 |
| GİRİŞ takvim | 40, 300 (döngüde 340) | her giriş günü | `TAKVIM` |
| GİRİŞ Kızıl Ay (3. Çağ girişi) | 500 + rün | bir kez | 27625 |
| GİRİŞ haberci sandığı (reklam) | 20-40 (ilk 3 sandık günde çift), her 10. sandık 150 | **günde 5 sandık, HERKES için aynı** (N171; Habercisiz Krallık yalnız reklam izlemeyi atlar, sınırı artırmaz: N141) | `REKLAM.gunSandikSinir`, `sandikDoldu`, `sandikKazan` |
| GİRİŞ IAP | Başlangıç 1.500 (₺99,99 / $2,99), p1 600 ($4,99), p2 1.400 ($9,99), p3 3.200 ($19,99), p4 7.000 ($39,99), Habercisiz 1.000 ($6,99), Hanedan Üyeliği 300 + 30 gün × 150 ($4,99) | | `MAGAZA` 28001 |
| ÇIKIŞ kahraman yıldızı | 800 / 2.000 / 4.500 / 9.000 (kahraman başına 16.300, dört kahraman 65.200) | isteğe bağlı | `YILDIZ_BEDEL` 15173 |
| ÇIKIŞ emanet gümüş / altın kademe | 600 / 1.500 (8 emanet: 16.800) | | `KADEME_BEDEL` |
| ÇIKIŞ 3. emanet yuvası | 800 | bir kez | `YUVA3_BEDEL` 14983 |
| ÇIKIŞ ganimet özellik ekle / yenile | 60·(k+1) / 30·(k+1); sv 6-9 geliştirmede 20·(k+1)·(sv-5) | | 15343-15350, 15320 |
| ÇIKIŞ rün birleştirme | 25·sv (yalnız sv ≥ 4; altı bedava) | | `runBirlesBedel` 15447 |
| ÇIKIŞ yetenek ağacı sıfırlama / taç sıfırlama | 100 / 200 (ilk taç sıfırlama bedava) | isteğe bağlı | 18526, 16028 |
| ÇIKIŞ takviye bombası, ikinci şans | 60, 200 (ikinci şansın reklam alternatifi var) | | 15012, 25728 |
| Sınır | taban 0, tüm yollar denetli | | T22 |

Elmas sepeti (satın alınabilir, bitkin): ≈ 65.200 + 16.800 + 800 = **82.800 elmas** (+ rün, özellik, sıfırlama gibi küçük kalemler).

### 1.3 Taç Puanı (türetilen, harcanır)
GİRİŞ: toplanan yıldız + zorluk rozetleri (`bt` 7921) + meydan başarısı sayısı + başarım sayısı + sonsuz rozeti + en çok 10 günlük savaş. ÇIKIŞ: Taç Ağacı basamakları (n. basamak n puan; ilk sıfırlama bedava). Satın alınamaz, harcama sınırı toplamı aşamaz (`tacPuan() - tacHarcanan() < l+1` denetimi 16016).

### 1.4 Rün
GİRİŞ: zaferde %40 (sv 1), boss ilk zaferi kesin (sv 2), Kızıl Ay 1 adet sv 5 (27625). ÇIKIŞ: aynı tür ve seviyeden 3 rün birleşir; sv ≥ 4 için elmas (1.2). Rünler "harcanmaz", yuvaya takılır.

### 1.5 Ganimet ve demir tozu
GİRİŞ ganimet: boss bölümü her zafer, diğerleri %40 (`ganimetDus` 15285); ilk ganimet garantili. Demir tozu yalnız ganimet eritmekle (10·(k+1)² + 5·(sv-1)); ÇIKIŞ: ganimet geliştirmede hazine bedelinin en çok dörtte biri yerine geçer. Kalıcı ham kaynak değil, çıktısı sınırlı.

### 1.6 Kahraman XP ve Krallık Gücü
GİRİŞ: savaşta öldürülen düşman xp'si ve eğitim (1.1). Seviye üst sınırı 20 (`Ne`), bunun üstünde XP boşa gider (eğitim düğmesi hazineyi yine harcar: bkz. §3 bulgu 4). Krallık Gücü yıldız, rün, ustalık, emanet ve ganimetten türetilir; kaynak değil.

### 1.7 Altın (yalnız savaş içi)
GİRİŞ: düşman öldürme, Krallık Madeni, Hazine Sandığı takviyesi (+150). ÇIKIŞ: kule kurma/yükseltme (`kuleBedel`; Thorgar %10 ucuz). Savaş bitince sıfırlanır; kalıcı ekonomiyle bağı yalnız `ist("altin")` sayacıdır (başarım "zengin" 20.000). İlk savaş altını: 260 (ölçüldü, bkz. `notlar/tasarim/ilk10dk.md`).

### 1.8 "Mühür" (iki ayrı kavram: terim sözlüğünde ayrılmalı, H3)
- **Hanedan Üyeliği** (EN Dynasty Membership; eski ad "Aylık Mühür" kaldırıldı, ürün kimliği muhur kod adı olarak kalır) = abonelik ürünü (300 elmas + günlük 150 × 30 gün; `MAGAZA.muhur`, `muhurAktif` 28010).
- **Ferman mührü** = Fermanlar'ın tek ödülü (bölüm × ferman başına 1-3 yıldız; hazine/elmas YOK; `kaynak/fermanlar.js`, OYUNCUYA KAPALI).
- (Sezon "Sefer Sancağı" kademe ödülü hazine/elmas/kozmetik verir; `EkonomiSezon.ACIK=false`, kapalı.)
Bu iki ad aynı kelimeyi taşıdığı için "mühür" kullanıcı metinlerinde çakışabilir; öneri §5-7.

### 1.9 Takviye stoku (`tkStok`) ve emanet
Takviye: takvim 2., 4., 6. gün verir (sandık/sur/bomba), haberciyle günde biri bedava. Emanet: bölümün ilk zaferinde düşer (b9, 12, 13, 16, 20, 24, 28, 32); yuva sayısı 1-2 (+800 elmasla 3. yuva).

## 2. Benzetim

### 2.1 Yöntem ve profiller (VARSAYIM)
Günlük adım; bir oyun gününde yeni bölüm, tekrar savaşları, takvim, günün savaşı, akın, haftalık, meydan, 4/5★, başarım, unvan, (varsa) reklam sandığı ve katlama gelir; harcama sırası: hazine → emanet bronz (400) sonra eğitim; elmas → dilek listesinden karşılanabilen EN UCUZ kalem (kahraman yıldızları, emanet gümüş/altın, 3. yuva).
| profil | oynadığı gün | yeni bölüm / gün | yıldız | tekrar savaşı | akın / gün | reklam sandığı / gün | zor mod 4-5★ |
|---|---|---|---|---|---|---|---|
| yeni başlayan | 5/7 | 0,8 | 2★ | 1 (%40 yenilir) | 0 | 2 | yok |
| orta | 6/7 | 1,6 | 3★ | 3 (%15 yenilir) | 2 | 5 | 0,25/gün |
| uzman | 7/7 | 3,0 | 3★ | 6 (%5 yenilir) | 4 | 12 | 1/gün (5. günden) |
Senaryolar: (a) reklamsız, satın almasız; (b) reklamlı (sandık + zafer katlama); (c) reklam + satın alma (yeni: Başlangıç; orta: Başlangıç + Mühür + p1; uzman: Başlangıç + Mühür + Habercisiz + p3).
Başarım/unvan gelişi profile bağlı sabit oranla modellenmiştir (kod bunları oyun gücü ve olaylara bağlar; kapalı testten kalibre edilmeli). Kahramanların açılış bölümü (4, 8, 12) varsayımdır.

### 2.2 Sonuçlar (betik çıktısı; hazine/elmas = kümülatif kazanç)
| profil | senaryo | gün | bölüm | hazine kazanç | elmas kazanç | elmas harcama | elmas bakiye | ilk elmas alımı (gün) | en uzun alımsız aralık (gün) |
|---|---|---|---|---|---|---|---|---|---|
| yeni | reklamsız | 7 | 4 | 870 | 100 | 0 | 100 | yok | 7 |
| yeni | reklamsız | 30 | 17 | 4.055 | 2.590 | 2.000 | 590 | 15 | 15 |
| yeni | reklamsız | 90 | 32 | 12.296 | 6.920 | 6.400 | 520 | 15 | 15 |
| yeni | reklamlı | 7 | 4 | 953 | 790 | 0 | 790 | yok | 7 |
| yeni | reklamlı | 30 | 17 | 4.652 | 5.590 | 4.800 | 790 | 8 | 8 |
| yeni | reklam+satın alma | 30 | 17 | 5.652 | 7.090 | 6.400 | 690 | 8 | 8 |
| orta | reklamsız | 7 | 9 | 2.503 | 727 | 600 | 128 | 6 | 6 |
| orta | reklamsız | 30 | 32 | 15.701 | 5.997 | 5.600 | 398 | 6 | 6 |
| orta | reklamsız | 90 | 32 | 31.042 | 14.767 | 13.300 | 1.468 | 6 | 12 |
| orta | reklamlı | 7 | 9 | 3.131 | 2.527 | 2.200 | 328 | 3 | 3 |
| orta | reklamlı | 30 | 32 | 20.263 | 13.797 | 13.300 | 498 | 3 | 4 |
| orta | reklam+satın alma | 30 | 32 | 21.263 | 20.397 | 19.300 | 1.098 | 3 | 3 |
| uzman | reklamsız | 7 | 21 | 8.287 | 2.560 | 2.400 | 160 | 3 | 3 |
| uzman | reklamsız | 30 | 32 | 25.139 | 11.280 | 10.300 | 980 | 3 | 4 |
| uzman | reklamsız | 90 | 32 | 54.675 | 25.770 | 24.800 | 970 | 3 | 9 |
| uzman | reklamlı | 7 | 21 | 10.142 | 6.640 | 6.200 | 440 | 2 | 2 |
| uzman | reklamlı | 30 | 32 | 30.886 | 28.920 | 28.800 | 120 | 2 | 2 |
| uzman | reklamlı | 90 | 32 | 66.920 | 78.690 | 73.800 | 4.890 | 2 | 11 |
| uzman | reklam+satın alma | 30 | 32 | 31.886 | 39.270 | 37.800 | 1.470 | 2 | 4 |
| uzman | reklam+satın alma | 90 | 32 | 67.920 | 89.190 | 82.800 | 6.390 | 2 | 12 |
(Tam çıktı: betiği çalıştırın; sütunlar `hazine bakiye`, `kuru gün` de verilir.)

30 günde ana elmas kaynakları (uzman, reklamlı): haberci sandığı **17.640** (toplamın %61'i), başarım 1.800, 4-5★ 1.750, günün savaşı 1.500, takvim 1.360, unvan 1.350, akın 2.320, boss 600. Reklamsız aynı oyuncu: kaynakların toplamı 11.280 (akın 2.320 en büyük kalem).
30 günde ana hazine kaynakları (uzman): bölüm ilk zafer 5.880, tekrar 5.615, meydan 5.530, akın 3.480, takvim 2.600.

## 3. Bulgular

1. **ENFLASYON YOK; asıl risk TERSİ: DOYUM.** Elmas sepeti 82.800 elmas ve hazine eğitimi ≈ 164.000. Reklamsız oyuncu elmas sepetini 90 günde ⅓'ünü (orta 14,8k, uzman 25,8k) bitirir; reklam+satın alma yapan uzman 90 günde TÜM elmas sepetini bitirir (harcama 82.800, bakiye 6.390 ve birikmeye başlar). Ondan sonra elmasla alınacak bir şey kalmaz ("hiçbir şey alamıyorum"un ters yüzü: "alacak bir şey kalmadı"). Kozmetik ve Sefer Sancağı (kapalı) elmas çıkış kalemleri olarak planlanmalı; 3. Çağ (`comingSoon`) bunu kısmen çözer.
2. **[N171: ÇÖZÜLDÜ, bkz. §7]** Reklam sandığı elmasın asıl kaynağıdır ve günlük sınırı YOKTU (`sandikKazan`: yalnız "Habercisiz Krallık"ta günde 20; reklamlı oyuncuda 20'den sonra 10-20 elmas, sınır yok). Bir oyuncu 12 sandık/gün ile ayda ≈17.600 elmas toplar = p1 paketinin ($4,99 / 600 elmas) yaklaşık 29 katı, yani ≈ $146 değerinde elmas. Bu, elmas satışını (IAP) sönümler ve ödüllü reklam ilkesini ("oyuncunun seçtiği yerde") zorlar. Öneri §5-1.
3. **Yeni başlayan ilk iki haftada elmasla hiçbir şey alamaz** (reklamsız: 7 günde 100 elmas, ilk alım 15. gün; en ucuz kalem 600-800). Hazinede hep alınacak bir şey var (eğitim 40, bronz kademe 400), yani tam "hiçbir şey alamıyorum" günü YOK (kuru gün = 0 her profilde), ama elmas tarafında ilk haftada hedef görünmez. Öneri §5-2.
4. **Hazine tekrar savaşından çok az gelir (6 + bölüm = 7-38)** ve bir bölümün ilk 3★ hazinesi (66-300) takvimin tek günlük hazinesine (200-400) yakın. Yeni oyuncu için en değerli hazine kaynağı takvim (30 günde 2.000 = bölüm hazinesinin 1,5 katı). Tekrar savaşı oynamak hazine açısından neredeyse anlamsız; oynama sebebi XP, rün/ganimet ve günlük/akın ödülleridir. Öneri §5-3.
5. **Eğitim düğmesi seviye 20'de de hazine harcar:** `Ne(xp)` 20'de durur ama düğme tıklaması (18477-18479) seviyeyi denetlemiyor (yalnız hazine yeterli mi diye bakar). Hazine XP'ye gider, oyuncu zarar görür ("boşa harcama"). Kod incelemesi; cihazda doğrulanmadı. Öneri §5-4.
6. **ÇIKMAZ (softlock) taraması (kod):** (a) bölüm kilidi yalnız önceki bölümü geçmek; 2. Çağ eşiği 30 yıldız (`Nt[1].starsRequired`) hazine/elmas istemez; (b) savaşa girmek hiçbir kaynağa bağlı değil; (c) takviye, ikinci şans, bomba isteğe bağlı ve reklam/bedava alternatifi var; (d) tüm harcama yolları `< bedel` denetler, taban 0 (denetim: `araclar/ekonomi_denetimi.py` parasız / az para / çok para ile her pencerede ardışık dokunur); (e) hazine veya elmas SIFIRKEN de her kaynak bir sonraki savaşla ya da günlük ödülle yeniden dolar. Çıkmaz YOK. Tek istisna riski: kayıt bozulması (T30 ayrı).
7. **"Hiçbir şey alamıyorum" noktası arayışı (benzetimde):** ölçüt: gün sonunda hazine < 40, elmas < en ucuz açık kalem ve o gün hiç alım yok. Sonuç: her profilde 0 gün (hazine eğitimi 40'tan başlar). Elmas tarafında alımsız aralık: yeni 15 gün (reklamsız), orta 6, uzman 3-4 (reklamsız); 90 günde uzun aralıklar 9-15 güne çıkar (pahalı kalemler: yıldız 4.500-9.000). Kullanıcı açısından "uzun kuru dönem" sayılabilecek eşik > 7 gün; orta ve yeni için 30-90. günlerde bu eşiği aşıyoruz.
8. **Takvim jetonları benzetimde değer 0 sayıldı:** takvim 2., 4., 6. gün takviye jetonu verir (sandık, sur, bomba); bedelleri 120 / 150 hazine ve 60 elmas olduğundan bir döngüde ≈ 330 hazine + 60 elmas eşdeğeri; katkı küçük, kalemler tabloya dahil değil.
9. **Mühür adı iki farklı ürün/ödül için kullanılıyor** (abonelik ve Ferman ödülü); oyuncu "mühür aldım"da hangisini anlayacak? H3 terim sözlüğüne girmeli (§5-7).

## 4. Doğrulama ve sınırlar
- Sabitler koddan alındı; benzetim kodu çalıştırmaz, formülleri yeniden uygular. `fi`/`gi` değerleri elle örneklerle denetlendi (b1: 22+18+26 = 66; b32 1★ 100).
- Doğrulanmayan: başarım/unvan hızları (profil sabiti); kahraman açılış bölümleri; akın ve günlük savaşın hangi bölümde açıldığı (benzetimde 6 ve 3 varsayıldı); haberci reklamının gerçek doldurma oranı (benzetimde %100).
- Ölçülen (savaş betiği): ilk savaş başlangıç altını 260, ilk zafer 3 dalga (`ilk10dk.md`).

## 5. Öneriler (YALNIZ ÖNERİ; uygulanmadı, kullanıcı onayı beklenir)
1. [UYGULANDI N171: günde 5, herkes için; bkz. §7] Haberci sandığına günlük üst sınır koy (ör. günde en çok 6, ardışık sandıklar arasında 15 dk); "Habercisiz" 20'lik sınırı ona göre ayarlanır. Gerekçe: bulgu 2.
2. Yeni oyuncuya ilk 7 günde hissedilir elmas hedefi: (a) takvim 1. gün ödülü 200 hazine yerine 50 elmas + 150 hazine, ya da (b) 1. boss öncesi ilk elmas harcama kalemi (≈100-300 elmas fiyatlı bir şey: ör. ucuz rün birleştirme ya da emanet kademesi). Gerekçe: bulgu 3.
3. Tekrar savaşı hazinesini 6+b yerine ≈ 0,5·s (b8 → 20, b32 → 50; bugün 14 ve 38) ya da "günün ilk 3 tekrarı" bonusu. Etkisi `gi()` ile `araclar/ekonomi_benzetim.py` içinde denenebilir. Gerekçe: bulgu 4. (Etkisi benzetim parametresiyle denenebilir.)
4. Seviye 20'de eğitim düğmesini pasifleştir (kod işi; ayrı görev): bulgu 5.
5. Elmas çıkış kalemleri: kozmetik mağaza (N143) ve Sefer Sancağı elmas fiyatlarını (`Kozmetik` FIYAT 300-7000) açılış sırasına koy; yıldız 4-5 için ara kademe ekle (ör. 800/2.000/4.500/9.000 arası yarım basamak) ki 4.500-9.000 elmaslık boşluk uzamasın (bulgu 7).
6. Kapalı testte ölçülecekler (benzetimi kalibre eder): oyuncu başına günlük savaş sayısı, günlük reklam sandığı sayısı, 7. ve 30. gün hazine/elmas bakiyesi, ilk elmas harcama günü, başarım/unvan zamanları.
7. Terim (KARARLANDI, N173): abonelik "Hanedan Üyeliği", "Mühür" yalnız Ferman ödül birimi (bkz. H3, `araclar/terimler.json`).

## 6. Yeniden üretim
```
python araclar/ekonomi_benzetim.py --json notlar/inceleme/gecit/ekonomi_benzetim.json
```
(Çıktı kararlıdır; profil tablosu `PROFIL`, satın alma `SATIN`, sabitler dosya başında.)

## 7. N171: haberci sandığı günlük sınırı (UYGULANDI)

KARAR (çalışan): günlük haberci sandığı sınırı = **5, herkes için aynı** (`REKLAM.gunSandikSinir`). Habercisiz Krallık yalnız reklam izlemeyi atlar, sınırı artırmaz (N141). Eski "yorgun" kademesi (20. sandıktan sonra 10-20 elmas) sınır 5 iken ulaşılamaz olduğu için kaldırıldı. Sayaç `reklam.gunSandik` (kayıtta zaten vardı, `reklamKayit()` her gün sıfırlar); YENİ kayıt alanı gerekmedi. Sınıra varınca sandık soluklaşır, adı "Bugünlük bitti", altyazısı "Yarın tekrar", dokunuş aynı metni toast eder (TR/EN).
Neden 5: günün ilk 3 sandığı çift elmas verir, 5 = 3 çift + 2 normal; 10. sandık (150 elmas) iki günde bir gelir. Orta profilin zaten günde 5 sandık açtığı varsayıldığından onu hiç etkilemez; yalnız aşırı kullanımı keser.

Benzetim (`python araclar/ekonomi_benzetim.py --sinir N`; `--sinir 0` = sınırsız eski davranış; uzman profil, reklamlı; sandık = haberci sandığından gelen elmas):
| günlük sınır | 7 gün sandık / toplam elmas | 30 gün sandık | 30 gün p1 (600 elmas) eşdeğeri | 90 gün elmas kazancı (reklam+satın alma) | 90 gün harcama (sepet 82.800) |
|---|---|---|---|---|---|
| sınırsız (12/gün, eski) | 4.080 / 10.340 | 17.640 | 29 | 89.190 | 82.800 (sepet BİTER, bakiye birikir) |
| 8 | 2.850 / 9.110 | 12.600 | 21 | 74.070 | 73.800 |
| 6 | 2.340 / 8.600 | 10.080 | 17 | 66.510 | 64.800 |
| **5 (seçilen)** | 2.040 / 8.300 | **9.000** | **15** | 63.270 | **55.800 (sepetin %67'si)** |
| 4 | 1.680 / 7.940 | 7.560 | 13 | 58.950 | 55.800 |
| 3 | 1.440 / 7.700 | 6.210 | 10 | 54.900 | 46.800 |
Orta profil (günde 5 sandık): 5 ve üstü sınırda sonuç aynı (7 gün 1.800, 30 gün 7.800, 90 gün 23.400 sandık elmasları). Sınır 4 ve altı orta oyuncuyu da keser, bu yüzden seçilmedi.
Sonuç: aşırı kullanıcının ayda sandık elmasları 17.640 -> 9.000 (yarı yarıya; hâlâ 15 p1 ama günde 5 reklam izleyen biri için makul); sandık payı 30 günde %45 -> %29, 90 günde %59 -> %43; elmas sepeti 90 günde bitmiyor (doyum yavaşlıyor: uzman reklam+satın alma 90 günde sepetin %67'sini harcıyor, eskiden %100 ve fazlası birikiyordu). Ödüllü reklam hâlâ cazip: ilk 3 sandık çift (60-80), zafer katlama (x2, ilk sefer x3), ikinci şans ve takviye reklamları sınırdan etkilenmez.
Sınırın değeri sabit bir sayıdır: kapalı testte günlük sandık sayısı ölçülünce (§5-6) `REKLAM.gunSandikSinir` tek yerden değişir; testler (`araclar/habercisiz_testi.js`) sınırı koddan okur.

## 8. N171: bölüm 8 (sefer 8) ekonomi bakışı: altın ve dalga bütçesi
Sefer 8 Redclaw/Garrik DEĞİL: "düşen yer" bölümüdür (Goblin Şefi 4. dalgada kinli, Alfa Kurt 7. dalgada kaçar); Garrik yalnız 16. ve 20. bölümde. Bölüm altını/dalga bütçesi (başlangıç altını + dalgalardan gelen altın = oyuncunun o bölümde harcayabileceği toplam):
| bölüm | dalga | toplam düşman canı | toplam altın | can / altın | en yoğun dalga can/sn |
|---|---|---|---|---|---|
| 6 | 6 | 8.611 | 1.590 | 5,4 | 51 |
| 7 | 6 | 50.435 | 1.840 | 27,4 | 170 |
| 8 (eski, K=8,5) | 7 | 68.008 | 2.013 | 33,8 | 231 |
Altın akışı 6 -> 7 -> 8 neredeyse düz (1.590 / 1.840 / 2.013), düşman canı 6 / 50 / 68 bin: altın YETERSİZ değil, can/altın oranı 6. bölümden 7. bölüme 5 kat sıçrıyor (denge_k.json: K 1,0 -> 6,5 -> 8,5). Kök neden ve çözüm: `notlar/olcum.md` "N171 bölüm 8".
