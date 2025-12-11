[Setup]
AppName=RNG Button
AppVersion=1.0
DefaultDirName={pf}\rng_button
DefaultGroupName=RNG Button
OutputDir=output
OutputBaseFilename=RNGButtonInstaller
Compression=lzma
SolidCompression=yes

[Files]
Source: "dist\rng_button.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\RNG Button"; Filename: "{app}\rng_button.exe"
Name: "{commondesktop}\RNG Button"; Filename: "{app}\rng_button.exe"
