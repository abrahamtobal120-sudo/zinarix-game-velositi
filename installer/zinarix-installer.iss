; Instalador de Windows de ZINARIX VELOCITY (Inno Setup 6).
; Basado en dist/installer.iss de Stunt Rally 3 (GPLv3).
; Se instala solo para el usuario actual: no pide permisos de administrador.
; Compilar:  ISCC.exe zinarix-installer.iss
; Entrada:   carpeta zinarix-run junto a este repositorio (juego + data + config, ya con el branding aplicado)

#define ZV_Path    AddBackslash(SourcePath) + "..\..\zinarix-run\"
#define Out_Path   AddBackslash(SourcePath) + "..\..\release-out\"

#define ZV_Name    "Zinarix Velocity"
#define ZV_Version "1.1.0"
#define ZV_Exe     "\bin\Release\ZinarixVelocity.exe"
#define ZV_Ed_Exe  "\bin\Release\SR-Editor3.exe"
#define ZV_Url     "https://github.com/abrahamtobal120-sudo/zinarix-game-velositi"

[Setup]
AppId={{8E3B6C1A-5D2F-4B7E-9A41-2C7F0D9E6B35}
AppName={#ZV_Name}
AppVersion={#ZV_Version}
AppVerName={#ZV_Name} {#ZV_Version}
AppPublisher={#ZV_Name}
AppPublisherURL={#ZV_Url}
AppSupportURL={#ZV_Url}/issues
AppUpdatesURL={#ZV_Url}/releases

PrivilegesRequired=lowest
DefaultDirName={localappdata}\Programs\{#ZV_Name}
DefaultGroupName={#ZV_Name}
DisableProgramGroupPage=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

LicenseFile={#ZV_Path}License.txt
InfoAfterFile={#ZV_Path}ZINARIX-LEEME.txt
SetupIconFile={#ZV_Path}data\gui\zinarix.ico
UninstallDisplayIcon={app}\data\gui\zinarix.ico
WizardStyle=modern

Compression=lzma2/normal
SolidCompression=yes
LZMANumBlockThreads=4

; GitHub limita cada archivo de un release a 2 GB: el instalador se parte en .bin de 1.9 GB
DiskSpanning=yes
SlicesPerDisk=1
DiskSliceSize=1900000000

OutputDir={#Out_Path}
OutputBaseFilename=ZinarixVelocity-{#ZV_Version}-instalador

[Languages]
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[InstallDelete]
; restos de la version 1.0 (al actualizar encima)
Type: files; Name: "{app}\bin\Release\StuntRally3.exe"
Type: files; Name: "{app}\bin\Release\StuntRally3 cfg.bat"
Type: files; Name: "{app}\bin\Release\SR-Translator.exe"
Type: files; Name: "{app}\Readme.md"
Type: filesandordirs; Name: "{app}\docs"

[Files]
Source: "{#ZV_Path}*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\{#ZV_Name}"; Filename: "{app}{#ZV_Exe}"; WorkingDir: "{app}\bin\Release"; IconFilename: "{app}\data\gui\zinarix.ico"
Name: "{group}\{#ZV_Name} - Editor de pistas"; Filename: "{app}{#ZV_Ed_Exe}"; WorkingDir: "{app}\bin\Release"
Name: "{group}\{#ZV_Name} - Licencias y creditos"; Filename: "{app}\ZINARIX-LEEME.txt"
Name: "{group}\{cm:UninstallProgram,{#ZV_Name}}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#ZV_Name}"; Filename: "{app}{#ZV_Exe}"; WorkingDir: "{app}\bin\Release"; IconFilename: "{app}\data\gui\zinarix.ico"; Tasks: desktopicon

[Run]
Filename: "{app}{#ZV_Exe}"; WorkingDir: "{app}\bin\Release"; Description: "{cm:LaunchProgram,{#ZV_Name}}"; Flags: nowait postinstall skipifsilent
