# Sıfır kayıttan doğrusal tur (1–32) — Chromium TR, Chromium EN, WebKit TR (çalışan, 17 Ara)

| motor | bölüm | açılmayan | eksik doku | JS hatası / HATA paneli |
|---|---|---|---|---|
| Chromium TR | 32/32 | 0 | 0 | 0 |
| Chromium EN | 32/32 | 0 | 0 | 0 |
| WebKit TR | 32/32 | 0 | 0 | 0 |

Otomatik olay sayaçları (inceleme sonucu):
- titreme: 0.
- donma (>100 ms): Chromium 40–47 (117–267 ms, çoğu sahne yüklemesi); WebKit 1133. Başsız yazılım çizimi; cihaz ölçümü DEĞİL, sonuç çıkarılmadı.
- sıçrama 2–7: atmosfer ışığı nabzı ve ilerleme dolgusu; kusur sayılmadı.
- ani belirme/kaybolma: çoğu ekran dışından kayarak gelen kart (araç düzeltildi). Kalanlar kare kaydıyla bakılacak; tamamı tek tek doğrulanmadı.
- boş kare: 1. bölümde açılış/yükleme karartması.
- konsol: yalnız yerel test sunucusunun reddettiği birkaç istek ve test ortamının service worker uyarısı.

Bulunan ve düzeltilen: zaferde haberci balonu sol üstte Aldric'in yüzünü kapatıyordu (geniş ekran) → kahramanın altına alındı. Kanıt: bulgular/zafer_girisi_kareler.png.

Not: tur sırasında derleme değişti; üç koşu aynı derleme değil. Telefonda denenmedi.
