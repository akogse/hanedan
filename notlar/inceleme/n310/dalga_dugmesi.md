# N310: Dalgayi Baslat SABIT yer (statik, kod degisikligi yok) (kol C)
SAHNE OKUMASI (n310/stage14_tam_844x390.jpg, stage9_tam_844x390.jpg, stage2_tam_844x390.jpg; yesil/sari/kirmizi/cyan = benim ciziklerim): ust cubuk 0..110 tasarim birimi tamami dolu: sol HP+altin+dalga sayaci 0/N (x~20..1250), hiz ve duraklat x 1304..1586; ust-orta bos DEGIL (ilk deneme "ust-bant orta" sayaci kapatiyordu: GECERSIZ, karedeki yesil kutu bu yanlis aday). h14t: cyan G_sabit kale kutusu sag-alt, mevcut Dalgayi Baslat (sari) kalenin on duvar/kapisinin ustunde; h09t: kale SOLDA ve cok buyuk (G_sabit 885), portre+buyu kumesi (kirmizi) kalenin ustune biniyor; h02t: kale sag-ustte, sag-alt (sari) bos, portre kumesi giris yolunun alt ucunu kapatiyor (yol sol-altta sola cikiyor).
Model: BM.acilis (B+ kamera) + g_sabit.json G_sabit (13 haritalarda None -> 813), kale kutusu = BB cercevesi, plaka = halka (62x35) ve "kule basi" (70, -316..+53) ayri; yol: tum yol noktalari (50 br ariyi), "yol sonu" = kale ankrajina 350 br, "giris" = yol baslangicina 300 br; dugme 490x120 (+kart 330x90), tasarim birimi (H=1080, W=1921/2337/2520). Basparmak: sag el, mesafe (W-170,H-230)'dan. Arac: araclar/n310_dalga.py, n310_hero.py; ham: dalga_adaylar.json, portre_adaylar.json (34 harita x 3 ekran x aday). SINIR: statik tahmin, oyun ici kamera ile ~birkac px/yuzde fark (F kaydirma oyun-ici olcum 197/297 dunya br, statik model 64/109: karar oncesi oyun-ici dogrulama gerekir).

## Dalga dugmesi adaylari: temiz harita sayisi (/34; temiz = kale 0, kapi yok, plaka halkasi 0, yol sonu yok, HUD cakismasi yok) 667 | 844 | 1050
| aday | temiz | basparmak | not |
|---|---|---|---|
| mevcut sag-alt (kart ustte) | 27 / 32 / 32 | kolay | basarisiz: h14t, h03d kale (844, 1050); 667: 7 harita |
| (a) ust-orta, ust cubuk alti | 26 / 0 / 0 | zor | 844/1050'de plaka+yol dolu |
| (b) alt-orta | 0 / 0 / 15 | orta | buyu dugmeleriyle cakisir |
| (c) sag-kenar-orta | 2 / 4 / 7 | kolay | haritanin ortasi: plaka+yol |
| (d) sol-kenar-orta (portre ustu) | 17 / 20 / 20 | zor | giris yollari sol kenardan |
| (e) sag-ust (hiz/duraklat alti) | 6 / 8 / 8 | orta | plaka+yol |
| (f) ust bant, hiz/duraklat SAGI (button genisligi W-1667 ile sinirli: 667'de 254 br) | 28 / 25 / 24 | orta | 667'de dugme etiketine sigmaz |
| (g) alt bant, kart dugmenin icinde (y 940..1050), x merkez W-282 | 34 / 32 / 32 | kolay | 667'de 0 basarisiz; 844/1050'de yalniz h14t ve h03d kale |
EN IYI: (g) = bugunku sag-alt yer, kart dugmenin ustune degil dugme icine alinirsa (menu alt bandi 150 br'in icinde kalir, haritayi yemez). Tum x konumlari (W-282 ... W-1122) taranmis: h14t/h03d kale cakismasi hicbirinde gitmiyor => dugme yeri degil KALE konumu sorunu; baska hicbir sabit yer 34 haritada temiz degil.
h14t / h03d cozumu: kale F'yi yukari al (statik model, kale alt kenari <= 924): h14t (G640): 844 -> F (1718,794), 1050 -> (1718,749); h03d (G765): 844 -> (1894,950), 1050 -> (1894,905); 667'de gerekmiyor. Kale tepesi dunyada kalir (tepe y>=180). Oyun-ici olcum (n306/hud_girdisi.md) h14t icin ~197/297 br istiyor: dogru deger oyun-ici dogrulamayla belirlenmeli; G_sabit yukseltilirse (813) daha cok. h09t kale solda: dugme (sag-alt) cakismaz ama kale/portre kumesi cakisir (bkz. kume tablosu).

## Portre + buyu kumesi (HUD, tek yer herkes icin) - sol-alt mevcut vs alternatifler
Kume = x 10..933, y 793..1076 (portre 286 + 3 buyu). Giris yolu kapanan harita sayisi (667|844|1050), plaka halkasi ile cakisan, kale ile cakisan:
| kume yeri | giris kapanir | plaka | kale |
|---|---|---|---|
| BL mevcut (sol-alt) | 18 / 16 / 16 | 24 / 17 / 16 | 2 / 1 / 1 |
| BR (sag-alt, ayna) | 0 / 0 / 0 | 23 / 20 / 17 | 4 / 7 / 8 |
| BM (alt-orta) | 1 / 1 / 1 | 27 / 33 / 33 | 4 / 5 / 4 |
| SU (sol-ust) | 19 / 19 / 20 | 23 / 21 / 15 | 4 / 3 / 3 |
Giris yolunu kapatan haritalar (BL mevcut, 844x390): 11t 12d 12t 13d 16d 16t 1d 1t 2d 2t 5d 5t 7d 7t 8d 99t (h02t h01d h02d h05t h01t hepsi icinde). BR hepsini cozer ama 7 haritada kaleye biner (11t 14t 15t 16t 3d 5t 6t) ve dalga dugmesini sol-alta iter (sol-alt dugme: giris 4 harita 12t 5t 7d 7t + 9t yol sonu). Not: kume 283 br yuksek, alt bant (150)'ten 130 br tasar: plakalarla cakisma bu yuzden yuksek.
Oneri (HUD karari kullanici): ikisi birden degistirmeden once SECENEK: portre kumesini BR (sag-alt) + dalga dugmesini sol-alt'a koymak 5 giris sorununu bitirir ama 7 kale + 4 giris sorunu getirir; mevcut dizilim (kume sol-alt, dugme sag-alt) 16 giris sorunu + 2 kale sorunu verir. Hicbiri temiz degil: HUD kume yuksekligi azaltilirsa (portre 286->~150, yalniz alt bant icinde) plaka cakismasi da biter: o varyant olculmedi.
