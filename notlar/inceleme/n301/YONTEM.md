# N301 yontem (hizlandirilmis tarama)

Sonuc: bot alt siniri, insan degil. Strateji "dengeli" (bot32 deneme 1), normal zorluk. Yuva alt kumesi yol kapsamasina gore greedy secilir (en az katkili yuva once atilir; maden yuvalari hep kalir); daha iyi kume denenmedi. "Gecti" = kale > 0 ve son dalgaya ulasti.

Hizlandirilmis kural (koordinator karari):
1. Ilk gecis TEK TOHUMLA (tohum 0) ve yalniz k=2 ve k=%45'te; ikisi de gecerse min <= 2 yazilir (ek olarak k=1 tek tohumla denenir) ve bolum biter.
2. Gecmeyen bolumde ikili arama tek tohumla yapilir; SINIRDA (min k ve min k-1) 3 tohumla dogrulanir (k 3/3 gecmeli, k-1 3/3 gecmemeli; degilse k kaydirilir).
3. Zirhli (strateji 3): yalniz min k-1'de tek tohum. zorK 1.5: yalniz min k ve k-1'de tek tohum.
4. Ortak bot kilidi 8 kosuluk bloklar halinde tutulur; kol C/A "kilit_bekle.txt" yazarsa blok biter. RAM >= %85 ise bekler.
5. Her kosuda tam telemetri yazilir (N302 SEMA.md); ayni harita tekrar oynatilmaz.
6. Bolum 1-4 eski kuralla (3 tohum, %100/80/60/45 + k=2,1) olculdu: sonuclari ayni anlamda (min k) ama daha sikidir.
Uyari: tek tohumlu ilk gecis gurultuludur; sinir 3 tohumla dogrulandigi icin min k guvenilirdir, "min <= 2" satirlari tek tohumluktur.

Not (kilit carpismasi): ~07:20-07:22 arasi kol D ile 1-2 dk kilit cakismasi oldu (bolum 30 olculurken). Bot simulasyonu adim tabanli (oyun zamani sanal, saat/kare hizina bagli degil) oldugu icin sonuc etkilenmez; tum n301 kosularinda basarisiz/None kosu yok (b*_sonuc.json kale alanlari dolu), bu yuzden tekrar kosulmadi.

## Bolum 31 (h15d) diger stratejiler (tam 9 yuva, tohum 0, normal)
Dengeli (--sadece=1) 0/37 kaybediyor. Digerleri: alan(2) GECTI 9/39; zirhli(3) GECTI 37/37; alan-derin(5) 0/37; dengeli-derin(6) 0/39; kisla-bekle(7) GECTI 37/37; zirh-derin(8) 0/37; kisla-nobet(9) GECTI 26/37; zirh(10) 0/39; (4: 0/37).
Sonuc: bolum 31 gecilebilir, ama dengeli strateji ile degil; "min kule" burada strateji bagimli. Dengeli alt siniri tanimsiz, zirhli/kisla ile 9 yuvada rahat geciyor; min k bu stratejilerle olculmedi. Bolum 32: min 13 (zor 13 gecmedi, havuz 21).
