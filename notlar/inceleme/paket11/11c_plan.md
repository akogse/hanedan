# Paket 11c-2..n: yeniden boyama ve genişletme planı (N184) — YALNIZ 11c-1 prototipi TUTARSA

Sıra kuralı (N184): ÖNCE yeniden boyama, SONRA genişletme (tersi: genişletilen görsel çöpe gider). Kota: ≈15 görsel/gün; her görselin %30'u için ikinci deneme payı hesaba katıldı. Ölçü kaynağı: `notlar/inceleme/harita_denetim.md` (hangi harita hangi bulguyu veriyor), `araclar/harita_denetim.py`.
Her görsel için üretim: `python -E araclar/harita_tuval.py <harita_anahtari> notlar/inceleme/paket11/11c<N>/ --oneki <kisa>` (tuvaller + maske + json), istem 11c1/istem.md şablonu (yol hattı/plaka/avlu cümleleri haritaya göre değişmez; yalnız atmosfer cümlesi "şimdiki sahne" referansından gelir). Bağlama: `harita_baglama.py` (tolerans dışıysa dönüşe ayrı yol/yuva verisi + bot32 denge koşusu).

## Prototip kapısı (11c-1 dönünce, aynı gün)
Kabul ölçütleri (hepsi): (1) göz: 1:1 yol kenarı karla kaynaşmış, ayna/tekrar yok, kavşak artı değil; (2) `harita_baglama.py`: yol ekseni p90 <= 16, plaka merkezi <= 12 birim; (3) plaka: oyunda stil tutarlı (tam harita plakalarıyla yan yana); (4) yol sonu: kale önü avlusunda boyalı bitiyor (`t_kapi_yol` yeşil, `harita_denetim` yol_sonu düşüyor). Biri tutmazsa: tolerans dışı ise ayrı veri yolu (kolay), stil tutmazsa istem düzelt + 1 yeniden deneme; iki denemede de tutmazsa kararı inceleyene bırak (yöntem bu mu?).

## Gün 1 (prototipin ardından, 3 görsel + 1 yeniden deneme payı): kaleydoskop/artı işareti (en kötüler)
| # | harita | gerekçe | not |
|---|---|---|---|
| 1 | s14 dönüş (`harita_stage14_donus`, bölüm 27/28) | "kusursuz artı işareti"; denetim: ayna 0,61 (tek yakalanan), plaka karşıtlığı, alan bandı 1356 (en kötü) | düzen tam 14 dönüş: yerleşim bandı ayrı bulgu (24/28 bandı ≤1030: `tablo_yerlesim.py`) — boyamadan ÖNCE band kararı gerekir, yoksa yan şerit sürer |
| 2 | s10 dönüş (bölüm 19/20) | aynalı doku dikişi; denetim: sert kenar 0,28 | ex=192 sonra |
| 3 | s4 dönüş (bölüm 7/8) | denetim: ayna 0,55 (eşik) ve yol sonu 1,16 | ex=232 sonra |

## Gün 2 (8 görsel + 3 payı): düz dokusuz şerit ve doku yapıştırma
s1, s7, s8, s15, s16 dönüş (ten rengi bulanık şerit; denetim: dokusuz s1; kalanını göz yakaladı) ve s9, s11, s13 dönüş (doku yapıştırma; s9/s13/s14 koyu zeminde plaka görünmez: bu üçünde plaka koyu çerçeve + açık iç taş ile boyatılacak). Sıra: s16 (32. bölüm, ex isteği var), s8, s7, s15, s1, s9, s11, s13.

## Gün 3 (kalan 5 dönüş + payı): s2, s3, s5, s6 dönüş (denetimde en az bulgu veren) + s12 dönüş revizyonu varsa.
Toplam yeniden boyama: 15 dönüş (1-16 hariç 12) = Gün 1: 3 + Gün 2: 8 + Gün 3: 4 = 15.

## Gün 4: genişletme I (N183'ün ilk 9 isteği, boyanmış tabandan) — 9 görsel
Dönüşler boyandıktan SONRA: s4 d (ex 232), s8 d (232), s10 d (192), s12 d (336), s14 d (424), s16 d (232); tam haritalar (boyalı, değişmez): s6 tam (192), s7 tam (232), s8 tam (232) — bu üçünde canlı video+maske de genişler. Birleştirme `araclar/harita_genislet.py` (orta alan piksel piksel aynı, dikiş testi <2/255).
Kayıt notu: 3:2 çıktı yalnız yüksekliği sabit tutar; geniş sonuç için her yan şerit ayrı görselle (sol/sağ kırpık + istem "bu kenarın devamı") üretilir: görsel sayısı yan başına 1 → bu gün 9 harita x 2 yan = 18 görsel: GÜNE SIĞMAZ, ikiye bölünür (Gün 4a: s4/s8/s10 d, Gün 4b: s12/s14/s16 d, Gün 5: s6/s7/s8 tam). Alternatif (karar bekler): ChatGPT 3:2'nin ötesine geçemiyorsa şerit başına görsel yerine "ekrana oturan 2 görsel": sol yarı + sağ yarı genişlikte aynı tuvalde, ortası boyalı. Prototip sonrası denenir.

## Gün 5-6: genişletme II (denetimde 19,5:9 yan şerit çıkaran, N183 listesi dışındakiler)
Tam: s10, s12, s14, s15, s16, s99, Kızıl Ay (7); dönüş: s6, s13, s15 (3). Öncelik: oyuncunun en çok gördüğü (s10/s12/s14 tam, bölümler 6/12/14 civarı) → Sonsuz/Kızıl Ay (kozmetik, düşük). Çözüm A yeterli sayılanlar (N183: 1-7, 9, 11, 12, 15) bu listede olsa da zorunlu değil.

## Yol sonu boyama (N186): yolun kale önüne boyalı bağlanması
Kaynak: `harita_denetim.md` "yol kale önüne boyalı bağlanmıyor (eriyor)" 20 bulgu (yol_sonu < 0,60: yolun son çeyreğinde karşıtlık yol boyunca düşüyor) ve `kale_yol.md` "Sonraki durum ve açık kalanlar" görsel sorunları. Bölüm -> harita: tek bölüm = tam, çift = dönüş, harita = (bölüm+1)/2 (örn. bölüm 9 = s5 tam, bölüm 3 = s2 tam).
Ortak istem eki (11c-1 istem.md "KARARLAR" sonuna eklenecek, YALNIZ bu isteklerde): "yol, kalenin kapı önü düzlüğüne kadar AYNI genişlik ve karşıtlıkta sürsün; sonda erimesin, kale/kapı sanatına dokunma; yolun son 250 birimi (1536x1024 tuvalde ~330 px) kale ayağına dayalı bitsin". Çıktı kuralı ve baglama (yol ekseni <=16, plaka merkezi <=12) aynı. Yürüme çizgisi/yuva/zor verisine DOKUNULMAZ (boyalı yol yürüme çizgisine oturtulur, tersi değil; yol 12-30 birim oynarsa `harita_baglama.py` raporlar, veri değişikliği ayrı onay).

| # | bulgu (harita, yol_sonu / ankraj-bit birim) | hangi pakette çözülür | not |
|---|---|---|---|
| 1 | s14 dönüş (0,349 / 0) | Gün 1 (11c-2, s14) | yeniden boyamayla birlikte; ek istem gerekmez, yol sonu satırı doğrulama listesine |
| 2 | s10 dönüş (0,461 / 1,4) | Gün 1 | aynı |
| 3 | s16 TAM (0,168 / 0) | TAM boyalı: ayrı "tam yol sonu" isteği (Y-T, aşağıda 13) | en düşük ölçü (0,168): Y-T öncelik 2 |
| 4 | s8 dönüş (0,539 / 0) | Gün 2 | |
| 5 | s15 dönüş (0,186 / 2,8) | Gün 2 | ikinci en düşük: Gün 2 içinde öne al |
| 6 | s9 dönüş (0,52 / 0) | Gün 2 | |
| 7 | s11 dönüş (0,423 / 1,4) | Gün 2 | |
| 8 | s13 dönüş (0,274 / 0) | Gün 2 | |
| 9 | s1 dönüş (1,062 / 380) | Gün 2 (s1 dönüş) | yol_sonu yüksek ama ankraj bit'ten 380 birim uzak: yolun boyalı sonu çizgi bitişinden çok farklı yerde; yeniden boyamada yol ekseni oturtması (baglama) bunu kapatır |
| 10 | s3 dönüş (0,422 / 2,2), s6 dönüş (0,33 / 2,2) | Gün 3 | |
| 11 | s5 dönüş (0,32 / 67,2) | Gün 3 | ankraj bit'ten 67 birim: baglama sonrası ankraj yeniden hesaplanır (`n179_ankraj.py`) |
| 12 | s12 dönüş | 11c-1 (zaten istekte); yol_sonu 0,486 bulgusu var, bulgu listesinde "20" içinde sayılır | |
| 13 | TAM haritalar: s1 (0,459), s2 (0,446), s4 (0,34), s6 (0,439), s14 (0,412), s15 (0,585), s16 (0,168), s13 (0,462 / 32,6) | YENİ: Gün 7 "tam yol sonu" (Y-T) | tam haritalar kullanıcıdan boyalı geldi ve DEĞİŞMİYOR kararıydı; yol sonu için yalnız kale önü şeridinin (alt 1/3) yerel yeniden boyaması istenir: 8 görsel (öncelik s16, s4, s13, s14). Yan şerit genişletmesiyle (Gün 5-6) birleştirilebilir (aynı tam harita için tek istek) |

Görsel sorunlar (`kale_yol.md`): 
- bölüm 9 = s5 TAM: boyalı yol kale sol kulesinden ~115 birim yukarıda bitiyor, yürüme çizgisi alttaki soluk yoldan geliyor. Denetim BU HARİTAYI yakalamıyor (s5 tam yol_sonu eşiğin üstünde): KÖR NOKTA (karşıtlık ölçüsü, yolun yanlış yerde BİTMESİNİ değil erimesini ölçüyor). Çözüm: Y-T listesine s5 tam eklenir (yol, mevcut yürüme çizgisine kale ayağında bitecek şekilde yeniden boyatılır; yürüme çizgisi değişmez). Öncelik 1 (görünür hata).
- bölüm 3 = s2 tam: düzlük sağ kenara çok yakın (kale sanatı kenarda): Y-T'de s2 (zaten listede) isteminde "kale/düzlük sağ kenardan >= 60 birim içeride" eklenir; sanat kale boyutuna dokunmadan kenar boşluğu isteği, olmazsa kabul (kale boyu 440'a iner, `n179_ankraj.py --yaz`).
- bölüm 11 = s6 tam, 21 = s11 tam, 25 = s13 tam, 99 = Sonsuz: kale tablonun yan/üst kenarına yakın. s6 ve s13 tam Y-T'de zaten var; s11 tam (denetim yol_sonu eşiğin üstünde: kör nokta) ve Sonsuz (99: yalnız yan şerit listesinde) Y-T'ye "isteğe bağlı" olarak eklenir; Sonsuz ve Kızıl Ay KOZMETİK, en sona.
- Toplam yeni iş: Y-T = s5, s16, s4, s13, s14, s1, s2, s6, s15 (9 görsel) + s11 ve Sonsuz isteğe bağlı = 1-2 gün (Gün 7, ~9-11 görsel).
- 20 bulgunun dağılımı: Gün 1: 2 (s14 d, s10 d); Gün 2: 6 (s8, s15, s9, s11, s13, s1 dönüş); Gün 3: 3 (s3, s5, s6 dönüş); 11c-1: 1 (s12 d); Y-T: 8 tam (s1, s2, s4, s6, s13, s14, s15, s16) = 20. Doğrulama: her paketin dönüşünde `harita_denetim.py --mandal` yol_sonu sayısı düşmeli (hedef 20 -> 0 tam+dönüş boyalarla; Y-T sonrası).

## Yakınlaştırma notu (N186, zoom_n177.md): bölüm 33/34 savaş bölümü DEĞİL (SEFER 1-32); 99 (Sonsuz) ve 199 (Kızıl Ay) ölçüldü: bant 1030, açılışta 19,5:9/932x430 sınıfında yan düz şerit 248 px (kesik %19,6), 16:9 %4,5 (<=5), 4:3 %0. Yeni madde yok: ikisi zaten Gün 5-6 genişletme listesinde (s99, Kızıl Ay).

## Tüm günlerde
- Her görselde sonuç: 1:1 kırpık (yol kenarı, plaka, avlu) + denetim satırı; `harita_denetim.py --mandal` yalnız AZALIR.
- `duz_ara_zemin` bekleyeni, tüm yan şeritler kapanınca silinir (BEKLEYEN_TAVAN 8).
- GPU/RAM: ölçüm ve bağlama hafif (tarayıcısız); oyun içi ekran (harita_ekran.py) 18:00 sonrası ya da tek tarayıcı.
- Risk: dönüş yuvaları değişirse bot denge koşusu (bot32) zorunlu; ayrı veri yolu yalnız tolerans dışı haritalarda.
