# Giris akisi: kimlik / isim / kahraman secimi (N174, N175)

Odak: secilecek kart. Goz yolu: baslik -> kartlar soldan saga -> alttaki ipucu / Devam. Ana eylem: karta dokun.
Durumlar: kimlik (3 kart), isim, kahraman (4 kart, Aldric "onerilen"). Oranlar: 932x430 ve 844x390 (gecit: giris_kimlik, giris_isim, giris_kahraman).

## Metin denetimi (ANAYASA 4: kisaltma yalniz anlam kaybi yoksa)
| Anahtar | Eski | Yeni | Karar |
|---|---|---|---|
| hero.thorgar.passiveS TR | Demirci ustasi: Balista ve Run +%20, kurma/yukseltme %10 ucuz. | AYNI (geri geldi) | Ara surumde "insa %10 ucuz" idi: "yukseltme" dusuyordu, geri alindi; kap buyudu (kart 660->690, metin kutusu 205->250, 5 satir sigar) |
| intro.oneriKisa EN | RECOMMENDED | RECOMMENDED (degismedi) | Kurdele EN icin buyur ve yatik durur, yazi kucultulmez; TR ile birebir anlam |
| kahraman adi | tek satir, sigmazsa kuculuyordu | iki satira bolunur | bilgi dusmez, yazi kuculmez |
Onceki turdaki (5f71816) Thorgar kisaltmasi da yukaridaki gibi geri alindi.

## Yerlesim
Kart 690 yuksek (ust 281, alt 971), kahraman gorseli 190'a kuculdu (gorsel, yazi degil), ad/unvan/ayrac/pasif 40 birim yukari, buyu simgeleri 60. Kurdele 210, yazi 800 agirlik.
Yuvalar: kimlik_kart_cercevesi, kimlik_metin_plakasi, oneri_kurdele eklendi.

## F20 zafer Tekrar/Harita (N186)
Eski: iki dugme rapor panelinin altinda havada yuzuyordu. Yeni: ortak panel tablasi (490x168) uzerinde, rapor paneliyle hizali; gecit zafer en 932x430 0, 1:1 baktim. F07 (SAVASA BASLA kilic uclari): dugme gorselini 404'e kucultmek etiketi plakaya sikistirdi, geri alindi; cozum PH buyumesi ya da yeni dugme gorseli (karar bekliyor).
