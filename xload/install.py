"""Per-user install and uninstall for the packaged Xload.exe (no admin rights needed).

Installs to %LOCALAPPDATA%\\Programs\\Xload, adds Start menu and desktop shortcuts,
an entry in Settings > Apps > Installed apps, and optionally starts with Windows.
"""
import os
import shutil
import subprocess
import sys
import winreg
from pathlib import Path

from . import __version__

APP_ID = "DatixAI.Xload"
INSTALL_DIR = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "Programs" / "Xload"
INSTALLED_EXE = INSTALL_DIR / "Xload.exe"
UNINSTALL_KEY = r"Software\Microsoft\Windows\CurrentVersion\Uninstall\Xload"
RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def frozen():
    return getattr(sys, "frozen", False)


def resource(*parts):
    """Path to a file bundled with the app (inside the exe when frozen)."""
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent.parent))
    return base.joinpath(*parts)


def extension_dir():
    """Folder with the browser extension that the user loads in Chrome or Edge."""
    if frozen():
        here = Path(sys.executable).parent / "extension"
        if here.exists():
            return here
        return resource("extension")
    return Path(__file__).resolve().parent.parent / "extension"


def is_installed():
    return INSTALLED_EXE.exists()


def running_installed():
    return frozen() and Path(sys.executable).resolve() == INSTALLED_EXE.resolve()


def _shell_folder(name):
    ps = f"[Environment]::GetFolderPath('{name}')"
    out = subprocess.run(["powershell", "-NoProfile", "-Command", ps],
                         capture_output=True, text=True, creationflags=NO_WINDOW)
    return Path(out.stdout.strip())


def _shortcut(lnk: Path, target: Path, args=""):
    lnk.parent.mkdir(parents=True, exist_ok=True)
    ps = (
        "$s=(New-Object -ComObject WScript.Shell).CreateShortcut($env:XL_LNK);"
        "$s.TargetPath=$env:XL_TARGET;$s.Arguments=$env:XL_ARGS;"
        "$s.WorkingDirectory=(Split-Path $env:XL_TARGET);$s.IconLocation=$env:XL_TARGET+',0';"
        "$s.Description='Xload download manager. Developed by Datix AI';$s.Save()"
    )
    env = {**os.environ, "XL_LNK": str(lnk), "XL_TARGET": str(target), "XL_ARGS": args}
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], env=env, creationflags=NO_WINDOW,
                   check=True)


def shortcut_paths():
    return [_shell_folder("Programs") / "Xload.lnk", _shell_folder("Desktop") / "Xload.lnk"]


def install(desktop=True, autostart=False):
    """Copy the running exe into the install folder and register it. Returns the installed exe."""
    if not frozen():
        raise RuntimeError("Install works from the packaged Xload.exe only.")
    INSTALL_DIR.mkdir(parents=True, exist_ok=True)
    if Path(sys.executable).resolve() != INSTALLED_EXE.resolve():
        shutil.copy2(sys.executable, INSTALLED_EXE)
    ext_target = INSTALL_DIR / "extension"
    if ext_target.exists():
        shutil.rmtree(ext_target, ignore_errors=True)
    shutil.copytree(resource("extension"), ext_target)

    start_menu, desk = shortcut_paths()
    _shortcut(start_menu, INSTALLED_EXE)
    if desktop:
        _shortcut(desk, INSTALLED_EXE)

    size_kb = sum(f.stat().st_size for f in INSTALL_DIR.rglob("*") if f.is_file()) // 1024
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, UNINSTALL_KEY) as k:
        for name, value in {
            "DisplayName": "Xload",
            "DisplayVersion": __version__,
            "Publisher": "Datix AI",
            "DisplayIcon": f"{INSTALLED_EXE},0",
            "InstallLocation": str(INSTALL_DIR),
            "UninstallString": f'"{INSTALLED_EXE}" --uninstall',
            "URLInfoAbout": "https://github.com/datixai/xload",
        }.items():
            winreg.SetValueEx(k, name, 0, winreg.REG_SZ, value)
        winreg.SetValueEx(k, "NoModify", 0, winreg.REG_DWORD, 1)
        winreg.SetValueEx(k, "NoRepair", 0, winreg.REG_DWORD, 1)
        winreg.SetValueEx(k, "EstimatedSize", 0, winreg.REG_DWORD, size_kb)
    set_autostart(autostart)
    return INSTALLED_EXE


def set_autostart(on: bool):
    exe = INSTALLED_EXE if INSTALLED_EXE.exists() else Path(sys.executable)
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, RUN_KEY) as k:
        if on and frozen():
            winreg.SetValueEx(k, "Xload", 0, winreg.REG_SZ, f'"{exe}" --tray')
        else:
            try:
                winreg.DeleteValue(k, "Xload")
            except FileNotFoundError:
                pass


def autostart_enabled():
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY) as k:
            winreg.QueryValueEx(k, "Xload")
            return True
    except OSError:
        return False


def uninstall(remove_data=False):
    """Remove shortcuts and registry entries, then delete the install folder after Xload exits."""
    for lnk in shortcut_paths():
        try:
            lnk.unlink()
        except OSError:
            pass
    set_autostart(False)
    try:
        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, UNINSTALL_KEY)
    except OSError:
        pass
    targets = [str(INSTALL_DIR)]
    if remove_data:
        from .config import DATA_DIR
        targets.append(str(DATA_DIR))
    rm = " & ".join(f'rmdir /s /q "{t}"' for t in targets)
    # wait until this process has exited, then delete the folder(s)
    subprocess.Popen(f'cmd /c ping 127.0.0.1 -n 3 >nul & {rm}', shell=True, creationflags=NO_WINDOW,
                     cwd=os.environ.get("TEMP", "C:\\"))
