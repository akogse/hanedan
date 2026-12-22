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
// N173-H (boyut): mp4 varken webm yalnız mp4 oynatamayan tarayıcı içindir (oyun ikisini sırayla dener, mp4 önce; iOS ve Android WebView mp4 oynatır).
// Mağaza paketinde yalnız mp4 kalır (~29 MB). Web sürümü (kök) bu betikten geçmez. HK_TAM_WWW=1 ile ayıklama kapatılır.
// webp ayıklama (N173-H): araclar/webp_ayikla.json = KTX2 karşılığı olan ve 32 bölümlük doğrusal oyun koşusunda (araclar/dogrusal.py akışı) YALNIZ KTX2 olarak istenen, webp adresi hiç istenmeyen dosyalar.
// Toplu atma denendi: oyun bazılarını (brf_zemin, efx_*, vurus_*, mermi_*dongu, rakamlar_altin ...) doğrudan webp ile ister (spritesheet/Image yolu); bu yüzden yalnız koşuda kanıtlanmış liste atılır. Liste kodlama/tablolar değişince yenilenmeli (gerileme: www_webp_ayikla).
if (!process.env.HK_TAM_WWW) {
  const gez = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? gez(path.join(d, e.name)) : [path.join(d, e.name)]));
  let webm = 0, webmB = 0;
  for (const f of gez(hedef)) if (f.endsWith(".webm") && fs.existsSync(f.slice(0, -5) + ".mp4")) { webmB += fs.statSync(f).size; webm++; fs.rmSync(f); }
  let wp = 0, wpB = 0;
  for (const w of JSON.parse(fs.readFileSync(path.join(kok, "araclar", "webp_ayikla.json"), "utf8"))) { const f = path.join(hedef, w); if (fs.existsSync(f)) { wpB += fs.statSync(f).size; wp++; fs.rmSync(f); } }
  // N186: KTX/KTXT tablolarında (index.html'de dizge olarak geçen) adı olmayan yetim .ktx2 dosyaları (sayfa tanımı yok) pakete girmez
  const ih = fs.readFileSync(path.join(hedef, "index.html"), "utf8");
  let yt = 0, ytB = 0;
  for (const f of gez(path.join(hedef, "assets", "ktx"))) if (f.endsWith(".ktx2")) { const r = path.relative(hedef, f).split(path.sep).join("/"); if (!ih.includes(r)) { ytB += fs.statSync(f).size; yt++; fs.rmSync(f); } }
  console.log("ayiklandi: yetim ktx2 " + yt + " (" + (ytB / 1048576).toFixed(1) + " MB)");
  console.log("ayiklandi: webp " + wp + " (" + (wpB / 1048576).toFixed(1) + " MB), webm " + webm + " (" + (webmB / 1048576).toFixed(1) + " MB)");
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
