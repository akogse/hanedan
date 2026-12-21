# Yemin Eden Düşman — veri şeması ve akış taslağı (N137-3; kod YOK)

ÖN ŞART: hukukçu görüşü (arastirma.md §3, onay_bekleyen.md). Görüş gelmeden kodlanmaz.

## İçerik (elle yazılmış, sabit; oyunla gelir)
```json
{
  "id": "grask",
  "bolge": 1,
  "tur": "goblinChief",
  "ad": { "tr": "Grask", "en": "Grask" },
  "donusBolumleri": [7, 11],
  "kacisCanOrani": 0.10,
  "donusler": [
    { "sira": 1, "yara": "yanik", "replik": { "tr": "...", "en": "..." }, "ses": "ses_yemin_grask_1", "direncSecenekleri": { "fire": 0.25, "physical": 0.25, "ice": 0.25 } },
    { "sira": 2, "yara": "ok_izi", "replik": { "tr": "...", "en": "..." }, "ses": "ses_yemin_grask_2", "direncSecenekleri": {} }
  ],
  "sonSayfa": { "tr": "Grask'ın yemini, Kuzey Kapısı'nda bozuldu.", "en": "Grask's oath was broken at the North Gate." }
}
```
Direnç ve yara, oyunun ürettiği yeni bir özellik değil, yazarın önceden koyduğu seçeneklerden biridir.

## Kayıt (yeni alan `kayit.yemin`; eski alanlara dokunulmaz)
```json
{ "v": 1, "dusman": { "grask": { "durum": "bekliyor", "donus": 0, "iz": null, "kacisBolumu": 4 } } }
```
durum: `yok` (karşılaşılmadı) → `bekliyor` (kaçtı) → `bozuldu` (yenildi). `donus`: kaçıncı dönüş; `iz`: kaçarken onu en çok yaralayan saldırı türü.

## Akış
1. Bölgenin yeminli boss'u sahaya çıkar; giriş repliği (balon + altyazı).
2. Canı eşiğin altına inince: öldürülürse `bozuldu`, hikâye biter; kaçarsa `bekliyor`, `iz` yazılır, vakayinameye kaçış cümlesi.
3. Dönüş bölümünde brifing uyarır (kim, hangi yara, neye dirençli); sürpriz ceza yok.
4. Savaşta direnç uygulanır; yenilgide durum değişmez.
5. Son dönüşte kaçış yok; yenilince vakayinamede tam sayfa.

## Mevcut oyunla ilişki (kodlamadan önce karar gerekir)
- Boss'ların `kacar` / `kinli` aşamaları ve `kin.*` replikleri bu akışın büyük kısmını zaten yapıyor. İkinci sistem kurmak yerine onlara ad ve replik eklemek daha az iş.
- "Ezeli düşman" (kaleden en çok can alan tür ad alıp döner) prosedürel; yeminli düşmanla birlikte çalışırsa iki intikam hikâyesi çakışır.
