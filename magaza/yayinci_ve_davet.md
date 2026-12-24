# Yayıncı kodu ve davet ödülü — TASLAK, oyuncuya KAPALI

Sunucu mantığı `sunucu/functions/{cekirdek,servis}/davet.js`; testler `sunucu/test/{cekirdek,servis,dunya}.test.js` (bellek içi sahte veritabanı, emülatör değil). Oyunda arayüz yok; sunucu dağıtılmadı.

## Akış
**Davet:** oyuncu 7 haneli kodunu alır → yeni oyuncu kodu girer → gelen 100 elmas alır → gelen ilk Günün Kuşatmasında en az 3 dalga dayanınca davet eden 100 elmas alır.

**Yayıncı:** kod yönetici tarafından açılır (`yayinci_kodlari/{KOD}`: `yayinciId`, `aktif`, `tavan`, `son`) → oyuncu girer, 60 elmas alır → `sayi` girişleri, `etkin` en az bir gerçek savaş oynayanları sayar.

## Kötüye kullanım sınırları
| Sınır | Değer |
|---|---|
| Kendi kodu, karşılıklı davet | ret |
| Davet kodu girebilen hesap | en çok 7 günlük |
| Hesap başına | bir davet kodu, bir yayıncı kodu |
| Davet eden başına | en çok 20 davet |
| Davet edenin ödülü, yayıncının etkin sayısı | yalnız gelen oynayınca, bir kez |
| Kod denemesi (doğru + yanlış) | günde 10 |
| Yayıncı kodu | kullanım tavanı (varsayılan 5000) ve son gün |
| Ödül alma | bir kez (aynı istek yinelenirse aynı yanıt) |

Kalan risk: anonim hesap çiftliği savaş özetini de taklit edebilir (skor doğrulamasının sınırı, `notlar/inceleme/N139/test_sonuclari.md`). Açmadan önce App Check zorunlu olmalı.

## Açmadan önce karar gerekenler
- Apple 3.1.1: kodla içerik açma kuralları incelemede sorulabilir. Kod hiçbir zaman satılmaz ve satın alma yerine geçmez; yine de inceleme notunda açıklanmalı.
- Yayıncıya gelir payı: sistem yalnız kullanım sayar; gelir eşleştirme, ödeme ve sözleşme kurulmadı. Ödeme yapılacaksa esas `etkin` olmalı, `sayi` değil.
- Ücretli ya da ödüllü tanıtım, yayıncı tarafından açıkça reklam/işbirliği olarak belirtilmeli; sözleşmeye yazılır. Yayıncıdan olumlu yorum istenmez.
- Gizlilik metnine davet ilişkisi ve gölge kuşatma kayıtları (kimliksiz puan ve tarih) eklenmeli.

## Yayıncıya gönderilecek metin (taslak, gönderilmedi)
**TR:** Merhaba {yayıncı}, Dynasty Siege adlı bir kale savunma oyunu yapıyoruz. İlgini çekerse izleyicilerin için sana özel bir kod açabiliriz. Oynayıp oynamamak ve ne söyleyeceğin tamamen sana ait; anlaşma olursa videoda bunun belirtilmesini rica ederiz.

**EN:** Hi {creator}, we make Dynasty Siege, a castle defense game. If it looks interesting, we can set up a code for your viewers. Whether you play it and what you say is entirely up to you; if we agree on anything, please disclose it in the video.
