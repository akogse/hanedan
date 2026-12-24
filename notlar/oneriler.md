# İyileştirme önerileri (çalışan) — uygulanmadı, inceleyenin değerlendirmesi için
Kaynak: 17 Aralık, N89 ekran kontrolleri (bilgisayarda headless Chrome; iPhone'da bakılmadı).

## Görsel / ses / animasyon gerektirenler (sonraki paket)
- ÖNERİ (çalışan, 11:40): 1. bölüm kahraman öğreticisi | şu an: altın boncuk izi buğday tarlasında zor seçiliyor | öneri: koyu kenarlıklı ya da hafif ışıyan boncuk görseli | tür: görsel | etki: orta
- ÖNERİ (çalışan, 11:40): harita rehberi vurgusu | şu an: dört köşe karartılmış haritada ince kalıyor | öneri: vurgunun arkasına yumuşak ışık görseli | tür: görsel | etki: düşük

## Kod / akış
- ÖNERİ (çalışan, 11:40): brifing takviyeleri | şu an: dört dik kart 932x430'da küçük, ad ve etki yazısı okunması zor | öneri: tablo resmini biraz küçültüp kartlara ve yazıya yer açmak | tür: kod | etki: orta
- ÖNERİ (çalışan, 11:40): zafer ekranı | şu an: "Yeni kule/emanet" penceresi ile başarım şeridi aynı anda geliyor, şerit ZAFER tacını örtüyor | öneri: şerit, pencereler kapandıktan sonra insin | tür: kod | etki: orta
- ÖNERİ (çalışan, 11:40): harita rehberi sonrası | şu an: rehberin son "Tamam"ından hemen sonra Giriş Ödülü penceresi açılıyor | öneri: ödülü bir sonraki harita ziyaretine ya da birkaç saniye sonraya bırakmak | tür: kod | etki: orta
- ÖNERİ (çalışan, 11:40): "Vakayiname'ye yeni sayfa" tomarı | şu an: arkadaki harita kararmıyor, yazı düğümlere karışıyor | öneri: tomar süresince hafif karartma | tür: kod | etki: düşük
- ÖNERİ (çalışan, 11:40): kahraman seviye atlaması | şu an: ışık ve ses var, titreşim yok | öneri: patlama anında hafif titreşim | tür: kod | etki: düşük
- ÖNERİ (çalışan, 17 Ara): Android geri tuşu | şu an: oyun geri tuşunu dinlemiyor (`@capacitor/app` yok); savaşta basılınca uygulamadan çıkabilir (cihazda denenmedi) | öneri: `@capacitor/app` eklenip geri tuşu açık pencereyi kapatsın, savaşta duraklatsın | tür: kod | etki: yüksek
- Paket 10 · ÖNERİ (çalışan, 17 Ara): zafer ekranı Aldric tam boy animasyonu (kh_zafer_aldric) | şu an: kalçada silinmiş kılıç izi gibi bulanık leke, ayak yanında mor saçak (P10); diğer 3 kahraman bakılmadı | öneri: sayfanın yeniden üretilmesi | tür: görsel/animasyon | etki: yüksek
- Paket 10 · ÖNERİ (çalışan, 17 Ara): açılışta BAŞLA sonrası | şu an: ~1 sn neredeyse tam beyaz kare (P10) | öneri: daha kısa/yumuşak parlama | tür: animasyon | etki: orta
- Paket 10 · ÖNERİ (çalışan, 17 Ara): ad ekranı yazı alanı ve kalem işareti | şu an: kodla çizili kutu + yazı karakteri kalem (P1) | öneri: yazı alanı çerçevesi ve kalem görseli | tür: görsel | etki: orta
- Paket 10 · ÖNERİ (çalışan, 17 Ara): küçük/geniş düğme sanatı | şu an: z_fiyat_plakasi'ndan boyanmış 4 renk (dg_k_*) | öneri: yatay 3 parçaya uygun, uçları sade, kenarları düz düğme: safir, lacivert, kızıl, gri (600x200) | tür: görsel | etki: yüksek
- Paket 10 · ÖNERİ (çalışan, 17 Ara): kapat (✕), sayfa okları, Kızıl Ay (☾) işareti | şu an: yazı karakteri / oynat simgesi | öneri: yuvarlak kapat-çarpı ve ok görseli, hilal simgesi | tür: görsel | etki: orta
- Paket 10 · ÖNERİ (çalışan, 17 Ara): Geliştir ekranı yetenek ağacı daire ve çizgileri, "+" boş yuvalar | şu an: kodla çizili (P1) | öneri: düğüm ve bağ görselleri | tür: görsel | etki: yüksek
- ÖNERİ (çalışan, 17.12): Giriş Ödülü (Paket 10) | şu an: mevcut onay simgesi, z_isik ve sesler | öneri: `alindi_muhru`, `bugun_isik` (ADD), `muhur_basma` animasyonu; Paket 10 ses: kart açılışı, mühür basma, simge uçuşu, sayaç | tür: görsel/animasyon/ses | etki: orta

## N110 ek denetiminden (uygulanmadı)
- Yeni düşman kartı ve savaş konuşması açılırken ses yok: kısa bir açılış sesi (kart çevirme / parşömen) eklenebilir.
- Rün sekmesinde yuva dokunma alanları ~32 px (önerilen 44): yuva aralığı açılacak yerleşim gerekiyor.
- Emanet sekmesinde iki dokunma alanı üst üste.
- **GÖRSEL TARAMA BİTTİ — Paket 10 listesi kesin (çalışan, 21 Ara):** eksiksiz istek listesi `notlar/inceleme/paket10/liste.md` (40 satır: dosya adı, boyut, nerede, ne için, referans görsel aynı klasörde). Bu dosyadaki eski "Paket 10" satırlarının geçerli olanları listededir; listede "İstekten ÇIKANLAR" bölümü görsel istemeyenleri açıklar. Taranamayanlar (kayıt altında): stüdyo videosu, BAŞLA sonrası geçiş videosu, yükleme çubuğu, brifing haberci takviye kartı, günün ilk hediyesi, gerçek reklam. Bombe cam: `N121/bombe_prompt.md` (bekliyor).

- (H4, kol B) Bolum 32 ve benzeri haritalarda yan duz seritler (932x430); gunluk odul "Gun N" baslik seridi karta binik; EN "Walls" -> "Rampart Stone"; saldirmayan kule penceresinde Hedef/Oncelik satirlarini gizle; dalga oncesi mavi kure "28" rozetine ipucu. Ayrinti: notlar/inceleme/h4_kalite_turu.md
