// N38: KTX2 (Basis) çözücü işçisi: çeviri ana iş parçacığını tutmaz. Çözücü: BinomialLLC/basis_universal (Apache-2.0).
let hazir;
onmessage = async (e) => {
  const { id, buf, bicim, js, wasm } = e.data;
  try {
    hazir ??= (async () => {
      importScripts(js);
      const ikili = await (await fetch(wasm)).arrayBuffer();
      const m = await new Promise((r) => BASIS({ wasmBinary: ikili }).then((x) => (x.initializeBasis(), r({ x }))));
      return m.x;
    })();
    const B = await hazir.catch((h) => ((hazir = null), Promise.reject(h)));
    const f = new B.KTX2File(new Uint8Array(buf));
    try {
      if (!f.startTranscoding()) throw new Error("ktx2 açılamadı");
      const w = f.getWidth(),
        h = f.getHeight(),
        veri = new Uint8Array(f.getImageTranscodedSizeInBytes(0, 0, 0, bicim));
      if (!f.transcodeImage(veri, 0, 0, 0, bicim, 0, -1, -1)) throw new Error("ktx2 çevrilemedi");
      // RGBA yedeği (sıkıştırılmış doku desteklemeyen cihaz): tuval ön-çarpımsız piksel ister
      if (bicim === 13)
        for (let i = 0; i < veri.length; i += 4) {
          const a = veri[i + 3];
          if (a && a < 255) for (let c = 0; c < 3; c++) veri[i + c] = Math.min(255, Math.round((veri[i + c] * 255) / a));
        }
      postMessage({ id, w, h, veri }, [veri.buffer]);
    } finally {
      f.close();
      f.delete();
    }
  } catch (h) {
    postMessage({ id, hata: String(h) });
  }
};
