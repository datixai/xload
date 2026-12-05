@echo off
rem Builds a single Xload.exe in the dist folder (needs Python 3.10+).
cd /d "%~dp0"
python -m pip install -q -r requirements.txt pyinstaller
python -m PyInstaller --noconfirm --onefile --windowed --name Xload --icon assets\xload.ico ^
  --add-data "assets;assets" Xload.pyw
xcopy /e /i /y extension dist\extension >nul
echo.
echo Done: dist\Xload.exe  (keep the extension folder next to it)
