; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{744F9500-A2A2-5DCC-9B57-122BB3C8CA58}
AppName=LED Go Fish
AppVersion={#AppVersion}
AppVerName=LED Go Fish {#AppVersion}
DefaultDirName={autopf}\LED Go Fish
DefaultGroupName=LED Go Fish
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDGoFishSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDGoFish.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDGoFish\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Go Fish"; Filename: "{app}\LEDGoFish.exe"
Name: "{autodesktop}\LED Go Fish"; Filename: "{app}\LEDGoFish.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDGoFish.exe"; Description: "&Play LED Go Fish now"; Flags: nowait postinstall skipifsilent
