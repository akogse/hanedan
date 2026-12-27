#!/usr/bin/env bash
# Sanal telefonda kurulum + acilis kareleri + cokme kaydi (android.yml)
java -jar bt.jar install-apks --apks=t.apks || exit 1
adb logcat -c
adb shell monkey -p com.dynastysiege -c android.intent.category.LAUNCHER 1
for i in 10 30 60 100 150; do sleep $(( i - ${o:-0} )); o=$i; adb exec-out screencap -p > cikti/kare_$i.png; done
adb shell pidof com.dynastysiege > cikti/surec.txt || echo "SUREC YOK" > cikti/surec.txt
adb logcat -d | grep -iE "FATAL|AndroidRuntime|Capacitor|chromium|dynastysiege" | tail -200 > cikti/kayit.txt
adb shell dumpsys meminfo com.dynastysiege | head -40 > cikti/bellek.txt
exit 0
