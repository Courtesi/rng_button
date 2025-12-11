@echo off
echo === Building EXE with PyInstaller ===
pyinstaller --onefile --windowed --icon=app.ico rng_button.py
pyinstaller --onefile --windowed --icon=app.ico .\rng_button.py

echo === Building Installer with Inno Setup ===
"C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss

echo === Running Installer ===
start "" "output/RNGButtonInstaller.exe"

echo === Build Complete! ===
pause