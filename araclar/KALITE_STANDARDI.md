# Hanedan Kuşatması · Kalite standardı

Her ekran, her efekt ve her denge değişikliği bu standarda göre teslim edilir (`TESLIM_KONTROLU.md` ile birlikte).
Ölçüler oyun birimiyle verilir: ekranın yüksekliği 1080 birim. iPhone 14 Pro Max yatayda 430 pt yüksek, yani
**1 pt ≈ 2,5 birim**.

## 1. Yazı
| Tür | En küçük | Önerilen |
|---|---|---|
| Açıklama, hikâye, ipucu (gövde) | 34 (13,5 pt) | 36–40 |
| Etiket, düğme yazısı, ikincil bilgi | 30 (12 pt) | 32–36 |
| Sayaç ve rozet sayısı (tek kelime/sayı) | 28 (11 pt) | 30+ |
| Başlık | 44 | 48–60 |

- Sığmayan yazı **küçültülmez**. Önce yazı kısaltılır, sonra düzen değişir (satır, sayfa, sekme).
- Bir açıklama satırı en çok yaklaşık 45 karakter. Bir blok en çok 3 satır; fazlası ayrı sayfa ya da "ayrıntı" dokunuşu.
- Satır sonu kelime ortasında, tek kelimelik son satırla (dul satır) ya da noktalama başında kalmaz.
- Koyu zemin üzerinde açık yazı; zemin karışıksa gölge ya da koyu levha. Kontrast en az 4,5:1.

## 2. Sayfa yoğunluğu
- Bir ekranda tek ana iş vardır; en çok 5 bilgi grubu. Fazlası sekmeye, ikinci sayfaya ya da dokununca açılan ayrıntıya gider.
- Aynı bilgi iki yerde yazılmaz.
- Her grup arasında en az 24 birim boşluk, kap kenarına en az 24 birim iç boşluk.

## 3. Kaplar ve ahenk
- Kap içeriğe göre biçilir; içerik kaba sıkıştırılmaz, kabın içinde boşlukta yüzmez.
- Süslü parçalar (köşe, halka) gerilmez; yalnız düz orta parça uzar.
- Aynı türden kaplar (kartlar, düğmeler) bir ekranda aynı ölçüde.

## 4. Dokunma
- Dokunulan her şey en az 110 × 110 birim (44 pt). Yan yana iki düğme arasında en az 20 birim.
- Kenara 60 birimden yakın düğme konmaz (çentik ve yuvarlak köşe).

## 5. Savaş ekranı
- Açılışta haritanın tamamı görünür; parmakla yakınlaşılır.
- Kuleler, birimler, kale aynı ölçek mantığında: kule kaidesi ≈ inşa yuvası; kale en büyük yapı.
- Saldırı ve bekleme animasyonunda kaide yerinden oynamaz (en çok 3 birim; `kayma2.py` ölçer).
- Efektler oyunun ressam dilinde: tam ekran renk çakması yok, düz renkli daire ya da kare parçacık yok;
  hasar geri bildirimi kısa ve yerel (toz, taş, kısa sarsıntı).

## 6. Denge
- Test oyuncusu (`/tmp/tst/bot.js`, "uzman") her bölümü hedef bandında bitirir (bkz. `araclar/sefer_dalga.py`, `denge_k.json`).
- Tek kule türüyle (okçu yığını) 5. bölümden sonra kazanılmaz.
- Duvar bölümleri (8, 16, 24, 32) uzmanı zorlar; arada nefes bölümleri.

## 7. Teslim
- Her değişen ekran TR ve EN, en kısa ve en uzun içerikle 932×430'da görüntülenir ve gerçekten bakılır.
- Sayfa hatası yok; `node --check kaynak/oyun.js` temiz; derleme temiz.

## Bellek ve düşük donanım (16 Ara, kullanıcının isteği: "çok daha düşük işlemcili telefonlarda da açılacak")
Hedef cihaz: en zayıf desteklenen telefon (iPhone 8 / SE 2 sınıfı, 2–3 GB RAM; Android 3 GB RAM, orta-alt işlemci).
- **Bellek bütçesi (Phaser doku toplamı, w×h×4):** açılış ≤ 200 MB, dünya haritası ≤ 250 MB, savaş ≤ 350 MB. Aşan teslim edilmez.
- Her sahne yalnız kendi görsellerini yükler, çıkarken bırakır. Açılışta "hepsini yükle" yok.
- Açılış → harita → savaş → harita döngüsü 3 kez: bellek her turda aynı yere iner (sızıntı yok).
- Kasma ölçümü 6x CPU yavaşlatmada da yapılır (4x yetmez); p99 kare ≤ 50 ms hedef.
- Yeni görsel eklerken: ekrandaki en büyük boyundan büyük çözünürlük yok; dokunun bellekteki MB'ı teslim notuna yazılır.
