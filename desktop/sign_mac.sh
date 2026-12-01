#!/usr/bin/env bash
# Signs the Mac app and its disk image with the owner's Apple Developer ID, when one has been given to the build.
#
#   desktop/sign_mac.sh app dist/fanyi.app      sign the app
#   desktop/sign_mac.sh dmg fanyi-mac.dmg       sign the disk image, have Apple notarize it, attach the ticket
#
# From repository secrets:
#   MAC_CERT_P12, MAC_CERT_PASSWORD   the "Developer ID Application" certificate (.p12, base64-encoded) and its password
#   MAC_SIGN_IDENTITY                 its name, e.g. "Developer ID Application: Your Name (TEAMID)"
#   APPLE_ID, APPLE_TEAM_ID, APPLE_APP_PASSWORD   for notarization (an app-specific password)
# Without a certificate the app gets the same ad hoc signature as before, and macOS asks "仍要打开" once.
# This path has not been run with a real certificate: no Apple Developer account was available when it was written.
set -euo pipefail
what=$1; target=$2
here=$(cd "$(dirname "$0")" && pwd)

if [ -z "${MAC_CERT_P12:-}" ] || [ -z "${MAC_SIGN_IDENTITY:-}" ]; then
  if [ "$what" = app ]; then
    codesign --force --deep -s - "$target"
    echo "signed ad hoc: no Developer ID certificate has been given to the build"
  else
    echo "not notarized: no Developer ID certificate has been given to the build"
  fi
  exit 0
fi

chain="$RUNNER_TEMP/fanyi-sign.keychain-db"
if [ ! -f "$chain" ]; then                      # a keychain of its own, which goes away with the build machine
  pass=$(uuidgen)
  echo "$MAC_CERT_P12" | base64 --decode > "$RUNNER_TEMP/cert.p12"
  security create-keychain -p "$pass" "$chain"
  security set-keychain-settings -lut 3600 "$chain"
  security unlock-keychain -p "$pass" "$chain"
  security import "$RUNNER_TEMP/cert.p12" -k "$chain" -P "${MAC_CERT_PASSWORD:-}" -T /usr/bin/codesign
  security set-key-partition-list -S apple-tool:,apple: -s -k "$pass" "$chain" >/dev/null
  security list-keychains -d user -s "$chain" $(security list-keychains -d user | tr -d '"')
  rm -f "$RUNNER_TEMP/cert.p12"
fi

if [ "$what" = app ]; then
  # the hardened runtime is required for notarization; the entitlements let the bundled Python run under it
  codesign --force --deep --options runtime --timestamp --entitlements "$here/entitlements.plist" -s "$MAC_SIGN_IDENTITY" "$target"
  codesign --verify --deep --strict "$target"
  echo "signed with: $MAC_SIGN_IDENTITY"
else
  codesign --force --timestamp -s "$MAC_SIGN_IDENTITY" "$target"
  if [ -n "${APPLE_ID:-}" ] && [ -n "${APPLE_TEAM_ID:-}" ] && [ -n "${APPLE_APP_PASSWORD:-}" ]; then
    xcrun notarytool submit "$target" --apple-id "$APPLE_ID" --team-id "$APPLE_TEAM_ID" --password "$APPLE_APP_PASSWORD" --wait
    xcrun stapler staple "$target"
    echo "notarized and stapled: $target"
  else
    echo "signed but not notarized: APPLE_ID, APPLE_TEAM_ID and APPLE_APP_PASSWORD are not all set"
  fi
fi
