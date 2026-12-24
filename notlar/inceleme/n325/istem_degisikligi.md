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
