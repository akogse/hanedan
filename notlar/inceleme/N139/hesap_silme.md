# Hesap ve veri silme akışı (App Store 5.1.1(v), Google Play)
1. Ayarlar → Hesap → "Hesabımı ve verilerimi sil" (ekran henüz yok).
2. Onay: ne silineceği, geri alınamayacağı, mağaza aboneliğinin AYRICA iptal edilmesi gerektiği yazılır. Cihazdaki ilerleme ayrıca sorulur.
3. Apple/Google ile bağlıysa yeniden kimlik doğrulama; Apple için belirteç iptali (**kodda henüz yok**).
4. `hesapSil` işlevi: ittifaktan çıkarır (lider ise devreder), sıralama, lig, mesaj, deneme, boss katkısı, engel, ödül, kod, yedek,
   cihaz ve profil kayıtlarını siler; en son Auth hesabı silinir. Yarıda kalırsa yeniden çağrılabilir.
5. Uygulamayı kaldırmış oyuncu için web talep sayfası + dynastysiege.support@gmail.com (Play şartı; **sayfa henüz yok**). Hedef: 30 gün içinde.
Sınama: `sunucu/test/servis.test.js` "hesap silme" (sahte db).
