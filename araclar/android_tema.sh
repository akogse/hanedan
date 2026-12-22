#!/bin/sh
# N173-H: kenardan kenara (hedef 36) + Capacitor "force" kenar boslugu: WebView cubuklarin disinda kalir, arkasi pencere zeminidir.
# Sablon zemini beyaz birakiyor (emulator goruntusunde sol seritte beyaz bant); oyunun siyah cercevesi icin zemin ve cubuk renkleri siyah olur.
set -eu
S=android/app/src/main/res/values/styles.xml
grep -q '<style name="AppTheme.NoActionBar"' $S
sed -i 's#<style name="AppTheme.NoActionBar" parent="\([^"]*\)">#&<item name="android:windowBackground">@android:color/black</item><item name="android:statusBarColor">@android:color/black</item><item name="android:navigationBarColor">@android:color/black</item>#' $S
grep -q 'android:windowBackground">@android:color/black' $S
echo "tema: pencere zemini siyah"
