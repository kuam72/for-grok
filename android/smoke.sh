#!/usr/bin/env bash
# Install the app on the emulator, start it, and record what is on screen.
set -u
adb install -r fanyi.apk
adb logcat -c
adb shell am start -W -n app.fanyi/.MainActivity
sleep 45
adb exec-out screencap -p > smoke-1-start.png
# Tap the last item of the bottom menu (Settings) to prove the page is live.
size=$(adb shell wm size | tr -d '\r' | grep -o '[0-9]*x[0-9]*' | tail -1)
w=${size%x*}; h=${size#*x}
adb shell input tap $((w * 94 / 100)) $((h * 93 / 100))
sleep 6
adb exec-out screencap -p > smoke-2-settings.png
adb logcat -d -v brief > logcat-full.txt
{
  echo "screen: $size"
  echo "--- process"
  adb shell pidof app.fanyi || echo "app is NOT running"
  echo "--- crashes"
  grep -E "FATAL EXCEPTION|AndroidRuntime" -A 12 logcat-full.txt | head -60 || true
  echo "--- python / webview"
  grep -i -E "python|chaquo|fanyi|chromium.*(error|console)" logcat-full.txt | tail -40 || true
} > smoke-log.txt
exit 0
