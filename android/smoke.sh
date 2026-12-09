#!/usr/bin/env bash
# Install the app on the emulator, start it, and record what is on screen.
set -u
sleep 20   # let the freshly booted system settle
# Test files go into the app's own folder on shared storage: a published (not debuggable) app has no other door.
inbox=/storage/emulated/0/Android/data/app.fanyi/files
give() {
  adb shell mkdir -p "$inbox" 2>/dev/null
  adb push "$1" "$inbox/$1" >/dev/null 2>&1 && adb shell ls "$inbox/$1" >/dev/null 2>&1 || echo "could not hand $1 to the app" >> smoke-events.txt
}
rm -f smoke-events.txt smoke-verdict.txt
# What someone who has the published app goes through: the new app is installed over it, and their data must survive.
if [ -f previous/fanyi.apk ] && adb install previous/fanyi.apk; then
  adb shell am start -W -n app.fanyi/.MainActivity
  for i in $(seq 1 12); do sleep 5; adb logcat -d -s fanyi:I | grep -q "page loaded" && break; done
  first=$(adb shell dumpsys package app.fanyi | grep -m1 firstInstallTime | tr -d '\r' | sed 's/^ *//')
  adb shell am force-stop app.fanyi
  out=$(adb install -r fanyi.apk 2>&1 | tr -d '\r' | tr '\n' ' ' | sed 's/Performing Streamed Install *//' | cut -c1-160)
  # Installed over it, not installed afresh: the first-install time is unchanged, so the app's data was not touched.
  now=$(adb shell dumpsys package app.fanyi | grep -m1 firstInstallTime | tr -d '\r' | sed 's/^ *//')
  kept=no; [ -n "$first" ] && [ "$first" = "$now" ] && kept=kept
  echo "upgrade over the published app: ${out}; data kept: ${kept}" >> smoke-events.txt
  case "$out" in Success*) ;; *) adb uninstall app.fanyi; adb install fanyi.apk ;; esac
else
  echo "upgrade over the published app: not tried (no published app to start from)" >> smoke-events.txt
  adb install -r fanyi.apk
fi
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
  give speech-test.webm
  adb shell am force-stop app.fanyi
  adb shell am start -W -n app.fanyi/.MainActivity --es selftest_speech "$inbox/speech-test.webm"
  for i in $(seq 1 30); do
    sleep 10
    if adb logcat -d -s fanyi:I | grep -q "selftest speech:"; then break; fi
    adb shell pidof app.fanyi >/dev/null || { echo "app died during speech test" >> smoke-events.txt; break; }
  done
fi
# Chat messages and spoken commands: give fanyi notification access, restart it in test mode, post a notification
# the way a chat app would, and let it listen to a recording that contains the start command.
adb shell cmd notification allow_listener app.fanyi/app.fanyi.NotifyListener
# The glasses check: a stand-in second screen, as AR glasses on the USB-C port would be, must show up in what the app reads.
adb shell settings put global overlay_display_devices 1920x1080/320
sleep 3
extras="--ez selftest_notify true --ez selftest_glasses true"
if [ -f wake-test.raw ]; then
  give wake-test.raw
  extras="$extras --es selftest_wake $inbox/wake-test.raw --es selftest_wake_start 'start translating' --es selftest_wake_stop 'stop translating'"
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
adb exec-out screencap -p > smoke-3-glasses.png        # the stand-in glasses screen shows on top of the phone
adb shell settings delete global overlay_display_devices
# The verdict the publishing step goes by: the app runs and its page came up.
if adb shell pidof app.fanyi >/dev/null && adb logcat -d -s fanyi:I | grep -q "page loaded"; then echo ok > smoke-verdict.txt; else echo failed > smoke-verdict.txt; fi
running=$(adb shell pidof app.fanyi || echo "app is NOT running")
# "Update now" inside the app: it fetches the package from a stand-in release page on the build machine (cut off once
# on purpose), checks it, and opens the system installer, whose "Update" button is then pressed here.
if [ -f desktop/fake_release.py ]; then
  python3 desktop/fake_release.py 9911 fanyi.apk --drop 1 --signer "${SIGNER:-}" > release-log.txt 2>&1 &
  rel=$!
  adb shell appops set app.fanyi REQUEST_INSTALL_PACKAGES allow
  before=$(adb shell dumpsys package app.fanyi | grep -m1 lastUpdateTime | tr -d '\r')
  adb shell am force-stop app.fanyi
  adb shell "am start -W -n app.fanyi/.MainActivity --es selftest_update http://10.0.2.2:9911"
  for i in $(seq 1 40); do sleep 5; adb logcat -d -s fanyi:I | grep -q "selftest update: \(installer=\|download=FAILED\)" && break; done
  pressed=no; after=$before
  for i in $(seq 1 12); do
    sleep 4
    after=$(adb shell dumpsys package app.fanyi | grep -m1 lastUpdateTime | tr -d '\r')
    [ "$after" != "$before" ] && break
    adb shell uiautomator dump /sdcard/ui.xml >/dev/null 2>&1 && adb pull /sdcard/ui.xml ui.xml >/dev/null 2>&1
    [ "$i" = 1 ] && adb exec-out screencap -p > smoke-3-update.png
    spot=$(python3 - <<'PY'
import re
try:
    xml = open("ui.xml", encoding="utf-8").read()
except OSError:
    xml = ""
for node in re.findall(r"<node [^>]*>", xml):
    text = re.search(r'text="([^"]*)"', node)
    box = re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', node)
    if text and box and text.group(1).strip().lower() in ("update", "install", "更新", "安装", "continue", "继续"):
        x1, y1, x2, y2 = map(int, box.groups())
        print((x1 + x2) // 2, (y1 + y2) // 2)
        break
PY
)
    if [ -n "$spot" ]; then adb shell input tap $spot; pressed=yes; fi
  done
  installed=no; [ "$after" != "$before" ] && installed=yes
  kill $rel 2>/dev/null
  {
    echo "--- update now inside the app (stand-in release page, download cut off once on purpose)"
    adb logcat -d -s fanyi:I | grep "selftest update:" | cut -c1-260 | tail -3
    echo "resumed downloads: $(grep -c ' 206 ' release-log.txt); system installer's button pressed: $pressed; installed by the system: $installed"
  } > smoke-update.txt
fi
adb logcat -d -v brief > logcat-full.txt
{
  echo "screen: $size, alive checks passed: $alive"
  cat smoke-events.txt 2>/dev/null
  echo "verdict: $(cat smoke-verdict.txt)"
  echo "--- process"
  echo "$running"
  echo "--- app log"
  grep -E "^./fanyi" logcat-full.txt | tail -20
  echo "--- offline speech (spoken: good morning everyone, the meeting will start at ten o clock)"
  grep -E "selftest speech:|fanyi selftest:" logcat-full.txt | cut -c1-400 | tail -6
  echo "--- chat message read from a notification (posted: Maria / Hola como estas)"
  grep -E "notification access is on|selftest notify:|message kept from" logcat-full.txt | cut -c1-240 | tail -4
  echo "--- glasses check (a stand-in second screen 1920x1080 was added)"
  grep -E "selftest glass|glass page loaded|glass screen failed" logcat-full.txt | cut -c1-600 | tail -5
  echo "--- spoken command (spoken: good morning, please start translating now, thank you)"
  grep -E "selftest wake:" logcat-full.txt | cut -c1-300 | tail -2
  cat smoke-update.txt 2>/dev/null
  echo "--- crashes"
  grep -E "FATAL EXCEPTION|AndroidRuntime" -A 14 logcat-full.txt | head -70
  echo "--- kills"
  grep -E "Killing .*app.fanyi|WIN DEATH.*app.fanyi" logcat-full.txt | cut -c1-240 | tail -5
  echo "--- python / webview console"
  grep -E "fanyi feature" logcat-full.txt | cut -c1-200
  grep -i -E "python.stderr|chromium.*CONSOLE" logcat-full.txt | cut -c1-300 | tail -15
} > smoke-log.txt
exit 0
