# Yazılmış rakip — veri şeması (N140-1; eski "Yemin Eden Düşman" taslağının yerine)

İlke: adı ve döneceği bölümler senaryoda önceden bellidir; oyuncunun ona ne yaptığı HİÇBİR alanı değiştirmez (hukuki not: `destan_tasarimi.md` §3).

## İçerik (elle yazılmış, sabit; oyunla gelir)
```json
{
  "id": "grask",
  "tur": "goblinChief",
  "ad": { "tr": "Grask", "en": "Grask" },
  "bolumler": [4, 8],
  "direnc": "physical",
  "gorunum": [null, "yanik"],
  "replik": [{ "tr": "...", "en": "...", "ses": "ses_rakip_grask_1" }, { "tr": "...", "en": "...", "ses": "ses_rakip_grask_2" }],
  "sonSayfa": { "tr": "Grask'ın yemini, Kuzey Kapısı'nda bozuldu.", "en": "Grask's oath was broken at the North Gate." }
}
```
`bolumler`, sefer dalgalarındaki sırayla aynıdır: önce `kacar`, sonra `kinli` (araclar/sefer_dalga.py).

## Kayıt
Yeni alan YOK: hangi karşılaşmanın oynandığı geçilen bölümlerden (`bestStars`) bellidir. Eski kayıtlardaki `ezeli` ve `kin` alanları okunmaz, silinmez.

## Oyunda olan (N140)
- `RAKIP` (dönüş bölümü) ve `KIN_DIRENC` (boss başına sabit dayanıklılık, yalnız `kinli` dönüşünde %40) oyun.js'de.
- Dönüş bölümünün brifinginde replik + "… geri döndü" satırı ve rakip çerçeveli madalyon.
- Test: `araclar/rakip_test.js`.

## Sonraki (yazılmadı)
Giriş repliği balonu, görünüm farkı görselleri, sesler, vakayinamede son sayfa.
