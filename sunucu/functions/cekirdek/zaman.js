// Dönem anahtarları. YALNIZ sunucu saati kullanılır; istemcinin saati hiçbir hesaba girmez.
// Gün sınırı Türkiye saatine (UTC+3) göredir; bütün oyuncular için aynıdır.
const KAYMA_MS = 3 * 36e5;
const gunNo = (ms) => Math.floor((ms + KAYMA_MS) / 864e5);
const haftaNo = (ms) => Math.floor((gunNo(ms) + 3) / 7); // pazartesi başlar (oyundaki haftaNo ile aynı kural)
const gunTarih = (ms) => new Date(ms + KAYMA_MS).toISOString().slice(0, 10);
const ayAnahtar = (ms) => new Date(ms + KAYMA_MS).toISOString().slice(0, 7);
const donemler = (ms) => ({ gunluk: "g-" + gunTarih(ms), haftalik: "h-" + haftaNo(ms), aylik: "a-" + ayAnahtar(ms) });
module.exports = { KAYMA_MS, gunNo, haftaNo, gunTarih, ayAnahtar, donemler };
