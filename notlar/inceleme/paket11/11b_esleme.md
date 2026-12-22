# Paket 11b eşleme (N182) — dosya → oyun kaynağı → bağlama durumu
Ham: origin/paket11b-gelen `paket11b_gelen/` (saydam png). Üretim: `araclar/paket11b_isle.py` (assets/ui/*.webp), Kızıl Ay: `araclar/kizilay/hizala.py`. Göz testi: `araclar/p11b_goruntu.py`, `notlar/inceleme/kullanici_gorsel/p11b_*.jpg`.

| dosya | yuva / kullanım | durum |
|---|---|---|
| dugum_sancak / _kilitli / _boss | harita düğümü (stageNode, madalyon yerine; yuva çapı SANCAK_YUVA=46) | BAĞLI, gözle onaylı (kilitli/boss/sıradaki/tamam) |
| giris_sancagi | savaş, her yol girişi (yol başından 150 ileri, kenarda) | BAĞLI (savaş ekranı çekimi 18:00 sonrası) |
| z_zafer_sancagi, z_yenilgi_sancagi | zafer/yenilgi yan sancak (630x840, aynı ad) | BAĞLI (ölçek yükseklikten); eski ktx2 silindi, yenisi Actions |
| karsi_saldiri_karti | secimPanel kartı (864x1152; pencere x .120-.879, y .199-.758) | BAĞLI, göz onaylı |
| ikon_kapat_x | ds()/yd() kapat düğmesi | BAĞLI; halka tonu rozet ailesine eşlendi |
| anahtar_dolgu_acik/kapali | sesAnahtari | BAĞLI, göz onaylı |
| menzil_halkasi | showRange, fuzyonIsaret (ton 40 altın) | BAĞLI, göz onaylı |
| kule_{kisla,firtina_2-3,ayaz}_kizilay | assets/kozmetik (eskilerin yerine) | BAĞLI (ACIK=false) |
| amb_kul, amb_toz, amb_koyu_toz_kul | canli/*.mp4 (H.264 High, 1280x720) | BAĞLI; koyu = MULTIPLY, vakayiname |
| plaka_kaynak_buyuk / fiyat_uzun / hap | HUD, z_fiyat_plakasi, hap | KAYITLI (zt), DÜZEN BAĞLANMADI (yuva/ofset yeniden ölçümü gerek) |
| cerceve9_* (4) | resim çerçeveleri | KAYITLI, bağlanmadı |
| rodaj_*, vinyet_*, golge_elips | MUL maskeleri | KAYITLI (golge_elips kilitli düğümde kullanılıyor), kalanı bağlanmadı |
| rozet_daire_buyuk, rozet_etiket_kizil | rozetler | KAYITLI, bağlanmadı |
| geri_sayim_halkasi | geri sayım | KAYITLI; ark sabit (yatak/dolgu ayrı gelmediği için dinamik bağlanamaz) |

# KALAN (18:00 sonrası)
KTX2 üretimi (z_*, yeni ui dosyaları) Actions; amb_uret.yml eşdeğer doğrulama; GPU/perf ve 4 ekranlı geçit; savaş ekranında giriş sancağı çekimi; plaka/çerçeve/rödaj bağlama.
