// N140: yazılmış rakip ve sabit boss dayanıklılığı. Kullanim: node --test araclar/rakip_test.js
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");

const oyun = fs.readFileSync(__dirname + "/../kaynak/oyun.js", "utf8").replace(/\r/g, "");
const al = (ad) => eval("(" + oyun.match(new RegExp("^var " + ad + " = (.*?);?$", "m"))[1].replace(/;$/, "") + ")");
const RAKIP = al("RAKIP"),
  KIN = al("KIN_DIRENC"),
  DALGA = al("SEFER_DALGA");
const boss = (b, tur) => DALGA[b].waves.some((w) => w.groups.some((g) => g.enemy === tur && g.boss));
const asama = (b, tur) => DALGA[b].waves.flatMap((w) => w.groups).find((g) => g.enemy === tur && g.boss)?.boss;

test("her kinli dönüşün sabit, iki dilde repliği olan bir dayanıklılığı var", () => {
  for (let b in DALGA)
    for (let g of DALGA[b].waves.flatMap((w) => w.groups)) {
      if (g.boss !== "kinli") continue;
      assert.ok(KIN[g.enemy], b + " " + g.enemy);
      assert.equal(oyun.split('"kin.' + KIN[g.enemy] + '":').length - 1, 2);
    }
});

test("rakibin dönüş bölümü senaryoda belli: önce kaçar, o bölümde kinli döner, adı iki dilde yazılı", () => {
  for (let [tur, b] of Object.entries(RAKIP)) {
    assert.equal(asama(b, tur), "kinli", tur);
    assert.ok(Array.from({ length: b - 1 }, (_, i) => i + 1).some((o) => boss(o, tur) && asama(o, tur) === "kacar"), tur);
    assert.equal(oyun.split('"rakip.' + tur + '":').length - 1, 2);
  }
});

test("oyuncu geçmişinden ad alan ya da direnç değiştiren mekanik yok", () => {
  assert.doesNotMatch(oyun, /P\(\)\.ezeli|\bezeliH\b|ezeliTanim|EZELI_AD|P\(\)\.kin\b(?!gdom)|\bkinH\b/);
});
