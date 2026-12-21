# N139 test sonuçları (21 Aralık 2026)

**Emülatör KULLANILMADI** (bu makinede Java yok, kurulmadı). Aşağıdaki servis ve yük sonuçları, Firestore API'sinin bir alt kümesini
taklit eden bellek içi sahte veritabanına (`sunucu/test/sahte_db.js`) karşıdır.

| Sınama | Durum |
|---|---|
| Saf modüller (15), servisler (9), istemci modülü (3), sarmalayıcı yükleme (1): `npm test` | 28/28 geçti |
| Yük/yarış betiği 240 oyuncu, 9 ayrı tohum + 600 oyuncu | değişmezler sağlandı |
| Firestore güvenlik kuralları ve `kurallar.test.mjs` | **ÇALIŞTIRILMADI** |
| Cloud Functions emülatörde / dağıtım / zamanlayıcı / App Check / FCM | **ÇALIŞTIRILMADI** |
| Sorgu dizinleri (`firestore.indexes.json`) | **ÇALIŞTIRILMADI** |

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
