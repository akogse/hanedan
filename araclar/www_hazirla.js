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
console.log("www hazır");
