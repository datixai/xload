@echo off
rem Builds dist\Xload.exe (needs Python 3.10+). The exe installs itself on first run.
cd /d "%~dp0"
python -m pip install -q -r requirements.txt pyinstaller
python -m PyInstaller --noconfirm --clean --onefile --windowed --name Xload ^
  --icon assets\xload.ico --version-file version_info.txt ^
  --add-data "assets;assets" --add-data "extension;extension" ^
  --hidden-import pystray._win32 Xload.pyw
echo.
echo Done: dist\Xload.exe
