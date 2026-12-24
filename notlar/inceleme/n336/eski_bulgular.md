# N336 eski gerileme bulgulari: TEK liste (n336-birlestirme, gerileme.py --statik: 39 bulgu / 300 kontrol; onceki olcum 41, n323-kold guncellemesiyle 2 azaldi)
Not: main'de araclar/gerileme.py yok, karsilastirma tabani yok: 'main'de olmayan' = tum liste. n323-kold tabaninda ayni 41 (simdi 39) bulgu vardi, birlestirme yeni bulgu eklemedi (diff bos). Sinif: GERCEK = urun/veri kusuru, ESKI = test/liste/arac eskimesi, BELIRSIZ = bu turda kok nedene inilmedi.

| # | Bulgu (adet) | Harita/test | Sinif | Onerilen is |
|---|---|---|---|---|
| 1 | zemin_kucultme_sinirli (20) | harita_stage3_donus: yuva 0-42, 0-43, 1-27 ... araligi 238 birimin altinda (20 cift) | BELIRSIZ (muhtemel GERCEK: bu haritanin yuva yerlesimi N152-4 araligina uymuyor; h03d eski yerlesim) | h03d yuva araligi: kol D yerlesimi ya da mandal degeri (esik gevsetmeden) karari; harita kol D'nin |
| 2 | metin_mantik (4 satir, 2 tutmayan) | sozluk end.castleStars ve end.canStars: TR/EN yer tutucular farkli | GERCEK (kucuk metin kusuru) | iki sozluk anahtarinda yer tutucu ({n} vb.) TR=EN yap |
| 3 | gerileme_listesi_tam (4) | kale_dyn_bayrak, kale_sabit_bayrak, hayalet_kilidi, kale_dyn_birim: notlar/inceleme/gerileme.md'de satir yok | ESKI (dokumantasyon eksigi, kontrol calisiyor) | gerileme.md'ye 4 satir ekle |
| 4 | genis_resim_serit_yok (3) | harita_stage6_donus 844x390 (disi_x %6) ve 1050x450 (%12,8); harita_stage11_tam 1050x450 (%5,3): resim disi gorunen alan > 0 | GERCEK (G11 ihlali; genis_resim bayrakli, B+ acik) | h06d ve h11t icin ex/E genisletme ya da kamera kenar secenegi (?kenar=1 benzeri) karari; ANAYASA G11 |
| 5 | tablo_alan_ex_veri (2) | harita_stage11_donus ex=192 gorsel 3072 (beklenen 3840); harita_stage16_donus ex=213 gorsel 3072 (beklenen 3924) | BELIRSIZ (TABLO ex yazilmis ama asset 3072: ya asset eski ya TABLO ex fazla) | h11d/h16d: kol D'ye sor, asset E 3924 mi, yoksa ex=0 mi |
| 6 | envanter_eksilmez (2) | canli/tablo_stage1_tam.mp4 ve canli/tablo_stage1_tam_maske.png 'eksildi' (dosyalar dalda VAR) | ESKI (envanter kaydi/yol olcutu; dosyalar mevcut) | envanteri yeniden kilitle (--kilitle) ya da kaydi dogrula |
| 7 | t3b_boru_yeri (1) | oyun.js'te imza 'paths[s.path].at(this.boruYeri(s))' yok; boruYeri fonksiyonu var (satir 27878, kullanim 27928) | ESKI (kod yeniden yazilmis, regex imzasi eskimis) | kontrol regex'ini mevcut boruYeri kullanimina guncelle (davranis testi ile) |
| 8 | arayuz_mandal (1) | bilesen disi add.text 266 > tavan 265 | GERCEK (1 fazla serbest yazi; kol D/n323 degisikligi) | yeni add.text'i Plaka/Dugme bilesenine tasi (tavan arttirilmaz) |
| 9 | ara_zemin_durumu_guncel (1) | araclar/ara_zemin_durumu.json tablo verisinden eski | ESKI (turetilmis dosya) | python araclar/harita_genislet.py --durum --yaz |
| 10 | harita_denetim (1) | kontrol calismadi: assets/tablo_stage12_donus_e.webp yok (dosyalar e_a/e_b iki parca) | ESKI (arac tek parca dosya adi bekliyor; h12d iki parcali E) | harita_denetim'in parcali E dosyalarini (e_a/e_b) taniyacak guncellemesi |
Toplam 20+4+4+3+2+2+1+1+1+1 = 39.
Oncelik: gercek urun kusuru 3 kalem (#4 G11 serit, #2 sozluk, #8 add.text) + #1/#5 belirsiz (kol D). Geri kalan 5 kalem test/liste eskimesi (kozmetik is, urunu etkilemez).
Dogrulama durumu: #6, #7, #10 icin dosya/kod varligi bu turda elle bakildi; #1 ve #5 kok nedene inilmedi (BELIRSIZ).
