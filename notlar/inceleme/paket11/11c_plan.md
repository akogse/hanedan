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

## Tüm günlerde
- Her görselde sonuç: 1:1 kırpık (yol kenarı, plaka, avlu) + denetim satırı; `harita_denetim.py --mandal` yalnız AZALIR.
- `duz_ara_zemin` bekleyeni, tüm yan şeritler kapanınca silinir (BEKLEYEN_TAVAN 8).
- GPU/RAM: ölçüm ve bağlama hafif (tarayıcısız); oyun içi ekran (harita_ekran.py) 18:00 sonrası ya da tek tarayıcı.
- Risk: dönüş yuvaları değişirse bot denge koşusu (bot32) zorunlu; ayrı veri yolu yalnız tolerans dışı haritalarda.
