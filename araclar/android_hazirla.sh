#!/usr/bin/env bash
# Android projesini kurar ve ayarlar (www hazirken, GNU sed ile). Hem Codemagic (android-aab) hem GitHub (android.yml) bunu calistirir.
# Ortam: ADMOB_APP_ID, PROJECT_BUILD_NUMBER
set -euo pipefail
sed --version >/dev/null 2>&1 || { echo "GNU sed gerekli"; exit 1; }
: "${ADMOB_APP_ID:?}" "${PROJECT_BUILD_NUMBER:?}"
rm -rf android
npx cap add android
npx cap sync android
sed -i 's/<activity/<activity android:screenOrientation="sensorLandscape"/' android/app/src/main/AndroidManifest.xml
# AdMob kimligi manifestte yoksa uygulama acilista kapanir
sed -i "s#</application>#<meta-data android:name=\"com.google.android.gms.ads.APPLICATION_ID\" android:value=\"$ADMOB_APP_ID\"/></application>#" android/app/src/main/AndroidManifest.xml
# oyunun simgesi (yoksa Capacitor varsayilani kalir)
cp -r araclar/android_simge/. android/app/src/main/res/
grep -q "@mipmap/ic_launcher_foreground" android/app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml || exit 1
# acilis ekrani duz siyah (Android 12+ sistem acilisinda zemin siyah)
find android/app/src/main/res -name splash.png -exec cp araclar/siyah.png {} \;
sed -i 's#<style name="AppTheme.NoActionBarLaunch" parent="Theme.SplashScreen">#&<item name="windowSplashScreenBackground">\#000000</item><item name="windowSplashScreenAnimatedIcon">@android:color/transparent</item>#' android/app/src/main/res/values/styles.xml
grep -q windowSplashScreenBackground android/app/src/main/res/values/styles.xml || exit 1
sed -i "s/versionCode [0-9]*/versionCode $PROJECT_BUILD_NUMBER/; s/versionName \"[^\"]*\"/versionName \"1.0\"/" android/app/build.gradle

# Play, 31 Agu 2026'dan beri yeni uygulama ve guncellemelerde targetSdk 36 ister; Capacitor 7 sablonu 35 kurar.
# Capacitor 8 sablonunun degerleri (compileSdk/targetSdk 36, AGP 8.13.0, Gradle 8.14.3) yalniz bu Android derlemesinde uygulanir;
# iOS hatti Capacitor 7'de kalir. Sablon degisirse sessizce gecmesin: her adim dogrulanir.
V=android/variables.gradle
sed -i -E "s/compileSdkVersion = [0-9]+/compileSdkVersion = 36/; s/targetSdkVersion = [0-9]+/targetSdkVersion = 36/" $V
grep -q "compileSdkVersion = 36" $V && grep -q "targetSdkVersion = 36" $V || exit 1
sed -i "s#com.android.tools.build:gradle:[0-9.]*#com.android.tools.build:gradle:8.13.0#" android/build.gradle
grep -q "gradle:8.13.0" android/build.gradle || exit 1
sed -i -E "s#gradle-[0-9.]+-(all|bin).zip#gradle-8.14.3-\1.zip#" android/gradle/wrapper/gradle-wrapper.properties
grep -q "gradle-8.14.3" android/gradle/wrapper/gradle-wrapper.properties || exit 1
# 16 KB: projede kendi yerel (NDK) kutuphanesi yok; AGP >= 8.5.1 ile .so dosyalari 16 KB hizali paketlenir. Asagida AAB'de dogrulanir.
M=android/app/src/main/AndroidManifest.xml
# Android 16 (hedef 36): buyuk ekranlarda yon kilidi yok sayilir; oyun kategorisi muaf, ayrica gecici muafiyet
sed -i 's#<application#<application android:appCategory="game"#' $M
sed -i 's#</application>#<property android:name="android.window.PROPERTY_COMPAT_ALLOW_RESTRICTED_RESIZABILITY" android:value="true"/></application>#' $M
grep -q 'appCategory="game"' $M && grep -q PROPERTY_COMPAT_ALLOW_RESTRICTED_RESIZABILITY $M || exit 1

# Tam ekran: durum ve gezinme cubuklari gizli (kenardan kaydirinca gecici gelir), kamera centigi bolgesi de oyunun (28 Ara: sanal
# telefonda solda beyaz serit, ustte gri cubuk goruldu). Oyun centik payini env(safe-area-inset-*) ile kendisi birakir.
J=$(find android/app/src/main/java -name MainActivity.java); [ -f "$J" ] || exit 1
cat > "$J" <<'G'
package com.dynastysiege;

import android.graphics.Color;
import android.os.Build;
import android.os.Bundle;
import android.view.WindowManager;
import androidx.core.view.WindowCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.core.view.WindowInsetsControllerCompat;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
    @Override
    public void onCreate(Bundle savedInstanceState) {
        registerPlugin(GoogleGiris.class);
        super.onCreate(savedInstanceState);
        getWindow().getDecorView().setBackgroundColor(Color.BLACK);
        if (Build.VERSION.SDK_INT >= 28) {
            WindowManager.LayoutParams p = getWindow().getAttributes();
            p.layoutInDisplayCutoutMode = Build.VERSION.SDK_INT >= 30 ? WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_ALWAYS : WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            getWindow().setAttributes(p);
        }
        tamEkran();
    }

    @Override
    public void onWindowFocusChanged(boolean odak) {
        super.onWindowFocusChanged(odak);
        if (odak) tamEkran();
    }

    private void tamEkran() {
        WindowCompat.setDecorFitsSystemWindows(getWindow(), false);
        WindowInsetsControllerCompat c = WindowCompat.getInsetsController(getWindow(), getWindow().getDecorView());
        c.setSystemBarsBehavior(WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
        c.hide(WindowInsetsCompat.Type.systemBars());
    }
}
G

# Google ile giris: Android'in kendi kimlik kitapligi (Credential Manager). Oyun GoogleGiris.giris({istemci}) cagirir, kimlik jetonu Firebase'e gider.
cat > "$(dirname "$J")/GoogleGiris.java" <<'G'
package com.dynastysiege;

import androidx.core.content.ContextCompat;
import androidx.credentials.Credential;
import androidx.credentials.CredentialManager;
import androidx.credentials.CredentialManagerCallback;
import androidx.credentials.GetCredentialRequest;
import androidx.credentials.GetCredentialResponse;
import androidx.credentials.exceptions.GetCredentialCancellationException;
import androidx.credentials.exceptions.GetCredentialException;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.google.android.libraries.identity.googleid.GetSignInWithGoogleOption;
import com.google.android.libraries.identity.googleid.GoogleIdTokenCredential;

@CapacitorPlugin(name = "GoogleGiris")
public class GoogleGiris extends Plugin {
    @PluginMethod
    public void giris(PluginCall c) {
        String istemci = c.getString("istemci");
        if (istemci == null || istemci.isEmpty()) { c.reject("istemci yok"); return; }
        GetCredentialRequest ist = new GetCredentialRequest.Builder()
            .addCredentialOption(new GetSignInWithGoogleOption.Builder(istemci).build())
            .build();
        CredentialManager.create(getContext()).getCredentialAsync(getActivity(), ist, null, ContextCompat.getMainExecutor(getContext()),
            new CredentialManagerCallback<GetCredentialResponse, GetCredentialException>() {
                @Override
                public void onResult(GetCredentialResponse r) {
                    try {
                        Credential k = r.getCredential();
                        if (!GoogleIdTokenCredential.TYPE_GOOGLE_ID_TOKEN_CREDENTIAL.equals(k.getType())) { c.reject("kimlik turu " + k.getType()); return; }
                        JSObject o = new JSObject();
                        o.put("jeton", GoogleIdTokenCredential.createFrom(k.getData()).getIdToken());
                        c.resolve(o);
                    } catch (Exception e) {
                        c.reject("kimlik okunamadi", e);
                    }
                }

                @Override
                public void onError(GetCredentialException e) {
                    if (e instanceof GetCredentialCancellationException) {
                        JSObject o = new JSObject();
                        o.put("iptal", true);
                        c.resolve(o);
                    } else c.reject(e.getType() + ": " + e.getMessage());
                }
            });
    }
}
G
sed -i '0,/^dependencies {/s//dependencies {\n    implementation "androidx.credentials:credentials:1.5.0"\n    implementation "androidx.credentials:credentials-play-services-auth:1.5.0"\n    implementation "com.google.android.libraries.identity.googleid:googleid:1.1.1"/' android/app/build.gradle
grep -q 'googleid:1.1.1' android/app/build.gradle || exit 1

# Buyuk dosyalar ana pakette kalamaz (Play siniri: ana paket 200 MB). Oyun gorselleri, videolar ve sesler kurulumla birlikte gelen
# varlik paketine (install-time asset pack) tasinir: telefonda ayni assets/public yolunda gorunur, oyun kodu degismez, ayrica indirme yoktur.
P=android/varliklar/src/main/assets/public
mkdir -p $P
for d in assets canli ses acilis; do [ -d android/app/src/main/assets/public/$d ] || { echo "eksik klasor: $d"; exit 1; }; mv android/app/src/main/assets/public/$d $P/; done
cat > android/varliklar/build.gradle <<'G'
apply plugin: 'com.android.asset-pack'
assetPack {
    packName = "varliklar"
    dynamicDelivery { deliveryType = "install-time" }
}
G
printf "\ninclude ':varliklar'\n" >> android/settings.gradle   # sablonun son satirinda satir sonu yok
sed -i '0,/^android {/s//android {\n    assetPacks = [":varliklar"]/' android/app/build.gradle
grep -q 'assetPacks = \[":varliklar"\]' android/app/build.gradle || exit 1
du -sh $P android/app/src/main/assets
