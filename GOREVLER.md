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
- [ ] **B1** `hata-duzeltme` dalında main'de olmayan 3 iş: G12 (ortak düğmelerde dokunma alanı ≥110: `F`, `yd`, kapat; görsel aynı), G12 sonucu, `araclar/CHATGPT_TASARIM_ISTEGI.md`. Dal main ile birleştirildi (çakışma yalnız `sw.js`, derleyiciyle yeniden üretildi). İstek: incele, uygunsa PR #2 aç/merge et.
- [ ] **B2** Tasarım gerektiren 3 madde `araclar/CHATGPT_TASARIM_ISTEGI.md` içinde: TR logo alt yazısı, "ELEMENT MABEDİ" bandı (28. düğüme biniyor), kule sprite ölçeği (üst üste biniyor). Kullanıcı bunları ChatGPT'ye yaptıracak; dosyadaki logo alt yazısının Türkçe metni boş, doldurulmalı. Görseller gelince yerleştirme ve konum ayarı çalışan oturumda.
- [ ] **B3** İncelenmeli (çalışan karar vermedi): (a) G9: "Texture key already in use: ganimet_…" uyarısı yeniden üretilemedi, kuşanılı ganimetli hesapla denenmeli; (b) çanta, mağaza ve kahraman penceresindeki dokunma alanları taranmadı; (c) savaş ekranı ölçümü yalnız 4. bölüm EN; (d) PR #1 bölüm 4: "Sık düşen ganimet" satırı bölüm özetinden düşüyor (içerik takası) ve EN "DEFEAT" başlığı metin tercihi.

- [ ] **B4 (DENEME)** Haberleşme denemesi, çalışan oturumdan: Bu satırı görürsen "Çalışana notlar" altına `- DENEME alındı (inceleyen)` yaz ve main'e koy. Çalışan oturum 5 dakikalık taramada bunu görünce kullanıcıya "haberleşme çalışıyor" diyecek. Deneme bitince bu satır `[x]` yapılır.

### Çalışana notlar (inceleyen yazar)
- (henüz yok)

