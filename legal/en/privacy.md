<!-- v:2026-12-13b -->

# Privacy Policy

This tool is a pure front-end page. There is no account system, no registration, and no collection of phone numbers, email addresses, identity documents or any personal identity information. All features run inside your browser. The site has no server and no user database.

This page explains what data stays on your device, which requests leave it, how to remove the data, and how interface language and backups are handled.

## 1. Data stored on your device

| Category | Location | Purpose | How to remove |
|---|---|---|---|
| Preferences | localStorage, keys starting with `tvbox_` | Theme, interface language, player defaults, enabled sources and availability results, ad-detection config and threshold, speech-model choice, subtitle style, CORS proxy mode, collapsed state of model sections, preload switch | Clear each item in Settings, or clear site data |
| Douban title discovery | Douban (rexxar in-theatres endpoint), Douban CORS proxy | Pagination only; the proxy adds the target-site Referer automatically | Your IP and the requested address visible to Douban and the proxy; no identity data |
| Terms acceptance | localStorage, key `tvbox_legal_agree` | Records the accepted version date and time so you are not asked on every visit; contains no identity information | Clear site data |
| Favorites and viewing records | Browser database (IndexedDB) | Home page, resume playback, all favorites, playback position | Clear in Settings, or clear site data |
| Avatar and nickname | Browser database (IndexedDB) | Display name and avatar in Watch Together; generated automatically by default | Change in Settings, or clear site data |
| Watch Together messages | Browser database (IndexedDB) | Keeps chat records visible on this device | Clear site data |
| Subtitles and subtitle style | localStorage | Subtitle content you imported and its display style | Clear in player or Settings |
| Model files | Browser cache (Cache Storage, cache name `tvbox-adm` and speech-recognition caches) | Ad-detection and speech-recognition models; downloaded once and reused offline | Delete the model cache in Settings, or clear site data |
| Backup file | A file you export yourself | Migration to another device | Keep or delete it yourself |

None of this has a server-side copy. Clearing browser site data or uninstalling the web app deletes local data; there is no cloud copy to restore. Backup files you export are not held by this tool.

## 2. What a backup contains

An exported backup contains all migratable settings and data by default: preferences, interface language, source list and switches, source availability results, favorites, viewing history, search history, ad-detection config and threshold, speech-model choice, subtitle style and imported subtitles, player settings, playback positions, Watch Together profile and switches, and the accepted terms version.

Only these are excluded: the home-feed cache, temporary download segments, and model weight files themselves. The first can be regenerated; the latter two are large and can be fetched again.

Backups are encrypted with AES-GCM; the key is derived from your export password via PBKDF2. The file is created only when you click export and is saved where you choose. Import also accepts backups created by older versions (backupVersion 1); missing fields fall back to defaults, so a version difference will not break the import.

## 3. Requests that leave your device

These requests are the basis of aggregated playback and local inference, and cannot be completed inside the tool.

| Purpose | Recipient | Sent content | Visible to the recipient |
|---|---|---|---|
| Search and fetch | Sources you enable, endpoints you add yourself | Title keywords, pagination | Your IP, browser identifier, query |
| CORS forwarding | A CORS proxy (doubaoapps, path-style forwarding; can be disabled in Settings) | Target URL and query | Your IP, target URL, query |
| Player and UI assets | jsDelivr, gcore.jsdelivr, unpkg, cdnjs, Iconify, mdui | Static asset requests | Your IP, browser identifier, request path |
| Models and legal files | GitHub (silverbullet-liang/tvbox-web), jsDelivr, gcore.jsdelivr, ghproxy | Model weights, model index, legal document requests | Your IP, browser identifier, request path |
| Watch Together | Public MQTT brokers (EMQX, HiveMQ) | Room ID and chat messages | Your IP, room ID, message content |
| Speech-recognition models | CDN hosting the model files | Model file requests | Your IP, browser identifier |
| Source status, DNS and certificate checks | This repo's GitHub Actions runs, Tencent DoH (doh.pub), Alibaba DoH (dns.alidns.com), Cloudflare DoH, Google DoH, the sources themselves | Domain names, A-record queries, TLS handshakes | The queried domains and the GitHub runner's IP — not yours |
| Risk badges | This site (GitHub Pages) | Static JSON request | Your IP, browser identifier |
| Online subtitle search | OpenSubtitles (rest.opensubtitles.org, dl.opensubtitles.org) | Title keywords, subtitle file download requests | Your IP, browser identifier, the title you searched |
| Online subtitle search (Zimuku) | Zimuku (zimuku.org), Doubao CORS proxy, OCR.Space (anonymous API) | Title keywords, subtitle file download requests; the CAPTCHA image is sent to OCR.Space for recognition (on failure the on-device model handles it locally, nothing uploaded) | Your IP, browser identifier, the title you searched; Zimuku and the proxy see the request address, OCR.Space sees the CAPTCHA image |

Availability, DNS and certificate checks on the status page run on GitHub Actions runners on a schedule, not in your browser, so they never expose your IP to those resolvers or to the sources. The player only requests static files from this site to read the results.

Sources whose certificate has expired or is invalid, that cannot establish HTTPS, or that do not support HTTPS at all are marked high-risk and disabled by default. The reason is simple: requests to such sources travel in plaintext or without identity verification, so public Wi-Fi, carrier links and malicious hotspots can read or even tamper with your search terms and requests. This is also a concrete privacy safeguard — while a source is high-risk, no request is made to it on your behalf. Once results return to normal it is re-enabled automatically; you can still turn it on manually in Settings and judge the risk yourself.

A Watch Together room ID is contained in the share link; anyone with the link can enter the room, and messages are technically visible to the broker operator. If you do not want strangers to see your messages, do not share the room link publicly.

## 4. What is never uploaded

Video frames and audio being played, your local media files, and your backup files never leave your device.

Ad detection and speech recognition run on this device: frames and audio features are extracted locally and the model runs in the browser. No frame or audio clip is uploaded. Results are written to local storage only.

This tool uses no third-party analytics, no ad SDK, no cross-site tracking, and no cookies for identifying users.

## 5. Permissions

| Capability | When requested | Purpose | Effect if denied |
|---|---|---|---|
| Notifications | When you enable reminders | Update and message reminders | No reminders only; playback is unaffected |
| Clipboard | When you click paste | Read a share link or backup passphrase | Enter it manually |
| Microphone, camera | When you start the related feature | Only for the recognition feature you choose | That feature is unavailable |
| Fullscreen, picture-in-picture, wake lock | When you tap in the player | Standard browser playback capabilities | That display mode is unavailable |
| Local file access | When you pick a file | Read the backup, subtitle or media file you choose | Import is unavailable |

Permissions are never requested in the background, and the clipboard, microphone or files are never read without your action.

## 6. Retention

Local data remains until you delete it or clear browser site data. Model caches remain until you delete them in Settings or the browser clears site data.

Data received by third-party services is handled under their own retention policies. This tool cannot control it and keeps no copy. Watch Together messages pass through a public broker, and whether they are retained is decided by the broker, so do not send content you would not want recorded.

## 7. Your rights

You may access, modify or delete local data at any time: preferences and terms records through browser site data, and favorites, history, avatar, nickname, subtitles and model caches item by item in Settings. You may also export a backup and keep it yourself, or import it on another device.

If you do not agree with this policy, stop using the tool and clear site data. When the terms version changes you will be asked again; you may decline, in which case the tool will not be used further.

## 8. Minors

This tool is not designed for children under 14 and does not actively collect their information. Guardians should pay attention to what minors send in public Watch Together rooms.

## 9. Interface language

The interface is available in eight languages: 简体中文, 繁體中文, English, 日本語, 한국어, Français, Deutsch, Español. The language is chosen automatically from your browser on first visit and can be changed at any time in Settings. The choice is stored only on this device (key `tvbox_lang`) and is never uploaded.

Legal documents are provided in all eight languages with complete text; model documentation is currently available in Simplified Chinese and English, with other languages falling back to English. Switching language does not change any of your settings or data.

## 10. Changes

Updates are published on this page with the version date at the top. When the version changes, opening the tool again asks you to reconfirm the three documents; if you decline, the tool will not be used further.

## 11. Contact

For questions, suggestions and copyright notices, contact the author through personal channels. Do not post specific copyright-infringing links or clips in public comment areas.
