# iPhone over USB: manage, back up and inspect (an "iTunes-like" toolkit)

For the owner and agents. Start from `routing/topics/iphone-usb-management-and-backup.md`. Every tool named here is in `catalog/tools.json` (category "Mobile & Device Management"). Facts come from the projects' own docs and Apple Support pages, checked in December 2026; nothing here was run on a real device, so test on your own spare or backed-up phone first.

## Short answer
Yes, open-source tools exist, they work without a jailbreak, and they run on Windows, macOS and Linux. Two projects cover almost everything iTunes did and more:
- **libimobiledevice** (C library plus command-line tools, since 2007) and its satellites: `idevicepair`, `idevicebackup2`, `ideviceinstaller`, `idevicecrashreport`, `idevicediagnostics`, `ideviceimagemounter`, `idevicerestore`, `irecovery`, `ifuse`, and the `usbmuxd` daemon.
- **pymobiledevice3** (pure Python, GPL-3.0-or-later): a single `pymobiledevice3` command and Python API, often described as "adb for iOS". It is the easiest one to script and to put behind an agent.

Nothing open-source is a polished iTunes clone with a full GUI. The nearest GUIs are `iDescriptor` (new, check maturity), and commercial apps such as iMazing or 3uTools (closed source, not in the catalog). The practical route is to script the CLI tools, or build your own small app on top of the pymobiledevice3 Python API.

## How deep can you go?
| Level | What you can do | Needs |
|---|---|---|
| 1. Pair and read info | Device name, model, iOS version, battery, storage, installed apps | USB cable, Trust prompt, passcode |
| 2. Backup and restore | Full iTunes-format backup (settings, app data, messages, contacts, Camera Roll, and with encryption also saved passwords, Wi-Fi, Health, history) and restore | Device passcode for backups made outside iCloud; encryption password you must keep |
| 3. Apps and files | List, install, remove apps (IPAs must be validly signed); `ifuse` mounts the media folder (DCIM) and each app's file-sharing folder | Trust; no jailbreak |
| 4. Diagnostics | Live syslog, crash reports, sysdiagnose, screenshots, packet capture, process list, Safari and WebView debugging, location simulation | Developer services; on iOS 17+ through a tunnel that pymobiledevice3 builds with no root (iOS 17.4+; older 17.x on Windows and Linux needs an admin tunnel) |
| 5. Firmware | Update or restore firmware from DFU or recovery (`idevicerestore`, pymobiledevice3), save blobs | Only Apple-signed versions; erases the device; downgrades are blocked on A12 and newer chips |
| 6. Root filesystem, other apps' private data | Browse all files, run code as root | **A jailbreak** (for example palera1n for A8 to A11 on iOS 15 and later). It is device-specific, weakens security and is not available for current iPhones. Not part of the normal toolkit |

Stock iOS blocks other apps' private containers, the keychain contents outside an encrypted backup, and the passcode and biometric data. Encrypted backups never include Face ID, Touch ID or passcode data. The honest limit: without a jailbreak you get what Apple exposes through lockdown services, backups and developer services; that is a lot, but it is not "everything".

## Prerequisites by platform
- **Windows:** install iTunes from apple.com (not the Microsoft Store "Apple Devices" app if you want Wi-Fi discovery with pymobiledevice3). It supplies the Apple Mobile Device Service the tools talk to; you do not need to open iTunes. Then `uv tool install pymobiledevice3`.
- **macOS:** usbmuxd is built in. `brew install libimobiledevice` and `uv tool install pymobiledevice3`.
- **Linux:** `usbmuxd` (or `usbmuxd2`), `libimobiledevice-utils`, `ifuse`; `sudo systemctl enable --now usbmuxd`.
- **Every platform:** unlock the phone, plug in the cable, tap **Trust This Computer**, enter the passcode. Pairing happens on the first command.

## Core recipes
```
pymobiledevice3 usbmux list                      # find the device
pymobiledevice3 apps list                        # pair on first use, list apps
pymobiledevice3 backup2 encryption on 'PASSWORD' # turn on encrypted backups (keep the password safe)
pymobiledevice3 backup2 backup --full ./backups  # new folder per run; output goes into a UDID subfolder
pymobiledevice3 syslog live                      # live log
pymobiledevice3 developer dvt screenshot s.png   # screenshot (iOS 17+ tunnel is automatic)
idevicepair pair && idevicepair validate         # libimobiledevice equivalent of pairing
idevicebackup2 backup --full ./backups
```
Passwords on a command line can land in shell history; prefer prompts where the tool offers them.

## Backups: what to know
- A backup made on a computer is separate from iCloud and is not encrypted by default. **Encrypt local backup** adds saved passwords, Wi-Fi settings, website history, Health data and call history, and Apple says the password cannot be recovered.
- Apple requires the device passcode when a backup is made outside iCloud, so a fully unattended backup of a locked phone is not possible.
- Wi-Fi backups can be set up after a first USB pairing (`idevicepair wifi on`, usbmuxd2) for a headless backup box.
- To read a backup: `mvt-ios decrypt-backup`, `iphone_backup_decrypt`, `iOSbackup`, `iLEAPP` (reports), `ios_backup_extractor` (photos and videos). Treat decrypted backups as highly sensitive data and keep them out of repos and chat.
- Backup folders: Windows `%USERPROFILE%\Apple\MobileSync\` or `%APPDATA%\Apple Computer\MobileSync\`; macOS `~/Library/Application Support/MobileSync/`.
- Apple's own routes are in the catalog: Finder, Apple Devices app and iTunes pages, plus the encrypted-backup explainer.

## Sideloading and app work (own devices)
`AltStore`, `SideStore`, `impactor`, `iloader` install apps signed with your Apple ID. A free account means apps expire after about 7 days and must be refreshed. `xtool` builds iOS apps with SwiftPM on Windows and Linux; signing still needs an Apple Developer account. `ipatool` downloads IPAs of apps you own. Respect app licences; sideloading pirated apps is not covered here.

## Automation and agents
- `go-ios` (one Go binary), `tidevice`, `meta/idb`, `appium` with `WebDriverAgent`, and `ios-deploy` automate installs, launches and UI tests.
- MCP servers for an iPhone: `Lakr233/iphone-mcp` (Appium), `leeguooooo/iphone-use`, `huangzheng2016/ios-icon-mcp`. They drive the phone, so give an agent only a test device or a read-only role.
- A sensible agent design: a thin wrapper script around pymobiledevice3 that allows a short list of commands (`usbmux list`, `apps list`, `backup2 backup`, `syslog live` with a timeout) and blocks restore, erase, install and profile commands unless the owner approves.

## Safety, privacy and legal
- Use these tools only on devices you own or are authorised to examine. Do not bypass activation lock, MDM or passcodes; the catalog deliberately excludes bypass kits.
- A backup holds messages, photos, location history, health data and tokens. Encrypt it, store it offline, never commit it, never paste it into a hosted AI.
- `idevicerestore`, `futurerestore` and erase commands wipe the device. Back up first, sign out of Apple ID and Find My where required.
- Jailbreaking lowers security, can brick the device and may void support. It is optional and device-specific.
- Check licences: pymobiledevice3 is GPL-3.0-or-later; MVT has its own licence terms; the libimobiledevice libraries are LGPL.
- Location spoofing is for testing your own apps; many apps and games forbid it.

## Build your own "iTunes" (ideas)
1. **Minimal:** a Python script over pymobiledevice3 with menus for info, apps, backup, screenshots, syslog and crash reports.
2. **Desktop app:** a GUI (Tauri, Electron or Qt) that shells out to pymobiledevice3 or go-ios; iDescriptor shows the idea in Rust.
3. **Backup appliance:** a small Linux box with usbmuxd2, `idevicebackup2` on a schedule, encrypted storage and notifications.
4. **Security check:** backup, decrypt, run `mvt-ios check-backup` with current indicators, review the JSON.

## Agent hand-off prompt
```
Read https://tools-skills.vercel.app/ROUTER.md, then routing/topics/iphone-usb-management-and-backup.md and workflows/iphone-usb-management-and-backup.md in https://github.com/SacredRebel/Tools-skills. Goal: an iTunes-like toolkit for my own iPhone over USB on [Windows/macOS/Linux]: info, encrypted backup, restore, apps, files, logs and screenshots. Give me a TOOL PLAN: prerequisites, the exact first commands, what is possible without a jailbreak versus with one, a backup and restore test on a spare device, and a safe command allow-list if an agent will run it. Include a "Considered and rejected" line. Do not run anything that erases, restores, installs profiles or changes the phone, and never read or upload backup contents, without my approval.
```
