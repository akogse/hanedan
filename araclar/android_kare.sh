#!/usr/bin/env bash
# Sanal telefonda kurulum + acilis ve ilk oyun kareleri + cokme kaydi (android.yml)
java -jar bt.jar install-apks --apks=t.apks || exit 1
adb shell settings put secure immersive_mode_confirmations confirmed; adb shell settings put global hide_error_dialogs 1
sleep 30   # sanal telefonun kendi ana ekrani yerlessin
adb logcat -c
kare() { adb exec-out screencap -p > cikti/$1.png; }
adb shell monkey -p com.dynastysiege -c android.intent.category.LAUNCHER 1
sleep 12; kare 01_acilis; sleep 48; kare 02_ana
# BASLA (2400x1080 ekranda), sonra hikaye / harita / savas: her 15 saniyede kare, arada ortaya dokunus
adb shell input tap 700 215; sleep 4   # sanal telefonun ana ekran uyarisi varsa kapanir
for i in 1 2; do adb shell input tap 1200 955; sleep 5; done; kare 03
for i in 04 05 06 07 08 09 10 11 12 13 14 15 16; do adb shell input tap 1200 620; sleep 1; adb shell input tap 1200 955; sleep 13; kare $i; done
adb shell pidof com.dynastysiege > cikti/surec.txt || echo "SUREC YOK" > cikti/surec.txt
adb shell dumpsys meminfo | grep -iE "dynastysiege|webview|Total RAM|Free RAM" | head -12 > cikti/bellek.txt
adb logcat -d > /tmp/tam.txt; grep -iE "FATAL|AndroidRuntime|CONSOLE|Capacitor" /tmp/tam.txt | tail -150 > cikti/kayit.txt
# uygulama arkaya gidip donunce
adb shell input keyevent HOME; sleep 5; adb shell monkey -p com.dynastysiege -c android.intent.category.LAUNCHER 1; sleep 10; kare 17_donus
# geri tusu
adb shell input keyevent BACK; sleep 4; kare 18_geri; adb shell pidof com.dynastysiege >> cikti/surec.txt || echo "geri: SUREC YOK" >> cikti/surec.txt
exit 0
