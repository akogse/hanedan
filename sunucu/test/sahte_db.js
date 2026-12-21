// Bellek içi SAHTE Firestore — emülatör DEĞİLDİR. Servislerin kullandığı API alt kümesini taklit eder:
// belge/koleksiyon/koleksiyon grubu, sorgu, iyimser eşzamanlı transaction (sürüm denetimi + yeniden deneme),
// "okumalar yazmalardan önce" şartı ve rastgele gecikme. Gerçek Firestore admin SDK'sı kötümser kilit kullanır;
// kota, belge başı yazma hızı, dizin ve güvenlik kuralları burada SINANMAZ.
const kopya = (x) => (x === undefined ? undefined : structuredClone(x));
const ust = (yol) => yol.slice(0, yol.lastIndexOf("/"));
const son = (yol) => yol.slice(yol.lastIndexOf("/") + 1);

class SahteDb {
  constructor({ gecikme = 0, rastgele = Math.random, denemeTavani = 100 } = {}) {
    Object.assign(this, { gecikme, rastgele, denemeTavani });
    this.belgeler = new Map(); // yol -> veri
    this.surum = new Map(); // belge yolu ya da koleksiyon yolu -> sayaç
    this.sayac = { islem: 0, cakisma: 0, enCokDeneme: 0, besiAsan: 0 };
  }
  bekle() {
    return new Promise((r) => (this.gecikme ? setTimeout(r, this.rastgele() * this.gecikme) : setImmediate(r)));
  }
  doc(yol) {
    if (yol.split("/").length % 2) throw new Error("belge yolu değil: " + yol);
    return new Belge(this, yol);
  }
  collection(yol) {
    if (!(yol.split("/").length % 2)) throw new Error("koleksiyon yolu değil: " + yol);
    return new Sorgu(this, (p) => ust(p) === yol, yol);
  }
  collectionGroup(ad) {
    return new Sorgu(this, (p) => son(ust(p)) === ad, "*" + ad);
  }
  _surum(a) {
    return this.surum.get(a) || 0;
  }
  _yaz(yol, veri) {
    // gerçek admin SDK undefined alanı reddeder
    const bak = (x) => { if (x === undefined) throw new Error("undefined alan: " + yol); if (x && typeof x === "object") Object.values(x).forEach(bak); };
    bak(veri);
    if (veri === null) this.belgeler.delete(yol);
    else this.belgeler.set(yol, kopya(veri));
    for (const a of [yol, ust(yol), "*" + son(ust(yol))]) this.surum.set(a, this._surum(a) + 1);
  }
  _goruntu(yol) {
    const v = kopya(this.belgeler.get(yol));
    return { id: son(yol), ref: new Belge(this, yol), exists: v !== undefined, data: () => v };
  }
  async runTransaction(f) {
    for (let d = 0; d < this.denemeTavani; d++) {
      const okunan = new Map(), yazilan = [];
      const not_ = (a) => okunan.has(a) || okunan.set(a, this._surum(a));
      const tx = {
        get: async (ref) => {
          if (yazilan.length) throw new Error("transaction: yazmadan sonra okuma");
          await this.bekle();
          if (ref instanceof Belge) {
            not_(ref.path);
            return this._goruntu(ref.path);
          }
          not_(ref.ad);
          const r = ref._calistir();
          r.docs.forEach((x) => not_(x.ref.path));
          return r;
        },
        set: (ref, v) => yazilan.push(["set", ref.path, kopya(v)]),
        update: (ref, v) => yazilan.push(["update", ref.path, kopya(v)]),
        delete: (ref) => yazilan.push(["delete", ref.path]),
      };
      const tutarli = () => [...okunan].every(([a, s]) => this._surum(a) === s);
      let sonuc;
      try {
        sonuc = await f(tx);
      } catch (e) {
        // gerçek transaction tutarlı okur: bayat okumadan doğan hata yeniden denenir
        if (tutarli()) throw e;
        continue;
      }
      await this.bekle();
      // denetim + yazma tek adımda (araya await girmez)
      if (tutarli()) {
        for (const [tur, yol, v] of yazilan) {
          if (tur === "update" && !this.belgeler.has(yol)) throw new Error("update: belge yok " + yol);
          this._yaz(yol, tur === "delete" ? null : tur === "update" ? { ...this.belgeler.get(yol), ...v } : v);
        }
        this.sayac.islem++;
        this.sayac.enCokDeneme = Math.max(this.sayac.enCokDeneme, d + 1);
        if (d >= 5) this.sayac.besiAsan++; // gerçek admin SDK'nın varsayılan deneme sayısı 5
        return sonuc;
      }
      this.sayac.cakisma++;
      await new Promise((r) => setTimeout(r, this.rastgele() * Math.min(20, d + 1)));
    }
    throw new Error("transaction: deneme tavanı aşıldı");
  }
}
class Belge {
  constructor(db, path) {
    Object.assign(this, { db, path, id: son(path) });
  }
  collection(ad) {
    return this.db.collection(this.path + "/" + ad);
  }
  doc() {
    throw new Error("belge altında doc yok");
  }
  async get() {
    await this.db.bekle();
    return this.db._goruntu(this.path);
  }
  async set(v) {
    await this.db.bekle();
    this.db._yaz(this.path, v);
  }
  async update(v) {
    await this.db.bekle();
    if (!this.db.belgeler.has(this.path)) throw new Error("update: belge yok " + this.path);
    this.db._yaz(this.path, { ...this.db.belgeler.get(this.path), ...v });
  }
  async delete() {
    await this.db.bekle();
    this.db._yaz(this.path, null);
  }
}
class Sorgu {
  constructor(db, uyar, ad, kosullar = [], sira = [], tavan = Infinity) {
    Object.assign(this, { db, uyar, ad, kosullar, sira, tavan });
  }
  _yeni(d) {
    return new Sorgu(this.db, this.uyar, this.ad, d.kosullar ?? this.kosullar, d.sira ?? this.sira, d.tavan ?? this.tavan);
  }
  doc(id) {
    return this.db.doc(this.ad + "/" + id);
  }
  where(alan, op, deger) {
    if (!["==", "in"].includes(op)) throw new Error("desteklenmeyen işleç " + op);
    return this._yeni({ kosullar: [...this.kosullar, (v) => (op === "==" ? v[alan] === deger : deger.includes(v[alan]))] });
  }
  orderBy(alan, yon = "asc") {
    return this._yeni({ sira: [...this.sira, [alan, yon === "desc" ? -1 : 1]] });
  }
  limit(n) {
    return this._yeni({ tavan: n });
  }
  _calistir() {
    let r = [...this.db.belgeler.keys()].filter((p) => this.uyar(p) && this.kosullar.every((k) => k(this.db.belgeler.get(p))));
    r.sort((a, b) => {
      for (const [alan, y] of this.sira) {
        const x = this.db.belgeler.get(a)[alan], z = this.db.belgeler.get(b)[alan];
        if (x !== z) return x < z ? -y : y;
      }
      return a < b ? -1 : 1;
    });
    const docs = r.slice(0, this.tavan).map((p) => this.db._goruntu(p));
    return { docs, size: docs.length };
  }
  async get() {
    await this.db.bekle();
    return this._calistir();
  }
}
module.exports = SahteDb;
