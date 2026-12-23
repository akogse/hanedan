# h02 (stage2_tam) kale G secenekleri (N281)

dy = ankraj'a gore kayma (TABLO'daki gercek konum dy = -53, dx = 7 yani tabloda -40 satirina yakin). HUD-G = o ekranda tepe/bayrak ust HUD'un 8 px altinda kalan en buyuk G.

**Ayristirma:** 844x390 ve 1050x450'de BAGLAYAN = UST HUD (621 / 576), taban kurali degil (taban kuralinin kendisi 623 verir). Taban kurali yalniz 667x375'te baglar (623; HUD 783). Tabani %97 yerine %90'a gevsetmek 844/1050'de HIC G kazandirmaz (HUD baglar), yalniz 667'de 623 -> 709. Bayrak payi 8 px sabit; 0 px'e inse bile 844'te ~+25 G.
Kaleyi asagi (dy +) almak HUD payini acar (844: 636 -> 726) ama konum elle ayarli: kapi/kopru ayagi boyali kapiyla hizali (dy -53); kaydirmak kapi-yol hizasini bozar. Taban kurali o zaman 623'te tutar.

**Tavsiye:** (1) kural gevsetilmez; (2) h02 icin G ~620 (844) dogru bilgi: 815 onaylanmisti ama ust HUD'a girip 8 px payi bozuyordu; (3) daha buyuk kale icin avlu genisletme: avlunun KUZEY (ust) kenari yukari / ankraj yukari degil, TABAN asagi acilmali (taban avlu icinde kalip F asagi inebilsin) -> hedef G ~ 680-720 (dy +40 satiri: HUD-G 726 @844, 681 @1050; taban kurali bu G icin avlu tabaninin gevsemesini ister; gereken genisleme olculmedi, resim koluna sorulur) gerekir.

| kural | dy | G(taban) | HUD-G 667 | 844 | 1050 | min | taban% (G=min) |
|---|---|---|---|---|---|---|---|
| taban(alt%20) >=%97 poli/onsur | -40 | 623 | 783 | 636 | 591 | 591 | %99 |
| taban(alt%20) >=%97 poli/onsur | +0 | 623 | 828 | 681 | 636 | 623 | %97 |
| taban(alt%20) >=%97 poli/onsur | +40 | 623 | 873 | 726 | 681 | 623 | %97 |
| taban(alt%20) >=%97 poli/onsur | +80 | 300 | 918 | 771 | 726 | 300 | %97 |
| taban >=%90 | -40 | 709 | 783 | 636 | 591 | 591 | %99 |
| taban >=%90 | +0 | 709 | 828 | 681 | 636 | 636 | %96 |
| taban >=%90 | +40 | 709 | 873 | 726 | 681 | 681 | %92 |
| taban >=%90 | +80 | 643 | 918 | 771 | 726 | 643 | %90 |
| alt%38 >=%60 (eski) | -40 | 898 | 783 | 636 | 591 | 591 | %99 |
| alt%38 >=%60 (eski) | +0 | 966 | 828 | 681 | 636 | 636 | %96 |
| alt%38 >=%60 (eski) | +40 | 975 | 873 | 726 | 681 | 681 | %92 |
| alt%38 >=%60 (eski) | +80 | 932 | 918 | 771 | 726 | 726 | %83 |
| taban >=%97 SADECE poligon | -40 | 300 | 783 | 636 | 591 | 300 | %12 |
| taban >=%97 SADECE poligon | +0 | 300 | 828 | 681 | 636 | 300 | %0 |
| taban >=%97 SADECE poligon | +40 | 300 | 873 | 726 | 681 | 300 | %0 |
| taban >=%97 SADECE poligon | +80 | 300 | 918 | 771 | 726 | 300 | %0 |
