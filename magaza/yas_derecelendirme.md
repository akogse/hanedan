# Yaş derecelendirmesi ve mağaza formları — yanıt taslağı (15 Ara)

Kaynak: oyunun kendisi (kaynak/oyun.js) okunarak. Mağaza formu doldurulurken bu yanıtlar kullanılır; form soruları değişebilir, yayından önce yeniden bakılmalı.

## İçerik
| Soru | Yanıt | Gerekçe |
|---|---|---|
| Şiddet | **Seyrek/hafif fantastik şiddet** (çizgi/fantastik) | Kuleler, kahramanlar ve fantastik yaratıklar savaşır; düşmanlar yere düşüp kaybolur. Gerçekçi insan şiddeti, işkence yok. |
| Kan | **Yok / çok az** | Vuruşlarda kıvılcım, toz, taş; kan efekti yok. (Yayından önce savaş ekranında "kan" görseli olmadığı yeniden doğrulanacak.) |
| Korku temaları | **Hafif** | İskeletler, hayaletler, ölü büyücü, Kemik Kral (karanlık fantastik). |
| Cinsellik / çıplaklık | Yok | |
| Küfür / kaba dil | Yok | |
| Uyuşturucu, alkol, tütün | Yok | (Simyacı iksirleri büyüdür, madde kullanımı değil.) |
| Kumar / benzetimli kumar | **Yok** | Kart, rulet, bahis yok. |
| Rastgele ödül (loot box) | **Dikkat — aşağıya bak** | |
| Kullanıcı içeriği, sohbet | Yok | Sohbet ve serbest metin yok: oyuncu ve ittifak adları hazır sözcüklerden kurulur, arma hazır listeden seçilir. |
| Kullanıcılar etkileşir (IARC "Users Interact") | **Evet, sınırlı** | Lig sıralaması, düello, ittifak üyeliği. Mesajlaşma, konum paylaşımı, ses/görsel paylaşımı yok. |
| Yarışma (Apple "Contests") | **Seyrek/hafif** | Haftalık lig ve ittifak sıralaması; ödül yalnız oyun içi, gerçek para ödülü yok. |
| Konum, kişisel veri | Yok (reklam kimliği ve AdMob'un IP'den yaklaşık konumu hariç) | magaza/gizlilik.md |

Beklenen derece: **App Store 9+** (seyrek hafif fantastik şiddet, hafif korku), **Google Play / IARC: PEGI 7, ESRB Everyone 10+**.

## Para kazanma
- **Uygulama içi satın alma: VAR** (Başlangıç Paketi, elmas paketleri, Habercisiz Krallık, Hanedan Üyeliği). Şu an `DEMO_ODEME = true`: gerçek ödeme bağlanınca false yapılacak.
- **Reklam: VAR** — isteğe bağlı ödüllü reklam ("Haberci", AdMob). Zorunlu reklam yok (N141). Ödüllü reklam olduğu için formda yine "reklam içerir" işaretlenir. "Habercisiz Krallık" sahibi ödülü reklam izlemeden alır.
- **Rastgele ödül:** düşmanların bıraktığı ganimet ve rünler oyun içinde kazanılır, parayla satılmaz. ANCAK ganimet özelliklerini **elmasla yeniden zar atma** (`ganimetOzYenile`) var ve elmas gerçek parayla satın alınabiliyor. Apple 3.1.1 ve Google Play politikası, parayla (doğrudan ya da dolaylı) alınan rastgele ödüllerde **olasılıkların oyuncuya gösterilmesini** ister. **Yapılacak (inceleyen):** yeniden zar ekranına "olasılıklar" bilgisi eklenecek (her özellik değerinin olasılığı). Yayından önce şart.

## Gizlilik formları (App Store "Privacy Nutrition Label", Google "Data safety")
| Veri | Toplanıyor mu | Amaç | Kimlikle ilişkili | İzleme |
|---|---|---|---|---|
| Reklam kimliği (IDFA/AAID) | Evet (AdMob) | Reklam | Hayır | Evet, yalnız izin verilirse (ATT) |
| Kaba konum (IP'den, AdMob) | Evet (AdMob) | Reklam | Hayır | — |
| Satın alma geçmişi | Evet (Apple/Google işler) | Uygulama işlevi | Hayır | Hayır |
| Oyun ilerlemesi | Evet, yalnız giriş yapan oyuncuda (bulut kayıt) | Uygulama işlevi | Evet | Hayır |
| Oyuncu kimliği, lig/düello/ittifak puanı | Evet (Firebase) | Uygulama işlevi | Evet | Hayır |
| Çökme verisi (Sentry hata raporu: hata metni, sürüm, dil, platform, rastgele kurulum kimliği) | Evet (DSN doluysa) | Uygulama işlevi | Hayır | Hayır |
Veri satışı yok. Veri şifreli aktarılıyor (AdMob HTTPS). Kullanıcı verisini silme: oyun içi "Hesabı sil" (sunucu) ve "İlerlemeyi sıfırla" (cihaz).

## Hedef kitle
- Çocuklara yönelik değil (Google Play "Families" programı dışı); hedef yaş 13+. Bu, AdMob'da çocuk yönelimli işaretleme gerektirmez.
- Yaş derecesi 9+ çıksa da "çocuklar için tasarlandı" denmemeli (aksi hâlde AdMob kişiselleştirme ve COPPA kuralları değişir).

## Kullanıcıdan alınacak tek bilgi
- Destek / iletişim e-postası (`gizlilik.html` içinde `ILETISIM_EPOSTASI` yer tutucusu) ve gizlilik sayfasının yayın adresi (şu an GitHub Pages: https://akogse.github.io/hanedan/gizlilik.html).
