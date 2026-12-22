# İlk 10 dakika (ANAYASA G1) — N171 Kol D: YENİ AKIŞ

Durum: kol-a1b'nin ölçümü (eski akış) esas alındı; bu sürümde akış DEĞİŞTİRİLDİ ve yeniden ölçüldü. §1 yeni akış, §2 önce/sonra tablosu, §3 insan tahmini, §4 ANAYASA karşılaştırması, §5 kararlar, §6 sınırlar, §7 yeniden üretim.
Yöntem: `araclar/ilk10dk_olc.py` (headless Chrome, 932x430, TR, boş kayıt, yerel sunucu, gerçek fare tıklamaları; oyun kodunu değiştirmez). Süreler "sayfa açılışından" (`performance.now()`) saniyedir. Ham iz: `notlar/inceleme/gecit/ilk10dk_tr.json` (klasör .gitignore içinde; betik yeniden üretir; `ozet` alanı tek satırlık sonuç).

## 1. Yeni akış (uygulanan)
| sn (bot) | ne görülür | ne öğretilir / yapılır | dokunuş |
|---|---|---|---|
| 0-1,6 | Önyükleme (siyah/yükleme), asıl iş: açılış videosu iner (2 MB) | yok | yok |
| 1,9 | Açılış videosu TAM hızda oynar (8,2 sn; hız/kesme yok) | yok | **"BAŞLAMAK İÇİN DOKUN" videonun üstünde ≈ 2,2 sn'de belirir; ilk dokunuşta video biter ve doğrudan savaşa geçilir** |
| 2,2 | (ilk savaştan önceki TEK ekran: açılış) | | **BAŞLA: bot 3,8 sn** (bot 1,5 sn bekler) |
| sonraki açılışlar | Video oynamaz (`acilisGoruldu`); logo + BAŞLA doğrudan | | ≈ 1,5-2 sn |
| 12,9-13,3 | Savaş sahnesi (Boot→Battle; kimlik/ad/kahraman YOK, kahraman Aldric) | sahne kartı: perde + yeni düşman | yok (≈ 5 sn kendiliğinden) |
| 18,5-20 | Konsey konuşması: **2 sayfa** (Aldric, Sarya), ≈ 24 sözcük | hikâye kancası ("biri onları sürüyor") | 2 dokunuş ("Atla" duruyor) |
| 20-40 | Öğretici 6 adım, ≈ 55 sözcük (kısaltıldı); **Kışla adımında işaret Kışla seçeneğine de gelir** | halka, Gözcü, Kışla, bayrak, boru, yükseltme | 6-7 dokunuş |
| 40-77 | Savaş (3 dalga) | | bot kule kurar |
| **76,9-81,2** | **ZAFER**: 3 yıldız, ödüller (hazine, ganimet, rün, XP, seviye 2) + RAPOR | **ilk ödül** | |
| 81-83 | Sonuç ekranından "Harita" → harita açılmadan **kimlik/ad/kahraman seçimi (zaferden sonra)** | | |
| 83-92 | Kimlik (kart + devam), krallık adı (devam), kahraman (kart + devam): 3 ekran, 5 dokunuş | hitap, ad, ilk yoldaş | bot 1,2-4 sn bekler |
| 92-95 | Harita (z1 rehberi ≈ 4 kısa balon, "Rehberi geç" var), 2. bölüm brifingi | yıldız, haberci, sıradaki mühür | |

Kural: `acilisHedef()` — kimlik yok + 1. bölüm kazanılmamış → `Battle(1)`; kimlik yok + 1. bölüm kazanılmış → `Intro` (seçim bekliyor); kimlik var (eski kayıt) → `Map`. Yeni kayıt alanı yok (kayıt biçimi aynı). Kimlik seçimin SON adımında (kahraman) yazılır; yarım kalırsa seçim baştan sorulur. Zaferde "Sonraki" düğmesi seçim bekliyorsa Haritaya (oradan Intro'ya) gider.

## 2. Ölçümler: önce / sonra (bot; ± ≈ 1-3 sn koşu farkı)
| ölçüt | ÖNCE (kol-a1b) | SONRA (N171 Kol D) |
|---|---|---|
| BAŞLA istemi görünür (ilk açılış) | 9,7-10,1 sn (video sonu) | **≈ 2,2 sn** (video üstünde; video yine tam oynar) |
| "Geç"/BAŞLA düğmesi görünür | 2,5 sn | ≈ 2,2 sn |
| İlk dokunuş (BAŞLA, bot) | 10,6-11,6 sn | **3,8 sn** (bot bekler; insan ≈ 3 sn) |
| İlk savaştan ÖNCE ekran sayısı | 4 (Opening + kimlik + ad + kahraman) | **1 (Opening)** (`savas_oncesi_ekranlar: Boot, Opening`) |
| Savaş sahnesi açılış | 26,5-28,0 sn | ≈ 7,9 sn (ilk dokunuştan sonra video kesilir) |
| İlk OYUN dokunuşu (halka) | 40,3 sn | ≈ 21,5 sn |
| Okunacak yazı, oyuna girene dek | ≈ 213 sözcük (kimlik 31 + ad 9 + kahraman 42 + kart 15 + konuşma 50 + öğretici 66) | **≈ 90 sözcük** (kart 15 + konuşma 24 + öğretici 55); izden sayılan 113 sözcük kule kartlarını/sayaçları da içerir |
| Konuşma sayfası | 5 | 2 |
| Öğretici | 6 adım, ≈ 66 sözcük, Kışla seçeneği işaretsiz | 6 adım, ≈ 55 sözcük, Kışla seçeneği işaretli |
| Harita rehberi (z1) | 6 balon, ≈ 105 sözcük | ≈ 4 balon, ≈ 40 sözcük |
| İlk zafer | 98,8 sn (1:39) | **≈ 75-81 sn (≈ 1:15-1:21)** |
| Zaferden sonra seçim ekranı | yok (hepsi önce) | 3 ekran, ≈ 83-92 sn (zafer ödülünden sonra) |

## 3. İnsan tahmini (TAHMİN: ölçülmedi)
- Bot insandan hızlı. ≈ 90 sözcük ≈ 30-35 sn okuma (200 sözcük/dk), eskiden ≈ 65-75 sn. İlk OYUN dokunuşu insanda ≈ 0:35-0:50 (eski ≈ 1:20-1:50).
- İlk zafer ≈ 2:00-2:40 (eski ≈ 2:45-3:30). 2. zafer ≈ 4:30; 8. dakikada hâlâ 3-4 bölüm.

## 4. ANAYASA hedefleriyle karşılaştırma (G1)
| hedef | ölçüm | karar |
|---|---|---|
| İlk dokunuş açılıştan ≤ 10 sn | BAŞLA istemi ≈ 2,2 sn (video üstü), bot dokunuşu 3,8 sn | UYGUN (masaüstü; telefonda soğuk açılış ölçülmedi: cihaz) |
| Okuma duvarı yok | ≈ 90 sözcük, 2 sayfa konuşma, ilk harita rehberi ≈ 40 sözcük; hepsi atlanabilir | UYGUN (kısmen: ilk savaşta konuşma + öğretici hâlâ okuma) |
| Her şey oynayarak öğretilir | Öğretici gerçek dokunuşla; Kışla adımı artık Kışla seçeneğini işaretler | UYGUN |
| İlk zafer kaçıncı dakikada | ≈ 1:17-1:21 (bot) / ≈ 2:00-2:40 (tahmin) | UYGUN |
| İlk ödül | Zaferde hemen (5 kalem) | UYGUN; ödül yığını (ZAFER + RAPOR + haberci + başarım + seviye) aynen duruyor (öneri 5, açık) |
| İlk seçim | Seçimler (kimlik, ad, kahraman) ilk zaferden sonra; ilk savaştan önce ≤ 1 ekran | UYGUN |

## 5. Kararlar
KARAR (çalışan): ilk savaştan önce yalnız açılış (BAŞLA) ekranı kalır; kimlik, krallık adı ve kahraman seçimi ilk zaferden sonra, harita açılmadan hemen önce (Intro sahnesi aynen); neden: kullanıcı kararı (G1) ve zafer anı, seçimin değerini en çok hissettirdiği an; sahne yeniden yazılmadı, yalnız çağrı zamanı değişti.
KARAR (çalışan): yeni oyuncuyu "kimlik yok + 1. bölüm kazanılmış" ile tanıyıp yeni kayıt alanı eklemedim; neden: kayıt biçimi değişmez kuralı; eski kayıtlar kimliği olduğu için hep Harita'ya gider (seçim atlanır, hiçbir şey sorulmaz).
KARAR (çalışan): kimliği artık kahraman adımının sonunda yazıyorum (eskiden ilk adımda); neden: seçim yarım kalırsa (uygulama kapanırsa) yeni kuralla "seçim bitti" işareti yanlışlıkla çakılı kalırdı.
KARAR (çalışan): ilk savaşta varsayılan hitap "Komutanım", ad "Kuzeyhan" (kodda zaten yedek değerler), kahraman Aldric; neden: kayıt başlangıç değeri Aldric ve hitap/ad için `hk()` yedeği var; ek iş gerekmedi. Aldric'in ilk savaştaki deneyimi, oyuncu başka kahraman seçerse de Aldric'te kalır; Aldric 4. bölümden önce kullanılamaz (kahraman katılım kuralı değişmedi).
KARAR (çalışan): açılış ≤8 sn için seçenek (a): video İLK açılışta tam hızda ve tam uzunlukta oynar (hız/kesme yasak: sanat bütünlüğü), BAŞLA ("BAŞLAMAK İÇİN DOKUN") videonun üstünde ≈ 2,2 sn'de belirir, ilk dokunuşta video biter ve doğrudan savaşa geçilir (aradaki logo ekranında ikinci dokunuş yok); sonraki açılışlarda video hiç oynamaz (yeni yerel alan `acilisGoruldu`, kayıt biçimi aynı; eski kayıt bir kez izler), logo + BAŞLA doğrudan; neden: (b) kısaltma ffmpeg/Actions yan dalı ve ses eşlemesi ister, (a) güvenli ve kodla kapanır.
KARAR (çalışan): erken düğme gecikmesi 0,3 sn (eskiden Geç 0,9 sn), BAŞLA düğmesi 0,15 sn; neden: gereksiz bekleme.
KARAR (çalışan): konuşmayı 2 sayfaya indirdim (Thorgar ve Velmora satırları çıktı; ilk sahnede yalnız Aldric + Sarya); neden: okuma duvarı, hikâye kancası ("biri onları sürüyor") Sarya'da korundu; Thorgar/Velmora 2-3. bölümde konuşuyor. Seslendirilmiş satır yok (`hy.1.pre.*` sesli değil).
KARAR (çalışan): öğretici ve harita z1 rehber metinleri kısaltıldı, adım sayısı aynı; Kışla adımı Kışla seçeneğini (menü açıksa) yoksa halkayı işaretler; neden: G1 "oynayarak öğretilir". Rehberde Taç Ağacı/Şan Salonu gibi sonraki bölümlerin anlatımı aynen duruyor.
KARAR (çalışan): ilk zafer ödül yığınını (ZAFER + RAPOR + haberci + başarım) bu turda azaltmadım; neden: görev kapsamı dışı ve zafer ekranı yerleşim kalite geçidi etkilenir; öneri 5 açık kaldı.

## 6. Ölçümün sınırları (dürüst not)
- Bot insandan hızlı ve tıklamaları bekler (BAŞLA'dan 1,5 sn sonra, kimlik/ad/kahraman ekranlarında 1,2-4 sn). Süreler alt sınırdır; masaüstü Chrome, yerel sunucu; telefonda soğuk açılış (SW önbelleksiz, 4,9 MB) ve video çözme ölçülmedi (U: cihaz). Uygulama (Capacitor) sürümünde video önbellekten oynar, ağ beklemez.
- Telefon çözünürlüğünde (cihaz) ölçülmedi: BAŞLA istemi video üstünde ≈ 2 sn + soğuk açılış yükü; gerileme `t_g1_ilk_savas_oncesi` masaüstünde ≤ 8 sn ve ikinci açılışta videosuz ≤ 5 sn arar.
- Savaş 3 dalga botla oynandı (kule kurma/dalga başlatma betik): ilk zafer süresi gerçek oyuncuda daha uzundur.
- 3-10. dakika ölçülmedi (Karşı Saldırı penceresi botu keser; bot 2. bölümden sonra haritada takılır): yalnız tahmin.
- `ilk10dk_olc.py` Intro adımlarını yazı eşleşmesiyle bulur (TR/EN başlıklar); kimlik kartı koordinatları sabittir (932x430).

## 7. Yeniden üretim
```
python araclar/ilk10dk_olc.py tr 200     # ~3 dk; çıktı notlar/inceleme/gecit/ilk10dk_tr.json, son satır OZET
python araclar/gerileme.py --sec t_g1_ilk_savas_oncesi,g1_acilis_8sn   # davranış + statik (<=1 ekran, <=8 sn)
```
Önceki (kol-a1b) tam ölçüm tablosu ve eski öneriler git geçmişinde (`6dc194b`); açık kalan öneriler: 5 (ödül yığını), 6 (ilk seçimi oyuna yaklaştırma), 7 (ölçüm hattını 3. bölüm sonrasına uzatma).
