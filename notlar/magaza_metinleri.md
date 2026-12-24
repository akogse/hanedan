# Mağaza metinleri (H5, 17 Ara, çalışan) — koddaki gerçek davranışa göre kontrol

Metinlerin asıl taslağı `magaza/metinler.md`, form yanıtları `magaza/yas_derecelendirme.md`. Burada yalnız denetim sonucu ve açık işler var.

## Ölçülen karakter sayıları (hepsi sınır içinde)
| Alan | TR | EN | Sınır |
|---|---|---|---|
| Ad / Play başlığı | 29 | 29 | 30 |
| Alt başlık | 29 | 28 | 30 |
| Anahtar kelimeler | 82 | 83 | 100 |
| Tanıtım metni | 127 | 129 | 170 |
| Play kısa açıklama | 54 | 61 | 80 |
| Uzun açıklama | ~1400 | ~1450 | 4000 |

## Gizlilik: "Veri toplanmıyor" BEYAN EDİLEMEZ
Uygulamada Google AdMob (`@capacitor-community/admob`) var: reklam kimliği ve IP'den yaklaşık konum işlenir, izin verilirse izleme yapılır. Oyunun kendisi sunucuya veri göndermez. App Store etiketi ve Play "Veri güvenliği" `yas_derecelendirme.md` tablosundaki gibi doldurulmalı ("Data Used to Track You": evet, ATT ile). `gizlilik.html` bununla tutarlı.

## Yaş derecelendirme
`yas_derecelendirme.md` yanıtları kodla uyumlu. Oradaki "olasılıklar gösterilecek" şartı YAPILMIŞ: ganimet yeniden zarında "ⓘ Olasılıklar" var (`gan.olasilikIc`).

## Yayından önce açık işler (karar / bilgi gerektirir)
- KULLANICI: gerçek AdMob uygulama ve reklam birimi kimlikleri. Şu an `REKLAM_KIMLIK.deneme = true` ve Google'ın deneme kimlikleri.
- KULLANICI: App Store Connect / Play'de satın alma ürünleri ve abonelik tanımları (fiyatlar oyundaki değerler yalnız örnek).
- KOD (öneri): iOS izleme izni metni (`NSUserTrackingUsageDescription`, codemagic.yaml) yalnız İngilizce; Türkçe yerelleştirme eklenmeli.
- KONTROL: açıklamadaki "Çevrimdışı oynanır" oynanış için doğru; reklam ve satın alma bağlantı ister. İstenirse cümleye eklenir.
- KARAR: mağaza ekran görüntüsü seçimi ve başlık yazıları.


---
# H5 yenileme (24 Ara, kol B) — TASLAK, yalniz dosya; hicbir magazaya/hesaba dokunulmadi

## SAHNE OKUMASI
`magaza/metinler.md` ve `magaza/veri_beyani.md` kodla bugun de uyumlu: 10 kule (`oe`), 4 kahraman (`he`), 32 sefer bolumu (`ce`), +Sonsuz ve Kizil Ay = 34 harita, zorluk adlari (Kahramanca/Demir, EN Heroic/Iron), Haftalik Sefer, Sonsuz Kusatma, Habercisiz Kralik ve Hanedan Uyeligi (aylik abonelik) kodda var; gizlilik sayfasi (21 Ara) Sentry hata raporunu da anlatiyor, yani "Veri toplanmiyor" beyani HALA verilemez. Eksik olan iki sey: abonelik aciklama metni (Apple 3.1.2 gereksinimi) ve Kizil Ay'in listede gorunmemesi.

## Kodla dogrulanan iddialar (24 Ara, n323-kold 499d5fbb)
| Iddia (metinler.md) | Kod | Durum |
|---|---|---|
| 10 kule turu | `Object.keys(oe)` = archer, barracks, fire, frost, ballista, mine, storm, eagle, alchemist, rune | dogru |
| 4 kahraman | `he` = aldric, sarya, velmora, thorgar | dogru |
| 32 bolum | `ce.length` = 32 | dogru |
| 34 savas haritasi | 32 + Sonsuz (99) + Kizil Ay (199) | dogru |
| Kahramanca ve Demir zorluklari, Haftalik Sefer, Sonsuz Kusatma | `mode.kahramanca/demir/haftalik`, `map.endless` | dogru |
| Zorunlu reklam yok, yalniz odullu | veri_beyani/gizlilik ile ayni | dogru |
| Cevrimdisi oynanir | oyun yerel; reklam ve satin alma baglanti ister | dogru, cumleye "reklam ve satin alma icin baglanti gerekir" eklenebilir |
| Veri toplanmiyor | AdMob + Sentry hata raporu | **beyan edilemez** (Apple: Data Used to Track You=Device ID yalniz ATT izniyle; Diagnostics>Crash Data; Play: toplaniyor+paylasiliyor) |

## EKLENECEK TASLAK 1: abonelik aciklamasi (iki magaza aciklamasinin sonuna)
- TR: Hanedan Uyeligi (istege bagli) aylik otomatik yenilenen bir aboneliktir; fiyat satin alma ekraninda magazanin gosterdigi yerel fiyattir. Donem bitmeden en az 24 saat once magaza hesabi ayarlarindan iptal edilmezse kendiliginden yenilenir. Kullanim Sartlari ve Gizlilik Politikasi baglantilari uygulama ici magazada ve mağaza sayfasinda yer alir.
- EN: Hanedan Membership (optional) is an auto-renewing monthly subscription; the price is the local price shown by the store at purchase. It renews automatically unless cancelled at least 24 hours before the end of the period, in your store account settings. Terms of Use and Privacy Policy links are in the in-game store and on this page.
- Karar gerektirir: ingilizce urun adi "Hanedan Membership" mi, yoksa oyunun EN adi mi? (`mg.muhur` EN karsiligi teyit edilmeli: kodda TR "Hanedan Uyeligi").
- Kullanim Sartlari URL'si Apple icin aciklamada gerekir; `magaza/kosullar.md` yayinlanmis bir adrese konmali (karar: kullanici, GitHub Pages).

## EKLENECEK TASLAK 2: Kizil Ay cumlesi (uzun aciklama, "Bitmeyen meydan okuma" bolumune)
- TR: Yuz yilda bir dogan Kizil Ay'in ozel savasi da seni bekliyor.
- EN: A special battle under the once-in-a-century Red Moon awaits.
- Dayanak: `kizilay.ad`/`kizilay.olay` (oyun.js 5418-5419, 6797-6798). Not: Kizil Ay bolumunun acilis kosulu `kizilAyAcik()`; "her zaman acik" izlenimi vermesin diye "ozel" kelimesi bilincli.

## Karakter sayilari (yeni cumleler dahil, sinir icinde)
TR uzun aciklama ~1400 + ~330 (abonelik) + ~60 = ~1800 < 4000; EN ~1450 + ~330 + ~65 = ~1850 < 4000. Diger alanlar degismedi (tablo yukarida).

## Karar bekleyenler (KULLANICI; ben yapmadim)
1. Gercek AdMob uygulama ve reklam birimi kimlikleri (`REKLAM_KIMLIK.deneme = !0`, oyun.js ~14983, Google deneme kimlikleri).
2. App Store Connect ve Play Console'da urunlerin/abonelik tanimlarinin acilmasi (fiyat onerisi `magaza/fiyatlar.md`).
3. iOS izleme izni metni yalniz Ingilizce (`codemagic.yaml` satir 62-63); Turkce yerellestirme istenirse InfoPlist.strings eklenmeli.
4. Ekran goruntusu secimi ve basliklari (H4 kusurlari duzelmeden ilk iki kare icin bolum 32'yi secmeyin: yan seritler, bkz. h4_kalite_turu.md).
5. Yas derecelendirme anketi `magaza/yas_derecelendirme.md` ile ayni; "olasiliklar gosterilecek" sarti yapilmis durumda (`gan.olasilikIc`).
