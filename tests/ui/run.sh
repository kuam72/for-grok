#!/usr/bin/env bash
# The interface checks: the app is started here with a stand-in model, and a real browser goes through it.
#
#   tests/ui/run.sh sizes        every section on 36 phone, fold, tablet and computer sizes; icons; accessibility;
#                                dark mode; the health, teaching, backup and update pages; the download page
#   tests/ui/run.sh click-desk   every button, link, switch and choice clicked once, computer size
#   tests/ui/run.sh click-phone  the same, phone size
#   tests/ui/run.sh all          everything
#
# Needs: python with fanyi's requirements, node, and in this folder `npm install` and `npx playwright install chromium`.
# CAP=0 clicks every row of every list instead of three of each kind (about half an hour a size).
set -u
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../.." && pwd)
what=${1:-all}
mkdir -p "$here/out"
cd "$here/out" || exit 1
unset HTTP_PROXY HTTPS_PROXY http_proxy https_proxy
export NO_PROXY=127.0.0.1,localhost LANG=C.UTF-8

echo '{}' > none.json
echo '{}' > recipes_mine.json          # dishes written on request are kept next to the settings: start with none
(cd "$root" && exec python3 tests/mock_llm.py 9911) > mock.log 2>&1 &
mock=$!
(cd "$root" && FANYI_CONFIG="$here/out/none.json" FANYI_BASE_URL=http://127.0.0.1:9911/v1 FANYI_MODEL=test-model FANYI_API_KEY=k \
  exec python3 -m fanyi ui --port 8765 --no-browser) > app.log 2>&1 &
app=$!
trap 'kill $mock $app 2>/dev/null' EXIT
for i in $(seq 1 40); do curl -s -o /dev/null --max-time 2 http://127.0.0.1:8765/ && break; sleep 0.5; done
curl -s --max-time 5 http://127.0.0.1:8765/ | grep -q '<title>fanyi' || { echo "the app did not start"; cat app.log; exit 1; }

fail=0
# check NAME 'text that must appear' [how many times] -- command...
check() {
  name=$1; want=$2; times=1
  if [ "$3" != "--" ]; then times=$3; shift; fi
  shift 3
  out=$("$@" 2>&1); code=$?
  echo "$out" | tail -n 8 | cut -c1-300
  seen=$(echo "$out" | grep -c -- "$want")
  if [ "$code" = 0 ] && [ "$seen" -ge "$times" ] && ! echo "$out" | grep -q '^FAIL' && ! echo "$out" | grep '^errors' | grep -qv '^errors \[\]$'; then
    echo "PASS    $name"
  else
    echo "FAILED  $name (exit $code, \"$want\" seen $seen of $times times)"; fail=1
  fi
  echo
}

if [ "$what" = sizes ] || [ "$what" = all ]; then
  check "phones, folds and tablets"   "有问题 0 个"            -- node "$here/screens.js"
  check "computer windows"            "有问题 0 个"            -- node "$here/desk.js"
  check "an icon on every button"     "没有图标的 0 个"        -- node "$here/buttons.js" check
  check "an icon on every choice"     "没有图标 0 ；通用圆点 0" 2 -- node "$here/chipstat.js"
  check "accessibility, light"        "0 类问题"               -- node "$here/a11y.js" light
  check "accessibility, dark"         "0 类问题"               -- node "$here/a11y.js" dark
  check "contrast in dark mode"       "对比度不足的文字： 0 种" 2 -- node "$here/dark.js"
  check "the health page"             "phone after reload"     -- node "$here/fit.js"
  check "a drawing for every exercise" "phone drawings ok"      -- node "$here/figures.js"
  check "foods left out of the menu"  "phone avoid kept after reload: 奶制品" -- node "$here/avoid.js"
  check "pictures and videos"         "phone no key"           -- node "$here/media.js"
  check "backup and restore"          "phone no-key backup"    -- node "$here/bk.js"
  check "update from inside the app"  "phone 8 success"        -- node "$here/upd2.js"
  check "the download page"           "download page ok"       -- node "$here/site.js"
  check "the download page on a mirror" "mirror case: ok"      -- node "$here/site.js"
  check "replies, rows of choices, banner" "polish ok"          -- node "$here/polish.js"
  check "recipes that follow the cook"  "recipes ok"           -- node "$here/recipes.js"
  check "lab show-me, record now, key links" "lab demo ok"      -- node "$here/labdemo.js"
  check "where the learner stands"    "learn overview ok"      -- node "$here/learnover.js"
  check "formula legends, product diagrams" "reference pictures ok" -- node "$here/refpics.js"
  check "listening: voice and pictures" "talk ok"              -- node "$here/talk.js"
  check "second audit: no key, back, timers, formulas" "audit2 ok" -- node "$here/audit2.js"
  check "training along with the voice" "train ok"            -- node "$here/train.js"
  check "the glasses check"           "glasses ok"             -- node "$here/glasses.js"
  check "the glasses as their own screen" "glasses screen ok"  -- node "$here/glassown.js"
  check "gestures: camera, hand tracker, hands steering" "hand ok" -- node "$here/hand.js"
  check "the real scene: photo, plan said step by step, each step checked" "plan ok" -- node "$here/plan.js"
  check "more to hear: lab, teacher, code" "talk more ok"     -- node "$here/talkmore.js"
fi
if [ "$what" = click-desk ] || [ "$what" = all ]; then
  check "every control clicked, computer" "0 个有情况" -- node "$here/clickall.js" desk
fi
if [ "$what" = click-phone ] || [ "$what" = all ]; then
  check "every control clicked, phone" "0 个有情况" -- node "$here/clickall.js" phone
fi
[ $fail = 0 ] && echo "ALL PASSED" || echo "SOMETHING FAILED"
exit $fail
