<p align="center"><img src="assets/xload.png" width="96" alt="Xload logo"></p>

# Xload

Xload is a fast, free download manager for Windows 11, built for slow and unstable internet. It splits every file into many parts and downloads them at the same time over separate connections, keeps going when the line drops, and picks up exactly where it stopped after a pause, a crash or a restart.

**Developed by Datix AI**

## Features

| Area | What Xload does |
|---|---|
| Speed | Up to 32 connections per file, with dynamic segmentation: when one connection finishes, the biggest remaining part is split again so no connection sits idle |
| Resume | Pause and resume any time. Progress is saved to disk, so downloads survive app crashes, power cuts and restarts |
| Broken links | Automatic retries with back-off when the connection drops. "Update address" replaces an expired link without losing progress |
| Queue | Download later, start or stop the queue, limit how many files run at once |
| Scheduler | Start the queue at a set time on chosen days, stop at a set time, then exit, sleep, hibernate or shut down the PC |
| Speed limiter | A total speed limit for all downloads plus a separate limit per file, so browsing stays usable |
| Browser capture | Extension for Chrome and Edge: "Download with Xload" on any link or media, and automatic takeover of normal browser downloads (with cookies and referer, so logged-in links work) |
| Clipboard watcher | Copy a link to a zip, exe, mp4, pdf and so on, and Xload offers to download it |
| Categories | Files are sorted into Video, Music, Programs, Documents, Compressed, Images and General folders |
| Batch download | Paste many links, or a pattern like `photo[001-150].jpg` or `part[a-f].rar` |
| Site grabber | Scan a web page and pick the files you want from every link on it |
| Video grabber | Download videos from pages using the free yt-dlp tool, if it is installed |
| Checksum | Check the finished file against an MD5 or SHA-256 hash |
| Extras | Login (HTTP auth), cookies, referer, proxy, custom user agent, import and export of link lists, segment map per download, single instance with command line links |

## Install and run

You need Python 3.10 or newer (Windows 11).

```powershell
git clone https://github.com/datixai/xload.git
cd xload
python -m pip install -r requirements.txt
pythonw -m xload
```

Or double-click `run.bat`.

### Build an .exe

Double-click `build.bat`. It creates `dist\Xload.exe` and copies the browser extension next to it.

### Add the browser extension

1. Open `chrome://extensions` (or `edge://extensions`).
2. Turn on **Developer mode**.
3. Click **Load unpacked** and choose the `extension` folder.

While Xload is running, browser downloads go to Xload. When Xload is closed, the browser downloads normally. You can switch the takeover off in the extension popup.

### Command line

```powershell
pythonw -m xload https://example.com/file.zip
```

If Xload is already open, the link is passed to the open window.

## How it works

1. Xload asks the server for the file size and whether it allows byte ranges (resume).
2. The file is divided into parts, one per connection, and space is reserved on disk.
3. Each connection downloads its own byte range and writes it straight into its place in a `.xload` file.
4. When a connection finishes early, Xload splits the largest unfinished part and starts a new connection on its second half.
5. Progress of every part is saved every few seconds. When all parts are complete, the checksum is checked (if given) and the file gets its real name.

Settings and the download list are kept in `%APPDATA%\Xload`.

## Project layout

```
xload/
  engine.py    multi-connection download engine, resume, retries, speed limiter
  manager.py   download list, queue, scheduler, after-queue actions
  server.py    local bridge (127.0.0.1 only) for the browser extension
  gui.py       Windows interface (tkinter)
  config.py    settings and file categories
extension/     Chrome and Edge extension (Manifest V3)
assets/        icons
```

## Tips for slow internet

- Use 8 to 16 connections per file. Some servers limit connections per user; if a server starts refusing, lower it.
- Use the scheduler for night packages: start at 02:00 and shut down when done.
- Set a speed limit while you browse, and remove it at night.

---

Developed by Datix AI
