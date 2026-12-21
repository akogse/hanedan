// N143 'Hanedan Hazinesi' (notlar/tasarim/kozmetik.md): kozmetik mağaza MANTIĞI. N142'nin ekonomi_sezon.js içindeki
// kozmetik bölümü buraya taşındı (tek yer burası).
// OYUNCUYA KAPALI: derle.py bu dosyayı oyuna KOYMAZ; arayüz, görsel, gerçek satın alma yoktur. Ürün kimlikleri ve fiyatlar TASLAKTIR.
// oyun.js'deki kancalar (savasGucu) modül yoksa ya da ACIK değilse hiçbir şey yapmaz.
// GÜÇ (§0): yalnız SEFER savaşında, sınırlı; rekabet modlarında SIFIR (savasGucu). Şans yok: ne alındığı bellidir.
// İşlevler kayıtta yalnız kozmetik / kronik.tac alanlarına yazar (elmasla alımda elmas düşer).
var Kozmetik = (() => {
  const ACIK = !1,
    // tasarımdaki "6 kule": gözcü, kışla, ejder, ayaz, balista, fırtına
    KULELER = ["archer", "barracks", "fire", "frost", "ballista", "storm"],
    YUVALAR = ["kale", ...KULELER.map((k) => "kule_" + k), "sancak", "arma", "zafer"],
    SETLER = [
      { id: "kizil_ay", ad: { tr: "Kızıl Ay", en: "Crimson Moon" } },
      { id: "buz_tahti", ad: { tr: "Buz Tahtı", en: "Ice Throne" } },
      { id: "altin_cag", ad: { tr: "Altın Çağ", en: "Golden Age" } },
    ],
    // taslakUsd ve elmas: öneri; bölgesel basamak magaza/fiyatlar.md'den girilir
    FIYAT = {
      soylu: { usd: 1.99, elmas: 300 },
      hanedan: { usd: 9.99, elmas: 1600 },
      efsane: { usd: 19.99, elmas: 3500 },
      sandik: { usd: 39.99, elmas: 7000 },
    },
    // ürünün ötesinde sunum: hangi kademe neyi açar (görsel/ses gelince kullanılacak)
    OZELLIK = { soylu: [], hanedan: ["canli"], efsane: ["canli", "mermi", "ses", "gravur"] },
    // §0: yüzde. kule = o setin görünümündeki kulenin saldırı hızı, kale = kale görünümünün kale canı,
    // altin = set ürünü sahibine savaş altını. Toplanmaz (en büyüğü); TAVAN savaş değerlerinin (kule, kale) üst sınırı.
    GUC = {
      soylu: { kule: 2, kale: 3, altin: 0 },
      hanedan: { kule: 4, kale: 5, altin: 5 },
      efsane: { kule: 6, kale: 8, altin: 10 },
    },
    TAVAN = 8,
    SON_BOLUM = 32,
    // tasarım §3: arma düzenleyicinin temel motifleri herkese açık
    UCRETSIZ = ["arma_temel_kalkan", "arma_temel_kilic", "arma_temel_kule"];

  const parcaId = (yuva, set) => yuva + "_" + set,
    setParcalari = (set) => YUVALAR.map((y) => parcaId(y, set));
  const urun = (id, tur, kademe, parcalar, ek) => ({
    id,
    tur,
    kademe,
    parcalar,
    ios: "com.dynastysiege.kozmetik_" + id,
    android: "com.dynastysiege.kozmetik_" + id,
    iapTuru: "tek_seferlik",
    taslakUsd: FIYAT[kademe].usd,
    elmas: FIYAT[kademe].elmas,
    taslak: !0,
    ...ek,
  });
  const URUNLER = [
    ...SETLER.flatMap((s) => [
      ...YUVALAR.map((y) => urun(parcaId(y, s.id), "parca", "soylu", [parcaId(y, s.id)], { set: s.id, yuva: y })),
      urun("set_" + s.id, "set", "hanedan", setParcalari(s.id), { set: s.id }),
      urun("efsane_" + s.id, "set", "efsane", setParcalari(s.id), { set: s.id }),
    ]),
    // Hükümdar Sandığı: tüm sezon setleri (efsane kademesi) indirimli tek alım
    urun(
      "sandik_hukumdar",
      "sandik",
      "sandik",
      SETLER.flatMap((s) => setParcalari(s.id)),
    ),
  ];
  const bul = (id) => URUNLER.find((u) => u.id === id) ?? null;

  const nesne = (x) => !!x && typeof x === "object" && !Array.isArray(x);
  // kayıttaki kozmetik alanı; bozuksa onarır. alinan: satın alınan ÜRÜN kimlikleri, secili: yuva -> parça, tac: töreni görülen ürünler
  function alan(kayit) {
    const k = nesne(kayit.kozmetik) ? kayit.kozmetik : (kayit.kozmetik = {});
    if (!Array.isArray(k.alinan)) k.alinan = [];
    if (!nesne(k.secili)) k.secili = {};
    if (!Array.isArray(k.tac)) k.tac = [];
    return k;
  }
  const alinanlar = (kayit) => (Array.isArray(kayit.kozmetik?.alinan) ? kayit.kozmetik.alinan : []);

  // parça yuvası: set parçaları, temel motifler ve Sefer Sancağı ödülleri (arma_s12 ...) aynı yuvaları kullanır
  function yuvasi(parca) {
    for (const s of SETLER) for (const y of YUVALAR) if (parca === parcaId(y, s.id)) return y;
    if (UCRETSIZ.includes(parca)) return "arma";
    return /^(arma|sancak|kale)_s\d+$/.exec(parca)?.[1] ?? null;
  }

  // sahip olunan PARÇALAR: ücretsizler + satın alınan ürünlerin parçaları + sezon ödülleri
  function sahip(kayit) {
    const p = new Set(UCRETSIZ);
    for (const id of alinanlar(kayit)) for (const x of bul(id)?.parcalar ?? []) p.add(x);
    for (const x of kayit.sezon?.kozmetik ?? []) p.add(x);
    return [...p];
  }
  const sahipMi = (kayit, id) => {
    const u = bul(id);
    if (!u) return !1;
    if (u.tur === "parca") return sahip(kayit).includes(id);
    return alinanlar(kayit).some((a) => a === id || (a === "sandik_hukumdar" && u.tur === "set"));
  };

  // mağaza onayından (ya da geri yüklemeden) sonra; tekrar çağrılması zararsız
  function satinAlindi(kayit, id) {
    if (!bul(id)) return !1;
    const k = alan(kayit);
    if (!k.alinan.includes(id)) k.alinan.push(id);
    return !0;
  }
  // oyunda kazanılan / alınan elmasla. Zaten sahipse ya da elmas yetmiyorsa hiçbir şey değişmez.
  function elmasIleAl(kayit, id) {
    const u = bul(id);
    if (!u || sahipMi(kayit, id) || !((kayit.diamonds ?? 0) >= u.elmas)) return !1;
    kayit.diamonds -= u.elmas;
    return satinAlindi(kayit, id);
  }
  // "Satın alımları geri yükle": mağazanın sahip olunan ürün kimlikleri (ios/android). Tekrar çağrılması zararsız.
  // Elmasla alınanlar mağazada görünmez; onlar oyun kaydıyla (bulut yedeği) döner.
  function geriYukle(kayit, magazaSahip) {
    const s = new Set(magazaSahip);
    let n = 0;
    for (const u of URUNLER) if (s.has(u.ios) || s.has(u.android)) (satinAlindi(kayit, u.id), n++);
    return n;
  }

  // yuva başına bir seçim; parça null ise varsayılan görünüme döner
  function kusan(kayit, yuva, parca) {
    if (!YUVALAR.includes(yuva) || (parca !== null && (yuvasi(parca) !== yuva || !sahip(kayit).includes(parca)))) return !1;
    alan(kayit).secili[yuva] = parca;
    return !0;
  }
  // setin sahip olunan bütün parçalarını kuşanır; kaç yuva değişti
  const setKusan = (kayit, set) => YUVALAR.filter((y) => kusan(kayit, y, parcaId(y, set))).length;
  // ekrana verilecek görünüm: yalnız geçerli ve hâlâ sahip olunan seçimler
  function gorunum(kayit) {
    const p = new Set(sahip(kayit)),
      g = {};
    for (const y of YUVALAR) {
      const x = kayit.kozmetik?.secili?.[y];
      if (x && p.has(x) && yuvasi(x) === y) g[y] = x;
    }
    return g;
  }

  // ---- N150: görsel dosya eşlemesi. İşlenmiş dosyalar assets/kozmetik/ altına konur; derle.py listeyi KOZMETIK_DOSYA olarak
  // gömer: { "dosya.uzantı": [adres, yanindaki_ad.json | null] }. Listede olmayan dosya İSTENMEZ (404 yok): işlev null döner,
  // çağıran varsayılan görünümü çizer. Sayfa animasyonu (hale, isabet) için yanında kare bilgisi şart:
  // kizilay_hale.json = {"frameWidth":..,"frameHeight":..,"frames":..,"ax":..,"ay":..,"sure":..}
  const EK = { kizil_ay: "kizilay" }, // set kimliği -> dosya adı eki; eki olmayan setin görseli yoktur
    KULE_AD = { archer: "gozcu", barracks: "kisla", fire: "ejder", frost: "ayaz", ballista: "balista", storm: "firtina" },
    SEVIYELER = [1, 2, 3],
    EFEKTLER = { hale: { karisim: "ADD" }, isabet: { karisim: "ADD" }, tac_giyme: { video: !0 } },
    SESLER = { tac_giyme: "tac_giyme_fanfar", isabet: "kizilay_isabet" },
    liste = (m) => m ?? (typeof KOZMETIK_DOSYA !== "undefined" ? KOZMETIK_DOSYA : {});

  // parçanın uzantısız dosya adı; kule parçasında seviye gerekir
  function dosyaAdi(parca, seviye = 1) {
    const s = SETLER.find((x) => EK[x.id] && YUVALAR.some((y) => parca === parcaId(y, x.id)));
    if (!s) return null;
    const y = yuvasi(parca),
      kok = y.startsWith("kule_") ? (SEVIYELER.includes(seviye) ? "kule_" + KULE_AD[y.slice(5)] + "_" + seviye : null) : y === "zafer" ? "zafer_tepelik" : y;
    return kok && kok + "_" + EK[s.id];
  }
  // parçanın görsel adresi; yoksa null (varsayılan görünüm)
  const parcaDosyasi = (parca, seviye, mevcut) => liste(mevcut)[dosyaAdi(parca, seviye) + ".webp"]?.[0] ?? null;
  const parcaHazir = (parca, mevcut) => (yuvasi(parca)?.startsWith("kule_") ? SEVIYELER : [1]).every((n) => parcaDosyasi(parca, n, mevcut));
  // set efekti: hale / isabet (ADD karışım sayfası) ya da tac_giyme (arka plan videosu, mp4 şart); eksikse null
  function efekt(set, ad, mevcut) {
    const e = EFEKTLER[ad];
    if (!e || !EK[set]) return null;
    const m = liste(mevcut),
      kok = EK[set] + "_" + ad;
    if (e.video) return m[kok + ".mp4"] ? { video: [".mp4", ".webm"].map((u) => m[kok + u]?.[0]).filter(Boolean) } : null;
    const x = m[kok + ".webp"];
    return x?.[1] ? { url: x[0], karisim: e.karisim, ...x[1] } : null;
  }
  const vitrin = (set, mevcut) => (EK[set] ? (liste(mevcut)["vitrin_" + EK[set] + ".webp"]?.[0] ?? null) : null);
  // Mağazada yalnız görseli tam olan ürün görünür. Set ürününe vitrin, ayrıca üç efekt gerekir (set ürünleri canlı kademedir).
  // Yalnız LİSTEYİ süzer: satın alınmışı geri yükleme ve sahiplik bundan etkilenmez.
  function satistaMi(u, mevcut) {
    if (!u.parcalar.every((p) => parcaHazir(p, mevcut))) return !1;
    if (u.tur === "parca") return !0;
    const setler = SETLER.filter((s) => u.parcalar.includes(parcaId("kale", s.id)));
    return setler.every((s) => vitrin(s.id, mevcut) && Object.keys(EFEKTLER).every((a) => efekt(s.id, a, mevcut)));
  }
  const satistakiUrunler = (mevcut) => URUNLER.filter((u) => satistaMi(u, mevcut));

  // Set nişanı (yalnız görsel: kale üstünde hale + zafer fanfarı): setin bütün parçaları sahipse. Saklanmaz, türetilir.
  const nisanlar = (kayit) => {
    const p = new Set(sahip(kayit));
    return SETLER.filter((s) => setParcalari(s.id).every((x) => p.has(x))).map((s) => s.id);
  };
  // setin ulaşılan kademesi: "efsane" | "hanedan" | "soylu" (en az bir parça) | null
  function setKademesi(kayit, set) {
    if (sahipMi(kayit, "efsane_" + set)) return "efsane";
    if (sahipMi(kayit, "set_" + set)) return "hanedan";
    const p = new Set(sahip(kayit));
    return setParcalari(set).some((x) => p.has(x)) ? "soylu" : null;
  }

  // Sefer (hikâye) savaşı mı? İzin listesi: tanımadığı bir mod rekabet sayılır (güç kapalı).
  // sirali: sıralama / lig / ittifak boss'u gibi puanı başkalarıyla karşılaştırılan her savaş.
  const seferMi = ({ bolum, mod = "normal", sonsuz, kizilay, gunluk, etk, kurallar, sirali } = {}) =>
    Number.isInteger(bolum) && bolum >= 1 && bolum <= SON_BOLUM && (mod === "normal" || mod === "heroic") && !sonsuz && !kizilay && !gunluk && !etk && !kurallar?.length && !sirali;

  // Savaşın başında bir kez sorulur. Yüzdeler: { kule: {tür: n}, kale: n, altin: n }; güç yoksa null.
  function savasGucu(kayit, savas) {
    if (!seferMi(savas)) return null;
    const g = gorunum(kayit),
      // kuşanılan parçanın setine ulaşılan kademe; set dışı görünümler (temel, sezon ödülü) güç vermez
      deger = (yuva, ne) => {
        const set = SETLER.find((s) => g[yuva] === parcaId(yuva, s.id));
        return set ? Math.min(TAVAN, GUC[setKademesi(kayit, set.id)][ne]) : 0;
      },
      kule = {};
    for (const k of KULELER) {
      const v = deger("kule_" + k, "kule");
      if (v) kule[k] = v;
    }
    const kale = deger("kale", "kale"),
      altin = Math.max(0, ...SETLER.map((s) => (sahipMi(kayit, "efsane_" + s.id) ? GUC.efsane.altin : sahipMi(kayit, "set_" + s.id) ? GUC.hanedan.altin : 0)));
    return kale || altin || Object.keys(kule).length ? { kule, kale, altin } : null;
  }

  // Satmadan önce dene: 1 dalgalık savaş, KAYDIN KOPYASIYLA. Sahip olunmayan görünüm de denenir; sonuç hiçbir yere yazılmaz.
  // Önizleme yalnız görünümdür: savaş gücü uygulanmaz (sirali).
  function onizleme(kayit, id, bolum = 1) {
    const u = bul(id);
    if (!u) return null;
    const kopya = JSON.parse(JSON.stringify(kayit)),
      secili = { ...gorunum(kayit) };
    // sandıkta her yuvadan ilk set gösterilir
    for (const p of [...u.parcalar].reverse()) secili[yuvasi(p)] = p;
    alan(kopya).secili = secili;
    return { kayit: kopya, bolum, dalga: 1, gorunum: secili, ozellik: OZELLIK[u.kademe] ?? OZELLIK.efsane, sirali: !0, kaydet: !1 };
  }
  // oyna(ayar): savaşı çalıştıran (ileride oyun sahnesi). Dönen değer yalnız ekrana aittir.
  function onizlemeOyna(kayit, id, oyna, bolum) {
    const a = onizleme(kayit, id, bolum);
    return a ? oyna(a) : null;
  }

  // Taç Giyme töreni iskeleti (4,6 sn): perde açılır, görünüm kaleye iner, mühür basılır, kahraman tek cümle söyler.
  const TOREN = [
    { ad: "perde", ms: 900 },
    { ad: "iner", ms: 1500 },
    { ad: "muhur", ms: 700 },
    { ad: "replik", ms: 1500 },
  ];
  const REPLIK = {
    aldric: { tr: "Sancağınız surlarda, hükümdarım.", en: "Your banner flies on the walls, my liege." },
    sarya: { tr: "Bu renk size yakıştı, hükümdarım.", en: "These colours suit you, my liege." },
    velmora: { tr: "Rünler yeni armanızı tanıdı.", en: "The runes know your new crest." },
    thorgar: { tr: "Sağlam iş. Bir hükümdara yakışır.", en: "Fine work. Fit for a ruler." },
  };
  // satın alınmış ve töreni henüz görülmemiş ürün için tören verisi; yoksa null
  function toren(kayit, id, dil = "tr", kahraman = kayit.hero) {
    if (!sahipMi(kayit, id) || kayit.kozmetik?.tac?.includes(id)) return null;
    const k = REPLIK[kahraman] ? kahraman : "aldric";
    return { urun: id, adimlar: TOREN, sureMs: TOREN.reduce((t, a) => t + a.ms, 0), kahraman: k, replik: REPLIK[k][dil] ?? REPLIK[k].tr, ses: "kahraman_" + k + "_tac" };
  }

  const VAKA = { tr: "Hükümdar {ad}, {set} arması altında hüküm sürmeye başladı.", en: "{ad} the ruler began to reign under the crest of the {set}." };
  // Vakayiname kancası: V = Vakayiname modülü (Kol D). kayit.kronik.tac'a cümle değil veri yazılır (dil değişince metin de değişir).
  function vakaYaz(kayit, set, V) {
    if (!SETLER.some((s) => s.id === set)) return null;
    const k = V.onar(kayit);
    if (!Array.isArray(k.tac)) k.tac = [];
    if (k.tac.some((t) => t.set === set)) return null;
    // yıl: Vakayiname ile aynı hesap (5 bölümde bir yıl)
    const bolum = Math.max(1, ...Object.keys(kayit.bestStars ?? {}).map(Number).filter((n) => n <= SON_BOLUM)),
      s = { set, yil: Math.floor((bolum - 1) / 5) + 1 };
    k.tac.push(s);
    return s;
  }
  // Vakayiname.sayfaMetni ile aynı biçim: kitap ekranı ayrı çizim istemez
  function vakaMetni(giris, dil, ad, V) {
    const d = VAKA[dil] ? dil : "tr",
      set = SETLER.find((s) => s.id === giris.set);
    if (!set) return null;
    return { yil: V.SABLON[d].yil.replace("{yil}", giris.yil), baslik: set.ad[d].toLocaleUpperCase(d), gravur: null, satirlar: [VAKA[d].replace("{ad}", () => ad).replace("{set}", set.ad[d])], not: null, muhur: "altin", eskiMuhurler: [] };
  }
  // tören bitti (ya da atlandı): bir daha oynamaz; set ürünüyse Vakayiname'ye sayfa
  function torenBitti(kayit, id, V) {
    if (!sahipMi(kayit, id)) return !1;
    const k = alan(kayit),
      u = bul(id);
    if (!k.tac.includes(id)) k.tac.push(id);
    if (V) for (const set of u.tur === "sandik" ? SETLER.map((s) => s.id) : u.tur === "set" ? [u.set] : []) vakaYaz(kayit, set, V);
    return !0;
  }

  return { ACIK, KULELER, YUVALAR, SETLER, FIYAT, OZELLIK, GUC, TAVAN, UCRETSIZ, URUNLER, TOREN, REPLIK, bul, parcaId, setParcalari, yuvasi, sahip, sahipMi, satinAlindi, elmasIleAl, geriYukle, kusan, setKusan, gorunum, nisanlar, setKademesi, seferMi, savasGucu, EK, EFEKTLER, SESLER, dosyaAdi, parcaDosyasi, parcaHazir, efekt, vitrin, satistaMi, satistakiUrunler, onizleme, onizlemeOyna, toren, torenBitti, vakaYaz, vakaMetni };
})();
if (typeof module === "object") module.exports = Kozmetik;
