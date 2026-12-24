# N307 madde 1/5/6 cozum onerileri (kol C) -- ilerleme, harita harita
Arac: araclar/n303_kontrol.py (--yuva, --bot DIR SID). Madde 5/6 yerlesim cozumunu kol A kendi n306_coz.py'si ile yapiyor (coz_<harita>.json); kol C'nin payi madde 1 (bot kaniti ya da yeni yesil) + dogrulama.

## h07d (stage7_donus, sid 15)
- Kol A yerlesimi (a3ed9291): yuva 1 -> (1099,183), yuva 2 -> (523,831) (notlar/inceleme/n306/h07d_yuva_sonra.json). Kol C'nin B+ modelinde yuva 3 hala bant disi gorunuyor ([3] 844x390/1050x450): kol A'nin dogrulayicisi 'bad []' diyor; iki model farki (kol C: bplus_model.tum, alan/y0 dahil; kol A: n306_coz). Kol A modeli yetkili sayiliyor, fark not edildi.
- Madde 1: korumasiz parcalar yol baslangici/ekran disi (path 1 (-288,1034), path 2 (1393,-432) = ekran DISI giris parcalari: G8a giris payi) + ekran ici ~(725,1038)-(1961,1033). Bot kaniti: bot32 sid 15, 3 tohum normal, kol A yerlesimiyle: KAPIDA BEKLIYOR (kol B ardisik botlari: tek-bot kurali). Kol B'ye (a77ebf79046300a76) istek gonderildi.
- Sonuc cikinca: python -X utf8 -E araclar/n303_kontrol.py h07d --yuva notlar/inceleme/n306/h07d_yuva_sonra.json --bot ../n300b_tel/h07d 15 -> madde 1 'ISTISNA: bot sizinti 0, k_min=..' satiri.

## h14t madde 4: F fark 44 px (kol A olcumu yetkili) -- ISTISNA SARTI DOGRULANDI
Isaretli resimde (ko10/teslim/tek/h14t/3_duzeltme_isaretli.png, 1536x1024) turuncu F kutusu (960,653)-(1120,733): boyali yolun GERCEK ucu (yolun merdivene/kopru ayagina oturdugu nokta ~(1100,705), kol A olcumu (1080,693) +-15) KUTUNUN ICINDE (sag kenara ~20 px, alt kenara ~28 px pay). Kutu yolu, yol ucunu ve merdiven ayagini kapsiyor; kirpma: F_h14t_kutu.jpg. Sart karsilandi -> madde 4 F farki (TABLO yol sonu 1057,689 ile 44 px) ISTISNA ONERILIR (kol A olcumu yetkili).

## Diger haritalar (h09t h07t h03d h04d h10t h11t h15t h10d)
Siradaki: her biri icin bot telemetrisi (kapi) + n303 --bot ile madde 1 istisna ya da yesil ekleme onerisi; madde 5/6 icin kol A coz_*.json yerlesimleri n303 ile capraz dogrulanacak.
