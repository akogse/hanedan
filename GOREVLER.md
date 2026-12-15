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
- [ ] **G1** `ekran/` klasörünü daldan çıkar (`git rm -r ekran`), `.gitignore`'a `ekran/` ekle. (PR #1 birleştirilmeden önce şart.)
- [ ] **G2** Yükleme ekranı: çubuk (alt kenarı SH-188) ile ipucu levhası (üst kenarı SH-176) arası 12 birim; KALITE_STANDARDI gruplar arası en az 24 ister. Mühür–yüzde–çubuk–levha dizilişini standarda göre yeniden aralıkla; levha ekranın altına 16 birimden fazla yaklaşmasın. En uzun ipucuyla (EN `yuk.ip.0`, iki satır) bak.
- [ ] **G3** Kahraman paneli taşması (önceki turda bulduğun).
- [ ] **G4** Kule yarıçap menüsünün sol kenarda kesilmesi: menü ekran kenarına yakın kulede ekran içine kaymalı; sağ, üst ve alt kenarlarda da aynısını dene (kuleler artık %35 büyük, `KULE_OLCEK`).
- [ ] **G5** Bulduğun diğer hatalar: önce bu dosyaya madde olarak ekle (G6, G7...), sonra sırayla yap.

## İnceleyen oturumun işleri (çalışan oturum dokunmaz)
- [x] 15. harita (bölüm 29, 31) kule yerleri: geniş bantla yeniden (yola ortalama uzaklık 185 → 172, en uzak 303 → 270 altı); yeni yuvalarla kale kaybı 29: 1104 → 716, 31: 131 → 55 (zor 1). zor 0.7 korundu (eski: 240 ve 6).
- [x] Bölüm mekaniği yerleri: örs (13. harita ilk ve dönüş) demirhanenin yanına (`TABLO.ors`), mabetler (14. harita ilk ve dönüş) resmin kristal/ateş öğelerine (`TABLO.mabet`); kule yerleri bunlardan kaçacak şekilde yeniden kuruldu.
- PR incelemesi ve main'e birleştirme.
