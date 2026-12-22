# s5_donus kroki önerisi (10 deney tutmadı; N241 kol-harita)

Onaylı ilk ziyaret resmi harita05_tam.png'den yol ELLE izlendi (6 px aralık; x=1,5*px, y=1,5*py-240; sağ U-dönüşü G8b için tam yarıçaplı yay, R~133): bu yol alt sol köşeden girip sol kenardan çıkar, üst sırtta doğuya, ortada batıya döner, alt-sola kıvrılıp kale köprüsüne (885,885) varır. Spec: `araclar/harita_tasarim/s5.json` (dönüş, yeni `guney` kolu: alt kenardan girip köprüden hemen önce ana yola katılır; tam-dışı oran %97). G8/G8e/G8g/yapılabilirlik tamam (G8g 62 px), AMA yuva en çok 8 (1 gereksiz; G8c <%8).

**Neden:** yol üst yarıyı tutuyor; kale kutusu (816..1256, 481..921) alt ortayı kaplıyor; yuva kuralları (yola uzaklık 125..300, güvenli x 408..1896, y <= 870, kale kutusu ±125/60) yalnız iki bant bırakıyor: üst-ortada tek sıra (üst ve orta bacak arası 273 birim, iki sıra sığmaz) ve kale solu/sağı. 533 aday var ama 250x126 aralıkla 8 plaka sığıyor. Alt yarı yola >300 uzak.
**Denenen (hepsi 8):** marj 0, yuva_cv_min 0,035-0,07, 6-9 tohum, arazi katmanı küçültme, odak daraltma, kol yeri.
**Öneri (kullanıcı/inceleyen karar):** (a) bu harita için yuva_min 8 kabulü (bot kanıtıyla), (b) dönüş resminde ilk ziyaretteki yolu koruyup alt yarıya ikinci bir uzun kol (yeni kol alt-sağdan) ya da (c) kale ankrajını ilk ziyaretle aynı tutup yuva menzil sınırı (300) harita başına 360'a. Resim yeniden çizilmeyecek (N227).
