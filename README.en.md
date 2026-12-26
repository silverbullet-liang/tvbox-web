# TVBox Web · Media Resource Center

> A pure front-end, single-file, zero-build media aggregation player — **open the page and start watching: no software to install, no account, no server dependency.**

[![Live demo](https://img.shields.io/badge/▶_Try_Now-Live_Demo-2ea44f?style=for-the-badge)](https://silverbullet-liang.github.io/tvbox-web/)
[![Lite edition](https://img.shields.io/badge/Lite_edition-lite-1565C0?style=for-the-badge)](https://silverbullet-liang.github.io/tvbox-web/lite.html)
[![Promo page](https://img.shields.io/badge/Learn_more-Promo_page-6750A4?style=for-the-badge)](https://silverbullet-liang.github.io/tvbox-web/promo.html)

![Pure front end](https://img.shields.io/badge/Pure_front_end-No_server-informational)
![Single file](https://img.shields.io/badge/Single_file-Zero_build-informational)
![License](https://img.shields.io/badge/License-AGPL--3.0-blue)
![Privacy](https://img.shields.io/badge/Data-Stays_on_device-success)

[简体中文](README.md) · [繁體中文](README.zh-TW.md) · [**English**](README.en.md) · [日本語](README.ja.md) · [CDN Guide](README.cdn.md)

- Live demo: https://silverbullet-liang.github.io/tvbox-web/
- Source repository: https://github.com/silverbullet-liang/tvbox-web
- Source status page: https://silverbullet-liang.github.io/tvbox-web/status/
- Current version: v3.5.4
- Contact email: silverbullet_liang@qq.com
- License: AGPL-3.0-or-later

The interface is built on Material Design 3 (mdui). Download a single HTML file, open it in a browser, and you can search, play, handle subtitles, download and cast — no backend, no dependencies to install, no bundler needed.

The project ships in two editions:

- **Pro (`index.html`, ~650 KB)** — the full-featured edition with 22 built-in collection sources (18 enabled by default, 4 backup sources disabled by default) and the complete feature set: player core switching, subtitles and real-time subtitles, ad skipping, full-episode downloads, watch together, encrypted backup and more.
- **Mini (`lite.html`, ~195 KB)** — the lightweight edition with a simpler UI and subtitle import support, suited to low-spec devices and quick deployment.

---

## Disclaimer

> This project is **for programming study and technical exchange only**. It does not provide, store or host any media content.
>
> - All media data comes from **third-party public collection APIs** (Apple CMS / MacCMS standard JSON APIs) and is maintained by the providers of those APIs. The author of this project is not affiliated with them.
> - This project is a pure browser-side interface: search queries and playback URLs **connect directly to the data sources**. The author neither can nor ever has interfered with their content.
> - Do not use this project for commercial purposes, or in any way that infringes copyright or spreads illegal information.
> - The built-in API addresses are **for technical demonstration only**; users should make their own judgement and bear the consequences of use within 24 hours of downloading.
> - If a rights holder believes the related content infringes their lawful rights, please contact the corresponding **data source provider** directly. This project accepts no liability of any kind.
>
> **Please support legitimate services and watch media through official channels.**

---

## Unique features (why this project is different)

Everything listed below is done locally in the browser and needs no self-hosted server:

### 1. Local real-time subtitles (speech recognition running in the browser)
Foreign-language titles without subtitles become watchable. Audio never leaves the device — recognition happens on the local machine. Seven models are offered (4 multilingual + 3 English-only), a tier is recommended based on device performance, and once downloaded on first use they work offline. It supports **pre-recognition**: a second, muted decoding instance reads the audio a few seconds ahead and pre-computes the subtitle cache, so subtitles appear the moment playback reaches them — with a cache hit, latency is close to 0. See the [Subtitles](#subtitles) section for details.

### 2. Automatic skipping of in-video ads
For fixed-template ads inside the video stream, three lines of evidence are evaluated locally and the ad is skipped: the pixel ratio of the central three-color button, an audio fingerprint (40-dimensional log-band energy), and the red/gold color ratio. Per-pixel evaluation runs in a Web Worker and never blocks playback; while a skip is showing you can hit "Cancel" to return to the original position. An optional downloadable **local ONNX recognition model** (model edition) is also available. See [Automatic ad skipping](#automatic-ad-skipping) for details.

### 3. 8 player cores, downloaded on demand, configured per title
Built-in core (native `<video>` + hls.js), hls.js, dash.js, Shaka Player, flv.js, mpegts.js, Movi Player and pup-video-player. Selecting a core that is not ready yet opens a download progress dialog; once finished it is cached locally in the browser and marked "Ready". All core settings are **per-title settings** and never change the global default. pup-video-player is fetched online from a GitHub Release bundle through a CORS-capable mirror proxy, unzipped in the browser and loaded as a local module — no self-hosted server needed. Third-party cores are used **for their playback capability only**: their own control bars are always hidden and everything is driven by this site's control layer. See [Player cores](#player-cores) for details.

### 4. Full-episode download (with format detection and remuxing)
"Download this episode" in the episode action bar offers three modes: **M3U8 → MP4** (fetch every segment and remux on demand with ffmpeg.wasm), **MP4 direct link** (save the source file directly) and **WebM record-while-watching** (record the current picture and audio in real time). Before downloading, the real format is detected from the file header; results for the same episode and mode are stored in IndexedDB (LRU, 300 MB), so a repeat download is served from cache. See [Full-episode download](#full-episode-download) for details.

### 5. Watch together (real-time chat for the same title)
Rooms are created per title (different collection sources are not merged) and chat runs over public MQTT brokers in real time: online participant list, unread dot, read-state sync, automatic reconnection. The sidebar can generate a share string starting with `TVC1:`; the other side can paste it or open it from the clipboard to join, which automatically locates the source, line, episode and progress. See [Watch together](#watch-together) for details.

### 6. Encrypted data backup (.tvcbak)
One click exports all local data (favorites, settings, history, playback positions, avatar, nickname, watch-together switch, chat log) encrypted as `tvbox-backup-YYYYMMDD-HHmm.tvcbak`; importing asks for the key used at export time and restores everything. JSON → GZIP → XOR → RC4 → AES-GCM-256, with the key derived via PBKDF2-SHA256 (200000 iterations); the key is never stored and never uploaded. See [Data backup](#data-backup-encrypted-export--import) for details.

### 7. Online subtitle search (with local captcha recognition)
The player's subtitle panel includes online subtitles: **zimuku (Chinese)** and **OpenSubtitles** can both be ticked. zimuku's captcha is recognized locally in the browser (int8-quantized MLP model, ~69 KB, no network access, the captcha image is never uploaded); once recognized, the zip is downloaded and the first subtitle file inside is taken automatically. See [Online subtitles](#online-subtitles) for details.

### 8. Minimal embed player, title sharing, URL parameters and pseudo JSON API
- `?embed=1` minimal embed player: the very first frame is the bare black player, with only the progress bar and play/pause left — ideal for iframe embedding.
- The "Share" button generates a title link (optionally following playback settings, following playback progress, minimal player) and copies it automatically in real time.
- Any state is reachable directly through URL parameters (search, playback, line, episode, speed, quality, subtitles…).
- Add `api=1` and the page renders no UI, outputting JSON instead (home feed, search results, title details, settings overview).
See [URL parameters and pseudo JSON API](#url-parameters-minimal-embed-player-and-pseudo-json-api) for details.

### 9. TVBox generic configuration and source status page
The repository ships `tvbox.txt`, which can be pasted straight into the "configuration address" field of TVBox / 影视仓 / OK影视; under `status/` there is a source status page where GitHub Actions periodically probes every source and draws its history. See [TVBox generic configuration](#tvbox-generic-configuration) and [Source status page](#source-status-page).

### 10. Everything else
Pure front-end single file, 8 UI languages (简体中文 / 繁體中文 / English / 日本語 / 한국어 / Français / Deutsch / Español), theming (purple / yellow / green / blue + light and dark), per-title player settings, quality and bitrate caps, skip intro/outro, long-press 2x, casting (Remote Playback → Presentation → Google Cast → AirPlay with automatic fallback), mini window, keyboard shortcuts, error log export, CORS proxy quota inspection.

---

## Feature comparison (Pro vs. Mini)

| Capability | Mini | Pro |
| --- | :--: | :--: |
| Built-in data sources | 4 | 22 (18 enabled + 4 backup) |
| Parallel multi-source search | Yes | Yes |
| Search suggestions | — | Yes |
| Search history (auto-recorded, one-click clear) | Yes | Yes |
| Source availability check (one click to drop dead sources) | Yes | Yes |
| Custom sources | — | Yes |
| CORS proxy (built-in / off) | Yes | Yes |
| HLS playback (hls.js) | Yes | Yes |
| Player core selection (8 cores / download on demand / hardware and software decoding / per-title setting) | — | Yes |
| Quality switching / bitrate cap | Yes / — | Yes |
| Aspect ratio | Yes | Yes |
| Playback speed (0.25x–5x) | Yes | Yes |
| Episode / line switching | Yes | Yes |
| Fullscreen / mini window | Yes | Yes |
| Keyboard shortcuts | Yes | Yes |
| Casting | — | Yes |
| Remember playback position | — | Yes |
| Long-press 2x speed | — | Yes |
| Auto fullscreen on open | — | Yes |
| Skip intro / outro | — | Yes |
| Playback order (sequence / loop list / repeat one / shuffle) | — | Yes |
| Player settings apply to the current title only (per-title settings) | — | Yes |
| History retention count setting | — | Yes |
| Home recommendations (popular / refresh batch / for you) | — | Yes |
| Background home preloading (count adjustable) | — | Yes |
| Watch together (MQTT real-time chat / online count / unread dot / share string) | — | Yes |
| Encrypted data backup (.tvcbak export / import) | — | Yes |
| Auto ad skipping (rule-based / model-based) | — | Yes |
| Subtitle import (SRT / VTT / ASS / SSA, encoding auto-detected, drag and drop) | Yes | Yes |
| Subtitle styling (font / size / outline / background / position) | — | Yes |
| Online subtitles (zimuku / OpenSubtitles) | — | Yes |
| Real-time subtitles (local speech recognition, 7 models, pre-recognition) | — | Yes |
| Full-episode download (M3U8 → MP4 / MP4 direct link / WebM record-while-watching / download cache) | — | Yes |
| Share title / minimal embed player / pseudo JSON API | — | Yes |
| Theming (4 colors + light and dark) | Yes | Yes |
| UI font (Songti / MiSans / Source Han) | — | Yes |
| UI languages (8) | Yes | Yes |
| Profile (avatar / nickname) | — | Yes |
| Local error log (exportable) | — | Yes |

---

## Quick start

### 1. Open it directly

Download `index.html` and open it by double-clicking in your browser.

> Some APIs reject `file://` cross-origin requests, and some features (real-time subtitles, encrypted backup) require HTTPS or localhost. If a search returns nothing, use the local server below or deploy over HTTPS.

### 2. Local server (recommended)

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000/index.html` in your browser.

### 3. GitHub Pages

Fork this repository → `Settings` → `Pages` → set Source to `Deploy from a branch` → branch `main`, folder `/ (root)` → Save. Shortly after, visit `https://<your-username>.github.io/tvbox-web/`.

### 4. Any static host

`index.html` / `lite.html` are self-contained files — drop them into Nginx, object storage or a CDN and you can serve them publicly.

### 5. Minimal embedding (iframe)

```html
<iframe
  src="https://silverbullet-liang.github.io/tvbox-web/index.html?src=ffzy&id=12345&ep=1&embed=1"
  style="width:100%;aspect-ratio:16/9;border:0"
  allow="fullscreen; autoplay">
</iframe>
```

With `embed=1` the page enters the bare black player on the first frame, keeping only the progress bar and play/pause. Full parameter reference: [docs/url-api-and-sources.md](docs/url-api-and-sources.md).

---

## Usage

1. **Home** — popular recommendations (with "refresh batch"), history, and favorites; the bottom navigation has "Home / Search / Settings".
2. **Search** — type a title and multiple data sources return results in parallel; results are grouped by source and you can switch lines. When the input is empty, the search history is shown. Tap a card to see details.
3. **Details and episodes** — pick a line and an episode to enter the player; the episode action bar holds "Play / Favorite / Download / Share".
4. **Playback** — progress bar, play/pause, quality, aspect ratio, speed, casting, episodes, subtitles, player settings, fullscreen, mini window, watch together.
5. **Favorites / History** — the heart button adds a favorite; anything you play enters history automatically; favorites and history each have a full-page list (with a clear action).
6. **Settings** — there is a settings search at the top; the page is grouped into three card groups — "Common / Features / Other" (player settings, data sources, subtitles, appearance and language, home and preloading, watch together and profile, ad recognition, backup and records, account and terms, about, data management).

### Keyboard shortcuts

| Key | Function |
| --- | --- |
| `Space` / `K` | Play / pause |
| `←` / `→` | Seek back / forward 10 seconds |
| `J` / `L` | Seek back / forward 60 seconds |
| `↑` / `↓` | Volume + / − |
| `M` | Toggle mute |
| `F` | Fullscreen / exit fullscreen |
| `Esc` | Close / exit fullscreen |
| `P` / `N` | Previous / next episode |
| `0` – `9` | Jump to 0% – 90% |
| `>` / `<` | Speed up / slow down by 0.25x |
| `E` | Toggle the episode panel |


## Data sources

### Built-in sources

22 collection sources in total (Apple CMS / MacCMS standard JSON APIs), of which **18 are enabled by default** and **4 backup sources are disabled by default**, plus 1 Douban resource source tagged "Home" (the source names below are kept in their original Chinese form, exactly as they appear in the app):

| Enabled (18) | Backup, disabled by default (4) |
| --- | --- |
| 非凡资源、红牛资源、无尽资源、魔都资源、U 酷资源、360 资源（新域）、360 资源（老域）、爱剧资源、金鹰资源、电影天堂采集、虎牙资源、速播采集、木子资源、非凡影视 TV、暴风备用线、爱奇艺资源、红牛资源（新域）、金鹰资源（新域） | 火狐资源、魔都采集、光速资源、JAC 资源 |

The source list lives in `DEFAULT_SOURCES` inside `index.html`, and each source is tagged with a category such as "General / Short drama / Sports / Anime / Home". Each can be toggled individually under "Settings → Data sources"; open the description next to a source to see its key.

- **Douban resource**: tagged "Home", it is a home-only source that appears only in the data source switches and the "home recommendation source" selector, and never takes part in search. Tapping a recommended title jumps to the search page with the title, where the other enabled sources look for a playable copy. Data is fetched from the Douban rexxar API's "now showing" collection (JSONP).
- **Sub-sources show the raw line names**: the line labels on the playback page use the raw line names returned by the API's `vod_play_from` (such as `feifan`, `ffm3u8`); duplicate names get a numeric suffix automatically.

### Source availability check

Settings → Data sources → "Check all sources": each source is probed for real (the default keyword is 「庆余年」, which covers every source including disabled ones); the results are stored locally and can be reset with "Reset status". If a direct connection fails, the built-in proxy is used automatically; if both fail, the source is disabled automatically. Sources that answered over a direct connection are tagged "Direct" and are tried directly first afterwards.

### CORS proxy

None of the built-in sources send CORS response headers, so direct browser requests are blocked and fetching is taken over by the built-in proxy (two public CORS proxies are built in, with automatic failover):

- **Built-in proxy (default)**: sources that have not been checked yet go straight through the proxy; only sources confirmed to allow direct connections are tried directly first, saving one proxy round trip.
- **Off**: direct connections only, which suits setups where you have your own same-origin reverse proxy; with it off, searching built-in sources returns nothing.
- "Settings → Network and proxy → CORS proxy quota" shows the remaining quota of the public proxies.
- The proxy only forwards API requests (lists and details); video m3u8 and ts segments still connect directly.

### Custom sources

"Settings → Data sources → Add custom source": enter a name and a CMS collection API address (of the form `https://example.com/api.php/provide/vod/`). The API must return the standard structure `{code:1, list:[{vod_id, vod_name, ...}]}` and the address must start with `http://` or `https://`. A custom source with the same key as a built-in one is treated as an override; custom sources are stored in the local browser (not synced with the repository) and take part in search and the home page; use "Remove" on the right of a source row to delete one.

### Source status page

https://silverbullet-liang.github.io/tvbox-web/status/ is produced by GitHub Actions (`source-check.yml`, every 30 minutes) running `tools/check_sources.py`, which probes every source and writes back `status/status.json` and `status/history.json`: it shows each source's status (ok / empty / fail), response time, HTTP status, DNS and SSL results, and its historical trend. The repository also contains `dns/index.html` (a DNS resolution check page).

> Source sites may go offline or change domains at any time; this repository adjusts the list with each release and makes no promise of long-term availability.

---

## Search

- **Parallel multi-source search**: after entering a keyword, every enabled source is queried concurrently, and results appear as soon as a single source returns — no waiting for the slowest one; results are grouped by source and lines can be switched.
- **Search suggestions**: suggestions are offered while typing.
- **Search history**: recorded automatically and clearable in one click; shown when the input is empty.
- **Search box recognises watch-together share strings**: pasting a `TVC1:` share string shows "Watch-together share detected, press Enter to join"; parsing only happens on Enter.
- The empty state at the bottom of the search page reads "Type a keyword to start searching / multiple collection sources can be searched at once".

---

## Home

- **Popular recommendations** (with "refresh batch") and "For you", both switchable off (the "Home recommendations" switch; when off, the home page keeps only history and favorites and no recommendation data is requested).
- **Home recommendation source**: choose which source feeds the home page; for sources tagged "Home" (such as the Douban resource), tapping a title jumps to the search page.
- **Background preloading**: while idle, the first few seconds of the first episode of each recommended title are pre-fetched (serially, with a 0.8 second gap between items; the number of titles is configurable, 4 by default; turning it off stops it).
- **History** and **My favorites** sections (with full-page lists and a clear action).

---

## Details and episode selection

- The details page shows title, poster, synopsis, genre, year, remarks and more; choose a line (using the raw API line names) and an episode.
- The episode action bar has three buttons — **Play / Favorite / Download** — plus **Share**.
- When a title is selected but no episode yet, you can still jump by episode; during playback the player also has an episode panel (opened with `E`).

---

## Player

### Control bar and progress

- Play/pause, progress bar (8px high, thumb always visible), time display, quality, aspect ratio, speed, casting, episodes, subtitles, player settings, fullscreen, mini window, watch together, close.
- Time display format: under 1 hour it is `m:ss`, from 1 hour it is `h:mm:ss`, from 1 day it is `d:hh:mm:ss`.
- When paused, "Tap to play" is shown in the center of the picture; while loading, a signal-lock animation, elapsed time, speed and progress bar are shown.
- The central play button first switches to "Playing" after a tap, then fades out.

### Playback settings (all of them are "this title only")

The player settings dialog states: "The following settings apply to the current title only and are cached automatically; they do not change the global defaults on the settings page; switching to another title restores that title's settings", and offers a one-click "Restore this title's defaults (clear these settings)". The items are:

- **Playback order**: sequence / loop list / repeat one / shuffle
- **Playback behaviour**: remember playback position (reopening the same episode resumes automatically), long-press speed-up (long-press the left/right half in landscape for 2x), auto fullscreen on open, **skip intro / skip outro** (0–120 seconds, stepped)
- **Speed**: 0.5x / 0.75x / 1x / 1.25x / 1.5x / 2x (the control bar additionally offers the full 0.25x–5x range)
- **Aspect ratio**: adaptive / 16:9 / 4:3 / 1:1
- **Quality**: auto / highest / 1080P / 720P / 480P / lowest (a ceiling for the quality you want, never pushed to a higher tier)
- **Bitrate cap**: unlimited / 8 Mbps / 4 Mbps / 2 Mbps / 1 Mbps / 512 kbps (applies together with quality, the stricter one wins)
- **Player core** and **decoding mode** (see the next section)

The "General settings · defaults for all titles" section of the settings page provides global defaults for these items (default playback order, default speed, default aspect ratio, default quality, bitrate cap, skip intro/outro, default player core, default decoding mode, and the same playback behaviour switches).

### Casting

Falls back automatically in the order Remote Playback → Presentation → Google Cast → AirPlay; desktop Chrome uses the Cast SDK, Safari uses AirPlay.

### Sharing a title

The "Share" button next to "Download" in the player's episode action bar opens a dialog with three checkboxes: follow playback settings, follow playback progress, minimal player. Every toggle regenerates the link instantly and copies it automatically; "Copy link" is also available for a manual copy.

---

## Player cores

The settings page lets you pick a "default player core" and "default decoding mode"; the player settings switch them per title; **core selection only lists cores that are actually integrated** (unintegrated ones are not shown).

| Core | Description | Supported types | Capability summary |
| --- | --- | --- | --- |
| Built-in core | Native `<video>` + hls.js (HLS VOD/live), no download needed | hls / file | HLS, multiple audio tracks, WebVTT, CEA-608/708; no SSA/ASS, no PGS |
| hls.js | HLS segments remuxed to MSE (same origin as the built-in core) | hls | HLS, multiple audio tracks, WebVTT, CEA-608/708, IMSC1 |
| dash.js | Reference MPEG-DASH implementation (MSE + EME) | dash | DASH, MSS, WebVTT/TTML, multiple audio tracks, DRM |
| Shaka Player | Google's open-source player with unified DASH + HLS support | dash / hls | DASH, HLS, multiple audio tracks, WebVTT, DRM, PiP, screenshots |
| flv.js | FLV remuxed to MSE (HTTP-FLV / WS-FLV) | flv | FLV, H.264, AAC/MP3 |
| mpegts.js | MPEG-TS / FLV remuxed to MSE (low-latency live) | ts / flv | MPEG-TS, FLV, H.264/H.265, AAC/Opus/FLAC/AC-3 |
| Movi Player | WebCodecs preferred + FFmpeg WASM software decoding, dedicated `<movi-player>` element | hls / dash / file / ts | MP4/MKV/WebM/MOV/TS, HLS/DASH, H.264/HEVC/AV1/VP9, multiple audio tracks, SRT/VTT/PGS, DRM, PiP, screenshots |
| pup-video-player | FFmpeg WASM + WebCodecs hardware decoding, dedicated `<pup-video>` element | file / ts / flv | MP4/MKV/TS/AVI, H.264 (WebCodecs) / HEVC (FFmpeg WASM), variable speed |

- **Download on demand and caching**: selecting a core that is not ready opens a download progress dialog (with a percentage); when it finishes the core is marked "Ready" and cached (Cache Storage + localStorage), so it never needs downloading again; the dialog sits at the top level of the page and appears properly from both the settings page and the player settings.
- **Decoding mode**: Movi Player supports both "auto (hardware first)" and "force software decoding (WASM)".
- **Third-party cores are used for playback only**: Movi Player and pup-video-player decode and render the picture only; their own control bars are hidden and all playback control goes through this site's control layer (progress, play/pause, speed, episodes, aspect ratio and so on); closing the player restores the native `<video>`.
- **How pup-video-player loads**: the `pup-player-bundle` package from a GitHub Release is fetched online through CORS-capable mirror proxies (`gh-proxy.com` / `gh.ddlc.top`), unzipped in the browser with fflate, keeping only `pup-player.js`, the demux/decode workers and the js/wasm of `pup-core-full-st`; internal relative references are rewritten to local blob URLs and the result is mounted as an ES module.
- The other core files are loaded on demand from jsDelivr (dash.js, Shaka Player, flv.js, mpegts.js, Movi Player).

---

## Subtitles

### Local subtitle import

The "Subtitles" panel in the player control bar offers **one-click subtitle import** (`.srt` / `.vtt` / `.ass` / `.ssa`), and you can also drag a file straight into the player ("Drag .srt / .vtt / .ass subtitle files here"). Encoding is detected automatically (UTF-8 / UTF-16 / GBK), remembered per title, and mounted automatically the next time you open it. You can "Remove current subtitle" and adjust the **subtitle offset** (-1s / -0.5s / +0.5s / +1s / reset, in 0.5s steps).

### Subtitle style

Settings → Subtitles → Subtitle style:

- **Font**: Songti (system font) / MiSans / Source Han (loaded from a CDN on demand)
- **Color scheme**: white text with black outline (good on bright scenes) / black text with white outline (good on dark scenes)
- **Font size**, **outline thickness**, **background opacity**, **distance from the bottom of the picture**
- Includes a live preview ("This is a subtitle preview line"); changes take effect immediately and stay in sync inside the player; "Reset subtitle appearance" is available.

### Online subtitles

The "Online subtitles" section of the subtitle panel offers two sources you can tick: **zimuku (Chinese)** and **OpenSubtitles**. Enter a search term, hit "Search", results appear in the list, and a tap loads one.

- The captcha on zimuku is recognized locally in the browser: the model is an int8-quantized MLP stored at `models/digits.int8.json` in the repository (about 69 KB); it is loaded asynchronously and warmed up when the page starts, inference is entirely offline and the captcha image is never uploaded; once recognized, the zip is downloaded and the first subtitle file inside is taken.
- OpenSubtitles is queried through its public search API.
- Privacy note: searching sends the title keywords and subtitle download requests to OpenSubtitles, who can see your IP and the title you are looking for; subtitle copyright belongs to the original author or the subtitle group. This project only performs searching and local caching — it does not store, host or modify subtitle files.

### Real-time subtitles (local speech recognition)

Audio is recognized on the local machine; the audio track never leaves the browser. Settings → Subtitles → Real-time subtitles:

- **Recognition model** (downloaded on first use, works offline afterwards): 7 models, 4 multilingual + 3 English-only.

| Model | Size | Languages | Best for |
| --- | --- | --- | --- |
| Whisper Tiny | 41.6 MB | zh / en / ja / yue | Phones, older computers |
| Whisper Base | 76.0 MB | zh / en / ja / yue | Most devices |
| Whisper Small | 240.2 MB | zh / en / ja / yue | Desktops; start here for Cantonese |
| Whisper Medium | 742.8 MB | zh / en / ja / yue | Desktops with lots of RAM |
| Whisper Tiny (English) | 41.0 MB | en | English content only |
| Whisper Base (English) | 75.4 MB | en | Mostly English content |
| Whisper Small (English) | 239.6 MB | en | Long English sentences, accents |

- **Device scoring and recommendation**: the app scores the device based on CPU core count, memory, WebGPU support and whether it is mobile, and labels a recommended tier (downloads show percentage, speed and size, and the cache can be deleted at any time).
- **Recognition language**: auto / Chinese / English / Japanese / Cantonese; "auto" recognizes as Chinese by default, so specify it manually for foreign-language titles; Cantonese is transcribed as Chinese; all results are converted to Simplified Chinese. English-only models ignore this setting.
- **Pre-recognition (recommended)**: a second, muted decoding instance reads the audio at "playback position + n seconds" and pre-computes the subtitle cache, which appears the instant playback gets there; when switched off it falls back to real-time recognition.
- **Pre-recognition lead**: 1–10 seconds (6 seconds by default); the recognition window is fixed at 2.5 seconds, so n minus 2.5 is the margin left for recognition — 5 seconds or more is recommended.
- **Auto-start in the player**: once the model is ready, opening a title starts recognition straight away.
- The inference library comes from jsDelivr and the model weights come from ModelScope (魔搭社区); HuggingFace is not used. Real-time subtitles require HTTPS or localhost.

---

## Automatic ad skipping

For fixed-template ads inside the video stream, three lines of evidence are evaluated locally and the ad is skipped:

- **Central three-color button**: ratio of blue / yellow / green pixels, weight 0.40;
- **Audio fingerprint**: 40-dimensional log-band energy, cosine similarity against the built-in template, weight 0.40;
- **Red/gold color scheme**: ratio of red and gold over the whole frame, weight 0.20.

Per-pixel evaluation runs in a Web Worker; the main thread only handles frame extraction, audio features and the state machine, so playback is never blocked. When skipping, "Ad skipped" is shown and "Cancel" returns you to the original position; after a cancel, that episode is not skipped automatically again; several consecutive skips pause auto-skipping for a while. It is on by default; the path is **Settings → Ad recognition**.

Settings → Ad recognition also offers:

- **Detector**: "rule-based" (judges from picture colors and audio energy, zero downloads) or "model-based" (runs an ONNX model locally, one download required);
- **Recognition model**: a list of models (the silver-adskip series) to choose from, with a quantization tier recommended for the device's compute, showing size and scenario tags, download progress and caching; switchable at any time;
- **Decision threshold** (50%–99%, 85% by default): a hint is shown only when the probability exceeds this value; the model only outputs a probability, and whether to skip is still decided by the program.

Limitations: only the current template is covered, so a re-skin requires a baseline update; gambling-themed titles may be misjudged; Safari's native HLS may only have the visual criterion available. The principles, thresholds and the way to update templates are documented in [docs/adskip.md](docs/adskip.md).

---

## Full-episode download

"Download this episode" in the player's episode action bar opens three options:

- **M3U8 → MP4**: fetch every segment and remux it (ffmpeg.wasm is loaded on demand, using `-c copy` with no re-encoding);
- **MP4 direct link**: download the source file directly;
- **WebM record-while-watching**: record the current picture and audio in real time, with "Recording / timer / size / stop" shown in the upper-left corner of the picture.

Other details:

- Before downloading, the real format is detected from the file header (MP4 / TS / Matroska / FLV / M3U8), not just the URL extension, so the file extension cannot end up disagreeing with the actual format.
- **Download cache**: results for the same episode and mode are stored in IndexedDB (LRU, 300 MB cap) and a repeat click saves straight from the cache; the download panel shows the cache state and offers "Clear cache"; "Clear all local data" clears it too.
- The download panel shows progress and a "Close" action; the reason for a failed download goes into the local error log.

---

## Watch together

The "Watch together" button in the lower-right corner of the playback controls (with an unread count badge) opens the chat sidebar:

- **Rooms are isolated per title**: `sourceKey + "::" + vodId` is hashed into a `roomHash`, so different collection sources of the same film are never merged, while different episodes / lines of it share one room.
- **Connection**: four public MQTT brokers are built in (EMQX China node, HiveMQ, HiveMQ backup, EMQX official) and need no account; if the current node cannot be reached, the next one is used automatically; the "chat server" can also be picked under Settings → Watch together. A Web Worker is created on the first "Watch together" click and reused afterwards.
- **State**: connected / connecting / connection failed; reconnects automatically after a drop. An unavailable chat service only affects the sidebar and never blocks playback.
- **Online count**: clicking "Online users" expands the list of online users (yourself pinned on top and labelled; several tabs of the same user count as one).
- **Unread dot**: after the sidebar is closed, messages for the current title can still be received in the background (can be switched off); the unread count appears at the top-right of the button.
- **Read-state sync**: an ACK is returned only after another client has opened the sidebar and rendered the message; after reconnecting, one incremental sync is done for the current room (up to 200 messages).
- **Limits**: a message is at most 500 characters and the send interval is 1.2 seconds; each title keeps the latest 200 messages locally. Messages on a public broker are visible to anyone who knows the topic — **do not send sensitive information**.
- **Settings**: watch together (master switch), background watch-together monitoring, watch-together unread badge, chat server, open watch-together from clipboard.
- **Profile**: avatar (a pixel avatar is generated by default and can be replaced by uploading one) and name (1–16 characters) — both shown in chat.

### Sharing and joining

The "Share" button in the lower-left corner of the sidebar generates a share string starting with `TVC1:` (JSON → deflate-raw → base64url) and writes it to the clipboard (if automatic copy fails, "Copy share content manually" pops up).

- The first clipboard entry is checked automatically when the page loads or the window regains focus;
- Pasting into the search box shows "Watch-together share detected, press Enter to join", and parsing happens only on Enter;
- Pasting anywhere else on the page, or clicking "Open watch-together from clipboard" in the settings page, also joins.

Joining switches to the corresponding data source, loads the title details, locates the line and episode, jumps to the playback position at share time, enters fullscreen and opens the sidebar. If something else is currently playing, you are asked to confirm before switching.

---

## Data backup (encrypted export / import)

Settings → Data backup:

- **One-click export of all data**: enter a key and confirm it again to produce `tvbox-backup-YYYYMMDD-HHmm.tvcbak`.
- **Import backup data**: pick a `.tvcbak` file and enter the key used at export time; confirm to restore.

The backup covers favorites, settings, history, playback positions, avatar, nickname, the watch-together switch and the chat log. File format:

```text
magic(8) "TVCBAK1\0" | version(1) | flags(1) | salt(16) | iv(12) | AES-GCM ciphertext
```

Encryption pipeline: JSON → UTF-8 → **GZIP** → XOR → RC4 → **AES-GCM-256**. The key is derived via PBKDF2-SHA256 (200000 iterations) into 64 bytes, used respectively as the AES / RC4 / XOR keys; the AES-GCM additionalData binds the file header, preventing tampering.

> The key is never stored, never uploaded and never written to the logs. A lost key means the backup cannot be recovered. Backup files contain the chat log and profile data, so keep them safe.
>
> Export / import require browser support for `CompressionStream` (GZIP) and WebCrypto, and must be accessed over **HTTPS or localhost**.

---

## Appearance, language and settings

### Theme and fonts

- **Colors**: four theme colors — purple / yellow / green / blue — following the system light/dark mode automatically (Material 3 palette).
- **UI font**: applies globally (Songti uses the system font; MiSans / Source Han are loaded from a CDN on demand).
- **UI languages** (8): 简体中文, 繁體中文, English, 日本語, 한국어, Français, Deutsch, Español.
- **Subtitle font**: Songti / MiSans / Source Han (set separately from the UI font).

### Settings page structure

The settings page is grouped into three card groups by frequency of use, and there is a settings search (shortcut words: speed, quality, subtitles, data sources, proxy, appearance, language, shortcuts):

- **Common**: profile, watch together, data backup, history
- **Features**: general settings (defaults for all titles), appearance, subtitle style, real-time subtitles, ad recognition, home, data sources, CORS proxy, shortcuts
- **Other**: account and terms (privacy policy, disclaimer, user agreement), network and proxy (CORS proxy quota view), error log (a local error log that automatically records failures of search, playback, download and so on, up to 200 entries, with export / view / clear), data management (reset settings, clear all local data), about

### Profile

- Avatar: a pixel avatar is generated by default and can be replaced by uploading (change / default)
- Name: 1–16 characters

### History retention count

Choose from 20 / 50 / 100 / 200 / 500 / unlimited (50 by default).

### Data management

- **Reset settings**: restores preferences such as theme, player and data source switches to their defaults; favorites, history, search history and terms acceptance are kept.
- **Clear all local data**: deletes all local settings, favorites, history, model caches and the terms acceptance record, returning to the state of a first-time visit (irreversible).

### Local error log

Automatically records the reasons for search, playback and download failures, up to 200 entries; you can view details, clear it or export it.

### About

Version number, link to the source repository, link to the source status page, contact the author (mailto:silverbullet_liang@qq.com).

### Privacy

All searches, playback records, favorites, settings, subtitles and model caches stay in the local browser (localStorage / IndexedDB / Cache Storage) and are never uploaded to any server. The only outbound requests are: collection source APIs and CORS proxies, MQTT chat nodes, online subtitle services (zimuku / OpenSubtitles), model and font CDNs (jsDelivr / ModelScope) and casting protocols. The detailed terms are in the in-app "Privacy policy", "Disclaimer" and "User agreement" (all available in 8 languages).

---

## URL parameters, minimal embed player and pseudo JSON API

Parameters appended with `?` to the page address take you straight to a state, and they can be combined freely; the current interface writes back to the address bar in real time (`history.replaceState`, creating no extra history entries; the `api=1` and `embed=1` modes do not rewrite the address). `src` can be either a source key or a complete CMS collection API address (effective for the current session only).

| Parameter | Purpose | Example |
|---|---|---|
| `q` | Search keyword; switches to the search page and searches | `?q=庆余年` |
| `page` / `view` | Target page: `home` / `search` / `settings` / `player` | `?page=settings` |
| `src` + `id` | Play a specific title from a specific source (or API URL) | `?src=ffzy&id=12345` |
| `playurl` | Direct playback URL; takes priority over `src`+`id` | `?playurl=https%3A%2F%2F...m3u8` |
| `ep` | Episode number, starting at 1 | `&ep=2` |
| `playfrom` | Line name | `&playfrom=线路一` |
| `pos` (aliases `position` / `start`) | Start playback at the given second | `&pos=90` |
| `name` | Fallback title when the detail API has none | `&name=庆余年` |
| `ratio` | Aspect ratio: `auto` / `16-9` / `4-3` / `1-1` | `&ratio=16-9` |
| `speed` | Playback speed, 0.25–5 | `&speed=1.5` |
| `quality` | Quality: `auto` / `min` / `max` / a height number | `&quality=720` |
| `bitrate` | Bitrate cap (kbps) | `&bitrate=2000` |
| `playmode` (alias `mode`) | `sequence` / `loop` / `repeat-one` / `random` | `&playmode=random` |
| `sub` | Direct subtitle file URL | `&sub=https%3A%2F%2F...srt` |
| `subapi` | Subtitle API: `zimuku` / `os` / `both` | `&subapi=zimuku` |
| `subq` | Keyword for subtitle search | `&subq=庆余年` |
| `subn` | Which search result to take, starting at 1 | `&subn=2` |
| `substyle` | Preset name (`small` / `normal` / `large` / `cinema`) or JSON | `&substyle=large` |
| `suboffset` | Subtitle time offset (seconds, -30–30) | `&suboffset=1.5` |
| `embed` | Minimal embed player mode | `&embed=1` |

Playback and subtitle parameters only apply to the current open session and never rewrite local settings; the `api=1` pseudo JSON API takes priority over `playurl`, `src`+`id`, `q` and `page`.

### Minimal embed player (`embed=1`)

Playback starts automatically on open (if the browser blocks autoplay with sound, it retries muted), the first frame is the bare black player view with no flash of the home page; the interface keeps only the bottom progress bar (8px high, thumb always visible), the play/pause button (46px circle) and the time display; a signal-lock animation is shown while loading; `100dvh` and safe areas are handled. All parameters work, and nothing is written back to local settings.

### Pseudo JSON API (`api=1`)

Adding `api=1` to any set of parameters makes the page render no UI and output JSON text instead:

| Request | Response |
|---|---|
| `?api=1&page=home` | Home recommendation feed (array) |
| `?api=1&page=home&src=ffzy&limit=10` | Home feed of a given source, limited to 10 items |
| `?api=1&q=庆余年` | Search results across all enabled sources |
| `?api=1&q=庆余年&src=ffzy&pg=2` | Search results for a given source and page |
| `?api=1&src=ffzy&id=12345` | Title details (including playback URLs) |
| `?api=1&page=settings` | Settings overview (source list, home source, theme, language) |

The response envelope is always `{ok, api, page, data}`, with an `error` field when something goes wrong. Each record in `data` has the fields: `id` / `name` / `pic` / `type` / `year` / `remarks` / `source` / `source_key` / `play_url`.

### Sharing a title, the zimuku model and custom sources

- **Sharing a title**: "Share" in the episode action bar → three checkboxes (follow playback settings / follow playback progress / minimal player); the link always carries `src`, `id`, `ep`, `playfrom` and `name`, and is regenerated and auto-copied instantly on every toggle.
- **zimuku captcha recognition model**: `models/digits.int8.json` (about 69 KB), inferred locally with no network access; when the local copy is unavailable (for example under `file://`) it falls back to loading from a CDN address.
- **Custom sources and the Douban resource**: see [Data sources](#data-sources).

Full documentation: [docs/url-api-and-sources.md](docs/url-api-and-sources.md).

---

## TVBox generic configuration

`tvbox.txt` is a generic configuration that can be pasted straight into the "configuration address" field of TVBox / 影视仓 / OK影视 (TVBox format, JSON content, 22 built-in data sources of type 1, the Apple CMS API):

- GitHub Pages: https://silverbullet-liang.github.io/tvbox-web/tvbox.txt
- jsDelivr: https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@main/tvbox.txt
- Repository file: [tvbox.txt](tvbox.txt)

The content is generated by `tools/build_tvbox_config.py` from `DEFAULT_SOURCES` in `index.html`; any addition, removal or change of a data source requires regenerating it and shipping it with the version. Before a release you can validate it with `python3 tools/build_tvbox_config.py --check`.

---

## Component library and SDK

The repository's `dist/` provides two reusable browser artifacts (based on version v2.0, with a subset of the Pro edition's capabilities):

- **Component library `dist/tvbox-web.js` / `tvbox-web.min.js`** — bundles hls.js and mqtt.js; a single `TVBox.mount(target, options)` call mounts the media center on any page.
- **API SDK `dist/tvbox-sdk.js` / `tvbox-sdk.min.js`** — a pure front-end, zero-dependency wrapper for the MacCMS collection API (search, details, suggestions, line parsing).

How to include them, the API overview, Worker usage, proxies and common questions are covered in [README.cdn.md](README.cdn.md).

---

## Project structure

```
tvbox-web/
├── index.html               Pro edition (full-featured, the default entry point)
├── lite.html                Mini edition (lightweight)
├── promo.html               Promo page (single-file landing page)
├── mini.html                Minimal entry page
├── tvbox.txt                TVBox generic configuration (generated by tools/build_tvbox_config.py)
├── favicon.png              Site icon
├── dist/                    CDN assets (component library tvbox-web(.min).js, SDK tvbox-sdk(.min).js, legacy names tvbox-center*)
├── docs/
│   ├── url-api-and-sources.md               URL parameters / minimal player / pseudo JSON API / data sources
│   ├── adskip.md                            How automatic ad skipping works
│   └── subtitles-and-preload-v2.1.0.md      Subtitles / real-time subtitles / preloading plan (v2.1.0 design doc)
├── models/
│   └── digits.int8.json      zimuku captcha recognition model (int8-quantized MLP)
├── status/                   Source status page (index.html, status.json, history.json)
├── dns/                      DNS resolution check page
├── legal/                    Privacy policy / disclaimer / user agreement (8 languages)
├── tools/
│   ├── build_tvbox_config.py  Generates / validates tvbox.txt
│   └── check_sources.py       Source availability check (called by GitHub Actions)
├── .github/workflows/        source-check.yml (checks and writes back status every 30 minutes)
├── README.md                 Simplified Chinese documentation (default)
├── README.zh-TW.md           Traditional Chinese documentation
├── README.en.md              English
├── README.ja.md              日本語
├── README.cdn.md             CDN guide (Simplified Chinese)
├── README.cdn.zh-TW.md / README.cdn.en.md / README.cdn.ja.md
├── CHANGELOG.md              Changelog
├── CONTRIBUTING.md           Contributing guide
├── CODE_OF_CONDUCT.md        Code of conduct
├── SECURITY.md               Security policy
├── LICENSE                   Full AGPL-3.0 text
└── .github/                  Issue / PR templates
```

---

## Browser compatibility

| Browser | Support |
| --- | --- |
| Chrome / Edge (desktop and Android) | Full |
| Safari (macOS / iOS) | Full; casting uses AirPlay |
| Firefox | Full; no Chromecast casting |

- HLS playback relies on hls.js (bundled in the built-in core); Safari's native HLS support is used as a fallback.
- Watch together requires WebSocket and Web Worker.
- Encrypted backup requires `CompressionStream` (GZIP) and WebCrypto (Safari 16.4+), and the page must be served over **HTTPS or localhost**.
- Real-time subtitles require WebAssembly and HTTPS / localhost.
- The other cores (dash.js / Shaka / flv.js / mpegts.js / Movi / pup-video) are downloaded on demand the first time they are selected.

---

## FAQ

**Search returns nothing?**
Usually an API is unavailable or cross-origin restrictions apply. None of the built-in sources send CORS headers, so the Pro edition goes through the built-in proxy automatically; if the proxy also fails, that source is currently unavailable — switch sources or try again later. You can also check the real-time status of every source on the [source status page](https://silverbullet-liang.github.io/tvbox-web/status/).

**Choosing a core pops up "Download progress" but it is slow?**
The pup-video-player package is about 9.3 MB and has to be pulled through a mirror proxy, so the time depends on proxy speed (possibly tens of seconds); the other cores come from jsDelivr. Once downloaded it is cached and never downloaded again.

**A core is unavailable?**
Cores that are not integrated never appear in the list; integrated cores show "Ready" once downloaded on demand. If a download fails, retry or pick another core.

**Watch together keeps showing "Connecting" / "Connection failed"?**
Public brokers may be blocked by your network or firewall, or may be temporarily rate-limited. You can change the "chat server" under Settings → Watch together, or keep the default (it falls back to the next one automatically). An unavailable chat service does not affect normal playback.

**Importing a backup says "Wrong key or corrupt backup file"?**
Make sure the key matches the one used at export exactly; an unsupported version, a corrupt file or a missing GZIP compression all produce the same message. It is best to export a fresh backup with the current version and then import that.

**Black screen / endless buffering?**
Usually the stream (m3u8) has expired or the network is restricted — try another line or episode, and also try switching the player core.

**Where is my data stored?**
Everything is kept in the local browser (localStorage / IndexedDB / Cache Storage) and never uploaded to any server. Clearing the browser data clears favorites, history, model caches and so on as well.

**How do I add a data source?**
Edit the `DEFAULT_SOURCES` array in `index.html` and add an API address using the same protocol (then run `python3 tools/build_tvbox_config.py`), or use Settings → Data sources → Add custom source.

---

## Development

- A purely static project with no build step: edit `index.html` / `lite.html`, clear the browser cache and refresh.
- When a data source changes: `python3 tools/build_tvbox_config.py` regenerates `tvbox.txt`, and `--check` validates it.
- Source check: `python3 tools/check_sources.py` (GitHub Actions runs it on a schedule and writes the results back to `status/`).
- Release flow: bump the version (`index.html`), update `CHANGELOG.md` and all READMEs (the 4 language versions plus the 4 CDN guides are updated together), push to main, create an annotated tag and publish the Release.
- See [CONTRIBUTING.md](CONTRIBUTING.md) for the contributing guide, [SECURITY.md](SECURITY.md) for the security policy and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) for the code of conduct.

> README update rule: the 4 language versions (Simplified Chinese / Traditional Chinese / English / 日本語) and the 4 language versions of the CDN guide must be **updated together** — either update all of them or update none.

---

## License

```
Copyright (C) 2026 silverbullet-liang

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU Affero General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU Affero General Public License for more details.

You should have received a copy of the GNU Affero General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
```

AGPL requirement: anyone who provides this program (or a modified version of it) as a service over a network must likewise publish its complete source code under the AGPL.

## Star history

<a href="https://star-history.com/#silverbullet-liang/tvbox-web&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=silverbullet-liang/tvbox-web&type=Date&theme=dark">
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=silverbullet-liang/tvbox-web&type=Date">
    <img alt="Star History" src="https://api.star-history.com/svg?repos=silverbullet-liang/tvbox-web&type=Date">
  </picture>
</a>
