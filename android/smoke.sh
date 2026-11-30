#!/usr/bin/env bash
# Install the app on the emulator, start it, and record what is on screen.
set -u
sleep 20   # let the freshly booted system settle
adb install -r fanyi.apk
adb logcat -c
adb shell am start -W -n app.fanyi/.MainActivity
alive=0
for i in 1 2 3 4 5 6; do
  sleep 12
  if adb shell pidof app.fanyi >/dev/null; then alive=$((alive + 1)); else
    echo "check $i: not running, starting again" >> smoke-events.txt
    adb shell am start -W -n app.fanyi/.MainActivity
  fi
  if adb logcat -d -s fanyi:I | grep -q "page loaded"; then break; fi
done
adb exec-out screencap -p > smoke-1-start.png
# Tap the last item of the bottom menu (Settings) to prove the page is live.
size=$(adb shell wm size | tr -d '\r' | grep -o '[0-9]*x[0-9]*' | tail -1)
w=${size%x*}; h=${size#*x}
adb shell input tap $((w * 94 / 100)) $((h * 93 / 100))
sleep 6
adb exec-out screencap -p > smoke-2-settings.png
# Offline speech: restart the app with a test recording and wait for the recognised text.
if [ -f speech-test.webm ]; then
  adb push speech-test.webm /data/local/tmp/speech-test.webm
  adb shell run-as app.fanyi cp /data/local/tmp/speech-test.webm files/speech-test.webm
  adb shell am force-stop app.fanyi
  adb shell am start -W -n app.fanyi/.MainActivity --es selftest_speech /data/user/0/app.fanyi/files/speech-test.webm
  for i in $(seq 1 30); do
    sleep 10
    if adb logcat -d -s fanyi:I | grep -q "selftest speech:"; then break; fi
    adb shell pidof app.fanyi >/dev/null || { echo "app died during speech test" >> smoke-events.txt; break; }
  done
fi
# Chat messages and spoken commands: give fanyi notification access, restart it in test mode, post a notification
# the way a chat app would, and let it listen to a recording that contains the start command.
adb shell cmd notification allow_listener app.fanyi/app.fanyi.NotifyListener
extras="--ez selftest_notify true"
if [ -f wake-test.raw ]; then
  adb push wake-test.raw /data/local/tmp/wake-test.raw
  adb shell run-as app.fanyi cp /data/local/tmp/wake-test.raw files/wake-test.raw
  extras="$extras --es selftest_wake /data/user/0/app.fanyi/files/wake-test.raw --es selftest_wake_start 'start translating' --es selftest_wake_stop 'stop translating'"
fi
adb shell am force-stop app.fanyi
adb shell "am start -W -n app.fanyi/.MainActivity $extras"
for i in $(seq 1 12); do sleep 5; adb logcat -d -s fanyi:I | grep -q "selftest notify:" && break; done
adb shell "cmd notification post -t 'Maria' fanyitest 'Hola como estas'" || echo "could not post the test notification" >> smoke-events.txt
for i in $(seq 1 24); do
  sleep 5
  log=$(adb logcat -d -s fanyi:I)
  echo "$log" | grep -q "message kept from" && { [ ! -f wake-test.raw ] || echo "$log" | grep -q "selftest wake:"; } && break
done
adb logcat -d -v brief > logcat-full.txt
{
  echo "screen: $size, alive checks passed: $alive"
  cat smoke-events.txt 2>/dev/null
  echo "--- process"
  adb shell pidof app.fanyi || echo "app is NOT running"
  echo "--- app log"
  grep -E "^./fanyi" logcat-full.txt | tail -20
  echo "--- offline speech (spoken: good morning everyone, the meeting will start at ten o clock)"
  grep -E "selftest speech:|fanyi selftest:" logcat-full.txt | cut -c1-400 | tail -6
  echo "--- chat message read from a notification (posted: Maria / Hola como estas)"
  grep -E "notification access is on|selftest notify:|message kept from" logcat-full.txt | cut -c1-240 | tail -4
  echo "--- spoken command (spoken: good morning, please start translating now, thank you)"
  grep -E "selftest wake:" logcat-full.txt | cut -c1-300 | tail -2
  echo "--- crashes"
  grep -E "FATAL EXCEPTION|AndroidRuntime" -A 14 logcat-full.txt | head -70
  echo "--- kills"
  grep -E "Killing .*app.fanyi|WIN DEATH.*app.fanyi" logcat-full.txt | cut -c1-240 | tail -5
  echo "--- python / webview console"
  grep -E "fanyi feature" logcat-full.txt | cut -c1-200
  grep -i -E "python.stderr|chromium.*CONSOLE" logcat-full.txt | cut -c1-300 | tail -15
} > smoke-log.txt
exit 0
