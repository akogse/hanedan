# N139 test sonuçları (21 Aralık 2026)

Firebase Local Emulator Suite çalıştırıldı (N149-3): firebase-tools 16.0.1, Firestore emülatörü 1.23.0, taşınabilir
Temurin JRE 25.0.5 (firebase-tools 16, Java 25 ister). Proje kimliği `demo-hanedan`; gerçek projeye bağlanılmadı, dağıtım yok.

| Sınama | Komut (`sunucu/`) | Durum |
|---|---|---|
| Birim sınamaları (sahte db) | `npm test` | 38/38 |
| Firestore güvenlik kuralları | `npm run kurallar` | 5/5, emülatör |
| 28 Cloud Function: Auth + Firestore + Functions | `npm run islevler` | hepsi geçti, emülatör |
| App Check zorunluluğu (belirteçsiz çağrı reddi) | `APP_CHECK=1 npm run islevler` | geçti, emülatör |
| Yük/yarış 200 oyuncu, 3 tohum | `npm run yuk:emulator` | değişmezler sağlandı, istemciye ulaşan çakışma 0 |
| Zamanlanmış 3 işlev | `islevler` içinde `.run()` | emülatör db'sine karşı geçti; zamanlayıcının tetiklemesi sınanmadı |
| FCM gönderimi | sahte `send` | gerçek FCM **sınanmadı** (emülatörü yok, proje ister) |
| Sorgu dizinleri (`firestore.indexes.json`) | | **sınanamadı**: emülatör dizin şartı aramaz |
| App Attest / Play Integrity, belirteç imzası | | **sınanamadı**: emülatör imza doğrulamaz |
| Remote Config şablonu | | yalnız JSON ayrıştırıldı |
| Dağıtım | | yapılmadı |

## Emülatörün bulduğu ve düzeltilen hatalar
1. **`davetKodum` her çağrıda `internal` veriyordu** (üretimde de verirdi): sarmalayıcı 5. parametre olarak `auth` geçiyor,
   `davet.kodum` onu rastgele sayı üreteci sanıyordu. `functions/index.js`; sınama `sarmalayici.test.js` içine eklendi.
2. **Aynı ittifaka aynı anda katılma "Transaction lock timeout" ile düşüyordu** (200 oyunculu yük, 8 yinelemeye rağmen).
   Admin SDK okurken belgeyi kilitler. Ortak belgeye giden `katil`, `vurusBitir`, lig yerleştirme ve `davetKullan` artık
   süreç içinde sıraya giriyor (`servis/ortak.js sirayla`); sunucu ABORTED'ı `aborted` olarak döndürüyor (istemci yineler).
   **Sınır:** sıra süreç başınadır; birden çok örnek (en çok 10) yine yarışır ve yük betiği tek süreçtir, bunu sınamaz.
   Emülatörün kilit davranışı da üretimle birebir değildir.

## Emülatör yük çıktısı (200 oyuncu, varsayılan tohum)
```
sureSn 46.8 · istek 3343 · istek kaybı 252 · yanıt kaybı 292 · çift gönderim 420 · istemci yinelemesi (ABORTED) 0
en uzun çağrı (ms): davetKullan 10997, profil 4797, vurusAc 4274, denemeBitir 3926 (tohum 7: 6781), katil 708
```
Süreler 200 isteğin aynı anda tek makinedeki emülatöre yığılmasını ölçer; üretim gecikmesi değildir. `davetKullan`
aynı koda 199 istek sıraya girdiği için en uzundur. Sıraya alma tek süreçli sahte db koşusunu yavaşlattı (600 oyuncu: 23 sn -> 87 sn): ortak belge başına iş artık tek tek yürür.

## Yük betiğinin kapsadığı
Aynı anda boss vuruşu; istek kaybı ve yanıt kaybı (aynı istekId ile yineleme); çift gönderim; saat hilesi; uydurma özet/puan;
ittifak kapasitesi ve davet tavanı yarışı; lig kapanışının aynı anda iki kez çalışması.

## Betiğin yakaladığı
Aynı deneme isteği aynı anda iki kez gidince sahte db "hak bitti" döndürdü. Neden sahte db idi: bayat okumadan doğan hatayı
yeniden denemiyordu (gerçek Firestore transaction'ı tutarlı okur). Sahte db düzeltildi; emülatörde ayrıca doğrulanmalı.

## Ölçek uyarısı (gerçek Firestore'da doğrulanmalı)
Çakışmaların çoğu iki ortak belgede: ittifak boss can barı ve haftalık lig sayacı (`lig_sayaclari`). Betik herkesi aynı anda
gönderdiği için bir transaction 106 denemeye kadar çıktı (600 oyuncu). Gerçek admin SDK kilitle sıraya alır, bu sayılar birebir
karşılık gelmez; ama Firestore'da tek belgeye sürekli yazma saniyede yaklaşık 1 ile sınırlı önerilir. Boss belgesi ittifak başınadır
(en çok 30 kişi). Lig sayacı bütün oyuncularındır: pazartesi yoğunluğu büyürse sayaç parçalanmalı (shard).

## Skor doğrulamanın sınırı
Oyun `Math.random` kullanır ve girdi kaydı tutmaz; savaş sunucuda yeniden oynatılamaz. Sunucu puanı kendisi hesaplar ve özeti
"bu senaryoda, bu sürede mümkün mü" diye denetler. **Bekleyip sınırlar içinde uydurulmuş kusursuz bir özet kabul edilir** (yalnız
`supheli` işareti alır). Boss hasarı da yalnız süre ve tavanla sınırlıdır. Gerçek koruma için tohumlu ve kayıtlı simülasyon gerekir.

## Son yük çıktısı (240 oyuncu)
```
SONUÇ: bütün değişmezler sağlandı (SAHTE bellek içi db; emülatör değil)
{
  "oyuncu": 240,
  "hileci": 24,
  "ittifak": 7,
  "ligGrubu": 8,
  "bossToplamHasar": 3305000,
  "sureSn": 12.031,
  "ag": {
    "istek": 4107,
    "istekKaybi": 324,
    "yanitKaybi": 304,
    "ciftGonderim": 497
  },
  "reddedilen": {
    "dolu": 30,
    "skor_cok_hizli": 6,
    "skor_fazla_oldurme": 6,
    "skor_eksik_oldurme": 6,
    "skor_saat": 6,
    "hak_bitti": 240,
    "uye_degil": 145,
    "boss_hak_bitti": 210,
    "uygunsuz": 27,
    "tavan": 219
  },
  "transaction": {
    "islem": 3705,
    "cakisma": 20997,
    "enCokDeneme": 49,
    "besiAsan": 1099
  }
}
```

## 600 oyuncu (tohum 9)
```
SONUÇ: bütün değişmezler sağlandı (SAHTE bellek içi db; emülatör değil)
{
  "oyuncu": 600,
  "hileci": 60,
  "ittifak": 17,
  "ligGrubu": 18,
  "bossToplamHasar": 8104000,
  "sureSn": 23.43,
  "ag": {
    "istek": 10208,
    "istekKaybi": 783,
    "yanitKaybi": 786,
    "ciftGonderim": 1197
  },
  "reddedilen": {
    "dolu": 90,
    "skor_cok_hizli": 15,
    "skor_fazla_oldurme": 15,
    "skor_saat": 15,
    "skor_eksik_oldurme": 15,
    "hak_bitti": 600,
    "uye_degil": 444,
    "boss_hak_bitti": 510,
    "uygunsuz": 67,
    "tavan": 579
  },
  "transaction": {
    "islem": 9025,
    "cakisma": 71286,
    "enCokDeneme": 109,
    "besiAsan": 2819
  }
}
```
