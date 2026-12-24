# Bulut oturumu isi (24 Ara 17:50, inceleyen)
Sen "calisan" hesabin bulut oturumusun. BILGISAYARDAKI OTURUM CALISIYOR: onun islerine ve dallarina yazma (n323-kold, n270-avlu, n270-avlu-olcum, n336-birlestirme, kol-telemetri, main'deki kod). Gizli anahtar isteme, yazma.
1. Push calisiyor mu dene: 'bulut-dogrulama' dalini ac, bos olmayan kucuk bir not dosyasi it. Calismiyorsa dur ve kullaniciya tek cumleyle GitHub baglantisi eksik de.
2. Ortami olc (cekirdek, RAM, node, python, headless Chrome var mi). Denenen yazilir, tahmin yok.
3. TEK ISIN: n336-birlestirme dalinin main'e girmeden onceki oyun ici son dogrulamasi. Dalı OKU, degistirme.
   - Oyunu derlenmis haliyle ac: acilis, ana ekran, 1-32 bolum, Sonsuz, Kizil Ay. Sayfa hatasi, konsol hatasi, eksik dosya, bos/siyah resim ara.
   - h10t h10d h12t h99t h08t h05d: 844x390 ve 667x375, DSF3, dalga sirasinda kare; oyuncu gozuyle buyutup bak.
   - Chrome yoksa GitHub Actions'taki kare akisini 'bulut-' dalindan kullan.
4. Rapor: bulut-dogrulama dalinda notlar/inceleme/bulut/dogrulama.md + kareler. Kusur bulursan DUZELTME, yaz; duzeltmeyi bilgisayardaki oturum yapar.
5. Her 30 dk push. notlar/nabiz.txt'ye (main) 'BULUT ...' satiri ekle: basladi, bitti, bulgu sayisi. main'e baska hicbir sey yazma.
6. NOBET (N341, kullanici istegi): bilgisayar kapaninca isi SEN surdurursun. Her 30 dk push'unda ve isin bitince notlar/nabiz.txt'nin son satirlarina bak.
   - 'BILGISAYAR KAPANDI, DEVIR HAZIR' varsa: nabiza 'BULUT DEVRALDI' yaz, bulut-devir dalindaki notlar/devir.md'yi oku, isleri ayni dallarda surdur. Yukaridaki 'bilgisayarin dallarina yazma' yasagi bu sure icin kalkar.
   - 'BILGISAYAR ACILDI' varsa: yarim isi push'la, 'BULUT BIRAKTI <commit>' yaz, yasak geri gelir.
   - Isin bittiginde ve bilgisayar hala aciksa: kendini saatte bir uyandiracak zamanlanmis kontrol kur (yalniz nabzin son satirlari okunur; degisiklik yoksa hemen dur, kota yakma). Bu arac sende yoksa nabiza 'BULUT NOBET KURAMIYOR' yaz ve kullaniciya soyle.
   - main'e kod birlestirme yine kullanici onayi ister.
