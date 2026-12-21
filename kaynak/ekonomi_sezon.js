// N138 / destan_tasarimi.md §11-12: Sefer Sancağı (sezon kartı), Hanedan Üyeliği, kozmetik mağaza MANTIĞI.
// (Başlangıç Paketi teklifi oyuna bağlıdır: kaynak/gelir.js)
// OYUNCUYA KAPALI: derle.py bu dosyayı oyuna KOYMAZ; arayüz, satın alma ve mağaza kaydı yoktur. Ürün kimlikleri TASLAKTIR.
// İşlevler oyun kaydını parametre alır ve yalnız yeni alanlara yazar (sezon, uyelik, kozmetik); kayıt biçimi bozulmaz
// (kayitOnar tanımadığı alanı korur). Ödül olarak elmas/hazine eklenir: mevcut iki birim, yeni para birimi yok.
// gun = yerel gün numarası (oyundaki yerelGun()), simdi = ms.
var EkonomiSezon = (() => {
  const ACIK = !1,
    SEZON_GUN = 30,
    KADEME = 30,
    KADEME_PUAN = 100,
    PUAN = { zafer: 60, yildiz: 15, meydan: 40, gunluk: 50, yenilgi: 20 },
    UYELIK_GUNLUK_ELMAS = 150;

  const urun = (ad, tur, usd) => ({ ios: "com.dynastysiege." + ad, android: "com.dynastysiege." + ad, tur, taslakUsd: usd, taslak: !0 });
  // Sezon başına bir kalıcı (tüketilmeyen) ürün: "satın alımları geri yükle" ile geri gelir.
  // ("Fermanlar" adı kural moduna aittir; sezon kartı "Sefer Sancağı / Campaign Banner")
  const URUNLER = {
    sancak: (sezon) => urun("sefer_sancagi_s" + String(sezon).padStart(2, "0"), "tek_seferlik", 4.99),
    uyelik: urun("uyelik_aylik", "abonelik", 4.99),
    // başlangıç paketi oyunda zaten var: aynı kimlik
    baslangic: urun("baslangic", "tek_seferlik", 2.99),
  };

  // Kademe ödülleri. Şans yok: her kademede ne verileceği bellidir. Her ödülün tek cümlelik hikâyesi vardır.
  const HIKAYE = {
    elmas: { tr: "Kuzey Kapısı muhafızlarının sakladığı taşlar.", en: "Stones kept safe by the North Gate guard." },
    hazine: { tr: "Sefer dönüşü kale mahzenine taşınan pay.", en: "The share carried to the keep after the march." },
    arma: { tr: "Kapıyı tutanların kalkanına işlenen arma.", en: "The crest painted on the shields of those who held the gate." },
    sancak: { tr: "Kuzey Kapısı'nı tutan muhafızların sancağı.", en: "The banner of the guard who held the North Gate." },
    kale: { tr: "Uzun kuşatmadan sonra yeniden örülen surlar.", en: "Walls rebuilt after the long siege." },
  };
  const odul = (tur, n, ek) => ({ tur: tur === "elmas" || tur === "hazine" ? tur : "kozmetik", ...(n ? { n } : { ad: tur + (ek ?? "") }), hikaye: HIKAYE[tur] });
  function odulTablosu(sezon) {
    const t = [];
    for (let k = 1; k <= KADEME; k++) {
      const emek = k % 5 === 0 ? odul("elmas", 100) : odul("hazine", 40);
      let altin = k % 2 ? odul("hazine", 120) : odul("elmas", 80);
      if (k === 10) altin = odul("arma", 0, "_s" + sezon);
      if (k === 20) altin = odul("sancak", 0, "_s" + sezon);
      if (k === KADEME) altin = odul("kale", 0, "_s" + sezon);
      t.push({ kademe: k, emek, altin });
    }
    return t;
  }

  const sezonNo = (gun) => Math.floor(gun / SEZON_GUN),
    kademe = (kayit) => Math.min(KADEME, Math.floor((kayit.sezon?.puan ?? 0) / KADEME_PUAN)),
    kalanGun = (kayit, gun) => Math.max(0, (kayit.sezon.no + 1) * SEZON_GUN - gun);

  function ver(kayit, o) {
    if (o.tur === "elmas") kayit.diamonds = (kayit.diamonds ?? 0) + o.n;
    else if (o.tur === "hazine") kayit.treasure = (kayit.treasure ?? 0) + o.n;
    else if (!kayit.sezon.kozmetik.includes(o.ad)) kayit.sezon.kozmetik.push(o.ad);
  }

  // Açılmış ama alınmamış ödüller. Altın Yol satın alınmadan da sayılır ("açılmayı bekleyen N ödül").
  function bekleyen(kayit) {
    const s = kayit.sezon,
      tablo = odulTablosu(s.no),
      emek = [],
      altin = [];
    for (let k = 1; k <= kademe(kayit); k++) {
      if (!s.alinan.emek.includes(k)) emek.push(tablo[k - 1].emek);
      if (!s.alinan.altin.includes(k)) altin.push(tablo[k - 1].altin);
    }
    return { emek: emek.length, altin: altin.length, altinSatinAlindi: s.altin };
  }

  function odulAl(kayit, serit, k) {
    const s = kayit.sezon;
    if (!s || (serit !== "emek" && serit !== "altin") || (serit === "altin" && !s.altin)) return null;
    if (!(Number.isInteger(k) && k >= 1 && k <= kademe(kayit)) || s.alinan[serit].includes(k)) return null;
    const o = odulTablosu(s.no)[k - 1][serit];
    s.alinan[serit].push(k);
    ver(kayit, o);
    return o;
  }

  const hepsiniVer = (kayit) => {
    for (let k = 1; k <= kademe(kayit); k++) (odulAl(kayit, "emek", k), odulAl(kayit, "altin", k));
  };

  // Sezon yalnız ileri döner (saat geri alınırsa sıfırlanmaz). Biten sezonun açılmış ödülleri kendiliğinden verilir:
  // "almazsan yanar" baskısı yok. Kozmetikler sonraki sezonlarda da kalır.
  function sezonGuncelle(kayit, gun) {
    const no = sezonNo(gun),
      s = kayit.sezon;
    if (s && no <= s.no) return s;
    if (s) hepsiniVer(kayit);
    return (kayit.sezon = { no, puan: 0, altin: !1, alinan: { emek: [], altin: [] }, kozmetik: kayit.sezon?.kozmetik ?? [] });
  }

  // Puan yalnız oynayarak kazanılır; ücretli şerit puanı ya da savaş gücünü değiştirmez.
  function savasPuani(kayit, gun, { zafer, yildiz = 0, meydan = !1, gunluk = !1 } = {}) {
    sezonGuncelle(kayit, gun);
    const once = kademe(kayit),
      p = zafer ? PUAN.zafer + PUAN.yildiz * Math.max(0, Math.min(3, yildiz)) + (meydan ? PUAN.meydan : 0) + (gunluk ? PUAN.gunluk : 0) : PUAN.yenilgi;
    kayit.sezon.puan += p;
    return { puan: p, yeniKademe: kademe(kayit) - once };
  }

  // Satın alma onaylanınca (ya da geri yüklenince): o ana kadar açılmış Altın Yol ödülleri geriye dönük alınabilir olur.
  function altinYolAc(kayit, gun, sezon) {
    sezonGuncelle(kayit, gun);
    if (sezon !== kayit.sezon.no) return !1;
    kayit.sezon.altin = !0;
    return !0;
  }

  // abone: mağazanın cevabı true/false; bilinmiyorsa (çevrimdışı) null -> son bilinen durum korunur
  function uyelikGuncelle(kayit, abone) {
    const u = (kayit.uyelik ??= { aktif: !1, sonElmasGunu: null });
    if (abone === !0 || abone === !1) u.aktif = abone;
    return u.aktif;
  }
  // reklamsiz: Habercisiz Krallık bayrağı ya da Mühür/üyelik (oyuna henüz bağlı değil). Mühür'ün günlük elmasını mevcut kod verir; burada ikinci kez verilmez.
  function ayricaliklar(kayit) {
    const u = !!kayit.uyelik?.aktif;
    return { reklamsiz: u || !!kayit.magaza?.muhurAbone || !!kayit.magaza?.reklamsiz, sandikKati: u ? 2 : 1, gunlukElmas: u ? UYELIK_GUNLUK_ELMAS : 0 };
  }
  // Günde bir kez; kaçırılan günler birikmez, saat geri alınınca yeniden verilmez.
  function uyelikGunlukAl(kayit, gun) {
    const u = kayit.uyelik;
    if (!u?.aktif || (u.sonElmasGunu !== null && gun <= u.sonElmasGunu)) return 0;
    u.sonElmasGunu = gun;
    kayit.diamonds = (kayit.diamonds ?? 0) + UYELIK_GUNLUK_ELMAS;
    return UYELIK_GUNLUK_ELMAS;
  }

  // N142 kozmetik mağaza: görünüm satar, güç vermez (kayıtta yalnız kozmetik alanı değişir). Görseller gelene kadar kapalı.
  // Sefer Sancağı ücretli şeridinin arma / sancak / kale ödülleri aynı türlerdir.
  const kozmetik = (id, yuva, usd, tr, en) => ({ id, yuva, ad: { tr, en }, ...urun("kozmetik_" + id, "tek_seferlik", usd) });
  const KOZMETIK = [
    kozmetik("arma_kurt", "arma", 1.99, "Kurt Arması", "Wolf Crest"),
    kozmetik("arma_ejder", "arma", 1.99, "Ejder Arması", "Dragon Crest"),
    kozmetik("kule_kuzey", "kule", 3.99, "Kuzey Kuleleri", "Northern Towers"),
    kozmetik("kule_col", "kule", 3.99, "Çöl Kuleleri", "Desert Towers"),
    kozmetik("sancak_zafer", "sancak", 1.99, "Zafer Sancağı", "Victory Banner"),
  ];
  const kozmetikTuru = (id) => KOZMETIK.find((q) => q.id === id)?.yuva ?? /^(arma|sancak|kale)_s\d+$/.exec(id)?.[1] ?? null;
  const kozmetikSahip = (kayit) => [...new Set([...(kayit.kozmetik?.alinan ?? []), ...(kayit.sezon?.kozmetik ?? [])])];
  // mağaza onayından (ya da geri yüklemeden) sonra; tekrar çağrılması zararsız
  function kozmetikSatinAlindi(kayit, id) {
    if (!KOZMETIK.some((q) => q.id === id)) return !1;
    const k = (kayit.kozmetik ??= { alinan: [], secili: {} });
    if (!k.alinan.includes(id)) k.alinan.push(id);
    return !0;
  }
  // tür başına bir seçim; id null ise varsayılan görünüme döner
  function kozmetikKusan(kayit, tur, id) {
    if (id !== null && (kozmetikTuru(id) !== tur || !kozmetikSahip(kayit).includes(id))) return !1;
    const k = (kayit.kozmetik ??= { alinan: [], secili: {} });
    k.secili[tur] = id;
    return !0;
  }

  // "Satın alımları geri yükle": mağazanın sahip olunan ürün kimlikleri verilir. Tekrar çağrılması zararsızdır.
  // Başlangıç paketi mevcut Odeme/magazaTeslim yolundan döner; burada yalnız Sefer Sancağı ve üyelik.
  function geriYukle(kayit, gun, sahip) {
    sezonGuncelle(kayit, gun);
    const s = new Set(sahip),
      sancak = s.has(URUNLER.sancak(kayit.sezon.no).ios);
    if (sancak) kayit.sezon.altin = !0;
    uyelikGuncelle(kayit, s.has(URUNLER.uyelik.ios));
    for (const q of KOZMETIK) if (s.has(q.ios)) kozmetikSatinAlindi(kayit, q.id);
    return { sancak, uyelik: kayit.uyelik.aktif };
  }

  return { ACIK, SEZON_GUN, KADEME, KADEME_PUAN, URUNLER, odulTablosu, sezonNo, kademe, kalanGun, bekleyen, odulAl, sezonGuncelle, savasPuani, altinYolAc, uyelikGuncelle, ayricaliklar, uyelikGunlukAl, geriYukle, KOZMETIK, kozmetikSahip, kozmetikSatinAlindi, kozmetikKusan };
})();
if (typeof module === "object") module.exports = EkonomiSezon;
