# h16d ON HAZIRLIK v2 (takim) - HAZIR DEGIL, kullaniciya verilmez
n303 --paket (ko10 kopyasi, TABLO yolu YAMALI gecici kopya): 1,2,3,5,6,7,8 YESIL; madde 4 KIRMIZI (dE 23.1, resim sonrasi bakilacak).
- Yol duzeni (N329(2)): F/kale noktasi (1773,698) -> (1403,640) dunya (px 936,587): yol ana yolda (1350,592)'den F'ye iner, takim G926 (>=900) halkasi plato uzerine oturur. Dosyalar: notlar/inceleme/n318/yol_duzeni_h16d.json + yol_duzeni_h16d.patch (oyun.js: paths/spots/castle/ankraj, `git apply --check` yapilmali), notlar/inceleme/n328/stage16_donus_takim.json (halka, E tuval px). Araclar: n318_takim.py (N318_YOL/N318_PRUNE ortam), n318_yama.py.
- Yuva 10 (yuva_dunya.json): halka icindeki ve <70 br plakalar cikarildi; eski G8-benzeri (1446,492) ve (1662,840) gitti. SERT 0, kum250 0, bant 0, G8h 0, korumasiz 0, kapsama min %7.0.
- Isaretli resim: mavi ince halka 'KEEP BARE FLAT GROUND' + turuncu F kutusu + yesil G1..G10. Istem: EXTEND + PLACE + BRIDGE FOOT + KEEP BARE FLAT GROUND (eski yol parcasini halka icinde ortmeyi soyler), N327 bolumu ve KILITLI listesi (halka ici bos zemin dahil).
- Sahne okumasi (tam boy 3_duzeltme_isaretli.png): halka plato uzerinde, sol ust kenari kemik yaylarina degiyor (istem halka icindeki kemigi silmesini soyler). G1-G10 yola yakin, acik zeminde; G9 kemik tabanina, G10 kaya kenarina yakin (temiz yama). F kutusu yolun ucu ile halkanin sol kenarinda.
- ACIK: madde 4 dE 23.1: F'nin altinda yol uzantisi yok (resim henuz boyanmadi), RESIM SONRASI olculur. Yama 'git apply --check' ile kol C'de dogrulanmali; n303 yama uygulanmis ko10 kopyasiyla (gecici) kosuldu, oyun.js geri alindi.

## N330 (B) guncelleme (gece)
SAHNE OKUMASI (onizleme tam boy): kale koprusu/kapisi acik; G7 siluet kale sol kenarinda F kutusunun hemen solunda (ortmuyor ama yakin); G1/G2 yola yakin (kural: G6 8 px), G4 ve G8 kemik yay tabanlarinda/mor catlak isiginda, G3 kemik+kaya tabaninda, G10 kemik yaninda: ates/lav/duvar/kapi degil, kemik prop; kemikli bolgede yerlesim sinirli. Halka sag ustte kemiklere giriyor: istem kemikleri silmeyi soyler (REMOVE bones). G8 (1182,696 eski G8 degil) -> eski 'G8 (964,663)' yeni yerlesimde yok. n303 7/8 (madde 4 resim sonrasi), --takim=946 G926.
Onizleme: notlar/inceleme/n330/h16d_onizleme.jpg (takim + dolu kule siluetleri, yari saydam). Yuva: teslim/tek/h16d_onhazirlik/yuva_dunya.json.

## N330 (B) guncelleme (gece)
SAHNE OKUMASI (h16d, tam boy onizleme bakildi): mor kemik ovasi, sagda kale takimi, sol-ortada acik zemin yola yakin 10 yuva; G3 (kemik kemer) ve G7 (kaya/kemik) kemik uzerinde, istemde 'BONES UNDER PLATES' ile temizletiliyor (REMOVE-X plaka ustune denk geldigi icin X kullanilmadi); merkez kemik obegi korunuyor, G8/G9 obege degmeyen zemine alindi (G9 kopru-kapi alanina yakin uyari). n303 7/8: madde 4 kirmizi (dE 22.8, eski).
Onizleme: notlar/inceleme/n330/h16d_onizleme.jpg (takim + dolu kule siluetleri, yari saydam). Yuva: teslim/tek/h16d_onhazirlik/yuva_dunya.json.

## N330 (B) guncelleme (gece)
SAHNE OKUMASI (h16d, N334, 2x kirpim + onizleme bakildi): mor kemik ovasi, kale sagda. G1 G2 G4 G5(yeni 1036,441) G3(yeni 633,1006) acik mor zeminde; G7 (130,870) kaya cikintisi ve G9 (870,730) kemik ucuna degiyor: istemde temizle cumlesi; G6/G8 kuleleri kopru ayagina yakin: G8 (1290,830)->(1251,840) kaydirildi ama silueti hala kapiya yakin. Merkez kemik obegi korunuyor, G10 kaldirildi. n303: m1 kirmizi (gereksiz G7), m4 dE 22.8, m6 kirmizi (g8h kemik obegi).
Onizleme: notlar/inceleme/n330/h16d_onizleme.jpg (takim + dolu kule siluetleri, yari saydam). Yuva: teslim/tek/h16d_onhazirlik/yuva_dunya.json.

## N330 (B) guncelleme (gece)
SAHNE OKUMASI (h16d, N334 tur2, 2x kirpim bakildi): kemik ovasi. G1 +38 saga: kaburga govdesinden cikti; kaya temizleme cumlesi dogru plaka numarasina (G8 (87,755)) baglandi; 'merkez kemik obegine dokunma' cumlesi cikarildi, yerine G3/G5/G6/G7/G9 elips icindeki kemik ucu temizleme cumlesi (koordinatlar yuva.json'dan hesaplandi); sag kenar yol iddiasi silindi. G7 (1251,840) n303 gereksiz ama sayi 9 kalsin diye duruyor. n303: m1 (gereksiz G7), m4 dE 22.8, m6 (g8h, kemik obegi) kirmizi + istisna notu.
Onizleme: notlar/inceleme/n330/h16d_onizleme.jpg (takim + dolu kule siluetleri, yari saydam). Yuva: teslim/tek/h16d_onhazirlik/yuva_dunya.json.
