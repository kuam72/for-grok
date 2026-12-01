; Installer for Windows, built by the workflow with Inno Setup. Installs for the current user, no administrator rights needed.
#define AppVersion GetEnv("FANYI_VERSION")
#if AppVersion == ""
  #define AppVersion "0.0.0"
#endif

[Setup]
AppId={{6E0C3B5A-2F64-4C1B-9A0E-FA7A11D05001}
AppName=fanyi
AppVersion={#AppVersion}
AppVerName=fanyi {#AppVersion}
AppPublisher=fanyi
VersionInfoVersion={#AppVersion}
VersionInfoProductName=fanyi
VersionInfoDescription=fanyi 安装程序
DefaultDirName={localappdata}\Programs\fanyi
DefaultGroupName=fanyi
DisableProgramGroupPage=yes
DisableDirPage=yes
DisableReadyPage=yes
PrivilegesRequired=lowest
OutputDir=..\dist
OutputBaseFilename=fanyi-setup
SetupIconFile=fanyi.ico
UninstallDisplayIcon={app}\fanyi.exe
UninstallDisplayName=fanyi
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
CloseApplications=no

[Languages]
; Chinese: the translation that comes with the compiler when it has one (it then matches the compiler exactly),
; otherwise the copy kept next to this file.
#if FileExists(AddBackslash(CompilerPath) + "Languages\ChineseSimplified.isl")
Name: "zh"; MessagesFile: "compiler:Languages\ChineseSimplified.isl"
#else
Name: "zh"; MessagesFile: "ChineseSimplified.isl"
#endif

[Tasks]
Name: "desktopicon"; Description: "在桌面上放一个 fanyi 图标"

[Files]
Source: "..\dist\fanyi\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion

[Icons]
Name: "{autoprograms}\fanyi"; Filename: "{app}\fanyi.exe"
Name: "{autodesktop}\fanyi"; Filename: "{app}\fanyi.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\fanyi.exe"; Description: "现在打开 fanyi"; Flags: nowait postinstall skipifsilent
; "Update now" inside fanyi runs this installer silently with /relaunch=1: start fanyi again, the open window reconnects.
Filename: "{app}\fanyi.exe"; Parameters: "--background"; Flags: nowait; Check: Relaunch

[UninstallRun]
Filename: "{cmd}"; Parameters: "/C taskkill /IM fanyi.exe /F"; Flags: runhidden; RunOnceId: "StopFanyi"

[Code]
function Relaunch: Boolean;
begin
  Result := ExpandConstant('{param:relaunch|0}') = '1';
end;

// A copy left running in the background would keep its files locked: stop it before installing over it.
function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  Code: Integer;
begin
  Exec(ExpandConstant('{cmd}'), '/C taskkill /IM fanyi.exe /F', '', SW_HIDE, ewWaitUntilTerminated, Code);
  Sleep(600);
  Result := '';
end;
