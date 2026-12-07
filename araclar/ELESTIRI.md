# Uzman eleştirmen taraması (7 Aralık) — açılıştan itibaren yeni oyuncu yolculuğu

Yöntem: temiz kayıtla oyun açılır, gerçek dokunuşlarla ilerlenir, her an ekran görüntüsü alınıp eleştirilir (/tmp/tst/yol.py).

## Bulunan ve düzeltilenler
1. Açılış → ana ekran geçişi: logo küçülürken video kutusunun koyu dikdörtgeni görünüyordu. Şeffaf logo anında yerine geçiyor.
2. Kimlik ekranı: yeni oyuncuya ne yapacağı söylenmiyordu. "Bir kader seç: kartlardan birine dokun" ipucu (seçilince kaybolur).
3. Adım noktaları (1/3, 2/3, 3/3) başlık süsünün altında kalıyordu; büyütülüp aşağı alındı.
4. Krallık adı alanı: yazılabilir olduğu görünmüyordu; alanın yanına kalem işareti.
5. Kahraman seçimi: yeni oyuncuya yön yok; Aldric kartına "Yeni başlayana önerilen" şeridi.

## Not edilen (karar/ileri iş)
- İlk bölüm öncesi konuşma 5 satır; ilk dakikada uzun. Hikâye senin kurgun olduğu için kısaltmadım — istersen 3 satıra indiririm.
- İlk bölümde Sarya, Thorgar ve Velmora konuşuyor; oyuncu yalnız tek kahraman seçti ve Thorgar "14. bölümde katılır" diyor. Konsey danışmanı olarak konuşmaları mantıklı, ama "katılır" yazısıyla çelişiyor gibi okunabilir.
- Kahraman kartlarında açıklama 4 satır (standart: en çok 3).
- Yükleme ~15 sn (test ortamında yazılım GPU'su; telefonda daha kısa olmalı) — mağaza paketinde ölçülecek.

## Sıradaki
İlk savaş öğreticisi, ilk zafer, sonuç ekranı, harita rehberi, brifing, kule menüleri, yükseltme, büyüler, yenilgi, 2. bölüm… sonuna kadar.
