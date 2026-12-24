# Ses envanteri (N106, çalışan, 17 Ara)

Yöntem: `kaynak/oyun.js` içindeki V()/Ie()/müzik çağrıları ile `ses/` klasörü karşılaştırıldı (166 dosya). Kulakla dinlenmedi; "olmalı" satırları oyuncu gözü önerisidir.

## A) Kod bulguları
- **İngilizcede kahraman sesi YOK:** seçim/emir/büyü/zafer sesleri `_en` ekiyle aranıyor, `ses/` içinde hiç `_en` dosyası yok, yedek de verilmiyor → İngilizce oyunda dört kahraman sessiz.
- `V("boss")` var olmayan dosyayı çağırıyordu (ikinci şans penceresi sessizdi) → `boss_uyari`'ye bağlandı (DÜZELTİLDİ).
- Kahraman pasif sesi yalnız Aldric için çağrılıyor (`ses_kahraman_aldric_yetenek`); Sarya/Thorgar/Velmora için dosya da çağrı da yok.
- Düşman/boss saldırı-ölüm-yetenek ve büyü (`spell_*`) dosyalarında eksik bulunmadı.

## B) İstenen sesler
| an | şu an | gereken ses | süre (sn) | döngü | öncelik |
|---|---|---|---|---|---|
| Aldric seçim ×2 (EN) | sessiz | `ses_kahraman_aldric_secim_en`, `_2` | 1.2 | hayır | yüksek |
| Aldric emir ×2 (EN) | sessiz | `ses_kahraman_aldric_emir_en`, `_2` | 1.0 | hayır | yüksek |
| Aldric büyü, zafer (EN) | sessiz | `ses_kahraman_aldric_buyu_en`, `_zafer_en` | 1.5 / 2.5 | hayır | yüksek |
| Sarya aynı 6 satır (EN) | sessiz | `ses_kahraman_sarya_{secim,secim_2,emir,emir_2,buyu,zafer}_en` | 1–2.5 | hayır | yüksek |
| Thorgar aynı 6 satır (EN) | sessiz | `ses_kahraman_thorgar_..._en` | 1–2.5 | hayır | yüksek |
| Velmora aynı 6 satır (EN) | sessiz | `ses_kahraman_velmora_..._en` | 1–2.5 | hayır | yüksek |
| Sarya pasif yeteneği | sessiz | `ses_kahraman_sarya_yetenek` | 0.8 | hayır | orta |
| Thorgar pasif yeteneği | sessiz | `ses_kahraman_thorgar_yetenek` | 0.8 | hayır | orta |
| Velmora pasif yeteneği | sessiz | `ses_kahraman_velmora_yetenek` | 0.8 | hayır | orta |
| İkinci şans penceresi | boss uyarısı (ödünç) | `ikinci_sans` | 1.5 | hayır | düşük |
| Kilit / yeni bölüm açılması | ortak sesler | `kilit_acilis` | 1.2 | hayır | yüksek |
| Kahraman seviye / unvan atlama | `upgrade` | `seviye_atlama` | 1.5 | hayır | yüksek |
| Vakayinamede yeni sayfa | `mektup_belir`/yok | `sayfa_yazildi` | 1.2 | hayır | orta |
| Mühür basma (Giriş Ödülü) | `muhur` (17 yerde aynı) | `muhur_basma` | 0.5 | hayır | orta |
| Ödül uçuşu ve sayaç sayması | `altin` tekrar | `odul_ucus`, `sayac_tik` | 0.8 / 0.05 | hayır | orta |
| Pencere kapanışı | sessiz | `menu_kapat` | 0.25 | hayır | orta |
| Yetersiz altın / elmas / kilitli | çoğunlukla sessiz ya da `ui_tik` | `olmaz` | 0.3 | hayır | yüksek |
| Kale canı azaldı uyarısı | yalnız `kale_darbe` | `kale_tehlikede` | 1.5 | hayır | orta |
| Boss tanıtımı | `boss_uyari` (3+ yerde) | `boss_giris` | 2.5 | hayır | orta |
| Tapınak (mabet) seçimi | `muhur`/`ui_tik` | `mabet_kutsama` | 2.0 | hayır | orta |
| Son sahne ve jenerik | harita müziği | `muzik_final` | 60–90 | evet | orta |
| Açılış / ana menü | harita müziği | `muzik_menu` | 60 | evet | düşük |
| Orman / kıyı / bataklık ortamı | yok (yalnız gece, kış, fırtına) | `ortam_orman`, `ortam_bataklik`, `ortam_kiyi` | 30 | evet | düşük |

## C) Aşırı tekrar
`ui_tik` 42, `muhur` 17, `upgrade` 11, `click` 9 yerde. `ui_tik` ve `click` dönüşümlü varyantlı; `muhur` ve `upgrade` farklı anlamlar için aynı ses: yukarıdaki `seviye_atlama`, `muhur_basma`, `mabet_kutsama` gelince ayrılır.
