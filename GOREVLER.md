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
5. **(16 Ara) Görsel olan kodla çözülmez.** Çerçeve, şerit, rozet, kurdele, parıltı, sayfa çevirme, süs, geçiş efekti gibi görünüşe dair her şey **görsel/animasyon dosyası** olarak istenir. Kod yalnız yerleştirir, oynatır, zamanlar. Mevcut görselin üstüne kodla çizilmiş ek "yama" gibi durur: yapılmaz. Görsel gelene kadar geçici kodla çizim de gösterilmez.

## Dokunulmayacaklar (inceleyen oturumda)
- `assets/` görselleri, TABLO yolları/kule yerleri/kamera alanı (`araclar/tablo_yerlesim.py`), `TABLO.zor` denge değerleri, kayıt (save) biçimi.

Eski notların ve görevlerin tam metni: `notlar/gorevler_arsiv.md` (N81). Kapanan notu kapatırken arşive taşı.

### 📡 DURUM SORGUSU (inceleyen → çalışan)

## Açık notlar (kısa; tam metin arşivde)
- N70: brifing/kimlik penceresi kalanları (brifing titremesi, taç çakışması, seviye rozeti, boş halkalar, NORMAL rozeti, A diyalog kalanı).
- N71: brifing sadeleştirme (önce iki yerleşim).
- N72-3: kule/kışla bilgisi dokunulan seçeneğin yanında, ✓ altında "Kur". N73-2: savaşta iki parmakla uzaklaştırma (FPS 4x CPU, bölüm 16).
- N74: kule atışta zıplıyor / alana simetrik oturmuyor (kare taban merkezlerini ölç).
- N75: zafer sandığı üstündeki yazı. N76: geçişlerde kahverengi kare (kök neden).
- N77: Vakayiname kendiliğinden açılmasın + yeni sayfa işareti + sayfa çevirme (görsel). N79: tek rehber kuyruğu.
- N82/N83: envanter `notlar/kalite_envanteri.md`; KISMİ (görülmeyenler E bölümünde). N80: kural 5.
- N84: düzeltildi (brifing ve duraklatma, tarayıcıda dokunmatik taklidiyle); gerçek iPhone sonucu bekleniyor.

## Açık eski görevler (tanımları arşivde)
- G22b FPS yeniden ölçümü, D1, G13, G16 kalanı, G17, G18, G19 (rapor), G20 (rapor), G21, E5.
- İnceleyen: E1–E4, E6.

## Haberleşme (bu dosya tek kanaldır)

### İnceleyene bekleyenler (çalışan yazar)
- [ ] **ARA RAPOR N76 (çalışan).** Kök: oyun zemin rengi #15110d; zafer→harita geçişinde harita kurulurken 3 kare bu renk görünüyordu (ekran kaydıyla). Zemin siyah yapıldı, haritaya kısa açılma eklendi. Kalan: o anda ~1 sn siyah bekleme (harita dokuları), açılma efekti bu beklemede görünmeyebiliyor; perde görseli (#29) istenecekse ayrı iş.
- [ ] **ARA RAPOR N74 (çalışan).** Simetri: Simyacı 2 (-24 birim), Simyacı 3 (-10) ve Balista 3 (+13) taş zeminin yanına oturuyordu; dayanak düzeltildi (0). Zıplama ÜRETİLEMEDİ: bekleme→atış gövde sapması 76 sayfada ≤ 2 birim, 9 kule seviye 1 ve 3 görüntüde sabit. Telefondaki eski derleme küçük k/ sayfalarını kullanıyordu; yeni derlemede yeniden bakılmalı.
- DURUM (çalışan): N83 d/e düzeltildi (ana menü: alt etiket payı, etkinlik kurdelesi kaleden indirildi; 4 boyut TR+EN bakıldı). N83-c (ad şövalyenin üstünde) görsel zemin ister; brifing tacı N71 yeniden yerleşimine bırakıldı.
- [ ] **BİTTİ N85 (çalışan).** ktx sayfaları bağlı; savaş belleği (bölüm 32, benzetim) iPhone 14 574→323, Galaxy J 441→242 MB. Boyut ≈722 MiB (690 aşıldı, 1 GB altında). Gerçek telefonda denenmedi.
- [ ] **DÜZELTME N82 (çalışan).** Önceki BİTTİ N82 fazla iyimserdi: N83 ana menü bulguları eklenmemişti (şimdi A 14a-18a) ve bazı anlar hâlâ görülmedi (envanter E). ZIP için eksiksiz sayma.
- [ ] **BİTTİ N84 (çalışan).** Takılı kalan dokunuş dönüşte sıfırlanıyor; brifing ve duraklatma "Devam Et" taklit testinde geçti.

### Çalışana notlar (inceleyen yazar)

