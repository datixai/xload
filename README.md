<p align="center"><img src="assets/xload.png" width="96" alt="Xload logo"></p>

# Xload

Xload is a fast, free and open source download manager for Windows 10 and 11, built for slow and unstable internet. It splits every file into many parts and downloads them at the same time over separate connections, keeps going when the line drops, and picks up exactly where it stopped after a pause, a crash or a restart.

**[Developed by Datix AI](https://datixai.com)**. No ads, no pop-ups, no tracking, no paid version.

![Progress window: 8 connections downloading their own parts at the same time](docs/screenshots/progress-window.png)

![Main window with live downloaded / total for every file](docs/screenshots/main-window.png)

## Features

| Area | What Xload does |
|---|---|
| Speed | Up to 32 connections per file, with dynamic segmentation: when one connection finishes, the biggest remaining part is split again so no connection sits idle |
| Live progress | Main list shows downloaded / total, progress, speed and time left for every file. Each download has its own progress window with a table of every connection (its part, downloaded amount, speed, status) and a colour map of the parts |
| Server limits | If a server allows fewer connections (HTTP 429), Xload drops to the number it allows and keeps going |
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
| Proper Windows app | Installs itself per user (no admin): Start menu and desktop shortcuts, entry in Settings > Apps with uninstall, tray icon with menu, Windows notifications, optional start with Windows |
| Extras | Login (HTTP auth), cookies, referer, proxy, custom user agent, import and export of link lists, segment map per download, single instance with command line links |

## Install and run

**Easy way:** download `Xload.exe` from the [Releases page](https://github.com/datixai/xload/releases) and double-click it. If Windows SmartScreen warns (the app is not signed with a paid certificate), click **More info**, then **Run anyway**. It asks to install itself for your user (no admin needed), then adds Xload to the Start menu, the desktop and Settings > Apps. Uninstall from Settings > Apps like any other app.

**From source** (Python 3.10 or newer):

```powershell
git clone https://github.com/datixai/xload.git
cd xload
python -m pip install -r requirements.txt
pythonw -m xload
```

### Build the .exe

Double-click `build.bat`. It creates `dist\Xload.exe` with the icon, version details and browser extension inside it.

### Add the browser extension

1. Open `chrome://extensions` (or `edge://extensions`).
2. Turn on **Developer mode**.
3. Click **Load unpacked** and choose the extension folder. After installing it is `%LOCALAPPDATA%\Programs\Xload\extension` (Options > Browser has buttons to open or copy this path).

While Xload is running, browser downloads go to Xload. When Xload is closed, the browser downloads normally. You can switch the takeover off in the extension popup.

### Command line

```powershell
pythonw -m xload https://example.com/file.zip
```

If Xload is already open, the link is passed to the open window.

## Safe for very large files (100 GB and more)

Xload is built so a big download never ends up silently damaged:

- **Power cuts and crashes:** written data is forced onto the disk every 2 seconds, and only that confirmed part is saved as progress. After a crash, Xload resumes from the last confirmed byte, so no empty gaps can hide in the file.
- **File changed on the server:** Xload remembers the file's version (ETag / Last-Modified) and asks the server for parts of that exact version only. If the file was replaced, it stops with a clear message instead of mixing old and new data.
- **Wrong data from the server:** every part's byte range and total size are checked before anything is written.
- **Disk:** free space is checked before starting, FAT32 drives (4 GB file limit) are refused for big files, a full disk pauses the download with a message, and huge files are created as sparse files so writing never stalls.
- **Finish check:** before the file gets its real name, Xload checks that every byte is covered by a finished part and that the size matches. With a checksum (SHA-256 or MD5), a file that does not match keeps its `.xload` name.
- **Internet down for a long time:** downloads that stopped because of the connection are retried automatically every minute.
- **Download list:** saved safely with a backup copy, so a crash while saving cannot lose your list.

Tip: for very large files, choose a download folder on a drive with enough free space (Options > General).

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
  install.py   per-user install, shortcuts, uninstall, start with Windows
extension/     Chrome and Edge extension (Manifest V3)
assets/        icons
```

## Tips for slow internet

- Use 8 to 16 connections per file. Some servers limit connections per user; if a server starts refusing, lower it.
- Use the scheduler for night packages: start at 02:00 and shut down when done.
- Set a speed limit while you browse, and remove it at night.

## Xload on every platform

| Platform | Repository | Download |
|---|---|---|
| Windows 10 and 11 | [datixai/xload](https://github.com/datixai/xload) | Xload.exe |
| macOS (Apple Silicon) | [datixai/xload-mac](https://github.com/datixai/xload-mac) | Xload-mac.dmg |
| Linux (Ubuntu, Debian, Mint, Fedora, Arch...) | [datixai/xload-linux](https://github.com/datixai/xload-linux) | .deb or .tar.gz |
| Android 10 and newer | [datixai/xload-android](https://github.com/datixai/xload-android) | Xload.apk |

All versions are free and open source (MIT licence): no ads, no pop-ups, no tracking, no paid version.

---

**[Developed by Datix AI](https://datixai.com)**. Free and open source under the [MIT licence](LICENSE).
