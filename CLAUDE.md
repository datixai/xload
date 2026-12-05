# Xload (Datix AI)

Context file for Claude on any PC. Read this first. Update "Status", "Next steps" and the "Progress log" at the end of every work session.

## What the project is
Xload is Datix AI's own download manager for Windows 11, with the main features of classic download managers (multi-connection segmented downloads, resume, queue, scheduler, speed limit, browser and clipboard capture, site grabber, batch download). Made because internet in AJK is slow and unstable. Own product, not a client project. Repo: github.com/datixai/xload.

## Status (2026-12-05)
- Done: engine (segments, dynamic splitting, resume, retries, limiter, checksum), manager (queue, scheduler, shutdown actions), local bridge on 127.0.0.1:9614, tkinter GUI with all dialogs, Chrome/Edge MV3 extension, icons, README, run.bat, build.bat.
- In progress: nothing.
- Waiting on: owner to try it daily and report problems.

## Key decisions
1. Python + tkinter so it runs with only `requests` installed; PyInstaller for the .exe (build.bat).
2. One `.xload` part file per download, written by seek, no merge step.
3. Browser bridge accepts POST only with header `X-Xload: 1` and JSON, bound to 127.0.0.1.
4. Video grabbing uses yt-dlp only if the user installs it (not bundled).

## Folder structure
```
xload/        Python package (engine, manager, server, gui, config)
extension/    browser extension (load unpacked)
assets/       icons
Xload.pyw     no-console launcher
run.bat, build.bat
```

## How to set up and run
- `python -m pip install -r requirements.txt` then `pythonw -m xload` (or run.bat).
- Build exe: build.bat -> dist\Xload.exe.
- Data: %APPDATA%\Xload (settings.json, downloads.json).

## Known problems / risks
- No system tray icon yet (closing the window exits after asking).
- Video grabber needs yt-dlp; formats that need merging (separate audio and video) are not supported, it uses single-file formats.
- HTTP login passwords given in the Add dialog are stored in plain text in %APPDATA%\Xload\downloads.json (so resume works after restart). Could move to Windows DPAPI later.
- Servers that do not allow ranges download over one connection and restart from zero on resume.

## Next steps
1. System tray icon and minimize to tray.
2. Release workflow that builds Xload.exe on GitHub Releases.
3. Optional: publish the extension to the Edge/Chrome stores.

## Rules for this project
- No em or en dashes anywhere.
- Keep this project's files only in this folder.
- Git: commit as the local identity, no Claude attribution, ask before every push.
- Keep the "Developed by Datix AI" credit in the app, README and extension.

## Progress log
- 2026-12-05: Project created. Full first version built and tested (10 MB file, 8 connections, pause and resume, checksum matched). Pushed to github.com/datixai/xload (private).
