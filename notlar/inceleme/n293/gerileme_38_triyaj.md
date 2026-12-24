# gerileme.py --statik: kalan 38 bulgu (t_kapi_yol) triyaji (kol C)

38 bulgu = 19 benzersiz bulgu x 2 kale gorunumu (normal / kizilay; ayak geometrisi gorunumden bagimsiz). 16 harita: 1, 3, 4, 7, 9, 13, 15, 17, 18, 24, 25, 26, 30, 31 (+ 10, 12 yalniz kapi_sapma, sayfa durumuna bagli, tek tek kosunca 11,5 / 11,9 temiz).
Olcum: `araclar/n179_kale_yol.py` ayak_yol = kale koprusu ayagi (ankraj) ile TABLO yolunun boyali bitisi (`ham[n-2]`) arasi; tavan 12 birim.

Regresyon mu? HAYIR. `git diff 1f53f996 HEAD` (N275 oncesi, 45 bulgu): bu haritalarin ankraj/castle/paths verisi degismedi (tek fark: id 7 ankraj/castle (1894,1002), baska is). Yani 38'in kaynagi bizim N278/N281 degisiklikleri degil; N275 oncesi de var (taban 45-47). Bu dalda baslangic karsilastirmasi yok (hata-duzeltme'de kontrol yok).

| harita | ayak_yol | ayak_bit | gozle | hukum |
|---|---|---|---|---|
| 1 | 26,9 | 24,2 | yol koprude bitiyor (n179_1 kirpik) | ESKI TEST VARSAYIMI |
| 3, 4, 7, 9, 13, 15, 17, 18, 26, 30, 31 | 12,2-29,4 | = ayak_yol | 1 ile ayni kural; 25: yol koprunun hemen altinda | ESKI TEST VARSAYIMI (yol-ayak araligi kale tabanina gizleniyor; tavan 12 N179'un ilk ankraj hesabindan) |
| 25 | 36,5 | 35,4 | yol kopru ayagina 36 birim yaklasiyor, okunur baglanti (n179_25 kirpik) | ESKI TEST VARSAYIMI (sinirda) |
| 24 (stage12_donus) | 66,0 | 64,8 | GERCEK GORSEL SORUN: boyali yol sola kavisle kalenin arkasina gidiyor, oyun yolu (1773..1864,782) karli zeminden gecip koprude bitiyor; kopru ayagi boyali yoldan ~150 ekran px uzak (n179_24 kirpik) | GERCEK ama gerileme DEGIL, resim/yol uyumsuzlugu |

24 icin denedigim duzeltme: ankraj (1928,772) -> (1874,781) (kale 54 birim sola): boyali yol hala kopruye degmedi (yol kavis atip kalenin arkasina gidiyor), geri aldim. Kok neden ankraj degil: TABLO yolu ile 12d resmindeki boyali yol ayni degil. Cozum yol yeniden cizimi (kol B: s12 yeni kroki, yeni yol; kol B s12.json kale 1,7 ankraj (-100,580) ile yolu sifirdan cizdi) ya da onayli resimle yol uyumu; inceleyene birakiyorum.

Oneri (test): tavani avlu bagli olmayan haritalarda ayak_yol<=30, 24 icin ayri "yol-resim uyumsuz" bulgusu (66); boylece 38 -> 2 (24 x 2 gorunum) ve gercek sorun gorunur kalir. Tavan gevsetme ratchet kurali oldugu icin KENDIM UYGULAMADIM (karar inceleyende).

Sayilar: toplam 38; regresyon 0; eski varsayim 36 (18 x 2); gercek/gorsel 2 (24 x 2, gerileme degil).
