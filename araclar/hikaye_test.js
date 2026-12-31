// node araclar/hikaye_test.js : hikâye metinlerinin iki dilde aynı yapıda, sayfaya sığar boyda ve açılma kuralının doğru olduğunu sınar
const H = require("../kaynak/hikaye.js"),
  a = require("assert");
const bicim = (x) => (Array.isArray(x) ? x.map(bicim) : x && typeof x === "object" ? Object.fromEntries(Object.entries(x).map(([k, v]) => [k, bicim(v)])) : typeof x);
a.deepStrictEqual(bicim(H.M.tr), bicim(H.M.en));
H.M.tr.kamp.forEach((q, i) => {
  a.strictEqual(q[0], H.M.en.kamp[i][0]);
  a.deepStrictEqual(q[1], H.M.en.kamp[i][1]);
  a.deepStrictEqual(q[2].map((s) => s[0]), H.M.en.kamp[i][2].map((s) => s[0]));
  q[2].forEach((s) => a(q[1].includes(s[0]), "sahnede olmayan konuşuyor: " + i));
});
let uzun = 0;
for (const d of ["tr", "en"]) for (const k in H.M[d].kader) for (const [b, t] of H.M[d].kader[k]) (a(b.length <= 34, b), (uzun = Math.max(uzun, t.length)), a(t.length <= 560, d + " " + b + " " + t.length));
a(!/[—]/.test(JSON.stringify(H.M)), "uzun çizgi");
let p = { identity: "exiledHeir", bestStars: { 14: 2, 20: 0 } };
a.deepStrictEqual(H.kader(p, "tr").map((q) => q.acik), [true, true, false, false, false]);
a.strictEqual(H.kader({ bestStars: {} }, "en")[0].bas, "The Sealed Chest");
a.strictEqual(H.hatira("aldric", 4, "tr").parca.length, 0);
a.deepStrictEqual([H.hatira("sarya", 10, "tr").parca.length, H.hatira("sarya", 10, "tr").kalan, H.hatira("sarya", 25, "tr").tam], [2, 20, true]);
a.strictEqual(H.kamp({ bestStars: { 1: 3, 2: 3 } }, ["aldric"], "tr").length, 1);
a.strictEqual(H.kamp({ bestStars: { 1: 3, 2: 3 } }, ["aldric", "sarya"], "tr").length, 2);
console.log("hikaye: tamam, en uzun sayfa", uzun);
// kararlar: soru düğmelere yer bırakacak kadar kısa, sonuç sayfaya sığar; sohbet yalnız verilen karara göre açılır
for (const d of ["tr", "en"]) for (const [b, s, sec] of H.M[d].karar) (a(b.length <= 34, b), a(s.length <= 330, b + s.length), sec.forEach((q) => (a(q[0].length <= 26, q[0]), a(q[1].length <= 420, q[0]))));
p = { identity: "commander", bestStars: { 14: 1 }, karar: {} };
const saf = ["aldric", "sarya", "velmora", "thorgar"], say = () => H.kamp(p, saf, "tr").length;
a.strictEqual(H.karar(p, "tr").filter((q) => q.acik).length, 1);
a.strictEqual(say(), 0);
p.karar[0] = 1;
a.strictEqual(say(), 1);
a.deepStrictEqual(H.sonrasi(p, "en"), [H.M.en.karar[0][2][1][2]]);
console.log("kararlar: tamam");
