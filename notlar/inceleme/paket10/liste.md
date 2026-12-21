# Paket 10 — görsel istek listesi (çalışan, 21 Ara)

Ortak kurallar: mevcut boyalı sanat dili (altın kabartma + safir + kızıl, ışık sol üstten), şeffaf zemin, webp, yazı YOK.
Referans görüntüler bu klasörde. **Liste henüz kesin değil**: T3/T23/T28 görsel sütunları bitince "GÖRSEL TARAMA BİTTİ" satırı eklenecek.

| # | dosya adı | boyut | nerede | ne için | referans |
|---|---|---|---|---|---|
| 1 | anim_kh_zafer_aldric.webp | 1865×3892, kare 373×366 (mevcut sayfayla aynı dizilim) | Zafer ekranı sol, tam boy Aldric | Kalçada silinmiş kılıç izi gibi bulanık leke, ayak yanında mor saçak | ref_zafer.jpg |
| 2 | ui_yazi_alani.webp | 1200×180 (üç parçaya uygun: uçlar süslü, orta düz) | Krallık adı ekranı yazı kutusu | Kutu kodla çizili (P1) | oyunda: açılış → ad ekranı |
| 3 | ikon_kalem.webp | 128×128 | Krallık adı ekranı kalem işareti | Yazı karakteri simge olarak kullanılıyor | oyunda: açılış → ad ekranı |
| 4 | dg_k_ana / dg_k_ikincil / dg_k_tehlike / dg_k_pasif (.webp) | 600×200 (şimdiki 260×87 bulanıklaşıyor); uçları sade, kenarları düz, yatay 3 parçaya uygun | Küçük ve geniş bütün düğmeler (safir, lacivert, kızıl, gri) | Şimdikiler fiyat plakasından boyanmış | ref_magaza.jpg |
| 5 | ikon_ok_sol.webp, ikon_ok_sag.webp | 160×160 | Sayfa okları (Vakayiname ve sayfalı pencereler) | Oynat simgesi/yazı karakteri kullanılıyor | oyunda: Vakayiname |
| 6 | ikon_hilal_kizil.webp | 160×160 | Haritada Kızıl Ay işareti | "☾" yazı karakteri kullanılıyor | ref_harita.jpg |
| 7 | cam_rodaj_birincil.webp (lacivert safir tonlu), cam_rodaj_ikincil.webp (renksiz) | 600×200, 9 parçalı (köşe 64 px; kenarlar ve orta uzatılabilir) | Bütün düğmeler ve sekmeler; düğme gövdesinin ÜSTÜ, yazının ALTI (N119) | Düz mavi boya gibi duruyor: pahlı kenar, sol üstte ince parlak yansıma, altta koyu kırılma, orta neredeyse saydam | ref_magaza.jpg |

## İstekten ÇIKANLAR (görsel istenmiyor)
- **Rakam takımı:** `assets/rakamlar_altin.webp` zaten var (0–9 / % + − × : . ,) ve harf içermeyen her sayıda kökten kullanılıyor; yeni takım gerekmiyor.
- Kapat düğmesi (`dugme_kapat`) ve ağaç düğümü kilit/ışık görselleri gelmiş ve bağlı.
- Açılışta BAŞLA sonrası beyaz parlama: görsel değil, kodda düzeltilecek.
