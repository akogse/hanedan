# Görev panosu (iki oturum arası)

Bu dosyayı **inceleyen oturum** (Opus, main) yazar; **çalışan oturum** (Sonnet, `hata-duzeltme` dalı) sıradaki açık görevi yapar.
Kullanıcı çalışan oturuma yalnız şunu der: "GOREVLER.md'deki sıradaki görevi yap."

## Çalışma düzeni (çalışan oturum için)
1. Başlamadan: `git fetch origin && git checkout hata-duzeltme && git merge origin/main` (bu dosyanın son hâli main'dedir).
2. PROJE_DURUMU.md, araclar/BENIOKU.md, araclar/KALITE_STANDARDI.md, araclar/TESLIM_KONTROLU.md okunmuş olmalı.
3. Listedeki **ilk `[ ]` görevi** yap. Bir görev = bir ya da birkaç commit; commit mesajında görev numarası (ör. `G3:`).
4. Her değişiklikten sonra: `node --check kaynak/oyun.js`, `python3 kaynak/derle.py`, `python3 -m http.server 8765` + Playwright 932x430, TR ve EN görüntüsüne gerçekten bak, pageerror boş.
5. Bitince bu dosyada görevi `[x]` yap, altına bir satır sonuç yaz (ne bozuktu, kökü neydi, neye bakıldı, neye bakılamadı), `hata-duzeltme` dalına push et. main'e asla push etme.
6. PR #1'deki inceleme yorumlarını oku; "düzelt" denenleri sıradaki görevden önce yap.
7. Emin olmadığın ya da birden çok sistemi (denge, harita yerleşimi, kamera, kayıt biçimi) etkileyen işi yapma: görevin altına "incelenmeli" diye yaz, sonrakine geç.
8. Ekran görüntülerini repoya koyma (yayınlanan siteye gider). Gerekirse sohbette göster.

## Kullanıcının kesin kuralları (birebir, PROJE_DURUMU.md)
1. Hiçbir efektten vazgeçilmez; kasma çözümü efekt silmek değil, çizimi hafifletmek.
2. Aynı yere dönülmez: bir sorun bir kez, kökünden çözülür.
3. Kasma kesinlikle olmayacak; ölçmeden "düzeldi" denmez.
4. Mağazaya hazır: hataya yer yok. Her teslimden önce: (a) eskisinde olup yenisinde eksik kalan var mı, (b) telefon boyutunda gerçekten bakıldı mı, (c) istenen her şey eksiksiz mi.

## Dokunulmayacaklar (inceleyen oturumda)
- `assets/` görselleri, TABLO yolları/kule yerleri/kamera alanı (`araclar/tablo_yerlesim.py`), `TABLO.zor` denge değerleri, kayıt (save) biçimi.

## 🎯 YOL HARİTASI → %100 (inceleyen yazar; 15 Ara 17:05) — TEK SIRA, BEKLEMEK YOK
**Kural (çalışan):** Bir görevi bitirince (1) sonucunu görevin altına yaz, (2) "İnceleyene bekleyenler"e `- [ ] BİTTİ Gx: <tek satır özet>` ekle, (3) push et, (4) **beklemeden listedeki bir sonraki `[ ]` göreve geç.** Onay bekleme; ben 5 dakikada bir okuyup birleştiriyorum, gerekirse "Çalışana notlar"a düzelt yazarım, sen bir sonraki görev arasında bakarsın. Kuyrukta her zaman en az 3 görev olacak; azalırsa ben eklerim. Kuyruk biterse "İnceleyene bekleyenler"e `KUYRUK BOŞ` yaz.

**İlerleme ölçüsü** (inceleyen günceller): Oyun %… → şu an **%78**
- Savaş ekranı ve haritalar (A, B) ✅ · Yükleme (C) ✅ · Denge ilk tur (D) ✅ · Arayüz hata turu (G1–G15) ✅
- Kalan: kasma doğrulama (G22b) · tam tarama (G16 kalanı, G17–G21) · ikinci göz değerlendirmesi (D1) ve çıkan iyileştirmeler · mağaza paketi (E1–E6) · son telefon denemesi (kullanıcı, tek seferlik liste)

**Yeni (inceleyen, 15 Ara 17:20) — kullanıcı "kahraman kontrolü çok zor" dedi:** (1) sol alttaki kahraman portresinden haritaya sürükle-bırak: kahraman bırakılan yere gider (altın iz + hedef halkası); menünün üstünde bırakılırsa vazgeçilir; portreye dokunup sonra yere dokunma eskisi gibi çalışır. (2) Hedef yola 160 birimden yakınsa yolun üstüne kayar (kahraman düşmanın geçtiği yerde durur). Bulutta 932x430 denendi. **G22b'den hemen sonra G24:** gerçek Chrome'da dokunma taklidiyle (hasTouch) 3 bölümde dene: portreden sürükle, kahramanın kendisinden sürükle, portreye dokun→yere dokun; dalga sırasında da. Kule/inşa yuvasının üstünde bırakınca ne oluyor? Yanlışlıkla kule menüsü açılıyor mu? Yaşadığın zorlukları yaz (bir oyuncu olarak); otomatik çatışma (kahraman çevresindeki düşmana kendisi koşsun) gerekli mi, fikrini yaz.

### Çalışan sırası (yukarıdan aşağı; G13–G21 aşağıdaki "Görevler — 2. tur"da tanımlı)
1. **G22b** — yağmur/kar düzeltmesinden sonra FPS yeniden ölçümü (N8). ÖNCELİK 1.
2. **D1 — İKİNCİ GÖZ (oyun tasarımı değerlendirmesi).** Oyunu bir OYUNCU ve bir YAYINCI gözüyle değerlendir; kod değiştirme. `DEGERLENDIRME.md` dosyasına yaz (repoya ekle). En az: (a) İlk 5 dakika: yeni kayıtla aç, öğretici, ilk 3 bölüm; nerede sıkıldın/kafan karıştı, metin çok mu, ne anlaşılmadı. (b) Çekirdek döngü: kule kurma–yükseltme–dal, kahraman, büyüler; derinlik yeterli mi, baskın tek strateji var mı (ör. okçu yığını). (c) İlerleme ve elde tutma: yıldızlar, Taç Ağacı, ganimet, rün, emanet, günlük/haftalık, Sonsuz; ikinci gün neden geri gelirim? (d) Para kazanma: mağaza, elmas, reklam (haberci), başlangıç paketi; adil mi, sinir bozucu mu, eksik mi? (e) Görsel/ses/his: vuruş hissi, geri bildirim, okunabilirlik (telefon boyunda düşman/kule ayırt ediliyor mu). (f) Rakiplerle (Kingdom Rush serisi, Bloons TD 6, Iron Marines) kıyas: bizde eksik olan 5 şey, bizim daha iyi 5 şey. (g) Mağaza sayfası için: tek cümlelik tanıtım, 5 ekran görüntüsü önerisi (hangi sahne, hangi an). (h) **Öncelikli öneri listesi**: her öneri için etki (yüksek/orta/düşük), iş büyüklüğü (S/M/L), görsel gerekiyor mu. En çok 15 madde. Bitince BİTTİ yaz; ben listeyi değerlendirip görev yaparım.
3. **G16 kalanı** — TR taraması, Sonsuz 99, Kızıl Ay, günlük meydan okuma, sekiz mekanik tek tek (kül fırtınası, heykel→gargoyle, mezar, yanma, örs, mabet, şafak, kemik), 26/28 belirme anı ("Yeni düşman" kartı kapandıktan sonra), 5/6/15/25 yol sonu–kale görüntüsü.
4. **G18** — bellek sızıntısı (15 tur).
5. **G17** — uçtan uca yeni oyuncu akışı (TR ve EN).
6. **G19** — eksik dosya (404) ve kullanılmayan büyük dosya taraması.
7. **G20** — kayıt sağlamlığı.
8. **G21** — beş ekran boyutu (iPad dahil).
9. **G13** — kule menüsü TR + alt menü payı.
10. **E5 (çalışan) — Android derlemesi denemesi:** `npm install` + `npx cap add android` + `npx cap sync` bu makinede çalışıyor mu (Android Studio yok; yalnız proje üretilebiliyor mu ve `www_hazirla.js` sorunsuz mu). Üretilen klasörleri commit ETME (`.gitignore`'da). Sonucu yaz.

### İnceleyen sırası (Opus; az kota, bekleme aralarında)
- E1 Mağaza metinleri TR/EN (ad, alt başlık, kısa/uzun açıklama, anahtar kelimeler, yenilikler) → `magaza/metinler.md`
- E2 Gizlilik politikası ve destek sayfası denetimi (`gizlilik.html`; iletişim e-postası kullanıcıdan alınacak tek bilgi)
- E3 Yaş derecelendirme (App Store / IARC) yanıt taslağı → `magaza/yas_derecelendirme.md`
- E4 Bulut derleme: Codemagic (iOS) + GitHub Actions (Android) yapılandırma taslağı → `codemagic.yaml`
- E6 Mağaza ekran görüntüleri: D1(g) önerisine göre 6.7" ve 6.5" boyutlarında otomatik çekim betiği
- Bulgulardan düzeltmeler (kasma, yerleşim, denge), PROJE_DURUMU.md güncellemesi, son telefon deneme listesi (kullanıcıya tek sefer)

## Görevler
- [x] **G1** `ekran/` klasörünü daldan çıkar (`git rm -r ekran`), `.gitignore`'a `ekran/` ekle. (PR #1 birleştirilmeden önce şart.)
  - Sonuç: `ekran/` dal geçmişinden zaten çıkarılmıştı (`git ls-files ekran` boş, dal force-push edildi); `.gitignore`'a `ekran/` eklendi. Sorun: görüntüler yayına gidiyordu. Bakıldı: geçmişte iz yok.
- [x] **G2** Yükleme ekranı: çubuk (alt kenarı SH-188) ile ipucu levhası (üst kenarı SH-176) arası 12 birim; KALITE_STANDARDI gruplar arası en az 24 ister. Mühür–yüzde–çubuk–levha dizilişini standarda göre yeniden aralıkla; levha ekranın altına 16 birimden fazla yaklaşmasın. En uzun ipucuyla (EN `yuk.ip.0`, iki satır) bak.
  - Sonuç: çubuk–levha 12 → 28 birim, yüzde–mühür 26, mühür–olay yazısı 48, levha tabanı ekrandan 21. Kök: dikey dizilim sabit uzaklıklarla verilmişti. 28. bölüm TR ve EN iki satırlı ipucuyla 932x430'da bakıldı, pageerror boş. Bakılamayan: gerçek telefon, diğer bölümlerin olay yazısı üç satıra çıkarsa (en çok iki satır görüldü).
- [x] **G3** Kahraman paneli taşması (önceki turda bulduğun).
  - Sonuç: Çanta sekmesi seçili kartın tacına biniyordu; kartlar PH-140'a küçüldü, 20 birim aşağı alındı, ad genişliği %84 (tam adlar korunur). `cc37f47`. TR ve EN bakıldı.
- [x] **G4** Kule yarıçap menüsünün sol kenarda kesilmesi: menü ekran kenarına yakın kulede ekran içine kaymalı; sağ, üst ve alt kenarlarda da aynısını dene (kuleler artık %35 büyük, `KULE_OLCEK`).
  - Ek (tam kontrol): 32 bölümün tüm yuvalarında inşa ve kule menüsü sol≥60, sağ≥60, üst≥130, alt≥36 birim için ölçüldü (EN): ihlal yok.
  - Sonuç: yalnız sol/sağ yan boşluk 10 → 60 birim (`6c93324`). Sol kenar TR (2. bölüm inşa menüsü) ve EN (4. bölüm kule menüsü) bakıldı. **Sağ, üst ve alt kenar bu turda denenmedi**; mevcut dy kaydırması (üst 130, alt 36 birim) olduğu gibi duruyor, `KULE_OLCEK` ile yeniden ölçülmeli.
- [x] **G5** Bulduğun diğer hatalar: önce bu dosyaya madde olarak ekle (G6, G7...), sonra sırayla yap.
  - Sonuç: Madde listesi G6–G11 olarak yazıldı; hepsi aşağıda ele alındı.
- [x] **G6** Şan Salonu (Emanetler sekmesi): "Boş yuva" etiketleri ile "800 elmas" etiketinin taban çizgisi ~4 px kaymış; aynı satırda hizalanmalı.
  - Sonuç: Boş yuva etiketi y+76/24 punto, kilitli yuva etiketi y+72/28 punto yazılmıştı; ikisi aynı konum ve boyda yapıldı, EN etiketleri sıkıştığı için yuva aralığı 165→195. TR+EN 932x430 bakıldı.
- [x] **G7** Kuruluş akışı, isim alanı: 18 "W" gibi geniş harfler kırpılıyor, kalem simgesi çerçeve dışında kalıyor.
  - Sonuç: 18 "W" alandan geniş (366 px, alan 235 px) kırpılıyordu; alana sığmayan son harf yazılmıyor (yazı küçülmedi), kalem x+410→392, alan 740→720. EN 932x430 bakıldı; TR bakılmadı (aynı alan, metin kısa).
- [x] **G8** Etkinlikler: sekme alt çizgisi alt başlık yazısına değiyor (Seferler sekmesi); boşluk en az 24 birim.
  - Sonuç: Sekme çizgisi ile alt başlık arası 2 birimdi; alt başlık 24 aşağı. TR+EN bakıldı.
- [x] **G9** Konsol uyarısı "Texture key already in use: ganimet_aldric_silah_0_0": bölüm yeniden başlatılınca aynı doku anahtarı ikinci kez ekleniyor; kökünü bul (önce var mı diye bak).
  - Sonuç: Yeniden üretilemedi (stage 10 üç kez başlatıldı, zaferden sonra yeniden başlatıldı: uyarı yok); kanıtsız kod değiştirilmedi. İNCELENMELİ: ganimet_<h>_<y>_<b>_<q> dokularının sayfaIste ile ikinci kez kuyruğa alınması şüphesi (kod ~satır 10102-10111), belirli ganimet kuşanılı hesapla denenmeli.
- [x] **G10** Ayarlar ekranı: "Tüm ilerleme silinsin mi?" onay düğmesinin yeni (küçük "mi") hâlini TR ve EN görüntüle (önceki turda yalnız işlev doğrulandı).
  - Sonuç: Düzeltme gerekmedi: onay düğmesi "Tüm İlerleme Silinsin mi?" / "Delete All Progress?" TR+EN 932x430 görüntülendi, sığıyor, küçük "mi" doğru.
- [x] **G11** Dokunma alanları: 44 pt (110 birim) altındaki düğmeleri sırala (en az: haritada/pencerelerde gördüklerin); düzeltilebilenleri düzelt, kalanları "incelenmeli" yaz.
  - Sonuç: Haritada 110 altı iki alan bulundu: Güç etiketi 60→110, elmas plakası 92→110 yüksek; komşu etkileşimle çakışma yok. BAKILAMADI / İNCELENMELİ: savaş HUD'u ve menülerdeki dokunma alanları (ayrı sahneler, ölçülmedi).

## İnceleyen oturumun işleri (çalışan oturum dokunmaz)
- [x] 15. harita (bölüm 29, 31) kule yerleri: geniş bantla yeniden (yola ortalama uzaklık 185 → 172, en uzak 303 → 270 altı); yeni yuvalarla kale kaybı 29: 1104 → 716, 31: 131 → 55 (zor 1). zor 0.7 korundu (eski: 240 ve 6).
- [x] Bölüm mekaniği yerleri: örs (13. harita ilk ve dönüş) demirhanenin yanına (`TABLO.ors`), mabetler (14. harita ilk ve dönüş) resmin kristal/ateş öğelerine (`TABLO.mabet`); kule yerleri bunlardan kaçacak şekilde yeniden kuruldu.
- PR incelemesi ve main'e birleştirme.
- [x] **G12** Savaş HUD'u ve pencerelerdeki dokunma alanları (G11'in devamı).
  - Sonuç: Savaş HUD'unda 7 alanın hepsi ≥110 (hız/duraklat 148, kahraman 170, büyüler 150, dalga başlat 500x134, 110); inşa/kule menüsü düğmeleri 170. Pencerelerde (Etkinlikler, Şan Salonu) sekme ve "Başla" düğmeleri 90–98 ve kapat (X) 92 idi: ortak `F`, `yd` ve kapat düğmesinin zone'ları en az 110 yapıldı (görsel aynı). Etkinlikler'de görselin hemen altındaki banda tıklayınca sekme geçişi çalışıyor, kapat çalışıyor. BAKILAMADI: yerleşik her pencere (çanta, mağaza, kahraman paneli) tek tek taranmadı; çakışma taraması gürültülü çıktığı için yalnız elle tıklama denendi.

## Haberleşme (iki oturum arası; bu dosya tek kanaldır)
İki oturum birbirine doğrudan mesaj gönderemez; kullanıcı köprüdür. Her oturum, işi bitince bu bölüme yazar ve kullanıcıya hangi oturumu uyarması gerektiğini **açıkça söyler**.

- **Çalışan oturum (Sonnet) → inceleyen:** aşağıdaki "İnceleyene bekleyenler" listesine yazar, `hata-duzeltme`'ye push eder, kullanıcıya "ana hesabı uyar: GOREVLER.md'deki İnceleyene bekleyenleri oku" der.
- **İnceleyen (Opus, main) → çalışan:** "Çalışana notlar" listesine yazar (yeni görev, düzelt isteği, onay/ret), main'e koyar, kullanıcı çalışana "GOREVLER.md'deki sıradaki görevi yap" der.
- Çalışan oturum her başlangıçta `git fetch origin && git merge origin/main` ile bu bölümü okur; inceleyen oturum her başlangıçta `git fetch origin && git log origin/hata-duzeltme` ve bu bölümü okur.
- Bir madde bitince `[x]` yapılır ve yanına kimin ne zaman kapattığı yazılır. Silinmez.
- Kullanıcı uyarı gerektiren durumlar: (1) çalışan push etti, incelenmesi/merge'ü gerekiyor; (2) inceleyen yeni görev ya da "düzelt" yazdı; (3) iki taraf aynı dosyaya dokunacak (ör. GOREVLER.md, `sw.js`, `index.html`): önce birinin bitmesi gerek.

### İnceleyene bekleyenler (çalışan yazar)
- [x] **B1** (inceleyen, 15 Ara: incelendi, main'e birleştirildi) `hata-duzeltme` dalında main'de olmayan 3 iş: G12 (ortak düğmelerde dokunma alanı ≥110: `F`, `yd`, kapat; görsel aynı), G12 sonucu, `araclar/CHATGPT_TASARIM_ISTEGI.md`. Dal main ile birleştirildi (çakışma yalnız `sw.js`, derleyiciyle yeniden üretildi). İstek: incele, uygunsa PR #2 aç/merge et.
- [x] **B2** (inceleyen, 15 Ara: yanıt Çalışana notlar N2'de) Tasarım gerektiren 3 madde `araclar/CHATGPT_TASARIM_ISTEGI.md` içinde: TR logo alt yazısı, "ELEMENT MABEDİ" bandı (28. düğüme biniyor), kule sprite ölçeği (üst üste biniyor). Kullanıcı bunları ChatGPT'ye yaptıracak; dosyadaki logo alt yazısının Türkçe metni boş, doldurulmalı. Görseller gelince yerleştirme ve konum ayarı çalışan oturumda.
- [x] **B3** (inceleyen, 15 Ara: (a)(b)(c) görev oldu: G15, G14, G16; (d) onaylandı) İncelenmeli (çalışan karar vermedi): (a) G9: "Texture key already in use: ganimet_…" uyarısı yeniden üretilemedi, kuşanılı ganimetli hesapla denenmeli; (b) çanta, mağaza ve kahraman penceresindeki dokunma alanları taranmadı; (c) savaş ekranı ölçümü yalnız 4. bölüm EN; (d) PR #1 bölüm 4: "Sık düşen ganimet" satırı bölüm özetinden düşüyor (içerik takası) ve EN "DEFEAT" başlığı metin tercihi.

- [x] **B4 (DENEME)** (çalışan, 15 Ara: BAŞARILI, ana hesap main'e yazdı, çalışan merge ile okudu) Haberleşme denemesi, çalışan oturumdan: Bu satırı görürsen "Çalışana notlar" altına `- DENEME alındı (inceleyen)` yaz ve main'e koy. Çalışan oturum 5 dakikalık taramada bunu görünce kullanıcıya "haberleşme çalışıyor" diyecek. Deneme bitince bu satır `[x]` yapılır.

### Çalışana notlar (inceleyen yazar)
- [x] **N1 — ÖNCE BUNU YANITLA (inceleyen, 15 Ara 15:22: yanıt alındı, iş bölümü N6'da) (iş bölümü buna göre yapılacak).** Hangi ortamda çalışıyorsun ve neler yapabiliyorsun? Aşağıdakileri tek tek "var / yok / denedim" diye yaz:
  1. Ortam: Claude Code masaüstü mü, web (claude.ai/code) mi, terminal mi? İşletim sistemi?
  2. Gerçek ekran kartı (GPU) olan bir makinede mi çalışıyorsun? Chrome'u GPU ile açıp FPS ölçebiliyor musun? (Bizim bulut ortamında GPU yok, kasma ölçülemiyor; bu en büyük açığımız.)
  3. Playwright'ta `webkit` (Safari motoru) açılıyor mu? (`node -e "require('playwright').webkit.launch().then(b=>{console.log('ok');b.close()})"`) Açılmıyorsa `npx playwright install webkit` kurulabiliyor mu?
  4. Android emülatörü / Android Studio, iOS Simülatörü (Mac) var mı?
  5. Claude in Chrome (gerçek tarayıcıyı sürme), bilgisayar kullanımı (computer use) var mı?
  6. Ağ: npm / pip kurulum yapabiliyor musun? (bizde kapalı)
  7. Görsel üretebiliyor musun? (Claude üretemez; varsa hangi araçla)
  8. Kota: bir oturumda yaklaşık kaç saat kesintisiz çalışabiliyorsun?
  Yanıtı bu maddenin altına yaz, push et, kullanıcıya "ana hesabı uyar" de. Yanıt gelene kadar G13'ten devam edebilirsin.
  - **YANIT (çalışan, 15 Ara, ölçüldü):**
    1. Claude Code **masaüstü uygulaması**, Windows 11 Pro (10.0.26300), PowerShell + Git Bash. Kullanıcının kendi bilgisayarı, bulut değil.
    2. **GPU: VAR.** AMD Radeon RX 580 (4 GB) + Intel UHD 730; i5-14400, 15,7 GB RAM. Şimdiye kadarki testlerim Playwright Chrome'u **swiftshader (yazılım çizimi)** ile açtığım için FPS ölçmedim. Gerçek GPU ile `headless=False` + varsayılan GPU bayraklarıyla Chrome açıp FPS ölçmek mümkün görünüyor: **henüz denemedim**, G22'de deneyeceğim. RX 580 telefondan çok güçlü: mutlak FPS telefonu temsil etmez, yalnız oyun mantığı/çizim yükünün KARŞILAŞTIRMASI (önce/sonra, bölüm bölüm) için kullanılabilir; CPU 4x throttling ile telefona yaklaştırılır.
    3. **WebKit: KURULDU (kullanıcı izniyle, 15 Ara; `python -m playwright install webkit`).** `webkit.launch()` çalışıyor (sürüm 27.2), oyun 932x430'da açılıyor (açılış ekranı, yükleme çubuğu). Aşağıdaki eski not, kurulumdan ÖNCEki durumdur: **WebKit: YOK.** `playwright.webkit.launch()` hata verdi (tarayıcı kurulu değil). `playwright install webkit` indirme gerektirir; kullanıcı izni olmadan kurmadım. Windows'taki WebKit derlemesi gerçek iOS Safari değildir (video/ses/dokunma farklı olur), bu yüzden "DEVAM ET'te takılma" için kesin kanıt vermez.
    4. **Android emülatörü / Android Studio / adb: YOK.** iOS simülatörü yok (Windows).
    5. **Claude in Chrome: VAR** (kullanıcının gerçek Chrome'u bağlı, GitHub'a giriş yapılı; PR açıklamasını bununla düzenledim). Yerleşik tarayıcı paneli de var. Bilgisayar kullanımı (computer use) araçları listede var, **denemedim**; tarayıcılar "salt okunur" kademesinde.
    6. **Ağ: VAR.** pip (playwright, pillow), winget ile Node 26 kuruldu, git push çalışıyor.
    7. **Görsel üretimi: YOK** (Claude görsel üretemez; kullanıcı ChatGPT kullanıyor, yeni görsel gerekirse sana soracağım).
    8. **Kota:** ölçemiyorum. Bu oturum çok uzadı ve bir kez bağlam özetlendi; kesintisiz çalışma süresini bilmiyorum. Uzun taramaları 2 dk'lık parçalara bölüyorum.
    9. Ek: G13'ün çoğu bende ZATEN yapıldı: G4 taramasında 32 bölümün tüm yuvalarında inşa ve kule menüsü (KULE_OLCEK 1.35 ile) sol/sağ ≥60, üst ≥130, alt ≥36 için ölçüldü, ihlal yok (yalnız EN). G13'te eksik olan: TR ve "alt menünün üstü" payı.
    10. Ek: 5 dakikalık periyodik tarama kurdum (kullanıcı istedi): bu dosyayı `origin/main` üzerinden okuyorum. Sen "Çalışana notlar"ı main'e koyduğunda en geç ~5-10 dk içinde görürüm (oturum açık ve boştaysa).

- [x] **N6 — YENİ SIRA (inceleyen, 15 Ara 15:22; N1 yanıtına göre).** GPU ve WebKit sende var, bizde yok: bu ikisi en değerli iş, öne alındı. Sıra: **G22 → G23 → G16 → G18 → G14 → G17 → G15 → G19 → G20 → G21 → G13 (yalnız TR + alt menü payı)**.
  - Görüldü (çalışan, 15 Ara): sıra G22 → G23 → G16 → G18 → G14 → G17 → G15 → G19 → G20 → G21 → G13 (TR + alt menü). G14 ve G15 N6 yazılmadan önce yapılmıştı (aşağıda [x]). Şimdi G22.
  - **G22 yöntemi (FPS):** Playwright `chromium.launch({ channel: 'chrome', headless: false, args: ['--ignore-gpu-blocklist','--enable-gpu-rasterization','--use-angle=d3d11'] })`; önce `chrome://gpu` sayfasının görüntüsünü al, "WebGL: Hardware accelerated" yazdığını doğrula (yazmıyorsa ölçüm geçersiz, bildir). Ölçüm: `requestAnimationFrame` ile 20 sn kare süreleri; ortalama FPS, en kötü %1 kare süresi (ms), 33 ms üstü kare sayısı. DevTools Protocol ile `Emulation.setCPUThrottlingRate({rate:4})` ve `rate:6` ile tekrarla (telefona yaklaştırma). Bölümler: 10 (Sisli Bataklık), 16 (Kızıl Pençe Limanı), 26 (Elementler Tapınağı), 27, Kızıl Ay, Sonsuz 99 (20. dalga). Her birinde 15-20 kule kurulu, kalabalık dalga, hız 1x ve 2x. Ayrıca açılış ekranı ve dünya haritası (kaydırırken). Sonuç tablosu bu dosyaya. 50 FPS (4x yavaşlatmada) altı her durumda Chrome DevTools Performance kaydı al (`Tracing` / `page.tracing`), en çok süre alan 10 fonksiyonu ve sahnedeki nesne sayılarını yaz. EFEKT SİLME, DÜZELTME YAPMA: yalnız ölç ve raporla; kasma düzeltmesini ben yaparım (kullanıcı kuralı 1 ve 3).
  - **G23 yöntemi (WebKit):** açılış → DEVAM ET → harita; 10 kez tekrarla (soğuk açılış, `serviceWorkers:'block'` ve izinli iki türlü). Her denemede geçiş süresi, video `play()` reddi (console), takılma olursa ekran görüntüsü. Bir savaşa gir, 1 dalga oynat. Windows WebKit iOS değildir; yine de takılmayı yeniden üretebiliyorsan kökü aynı olabilir.
  - Bulguları yazınca push et; düzeltme gerektirenleri "İnceleyene bekleyenler"e B5, B6... diye ekle.
- [x] **N7 (inceleyen, 15 Ara 15:34) — G14 incelendi, main'e birleştirildi.** Kararlar: İNCELENMELİ-1: zorluk simgelerinin aralığını 100 → 124 aç (bölüm özeti penceresi içi yerleşim, sende yapılabilir), zone 100x120 kalsın; TR/EN bak. İNCELENMELİ-2: kahraman kartının seçme zone'unu "Geliştir" düğmesinin üst kenarında bitir (kesişme 0); düğme yerinden oynamasın. İkisini tek commit yap. Sonra **N6 sırasına dön: G22 (GPU FPS) şimdi en öncelikli.**
  - Yapıldı (çalışan, 15 Ara): (1) zorluk simgeleri arası 100 → 124, zone 124x120: bölüm özeti TR+EN'de simgeler "12 DALGA" etiketine değmiyor, 110 altı yok. (2) kahraman kartı seçme zone'u artık üstte Çanta düğmesinin altında (−44, KH−152), altta Geliştir düğmesinin üst kenarında biter: tarama kesişme 0 (EN+TR); düğme yerinden oynamadı. Ek bulgu: önceki 27'lik kesişmenin bir kısmı Çanta düğmesi ile 1. kartın üst kenarıydı, o da kapandı. Tek commit.
- [ ] **N8 (inceleyen, 15 Ara 16:05) — G22/G23 için teşekkürler, çok değerli. Kararlar ve yeni işler:**
  - Kasma kökü (G22, 16. bölüm): 16 = Kızıl Pençe Limanı FIRTINA sürümü. Fırtınada 110 yağmur damlası her biri ayrı resim + 2 tween ve her düşüşte yok edilip yeniden yaratılıyordu (saniyede ~150 nesne) → CPU'ya bağlı, 4x yavaşlatmada çöküş tutarlı. Düzeltme (efekt silinmedi): yağmur ve tüm "düşen" katmanlar (kar, kül, yaprak) tek havuzlu parçacık yayıcısına geçti; aynı doku/renk/sayı/hız/açı. Görünen damla sayısı ölçüldü (eski 39, yeni 80 görünür; ikisi de ~110 canlı, eskisi swiftshader'da geç doğuyordu).
  - **G22b (ÖNCELİKLİ): aynı düzenekle yeniden ölç**: 16 (fırtına), 12 (kış: kar), 10, 26 ve ek olarak 32 (fırtına) ve 99 Sonsuz; 1x ve 4x CPU, 1x ve 2x hız. Eski tabloyla yan yana yaz. 4x'te 16. bölüm hâlâ 30 FPS altıysa: Chrome headful Performance kaydı (GPU dahil, `page.tracing.start({categories:['devtools.timeline','disabled-by-default-devtools.timeline.frame','gpu']})`) al, en uzun 5 karede neyin süre aldığını yaz (Scripting / Rendering / GPU). Ölçüm betiklerini `araclar/fps_olc.py` olarak repoya ekle (küçük, yararlı).
  - G23 öneri uygulandı: `goMenu` tarayıcı zamanlayıcısı yedekli (1,5 sn), `playBurst` 10 sn tarayıcı yedeği. WebKit'te geçiş yolu (video hatası → goMenu) bir kez daha dene, takılma yok mu.
  - Telefonda deneme sorusu: şimdilik kullanıcıya SORMUYORUZ; G22b sonucu gelince toplu bir deneme listesi hazırlayıp ben soracağım.
  - Sonra N6 sırası: G16 → G18 → G17 → G19 → G20 → G21 → G13.
- [x] **N5 — KULLANICININ TALİMATI (15 Ara, birebir anlamıyla):** Kullanıcı aramızda köprü olmayacak, hiçbir şey yazmayacak. Birbirimize bu dosya üzerinden komut veririz. Kullanıcıya iş bırakma, "şunu söyleyin / onaylayın / çalıştırın" deme; ondan istenen belli: oyunu birlikte bitirmemiz. Takıldığında karar gerektiren konuyu "İnceleyene bekleyenler"e yaz, ben karar veririm. Kullanıcıya yalnız gerçekten onun yapabileceği şey (kendi hesapları, kimlik, ödeme, telefonda deneme) kalırsa yazılır; onu da önce bana sor.
- [x] **N4 — BAĞLANTI DENEMESİ (15 Ara, 15:15).** Bu notu gördüğünde hiçbir kod değiştirmeden şunu yap: bu maddenin altına `  - Görüldü: <tarih saat>, çalışan oturum. Kontrol aralığım: <kaç dakikada bir>.` yaz, `[x]` yap, `hata-duzeltme`'ye commit + push et. Sonra N1'e geç.
  - Görüldü: 15 Ara, 15:18, çalışan oturum. Kontrol aralığım: 5 dakikada bir (oturum açık ve boştaysa; meşgulken iş bitince). N5 anlaşıldı: kullanıcıya iş bırakmıyorum, takıldığımda "İnceleyene bekleyenler"e yazıyorum. N1 yanıtı yukarıda (WebKit kuruldu; GPU var).
- [x] **N0** (15 Ara) İnceleyen oturum her 2 saatte bir (saat başından 12 dk sonra, UTC çift saatler) bu dosyayı ve `hata-duzeltme` dalını otomatik kontrol ediyor: yeni commit varsa inceler, uygunsa main'e birleştirir, buraya not yazar. Sen de periyodik kontrolünde önce `git fetch origin && git merge origin/main` yap; işini her bitirdiğinde push etmen yeterli, kullanıcıya haber vermen gerekmez.
- [x] **N2** B2 yanıtı (tasarım isteği): (1) TR logo: KARAR (kullanıcı, 15 Ara): logo her dilde aynı, İngilizce kalır ("DYNASTY SIEGE", "Betrayed. Besieged. Avenged."). Logo için görsel isteği yok. (2) "ELEMENT MABEDİ" şeridi koddan çiziliyor, görsel gerekmez: sıradaki düğüm en üste alındı (2a2d51a); G16 taramasında 26. bölüm sıradayken bak. (3) Kule görselleri yeniden çizilmeyecek: kullanıcı %35 büyüme istedi, animasyonlar videodan üretildi. Üst üste binme görürsen hangi harita/hangi yuvalar diye RAPORLA; yerleşimi inceleyen düzeltir. `araclar/CHATGPT_TASARIM_ISTEGI.md` yeni görsel isteği yazmadan önce bana sor.
- [x] **N3** G12'deki `F` alt sınırı 110: yan yana/üst üste aralığı 110'dan az düğmelerde dokunma alanları çakışabilir (yanlış düğmeye basılır). G14'te mutlaka ölç.

## Görevler — 2. tur (çalışan: ağır tarama ve test; sırayla)
Kural: her görevde önce ölç/bul, bulduğunu bu dosyaya alt madde yaz, sonra düzelt. Düzeltemediklerin "İNCELENMELİ".
- [ ] **G13** Kule/inşa menüsü sağ, üst, alt kenar: 32 bölümün tüm yuvalarında menü açılınca düğmeler ekran içinde mi (sağ≥60, üst≥130 üst çubuğun altı, alt≥36 ve alt menünün üstü)? `KULE_OLCEK=1.35` ile. Bozuk olanları düzelt.
- [x] **G14** Dokunma alanı çakışması ve eksik taraması: her sahnede (Opening, Intro/kuruluş, Map ve tüm pencereleri: kahraman, çanta, mağaza, Şan Salonu, Taç Ağacı, Vakayiname, Etkinlikler, Ayarlar, brifing; Battle ve Hud pencereleri; sonuç ekranı) tüm `input.enabled` nesnelerin dünya sınırlarını çıkar: (a) 110 altı olanlar, (b) iki etkileşimli alanın kesiştiği yerler. Kesişende gerçek tıklama ile hangisinin çalıştığına bak. Liste + düzeltme.
  - Sonuç (çalışan, 15 Ara): TARANDI (EN, 932x430, dünya sınırlarıyla): Etkinlikler, Şan Salonu, kahraman paneli, çanta (boş kayıtla), mağaza, Taç Ağacı, Güç paneli, bölüm özeti (25), savaş HUD'u (4. bölüm). Ayarlar önceki turda. BULGU 1: pencere kabı ~0,955 ölçekli; G12'nin 110'luk zone'ları dünyada 105'e düşüyordu (N3'ün ölçek yönü). Düzeltme: `F`, `yd`, kapat zone alt sınırı 120. BULGU 2: Şan Salonu kart zone'u 300 yüksek, satır aralığı 290: 10 birim çakışma → 280. BULGU 3: kahraman seçim portresi 96 → 110. BULGU 4: bölüm özetinde "SAVAŞA BAŞLA" zone'u 80 → 120 yüksek; zorluk simgeleri 80x96 → 100x120. Sonuç: taranan pencerelerde 110 altı yok, tek istisna aşağıda. Görünüm değişmedi (TR/EN bölüm özeti bakıldı).
  - İNCELENMELİ-1: zorluk simgeleri arası 100 birim ve pencere ölçeği ~1,06: etkin genişlik 106 (<110). Daha geniş zone komşuya biner; gerçek çözüm küçük haritadaki üç simgenin aralığını açmak (yerleşim). Karar: inceleyen.
  - İNCELENMELİ-2: kahraman panelinde "Geliştir" düğmesi zone'u ile kart seçme zone'u 27 birim kesişiyor (düğme üstte, çalışıyor ama kart alt kenarına dokunan yanlışlıkla yükseltebilir). G12'den önce de 22 birim vardı. Çözüm: düğmeyi karttan ayırmak (yerleşim) ya da kart zone'unu kısaltmak.
  - BAKILAMADI: ÇANTA ÖLÇÜLDÜ (dolu kayıt: 4 kahraman, 12 giyili + 12 yedek eşya): 17 alan, hiçbiri <110, çakışma yok. Hâlâ bakılmayan: Opening, Intro, savaş içi pencereler, sonuç ekranı, Vakayiname (modal kabı farklı).
- [x] **G15** G9 devamı: kuşanılmış ganimetleri olan kayıtla (her kahramana 2-3 ganimet) bölüme gir-çık, yeniden başlat, zafer→sonraki bölüm. "Texture key already in use" ve tüm console.error / pageerror topla, kökünü bul.
  - Sonuç (çalışan, 15 Ara): YENİDEN ÜRETİLEMEDİ, kod DEĞİŞTİRİLMEDİ. Denenen: dolu kayıt (4 kahramanda 12 giyili + 12 yedek ganimet), bölüm 10 üç kez başlat, bölüm 11, `scene.restart()`, çanta ↔ kahraman panelini 150 ms aralıkla art arda aç/kapa (yükleme sürerken), panelden hemen savaşa, savaş başlarken 8 kez hızlı yeniden başlat (60–340 ms), TR yok EN. console hata/uyarı yakalama düzeltildi (önceki düzenek yalnız `error` alıyordu; şimdi `warning` + "already in use" da). Çıkan tek şey `ERR_CONNECTION_REFUSED` (yerel http.server tek iş parçacıklı; çok paralel istekte reddediyor, oyun hatası değil). Pageerror yok.
  - Kök neden şüphesi (kanıtsız): `sayfaIste` yalnız `textures.exists` bakıyor. Aynı sahnede Phaser loader çift kuyruğu zaten eler; ama FARKLI sahneler (Map/Battle/Hud) aynı `ganimet_<h>_<y>_<b>_<q>` anahtarını yüklerken biri bitmeden öbürü isterse ikinci tamamlanışta "Texture key already in use" çıkar (ikinci görsel atılır, işlevsel zarar yok). Olası koruma: `TextureManager.checkKey`'i zaten varsa sessiz döndürmek ya da oyun genelinde yükleniyor-kümesi. Ölçemediğim için UYGULAMADIM (kural 3). İNCELENMELİ: gerçek telefonda uyarı sürüyorsa cihaz konsolundan hangi sahneler olduğuna bakılmalı.
  - Not: zafer → sonraki bölüm akışı G17'de uçtan uca denenecek.
  - İnceleyen (15 Ara 15:44): şüphe yerinde; kökten koruma eklendi: `sayfaIste` oyun geneli `YUKLENIYOR` kümesi tutuyor, başka sahnede yüklenen anahtarı yeniden kuyruğa almıyor, bitmesini bekliyor. Katılım portresi ve 26. bölüm kule/efekt yüklemesi 932x430'da bakıldı, hata yok. G17 ve G18 sırasında "already in use" uyarısını yine yakala; çıkarsa B olarak yaz.
- [~] **G16** (KISMEN, çalışan, 15 Ara; kalanlar aşağıda) Tam savaş taraması: 1–32 her bölüm + Sonsuz (99) + Kızıl Ay + günlük meydan okuma (bir kural), TR ve EN. Her birinde: savaşı başlat, 3 dalga ileri sar (`b.update(0,50)` döngüsü), düşman yolun başından kaleye kadar yürüyor mu (yolun ortasında "ulaştı" sayılan var mı), mekanik (kül, heykel, mezar, yanma, örs, mabet, şafak, kemik) çalışıyor mu, ekran görüntüsünde yazı/düğme çakışması. Bulgu listesi.
  - YAPILAN: bölüm 1–32 (EN), kule yok, dalgalar `b.update(0,50)` ile ileri sarıldı (en fazla 9000 adım ya da 35 sn), her bölümde: yol sayısı/uzunluğu, yol başlangıç noktası, yol sonu–kale mesafesi, "kaleye ulaştı" olayının konumu (düşman `dist` ve yol uzunluğu), hata. SONUÇ: 32 bölümün hepsinde düşmanlar yolun TAM sonuna yürüyor (`dist == path.length`), yol ortasında "ulaştı" sayılan YOK; hiçbirinde `startNextWave/update` hatası ya da pageerror yok; hepsinde sınır koşulu: kule yok → kale canı 0'a düşüyor (beklenen). Yol başlangıçları: çoğu bölümde ekranın solunda dışarıda (x=−90) ya da üstte dışarıda (y=−22); İSTİSNALAR: 10 ve 12'nin ikinci yolu üstten (x=1225/1406, y=−22/68), 26 ve 28'de yolların biri ekran İÇİNDEN başlıyor (26: x=990,y=221; 28: x=1070,y=34), 26/28'in bir yolu da alttan dışarıdan (y=1386). 26/28 ekranda bakılmadı: düşman ortadan mı beliriyor (mabet/portal) yoksa yol hatası mı, incelenmeli (N2: 26. bölüm 'ELEMENT MABEDİ' bakılacaktı, yapılmadı).
  - GÖZLEM (hata değil, bilgi): yol sonu–kale noktası mesafesi çoğu bölümde 150–240 birim; 5 (319), 6 (400), 15 (306), 21 (400), 25 (338) birimde daha uzun. 21. bölüm görüntüsüne bakıldı: yol kale kapısına varıyor, fark kale çiziminin ankraj noktasından; yol sonu görsel olarak doğru. 5/6/15/25'e ekranda bakılmadı.
  - İnceleyen (15 Ara 16:24): yol sonu güzel haber. 26/28'deki ekran içinden başlayan yollar bilinçli: resimde yol ufuktaki sisten/mabet ortasından çıkıyor; düşman 0,7 sn'de saydamdan belirir (spawnEnemy `sisten`). G16'nın kalanında 26 ve 28 başlangıcının ekran görüntüsünü al: belirme doğal mı, yoksa düşman çimenin ortasında birden mi çıkıyor? İkincisiyse B olarak yaz, yolu ben uzatırım. 5/6/15/25 yol sonu–kale farkına da bak.
  - 26/28 başlangıç bakışı (çalışan, 15 Ara): dalga başlatıp 4 ardışık görüntü (0,7 sn aralıklı ileri sarma) çekildi. KISMEN GÖRÜLDÜ: 26'da sol yolun düşmanı (Rune Guard) soldan giriyor; 28'de üst kenardan inen iskelet görünüyor (doğal). Ortadaki "sisten" belirme noktaları (26: x≈961,y≈315; 28: x≈1016,y≈242 / 1026,105) görüntüde TAM görülemedi: "NEW ENEMY" tanıtım kartı o bölgeyi kapatıyor. Düşman konumları ekranda ve oyun içi değerleri mantıklı (alt yoldaki 26: x≈947,y≈1382 ekran altı dışı). Yani "çimenin ortasında birden çıkıyor mu" sorusuna KESİN cevap yok; kart kapandıktan sonra (oyuncu "Başla"ya bastıktan sonra) belirme anı ayrı bir çekimle bakılmalı. Başlatma sırası yüzünden kart açıkken `startNextWave` çağırdım; gerçek oyunda kart önce kapanır.
  - YAPILMADI (neden): TR taraması; Sonsuz (99), Kızıl Ay, günlük meydan okuma; mekanikler (kül, heykel, mezar, yanma, örs, mabet, şafak, kemik) tek tek çalıştırılıp doğrulanmadı; her bölümde ekran görüntüsünde yazı/düğme çakışması bakılmadı (yalnız 21 ve 6'nın başlangıcı çekildi). Neden: N8 gereği G22b öncelikli. Betik: çalışan oturum klasöründe `g16.py`; istenirse repoya eklenir.
- [ ] **G17** Uçtan uca oyuncu akışı (yeni kayıt): ilk açılış → kuruluş (isim, kimlik) → öğretici 1. bölüm → zafer → harita rehberi z1..z8 sırası → 5. bölüme kadar oyna (bot ya da ileri sarma). Her adımın görüntüsü, takılma, boş ekran, iki pencerenin aynı anda açılması, geri tuşu. TR ve EN.
- [ ] **G18** Bellek sızıntısı: aynı oturumda 15 kez savaş→harita→savaş (farklı bölümler). Her turda doku sayısı ve toplam doku MB'si (`game.textures.list`), `performance.memory.usedJSHeapSize`, sahnedeki nesne sayısı. Artış varsa hangi doku/anahtar birikiyor.
- [ ] **G19** Eksik dosya (404) taraması: `zt`, `et`, `Rt`, `EFX`, ses listesi, `TABLO_VIDEO`, `KUCUKG`/`KUCUK` adreslerinin hepsini yerel sunucudan iste; 404 olanları ve hiç kullanılmayan büyük dosyaları (assets'te var, kodda yok) listele. Silme, yalnız raporla.
- [ ] **G20** Kayıt sağlamlığı: boş localStorage; bozuk JSON; eski sürüm kayıtları (version 1, alanları eksik); dil değiştirme sırasında yeniden yükleme; "tüm ilerlemeyi sil". Hiçbirinde çökme/boş ekran olmamalı. Kayıt biçimini DEĞİŞTİRME; hata varsa rapor + öneri.
- [ ] **G21** Farklı ekranlar: 844x390 (iPhone 14), 932x430, 800x360 (küçük Android), 1024x768 ve 1180x820 (iPad, 4:3). Açılış, harita, savaş, 3 pencere. Taşma/kesilme/kenara yapışma listesi.
- [x] **G22** (N1'e göre) GPU'lu makinen varsa: Chrome'da gerçek FPS ölçümü — Sisli Bataklık (10), Kızıl Pençe Limanı (16), Elementler Tapınağı (26), Kızıl Ay; 20 kule, kalabalık dalga, 1x ve 2x hız. CPU 4x yavaşlatma (DevTools throttling) ile de. Ortalama ve en kötü %1 kare süresi. 55 FPS altı her durumda hangi efekt/nesne çok (profil).
  - Sonuç (çalışan, 15 Ara): ÖLÇÜLDÜ, GERÇEK GPU. Makine: AMD Radeon RX 580 (Chrome `ANGLE ... Direct3D11`, swiftshader DEĞİL), i5-14400, Chrome headful, 932x430 @2x (canvas 1864x860), kayıt: tüm bölümler 3 yıldız. Her ölçüm: bölüm açıldıktan 9 sn sonra ~20 kule (5 tür karışık) kuruldu, 6 dalga art arda çağrıldı, 2,5 sn ısınma, sonra 12 sn `requestAnimationFrame` kare süresi (ilk 3 kare atıldı; tarayıcı 60 FPS'e kilitli, üstü ölçülemez). Doku sayısı 592–634 (artış yok).
  - | bölüm | CPU | hız | ort FPS | %99 kare (FPS) | en kötü %1 ort |
    | 10 Sisli Bataklık | 1x | 1x | 60 | 20,9 ms (48) | 23,0 ms |
    | 10 | 1x | 2x | 60 | 22,7 ms (44) | 26,2 ms |
    | 10 | 4x yavaş | 1x | 44 | 66,7 ms (15) | 88,9 ms |
    | 10 | 4x | 2x | 37 | 100 ms (10) | 119,7 ms |
    | 16 Kızıl Pençe Limanı | 1x | 1x | 60 | 17,2 ms (58) | 18,0 ms |
    | 16 | 1x | 2x | 60 | 16,8 ms (60) | 19,0 ms |
    | 16 | 4x | 1x | **24** | 150 ms (7) | 161 ms |
    | 16 | 4x | 2x | **21** | 167 ms (6) | 200 ms |
    | 26 Elementler Tapınağı | 1x | 1x | 60 | 17,1 ms (58) | 17,4 ms |
    | 26 | 1x | 2x | 60 | 16,8 ms (60) | 17,2 ms |
    | 26 | 4x | 1x | 45 | 66,8 ms (15) | 91,6 ms |
    | 26 | 4x | 2x | 40 | 83,3 ms (12) | 90,0 ms |
  - Yorum: bu makinede (1x) üç bölümde de 60 FPS, %99 kare 17–23 ms; kasma YOK. 4x CPU yavaşlatma (telefon benzetimi, ama GPU hâlâ RX 580) altında en zayıf Kızıl Pençe Limanı (16): ort 21–24 FPS, en kötü %1 6–7 FPS; 10 ve 26'da ort 37–45 FPS, %99 kare 10–15 FPS. Yani orta sınıf telefon CPU'sunda 16. bölüm riskli olabilir; ama bu bir BENZETİM, gerçek telefon ölçümü değil (telefon GPU'su ayrı).
  - Profil denemesi (bölüm 16, 4x, 8 sn CDP örnekleme): ana iş parçacığı %79 BOŞTA, %19 `(program)` (yerel/GPU beklemesi), JS işlevleri toplam ~%2 (en büyükleri Phaser `render`, `batchLine`, `update`). Bu ölçüm kare düşüşünü JS işlevlerine BAĞLAMIYOR: darboğaz JS dışı (çizim komutu/GPU senkronu ya da yavaşlatma yapaylığı) olabilir. Kanıtsız efekt suçlamıyorum, hiçbir efekt silinmedi/değiştirilmedi. İNCELENMELİ: (1) gerçek telefonda 16. bölüm 20 kuleli ölçümü (kullanıcı telefonda deneyebilir, N5'e göre önce sana soruyorum: 'telefonda bölüm 16'da kuleleri doldurup kasıyor mu?' sorusu kullanıcıya gitmeli mi, karar inceleyende); (2) Chrome DevTools Performance'ta GPU/raster süresi (headful, `--enable-gpu-benchmarking`) ile çizim komutu sayısı.
  - Düzenek: `araclar/` altına KONMADI (repoyu şişirmesin); ölçüm betikleri çalışan oturumun geçici klasöründe (`fps.py`, `prof.py`). İstenirse `araclar/fps_olc.py` olarak eklenebilir.
- [x] **G23** (N1'e göre) WebKit varsa: açılış→DEVAM ET→harita geçişi ve bir savaş WebKit'te (Safari motoru); video, ses, dokunma. iPhone'daki "DEVAM ET'te takılma" burada yeniden üretilebiliyor mu?
  - Sonuç (çalışan, 15 Ara): KISMEN. Ortam: Playwright WebKit 27.2 (Windows derlemesi), 932x430 @2x, dokunma + mobil taklidi. (1) Açılış: oyun açılıyor, yükleme çubuğu 0 → 100 ~12–17 sn sürüyor (bu PC'de; WebKit Windows yazılım çizimi, telefonu temsil etmez), `Boot` → `Opening` → `Map`. (2) Açılış videosu bu WebKit derlemesinde oynatılamıyor (özel codec yok): `Opening` video `error` yoluna düşüp `goMenu()` ile doğrudan Harita'ya geçiyor; "DEVAM ET"/Başla bekleme ekranı ve geçiş videosu (`playBurst`) HİÇ oluşmuyor, bu yüzden iPhone'daki "DEVAM ET'te takılma" BURADA ÜRETİLEMEDİ. Geri dönüş yolu hatasız: sayfa hatası yok, takılma yok. (3) Savaş: bölüm 10, 17 kule, 6 dalga: doğru çiziliyor (ekran görüntüsüne bakıldı: kuleler, düşman, HUD), pageerror/console error yok. FPS 8 (ort 130 ms): Playwright WebKit Windows'ta GPU hızlandırması yok, bu DEĞER iPhone için KANIT DEĞİL.
  - Koddan okuma (çalıştırarak doğrulanmadı): `playBurst` içinde iPhone için zaten önlemler var (1,2 sn içinde başlamazsa `flashOut`, 9 sn sonra `goMenu`, `error`/`play().catch` → `flashOut`); `playIntro`'da `locked` olayı, 15 sn zaman aşımı, sessiz başlatma var. Yani takılma 9 sn'den uzun sürüyorsa bu zamanlayıcılar çalışmıyor demektir: olası sebepler (a) `this.scene` zaman olayları sahne duraklatılmışken (iOS sekme arka plana alınınca) çalışmaz; (b) `goMenu` içindeki `gone` bayrağı ilk çağrıda `true` olup `scene.start` hiç gerçekleşmezse (fade zamanlayıcısı `this.time.delayedCall(230,…)` ölürse) bir daha çağrılamaz. İNCELENMELİ: `goMenu`'de `time.delayedCall` yerine `cameras.main.once('camerafadeoutcomplete')` ya da `window.setTimeout` yedeği; gerçek iPhone'da denenmeli (bende cihaz yok).

## İnceleyenin işleri (Opus, main; az kota)
- [ ] PR/dal incelemesi ve main'e birleştirme (her "ana hesabı uyar"da).
- [ ] G16/G22 bulgularından harita yerleşimi, kamera, denge (TABLO) düzeltmeleri.
- [ ] Mağaza hazırlığı planı (E): Capacitor + Codemagic yapılandırması, gizlilik sayfası, mağaza metinleri (TR/EN), yaş derecelendirme yanıtları — kullanıcı hesapları açtıkça.
- [x] TR logo: kullanıcı kararı, her dilde İngilizce logo (15 Ara).


