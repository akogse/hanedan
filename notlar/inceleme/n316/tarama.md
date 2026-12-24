# N316 (1)(2) tarama: bugunku kodla acilis kareleri (844x390, 1050x450)

Kaynak: branch n270-avlu, t270 agaci commit a025586c (N315 duzeltmeleri YOK; N315 sonrasi h10t h10d h11t h15t h04d dolu 844x390 kol C yeniden cekecek). Arac: scratchpad/k5/n316_kare.py (oyun-ici kare, bos yuva + her yuvaya kule). Dosyalar: <harita>_<ekran>_<bos|dolu>.jpg, <harita>_kale3x.jpg (844x390 dolu karenin kale kirpmasi 3x).

## SAHNE OKUMASI

33 harita tarandi: bugunku durumda kale dalga dugmesini ORTEN yalniz h14t; ust HUD cubugu altinda KESIK kale h05d ve h09d; portre/buyu dugmelerine sikisik h09t; kale kucuk/avlu bos h01t h01d h03d h05t h06t h06d h07t h07d h12d h15d h16t; yan serit (koyu/bos kenar) h05d h08t h08d h09d h11d h12t h14d h16d (h99 yok); soluk yuvarlak yer isareti plakalar ayni 8 harita (h05d h08t h08d h09d h11d h12t h14d h16d) + h99. Eski n280 listesindeki h06t/h06d "dugmenin altinda" ve h05t "alt kenarda yarim" bugun YOK (yakin ama ortmuyor / kesik degil); h04d ve h15t kalesi bugun kucuk degil.

Olcum: kale kutusu (getBounds -> ekran): (a) kutu dalga dugmesi dikdortgeniyle >%3 kesisiyor; (b) kutu ekran disina tasiyor veya ust cubukla kesisiyor + gozle; (c) portre/buyu dugme bolgesiyle kesisiyor; (d) kale genisligi <=%15 ekran ya da gozle bos avlu; (e),(f) gozle (soluk yuvarlak golge = boyali degil). Kale kutu ve oranlari _analiz.json.

| harita | (a) kale dugme altinda | (b) kale kesik/HUD kenari | (c) dugme/portre yakin | (d) kale kucuk/avlu bos | (e) yan serit | (f) plaka boyali degil | kale genisligi 844 (px, ekran %) | SAHNE OKUMASI |
|---|---|---|---|---|---|---|---|---|
| h01t | YOK | YOK | YOK | VAR | YOK | YOK | 101 (12%) | Kale sag-ortada kucuk (ekran genisliginin %12'si), zeminde, dalga dugmesi ve HUD uzakta; yan serit yok, plakalar boyali tas. |
| h01d | YOK | YOK | YOK | VAR | YOK | YOK | 101 (12%) | Gece, kale sagda kucuk ve yanik surlarla zeminde; dugme/HUD ortusmuyor, serit yok. |
| h02t | YOK | YOK | YOK | YOK | YOK | YOK | 153 (18%) | Kale sag-ortada kapili suruyla zeminde, orta boy (%18); HUD uzakta, kenar serit yok. |
| h02d | YOK | YOK | YOK | YOK | YOK | YOK | 124 (15%) | Sisli bataklikta kale sagda zeminde, orta boy; dugme/HUD ortusmuyor. |
| h03t | YOK | YOK | YOK | YOK | YOK | YOK | 148 (18%) | Kale sag altta surlarla gorsele oturmus, orta boy; dalga dugmesinin hemen ustunde ama ortmuyor. |
| h03d | YOK | YOK | YOK | VAR | YOK | YOK | 129 (15%) | Karli buyuk surlu avlu bos gorunuyor, kale avlunun dibinde kucuk kalmis (%15); dugme/HUD ortusmuyor. |
| h04t | YOK | YOK | YOK | YOK | YOK | YOK | 153 (18%) | Kale sag ustte surlarla zeminde, orta boy; HUD/dugme ortusmuyor. |
| h04d | YOK | YOK | YOK | YOK | YOK | YOK | 195 (23%) | Gece kale sag ustte buyuk (%23) ve zeminde; serit yok. |
| h05t | YOK | YOK | YOK | VAR | YOK | YOK | 110 (13%) | Kale sol altta kucuk (%13) kule ve avlu parcasi, ekran alt kenarina yakin ama kesik degil; dugmelerden uzak. |
| h05d | YOK | VAR | YOK | YOK | VAR | VAR | 150 (18%) | Kale sag ustte, tepesi ust HUD cubugunun altinda kesik; sagda koyu yan serit, plakalar soluk yuvarlak golge (boyali degil). |
| h06t | YOK | YOK | YOK | VAR | YOK | YOK | 101 (12%) | Kale sag altta kucuk (%12) bataklik ruini; dalga dugmesinin ~20 px ustunde, ortmuyor ama cok yakin. |
| h06d | YOK | YOK | YOK | VAR | YOK | YOK | 101 (12%) | Kale sag altta kucuk (%12), dalga dugmesinin hemen ustunde yakin ama ortmuyor; serit yok. |
| h07t | YOK | YOK | YOK | VAR | YOK | YOK | 129 (15%) | Sol ustte genis bos duvarli avlu, kale kucuk (%15) ve avlunun dibinde; HUD/dugme ortusmuyor. |
| h07d | YOK | YOK | YOK | VAR | YOK | YOK | 129 (15%) | Gece sol ustte genis bos avlu ve kucuk kale; dugme/HUD ortusmuyor. |
| h08t | YOK | YOK | YOK | YOK | VAR | VAR | 158 (19%) | Kale sagda zeminde orta boy; solda ve sagda koyu kirmizi yan serit, plakalar soluk gri oval (boyali degil). |
| h08d | YOK | YOK | YOK | YOK | VAR | VAR | 158 (19%) | Kale sag ustte adada, ust cubuga yakin; solda ve sagda koyu yan serit, plakalar soluk. |
| h09t | YOK | YOK | VAR | VAR | YOK | YOK | 129 (15%) | Kale sol altta, portre ve buyu dugmelerinin hemen yaninda sikisik ve kucuk (%15); surlar dugmelerin arkasina giriyor. |
| h09d | YOK | VAR | YOK | YOK | VAR | VAR | 184 (22%) | Kale sag ustte, tepesi ust HUD cubugunun altinda kesik; sagda yan serit, plakalar soluk golge. |
| h10t | YOK | YOK | YOK | YOK | YOK | YOK | 179 (21%) | Buyuk kale ve avlusu sag ortada zeminde (%21), HUD/dugme ortusmuyor; serit yok. |
| h10d | YOK | YOK | YOK | YOK | YOK | YOK | 211 (25%) | Karli buyuk kale (%25) sag ortada zeminde, ekranin en buyuk kalesi; ortusme yok. |
| h11t | YOK | YOK | YOK | YOK | YOK | YOK | 253 (30%) | Mezarlikta kale sag ortada en buyuk (%30) ve zeminde; ortusme yok. |
| h11d | YOK | YOK | YOK | YOK | VAR | VAR | 160 (19%) | Kale sagda orta boy; sagda ve solda koyu yan serit, plakalar soluk yuvarlak golge. |
| h12t | YOK | YOK | YOK | YOK | VAR | VAR | 167 (20%) | Kale sagda orta boy zeminde; solda ve sagda kahverengi yan serit, plakalar soluk gri oval. |
| h12d | YOK | YOK | YOK | VAR | YOK | YOK | 101 (12%) | Kale sagda kucuk (%12) karli; dugme/HUD ortusmuyor, serit yok. |
| h13t | YOK | YOK | YOK | YOK | YOK | YOK | 129 (15%) | Kale sag ustte demirci avlusunun yaninda orta boy; HUD alti ile arasi dar ama kesik degil. |
| h13d | YOK | YOK | YOK | YOK | YOK | YOK | 158 (19%) | Kale sag ustte ust cubuga yakin (tepesi cubuga degmeye yakin), kesik degil. |
| h14t | VAR | VAR | YOK | YOK | YOK | YOK | 129 (15%) | Kale sag altta dalga dugmesinin arkasinda kismen ortulu ve alt kenarda kesik; kutlama platformu solda genis. |
| h14d | YOK | YOK | YOK | YOK | VAR | VAR | 158 (19%) | Kale sag ustte, mor zeminde; solda ve sagda yan serit, plakalar soluk golge. |
| h15t | YOK | YOK | YOK | YOK | YOK | YOK | 201 (24%) | Kale sag ortada buyuk (%24) ve zeminde, dugme/HUD ortusmuyor; serit yok. |
| h15d | YOK | YOK | YOK | VAR | YOK | YOK | 129 (15%) | Gece kale sag ortada kucuk (%15); dalga dugmesi altta ama ortmuyor. |
| h16t | YOK | YOK | YOK | VAR | YOK | YOK | 101 (12%) | Kale sag ortada kucuk (%12) mavi kale; HUD/dugme ortusmuyor. |
| h16d | YOK | YOK | YOK | YOK | VAR | VAR | 158 (19%) | Kale sag ustte orta boy, ust cubuga yakin; solda ve sagda mor yan serit, plakalar soluk golge. (Ilk cekimde HUD dokulari yuklenmemis yesil kutular vardi: RAM sikismasi, yeniden cekildi, temiz.) |
| h99 | YOK | YOK | YOK | YOK | YOK | VAR | 161 (19%) | Kale sag ustte orta boy, tepesi ust cubuga yakin ama kesik degil; plakalar duz gri soluk yuvarlak (boyali degil), yan serit yok. |

Uyari: (e)(f) ve (d) bos avlu yargisi gozle verilmistir; (a)(b)(c) kutu olcumu + gozle capraz kontrol. Ust cubuga yakin (kutu ust HUD bandinda): h05d, h08d, h09d, h13d, h14d, h16d, h99.
