# N345 H0 iPad bandi (bulut)
Kok cozum: tuval oraninin alt siniri 16:9 -> 4:3. Yalniz T < 1920 (16:9'dan dar) ekranlarda davranis degisir.
Ek: alt menu ve ust kaynak plakalari sigar; rehber "gec" yazisi portreye binmez; genis pencereler (magaza, kahraman, brifing) kuculerek sigar; dar haritalarda (16 19 23 28 32 199) kamera yana kayar.
Olculdu (1024x768): 34 savas sahnesinde yuvalar ekranda (log temiz). 5 node testi 0, gerileme statik 15 (degismedi).
Goz: 1024x768'de acilis, harita, savas, kahraman, magaza, san salonu, ayar, etkinlik, takvim, vakayiname, brifing; 1194x834'te acilis, rehber, savas.
BAKILMADI: zafer/yenilgi, duraklat, 1080x810 1133x744 1180x820 1366x1024, telefon once/sonra piksel farki, "bos bant pikseli = 0" kilidi (yazilmadi).
ACIK: Tac Agaci karesi 1024x768'de de 844x390'da da yalniz karartilmis harita cikti (iPad'e ozgu degil; test yontemi mi kusur mu dogrulanmadi). Vakayiname kitabinin ust/altinda koyu zemin var (resim 3:2).

## N353 eksikleri (tamamlandi)
Duraklat, zafer, yenilgi: 1024x768 ve 1366x1024'te goz (zafer/yenilgi 1133x744'te de). Acilis, harita, savas: 1080x810 1133x744 1180x820 1366x1024.
Bant kilidi: araclar/n345_bant_test.js (6 iPad + 4 telefon; telefonlarda tuval eski formulle ayni). Tarayicida tuval = pencere.
Telefon once/sonra: tuval genisligi ayni (test) ve diger degisiklikler T < 1920 kosullu; PIKSEL farki karsilastirmasi yapilmadi (canli animasyon).
