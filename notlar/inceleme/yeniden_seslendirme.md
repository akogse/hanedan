# Yeniden seslendirme listesi (H2 ad tablosu, N171 Kol B)

Sorgu: ad tablosunda değişen adlar (Redclaw, Ironshield, Ravenseye, Anvilfist, Sir, Kuzgunların Geçidi, Redclaw'un Kalesi, II. Çağ) `ses/` altındaki 212 dosyanın SÖYLENEN metinlerinde aranmıştır. Kaynaklar: TR replikler `notlar/OKU_sabah_paketi.txt` (C bölümü, 24 satır), EN replikler `notlar/tts_satirlar.txt` (24 satır), ses efekti istemleri `notlar/muzik_ve_ses_promptlari.txt`. Ses yeniden üretilmedi.

## Sonuç: yeniden seslendirilecek dosya YOK

| Dosya (ses/) | Satır / metin | Eski ad | Yeni ad | Neden |
|---|---|---|---|---|
| (yok) | ses_kahraman_* 24 TR + 24 EN replik: hiçbirinde kahraman/yer lakabı geçmiyor ("Emrinizdeyim.", "Kuzgunlar, uçun!", "Örsün sesini duyun!" vb.; "Kuzgunlar" genel ad, lakap değil) | — | — | Ad tablosu bunları etkilemiyor |
| (yok) | ses_boss_garrik_saldiri/yetenek/olum: SES EFEKTİ (istemde "no voice"), konuşma yok | — | — | Yalnız `muzik_ve_ses_promptlari.txt` 594/600/606. satırlardaki "Nerede:" etiketi "Garrik Redclaw" idi; etiket "Garrik Kızıl Pençe" yapıldı, ses değişmez |

Hikâye konuşmaları (`hy.*`, 32 bölüm) seslendirilmemiş, yalnız yazıyla gösterilir; eski adları içeren 6 satır (hy.10.post.1, hy.15.post.0, olay.14, vaka.6.metin, vaka.8, vaka.8.metin) metinde düzeltildi.

## Gelecek için kural
Ses üretilecek yeni bir replikte lakap veya yer adı geçerse TR'de Kızıl Pençe / Demirkalkan / Kuzgungöz / Örsyumruk / Kuzgun Geçidi / Kızıl Pençe Kalesi, EN'de Redclaw / Ironshield / Ravenseye / Anvilfist / Raven Pass / Redclaw Keep söylenir; kişi adları (Garrik, Aldric, Sarya, Thorgar, Velmora, Iskar) her dilde aynıdır. Ek: ElevenLabs'te "Kızıl Pençe" gibi iki sözcüklü ad TR sesle Türkçe okunur; EN seste "Redclaw" okunur.
