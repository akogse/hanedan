# N107 — yeni sesler: hangi anda çalıyor (çalışan, 17 Ara)

İşleme: `araclar/ses_isle.py` (kırpma, LUFS, tepe ≤ -1 dB, döngü çapraz geçişi); tabloya ekleme: `araclar/ses_bagla.py`. Seçilen sürümler N107'deki gibi. Kulakla dinlenmedi.

| ses | an |
|---|---|
| muzik_menu | açılış/giriş ekranı |
| muzik_final | 32. bölüm zaferi: son sahne konuşmaları ve sonuç ekranı |
| ortam_orman | hava yoksa 1,2,3,4,10,13,15 numaralı haritalar |
| ortam_bataklik | 6 ve 11 numaralı haritalar |
| ortam_kiyi | BAĞLANMADI: oyunda kıyı/liman haritası yok |
| kilit_acilis | haritada kilit açılışı |
| seviye_atlama | zaferde kahraman seviye atlaması |
| vaka_yazildi | Vakayiname'ye yeni sayfa |
| pencere_kapanis | harita pencerelerinin kapanışı |
| yetersiz | "yeterli altın/elmas/puan yok" bildirimleri |
| odul_ucus, sayac_tik | Giriş Ödülü: simgeler sayaca uçarken |
| muhur_basma | Giriş Ödülü "alındı" mührü |
| kale_tehlikede | kale canı ilk kez %30 altına inince, bölümde bir kez |
| boss_giris | boss sahneye girerken |
| mabet_kutsama | tapınak seçimi |
| ikinci_sans | ikinci şans penceresi |
| sarya/thorgar/velmora_yetenek | kahraman büyü yaptığında |

Doğrulanan (başsız tarayıcı): 18 ses önbellekte (yüklenme arka planda tamamlanıyor), bölüm ortamı 4. haritada orman, fırtınada fırtına; "yetersiz" bildirimde çaldı; 404/JS hatası yok. Diğer anlar tek tek tetiklenip doğrulanmadı.

Yapılmayan: (7) ekran kaydı; `muhur`/`upgrade` sesinin kalan yerlerde daha fazla ayrıştırılması; unvan atlamasında ayrı ses; İngilizce kahraman replikleri (dosya yok). `muhur_basma` -20,7 LUFS kaldı (hedef -18; tepe sınırı).


## N109
- ortam_kiyi: Kızıl Pençe Limanı (donus.8) bölümünde hava sesinin yerine çalar.
- Sarya yetenek sesi: yayın germe payı kırpıldı; patlama yetenek karesine yakın (tepe ~0,45 sn). Thorgar 0,1 sn, Velmora 0,35 sn.
