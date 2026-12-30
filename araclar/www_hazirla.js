// Mağaza kabuğu için www/ klasörünü hazırlar: oyunun yayınlanan dosyalarını kopyalar (araçlar ve notlar hariç).
const fs = require("fs"), path = require("path");
const kok = path.join(__dirname, ".."), hedef = path.join(kok, "www");
fs.rmSync(hedef, { recursive: true, force: true });
fs.mkdirSync(hedef);
// N183 kapısı: savaş haritasında geçici düz ara zemin (kenar rengi) gösteren tablo varsa mağaza/TestFlight paketi HAZIRLANMAZ (P1/P8: yedek görüntü yok).
// Liste `python araclar/harita_genislet.py --durum --yaz` ile üretilir (gerileme `ara_zemin_durumu_guncel` eskimesini yakalar). Paket 11c (genişletilmiş harita) gelince liste boşalır.
{
  const f = path.join(kok, "araclar", "ara_zemin_durumu.json");
  const d = fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, "utf8")) : { ara_zemin_kullanan: ["durum dosyası yok"] };
  if (d.ara_zemin_kullanan.length && process.env.HK_ARA_ZEMIN_IZIN !== "1") {
    console.error("DURDU: " + d.ara_zemin_kullanan.length + " tablo/ekran sınıfı düz ara zemin kullanıyor (Paket 11c B bekleniyor): " + d.ara_zemin_kullanan.slice(0, 6).join(", ") + " ...");
    process.exit(1);
  }
}
const al = ["index.html", "sw.js", "manifest.webmanifest", "assets", "ses", "canli", "acilis", "simge_192.png", "simge_512.png", "simge_1024.png", "simge_180.png", "simge_48.png", "simge_maskable_512.png"];
for (const a of al) {
  const k = path.join(kok, a);
  if (fs.existsSync(k)) fs.cpSync(k, path.join(hedef, a), { recursive: true });
}
// Paket yalnız oyunun açtığı dosyaları taşır: sıkıştırılmış eşi olan görselin webp aslı, eski harita/tablo sürümleri ve mp4 eşi olan webm çıkarılır.
{
  const kod = fs.readFileSync(path.join(kok, "index.html"), "utf8"),
    sablon = fs.readFileSync(path.join(kok, "kaynak", "sablon.html"), "utf8"),
    kul = new Set(JSON.parse(fs.readFileSync(path.join(__dirname, "paket_kullanilan.json"), "utf8")).dosyalar),
    var_ = (f) => fs.existsSync(path.join(hedef, f)),
    ktx = new Set(),
    // kareli görseller (url: ...) webp'den açılır, sıkıştırılmış eşi yalnız anim_ sayfalarında kullanılır; altın rakam ve harflerin pikseli okunur
    webpIster = new Set([...kod.matchAll(/url: "(assets\/(?!anim_|kl\/|k\/)[^"?]+\.webp)/g)].map((m) => m[1]).concat("assets/rakamlar_altin.webp", "assets/harfler_altin.webp"));
  for (const ad of ["var KTX = {", "var KTXT = {"]) {
    const i = kod.indexOf(ad), parca = kod.slice(i, kod.indexOf("};", i));
    if (i < 0) throw new Error(ad + " bulunamadı");
    for (const m of parca.matchAll(/"(assets\/[^"?]+\.webp)[^"]*":\[?"(assets\/ktx\/[^"?]+)/g)) if (var_(m[2]) && !sablon.includes(m[1]) && !webpIster.has(m[1])) ktx.add(m[1]);
  }
  let n = 0, bayt = 0;
  const gez = (d) => {
    for (const f of fs.readdirSync(path.join(hedef, d))) {
      const y = d + "/" + f, t = path.join(hedef, y);
      if (fs.statSync(t).isDirectory()) { gez(y); continue; }
      const cik = ktx.has(y) || /\/anim_kh_zafer_/.test(y) || // eski zafer sayfaları: ekranda artık parçalı figür (kz_) var, bunlar hiç açılmıyor
         (/^assets\/(k\/|kl\/)?(tablo_|harita_stage)/.test(y) && !/_kucuk\.webp$/.test(y) && !kul.has(y)) || (/\.webm$/.test(y) && var_(y.replace(/webm$/, "mp4"))) || (/^canli\/(tablo_|harita_)/.test(y) && !kul.has(y));
      if (cik) { bayt += fs.statSync(t).size; n++; fs.rmSync(t); }
    }
  };
  ["assets", "canli", "acilis"].forEach(gez);
  console.log("paketten çıkan:", n, "dosya,", Math.round(bayt / 1048576), "MB");
}
// N113: hata raporlama DSN'si ve sürüm etiketi derleme ortamından gelir (kodda ve depoda yok). SENTRY_DSN boşsa raporlama kapalıdır.
{
  const f = path.join(hedef, "index.html"), g = (x) => JSON.stringify(String(process.env[x] || ""));
  // anahtar kutusuna Firebase'in bütün kod parçası da yapıştırılmış olabilir: içinden ayıklanır
  const fbAnahtar = process.env.HK_FB_PROJE && String(process.env.HK_FB_ANAHTAR || "").match(/AIza[\w-]{35}/)?.[0];
  // Google ile giris (Android): Firebase > Authentication > Google > "Web client ID". Gizli degildir.
  const gIstemci = String(process.env.HK_GOOGLE_ISTEMCI || "").match(/[\w-]+\.apps\.googleusercontent\.com/)?.[0];
  let t = fs.readFileSync(f, "utf8");
  const eski = 'window.HK_ORTAM={dsn:"",env:"",build:""};';
  if (!t.includes(eski)) throw new Error("HK_ORTAM yer tutucusu bulunamadı");
  t = t.replace(eski, "window.HK_ORTAM={dsn:" + g("SENTRY_DSN") + ",env:" + g("SENTRY_ENV") + ",build:" + g("CM_BUILD_NUMBER") + (fbAnahtar ? ",fb:{proje:" + g("HK_FB_PROJE") + ",anahtar:" + JSON.stringify(fbAnahtar) + (gIstemci ? ",google:" + JSON.stringify(gIstemci) : "") + "}" : "") + ",dagitim:1};"); // dagitim: mağaza paketi, demo ödeme kapalı (N148-3)
  fs.writeFileSync(f, t);
  // lig, ittifak, bulut kayıt: Firebase kimliği yoksa bu bölümler oyunda görünmez
  console.log("cevrimici:", fbAnahtar ? "AÇIK" : "kapalı (HK_FB_PROJE ya da HK_FB_ANAHTAR yok)");
  console.log("google girisi:", gIstemci ? "AÇIK" : "kapalı (HK_GOOGLE_ISTEMCI yok)");
  console.log("raporlama:", process.env.SENTRY_DSN ? "AÇIK" : "kapalı (SENTRY_DSN yok)");
}
console.log("www hazır");
