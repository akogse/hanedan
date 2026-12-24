# N117 yazı sistemi: kalan işlerin ölçümü (21 Ara)

Ölçüm: headless Chrome, TR, 932x430 (dsf 3); 50 ekran/durum. Her görünür `Text` için rol, büyütme oranı, doku boyu ve yazının altındaki zemin parlaklığı okundu.

## 1) Roller

- Kaynakta yazı çağrısı: 316 tek satırlık `add.text(`, satıra bölünmüş `add\n.text(` ile 345. Hepsi `Bs()` içindeki ortak kapıdan geçer.
- Renk ifadesine göre statik dağılım (345): altın 171, gövde 96, renkli 26, mürekkep 8, duruma göre iki rolden biri 29, çalışırken belli olan 15.
- Ekranda erişilen ayrı çağrı yeri: 181 (altın 100, gövde 54, renkli 15, mürekkep 8, altın rakam 4). Kalanı bu turda açılmayan durumlar.
- Ekranda görülen yazı nesnesi: altın 1870, gövde 283, altın rakam 147, renkli 23, mürekkep 20. **Rolsüz: 0.**
- Parşömen üstünde altın ya da koyu zeminde mürekkep: bulunmadı. Zemin ölçümünün işaretledikleri (harita madalyon sayıları, "3. ÇAĞ") görüntüden bakıldı: kendi koyu zemin/konturlarında, rol doğru.

Koddaki açıklar (kökten düzeltildi, `kaynak/oyun.js`):

1. `"#fff"` gibi 3 haneli renk role oturmuyordu (iki ölçüm yazısı farklı kontur/gölgeyle ölçülüyordu). `rolBul` artık açar.
2. Rollü yazıda tanınmayan bir renk (`rgba(...)`) `setColor` ile verilirse renk sessizce yutuluyordu. Artık uygulanır.
3. Kendi gradyanını `setFill` ile kuran yazıda rol tonlaması da biniyordu (harita madalyonunda rakam olmayan işaret). Artık tonlama kalkar, rol kalır.

## 2) Çözünürlük

- `setResolution(min(3, q*1.25))` zaten vardı (N117 öncesinde de aynı). Kalmış bulanık yazı yok: büyütme oranı (cihaz pikseli / doku pikseli; 1'in üstü bulanık) telefonda en çok **0,89**, tablette (1366x1024, dsf 2) en çok **0,67**. 1,02'yi geçen yazı: 0.
- Doku çözünürlüğü: telefonda 1,49, tablette 2,37.
- Yazı dokusu belleği, 7 ekranın toplamı: N117 öncesi 16,82 MB, şimdi 16,17 MB (artış yok). Tek ekranda en çok yaklaşık 4,9 MB (brifing).
- Çözünürlük değiştirilmediği için kare hızı ayrıca ölçülmedi. Ölçüm durağan karelerde yapıldı; kısa büyüme animasyonlarının ara kareleri kapsam dışı.

KARAR: çözünürlük katsayısına dokunulmadı; oran her ölçümde 1'in altında.

## 3) Önce/sonra

`ana_menu_adi.jpg`, `hud_harita.jpg`, `hud_savas.jpg`, `brifing.jpg`, `giris_odulu.jpg`, `zafer.jpg`, `magaza_fiyatlari.jpg`. "Önce" `b891bd9^1` (6a92fc7) derlemesidir; o günden sonraki başka işler de (ör. N119 satır bölümü, N120 cam) farkta görünür. Zaferdeki rün türü rastgeledir.

## Kalite geçidi

TR 932x430: harita, takvim, mağaza, brifing 1 ve 32, savaş, zafer, konuşma: 0 ihlal.

## Görülen, düzeltilmeyen (öneri)

- `ikinci_sans`: "Reklamla · yarı can" ve "Tam can" alt yazıları pencerenin alt çerçevesine biniyor. Kutu bir satır uzatılmalı.
- `yeni_dusman`: "YENİ DÜŞMAN" başlığı kartın üst çerçeve çizgisine biniyor. Başlık aşağı alınmalı.
