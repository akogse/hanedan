#!/bin/sh
# N173-H: Play Asset Delivery. assets/ktx (GPU dokulari, ~464 MB) ayri bir install-time asset pack'e tasinir; temel modul 500 MB sinirinin cok altinda kalir.
# Install-time paket uygulamayla birlikte kurulur ve AssetManager'dan normal asset gibi okunur (Capacitor yerel sunucusu degismez).
# Kullanim: araclar/android_pad.sh   (kok dizinden; `npx cap sync android` SONRASI, Gradle'dan ONCE)
set -eu
A=android
SRC=$A/app/src/main/assets/public/assets/ktx
DST=$A/ktx_paket/src/main/assets/public/assets/ktx
test -d "$SRC"
mkdir -p "$(dirname "$DST")"
mv "$SRC" "$DST"
cat > $A/ktx_paket/build.gradle <<'EOG'
apply plugin: 'com.android.asset-pack'

assetPack {
    packName = "ktx_paket"
    dynamicDelivery {
        deliveryType = "install-time"
    }
}
EOG
grep -q "include ':ktx_paket'" $A/settings.gradle || printf "\ninclude ':ktx_paket'\n" >> $A/settings.gradle
grep -q '^android {' $A/app/build.gradle
sed -i '0,/^android {/s//android {\n    assetPacks = [":ktx_paket"]/' $A/app/build.gradle
grep -q 'assetPacks = \[":ktx_paket"\]' $A/app/build.gradle
echo "PAD: ktx_paket kuruldu ($(du -sm "$DST" | cut -f1) MB)"
