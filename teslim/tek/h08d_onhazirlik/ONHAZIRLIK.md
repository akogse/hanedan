# h08d ON HAZIRLIK v2 (takim) - HAZIR DEGIL, kullaniciya verilmez
n303 --paket (TABLO yolu yamali gecici ko10 kopyasi): 8/8 YESIL (madde 7 ZIP-oncesi modu); madde 4 dE 9.5 (esik 12).
- Yol duzeni (N329(2)): F/kale (1197,633) -> (1386,670) dunya (px 924,607); yol, ana yolun son kosesinden F'ye uzatilir. Takim G946 (tam referans). Dosyalar: notlar/inceleme/n318/yol_duzeni_h08d.json + .patch (git apply --check), notlar/inceleme/n328/stage8_donus_takim.json.
- Yuva 12 (yuva_dunya.json): halka icindeki/yakin (1482,476) ve (1720,600) cikarildi; SERT 0, kum250 0, bant 0, G8h 0, korumasiz 0, kapsama min %10.7.
- Isaretli resim: mavi halka KEEP BARE FLAT GROUND, turuncu F kutusu, G1..G12. Eski H-yol dali rıhtima gidiyor; halka bu dali ve rıhtim ucunu kapsar -> istem, halka icindeki eski yol/halat/direk gibi seyleri ayni kaldirim zeminiyle ortmeyi soyler (eski REMOVE X'ler kalktı, halka yeterli).
- Sahne okumasi (tam boy): zemin duz islak kaldirim, G1-G7/G9 acik kaldirimda; G8 turuncu F kutusuyla ust uste (yakin, kabul), G12 rihtim duvari/fener yakininda, G10 fener, G11 sol kenar. Halka sag ustte rihtim ucunu ve gemi direklerinin bir kismini kesiyor: resim bunlari silmeli (istem soyler); gemi/rihtim sinirda kalirsa goz denetimi bakar.
- ACIK: yama kol C'de yeniden dogrulanmali; resim sonrasi madde 4/7.

## N330 (B) guncelleme (gece)
SAHNE OKUMASI (onizleme tam boy): kale + takim sagda iskele/rihtim ustunde; G8 (1290,596) kale duvarinin icindeydi -> cikarildi, yerine g8h icin (1215,560) (halka disinda, siluet duvara yakin ama kapiyi ortmuyor); G12 (1190,780)->(1190,860) yoldan uzak; G1-G7 acik islak kaldirimda, G5/G9/G10 yola temas (elips -26 px kural esigi), G3 fener/korkuluk yakininda degil. n303 8/8 --takim=946. Kalan kural ihlalleri: G4/G5/G8/G9 yola 6-26 px.
Onizleme: notlar/inceleme/n330/h08d_onizleme.jpg (takim + dolu kule siluetleri, yari saydam). Yuva: teslim/tek/h08d_onhazirlik/yuva_dunya.json.

## N330 (B) guncelleme (gece)
SAHNE OKUMASI (h08d, N334, tam boy onizleme bakildi; plaka 2x kirpimi sadece G5/G9/G11 civari): firtinali liman, soldaki sur ve rihtim, sagda kale+iskele. Alt kol oyun yolu soldan boyali yola oturtuldu. Halka icindeki fener diregi/flama/gemi diregi/iskele istemde SIL cumlesi. Plakalar: G1 G2 G3 G6 G7 G10 acik kaldirimda temiz; G4 G5 G8 G9 G12 yola 30 px'ten yakin (G5 ve G9 yolun ustunde -26): arac temiz aday bulamadi, elle denemelerde ust sira bandi tasiyor -> COZULMEDI, istisna notunda; G11 rihtim kenarinda (g8h icin) duz tas yama cumlesi. n303 8/8.
Onizleme: notlar/inceleme/n330/h08d_onizleme.jpg (takim + dolu kule siluetleri, yari saydam). Yuva: teslim/tek/h08d_onhazirlik/yuva_dunya.json.
