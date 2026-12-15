# DEGERLENDIRME.md — İkinci göz (D1), çalışan, 15 Aralık

Kod değiştirilmedi. Bu belge bir **oyuncu + yayıncı gözüyle** yazıldı.
Her madde şu üç etiketten birini taşır, abartmamak için:

- **[GÖZLEM]** bu turda kendi gözümle, yeni kayıtla / 932x430'da ekranda gördüm.
- **[ÖLÇÜM]** önceki işlerde sayıyla ölçtüm (G22b, G26, G16, G27).
- **[VARSAYIM]** görmedim; koddan, verilerden veya genel bilgiden çıkarım. Kesin değildir, doğrulanmalı.

Bu turda **oynamadığım** yerler: bir bölümü baştan sona kazanma/kaybetme ekranı, mağaza, Taç Ağacı, Şan Salonu, Etkinlikler, günlük görev ekranları, ses. Bunlar için hüküm vermedim; "bakılmadı" yazdım.

---

## A. İlk 5 dakika (yeni kayıt, TR)

Sırayla gördüğüm akış [GÖZLEM]:

1. **Açılış:** logo animasyonu, sağ üstte küçük "Geç ›". Ardından menü: "DEVAM ET", "Haftalık Sefer açık" şeridi, English / Bilgi düğmeleri. *Not:* yeni kayıtta düğme "DEVAM ET" yazıyordu; kaydım temiz değildi, bu yüzden "YENİ OYUN" metnini **bakılmadı**.
2. **Kader seçimi** ("Kim olarak savaşacaksın?"): 3 kart, İHANET / KUŞATMA / İNTİKAM. Güçlü bir hikâye kancası. Sorun: kart metni çok küçük ve koyu zemin üstünde (yaklaşık 10–11 CSS px ≈ 1,7 mm). Seçince kart parlıyor ama "Devam" düğmesi alta küçük bir mavi kutu.
3. **Krallık adı:** hazır "Kuzeyhan" yazılı, "Dokun ve yaz" altyazısı. Düşünceli: yazmadan Devam edilebiliyor.
4. **Kahraman seçimi:** 4 kart (Aldric, Sarya, Velmora, Thorgar), Aldric'te "Yeni başlayana önerilen" rozeti. Çok iyi. Sorun: kart açıklamaları yaklaşık 9–10 px, yani telefonda okunması zor; yetenek ikonlarının adı yok.
5. **Perde kartı** ("I. PERDE · Kıvılcım"), sonra 5 balonluk Aldric konuşması + "Atla". Süre kullanıcıya bağlı; her balon dokunmayla ilerliyor.
6. **Öğretici savaş:** "Parlayan taş halkaya dokun: kule dikelim." → halkaya dokununca 2 kuleli halka menü (Gözcü 70, Kışla 80) → "Gözcü Kulesi'ni seç ve onayla." Menü sade, ilk seçimde yalnız iki kule: doğru karar.

**Nerede kafa karışabilir / sıkılabilir:**
- Hikâye tarafı 3 ekran + perde kartı + 5 balon dokunuşu (≈ 9 dokunuş) önce geliyor; ilk kule dikmeden önce oyuncu hâlâ okuyor. "Atla" var ama ilk balonda görünür değil [GÖZLEM: sağ üstte küçük bir kutu].
- Öğretici konuşma kutusu ekranın ortasında, ilk vurgulanan yuva ise haritanın **sol üst köşesinde, kaleden en uzakta**. Kutu aynı anda 3 komşu yuvayı örtüyor [GÖZLEM]. Oyuncu dokunacağı yeri bulur ama yolu/kaleyi görmeden ilk kuleyi kurar.
- Halka menü ekranın üst kenarına yakın açılıyor, üst HUD'a (can/altın/dalga) çok yaklaşıyor [GÖZLEM: ilk yuvanın menüsü HUD şeridinin hemen altında].
- İlk kuleyi kurduğunda ana iş parçacığında bir donma olması muhtemel: kule animasyon sayfaları (0,4–1,3 MB webp) o an yükleniyor ve çözülüyor, 4x CPU'da 300–475 ms [ÖLÇÜM, G27]. Telefonda "ilk kuleyi dikince oyun bir an dondu" şeklinde ilk izlenim olur.

---

## B. Çekirdek döngü

- **Kule dikme–yükseltme–dal:** halka menü; 2 kuleyle başlayıp tür açıldıkça genişliyor [GÖZLEM]. Yuvalar sabit (haritaya göre), yani Kingdom Rush tarzı. Derinlik kuleler ve yükseltmelerden gelir.
- **Kahraman:** kale yanında, halkayla işaretli [GÖZLEM]. 4 kahraman, her birinin pasif ve iki yeteneği var. Kahraman kontrolü (G24) ayrıca test edilecek.
- **Dominant strateji riski [VARSAYIM / ölçüm kısmen]:** `denge_ab` botu tek tohumla çalıştı; "iyi" bot bölüm 8'de 60–70, bölüm 12'de 27 kale hasarı aldı [ÖLÇÜM, G25a]. Okçu yığını gibi tek stratejinin baskın olup olmadığı için **çok tohumlu ve tür-kısıtlı bot** (yalnız okçu / yalnız büyü / karışık) gerekir; bu turda çalıştırmadım.
- **Kule gövdeleri üst üste biniyor:** KULE_OLCEK 1,15'te 93 çift bounding-box çakışması; 148'den düştü ama sıfırlanamıyor [ÖLÇÜM, G26]. Oyuncu açısından önde duran kule arkadakinin tabanını kısmen örtüyor, **hangi kuleye dokunacağını** seçmek zorlaşabilir (bölüm 14'te kulenin üst ~%43'ü dokunmaya kapalı).

---

## C. İlerleme ve elde tutma (ikinci gün neden geri gelirim?)

Haritada gördüklerim [GÖZLEM]: sağ sütunda **Haberci Sandığı** ("Bugün çift · 3 kaldı"), **Günün Savaşı** ("Devler Yürüyor"), **Sonsuz Kuşatma** ("16. bölümü geçince açılır"); altta 6 sekme: Kahraman, Taç Ağacı, Vakayiname, Şan Salonu, Etkinlikler (rozet 6), Ayarlar; üstte krallık adı, "Güç 1.290", 3 para birimi.

- Günlük çekiciler var (sandık, günün savaşı, haftalık sefer). Kancalar iyi; **ödül büyüklükleri ve seri (streak) mantığı bakılmadı**.
- "Güç 1.290" sayısı Hay Day/AFK tarzı "ilerliyorum" hissi verir. Ne ölçtüğü belirsiz [VARSAYIM].
- Taç Ağacı (kalıcı güçlendirme), ganimet, rün, emanet: **bakılmadı**.
- İkinci gün dönmek için en güçlü şey **hikâye + 32 bölüm + Sonsuz** gibi duruyor; bunu pekiştirmek için bildirim (yerel, Capacitor) önerilir.

---

## D. Para kazanma (yalnız tasarım düzeyi, bakılmadı)

PROJE_DURUMU.md'ye göre ödeme ve reklam (AdMob) henüz bağlı değil. Haberci Sandığı "çift" sayacı büyük olasılıkla ödüllü reklam kancası [VARSAYIM]. Öneriler:
- Reklam **yalnızca isteğe bağlı** (ödül karşılığı); bölüm arası zorunlu reklam yok. Çocuk/aile derecelendirmesiyle uyumlu (`magaza/yas_derecelendirme.md`).
- Başlangıç paketi tek seferlik, kozmetik + kolaylık (hız, kahraman rün kasası), **güç satmama** (denge bozmaz).
- "+" düğmesi elmas yanında; mağaza ekranı **bakılmadı**, fiyat/etiket doğrulaması gerek.

---

## E. Görsel, ses, his

- **Okunabilirlik [GÖZLEM]:** savaş ekranında kule, kahraman, kale çok net ve zengin; düşman ile arka plan ayrımı iyi (savaş karesi 932x430). Güçlü yanı: tek bakışta "hangi kule hangisi" (alev, buz, balista, okçu kulesi, kışla farklı silüet).
- **Efekt yoğunluğu:** hava efektleri (yağmur/kar/sis) güzel; kasma ölçümü iyi (G22b) ama anlık takılma yukarıda (A.6).
- **Küçük yazılar [GÖZLEM]:** hikâye ve kahraman kartlarında, öğretici kutusunda ve harita üstü rozetlerde 9–11 CSS px ≈ 1,5–1,8 mm. Telefon (6,7", 2400 px) için güvenli alt sınır ≈ 2,2 mm (≈ 13 px). Düğme etiketleri (Devam, Atla, Dalgayı Başlat) ise yeterli.
- **Vuruş hissi / ses:** bu turda bakılmadı (ses dosyası dinlenmedi; ücretsiz plandaki sesler "Starter planla yeniden" bekliyor).

---

## F. Rakiplerle kıyas (Kingdom Rush, Bloons TD 6, Iron Marines)

Doğrudan oynayıp karşılaştırmadım; genel tür bilgisiyle:

**Bizde eksik olabilecek 5 şey [VARSAYIM]:**
1. Bir sonraki dalganın **düşman türü önizlemesi** (KR'daki bayraklar/ikonlar).
2. Seçili kulenin **sayısal kartı** (menzil, saniyelik hasar).
3. Erken dalga çağırma ödülü / "hızlı bitir" bonusu.
4. Geri alma (kule satışında tam iade penceresi, 5 sn). *Denge etkisi var; incelenmeli.*
5. Bölüm sonunda **tek dokunuşla "sonraki bölüm"** [bu turda kazanma ekranını görmedim].

**Bizim daha iyi 5 şey:**
1. Görsel kalite ve atmosfer (yağlı-boya dokulu haritalar, hava efektleri).
2. Hikâye çerçevesi (kader kartı + kahraman konuşmaları) — KR'dan daha sinematik.
3. 34 farklı savaş alanı, her birinde farklı hava/mekanik.
4. 4 kahraman, her biri kule ailelerini farklı güçlendiriyor.
5. Haftalık sefer + Sonsuz + Günün Savaşı gibi **üç farklı tekrar oynanış modu**.

---

## G. Mağaza sayfası

**Tek cümle (TR):** *Ailenin tahtını geri al: kuleler dik, kahramanını yönet, 34 savaş alanında kaleni koru.*
**EN:** *Reclaim your throne: build towers, command a hero and defend your castle across 34 battlefields.*

**5 ekran görüntüsü (932x430, yatay):**
1. Savaş karesi: 8–10 kule + kahraman + kale, dalga başlamış, yol üzerinde düşman (kompozisyon: kule grubu solda, kale sağda, kahraman kalede; dalganın ortasında çekilmeli).
2. Kahraman seçimi (4 kart yan yana) — "kahraman kimliği" vurgusu.
3. Dünya haritası (bölüm düğümleri, Sisli Bataklık / yol) — "34 savaş alanı".
4. Hava efektli bir bölüm (fırtına/kış) — efekt zenginliği.
5. Boss anı (büyük canavar + kahraman yeteneği).
Çekim betiği E6'da.

---

## H. Esin oyunu ile karşılaştırma

**Oyun:** *Warcraft III: Reforged — Green TD PROS Remastered v4.0* (Warcraft 3 özel haritası, çok oyunculu kule savunması). Video: 36:50, YouTube kanal "TheJuggernaut". Not: yayın **144p** geldi (tarayıcı kalitesini yükseltemedi), yalnız 6 farklı andan kare aldım (başlangıç, ~%20, ~%30, ~%50, ~%80). Ses ve vuruş hissi hakkında bilgi **yok**.

**Gördüğüm [GÖZLEM]:** PC RTS motoru, sabit yaklaşık 45° üstten kamera; yol bir "şerit/labirent" (taş yol, çimen). Alt panelde klasik RTS: minimap + seçili birim portresi + 3x4 komut kartı; üstte kaynak çubuğu; sağda oyuncu sıralama tablosu ("Current Level", "LIVES 50", dört-beş oyuncu). Çok sayıda küçük birim (20–40) aynı anda yolda; kanlı leke izleri **yerde kalıyor**; "Siege Tower 18: Abomination" gibi sayısal hasar/zırh bilgisi alt kartta.

### (1) Görsel dil ve okunabilirlik
| | Esin oyunu | Biz |
|---|---|---|
| Kamera | ~45° RTS, sabit | resimsel harita, hafif yüksekten (açıyı ölçmedim) |
| Birim/kule oranı | birimler ekran yüksekliğinin birkaç %'i, çok sayıda | kule ekran yüksekliğinin %18–46'sı, düşman ~%8, boss %15–22 (G26 dünya birimi ölçümünden: ekran ≈1075 birim) |
| Yol/yuva | taş yol, yuva yok (oyuncu her yere kurar) | sabit yuvalar, kaleye bağlı yol |
| Renk | düz yeşil, düşük kontrast | zengin, sıcak/soğuk kontrast |
| Efekt | lekeler, büyü parıltıları | hava + büyü + vuruş |
Bizim güçlü yanımız: mobil ekranda büyük, okunur siluetler. Onlardan öğrenilecek: **kalıcı ölüm izi** (kan/kül/duman lekesi) oyuna "savaş yaşandı" hissi veriyor ve çok ucuz çizilir (tek doku).

### (2) Arayüz
- Onlarda tüm bilgi alt panelde (PC için); biz tek-parmak dokunma için halka menü kullanıyoruz — **mobil için doğru**.
- Onlarda seçili kulenin hasar/zırh sayıları açıkça yazılı; bizde halka menüde yalnız fiyat [GÖZLEM] → sayısal kart eksik (öneri #6).
- Düğme boyları: bizde Devam/Atla/Dalgayı Başlat büyük ve rahat; onlarda dokunmatik uyum yok.

### (3) Akış ve his
- Onlarda oyun temposu "level atlama" (1→29) ve çok oyunculu sıralama: **rekabet/işbirliği**. Bizde tek oyunculu hikâye + dalga (1/3, 1/7 vb.).
- Videonun ~%80 anında **canlı dalga yoğunluğu** (yarım düzine birim üst üste) görülüyor. Bizim savaş karemde dalga yeni başladığı için düşman yoktu; **bizim dalga yoğunluğumu bu turda ölçmedim**, kalabalık hissi önerisi (#2) bir VARSAYIM; önce yoğun bir dalgada kare alıp karşılaştırmak gerekir.

### (4) Bizde EKSİK olan, en çok fark yaratacak 10 şey
Etki / iş / görsel gerekir mi:
1. Kalıcı ölüm izi (leke/kül) — orta / M / hayır (tek doku).
2. Dalgada **kalabalık hissi** (aynı anda 15–25 küçük düşman) — yüksek? (doğrulanmadı) / M / hayır (denge incelenmeli; önce kendi yoğun dalga karemizi çek).
3. Seçili kulenin sayısal kartı (menzil, hasar/sn, hedef) — yüksek / S / hayır.
4. Sonraki dalga önizlemesi (tür ikonları) — yüksek / M / hayır (düşman portreleri hazır).
5. Hasar sayıları (kapatılabilir) — orta / S / hayır.
6. Çoklu oyuncu / arkadaş tablosu (Şan Salonu üzerine) — orta / L / hayır (ağ gerekir).
7. Büyük seviye numarası + "yaşam" sayacı vurgusu (HUD'da büyük "ev canı" gibi) — düşük / S / hayır.
8. Kaleden uzak yuva için ilk kule öğreticisinin yeri (A.6) — orta / S / hayır.
9. "Hızlandır" yanında "otomatik dalga başlat" — orta / S / hayır.
10. Ses/müzik paketi (şimdi ücretsiz plan) — yüksek / M / **evet (ses)**.

### (5) Bizim daha iyi olduğumuz yerler
- Mobil ergonomi (halka menü, büyük düğmeler, yatay 932x430'a göre yerleşim).
- Sanat yönü ve atmosfer; hava ve ışık efektleri.
- Hikâye bütünlüğü (kader kartı, kahraman portreleri, perde kartları).
- Öğretici: oyuncuyu elinden tutuyor, tek hamlede kısa açıklıyor.
- Bölüm başına farklı mekanik (kül fırtınası, mezar, örs vb.): onların haritası tek hat/labirent.

### Yan yana kare
Esin oyunu: video ~%80 anı (çok birim, sayılar, alt panel). Bizim: savaş karesi (bölüm 9, 8 kule + kahraman + kale + 2 kışla askeri, dalganın ilk saniyeleri, 932x430). Görseller repoya konmadı (N13).

---

## Öncelikli öneri listesi (en çok 15)

| # | Öneri | Etki | İş | Görsel |
|---|---|---|---|---|
| 1 | Kule animasyon sayfalarını bölüm açılışında önceden yükle/çözdür (ilk kule donması) — G27 | yüksek | S | hayır |
| 2 | Hikâye/kahraman kartı ve öğretici yazı boyunu en az 13 px'e çıkar | yüksek | S | hayır |
| 3 | Öğretici ilk yuvayı kaleye/yola yakın seç; konuşma kutusunu yuvaları örtmeyecek yere al | orta | S | hayır |
| 4 | Seçili kule sayısal kartı (menzil, hasar/sn) | yüksek | S | hayır |
| 5 | Sonraki dalga önizlemesi (tür ikonları + adet) | yüksek | M | hayır |
| 6 | Dalgada düşman yoğunluğu artırma (kalabalık hissi) — denge testiyle | yüksek | M | hayır (**incelenmeli**) |
| 7 | Kalıcı ölüm izi (tek RenderTexture) | orta | M | hayır |
| 8 | Hasar sayıları (ayarlardan kapatılabilir) | orta | S | hayır |
| 9 | Ödüllü reklam yalnız isteğe bağlı, zorunlu reklam yok; başlangıç paketi güç satmaz | yüksek | M | hayır |
| 10 | "Otomatik dalga başlat" seçeneği | orta | S | hayır |
| 11 | Yerel bildirim (Sonsuz/Günün Savaşı hatırlatma) | orta | M | hayır |
| 12 | Kule satışında kısa tam-iade penceresi (**denge, incelenmeli**) | orta | S | hayır |
| 13 | Ses/müzik tam paket (Starter plan) | yüksek | M | **evet** |
| 14 | Mağaza ekran görüntüleri otomatik çekim (E6) | orta | S | hayır |
| 15 | Bakılmayanlar için ikinci tur: kazanma/kaybetme ekranı, mağaza, Taç Ağacı, ses | yüksek | M | hayır |

## Notlar
- Test sunucusunun (`python -m http.server`, tek iş parçacıklı) yük anında `ERR_CONNECTION_REFUSED` verdiği görüldü; konsoldaki hata oyundan değil, test düzeneğinden: 2 `yetenek_*_buyu.webp`, `kare_yuva.webp`, `kimlik_commander.webp` istekleri reddedildi (G19 taramasında `ThreadingHTTPServer` kullan).
- Sunucuda "yeni kayıt" için `localStorage.clear()` yetmiyor: oyun bellekteki `P()` durumunu kayda yeniden yazıyor; temiz kayıt için `Object.assign(P(), Dt())` + `scene.start('Intro')` kullandım.

---

## I. Kullanıcının 3 başlığı (N15) — koddan çıkarıldı

Kaynak: `kaynak/oyun.js` (bölüm tablosu `ce`, dalga yöneticisi `zs`, kule `Ss`, mermi `Me`) ve oyun içinden dökülen veri. Aşağıdaki sayılar KODDAN okundu, oynayarak doğrulanmadı.

### I.1 Harita dinamikleri (32 bölüm)

**Not (N16 düzeltmesi):** aşağıdaki numaralar BÖLÜM (sefer) numarasıdır, harita dosyası numarası DEĞİL. `stage13_*` / `stage14_*` harita dosyaları (örs, mabet) 25–28. bölümlerde kullanılır; yani 13. ve 14. BÖLÜM (harita 7 ve 8'in ilk ziyareti) dinamiksizdir, `ors`/`mabet` haritaları dinamiksiz değil.

32 bölüm = 16 harita × 2 ziyaret: ilk ziyaret ("tanıtım") ve dönüş (seçim / düşen / savunma / geri al). Dönüş, aynı haritada aynı mekanikle başka hava/boss ile oynanır.

| Bölüm (harita) | Mekanik | Hava | Maden | Boss |
|---|---|---|---|---|
| 1 (1) | – | – | – | – |
| 2 (2) | – | – | – | – |
| 3 (1 dönüş) | – | gece | – | – |
| 4 (2 dönüş) | – | fırtına | – | goblinChief |
| 5 (3) | – | – | – | – |
| 6 (4) | – | – | 2 | – |
| 7 (3 dönüş) | – | kış | – | – |
| 8 (4 dönüş) | – | gece | 2 | alphaWolf |
| 9 (5) | – | – | – | – |
| 10 (6) | – | – | – | – |
| 11 (5 dönüş) | – | fırtına | – | – |
| 12 (6 dönüş) | – | kış | – | banditCaptain |
| 13 (7) | – | – | – | – |
| 14 (8) | – | – | – | – |
| 15 (7 dönüş) | – | gece | – | – |
| 16 (8 dönüş) | – | fırtına | – | garrik |
| 17 / 19 (9) | **kül fırtınası** | –/gece | – | – |
| 18 / 20 (10) | **heykel→gargoyle** | –/kış | – | –/iskar |
| 21 / 23 (11) | **mezar** | –/fırtına | – | – |
| 22 / 24 (12) | **yanma** | –/kış | – | –/iskar |
| 25 / 27 (13) | **örs** | –/gece | – | – |
| 26 / 28 (14) | **mabet** | –/fırtına | – | –/kemikKral |
| 29 / 31 (15) | **şafak** | –/gece | – | – |
| 30 / 32 (16) | **kemik** | –/fırtına | – | –/kemikKral |

**Gözlem:** Özel mekanik yalnızca 17–32'de (8 mekanik × 2 ziyaret). **1–16'da hiçbir bölümde mekanik yok**; çeşitlilik yalnız hava (gece/fırtına/kış), 2 maden (6, 8) ve dönüş bölümlerindeki boss'tan geliyor. Oyuncu oyuna girdikten sonraki ilk 16 bölümde (oyunun ilk büyük bölümü) harita "aynı" hissedebilir.

**Dinamiksiz bölümler** (mekanik yok, hava yok, maden yok, boss yok): **1, 2, 5, 9, 10, 13, 14** (hepsi ilk ziyaret). 6 yalnız maden. Her birine tek satır öneri [ÖNERİ, denge etkisi ölçülmeli, `TABLO.zor`'a dokunulmadan]:
- **1:** bilinçli sade (öğretici) — değiştirme.
- **2:** kuru çalılık: ateş kulesi vurunca tutuşur, yoldaki düşmanı yakar (yanma mekaniğinin hafif öncüsü; ilk ateş kulesi bölümü).
- **5:** yıkık köprü: tek geçitte yavaşlatma bölgesi (balista/çıkış noktası fırsatı).
- **9:** kuzgun/kartal bölümü: periyodik rüzgâr; uçan dalgada kartal kulesi menzil bonusu.
- **10:** şaman totemi: yakındaki düşmanı iyileştirir, öncelikli hedef (simyacı/goblin şaman tanıtımı).
- **13:** bataklık gazı: simyacı zehri veya ateşle patlar (kule sinerjisi).
- **14:** yol ayrımı (iki yoldan biri sırayla kapanır) — oyuncuyu yerleşimi yeniden düşünmeye iter.

Rakiplerden örnek [genel tür bilgisi, doğrulanmadı]: Kingdom Rush'ta hemen her haritanın kendine ait bir olayı/engeli var (özel tuzak, savaş alanı olayı); Bloons TD 6'da harita şekli ve engel (su, hendek, kule yasak alanı) çeşitliliği taşıyor.

### I.2 Kurulum zamanı (dalga temposu)

Dalga yöneticisi `zs` ve sahnenin `update`'i (satır ~23618–23632):
- **İlk dalga:** otomatik geri sayım **45 sn** (bölüm 1–2) / **30 sn** (diğer hepsi); oyuncu "Dalgayı Başlat"a basarak erken çağırabilir (kalan saniye × 2 altın bonusu, `Ut = 2`).
- **Dalga arası:** önceki dalganın **son çıkışından 10 sn sonra** (`Vt = 10`) sonraki dalga otomatik başlar; **saha tamamen temizlenirse bekleme 3 sn'ye (`Pa = 3`) iner**. Yani kısa bir rakip dalganın hemen ardından savunmayı yenilemek için **3–10 sn** var.
- Kule kurma şu ana kadar ANINDA (0 sn). G28b ile kurulum 1,5 sn, yükseltme 2–3 sn olursa: ilk dalgadaki 30–45 sn rahat yeter, ama dalga arası 3 sn'lik pencerede 1,5 sn'lik kurulum sığar, 2–3 sn'lik yükseltme **dalga başına yetişmez** ve yükseltilen kule (ateş etmediği için) dalgayı güçsüz karşılar. Bu, zorluğu artırır; ölçümü ayrıca yaptım (GOREVLER.md → G28b).
- Öneri [VARSAYIM]: inşa sürerken ateş etmeyen kule için dalga arası sayacı (3 sn) "tüm inşalar bitene kadar" duraklasın, ya da yükseltme süresini 2/3 sn yerine 1/1,5 sn yap.

### I.3 Kule seviye tablosu — görünüm, mermi, vuruş

10 kule türü, her biri **3 seviye + 2 dal (4. kademe) = 5 görünüm**; ayrıca 6 füzyon ×2 = 12 füzyon görünümü (toplam 20 dal + 12 füzyon çizimi).

| Kule | 1 | 2 | 3 | Dal A / Dal B | Sprite (bekle/saldırı) 1→2→3 |
|---|---|---|---|---|---|
| Gözcü (okçu) | ✔ | ✔ | ✔ | keskin nişancı / ok yağmuru | EVET, 3 ayrı sayfa seti (sağ/sol saldırı) |
| Kışla | ✔ | ✔ | ✔ | muhafız / berserker | EVET (+ asker sayısı/türü seviyeyle değişir) |
| Ejder (ateş) | ✔ | ✔ | ✔ | mancınık / nefes | EVET |
| Ayaz (buz) | ✔ | ✔ | ✔ | mühür / fırtına | EVET |
| Balista | ✔ | ✔ | ✔ | mızrak / kanca | EVET (sağ/sol) |
| Maden | ✔ | ✔ | ✔ | darphane / muhafız | EVET |
| Fırtına | ✔ | ✔ | ✔ | zincir / gök gürültüsü | EVET |
| Kartal | ✔ | ✔ | ✔ | grifon / sürü | EVET (+ "boş" sayfa: kartal kuleden uçar) |
| Simyacı | ✔ | ✔ | ✔ | veba / asit | EVET |
| Rün | ✔ | ✔ | ✔ | savaş / sarsıntı | EVET |

**Görünür fark nerede var, nerede yok** (`Me` sınıfı ve `finish`, satır ~18880–18960):
- **Kule gövdesi:** her seviyede ve her dalda **değişiyor** (ayrı bekle/saldırı sayfası). ✔
- **Mermi dokusu:** SADECE 6 tür (ok, cıvata, ateş topu, buz, büyü, iksir). Seviye 1/2/3 aynı doku; **değişmiyor**. Seviyeyle değişenler: boyut +%20 / +%40, hız +%15 / +%30, **2. seviyeden ışık izi** (parçacık), **3. seviyede parlayan çekirdek (hale)**. Bu "daha büyük/parlak" ölçekleme, farklı bir mermi tasarımı değil.
- **Vuruş efekti:** türüne göre 6 doku (`vurus_ok/ates/buz/buyu`); seviye 2/3'te boyut +%15/+%30; **3. seviyede ek halka + parıltı**. Seviyeye özgü yeni doku yok.
- **Dallar:** `dalAtes` kendi mantığıyla çalışıyor (halka, `frostImpact`, `fireImpact`); dallara özel mermi/vuruş dokusu **yok** (aynı 6 türden biri).
- **Ses:** atış sesi tür başına; seviye/dalla farklılaşıyor mu **doğrulamadım**.

**Değişmeyenler listesi ve öneri** [ÖNERİ; yeni doku gerektiren iş için ChatGPT istek metni yazılabilir]:
1. 6 mermi türü seviye boyunca aynı doku → her tür için seviye 2/3 mermi varyantı (daha çok parıltı/iz rengi) — **görsel gerekli**.
2. Dal mermi ve vuruşları ortak (okçu "keskin" ile "ok yağmuru" aynı ok) → dal başına imza efekti — **görsel gerekli** (veya mevcut halkaya renk/şekil farkı, kod).
3. Vuruş efekti seviyeyle yalnız büyüyor → 3. seviyede ek ses ve ekran sarsıntısı (hafif) — kod.
4. Kışla askerleri: sayı/tür değişiyor ✔, ama ok/mermi yok (yakın dövüş) — vuruş geri bildirimi dövüş efektinde; bakılmadı.

Kıyas örnekleri [genel bilgi, doğrulanmadı]: Kingdom Rush'ta kule seviyeleri ve dalları (ör. okçu → keskin nişancı) farklı görünüm VE farklı mermi/animasyon taşır; Bloons TD 6'da her yükseltme kademesi görsel olarak da kulede (ve mermi dokusunda) görünür. Green TD gibi WC3 haritalarında yükseltmeler çoğunlukla yeni birim modeli/yetenek efekti (büyü parıltısı) ile gösterilir.
