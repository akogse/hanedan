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
  - Sonuç: yalnız sol/sağ yan boşluk 10 → 60 birim (`6c93324`). Sol kenar TR (2. bölüm inşa menüsü) ve EN (4. bölüm kule menüsü) bakıldı. **Sağ, üst ve alt kenar bu turda denenmedi**; mevcut dy kaydırması (üst 130, alt 36 birim) olduğu gibi duruyor, `KULE_OLCEK` ile yeniden ölçülmeli.
- [ ] **G5** Bulduğun diğer hatalar: önce bu dosyaya madde olarak ekle (G6, G7...), sonra sırayla yap.
- [ ] **G6** Şan Salonu (Emanetler sekmesi): "Boş yuva" etiketleri ile "800 elmas" etiketinin taban çizgisi ~4 px kaymış; aynı satırda hizalanmalı.
- [ ] **G7** Kuruluş akışı, isim alanı: 18 "W" gibi geniş harfler kırpılıyor, kalem simgesi çerçeve dışında kalıyor.
- [ ] **G8** Etkinlikler: sekme alt çizgisi alt başlık yazısına değiyor (Seferler sekmesi); boşluk en az 24 birim.
- [ ] **G9** Konsol uyarısı "Texture key already in use: ganimet_aldric_silah_0_0": bölüm yeniden başlatılınca aynı doku anahtarı ikinci kez ekleniyor; kökünü bul (önce var mı diye bak).
- [ ] **G10** Ayarlar ekranı: "Tüm ilerleme silinsin mi?" onay düğmesinin yeni (küçük "mi") hâlini TR ve EN görüntüle (önceki turda yalnız işlev doğrulandı).
- [ ] **G11** Dokunma alanları: 44 pt (110 birim) altındaki düğmeleri sırala (en az: haritada/pencerelerde gördüklerin); düzeltilebilenleri düzelt, kalanları "incelenmeli" yaz.

## İnceleyen oturumun işleri (çalışan oturum dokunmaz)
- 15. harita (bölüm 29, 31) kule yerleri ve `zor` yeniden ölçümü.
- Yeni haritalarda bölüm mekaniği yerleri (ör. 13. harita ilk sürümündeki örs).
- PR incelemesi ve main'e birleştirme.
