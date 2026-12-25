# N376/1: ana aktarım testi (ana-aktarim ea4fba81, origin/main 38db6d42'ye karşı)

origin/main sonradan b3b19da0'a ilerledi; fark yalnız GOREVLER.md ve notlar/nabiz.txt.

## Sonuç
- **ea4fba81 main'e alınmasın**: 4. bölüm 115.295 altınla başlıyor. Düzeltilmiş uç: **ana-aktarim-duzelt d54eee18** (bu rapor onun üstünde).
- Düzeltmeden sonra main'de olmayan **3 kırmızı kalıyor**, hepsi aynı kökten (N366). Karar gerekiyor (aşağıda).

## gerileme.py (tamamı, 322 kontrol)
| ağaç | bulgu |
|---|---|
| origin/main | 43 |
| ana-aktarim | 39 |
| ana-aktarim-duzelt | 38 |

34 satır ortak. `harita_denetim` iki ağaçta aynı hata (assets/tablo_stage12_donus_e.webp yok). Dal, main'deki 8 `t_kapi_yol` satırını (bölüm 1, 3, 4, 25) gideriyor.

## Node testleri
n325_takim, n335_kaide, n335_kamera, n335_yol, n278_kale: main, dal ve düzeltme dalında 0 bulgu.

## Aç/kapa (32 bölüm + Sonsuz + Kızıl Ay, ilk dalga çağrılarak)
- main 34/34, ana-aktarim 34/34 temiz: pageerror, HATA paneli, hataSay, eksik doku, HTTP >= 400.
- İlk dal koşusunda 21. bölümün karesi yükleme ekranında kalmıştı (yerel test sunucusu bağlantı reddi). 3 kez yeniden açıldı, 3'ünde dalga başladı.
- Başlangıç altını 34 girişte main ile karşılaştırıldı (düzeltme dalı): tek fark 4. bölüm, 455 / 415 (istenen artış).

## Bulunanlar
### 1. 4. bölüm altını (düzeltildi)
N369 (bf58d072) `harita_stage2_donus`'a `altin: 360` yazmış. Kod bu alanı **çarpan** olarak kullanıyor: 320 x 360. Gerileme ve aç/kapa bunu yakalamıyor. Düzeltme: `altin: 1.125` (320 x 1.125 = 360). "360 = başlangıç altını" yorumu benim çıkarımım.

origin/n368-birlestirme'de `harita_stage15_donus` içinde `altin: 1400` var (aynı hata türü; bu dalda yok).

### 2. h02d dengesi (karar gerekiyor)
bot32, bölüm 4, düzeltmeyle:
- orta: **8/10** (main: **10/10**, aynı gün aynı komut)
- usta: 1/1 (ilk stratejide)

Önceki "altın 360 ile 10/10" ölçümü 115 bin altınla yapılmış olmalı, geçersiz. Değeri yükseltmedim.

### 3. Kalkan duvarı kırmızısı (düzeltildi, test hatası)
`kalkan_duvari_testi.py` negatif kontrolde `img`'yi siliyor, `drawBars` fırlatınca geri koymuyordu; sonraki kare HATA paneli açıyordu. Zamanlamaya bağlı: main'de de tek başına koşunca kırmızı. `finally` eklendi; 2 tekil koşu ve tam koşu yeşil.

### 4. Kalan 3 kırmızı (dokunulmadı)
- `t_anlasilirlik_savas`: kurulabilir yuva sönük (alfa 0.00 < 0.75)
- `t_anlasilirlik_savas`: kurulabilir/kurulamaz oranı 0.00/0.00 < 1.8
- `t_plaka_boyali`: yuva halkası alfa 0

Kök: N366 ortak maddesi `if (TB?.plakaBoyali) y.setAlpha(0)` (main: 0.55). `yuvaBelirgin()` alfası 0 olan işareti atlıyor; koda göre boyalı plakalı 19 haritada (aktarılmayanlar dahil) altın yetince parlayan yuva vurgusu ve öğretici yuva vurgusu çizilmiyor. Öğretici akışını gözle denemedim.

Seçenekler: (a) kabul: iki testin beklentisi güncellenir; (b) vurgu kalsın: boyalı plaka üstüne taş desensiz bir halka (yeni görsel karar).

## Bakmadıklarım
- Bölüm 4 dışındaki aktarılan haritalarda bot koşusu yapmadım.
- Harita yerleşimi/görsel kalite incelemesi yapmadım; kareleri yalnız yükleme/hata/altın için taradım. Kareler 932x430, dalga başı kamerası sırasında.
- Ölçümler headless Chrome'da; gerçek cihazda deneme yok.

## N379 (e9bf7c29 ve sonrası)
- (a) t_anlasilirlik_savas, t_plaka_boyali, plaka_boyali_kodu: 3/3 yeşil.
- (b) e9bf7c29 tam gerileme 36/322; tek yeni kırmızı test hatasıydı (spotImgs önceki bölümün ölü girişlerini taşıyor). 4d59d027 ile 35/322, main'e göre yeni kırmızı 0.
- (c) 34/34 aç/kapa temiz. (d) öğretici, kış (bölüm 7), gece (bölüm 3) 844 ve 1050: altın halka görünüyor, çift taş deseni yok.
- h02d orta bot, 10 tohum: 1.125 = 8/10, 1.25 = 9/10 (seçildi; 1.35 gerekmedi), usta 1/1.
