# N336 birlestirme (yan dal n336-birlestirme, kaynak dallardan, merge commit; main'e push YOK)
Taban: origin/n323-kold 069fdb0c (kol D; a07fa20d YERINE: yol uzatmasi yok, yavasalama x0.75, h11t zikzag kalir). GOZ BEKLEYEN: isik 667 / dusman sirasi / zikzak (gozden gecmedi).
## Sira ve sonuc
1. n323-kold 069fdb0c (taban): h10t+h10d takim acik (TABLO takim.acik:1 yalniz h10t, h10d), kaide kodu (?kaide=1; h12t kaide varsayilani KAPALI), takim kodu, dusman kapi sirasi, kamera taslagi.
2. n270-avlu (kol C: n303 m5 HUD eki, n325_tasma, harita_gruplari, notlar): temiz merge; tek catisma notlar/inceleme/n332/sabah_kararlari.md (add/add, iki taraf satirlari birlestirildi). kaynak/oyun.js + index.html otomatik birlesti.
3. n316-kod (kamera z h05d 0.85 / h09d 0.8, ?kenar=1): temiz merge, oyun.js derlendi.
4. n270-avlu-olcum (kol A): TAM BIRLESTIRILMEDI. Ayri soy (merge-base 6a920296; 166 commit, 1248 dosya), n323-kold ile add/add catismasi ~100+ dosyada (assets/tablo_*_onsur.webp, araclar/n270_avlu.py, n270_spec.py, n303_kontrol.py, notlar/inceleme/n270/*/avlu.json, onsur_kontrol.jpg, e_paketi_v2, __pycache__ .pyc, e_kenar_notlari_en.json). Yol-sinirli alindi: araclar/n335_hud_eval.py, n335_hud_test.py, notlar/inceleme/n335/hud_cam_*.json/hud_yuva. Karar gerekli: kol A paketleri (SP/ko10/teslim) zaten asset olarak ayri akis; tam merge icin once n323-kold ile hangi taraf asset'inin kazanacagi (onsur webp, avlu.json) kol A+kol D birlikte secmeli; ben otomatik cozmedim (ikili dosya catismasi).
Diger catismalar: TABLO satirlari: temiz (farkli haritalar); derle.py: degismedi.
## Gerileme sonuclari (mrg = n336-birlestirme, kb = n323-kold 069fdb0c ayni yerel kosu)
- gerileme.py --statik: ikisi de 41 bulgu/300 kontrol, bulgu listesi AYNI (diff bos; yeni gerileme yok; kirmizilar onceden var: zemin_kucultme 20, ex_veri 4, gerileme_listesi 4 vb., harita_denetim/FileNotFound tablo_stage12_donus_e.webp 2 tarafta da).
- node: n325_takim_test, n335_kaide_test, n335_kamera_test, n335_yol_test, n278_kale_test: ikisinde de 0 bulgu. n325_kilit 3 kurulum 0 kirmizi, --test 0 kaldi: ikisinde de ayni.
- n303 (h10t --takim): 1 kirmizi plakalar N280 korumasiz yol parcasi 1256 br (onceden), digerleri YESIL. h10d: m1 korumasiz yol 928 br, m5 HUD kule G9 plaka G11 (n335 m5 ek, YENI kilit; gercek yuva), m9 G3 yola degiyor 0.86 (onceden). n315_kilit stage10_tam/donus TEMIZ.
- kalite_gecidi tr 844x390 (mrg): kucuk 96, diger siniflar 0 (tasma/binisme/kenar/yuva/kesik 0). 900 s zaman asimi (rc 124) sonunda; taban kosusu sonucu asagida.
- kalite_gecidi taban (n323-kold 069fdb0c): kucuk 96, diger siniflar 0 => birlestirmede fark yok (ikisi de SINIFLAR satirini yazdi; surec sonunda takildi/zaman asimi, sonuc satiri gecerli). N337 notu: kol D E asset hazir deyince ktx-e-tetik dalina notlar/ktx_e_liste.txt push (ktx_e.yml, PSNR>=38).
## Karar (inceleyen): birlesik dal = n323-kold + n270-avlu + n316-kod + secili araclar
n270-avlu-olcum (kol A) paket/teslim/not deposu, oyun derlemesine girmez; tam merge YAPILMAZ, yalniz gereken araclar (n335_hud_*, n337_yol.py, n337_video.py vb.) alinir; asset catismasi yok.
h10d: m5 HUD kule G9/plaka G11 ve m9 G3 yola degiyor = gercek yuva sorunu; kol D'ye iletildi (yerlesim duzeltmesi, resim yok).
## Video istem paketleri denetimi (h12t h99t h08t h05d): 4'u KIRMIZI (JUDGEMENT/LOCKED/AFTER yok; maske kenar seridi istemle celisiyor); kol A'ya yazildi.
# N336 birlestirme notu (kol C icin): asagidaki uc kirmizi birlestirmeden once de vardi

Kosu: `python -X utf8 araclar/gerileme.py --sec t_kapi_yol,t_zoom_uclari,t_alan_ex`

| Surum | Bulgu / kontrol |
|---|---|
| 2f78627b (n323-kold'un baslangici) | 49 / 3 |
| 069fdb0c | 49 / 3, bulgu satirlari tabanla birebir ayni |
| e4871a86 (guncel, kale boyu duzeltmesi) | 36 / 3: tabandan 21 satir eksik, 8 satir fazla |

Sonuc: uc kirmizi da 2f78627b'de var; 069fdb0c'ye kadarki kol D isi yeni bulgu eklemedi. main'de araclar/gerileme.py olmadigi icin main'de KOSULMADI.
069fdb0c'nin ilk tam kosusunda bir satir fazlaydi (1_normal: kapi noktasi 32,7 birim sapmis); tek basina tekrar kosuda cikmadi. Nedeni arastirilmadi.

## Kok neden
- **t_alan_ex**: denetimin formulu eski. `b_alan_ex` olcegi `max(zc*0.8, sig)` diye hesapliyor; oyunun setupCamera'sinda bundan sonra N225 (ex), N260 B+ (yuva bandi), N292 ve N316 kurallari geldi. Bolum 24: oyun 0,6380, eski formul 0,8367. (Kod okumasi.)
- **t_zoom_uclari**: denetim calismadan dusuyor: `birebirOlcek` None iken `max()` icinde sayiyla karsilastiriliyor. zoom_olcum.OLC, `TB.img` dokusu bellekte yoksa None donduruyor. Hangi bolumde ve dokunun neden olmadigi (parcali resim olabilir) olculmedi.
- **t_kapi_yol** (47 satir): kopru ayagi yol cizgisinden 12 birimden uzak (12,2-66) ya da kapi noktasi yuvalar.json'dan sapmis (16-88). Haritalar 1, 3, 4, 7, 9, 10, 12, 13, 15, 17, 24-28, 30, 31. Veri mi eski, kusur gercek mi harita harita ayrilmadi.

Hicbir kilit gevsetilmedi, denetim kodu degistirilmedi.
- Guncelleme: n323-kold 499d5fbb merge edildi; tek catisma h05d TABLO satiri: n323-kold'un yeni yerlesimi + kamera z 0.9 alindi (n316-kod z 0.85 yerine; kol D yeni yuva duzeni). Mantik: h05d resmi/yuvalari kol D'nin.
- Guncel dal testleri: node 5 test 0 bulgu; gerileme --statik 39 bulgu/300 (onceki 41; yeni gerileme degil, n323-kold guncellemesi 2 bulguyu kapatti).

## Guncel dalin ayrimi (e4871a86)
- **Giden 21 satir**: "kapi noktasi yuvalar.json degerinden sapmis" bulgularinin hepsi. Veri eski degilmis, gercek kusurmus: kale boyu kaydi (n278AV) savaslar arasinda sifirlanmiyor, avlusuz harita onceki savasin kale boyunu aliyordu (bolum 13: 440 yerine 549-795 birim). Duzeltildi.
- **Yeni 8 satir** (bolum 11, 14, 22, 99): yeni takim haritalari. Denetim yolu boyali yolun son noktasina kadar sayiyor, takimda kopru ondan sonra geliyor. Karelerde yol kopruye variyor. Denetim DEGISTIRILMEDI.
- **Kalan eski satirlar** (1, 3, 4, 7, 9, 13, 15, 17, 24-26, 30, 31): kopru ayagi yol cizgisinden 12-66 birim uzakta. Kirpikla bakilan 1, 3, 9, 25, 30'da yol kopruye baglaniyor; **24'te (h12d) gorunur kusur: yol kalenin sol duvarina variyor**. 4, 7, 15, 17, 26, 31'e bakilmadi.
- Guncelleme: n323-kold b0d6cdd4 (N338 kapanis) merge edildi; tek catisma bu dosya (iki tarafin satirlari korundu); gerileme --statik 15 bulgu/300 (artis yok), 5 node testi 0 bulgu.
