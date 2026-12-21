# T26 metin–mantık denetimi (N127, 21 Aralık 2026)

## Yöntem
- `araclar/metin_mantik.py`: tanım tabloları ile TR/EN sözlükleri node ile okunur; **152 sayı kontrolü** (TR ve EN ayrı sayılır) ve **60 davranış kontrolü** (koddaki sabit ya da kod parçası), ayrıca 1343 anahtarda iki dil ve yer tutucu eşliği. Şu an hepsi tutuyor. Aynı betik eski kaynakta 19 tutmayan veriyor.
- Davranış kontrollerinin çoğu "bu kod parçası var mı" düzeyindedir; oyun oynatılarak ölçülmedi.
- Kalanı (düşman, büyü, rün, taktik, rehber, ipucu, hikâyedeki mekanik ipuçları) sözlük ve ilgili kod elle okunarak karşılaştırıldı. Hikâye metinlerinde yalnız kule/mekanik geçen satırlara bakıldı.
- Mağaza paket içerikleri ve takviye sayıları daha önce doğrulanmıştı.

## Düzeltilen metinler (TR+EN, koda uyduruldu)
| Anahtar | Sorun |
|---|---|
| branch.berserkers.desc | 3 savaşçı yazıyordu, 4 çıkıyor |
| branch.iceSeal.desc | 4. isabet yazıyordu, 3. isabette donduruyor |
| branch.warRune / quakeRune.desc | güç artışı yalnız atış yapan kulelere |
| branch.fz_asit / fz_asit2.desc | şimşek yalnız zehirlilere değil, yakındaki her düşmana sıçrıyor |
| hero.thorgar.passive(S) | %10 indirim kurma ve yükseltmede; dal ve füzyonda yok |
| hava.firtina.d | Ateş kulesinin %10 zayıflaması yazmıyordu |
| taktik.zirh | "balista mızrağını yutuyor" deniyordu; balista zırh deler |
| hy.3.pre.2 | "donmuş düşmana ateş iki kat yakar" diye bir etki yok (buhar var; iki kat yanma zırhı erimiş düşmanda) |
| hud.branchLocked | 5. bölüm yazıyordu, dallar 14'te açılıyor (bu anahtar şu an hiçbir yerde gösterilmiyor) |
| yuk.ip.2 / ip.3 | dal 14., füzyon 17. bölümden itibaren |
| etk.alt.sefer | "herkes için eşit şartlarda" doğru değil (Taç Ağacı, kahraman seviyesi, takviye geçerli) |
| rh.z1.2 | "seri bozulmazsa ödül büyür": günlük ödül sabit; yalnız 7 günde başarım var |
| gel.y3d | "büyüler +%25": Demirci Ateşi ve Avcı İşareti'ne uygulanmıyor |

## Kodda düzeltilen (vaat edilen etki hiç uygulanmıyordu)
1. Sarya kritik +%8: Kartal Yuvası'nda ve Ok Yağmuru dalında yoktu (salvo başına tek zar, 2 kat).
2. Thorgar "Rün Taşı %20 güçlü": rün güç artışına ve sarsıntıya uygulanmıyordu.
3. Sarya 5 yıldız üstün büyüsü (Avcı İşareti): ses ve bildirim dışında etkisi yoktu. Artık süre 10 → 16 sn ve arama alanı x1,6 (öteki üstün büyülerin katsayısı; **seçim bana ait, onay gerekirse değiştirilebilir**). Ganimetteki "büyü alanı" da artık bu büyüye işliyor.
4. Kışla ustalığı ve kışladaki Ateş rünü "hasar +%": asker hasarına uygulanmıyordu.

Bunlar denge tablolarını değiştirmez ama oyunu bu durumlarda biraz güçlendirir; denge simülasyonu koşulmadı.

## Gösterim düzeltmeleri
- Kule bilgi kartı hedefi artık dalın gerçek hedefini yazıyor (Grifon, Ok Yağmuru, Hazine Muhafızı, füzyonlar); Hazine Muhafızı için "Hedef seçmez" yerine "en öndeki".
- Kurma/yükseltme şeridi 1. seviye kışlayı "3 asker" gösteriyordu; 2 milis (can ve hasar 1,5 kat) gösteriliyor.
- Karşılığı olmayan rün yuvasında "Bu kulede etkisiz" / "Yalnız Hazine Muhafızında" / "Yalnız Sarsıntı Rününde" notu (yeni anahtarlar run.etkisiz, run.yalniz*).

## Düzeltilmeyen, karar gerektiren bulgular
- Rün Taşı menzilindeki kulede Ejder Kalbi, Demirci Ateşi, Örs Darbesi ve Mabet çarpanları rün artışıyla toplanmıyor; büyüğü alınıyor. Bu durumda emanet ya da büyü etkisiz kalabiliyor. Toplamak dengeyi değiştirir.
- Günlük/haftalık/akında kahraman güçleri kapalı, ama ganimetteki "kule hızı" ve "kışla askeri canı" açık kalıyor.
- Krallık Madeni öldürme saymadığı için ustalığı ilerlemiyor; ekranda 0 görünür.
- hy.24.pre.1 "komutanı indir, ötekiler dökülür": kodda böyle bir etki yok (mecaz sayıldı).
- enemy.shieldBandit.desc "büyü kuleleri kalkanı aşar": kendi zırhı için doğru, yanındakilere verdiği koruma büyüye de işliyor.

## Doğrulanamayanlar
- Tarayıcı kullanılmadı: uzayan metinlerin ve yeni rün notunun ekrana sığması gözle görülmedi.
- Hikâye/vakayiname anlatımı (mekanik içermeyen cümleler) iddia sayılmadı.
- Mağaza fiyatları, abonelik yenileme koşulları ve gerçek reklam akışı cihazda denenmedi.
