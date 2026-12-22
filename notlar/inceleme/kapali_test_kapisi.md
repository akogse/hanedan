# Kapalı test kapısı (Play, 12+ testçi × 14 gün) — taslak (22 Ara, çalışan)

Amaç: A6 (kapalı test) A3 (cila / göz bulguları) ile PARALEL yürüsün; sayaç (14 gün) erken başlasın ama oyuncuya görünen "utandıran" hiçbir şey çıkmasın. Aşağıdakiler KAPIDIR: hepsi yeşil olmadan derleme kapalı teste yüklenmez. 'Kusursuz' değil, 'utandırmayan' eşik (N165).

## A. Otomatik kapılar (makine ölçer; hepsi zorunlu)
1. `gecit_zinciri2.sh` tam geçit exit 0 (tr,en × 932x430, 844x390, 667x375/1024x768): küçük yazı 0, binişme/taşma 0, pageerror 0, HATA paneli 0, kozmetik_testi 12/12, habercisiz_testi 6/6, `gerileme.py --statik` 0 bulgu.
2. Mandallar (ratchet) gevşetilmemiş: gecit_mandal, matris_mandal, harita_denetim_mandal, harita_g8_mandal, ARAYUZ_TAVAN, BEKLEYEN_TAVAN aynı ya da daha sıkı.
3. Tüm 34+ savaş bölümü botla geçilebilir (bot32 normal: her bölüm ≥1 zafer; zorK 1.5 koşularında "bölüm geçildi" ya da bilinen/rapora yazılmış istisna). Bilinen kırmızı: yok olmalı (şu an s16_donus/bölüm 32 zorK 1.5'te 0/4: bu bölüm için ya düzeltme ya inceleyen kararı).
4. Kale kapısı–yol boşluğu (N179 `t_kapi_yol`) ≤12 birim tüm haritalarda; açık kalanlar (bölüm 3, 11, 21, 25, 99, 9) ya kapatıldı ya "utandırmıyor" diye göz testiyle kabul edildi.
5. Boyut: AAB taban modülü <200 MB, toplam hedef ≤450 MB (N185/N186); 16 KB sayfa hizası, hedef API güncel, kenardan kenara ekran.
6. İmzalı AAB `codemagic android.yml` ile üretiliyor (keystore Codemagic'te; imza anahtarını üretme/yazma işi kullanıcıda): derleme hatasız, AAB Play Console'a yüklenebilir (bundletool doğrulaması ya da Console ön kontrol).
7. Çökme/ANR yok: 20 dk soak (menü → savaş → sonuç → harita döngüsü) headless'ta pageerror 0, bellek artışı sınırda (kare süresi p95 sabit); düşük bellekli cihaz profili (iPhone SE sınıfı/Android 4 GB) için doku bütçesi aşılmıyor.

## B. Göz kapıları (kullanıcı/inceleyen cihazda; "ilk 10 dakika kusursuz")
1. İlk açılış → eğitim → ilk savaş → ilk zafer → kule yükseltme → harita: takılma, kesik yazı, binişen yazı, eksik doku, siyah/boş alan, "demo" yazısı YOK.
2. İlk 3 harita (s1, s2, s3) ve ilk dönüş (s1d) görsel olarak son onaylı sürümde (kroki-resim uyumsuzluğundan G8 ihlali kalan harita bu 3'ün içinde olmamalı: s3d şu an bağlı DEĞİL → ilk dönüşler s1d/s2d ile sınırlı).
3. Ses: ilk 10 dakikada kesik/çift/eksik ses yok; müzik–efekt dengesi; sessiz modda sıfır ses.
4. Geri-ödeme/satın alma yolları: kapalı testte gerçek satın alma YOK ya da test kartı; reklam yok/test modu.
5. Hata/yeniden dene ekranı oyuncuya hiç çıkmıyor (kullanıcı kuralı P); ağ yokken oyun tam çalışıyor (habercisiz_testi).

## C. Mağaza/uyum kapıları (Play Console girişi; A6'nın kendi işi)
1. Kimlik doğrulaması TAMAM (kullanıcı bildirdi); Android CİHAZ doğrulaması: durum sorulacak (açık).
2. Uygulama com.dynastysiege oluşturuldu; mağaza girişi taslağı (TR/EN kısa+uzun açıklama), Data Safety yanıtları, IARC anketi, gizlilik URL'si (yayında olan dynastysiege sitesi: repo→private sırası kuralı: önce site repo, sonra URL güncelle, sonra hanedan private).
3. Testçi daveti metni (TR, kısa: 'oyunu 14 gün yüklü tut, ara sıra aç'); ≥12 testçi e-postası/Google grubu (kullanıcı sağlar: ARKADAŞ LİSTESİ kullanıcı kararı).
4. Hedef kitle/çocuk politikası yanıtları (13+ mi: kullanıcı kararı), reklam/IAP beyanı doğru.

## D. Kapıdan SONRA (güncelleme disiplini)
- 14 gün boyunca güncellemeler aynı izden; her güncelleme yine A1–A7 kapılarından geçer (tam geçit exit 0 olmayan derleme yüklenmez).
- Çökme/ANR oranı Play Console'da <%1; kritik kullanıcı geri bildirimi 24 saatte tasnif.
- Cila (A3) bulguları kapalı test sürümüne ancak gerileme koşusundan geçince girer.

## E. Şu anki durum (22 Ara 21:20, çalışan görüşü — doğrulanmadı)
- A1 tam geçit: koşuyor/exit 0 YOK (yük altında sahte kırmızılar; sessiz makinede yeniden); hata-duzeltme 5948cae tam geçitten geçmiş son sürüm.
- A3: bot ağır tablo: s16_donus zorK 1.5 0/4 (bölüm 32).
- A5: imza/Android derleme akışı bu oturumda doğrulanmadı; Android SDK lisansı kabul edilmedi (kullanıcıya ait).
- B: göz kapıları kullanıcı/TestFlight turu bekliyor.
- Karar bekleyen: Android cihaz doğrulaması durumu, testçi listesi, hedef kitle yanıtı, matris metrik kararı (A/B/C).
