# DESTAN TASARIMI — Hanedan Kuşatması'nı oynanabilir ve unutulmaz kılmak
(inceleyen + kullanıcı fikirleri, oyun tasarımı düşünürlerinden sentez — 21 Ara)

## 0. Dayandığımız düşünceler (kısa)
- Sid Meier: "Oyun, ilginç seçimler dizisidir." → Her ferman, her geri dönen rakip oyuncuya YENİ bir karar sorusu sormalı, sadece sayıları büyütmemeli.
- Raph Koster (Theory of Fun): eğlence = örüntüyü öğrenmek; örüntü bitince sıkılma gelir. → Aynı haritayı farklı kuralla oynatmak (fermanlar) yeni örüntü verir, yeni sanat gerektirmez.
- Jesse Schell'in "deneyim" merceği: önce oyuncunun ne HİSSETMESİNİ istediğimizi yaz, sonra mekaniği seç. Hedef his: "Benim hanedanım, benim düşmanım, benim destanım."
- Hades (Supergiant): hikâye TEKRARLA açılır, kimse zorla dinlemez; ölmek/tekrar oynamak ödüllendirilir.
- Shadow of Mordor: kişisel düşman en güçlü hafıza yaratır. DİKKAT: Warner Bros'un 'Nemesis' sistemi ABD'de patentli (2021). Biz prosedürel düşman hiyerarşisi KURMUYORUZ; elle yazılmış, sınırlı sayıda 'yemin eden düşman' anlatısı yapıyoruz. Yayından önce bu kısmı bir hukukçuya gösterelim (inceleyen hukukçu değil).
- Kingdom Rush: mobil TD'de zirve; kahramanların kişiliği tek cümlelik replikle verilir, savaş hiç durmaz.
- Darkest Dungeon: anlatıcının sesi, sıradan anı destana çevirir. → Vakayiname bizim anlatıcımız.
- Celeste / Hades 'God Mode': zorluk ve hikâye yoğunluğunu oyuncu seçer, yargılanmaz.
- Film hafızası (kullanıcının fikri): Helm's Deep "şafağa kadar dayan", 300 "dar geçit", Game of Thrones "Uzun Gece", Gladyatör "intikam yemini". Oyuncu bu duyguları zaten taşıyor; biz tetikliyoruz.

## 1. İki yol, tek oyun (hikâye sever / oyun sever)
İlk açılışta soru SORULMAZ (N140-12): oyuncu oyunu görmeden buna cevap veremez. Her hikâye sahnesinde "geç" düğmesi, Ayarlar'da bir anahtar:
- DESTAN: kamp ateşi sohbetleri, vakayiname cümleleri uzun, düşman yeminleri sahnelenir.
- SAVAŞ: aynı içerik kısa; sahneler tek dokunuşla geçer, vakayiname tek satır. Hiçbir oynanış ödülü kaçırılmaz.
Kural: hikâye SAVAŞIN İÇİNE girmez (en fazla 1 replik balonu), ETRAFINDA yaşar.

## 2. Vakayiname (zaten tasarlandı: vakayiname.md) — omurga
Aşağıdaki her sistem sonucunu vakayinameye yazar. Oyuncunun kendi tarihi = geri dönme sebebi.

## 3. Yazılmış rakip (N140-1)
- Adı ve döneceği bölümler senaryoda ÖNCEDEN bellidir: Goblin Şefi Grask (4'te kaçar, 8'de döner), Garrik (16 → 20), Iskar (20 → 24).
- Dönüşü oyuncunun ona ne yaptığına bağlı değildir; repliği, yarası, dayanıklılığı yazarın koyduğu sabit değerlerdir (oyun.js: RAKIP, KIN_DIRENC).
- Seçim sorusu yine doğar (Meier): boss'un SABİT dayanıklılığı brifingde repliğiyle önceden söylenir.
- Oyuncunun eylemlerinden ad alan, hatırlayan ya da değişen düşman YOKTUR ("ezeli düşman" kaldırıldı).
- İleride: rakip başına yazılmış giriş repliği, önceden çizilmiş görünüm farkı, vakayinamede yazılmış son sayfa (bkz. yeminli_dusman.md).

### Hukuki not (21 Ara, N140-1)
US10926179B2 (Warner Bros, "Nemesis"; öngörülen bitiş 2036) oyuncuyla düşman arasındaki etkileşime göre düşman özelliklerinin değiştirilip gösterilmesini kapsıyor
görünüyor; "hiyerarşi kurmuyoruz" savunması tek başına yetmeyebilir. Kullanıcının kalıcı kararı: hukuki risk yok, özgün olsun. Bu yüzden düşmanın adı, dönüşü,
görünümü ve direnci oyuncu geçmişinden TÜRETİLMEZ; hepsi oyunla gelen sabit veridir. Yeni bir düşman özelliği eklerken aynı sınama: "bunu oyuncunun yaptığı bir şey mi belirliyor?"
Evetse eklenmez. (Bu not hukukçu görüşü değildir.)

## 4. Fermanlar (tekrar oynanabilirlik, yeni harita çizmeden)
Bitmiş her bölümün 'Fermanlar' sekmesi: aynı harita, tek kural değişikliği, ayrı mühür.
Örnekler: Kızıl Ay (düşman hızlı, altın 2x) · Kahramansız Gece · Yarı Menzil · Tek Kule Türü · Sis (yol görünmez) · Şafağa Kadar Dayan.
Kararlar (N140): ödül yalnız mühür (hazine/elmas yok, enflasyon yok); ferman bölüm geçilince açılır.
Her ferman bir film/efsane duygusunu çağırır; adı onu söyler.

## 5. Şafağa Kadar Dayan (Helm's Deep anı)
Özel bölümler: sayaç yok, gökyüzü gece→şafak aydınlanır (arka plan görselinin 4-5 aşaması — asset), son dalgada atlı takviye sahneye girer.
Müzik şafakla birlikte açılır. Tek seferlik, unutulmaz an; her bölgenin finalinde 1 tane.

## 6. Kamp Ateşi (hikâye sevenin evi)
Bölümler arası isteğe bağlı ekran: kahramanlar ateş başında. Son savaşa göre değişen 2-3 replik
(Sarya son savaşta parladıysa övülür, kale kıl payı kurtulduysa Thorgar homurdanır). Hades'teki gibi tekrar oynadıkça yeni sohbet açılır.
Mevcut TTS hattıyla seslendirilir (ElevenLabs, kahraman sesleri hazır).

## 7. Öncelik ve sıra (inceleyenin önerisi)
1) Vakayiname (omurga, kodu Kol D'de başladı) 2) Fermanlar (en ucuz, en çok tekrar oynanış) 3) Yazılmış rakip 4) Şafak bölümleri 5) Kamp Ateşi 6) İlk açılış sorusu (Kamp Ateşi gelince anlamlı).
Kapalı test verisi (Kol C analitiği) hangi sistemin ne kadar işe yaradığını gösterecek; sırayı veriye göre güncelleriz.

## 8. Görsel / ses ihtiyacı (paket olarak istenecek, kod çizimi yok)
Yazılmış rakip görünüm farkları + kaçış pozları, ferman mühürleri (6), şafak gökyüzü aşamaları, takviye süvari animasyonu, kamp ateşi sahnesi (arka plan + kahraman oturuş pozları), ilk açılış parşömeni. Sesler: şafak müziği, kamp ateşi ambiyansı, rakip replikleri (TTS).

## 9. Kullanıcı notu (21 Ara 18:45): hikâye hem SÖZLÜ hem YAZILI
Her seslendirilen replik yazılı da görünür (altyazı, her zaman açık seçeneği); her yazılı sahne isteğe bağlı seslendirilir. Ses kapalı oynayan (otobüste, gece) hiçbir hikâyeyi kaçırmaz.

## 10. Ek öneriler (inceleyen)
- HANEDAN ARMASI: ilk açılışta oyuncu kendi armasını seçer (kalkan şekli + hayvan + renk; hazır parçalı görseller). Arma sancaklarda, kale kapısında, vakayiname mühründe, paylaşılan sayfalarda görünür. En ucuz 'bu benim hanedanım' hissi.
- YAŞAYAN KALE: kampanya ilerledikçe kale görsel olarak değişir — kıl payı kurtulduğu savaşın yarası surda kalır, kazanılan zaferler burçlara sancak ekler, bölge sonlarında yeni sur katı. Harita/menüde oyuncunun kalesi onun geçmişini gösterir (aşamalı görseller, kod çizimi yok).
- GÜNÜN KUŞATMASI: her gün herkese aynı ferman+harita; tek deneme hakkı, sıralama tablosu. Yeni içerik gerektirmez (fermanları kullanır), her gün geri dönme sebebi verir. Sunucu gerektirir → kapalı test sonrası karar.

## 11. GELİR MODELİ (kullanıcıyla konuşuldu, 21 Ara 18:50) — ilke: para ZAMAN kazandırır, SIRALAMA satın almaz
- SEFER SANCAĞI / Campaign Banner (sezon kartı, ~30 gün, ücretsiz + ücretli şerit): ana gelir motoru. Oynayarak açılır; ücretli şerit hız + kozmetik (arma, kale görünümü, sancak) verir.
- HANEDAN ÜYELİĞİ (aylık abonelik): reklamsız, günlük elmas, çift sandık. Düzenli gelir.
- BAŞLANGIÇ PAKETİ: ilk 3 günde tek seferlik, çok uygun; ilk ödemeyi yaptırmak sonrakileri 5-10 kat kolaylaştırır.
- ÖDÜLLÜ REKLAM yalnızca oyuncunun seçtiği yerde (2x ödül, ikinci şans); zorla reklam YOK.
- REKABET: Günün Kuşatması + haftalık 30 kişilik ligler (Bronz/Gümüş/Altın/Taht), Game Center / Play Games sıralamaları. Lig savaşlarında seviyeler EŞİTLENİR — beceri konuşur.
- Asıl çarpan kullanıcı sayısı ve tutundurma: paylaşılabilir vakayiname sayfaları, mağaza öne çıkarma (Apple el emeği sanatı ve adil modeli ödüllendirir), çok dil (TR/EN + sonra DE/RU/PT-BR/ES), kapalı test verisiyle ilk 10 dakikanın cilası.

## 12. BÜYÜYEN GELİR PLANI (kullanıcı: tüm modeller plana; gelir her ay büyümeli, reklam gideri de var)
### Ekonomi kuralı: LTV > CPI
Reklam harcaması ancak bir oyuncunun ömür boyu getirisi (LTV) onu kazanma maliyetinden (CPI) büyükse büyütür. Kapalı test + analitik (Kol C) ilk iş bunu ölçer: D1/D7/D30 tutunma, ödeme oranı, ARPDAU. Reklama ancak LTV/CPI > 1,3 olunca, küçük bütçeyle ve ölçerek açılırız; Türkiye'de CPI düşük olduğu için ilk testler burada.
### Tüm modeller (sıra = açılış sırası)
1. Başlangıç Paketi (ilk 72 saat) 2. Ödüllü reklam (oyuncu seçer) 3. Sefer Sancağı (sezon kartı) 4. Hanedan Üyeliği (abonelik) 5. Kozmetik mağaza (arma, kale, sancak, kule görünümleri) 6. Lig ödülleri ve Taht ligi kozmetikleri 7. Zamanlı etkinlikler (Kızıl Ay haftası vb., etkinliğe özel sancak şeridi).
### Sefer Sancağı vitrini — 'alma ihtiyacı' hissi, karanlık desen OLMADAN
- İki şerit yan yana: sol 'Emek Yolu' (parşömen), sağ 'Altın Yol' (altın varak, cam altında, kilitli ama TAM görünür ve canlı — ödüller hafif parlar/hareket eder). Kullanıcı ne alacağını net görür.
- Sezonun zirve ödülü en üstte büyük vitrin: animasyonlu kahraman görünümü / efsanevi kale (sezonun yüzü, her sezon yeni). Mağaza ve haritada da görünür ki başka oyuncuların görünümünü görüp istesin.
- 'Şimdiye kadar kazanacakların': oyuncu ilerledikçe Altın Yol'da 'açılmayı bekleyen 7 ödül' sayacı; satın alınca hepsi geriye dönük açılır (güçlü ama dürüst).
- Her ödülün altında tek cümlelik hikâye açıklaması (ör. 'Kuzey Kapısı'nı tutan muhafızların sancağı') — ürüne değil hikâyeye para verilir.
- YASAK: sahte geri sayım, kafa karıştıran çift para birimi, 'son şans' baskısı, şans kutusu (gerekirse olasılıklar açıkça yazılır — mağaza kuralı).
### Görsel ihtiyacı (paket olarak istenecek): Sefer Sancağı ekranı iki şerit çerçevesi, kilit camı, her sezon zirve ödül görseli + animasyon, 30 kademe ödül ikonları, abonelik rozeti, başlangıç paketi kartı.

## 13. SIRALAMALAR + GÜNLÜK TEKLİFLER + EK GELİR/BÜYÜME YÖNTEMLERİ (kullanıcı, 21 Ara 18:57)
### Üç katmanlı sıralama (Game Center / Play Games tabloları + oyun içi görünüm)
- GÜNLÜK: Günün Kuşatması puanı (herkese aynı harita+ferman, seviyeler eşit). Ödül: küçük, her gün (elmas, sandık). Kısa vadeli 'bugün de gir' sebebi.
- HAFTALIK: 30 kişilik lig grubu (Bronz→Gümüş→Altın→Taht), ilk 5 yükselir, son 5 düşer. Ödül: lig sandığı + lig sancağı.
- AYLIK: 'Hanedan Şanı' — ay boyunca toplanan mühür/ferman/lig puanı. İlk %1 'Ayın Hanedanı' unvanı: armanın üstünde bir ay görünür (kozmetik, satılamaz — tek gerçek prestij).
- Hepsinde arkadaş sekmesi: 'arkadaşların arasında kaçıncısın' (asıl rekabet tanıdıklar arasında yaşanır).
### Günlük cazip teklifler
- Mağazada her gün 1 ÜCRETSİZ hediye (mağazaya girme alışkanlığı), yanında 2 indirimli teklif.
- Kişiselleştirilmiş: oyuncunun eksiğine göre (kule malzemesi azsa malzeme paketi). Analitikten beslenir.
- Fiyatlar dürüst: üstü çizili 'eski fiyat' yalnızca gerçekten o fiyata satılmışsa (mağaza ve tüketici kuralı).
### Ek yöntemler (inceleyen önerileri)
- HANEDAN HAZİNESİ (kumbara): oynadıkça hazineye elmas birikir, görünür şekilde dolar; bir kerelik ödemeyle kırılır. Kanıtlanmış ve adil — emeği parayla 'serbest bırakır'.
- İTTİFAKLAR (lonca): 20-30 kişilik hanedan ittifakı; haftalık ORTAK BOSS (herkesin hasarı tek can barından düşer), ittifak sohbeti, yardım isteği. En güçlü tutundurma motoru — insanlar arkadaşlarını bırakmaz. Sunucu/üçüncü taraf altyapı gerekir → kapalı test sonrası.
- DAVET ÖDÜLÜ: arkadaşını getirene ve gelene ödül; reklam maliyetini (CPI) doğrudan düşürür.
- YEREL ETKİNLİKLER: gerçek takvime bağlı sınırlı etkinlikler (Yılbaşı kuşatması, Hıdırellez baharı, Cadılar ayı); sezon şeridi + özel kozmetik. Ülkeye göre farklı takvim.
- SEZONUN KAHRAMANI: her sezon yeni kahraman; ücretsiz şeritte sezon sonunda emekle kazanılır, ücretlide ilk gün. Zaman satılır, güç değil (ligde seviyeler eşit).
- YARATICI KODLARI: YouTuber/yayıncılara özel kod; kullanan oyuncu küçük ödül alır, yayıncıya gelir payı. Türkiye'de ucuz ve etkili büyüme.
