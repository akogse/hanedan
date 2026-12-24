# H2 dusuk cihaz turu (n323-kold @ 499d5fbb, masaustu Chrome BENZETIMI)

## SAHNE OKUMASI
Olcumde dusuk cihaz darbogazi gorunmedi: savasta doku bellegi 288-368 MB, harita 227 MB; Kizil Ay (199) bolum 32'den ve Sonsuz'dan agir DEGIL (289 MB). Haritaya her donuste doku bellegi tam 227 MB'a iniyor, 8 savas-harita dongusunde (99,199,32,199,99,199,32,199) sizinti ve cokme yok. H1'deki tek "Target crashed" (99'dan hemen sonra 199, ayni tarayicida, RAM %76-85) oyun hatasi degil, olcum duzeneginin bellek baskisi. Gercek karar gercek telefondadir; CPU yavaslatma ve vsync nedeniyle fps bu benzetimde ayirt edici degil (hep ~75 Hz).

## Yontem
cihaz_matris.py'nin genisletilmis kopyasi (scratchpad/k5/h1/cihaz_h2.py, sizinti_h2.py; kod depoda degil): profil galaxy_j (640x360 @2, 6x CPU), galaxy_a (915x412 @2.625, 4x), iphone_se (667x375 @2, 2x). Savas 20 sn, 1 dalga cagrili, gold 99999. Dokular: Phaser texture kaynak boyutu toplami (sikistirilmis=1 bayt/px); heap: performance.memory.usedJSHeapSize.

## En agir 3 an (olculen)
| An | Profil/bolum | Deger |
|---|---|---|
| 1. Savas dokulari | galaxy_a, b32 / b199 | 368 / 362 MB doku, heap 245 / 234 MB (iphone_se ve galaxy_j: 288-293 MB, heap 159-170) |
| 2. En uzun kare | galaxy_j b32 | 80 ms (p99 14); galaxy_a b32 67 ms; b199 galaxy_a 40 ms, galaxy_j 14 ms |
| 3. Yukleme | galaxy_j harita 6.8-7.2 sn, savas yukleme 4.1-4.4 sn; menu 12.7 sn | iphone_se 2.3 / 1.6 sn |
galaxy_a'nin savas doku bellegi (368) digerlerinden ~75 MB fazla: yuksek DPR (2.625) icin daha buyuk varyant seciliyor; telefon sinifinda asil bellek riski bu. Kisa kareler: p50 13, p99 14 ms her yerde.

## Kizil Ay (199) bellek/cokme sorusu
- Doku 289 MB, heap 160 MB (galaxy_j): bolum 32 (287/169) ve Sonsuz (272/127) ile ayni sinifta.
- 8 dongu (galaxy_j): harita doku 227 -> savas 267-290 -> harita 225-227; heap 92-183 MB arasi dalgalaniyor (GC), artan egilim yok.
- Cokme yeniden uretilemedi. Kizil Ay canli video (canli/harita_kizilay_canli.mp4) harita sahnesinde; savas icin ek bellek gostergesi yok.

## Bulgu (oyun kodu, onarim kol D'de): "Texture key already in use"
Konsolda (galaxy_j/a, iphone_se; hem b32 hem b199) iki hata: `bildirim_muhru` ve `agac_ad_plakasi`. Yigin: kaynak/oyun.js `P0.addToCache` (~11300 ve ~11344): KTX yolunda `if (tm.exists(this.key)) return;` var (satir ~11305), ama KTX olmayan yolda `if (!c) return ekle.call(this);` var olan dokuyu tekrar ekliyor ve Phaser console.error basiyor. Iki anahtar acilista yuklenip savas sahnesi acilisinda ikinci kez kuyruga giriyor. Zararsiz (doku yerinde kaliyor) ama gurultu: HATA paneli bos, yalniz konsol. ONERI: `if (!c) return this.cache.game.textures.exists(this.key) ? undefined : ekle.call(this);` ayni iki yerde (11300, 11344). Ayrica hangi sahnenin bu iki anahtari ikinci kez yukledigine bakilabilir (dalgada tekrar indirme maliyeti).

## Oneriler (uygulama kol D'nin)
1. Yukaridaki addToCache korumasi (konsol temizligi).
2. galaxy_a sinifi icin savas doku varyanti secimi: DPR>2.5 cihazlarda 368 MB; telefon belleginde (3 GB sinifi) tavan yakin olabilir — gercek cihazda Safari/Chrome bellek izi gerekli.
3. H1/H2 olcumlerinde ayni tarayicida ardisik 99->199 acmayin (bellek baskisinda renderer cokebiliyor).
