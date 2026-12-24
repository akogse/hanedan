# h99 (stage99_tam) dikey E genisletmesi: hesap (kol C, N289)
Olcu: n287_serit.py, seritYok acik, yuva ekran y (merkez). HUD siniri = MU+20 (844: 59.7, 1050: 65.8).
- 844x390 z=1.0: en ust plaka ekran y 48.3 -> 11.4 px eksik (plaka 2 ve maden 22)
- 1050x450 z=1.1: en ust 29.6 -> 36.2 px eksik (2,6,10,22); yuva bandi 334 px, kullanilabilir 450-65.8-62.5=322 px: 12 px sigmiyor
- 667x375: sorun yok
Gerekli UST BANT (dunya birimi, ekran px / z): 844: ~12; 1050: 36/1.1 = ~33, +12/1.1 (bant siglmasi icin) = ~44.
=> Karta yaz: "dikey E: UST'ten en az 45 dunya birimi (~%3,5 yukseklik; guvenli 60) genisletme; plaka/yol/maden koordinatlari ayni kadar asagi kayar (y0 += bant)". Maden plakasi 22 resimde boyali: kod ile oynatilamaz, bu yuzden resim genislemesi tek temiz yol.
Sonuc: kartta GEREKLI (yalniz 1050/844 icin; 667 gerekmez). Kol B kartina (stage99_tam.md, baska dal) bu satir eklenmeli; ben o dosyaya yazmiyorum.
