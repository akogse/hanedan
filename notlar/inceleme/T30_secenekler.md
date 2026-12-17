# T30 — yayın sonrası görünürlük: kullanıcı kararı (uygulanmadı)

## 1. Oyuncunun yaşadığı hatayı görmek
Şu an: hata paneli yalnız oyuncunun ekranında; bize ulaşmıyor.

| seçenek | ne olur | gizlilik etkisi |
|---|---|---|
| A. Hiçbir şey ekleme; App Store Connect / Play Console çökme raporları | yalnız yerel çökmeler görünür, oyun içi JS hataları görünmez | ek veri toplanmaz |
| B. Hata panelinde "Destek'e gönder" düğmesi (e-posta taslağı) | oyuncu isterse hata metnini yollar | yalnız oyuncunun kendi gönderdiği e-posta; otomatik toplama yok |
| C. Çökme hizmeti (ör. Sentry, Crashlytics) | her hata otomatik gelir | veri toplama beyanı, gizlilik politikası ve mağaza etiketleri güncellenmeli |

Öneri: B.

## 2. İlerlemenin telefon değişiminde / silip yüklemede korunması
| seçenek | ne olur | gizlilik etkisi |
|---|---|---|
| A. Olduğu gibi | silinen oyunda ilerleme gider | yok |
| B. iCloud / Google yedeğine dahil edildiğini doğrulamak (Preferences kayıt yedeği) | çoğu cihazda yedekle geri gelir; doğrulanmadı | veri kullanıcının kendi bulut hesabında |
| C. Game Center / Play Games bulut kaydı | cihazlar arası eşitleme | ek izin ve beyan; iş yükü yüksek |

Öneri: önce B'yi cihazda doğrulamak.
