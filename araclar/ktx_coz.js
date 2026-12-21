// N152-6: KTX2 (UASTC) dosyalarını RGBA32'ye çözer (oyundaki işçiyle aynı çözücü). stdin: her satır bir yol.
// stdout: her dosya için [w:u32 h:u32 n:u32] + n bayt ön-çarpılmış RGBA (hata: w=h=0). Kullanım: araclar/ktx_olcum.py çağırır.
const fs = require('fs'), path = require('path'), readline = require('readline');
const kok = path.join(__dirname, '..', 'assets', 'basis');
const BASIS = require(path.join(kok, 'basis_transcoder.js'));
(async () => {
  const B = await BASIS({ wasmBinary: fs.readFileSync(path.join(kok, 'basis_transcoder.wasm')) });
  B.initializeBasis();
  const rl = readline.createInterface({ input: process.stdin });
  const kuyruk = []; let uyan = null;
  rl.on('line', (l) => { kuyruk.push(l); uyan?.(); }); rl.on('close', () => { kuyruk.push(null); uyan?.(); });
  const yaz = (b) => new Promise((r) => (process.stdout.write(b) ? r() : process.stdout.once('drain', r)));
  for (;;) {
    while (!kuyruk.length) await new Promise((r) => (uyan = r));
    const yol = kuyruk.shift(); if (yol === null) break;
    const h = Buffer.alloc(12);
    try {
      const f = new B.KTX2File(new Uint8Array(fs.readFileSync(yol)));
      if (!f.startTranscoding()) throw new Error('ac');
      const w = f.getWidth(), hh = f.getHeight(), veri = new Uint8Array(f.getImageTranscodedSizeInBytes(0, 0, 0, 13));
      if (!f.transcodeImage(veri, 0, 0, 0, 13, 0, -1, -1)) throw new Error('cevir');
      f.close(); f.delete();
      h.writeUInt32LE(w, 0); h.writeUInt32LE(hh, 4); h.writeUInt32LE(veri.length, 8);
      await yaz(h); await yaz(Buffer.from(veri.buffer, veri.byteOffset, veri.length));
    } catch (e) { await yaz(h); }
  }
  process.exit(0);
})();
