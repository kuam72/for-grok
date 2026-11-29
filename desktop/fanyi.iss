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
#if FileExists(AddBackslash(SourcePath) + "ChineseSimplified.isl")
Name: "zh"; MessagesFile: "ChineseSimplified.isl"
#else
Name: "en"; MessagesFile: "compiler:Default.isl"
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

[UninstallRun]
Filename: "{cmd}"; Parameters: "/C taskkill /IM fanyi.exe /F"; Flags: runhidden; RunOnceId: "StopFanyi"

[Code]
// A copy left running in the background would keep its files locked: stop it before installing over it.
function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  Code: Integer;
begin
  Exec(ExpandConstant('{cmd}'), '/C taskkill /IM fanyi.exe /F', '', SW_HIDE, ewWaitUntilTerminated, Code);
  Sleep(600);
  Result := '';
end;
