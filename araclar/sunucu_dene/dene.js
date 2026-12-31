// Gercek Firebase'de oyunun KENDI cevrimici kodu (lig.js, ittifak.js, hesap.js) uc ayri oyuncuyla calistirilir; sonda her sey silinir.
// HK_FB_PROJE ve HK_FB_ANAHTAR ortamdan gelir (anahtar yaziya dokulmez). Kural reddi beklenen denemeler de vardir.
const vm = require("vm"), fs = require("fs"), path = require("path"), K = path.join(__dirname, "..", "..", "kaynak");
const anahtar = (process.env.HK_FB_ANAHTAR || "").match(/AIza[\w-]{35}/)?.[0], proje = process.env.HK_FB_PROJE;
if (!anahtar) { console.log("ANAHTAR YOK ya da bicimi yanlis (uzunluk " + (process.env.HK_FB_ANAHTAR || "").length + ")"); process.exit(1); }
console.log("::add-mask::" + anahtar);
const KOD = ["lig.js", "ittifak.js", "hesap.js"].map((f) => fs.readFileSync(path.join(K, f), "utf8")).join("\n");
let kotu = 0, sessiz = false;
const iyi = (ad, ok, ek = "") => (console.log((ok ? "GECTI " : "KALDI ") + ad, ek), ok || kotu++);
function oyuncu(ad, guc, kahraman) {
  const kap = {}, kayit = { hero: kahraman, lang: "tr", diamonds: 10, treasure: 0, bestStars: { 1: 3 } }, du = { kupa: 0 }, san = { p: 0 };
  const c = { console, crypto, setTimeout, clearTimeout, URLSearchParams, Jt: "tr", T: 2436, w: 1125, location: { reload() {} } };
  c.localStorage = { getItem: (k) => kap[k] ?? null, setItem: (k, v) => (kap[k] = String(v)), removeItem: (k) => delete kap[k] };
  c.document = { addEventListener() {}, hidden: false };
  c.fetch = async (u, o) => {
    let r = await fetch(u, o);
    if (!r.ok && r.status !== 404 && !sessiz) console.log("   [" + ad + "]", r.status, o?.method, String(u).split("?")[0].split("/documents")[1] ?? "kimlik", JSON.stringify((await r.clone().text()).slice(0, 260)));
    return r;
  };
  Object.assign(c, { P: () => kayit, j() {}, kralGucu: () => ({ toplam: guc }), duelloKayit: () => du, stKayit: () => san, ST_ODUL: [[1, 1]], duyuruSira: [], ke: null, takimOzet: () => "aldric:400,90|sarya:230,95|velmora:220,90|thorgar:340,90", tasEkle() {}, hzOdul: () => 1, m: (x) => x });
  c.window = { __FB: { proje, anahtar } };
  vm.createContext(c); vm.runInContext(KOD + "\n;globalThis.X={Lig,Ittifak,Hesap,ligHafta,ligGun}", c);
  return { ad, kap, kayit, du, san, ...c.X };
}
async function red(ad, f) { sessiz = true; let e = null; try { await f(); } catch (x) { e = x; } sessiz = false; iyi("reddedildi: " + ad, /403/.test(e?.message), e ? "" : "SUNUCU IZIN VERDI"); }
(async () => {
  const A = oyuncu("A", 6000, "aldric"), B = oyuncu("B", 6500, "sarya"), C = oyuncu("C", 7000, "velmora"), H = [A, B, C];
  for (const o of H) o.uid = await o.Lig.uid();
  iyi("misafir girisi, uc ayri kimlik", new Set(H.map((o) => o.uid)).size === 3);
  // lig
  await A.Lig.puanYaz(4200); await B.Lig.puanYaz(5100); await A.Lig.puanYaz(6400);
  const va = await A.Lig.bugun(true), sat = (v, o) => v.t.find((x) => x.uid === o.uid);
  iyi("lig: iki oyuncu ayni tabloda", !!sat(va, A) && !!sat(va, B));
  iyi("lig: puanlar dogru", sat(va, A)?.p === 6400 && sat(va, B)?.p === 5100, JSON.stringify([sat(va, A)?.p, sat(va, B)?.p]));
  iyi("lig: gunun rakibi secildi", !!va.rakip);
  // savaş saatleri: haftalık Şan
  A.san.p = 158; B.san.p = 610; await A.Lig.puanYaz(6400); await B.Lig.puanYaz(5100);
  const sn = await A.Lig.san();
  iyi("san: siralama dogru", sn.l[0].uid === B.uid && sn.l[0].p === 610 && sn.l.find((x) => x.uid === A.uid)?.p === 158, JSON.stringify(sn.l.map((x) => x.p)));
  const lid = A.kayit.lig.id, yol = (o) => "lig/" + lid + "?updateMask.fieldPaths=" + encodeURIComponent("u.`" + o.uid + "`"), sar = A.Lig.sar;
  const rowB = B.Lig.satir(), rowA = A.Lig.satir(), gi = String((A.ligGun() + 3) % 7);
  const govde = (o, r) => ({ fields: { u: { mapValue: { fields: { [o.uid]: sar(r) } } } } });
  await red("baskasinin puanini yazmak", () => A.Lig.ist("PATCH", yol(B), govde(B, { ...rowB, g: { [gi]: 999999 } })));
  await red("kendi puanini akil disi yazmak", () => A.Lig.ist("PATCH", yol(A), govde(A, { ...rowA, g: { [gi]: 90000000 } })));
  await red("puani geri dusurmek", () => A.Lig.ist("PATCH", yol(A), govde(A, { ...rowA, g: { [gi]: 5 } })));
  await red("san puanini akil disi yazmak", () => A.Lig.ist("PATCH", yol(A), govde(A, { ...rowA, e: 99999 })));
  await red("lig tablosunu silmek", () => A.Lig.ist("DELETE", "lig/" + lid));
  // duello
  const ra = await A.Lig.rakipler();
  iyi("duello: rakip listesi geldi", ra?.length > 0, ra?.length);
  A.Lig.duelloYaz({ uid: B.uid }, true); await A.Lig.gonder(); await A.Lig.bugun(true);
  const pb = await B.Lig.posta();
  iyi("duello: saldiri rakibin kutusuna dustu", pb.length === 1 && pb[0].uid === A.uid && pb[0].y === 1, pb.length);
  iyi("duello: kutu bosaldi", (await B.Lig.posta()).length === 0);
  await red("baskasinin kutusunu okumak", async () => { await A.Lig.ist("PATCH", "posta/" + B.uid + "?updateMask.fieldPaths=" + encodeURIComponent("p.`" + A.uid + "`"), { fields: { p: { mapValue: { fields: { [A.uid]: sar({ a: 1, b: 1, h: "aldric", w: 1, t: "x", k: 0, y: 1, z: 1 }) } } } } }); await A.Lig.ist("GET", "posta/" + B.uid); });
  // ittifak
  const ia = await A.Ittifak.kur(1, 2, 3);
  iyi("ittifak: kuruldu", !!ia);
  const liste = await B.Ittifak.ara().catch((e) => (console.log("   ara", e.message), []));
  iyi("ittifak: aramada bulundu", liste.some((x) => x.id === ia?.id), liste.length);
  if (ia) iyi("ittifak: ikinci oyuncu katildi", !!(await B.Ittifak.katil(ia.id)));
  A.Ittifak.puan(50); await A.Ittifak.gonder(); B.Ittifak.puan(30); await B.Ittifak.gonder();
  const ic = await C.Ittifak.kur(4, 5, 6);
  iyi("ittifak: ikinci ittifak", !!ic);
  let ba = await A.Ittifak.bugun(), bc = await C.Ittifak.bugun(); ba = await A.Ittifak.bugun();
  iyi("savas: puan toplandi", ba?.biz === 80, ba?.biz);
  iyi("savas: iki ittifak eslesti", !!ba?.r && !!bc?.r && ba.r.id === ic?.id && bc.r.id === ia?.id, JSON.stringify([ba?.r?.id, bc?.r?.id]));
  if (ia) {
    const im = A.ligHafta() * 100 + 2, ur = (o, p) => ({ a: 1, b: 1, h: "aldric", w: 6000, k: 0, v: A.ligHafta(), p, pv: 0, pp: 0 });
    const iy = (o) => "ittifak/" + ia.id + "?" + ["u.`" + o.uid + "`", "s"].map((x) => "updateMask.fieldPaths=" + encodeURIComponent(x)).join("&"), ig = (o, p) => ({ fields: sar({ u: { [o.uid]: ur(o, p) }, s: im }).mapValue.fields });
    await red("ittifak puanini 3000 sicratmak", () => A.Lig.ist("PATCH", iy(A), ig(A, 3000)));
    await red("ittifak uyesinin puanini degistirmek", () => A.Lig.ist("PATCH", iy(B), ig(B, 900)));
    await red("ittifaki silmek", () => A.Lig.ist("DELETE", "ittifak/" + ia.id));
  }
  // bulut kayit
  A.kap["hk-bulut"] = JSON.stringify({ bagli: true, n: 0, son: "", z: 0 });
  iyi("bulut kayit: ilk yazma", await A.Hesap.gonder({ n: 0 }).catch((e) => (console.log("  ", e.message), false)));
  A.kayit.diamonds = 777; iyi("bulut kayit: ikinci yazma", await A.Hesap.gonder().catch((e) => (console.log("  ", e.message), false)));
  const uz = A.Lig.belge(await A.Lig.ist("GET", "kayit/" + A.uid));
  iyi("bulut kayit: geri okundu", uz && JSON.parse(uz.v).diamonds === 777 && uz.n === 2, uz?.n);
  await red("eski telefonun kaydi ezmesi", () => A.Hesap.gonder({ n: 0 }));
  await red("baskasinin kaydini okumak", () => B.Lig.ist("GET", "kayit/" + A.uid));
  // 60 gun kurali
  const e = A.ligHafta() - 10;
  for (const [ad, y] of [["lig", "lig/" + e + "-0-0-0"], ["savas", "savas/s" + e + "-0-0"], ["sayac", "kapi/s" + e + "-0"]]) iyi("eski hafta silinebilir: " + ad, await A.Lig.ist("DELETE", y).then(() => true, () => false));
  await red("60 gunu dolmamis tabloyu silmek", () => A.Lig.ist("DELETE", "savas/s" + (e + 5) + "-0-0"));
  iyi("eski hafta temizligi calisiyor", await A.Lig.temizle().then(() => A.kayit.lig.temiz === e, () => false));
  // girissiz
  const r = await fetch("https://firestore.googleapis.com/v1/projects/" + proje + "/databases/(default)/documents/lig/" + lid); iyi("reddedildi: girissiz okuma", r.status === 403, r.status);
  // silme
  delete A.kap["hk-bulut"];
  for (const o of H) iyi("hesap silindi " + o.ad, await o.Hesap.sil().then(() => true, (e) => (console.log("  ", e.message), false)));
  const D = oyuncu("D", 6000, "thorgar"); D.uid = await D.Lig.uid();
  const son = D.Lig.belge(await D.Lig.ist("GET", "lig/" + lid)); iyi("silinenlerin ligde izi yok", !H.some((o) => son?.u?.[o.uid]));
  if (ia) iyi("silinenlerin ittifakta izi yok", !H.some((o) => 0) && Object.keys((D.Lig.belge(await D.Lig.ist("GET", "ittifak/" + ia.id)))?.u ?? {}).length === 0);
  if (ia) iyi("bos ittifak silindi", (await D.Lig.ist("GET", "ittifak/" + ia.id)) === null);
  await D.Lig.hesapSil();
  console.log(kotu ? "SONUC: " + kotu + " KALDI" : "SONUC: HEPSI GECTI"); process.exit(kotu ? 1 : 0);
})().catch((e) => (console.log("COKTU", e.stack?.replaceAll(anahtar, "***")), process.exit(2)));
