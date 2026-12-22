#!/bin/sh
# N173-H: Play Asset Delivery. public/assets (KTX2 + webp gorseller, ~670 MB) ayri bir install-time asset pack'e tasinir (index.html, ses, video, kod temel modulde kalir: ~75 MB; Play sinirlari: temel 500 MB, paket 1,5 GB).
# Install-time paket uygulamayla birlikte kurulur ve AssetManager'dan normal asset gibi okunur (Capacitor yerel sunucusu degismez).
# Kullanim: araclar/android_pad.sh   (kok dizinden; `npx cap sync android` SONRASI, Gradle'dan ONCE)
set -eu
A=android
SRC=$A/app/src/main/assets/public/assets
DST=$A/gorsel_paket/src/main/assets/public/assets
test -d "$SRC"
mkdir -p "$(dirname "$DST")"
mv "$SRC" "$DST"
cat > $A/gorsel_paket/build.gradle <<'EOG'
apply plugin: 'com.android.asset-pack'

assetPack {
    packName = "gorsel_paket"
    dynamicDelivery {
        deliveryType = "install-time"
    }
}
EOG
grep -q "include ':gorsel_paket'" $A/settings.gradle || printf "\ninclude ':gorsel_paket'\n" >> $A/settings.gradle
grep -q '^android {' $A/app/build.gradle
sed -i '0,/^android {/s//android {\n    assetPacks = [":gorsel_paket"]/' $A/app/build.gradle
grep -q 'assetPacks = \[":gorsel_paket"\]' $A/app/build.gradle
echo "PAD: gorsel_paket kuruldu ($(du -sm "$DST" | cut -f1) MB)"
