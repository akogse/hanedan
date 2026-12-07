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

## 7 Aralık öğleden sonra (kullanıcı bildirimleri dahil)
6. Yenilgi ekranı: son satır düğmelerin altına giriyordu, öneri satırı çerçeveye taşıyordu → içerik kendi kabında; taşarsa alışkanlık satırı düşer, gerekirse kap hafif küçülür; satır genişliği 880.
7. Savaş ekranı sağ-sol kenarları: büyütülmüş koyu kopya keskin bir çizgiyle bitiyordu → harita kenarı aynalanarak devam ediyor (ek yeri birebir), dışa doğru yumuşakça kararıyor.
8. 4. harita (köprülü dere): kullanıcının videosu ile dere akıyor (maske yalnız dereyi seçer; kale/yuvalar ressam görseli). 6. bölüm ve dönüşleri.
9. İlk bölüm: savaştan önce iki kule kartı üst üste açılıyordu → öğretici kuleleri kendi gösteriyor; öğretici eli artık açık halkada Gözcü Kulesi düğmesini gösteriyor; öğretici kutusu kule bilgi şeridinin üstüne binmiyor.
