# Düşman zemin gölgesi (N291, seçenek a) - GİRDİ HAZIRLIĞI

Durum: yalnız hazırlandı. Kol C ölçümü (a) seçeneğini seçerse kullanılır. ZIP yok; inceleyen/kullanıcıya verirken ZIP yapılır.

## ChatGPT'ye ne verilecek
- `istem_en.txt` metni (İngilizce, FORBIDDEN listesi ve OUTPUT FILE NAME: dusman_golge.png içerir). Resim eki YOK (referanssız, tek üretim).
- Beklenen çıktı: 1024x512 şeffaf PNG, ortada yatay yumuşak siyah elips (merkez ~%60 opak, kenara doğru yumuşak düşüş), kenarlarda 80 px boşluk.
- Dikkat: ChatGPT bazen şeffaf yerine kareli/beyaz zemin çizer: gelen dosyada alfa kanalı var mı kontrol edilecek (alfa yoksa kullanma, aynı istemi tekrar ETME: kullanıcı kuralı gereği önce kontrol: gerekirse alfa elle çıkarılır: siyah kütle = alfa).

## Oyunda kullanım (oyun ölçekler)
- Tek resim, ölçek oyunda verilir; ayrı küçük/orta/büyük dosya İSTENMEDİ (aynı resmi 3 kez üretmeyiz).
- Elips orantısı ~2,5:1; önerilen çizim genişliği = düşman ayak izi genişliği x 1,3 (küçük düşman ~40-50 px, orta ~60-70, büyük ~90-110 dünya birimi; oyun kodu düşman boyutuna göre ölçekler).
- Çizim: düşman sprite'ından ÖNCE (altına), ayağın tabanında ortalanmış, y'de ayak çizgisinin ~%10 altına kaydır.
- Karışım: normal alfa (siyah + alfa), ek parlama/ışık yok. Yol çok koyu ise opaklık oyunda 0,6-0,9 arası ayarlanabilir.
- Dosya: assets/dusman_golge.webp (derlemede webp'e çevrilir; alfa korunur).

## Kontrol listesi (gelince)
1. 1024x512, alfa var, köşeler tamamen şeffaf.
2. Kenar yumuşak: sert halka/banding yok (1:1 yakın kırpma).
3. Renk saf siyah (renk tonu yok).
