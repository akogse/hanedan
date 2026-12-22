# Durum matrisi kuyruğu (N180) — oyun kodu / kol sahibi / ağır koşu gerektiren boş hücreler

Kaynak: `notlar/inceleme/durum_matrisi.md` (üretici `araclar/durum_matrisi.py`). Bu dosya elle yazılır; satır kapanınca ilgili kontrol/ölçüm eklenir, matris `--yaz` ile yenilenir ve `araclar/matris_mandal.json` tavanı kendiliğinden iner.
Hücre kapatma yolu: (1) `araclar/gerileme.py` kontrolü ya da `araclar/matris_olc.py` modu yaz, (2) `durum_matrisi.py` içindeki kurala bağla (kontrol adı geçersizse hücre BOŞ kalır).

## A. Oyun kodu gerektirenler (bu görevde kod DEĞİŞTİRİLMEDİ)
1. **Arka plana gidince video/ambiyans duraklamıyor** (I `video_ve_ambiyans` arka_plan; oyun.js: `events.on("hidden", () => sound.pauseAll())` yalnız sesi durduruyor; ambiyans/harita canlı videoları ve açılış videosu için `visibilitychange`'de `video.pause()` yok). Kuyruk: kod + `kesinti_denetimi.py`'ye `document.querySelectorAll('video')` paused kontrolü.
2. **Çift dokunma / uzun basma işleyicisi yok** (kodda `dblclick|uzunBasma|longpress` sıfır). Savaş sahasında `matris_olc.py giris` ile davranış ölçüldü (hata/çift kule yok); Harita dünyası, harita pencereleri, Opening/Intro, HUD şeridi için ölçüm yok: `giris` moduna Map eklenmeli (kod gerekmez, araç işi, sıradaki tur).
3. **Kale iki görünümü** (sağlam / `kale_buyuk_hasar_hafif` / `kale_buyuk_hasar`, hava: gece/kış/fırtına) kapı noktası ve ayak izi hizası haritaya göre ölçülmüyor: `matris_olc.json['kale_gorunum']` kanıtı yok. KOL-KAPI (N179) ile birlikte yazılacak (aynı ölçü: kale görseli KALE_KAPI [0.3,0.77] noktası × harita yolunun son noktası).
4. **Kızıl Ay bölümü (id KIZILAY_ID)** kamera ölçümüne girmiyor (bölüm listesi 1-32 + 99). `Battle` Kızıl Ay'ı `stageId` ile başlatmıyor olabilir: başlatma yolu bulunmadan ölçülemez.

## B. Kol sahibi (başka kolun çıktısı beklenir)
5. **Kapı-yol (F×34 `kapi_yol`, G×25 düşman `kapi_noktasi`)**: kol-kapi (N179). Kanıt biçimi: `matris_olc.json['kapi_yol'][<harita_anahtarı>] = {bulgu: []}`; kol-kapi kendi aracını yazınca ya bu anahtara yazar ya da `durum_matrisi.py` kuralı (`kapi_ev`) onun dosyasına çevrilir.
6. **Kamera ucu ölçütleri (E)**: kol-zoom (N178) kendi eşiklerini koyarsa `matris_olc.py` `kamera` modundaki bulgu kuralları (uzak uçta yuva/kapı/kale görünürlüğü, yuva ikilisi < 70 birim, yuva yola < 25 birim) onunkilerle birleştirilmeli; matris yalnız "ölçüm kaydı var mı"ya bakar.
7. **Android boyutu (kol-android)**: `medya_olcum.yml` birleşince ses/video ölçümü orada da koşar; `matris_olc.py ses/video` yerel yedek olarak kalır.

## C. Ağır koşu / geçit genişletme (araç işi, tek komut)
8. **Ekran listesi 667x375 + 4:3 (1024x768)**: `python araclar/kalite_gecidi.py tr,en 932x430,844x390,667x375,1024x768` + `MANDAL_KUR=1` ile dört boyun tavanı kurulur (ilk koşuda bulgu çıkarsa önce raporlanır). Bugün geçit varsayılanı yalnız 932x430 + 844x390; B ailesi kalan boş hücrelerin çoğu bu.
9. **Opening / Intro ekranları geçitte yok** (kimlik, krallık adı, kahraman seçimi, açılış bilgi penceresi): `kalite_gecidi.py` HARITA/SAVAS listesi Map ve Battle sahnesinden açıyor; `Opening`/`Intro` için `scene.start` girişi eklenmeli (ilk 10 dakikada oyuncunun İLK gördüğü 4 ekran: öncelik 0).
10. **Uzun metin (uzun_tr/uzun_en)**: `kalite_kayit.json` kısa içerikle koşuyor (krallık "Kuzeyhan"). `m:uzun_metin` modu: en uzun krallık adı (24 karakter), en uzun kule/kahraman/düşman adı, 999.999 sayıları ile geçit; yazılmadı.
11. **Hâl varyantları**: kilitli hâl (kayıt tamamı açık, kilitli kayıt turu yok), boş liste hâli (yalnız canta ve teklif); `kalite_kayit_kilitli.json` ile ikinci geçit turu.
12. **Düşman/kahraman siluet** ölçümü (G `siluet`): kule için `kule_ayirt.py` var; düşman ve kahraman için ayırt edilebilirlik (küçük ekranda boy ≥ 56 px, sınıf renk/biçim ayrımı) aracı yok.

## D. Cihaz / insan (otomatik yazılamaz)
13. Çentik iki yanda, ekran çevirme, 120/30 Hz gerçek cihaz, kesinti (arama/bildirim), ses oturumu (T15): `c:` etiketli hücreler "zayıf" sayılır; gerçek cihaz turu (kapalı test A6) bunları kapatır.
