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
