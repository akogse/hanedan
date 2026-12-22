# s8 (Kızıl Pençe Kalesi, bölüm 14, F kıyı) kroki önerisi: 10 deneyden sonra TUTMADI

Taslak: `araclar/harita_tasarim/s8.json` (paketlenmedi). Tasarım: soldan (üst yükseklik) giren yol doğuya yürür, sağda aşağı kıvrılıp batıya döner, kuzeye çıkıp deniz koyunu (alttan giren dar koy, gec katmanı) iskele-geçitle batıya keser, batı kıyıda güneye inip alta, oradan sol alttaki kaleye varır.

## Neden tutmadı
- En iyi sonuç 9-11 yuva; sık ihlal: G8b kavis < 120 (iskele-geçidin iki yanındaki dar dönüşler) ya da yolun kendi kale kutusundan geçmesi.
- Yuva alanı x 639..1666 ile sınırlı (güvenli alan + plaka marjı). Kale sol altta olunca alan >=%85 kuralı yolu sağ uca (x>=~1860) sürmeyi zorluyor; yolun sağ ucu (x>1666) yuva göremeyen ölü uzunluk oluyor. Koy da (gec) ortadaki yuva bölgesinin büyük kısmını plakaya kapatıyor.
- Rastgele tırmanma, ihlali cezalandırınca 7 yuvaya düştü (kavisli iskele geçişi + sol alt kale + sağ uç üçlüsü birlikte sığmıyor).

## Alternatifler
1. Koyu kısalt (dar nehir ağzı gibi, elips ry 400 yerine 250, yalnız üst-orta) ve yolu koyun KUZEYİNDEN geçirip iskeleyi yola değil yan öğeye (ikincil) bağla; yol kıyıyı karşıdan kesmek yerine kıyıya dik bir iskele çıkıntısı yanından geçsin (görsel ‘iskele’ kalır, gec kuralı kalkar).
2. Kale konumunu sağ-orta yerine 'merkez tepe'ye al (alan kuralı yolu sağ uca sürmeyi gerektirmez); koy sol yarıda, iskele-geçit solda.
3. Yolu soldan değil alt kenardan (alt kenar girişi) başlat; koyun doğu kıyısından yukarı, iskele-geçitle batıya, kaleye (sol üst).

## Hangi kural gevşemeli
- G8b alan (>=%85) kuralının kale x kapsamı ve yuva x aralığı (SAFE_X 408..1896 - plaka marjı 116): sol kale + sağ uç yol birleşimi için marj x'i 116 -> 60 ya da alan eşiği %80 (kullanıcı kararı).
- ya da gec (koy) katmanında yolun yalnız iskele noktasında su içinde olması kuralı gevşetilip koy dar ve kısa tutulabilir.

## G8g notu (N241)
Yol kale sprite kutusunun HER yerinden >= 60 px (113 birim) uzak durmalı (yalniz kapi koprusunde birlesir; kale ankrajinin 220 birimlik yaricapi serbest). Bu oneriyi uygularken ust/yan bacaklari kale kutusundan en az 113 birim uzak tut (`harita_paket.py --olc` g8g). Bkz. anayasa_G8g_onerisi.md.
