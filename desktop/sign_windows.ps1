# Signs Windows programs with the owner's code-signing certificate, when one has been given to the build.
#
#   pwsh desktop/sign_windows.ps1 FILE [FILE ...]
#
# The certificate comes from two repository secrets:
#   WINDOWS_CERT_PFX       the certificate file (.pfx), base64-encoded
#   WINDOWS_CERT_PASSWORD  its password
# Without them nothing is signed and the build goes on as before (Windows then asks "更多信息 → 仍要运行" once).
# This path has not been run with a real certificate: no certificate was available when it was written.
param([Parameter(ValueFromRemainingArguments = $true)][string[]]$Files)
$ErrorActionPreference = "Stop"
if (-not $env:WINDOWS_CERT_PFX) {
    "not signed: no certificate has been given to the build (" + ($Files -join ", ") + ")"
    exit 0
}
$tool = Get-ChildItem "${env:ProgramFiles(x86)}\Windows Kits\10\bin\*\x64\signtool.exe" -ErrorAction SilentlyContinue | Sort-Object FullName | Select-Object -Last 1
if (-not $tool) { throw "signtool.exe was not found on this machine" }
$pfx = Join-Path $env:RUNNER_TEMP "fanyi-sign.pfx"
try {
    [IO.File]::WriteAllBytes($pfx, [Convert]::FromBase64String($env:WINDOWS_CERT_PFX))
    foreach ($f in $Files) {
        if (-not (Test-Path $f)) { throw "nothing to sign at $f" }
        # SHA-256, with a timestamp so that the signature stays valid after the certificate expires
        & $tool.FullName sign /f $pfx /p $env:WINDOWS_CERT_PASSWORD /fd SHA256 /tr http://timestamp.digicert.com /td SHA256 /d fanyi $f
        if ($LASTEXITCODE -ne 0) { throw "signing $f failed" }
        & $tool.FullName verify /pa $f
        if ($LASTEXITCODE -ne 0) { throw "the signature of $f does not verify" }
        "signed: $f"
    }
}
finally {
    Remove-Item $pfx -Force -ErrorAction SilentlyContinue
}
