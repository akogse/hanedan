# N325: avlu cizdirme maddesi bekler (kol A listesi)
Henuz uretilmemis istemlerde AVLU CIZDIRME bekler; deneme gecerse istemden cikar, yerine "yol ucu + duz bos zemin" yazilir.
Haritalar: h07t h03d h14t h13t h13d h15d h03t h05t h06t h06d h12d h16t + h16d h08d h08t h12t h09d h14d h11d h05d h99.
Cikarilacak paragraflar (n288_istem.py / n294_zip.py sablonundan):
1. 'COURTYARD: ...' is maddesi (avl degiskeni, n288_istem 'genis' modu): iki varyant ('enlarge ... YELLOW outline' ve 'already large enough ... G700 ... keep it exactly').
2. Image 2/3 aciklamasindaki 'YELLOW outline + arrow = courtyard' ve 'BLUE frame' ifadeleri; isaretli resimdeki sari avlu poligonu/mavi cerceve (hayalet katmani, n303_tek.py hay_not / FIXED CASTLE GHOST paragrafi).
3. FORBIDDEN: 'other than the courtyard enlargement' ve 'yellow/blue marks' ifadeleri.
4. BRIDGE FOOT TRANSITION: kalir ama 'castle bridge or stairs will meet' yerine 'road end + plain flat empty ground beyond F' (kale takimi kodda; F = boyali yolun ucu).
5. Is sayisi basligi ('N jobs') ve n306_norm numaralama yeniden hesaplanir.
h16d/h08d/h08t on hazirliklari bu modele gore (avlu maddesi hic yazilmadi).

## h08d / h08t yol kopuklugu (koordinator karari)
Kod yolu belirleyici (dusman TABLO yolunda yurur); boyali resim TABLO yoluna uydurulur.
- h08d: TABLO yol sonu (1197,633) iskele direginde; boyali yol iskeleye (1235,368) cikiyor (~268 px). Istem: 'REMOVE OLD ROAD' paragrafi (kirmizi X (1150,440) ve (1235,372), duz kaldirimla doldur) + 'BRIDGE FOOT' isi TABLO yolunu cizdirir ((1140,450) -> (1197,450) -> F (1197,633)). is sayisi 'four'. Arac: araclar/n318_paket.py (spec: kirmizi_xler, rem_par, ek_is, njob).
- h08t: boyali yol (1195,745)'te bitiyor, TABLO yol sonu F (1212,813); turuncu kutu ikisini kapsar (1115,715)-(1275,850), istem yola tas baglanti cizdirir. Madde 4 dE 11.4/12 sinirda: resim sonrasi tekrar bakilacak.
Diger 7 harita icin ayni kontrol: TABLO yol sonu ile boyali yol ucu arasi >40 px ise bu kalip kullanilir (h12t h09d h14d h11d h05d h99 olcumunde aranacak).

## N327 (YOUR ARTISTIC JUDGEMENT) uygulama
araclar/n318_paket.py: FORBIDDEN'dan sonra, OUTPUT FILE NAME'den hemen once 'YOUR ARTISTIC JUDGEMENT' + harita-ozel KILITLI listesi (yol seyri/genisligi/uclari ve F, plaka sayisi+yerleri+boyu G1..Gn, kale icin bos duz zemin, cerceve/olcek 1203x802 @ (166,111), 1536x1024, dosya adi) + 'AFTER THE IMAGE' (TR en cok 5 satir). Uygulanan paketler: h16d h08d h08t h12t h09d h14d h11d h05d (h99 yuva cozumu bekliyor). Teslim edilenlere (h04d h10t h10d h07d h09t h11t h15t) dokunulmadi. Henuz paketi olmayan haritalar (h07t h03d h14t h13t h13d h15d h03t h05t h06t h06d h12d h16t) ayni arac+bolum ile uretilecek; mevcut tek/<h>/istem.txt'lerine bolum eklemek icin n318_paket'teki 'add' metni kullanilabilir.
