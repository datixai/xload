# Xload (Datix AI)

Context file for Claude on any PC. Read this first. Update "Status", "Next steps" and the "Progress log" at the end of every work session.

## What the project is
Xload is Datix AI's own download manager for Windows 11, with the main features of classic download managers (multi-connection segmented downloads, resume, queue, scheduler, speed limit, browser and clipboard capture, site grabber, batch download). Made for people on slow and unstable internet. Own product, not a client project, free and open source (MIT), public repo github.com/datixai/xload. Family: xload-mac, xload-linux, xload-android (separate repos). The xload/ Python package is shared: change it here first, run tests/smoke_test.py, then copy it to xload-mac and xload-linux.

## Status (2026-12-06)
- Done (06 Dec, later): large-file safety: fsync every 2 s and save only confirmed bytes, If-Range + ETag/Last-Modified checks, Content-Range checks, free space and FAT32 checks, sparse part files, gap/size check before rename, bad checksum keeps .xload, auto-retry network errors every minute, download list saved with fsync + .bak. All tested on a local server (crash mid-download, file changed, bad ranges, 50 TB, checksums).
- Done (06 Dec): Xload.exe build with icon, version info, bundled extension; self-install per user (Start menu, desktop, Settings > Apps, uninstall); tray icon with notifications; start with Windows option; live progress window with per-connection table; downloaded/total column; drop connections on HTTP 429; retry first connection; referer fallback on 403. Tested in Chrome 158 and Edge 158.
- Done (05 Dec): engine (segments, dynamic splitting, resume, retries, limiter, checksum), manager (queue, scheduler, shutdown actions), local bridge on 127.0.0.1:9614, tkinter GUI with all dialogs, Chrome/Edge MV3 extension, icons, README, run.bat, build.bat.
- In progress: nothing.
- Waiting on: daily use to find problems and report problems.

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
- Build exe: build.bat -> dist\Xload.exe (36 MB). Running it offers per-user install to %LOCALAPPDATA%\Programs\Xload. `Xload.exe --install`, `--uninstall`, `--tray`, `--portable` also work.
- Browser tests: puppeteer-core with pipe:true and enableExtensions loads the unpacked extension into Chrome/Edge in a temp profile (the --load-extension switch no longer works in Chrome).
- Data: %APPDATA%\Xload (settings.json, downloads.json).

## Known problems / risks
- Chrome 137+ does not allow loading an unpacked extension from the command line; users load it once from chrome://extensions (Load unpacked). Store publishing would remove this step.
- Browsers show pdf, mp3 and mp4 inside the tab instead of downloading them, so automatic capture does not see those; the right-click menu ('Download this media with Xload') covers them.
- Video grabber needs yt-dlp; formats that need merging (separate audio and video) are not supported, it uses single-file formats.
- HTTP login passwords given in the Add dialog are stored in plain text in %APPDATA%\Xload\downloads.json (so resume works after restart). Could move to Windows DPAPI later.
- Servers that do not allow ranges download over one connection and restart from zero on resume.

## Next steps
1. Release workflow that builds Xload.exe on GitHub Releases.
2. Optional: publish the extension to the Edge/Chrome stores.

## Rules for this project
- No em or en dashes anywhere.
- Keep this project's files only in this folder.
- Git: commit as the local identity, no Claude attribution, ask before every push.
- Keep the "Developed by Datix AI" credit in the app, README and extension, linked to https://datixai.com.
- Free and open source: no ads, no nag pop-ups, no tracking.

## Progress log
- 2026-12-05: Project created. Full first version built and tested (10 MB file, 8 connections, pause and resume, checksum matched). Pushed to github.com/datixai/xload (private).
- 2026-12-06: Made it a proper app (exe, self-installer, tray, version info). Tested browser capture in Chrome 158 and Edge 158 (exe, msi, 7z, dat caught automatically; right-click on links and playing media works). Added live progress window per download with per-connection table, downloaded/total column, HTTP 429 connection backoff, first-connection retries.
- 2026-12-06: Hardened for 100 GB+ downloads (see Status).
- 2026-12-06: Made the core cross-platform (osutil.py, install.py per OS), clickable Datix AI credit (datixai.com) in app, tray, About and extension, Firefox support in the extension, completion pop-up off by default, MIT licence, smoke test and GitHub Actions build with releases. Created xload-mac, xload-linux and xload-android repos.
- 2026-12-06: v1.1.0 released. Privacy pass: removed location, PC and local folder notes from this file; no keys, tokens or user paths in the repo.
- 2026-12-06: Security audit (docs/security in datixai/xload). Fixed local bridge Host check (DNS rebinding) and file name cleaning (path traversal). Next: release v1.1.1.
