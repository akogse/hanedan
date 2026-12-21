// N139: çevrimiçi özelliklerin istemci tarafı. OYUNCUYA KAPALI: derle.py bu dosyayı oyuna KOYMAZ; arayüz yoktur.
// İlke: oyun sunucusuz tam çalışır. Hiçbir çağrı hata fırlatmaz, ekran göstermez; bağlantı yoksa iş kuyrukta bekler,
// bağlantı gelince gider. Her isteğin istekId'si vardır: yinelenmesi zararsızdır (sunucu aynı sonucu döndürür).
// Firebase SDK burada yok: taşıyıcı dışarıdan verilir -> tasiyici(ad, veri) => Promise (httpsCallable sarmalı).
var Sunucu = (() => {
  const ACIK = !1,
    ANAHTAR = "hk-sunucu-kuyruk",
    TAVAN = 50,
    BEKLE_EN_COK = 5 * 60e3,
    // yinelemenin bir şey değiştirmeyeceği sunucu yanıtları: iş kuyruktan düşer
    KALICI = ["invalid-argument", "failed-precondition", "permission-denied", "not-found", "resource-exhausted", "already-exists"],
    // yalnız sonuncusu anlamlı olan işler
    TEKIL = ["yedekle"];

  // Sohbet okuma sözleşmesi (N139 maliyet): canlı dinleyici her mesajı her üyeye ayrı okuma olarak faturalar (30 üyede 30x).
  // Açılışta `mesajlar` işleviyle son ACILIS_ADET; ekran açıkken yalnız `sonra` (son görülen t) ile yenile ya da
  // where(gizli==false).where(t > son).orderBy(t desc).limit(CANLI_TAVAN) dinleyicisi; ekran kapanınca dinleme KAPATILIR.
  const SOHBET = { ACILIS_ADET: 30, SAYFA_TAVAN: 50, CANLI_TAVAN: 30, DINLE_YALNIZ_EKRAN_ACIKKEN: !0 };
  const istekKimligi = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 10);

  function kur({ tasiyici = null, depo = null, simdi = Date.now, acik = ACIK } = {}) {
    let kuyruk = [],
      denemeSayisi = 0,
      sonraki = 0,
      calisan = null;
    try {
      const k = JSON.parse(depo?.getItem(ANAHTAR) || "[]");
      if (Array.isArray(k)) kuyruk = k;
    } catch {}
    const yaz = () => {
      try {
        depo?.setItem(ANAHTAR, JSON.stringify(kuyruk));
      } catch {}
    };
    const gecici = (e) => !KALICI.includes(String(e?.code ?? e?.kod ?? "").replace(/^functions\//, ""));

    // Sonucu hemen gereken çağrı (sıralama, deneme açma). Olmazsa null.
    async function sor(ad, veri = {}) {
      if (!acik || !tasiyici) return null;
      try {
        return await tasiyici(ad, veri);
      } catch {
        return null;
      }
    }
    // Kaybolmaması gereken iş (skor, boss vuruşu, yedek).
    function ekle(ad, veri = {}) {
      if (!acik) return null;
      const is = { ad, veri: { istekId: istekKimligi(), ...veri } };
      if (TEKIL.includes(ad)) kuyruk = kuyruk.filter((x) => x.ad !== ad);
      kuyruk.push(is);
      if (kuyruk.length > TAVAN) kuyruk.splice(0, kuyruk.length - TAVAN);
      yaz();
      bosalt();
      return is.veri.istekId;
    }
    function bosalt(zorla = !1) {
      if (calisan) return calisan;
      if (!acik || !tasiyici || (!zorla && simdi() < sonraki)) return Promise.resolve(0);
      calisan = (async () => {
        let giden = 0;
        while (kuyruk.length) {
          const is = kuyruk[0];
          try {
            await tasiyici(is.ad, is.veri);
            giden++;
          } catch (e) {
            if (gecici(e)) {
              sonraki = simdi() + Math.min(BEKLE_EN_COK, 2000 * 2 ** denemeSayisi++);
              break;
            }
          }
          // gönderim sırasında yerini yenisi almış olabilir (yedekle)
          const i = kuyruk.indexOf(is);
          if (i >= 0) kuyruk.splice(i, 1);
          denemeSayisi = 0;
          yaz();
        }
        return giden;
      })().finally(() => (calisan = null));
      return calisan;
    }
    // bağlantı gelince çağrılır
    const cevrimici = () => ((sonraki = 0), (denemeSayisi = 0), bosalt(!0));
    return { sor, ekle, bosalt, cevrimici, bekleyen: () => kuyruk.length };
  }
  return { ACIK, ANAHTAR, SOHBET, kur, istekKimligi };
})();
if (typeof module !== "undefined") module.exports = Sunucu;
