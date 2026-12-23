SAHNE OKUMASI (v4 N280): kapi yonu KABUL (sprite degismez, N273). N280 SORUNLU: U sag ucu yuvasiz (4:3 siniri x<=1771); tek yuva tasima (1->(1051,627)) kazanc getirmedi, 8 yuva korundu. Sayfa: n280/kroki_s9_donus_v4.jpg

## SAHNE OKUMASI v4 (N277/N282: kale buyuk, yol bastan tasarlandi; k5/avlu_s9d_v4.png, paket _avlu/s9d_v4)
Ilk bakista bir oyuncu: solda dev bir kale, etrafinda sur dikdortgeni (kule bayragi arka surun ustune tasiyor: istenen G10c); yol sag taraftan (ust ve alt-sag kenar) iki kolla girip yilan gibi iki U-donusle kaleye, SAG surdaki kapiya variyor; yuvalar kapi onunde (1,2,5) ve ust/alt U-donusunun icinde (6,3,8 / 7,4). Garip: (1) kalenin kendi kapisi/koprusu sprite'ta SOL-ALT'ta, yol ise SAG surdan giriyor: kale arkasindan girilmis gibi; sprite yonu (ayna) ya da kapinin on surda olmasi (yolun kalenin altindan dolanmasi) karari gerek; (2) sag yarida (x>~1771) yol var, yuva yok: giris yolu korumasiz uzun parca (yuva siniri SAFE_X); (3) yuva 1-2-5 kapiya cok yakin, kale onunde kalabalik; (4) ODAK dikdortgeni ust-orta yolun icinde, yola ~120 birim.
Olcum (kale_buyutme 1.7 = G748; ankraj (99,760); avlu x -81..854, y 263..958; kapi sag duvar):
- G8g ayak izi >= 60: 154 birim (112 de tamam); tam kutu: 94 (bilgi).
- G8b: kavis 145 (>=120), kesisme 0, dugum 0, alan %99, uzun/W 2.53; avlu% 12.6 (ihlal: kural yeniden tanimlanacak).
- 8 yuva: B+ 3 ekran temiz (zoom 0.754/0.703/0.813), kale tepesi ekranda y=250-286 (HUD alt kenari 110: ~140-176 px pay), G8c/SERT/N249/avlu yasak temiz, --olc yalniz 'avlu >%6'.
- Yuvalar: [[1147,615],[1363,531],[1315,255],[1315,867],[1027,483],[1063,243],[1063,855],[1567,267]].
Tablo (kale_buyutme: ayak/tam G8g birim, kavis, avlu%, ham yuva maks, 8 yuva B+ temiz):
1.4: 141/77, 147, 8.6, 8, EVET (R=160) · 1.7: 154/94, 145, 12.6, 8, EVET · 1.85: 162/102, 127-151, 15.0, 8, HAYIR (B+ ust HUD + aday havuzu; 0.9 doluluk ile ayak 107, ham 8 yine 0) · 2.0: 172/110, 140, 17.5, 7-8, HAYIR.
Oneri: kale_buyutme 1.7 (en buyuk 8-yuvali). 1.85-2.0 icin yuva bandi (SAFE_X 408..1896, B+ ust HUD y>=230) 8 yuvayi kuramiyor: ek yol/yuva alani (SAFE genisletme) ya da yuva_min_gerekce (7) gerekir (inceleyen onayi; once yazildi, uygulanmadi). Fallback 1.15x ayri.

## SAHNE OKUMASI v3 (N272: kale avluyu %80 doldurur; k5/avlu_s9d_v3.png)
Ilk bakista: sol-ortada kucuk bir sur dikdortgeni, kale iceride neredeyse duvardan duvara (genislikte ~%75-80 dolu), kule ortada; yol alt-soldan genis bir U ile dolanip sol surdaki kapiya variyor ve son 120 birimde kapi bandina daralarak bitiyor (artik 'top' degil, ucu hala yuvarlak kapak). Sag tarafta yuvalar yolun iki yakasinda, ust sirada 3 plaka yatay dizilmis.
Garip/izlenecek: (1) avlu artik dar (iç genislik 550 birim); kapi alt-sol kosede kalenin kendi kapisina ~100 px yakin, yol avlu icinde kaleye kisa gidiyor: istemde 'yol avlu icinde kaleye devam' cumlesi eklendi (EN). (2) Ust sirada yuva 5-6-3 ayni yukseklikte, dizilmis gorunuyor (G8c/SERT temiz, gozlem). (3) Yuva 2 ve 8 hala yolun alt-ic kivriminda yola cok yakin ve sikisik (gozlem, yeni kural eklenmedi; N272-d).
Paketleme: AVLU_DOLULUK 0.675 -> 0.80; 8 yuva korundu (9 yine olmuyor: maks 8 ... B+ ve avlu yasagiyla); 7'ye DUSULMEDI. Yeni 8 yuva: [[1423,771],[1027,663],[1723,171],[1771,639],[1375,147],[1111,147],[1555,567],[943,783]]; --olc IHLAL yok, B+ 3 ekran UYGUN (0.754/0.703/0.813). Yol: ana 5136->5023, alt 3072->2959 (113 birim kisalir, uc (252,717) kapi).
Bot: s9d_avlu (sira6) v3 paketle kosulacak (_avlu/s9d); v2 kosusu baslamamisti.

## SAHNE OKUMASI (N271, avlu pilotu; k5/avlu_s9d.png ilk hali, k5/avlu_s9d_v2.png son hali)
Ilk bakista bir oyuncu: sol ortada sur dikdortgeni icinde kale, yol alt-soldan dolanip sol surdaki kapiya variyor; sag tarafta yuvalar yolun iki yakasinda dagilmis.
Ilk halde garip bulunanlar ve duzeltmeler:
1. Arka sur kalenin kulelerini kesiyordu (kale surun DISINA tasiyordu) -> arka sur kutu ustunun 0,03G USTUNE alindi (AVLU_ARKA=-0,03): kuleler artik avlunun icinde.
2. Kapi on-sol kosede, bandin yarisi kosenin disinda kaliyordu -> kapi duvar boyunca kosedan >=0,6 kapi genisligi iceride (54 birim).
3. Yuva 1 ve 4 (eski) kale plakasi/sur bandinin ustune biniyordu -> avlu yasak alan; yeniden paketlendi (8 yuva: [[1435,771],[679,843],[991,723],[1579,579],[1759,231],[1207,855],[1771,663],[1627,855]], B+ 3 ekran/G8c/SERT/N249/avlu temiz).
Hala dikkat: (a) kale avlunun sol-ust yarisinda, sagda/altta bos avlu zemini var (kale ayak izi %67,5; ic genislik biraz genis gorunuyor, %72-75'e cikarmak dengeyi duzeltir ama yuva paketini yeniden acar); (b) kapi sol surda ama kalenin kendi kapisi/koprusu alt-solda: yol kapidan sonra ~115 px avlu icinde yuruyecek, resim kolu avlu zeminini cizmeli; (c) yol sonu kapida kisa bir "top" gibi bitiyor (yol genisligi 60 px > kapi bandi 48 px): yol ucunu kapi bandina daraltmak gerekebilir; (d) yuva 3 kapiya ~80 px, yol kivrimina yakin ama tikamiyor; yuva 2 ve 6 yolun alt-ic kivriminda sikisik.
Yol: ana 5136->4974, alt 3072->2910 birim (kapiya cekilince ~162 kisalir). Eski yuvalara gore okcu1 kapsama ve G8c temiz (olc IHLAL yok). Bot (s9d_avlu) bu v2 paketle kosulacak (_avlu/s9d).

# s9_donus (Lav Yarigi, bolum 19-20) kroki onerisi: bot kaniti tutmadi (ZIP URETILMEDI)

Spec: `araclar/harita_tasarim/s9.json` (yol onayli resim harita09_tam.png'den izlendi: x=1.5*px, y=1.5*py-240; ana yol uzunlugu 5424 = 2,8 W). Paket klasoru: `notlar/inceleme/paket11/s9_donus/` (G8 ihlalsiz, ZIP yok).

## Olcum (hepsi gecti)
G8e %35 (yeni ALT kol: alt kenardan, mezar sirasi arasindan kuzeybatiya, alt yuruyuste ana yola katilir), G8g 86 px, 9 yuva (gereksiz 0, okcu payi min %8,4), yaklasma sapmasi 1,3 derece. Esikler (gerekceli, onay gerekir): kavis_esik 65 (resimdeki sol alt kanca yaricapi ~74 birim).

## Neden ZIP yok: bot32 bolum 20 (Garrik, boss)
- bolum 19: `--sadece=1,3` gecti (dengeli 28/28, zirh 28/28).
- bolum 20: ayni komut dengeli 0/28 ve zirh 0/28 KAYBETTI (dalga 6/10 ve 9/10); `--hepsi` kosusunda dengeli 1/28 ve zirh 2/28 ile sinirda gecti (kisla 20/28). Yani yerlesim ucu ucuna, kosudan kosuya degisiyor.
- Karsilastirma: ayni bolum 20 oyunun mevcut yol/yuvasiyla `--sadece=1,3` dengeli 26/28, zirh 24/28 gecti: sorun bolum degil, bu yerlesim.
- Neden: yeni kol kisa (1972 birim) ve ilk menzile 684 birim; bolum 20'de zirhli haydut bu kolda 1,9 sn'de kaleye 70 birim yaklasti. Uzun ana yol (5424) yuva cv_min'i dusuruyor: 12 yuva icin cv_min 0,072'de 2 'gereksiz' yuva (G8c), 0,085'te 7 yuva; 0,078'de 9 yuvaya ancak ulasildi.

## Oneriler (inceleyen karari)
1. Yeni kolu UZAT: alt kenardan degil sag alt kosegeden girip alt yuruyusu uzun kat ettir (>=3000 birim) ya da kolu ana yolun ORTA bacagina katilacak sekilde (alt yuruyus yerine) yeniden ciz; ilk menzile >=900 birim.
2. veya yuva_min 9 + bolum 20 icin ek yuva (11-12) ve G8c 'gereksiz' esigini tek yuva icin gevset.
3. veya ikinci kolu yalniz bolum 19 icin kullan (bolum 20 ana yola dusur): sefer_bolumleri(9,'donus') = [19,20] oldugundan yol_19/yol_20 ayri verilebilir.

## N246 sonucu (23 Ara): COZULDU, ZIP URETILDI (teslim/s9_donus.zip)
Yeni kol uzatildi: alt kenarin SAG kisminden (x~2150) girer, tarlanin sag yanindan kuzeye yukselip batiya donerek ana yolun alt donus yuruyusune (idx 110) katilir: uzunluk 1972 -> 3072. Yuva 9 -> 11 (arac yeniden yerlestirdi; G8c gereksiz 0, okcu payi min %8,2), G8g 86,9 px, G8h temiz, kavis 78 (esik 65), G8e: yeni kol var, tam-disi oran %23 (N246'daki >=%50 hedefi TUTMADI; kol uzunlugu bot icin yeterli oldu). Bot32 bolum 19+20: normal ve zorK 1.5, 3 tohum (0,1,2), dengeli+zirh 24/24 gecti (kale 28/28).

## N267: B+ (0,8) + E genisletme kontrolu ve yuva kaldirma listesi
Listedeki "yuva 14 kaldir" TABLO (oyundaki stage9_donus, 17 yuva) icindir; kroki spec'imde 10 yuva var, ayni numara yok. B+ modeli (bplus_model.py, TABLO kamera verisi + benim yuvalarim, gx=397): s9d 844x390 ve 667x375 temiz, 1050x450'de yuva 3, 5, 7 (ust satir y 135-159, kafa HUD'a giriyor) kotu; cozum yuva y >= 200. yuva_y_min:200 ile yeniden yerlestirme: yalniz 8 yuva (<9); statik bant yasak alani (buyu dugmeleri x301..775) y_max 775 ile 7 yuva. Yani s9d bu kol geometrisiyle B+ 1050x450 + N260 yasak alan + yuva>=9 birlikte saglanamiyor: karar gerek (N260 yasak alan statik modeli B+ ile degisiyor mu / 8 yuva N246 ile).

## N267/N265: B+ ile yuva>=9 'sigmiyor' kaniti
Arama: araclar/bplus_bant.py (B+ 0,8 + gx 397, yasak alan ekran uzayinda, 3 ekran; BPLUS_DIKEY=265 ekstra dikey pay da denendi, 1050x450 zoomunu degistirmiyor) + G8c okcu payi >= %8 aday filtresi (yuva_cv_min 0,082) + yakin_mi (elips + SERT mesafe). Rastgele paketleme 2500+1500+1500 deneme, y araligi 135-170..800-860: 9 yuva ancak G8c (<%8 gormeyen 2 plaka) ihlaliyle B+'yi geciyor; G8c uyumlu ve B+ uyumlu en iyi 8 yuva (uygulandi: 8 yuva, yuva_min_gerekce, G8e %23, bot bekliyor). Yani s9d icin 9 yuva = B+ (1050x450) + G8c + SERT mesafe birlikte saglanamiyor; inceleyen: 8 yuva (N246) kabul mu.
