# N307 (c2) madde 1 bot verisi: h07d (stage7_donus, bolum/sid 15)
Kaynak: kol B kosulari scratchpad/n300b_tel/h07d/h07d_b15_z1.0_t{0,1,2}_d1.json (bugunku TABLO yuvalari, 10 yuva, dengeli plan, normal zorK 1.0). Kol A a3ed9291 yerlesimi (yuva 1->(1099,183), yuva 2->(523,831)) kol B kuyrugunda (cikti n300b_tel/h07d_sonra/); gelince ayni olcu tekrar edilir.

| olcu | t0 | t1 | t2 |
|---|---|---|---|
| gecti / kale | evet 33/33 | evet 33/33 | evet 33/33 |
| kaleye sizan (dalga sizan toplami / kacak) | 0 / 0 | 0 / 0 | 0 / 0 |
| yer dusmani kale hasari, ucan kacak | 0, 0 | 0, 0 | 0, 0 |
| korumasiz sure (dusman-sn, hicbir kule menzilinde degil) | 12045 | 11544 | 12667 |
| toplam yer dusmani suresi (isi.konum x0,5 sn) | 16402 | 15454 | 16892 |
| korumasiz pay | %73 | %75 | %75 |
| korumasiz hucre (40 br) / en yogun hucre sn | 153 / 402 | 172 / 410 | 165 / 402 |

Yorum: sizinti 0 ve kale hic hasar almiyor (3/3). AMA korumasiz sure payi yuksek (~%74): yol uzun, dusmanlarin cogu zamani kule menzili disinda geciyor; savunma kahraman/buyu/kuleye yetisiyor ama yerlesim kapsami dusuk. k_min (n301 bolum 15) HENUZ YOK (kol B taramasi b1-b4'te). Yani 'sizinti 0 VE k_min var' kosulunun yarisi saglaniyor.
Arac satiri (n303_kontrol --bot): madde 1 -> ISTISNA 'bot sizinti 0, k_min=n301 yok'. ONERI: inceleyen yazili istisnayi k_min gelince versin ya da yeni yesil (korumasiz payi dusuren) eklesin; kol A yerlesimi sonrasi korumasiz payi olculur.
