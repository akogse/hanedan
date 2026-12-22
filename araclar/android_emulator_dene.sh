#!/bin/bash
# N173-H: AAB'yi (imzasiz) bundletool ile bu emulatore kurar, acar, ekran goruntusu ve logcat ozeti alir. Actions'ta emulator-runner icinden calisir.
# Imza: yalniz bu test icin AGP'nin standart (herkesce bilinen) debug anahtari kullanilir; yayin anahtari degildir.
set -u
AAB=$(ls android/app/build/outputs/bundle/release/*.aab | head -1)
BT=/tmp/bundletool.jar
R=/tmp/rapor; mkdir -p $R
# AGP'nin olusturdugu standart debug anahtari yoksa ayni standart degerlerle (herkesce bilinen: androiddebugkey/android) olusturulur; yayin anahtari DEGILDIR
mkdir -p $HOME/.android
[ -f $HOME/.android/debug.keystore ] || keytool -genkeypair -keystore $HOME/.android/debug.keystore -storepass android -alias androiddebugkey -keypass android -dname "CN=Android Debug,O=Android,C=US" -keyalg RSA -keysize 2048 -validity 10000 >/dev/null 2>&1
{
  echo "# Emulator denemesi"
  adb shell getprop ro.build.version.sdk; adb shell wm size; adb shell getprop ro.product.cpu.abi
  java -jar $BT build-apks --bundle=$AAB --output=/tmp/s.apks --connected-device --ks=$HOME/.android/debug.keystore --ks-pass=pass:android --ks-key-alias=androiddebugkey --key-pass=pass:android 2>&1 | head -6
  unzip -l /tmp/s.apks | tail -12
  java -jar $BT install-apks --apks=/tmp/s.apks 2>&1 | head -6
  echo "--- pm path (gorsel_paket bolunmesi gorunmeli)"; adb shell pm path com.dynastysiege
  adb logcat -c
  adb shell input keyevent KEYCODE_WAKEUP; adb shell input keyevent KEYCODE_HOME; sleep 20
  adb shell am start -n com.dynastysiege/.MainActivity
  sleep 75
  adb exec-out screencap -p > $R/emu_1_acilis.png
  adb shell dumpsys window | grep -E "mCurrentFocus|mFocusedApp" | head -2
  # dokunuslar: START (1240,905) ardindan konusma/ilerletme dokunuslari; ilk savasta KTX2 dokulari gorunmeli
  adb shell input tap 1240 905; sleep 10
  adb exec-out screencap -p > $R/emu_2_baslat.png
  for k in 1 2 3 4 5 6 7 8; do adb shell input tap 1170 540; sleep 5; done
  adb exec-out screencap -p > $R/emu_3_ilerle.png
  for k in 1 2 3 4 5 6 7 8; do adb shell input tap 1170 540; sleep 5; done; sleep 30
  adb exec-out screencap -p > $R/emu_4_sonra.png
  echo "--- uygulama canli mi"; adb shell pidof com.dynastysiege || echo "SUREC YOK (cokmus olabilir)"
  adb logcat -d > $R/emu_logcat_tam.txt
  echo "--- logcat: asset acilamadi / FATAL / console hatalari"
  grep -E "Unable to open asset|FATAL EXCEPTION|AndroidRuntime|Capacitor/Console.*(rror|404)|ktx|Failed to load" $R/emu_logcat_tam.txt | head -40
  echo "satir sayisi: $(wc -l < $R/emu_logcat_tam.txt)"
} > $R/emulator.md 2>&1
tail -c 300000 $R/emu_logcat_tam.txt > $R/emu_logcat.txt; rm -f $R/emu_logcat_tam.txt
cat $R/emulator.md
