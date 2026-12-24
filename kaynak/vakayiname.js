// Hanedan Vakayinamesi (notlar/tasarim/vakayiname.md): her zafer kitaba bir sayfa olur. Burada yalnız mantık var:
// kayıt seçimi, TR/EN şablon cümleler, saklama. derle.py bu dosyayı oyun.js'nin önüne ekler; node testleri require eder.
// N140: ayrı sekme yok; aynı kitapta her hikâye sayfasının altında o bölümün savaş kaydı durur (savasKaydi).
// Kitaptan önce geçilmiş bölümler yalnız bilinenle (bölüm adı, yıldız) "Eski Kayıtlardan" kısa sayfası alır; ayrıntı uydurulmaz.
// Saklama: oyun kaydına yeni alan (kayit.kronik). Eski alanlara dokunulmaz; yedek (Preferences aynası) kaydın bütününü aldığı için kapsanır.
// Kayıtta cümle değil tür + veri tutulur: dil değişince kitap da değişir.
var Vakayiname = (() => {
  const ACIK = false, // kitap ekranı görseller ve arayüz takımı hazır olana kadar oyuncuya kapalı
    SURUM = 1,
    YIL_BOLUM = 5,
    CAG_BOLUM = 4, // bir perde (bölge) = 4 bölüm
    SON_BOLUM = 32,
    KILPAYI = 0.2,
    EN_COK = 2,
    MUHUR = ["", "bronz", "gumus", "altin"],
    ONCELIK = ["boss", "kilpayi", "kusursuz", "ilk", "an"],
    BOSSLAR = ["goblinChief", "alphaWolf", "banditCaptain", "garrik", "iskar", "kemikKral", "kizilHaberci", "varholKomutani", "buzTroluReisi", "kemikDevAta"];

  const SABLON = {
    tr: {
      yil: "Hanedanın {yil}. yılı",
      yeniden: "Yeniden yazıldı",
      eskiBaslik: "Eski Kayıtlardan",
      eski: ["{yer} zaferi kayıtlarda duruyor. Yıldız: {n}."],
      boss: ["Sancaklarımız dimdik kaldı; {boss} surlarımızın önünde yenildi.", "O gün {boss} yenildi; ozanlar bunu uzun yıllar anlattı."],
      kacti: ["{boss} savaş meydanını bırakıp kaçtı; hesap henüz kapanmadı.", "Surlarımız tuttu, {boss} geri çekildi. Yeniden karşılaşacağız."],
      kilpayi: ["Surlar çatırdadı ama düşmedi; o gece {can} can kalmıştı.", "Kapıda yalnız {can} can kalmışken saflar yeniden kapandı."],
      yikildi: ["Surlar bir an yıkıldı sanıldı; hanedan onları yeniden ayağa kaldırdı."],
      kusursuz: ["Tek taş yerinden oynamadı.", "Düşman surlara elini bile süremedi."],
      ilk: ["Bu savaşta {kahraman} ilk kez sancağımız altında yürüdü.", "{kahraman} ilk seferine bu toprakta çıktı."],
      an_aldric: ["Aldric'in kalkanı o gün safların önünden ayrılmadı.", "Aldric kılıcını çekti; yanındakiler geri adım atmadı."],
      an_sarya: ["Sarya'nın okları o gün hiç susmadı.", "Sarya yayını gerdi; düşman gölgesinden bile çekindi."],
      an_velmora: ["Velmora'nın büyüsü savaş meydanını aydınlattı.", "Velmora rünlerini okudu; rüzgâr bizden yana döndü."],
      an_thorgar: ["Thorgar'ın çekici o gün vadide yankılandı.", "Thorgar örs başındaki gibi vurdu; yer titredi."],
      an_kule: ["{kahraman} sahadaydı; en çok düşmanı ise {kule} devirdi: {n}."],
    },
    en: {
      yil: "Year {yil} of the Dynasty",
      yeniden: "Rewritten",
      eskiBaslik: "From the Old Records",
      eski: ["The victory at {yer} stands in the records. Stars: {n}."],
      boss: ["Our banners stood tall; {boss} was beaten before our walls.", "That day {boss} was beaten, and the bards told of it for years."],
      kacti: ["{boss} fled the field; the debt is not yet paid.", "Our walls held and {boss} drew back. We shall meet again."],
      kilpayi: ["The walls cracked but did not fall; the castle's strength was down to {can} that night.", "With the gate's strength down to {can}, the ranks closed once more."],
      yikildi: ["For a moment the walls seemed lost; the dynasty raised them again."],
      kusursuz: ["Not a single stone was moved.", "The enemy never laid a hand upon the walls."],
      ilk: ["In this battle {kahraman} marched under our banner for the first time.", "{kahraman} began the first campaign on this ground."],
      an_aldric: ["Aldric's shield never left the front rank that day.", "Aldric drew his sword, and those beside him gave no ground."],
      an_sarya: ["Sarya's arrows did not fall silent that day.", "Sarya drew her bow, and the enemy feared even her shadow."],
      an_velmora: ["Velmora's magic lit the battlefield.", "Velmora read her runes, and the wind turned our way."],
      an_thorgar: ["Thorgar's hammer rang through the valley that day.", "Thorgar struck as at the anvil, and the ground shook."],
      an_kule: ["{kahraman} held the field, but it was the {kule} that felled the most foes: {n}."],
    },
  };
  const AD = { aldric: "Aldric", sarya: "Sarya", velmora: "Velmora", thorgar: "Thorgar" };

  const nesne = (x) => !!x && typeof x === "object" && !Array.isArray(x);
  const bos = () => ({ v: SURUM, sayfalar: {}, boss: [], kahraman: [] });

  // bozuk ya da yarım kronik açılışı ve zafer ekranını kilitlemesin
  function onar(kayit) {
    let k = kayit.kronik;
    if (!nesne(k)) return (kayit.kronik = bos());
    if (!nesne(k.sayfalar)) k.sayfalar = {};
    if (!Array.isArray(k.boss)) k.boss = [];
    if (!Array.isArray(k.kahraman)) k.kahraman = [];
    for (let id in k.sayfalar) {
      let s = k.sayfalar[id];
      if (!nesne(s) || !Array.isArray(s.kayitlar)) delete k.sayfalar[id];
      else {
        s.kayitlar = s.kayitlar.filter(nesne);
        if (!Array.isArray(s.eski)) s.eski = [];
        s.muhur = Math.min(3, Math.max(1, Math.round(+s.muhur) || 1));
      }
    }
    k.v = SURUM;
    return k;
  }

  function yilHesap(kronik, bolum) {
    if (bolum > SON_BOLUM) bolum = Math.max(1, ...Object.keys(kronik.sayfalar).map(Number).filter((n) => n <= SON_BOLUM));
    return Math.floor((bolum - 1) / YIL_BOLUM) + 1;
  }

  // kitaptan önceki zafer: kahraman, can, boss gibi ayrıntılar kayıtta yok, sayfaya da yazılmaz
  const eskiSayfa = (kronik, bolum, yildiz) => ({ bolum, yil: yilHesap(kronik, bolum), muhur: Math.min(3, Math.max(1, Math.round(yildiz))), eski: [], kayitlar: [], eskiKayit: true });

  // geçilmiş ama sayfası olmayan sefer bölümleri; tekrar çağrılması zararsız, var olan sayfaya dokunmaz. j() çağrısı arayanındır.
  function geriDoldur(kayit) {
    let k = onar(kayit),
      n = 0;
    for (let b = 1; b <= SON_BOLUM; b++)
      if (!k.sayfalar[b] && kayit.bestStars?.[b] > 0) ((k.sayfalar[b] = eskiSayfa(k, b, kayit.bestStars[b])), n++);
    return n;
  }

  // veri: { bolum, yildiz, kahraman, ilkZafer, can (savaş sonu), enAz (en düşük, hiç vurulmadıysa null), canMax,
  //         boss, bossKacti, eskiKahramanlar, kule: { ad, n } }
  function adaylar(kronik, veri, sira) {
    let ek = (t, n, p) => ({ t, s: sira % n, p: p ?? {} }),
      say = (t) => SABLON.tr[t].length,
      c = [];
    if (veri.boss && BOSSLAR.includes(veri.boss) && veri.ilkZafer && !kronik.boss.includes(veri.boss + (veri.bossKacti ? ":k" : ""))) {
      let t = veri.bossKacti ? "kacti" : "boss";
      c.push(ek(t, say(t), { boss: veri.boss }));
    }
    let dip = Math.min(veri.enAz ?? veri.can, veri.can);
    if (veri.canMax > 1 && dip / veri.canMax <= KILPAYI) c.push(dip >= 1 ? ek("kilpayi", say("kilpayi"), { can: dip }) : ek("yikildi", say("yikildi")));
    else if (veri.enAz == null && veri.can >= veri.canMax) c.push(ek("kusursuz", say("kusursuz")));
    let h = veri.kahraman;
    if (AD[h]) {
      let ilk = !kronik.kahraman.includes(h) && !(veri.eskiKahramanlar ?? []).includes(h);
      if (ilk) c.push(ek("ilk", say("ilk"), { kahraman: h }));
      // tek sayılı sayfalarda kule verisi (varsa), diğerlerinde kahramanın kendi cümlesi
      if (veri.kule?.n > 0 && sira % 2) c.push(ek("an_kule", say("an_kule"), { kahraman: h, kule: veri.kule.ad, n: veri.kule.n }));
      else c.push(ek("an_" + h, say("an_" + h), { kahraman: h }));
    }
    return c;
  }

  const sinif = (t) => (t === "kacti" ? "boss" : t === "yikildi" ? "kilpayi" : t.startsWith("an") ? "an" : t);
  function sec(liste) {
    return [...liste].sort((a, b) => ONCELIK.indexOf(sinif(a.t)) - ONCELIK.indexOf(sinif(b.t))).slice(0, EN_COK);
  }

  // zaferi kitaba işler; dönen { sayfa, yeni, yeniden } ya da kitap değişmediyse null. j() çağrısı arayanındır.
  function kaydet(kayit, veri) {
    let k = onar(kayit),
      yildiz = Math.min(3, Math.max(1, Math.round(veri.yildiz) || 1)),
      eski = k.sayfalar[veri.bolum],
      kayitlar = sec(adaylar(k, veri, veri.bolum + (eski?.eski.length ?? 0))),
      // "ilk kez" gerçeği sayfa yazılmasa da geçerlidir
      isle = () => {
        if (AD[veri.kahraman] && !k.kahraman.includes(veri.kahraman)) k.kahraman.push(veri.kahraman);
        let b = veri.boss && veri.boss + (veri.bossKacti ? ":k" : "");
        if (b && BOSSLAR.includes(veri.boss) && !k.boss.includes(b)) k.boss.push(b);
      };
    // kısa eski sayfa, aynı ya da daha iyi sonuçla gerçek kayda döner
    if (eski && (eski.eskiKayit ? yildiz < eski.muhur : yildiz <= eski.muhur)) return (isle(), null);
    let yeniden = !!eski && yildiz > eski.muhur;
    // tarih silinmez: boss başlığı ve kahramanın ilk seferi yeniden yazımda korunur
    if (eski) kayitlar = sec([...eski.kayitlar.filter((q) => ["boss", "kacti", "ilk"].includes(q.t)), ...kayitlar.filter((q) => !eski.kayitlar.some((e) => sinif(e.t) === sinif(q.t) && ["boss", "ilk"].includes(sinif(e.t))))]);
    let sayfa = {
      bolum: veri.bolum,
      yil: eski?.yil ?? yilHesap(k, veri.bolum),
      muhur: yildiz,
      eski: yeniden ? [...eski.eski, eski.muhur] : [...(eski?.eski ?? [])],
      kayitlar,
    };
    k.sayfalar[veri.bolum] = sayfa;
    isle();
    return { sayfa, yeni: !eski, yeniden };
  }

  // savaş sahnesinden veri toplar (oyun.js'deki tek çağrı). Hata zafer ekranını asla bozmasın.
  function zafer(kayit, b, sonuc, oncekiYildiz) {
    try {
      if (!b || b.gunluk || b.stage.sonsuz) return null;
      let boss = b.stage.bossName ?? null,
        kacti = false;
      for (let w of b.stage.waves ?? []) for (let g of w.groups) if (g.enemy === boss && (g.boss === "kacar" || g.boss === "cekilir")) kacti = true;
      let kule = sonuc.rapor?.kule,
        kronik = onar(kayit),
        id = sonuc.stageId;
      // bu bölüm kitaptan önce de geçilmişse eski mühür korunur
      if (oncekiYildiz > 0 && id <= SON_BOLUM && !kronik.sayfalar[id]) kronik.sayfalar[id] = eskiSayfa(kronik, id, oncekiYildiz);
      return kaydet(kayit, {
        bolum: sonuc.stageId,
        yildiz: sonuc.stars,
        kahraman: b.heroId ?? kayit.hero,
        ilkZafer: !oncekiYildiz,
        can: b.castleHp,
        enAz: b.enAz?.can ?? null,
        canMax: b.castleMax,
        boss,
        bossKacti: kacti,
        eskiKahramanlar: kayit.zaferKahraman ?? [],
        kule: kule ? { ad: kule.id, n: kule.n } : null,
      });
    } catch (hata) {
      console.warn("vakayiname", hata);
      return null;
    }
  }

  const doldur = (s, p) => s.replace(/\{(\w+)\}/g, (_, a) => p[a] ?? "");
  // cevir(anahtar): oyunun m() işlevi ("enemy.x", "tower.x" adları için); dil ile aynı dilde olmalı
  function cumle(q, dil, cevir) {
    let T = SABLON[dil] ?? SABLON.tr,
      liste = T[q.t];
    if (!liste) return "";
    let p = { ...q.p };
    if (p.boss) p.boss = cevir("enemy." + p.boss);
    if (p.kahraman) p.kahraman = AD[p.kahraman] ?? p.kahraman;
    if (p.kule) p.kule = cevir("tower." + p.kule);
    let c = doldur(liste[q.s % liste.length], p);
    return c.charAt(0).toLocaleUpperCase(dil) + c.slice(1);
  }

  // yer: bölüm adı (yalnız eski kayıt sayfasında kullanılır)
  function sayfaMetni(sayfa, dil, cevir, yer) {
    let T = SABLON[dil] ?? SABLON.tr;
    if (sayfa.eskiKayit)
      return { yil: doldur(T.yil, { yil: sayfa.yil }), baslik: T.eskiBaslik, gravur: null, satirlar: [doldur(T.eski[0], { yer, n: sayfa.muhur })], not: null, muhur: MUHUR[sayfa.muhur], eskiMuhurler: [] };
    let boss = sayfa.kayitlar.find((q) => q.t === "boss" || q.t === "kacti");
    return {
      yil: doldur(T.yil, { yil: sayfa.yil }),
      baslik: boss ? cevir("enemy." + boss.p.boss).toLocaleUpperCase(dil) : null,
      gravur: boss ? boss.p.boss : null,
      satirlar: sayfa.kayitlar.map((q) => cumle(q, dil, cevir)).filter(Boolean),
      not: sayfa.eski.length ? T.yeniden : null,
      muhur: MUHUR[sayfa.muhur],
      eskiMuhurler: sayfa.eski.map((n) => MUHUR[n]),
    };
  }

  // hikâye sayfasının altına yazılacak savaş kaydı; bölüm hiç geçilmediyse null
  function savasKaydi(kayit, bolum, dil, cevir, yer) {
    geriDoldur(kayit);
    let s = kayit.kronik.sayfalar[bolum];
    return s ? sayfaMetni(s, dil, cevir, yer) : null;
  }

  // kitap ekranının iskeleti: sıralı sayfalar; bir bölgenin bütün bölümleri yazılınca arkasına "çağ sonu" sayfası
  function kitap(kayit) {
    geriDoldur(kayit);
    let k = kayit.kronik,
      l = [];
    for (let id of Object.keys(k.sayfalar).map(Number).sort((a, b) => a - b)) {
      l.push({ tur: "sayfa", bolum: id, sayfa: k.sayfalar[id] });
      if (id <= SON_BOLUM && id % CAG_BOLUM === 0 && Array.from({ length: CAG_BOLUM }, (_, i) => id - i).every((n) => k.sayfalar[n])) l.push({ tur: "cagSonu", bolge: id / CAG_BOLUM });
    }
    return l;
  }

  return { ACIK, BOSSLAR, SABLON, onar, adaylar, sec, kaydet, zafer, cumle, sayfaMetni, geriDoldur, savasKaydi, kitap };
})();
if (typeof module !== "undefined" && module.exports) module.exports = Vakayiname;
