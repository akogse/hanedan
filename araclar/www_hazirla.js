// Mağaza kabuğu için www/ klasörünü hazırlar: oyunun yayınlanan dosyalarını kopyalar (araçlar ve notlar hariç).
const fs = require("fs"), path = require("path");
const kok = path.join(__dirname, ".."), hedef = path.join(kok, "www");
fs.rmSync(hedef, { recursive: true, force: true });
fs.mkdirSync(hedef);
const al = ["index.html", "sw.js", "manifest.webmanifest", "assets", "ses", "canli", "acilis", "simge_192.png", "simge_512.png", "simge_1024.png", "simge_180.png", "simge_48.png", "simge_maskable_512.png"];
for (const a of al) {
  const k = path.join(kok, a);
  if (fs.existsSync(k)) fs.cpSync(k, path.join(hedef, a), { recursive: true });
}
// N173-H (boyut): mp4 varken webm yalnız mp4 oynatamayan tarayıcı içindir (oyun ikisini sırayla dener, mp4 önce; iOS ve Android WebView mp4 oynatır).
// Mağaza paketinde yalnız mp4 kalır (~29 MB). Web sürümü (kök) bu betikten geçmez. HK_TAM_WWW=1 ile ayıklama kapatılır.
// DENENDİ VE VAZGEÇİLDİ: KTX2 karşılığı olan tek görsellerin webp'sini atmak (69 MB): oyun bazılarını (brf_zemin, efx_*, vurus_*, mermi_* ...) doğrudan webp yoluyla da ister (404 + yeniden deneme döngüsü, ilk savaş açılmadı).
if (!process.env.HK_TAM_WWW) {
  const gez = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? gez(path.join(d, e.name)) : [path.join(d, e.name)]));
  let webm = 0, webmB = 0;
  for (const f of gez(hedef)) if (f.endsWith(".webm") && fs.existsSync(f.slice(0, -5) + ".mp4")) { webmB += fs.statSync(f).size; webm++; fs.rmSync(f); }
  console.log("ayiklandi: webm " + webm + " (" + (webmB / 1048576).toFixed(1) + " MB)");
}
// N113: hata raporlama DSN'si ve sürüm etiketi derleme ortamından gelir (kodda ve depoda yok). SENTRY_DSN boşsa raporlama kapalıdır.
{
  const f = path.join(hedef, "index.html"), g = (x) => JSON.stringify(String(process.env[x] || ""));
  let t = fs.readFileSync(f, "utf8");
  const eski = 'window.HK_ORTAM={dsn:"",env:"",build:""};';
  if (!t.includes(eski)) throw new Error("HK_ORTAM yer tutucusu bulunamadı");
  t = t.replace(eski, "window.HK_ORTAM={dsn:" + g("SENTRY_DSN") + ",env:" + g("SENTRY_ENV") + ",build:" + g("CM_BUILD_NUMBER") + ",dagitim:1};"); // dagitim: mağaza paketi, demo ödeme kapalı (N148-3)
  fs.writeFileSync(f, t);
  console.log("raporlama:", process.env.SENTRY_DSN ? "AÇIK" : "kapalı (SENTRY_DSN yok)");
}
console.log("www hazır");
