# TVBox Web CDN Guide

[简体中文](README.cdn.md) · [繁體中文](README.cdn.zh-TW.md) · [**English**](README.cdn.en.md) · [日本語](README.cdn.ja.md)

What you can get from the CDN, and how to call it. For the full-site player documentation see [README.md](README.md).

License: `AGPL-3.0-or-later`. The CDN files come from the same source as the repository, and the version number matches the [Release](https://github.com/silverbullet-liang/tvbox-web/releases).

> Note: the component library and SDK under `dist/` are builds of version **v2.0.0** (their features are a subset of the Pro edition). The full Pro site (`index.html`) has moved on to v3.5.3; for the newer player core selection, subtitles / real-time subtitles, ad skipping, full-episode download and online subtitles, refer to [README.md](README.md). Files in `dist/` come under two sets of names: the current `tvbox-web*` and the legacy `tvbox-center*`, with identical content.

---

## 1. Available resources

| File | Description | Size |
| --- | --- | --- |
| `dist/tvbox-web.min.js` | Component library (minified), with hls.js and mqtt.js bundled in | ~1.07 MB |
| `dist/tvbox-web.js` | Component library (source) | ~1.08 MB |
| `dist/tvbox-sdk.min.js` | Collection API SDK (minified) | ~6 KB |
| `dist/tvbox-sdk.js` | Collection API SDK (source) | ~10 KB |
| `index.html` | Pro edition, full site (all features) | ~650 KB |
| `lite.html` | Mini edition, full site (lightweight) | ~195 KB |
| `tvbox.txt` | TVBox generic configuration (JSON, 22 built-in data sources) | ~4.9 KB |
| `promo.html` | Promo page | ~43 KB |
| `status/index.html` | Source status page | — |

The component library ships with hls.js 1.7.3 and mqtt.js 5.15.1, so **no other CDN needs to be included**. Only the Cast SDK used for casting is loaded by the browser from Google's official address (Google provides no stable self-hostable copy). Iconify icons and the MiSans font are loaded from CDNs on demand.

### How to fetch

```html
<!-- version pinned (recommended) -->
https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@v2.0.1/dist/tvbox-web.min.js

<!-- follows main -->
https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@main/dist/tvbox-web.min.js

<!-- GitHub raw fallback -->
https://raw.githubusercontent.com/silverbullet-liang/tvbox-web/main/dist/tvbox-web.min.js
```

jsDelivr compresses once more with gzip / brotli, so the actual transfer is about 300 KB. `raw.githubusercontent.com` serves a `Content-Type` of `text/plain`: it works as a `<script src>` reference, but without the CDN's cache and acceleration.

---

## 2. Component library: TVBox.mount()

```html
<div id="tvbox-app" style="height:100vh"></div>
<script src="https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@v2.0.1/dist/tvbox-web.min.js"></script>
<script>TVBox.mount('#tvbox-app');</script>
```

The container must have a height (`height` or `min-height`); inside it lays out in percentages. The fullscreen player covers the entire viewport.

### Options

```js
const app = TVBox.mount('#tvbox-app', {
  sources: [
    {
      key: 'lzi',                                         // unique id, the key used in history/favorites
      name: '量子资源',                                    // display name
      api: 'https://cj.lziapi.com/api.php/provide/vod/',   // MacCMS v10 API; the trailing slash is optional
      type: 1,                                            // 1 = movie/TV, defaults to 1
      enabled: true,                                      // whether it is enabled
      search: true,                                       // participates in server-side search
      cors: false                                         // false = known to have no CORS, auto mode goes straight through the proxy
    }
  ],
  theme: 'purple'                                         // purple | yellow | green | blue
});
```

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `sources` | Array | the built-in source table of the component library | passing it replaces the built-in sources entirely |
| `theme` | String | whatever is saved locally | initial color scheme |

### Return value

```js
app.id;           // 'tvbox-root'
TVBox.version;    // '2.0.0'
TVBox.unmount();  // unmount; mount can be called again afterwards
```

Only one instance is supported per page; calling `mount` again unmounts the previous one first.

### Bundled third-party libraries (TVBoxCenter namespace)

The aggregated file has mqtt.js and hls.js merged into a single file as IIFEs, producing no extra vendor files, and exposes them explicitly on a unified namespace:

```js
// usable directly from the main thread or a Worker (the bundle must be loaded / importScripts'd first)
const mqtt = TVBoxCenter.mqtt;   // mqtt.js 5.15.1
const Hls  = TVBoxCenter.hls;    // hls.js 1.7.3
```

Reusing it inside a Web Worker:

```js
const worker = new Worker(URL.createObjectURL(new Blob([`
  importScripts('https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@v2.0.1/dist/tvbox-web.js');
  const client = TVBoxCenter.mqtt.connect('wss://broker.emqx.io:8084/mqtt');
`], { type: 'application/javascript' })));
```

> When `document` does not exist (i.e. in a Worker), the aggregated file only loads `TVBoxCenter.mqtt` / `TVBoxCenter.hls` and does not run the component library UI.

### Features in the component library (v2.0.0)

- **Home**: continue watching, a scrolling banner of popular recommendations (4.5 second rotation, swipeable, refresh batch), my favorites and a "for you" grid; data comes from the home lists of the built-in sources, merged and de-duplicated, cached for 5 minutes.
- **Search**: multi-source in parallel, live suggestions (from 2 characters up), search on Enter or with the button, paginated "load more".
- **Player**: hls.js / native HLS adaptive playback, line switching, episode selection, progress dragging, speed (0.5–2x), aspect ratio (auto / 16:9 / 4:3 / fill / fit), fullscreen, picture-in-picture, casting (Chromecast).
- **Shortcuts**: Space play/pause, ← → 10 seconds, J L 60 seconds, ↑ ↓ volume, M mute, F fullscreen, Esc exit.
- **Watch together**: rooms generated per work, MQTT chat, online count, unread badge, progress sync and following, share link.
- **Ad skipping**: two visual criteria — the three-color button plus the red/gold color scheme; on a hit it jumps 15 seconds ahead and offers "Cancel".
- **History / favorites**: stored locally; long-press a card to add it to favorites.
- **Settings**: 4 themes, source switches, CORS proxy (auto / off / custom), playback switches, skip intro and outro, default speed and aspect ratio.
- **Backup**: export / import `.tvcbak`, AES-GCM-256 + PBKDF2 (200k iterations) + GZIP.

All data is stored locally in the browser and is never uploaded.

### Direct downloads

- [tvbox-web.js](dist/tvbox-web.js) — source build (~1.08 MB, includes mqtt / hls)
- [tvbox-web.min.js](dist/tvbox-web.min.js) — minified build (~1.07 MB, jsDelivr gzips it again)

---

## 3. Collection SDK: TVBoxSDK

It only performs API requests and parsing, with no UI, about 6 KB minified. It wraps the Apple CMS (MacCMS v10) standard JSON API and can be reused in any web page or Node project.

```html
<!-- jsDelivr (recommended) -->
<script src="https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@main/dist/tvbox-sdk.min.js"></script>

<!-- version pinned (recommended for production) -->
<script src="https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@v2.0.1/dist/tvbox-sdk.min.js"></script>

<!-- raw direct link (served by GitHub, no CDN cache) -->
<script src="https://raw.githubusercontent.com/silverbullet-liang/tvbox-web/main/dist/tvbox-sdk.js"></script>
```

In Node:

```js
const TVBoxSDK = require('./tvbox-sdk.js');
// Node 18+ has a global fetch
```

The SDK is wrapped as UMD and can be `require`d directly.

### Client

```js
const client = TVBoxSDK.create({
  sources: [
    { key: 'lzi', name: '量子资源', api: 'https://cj.lziapi.com/api.php/provide/vod/' },
    'https://cj.ffzyapi.com/api.php/provide/vod/'      // a plain string works too
  ],
  cors: 'auto',        // auto | off | custom
  proxy: '',           // the address used for custom; {url} is supported
  timeout: 12000
});
```

| Method | Description |
| --- | --- |
| `client.get(keyOrName)` | Get a single-source instance |
| `client.add(src)` | Append a data source |
| `client.list(key, {page, wd, t})` | Single-source list / search |
| `client.detail(key, id)` | Single-source details |
| `client.search(wd, {page, t})` | Parallel multi-source search, merged and de-duplicated, with `_source` / `_sourceKey` / `_api` |
| `client.suggest(wd, limit)` | Multi-source suggestions |

### Single source

```js
const src = TVBoxSDK.source({ api: 'https://cj.lziapi.com/api.php/provide/vod/' }, { timeout: 8000 });

await src.list({ page: 1 });     // { ok, list, total, pagecount }
await src.detail('12345');       // vod_name / vod_pic / vod_play_from / vod_play_url ...
await src.suggest('庆', 10);
src.url({ ac: 'list', pg: 1 });  // only builds the URL
```

### Parsing and utilities

```js
TVBoxSDK.parseEpisodes('第01集$https://a/1.m3u8#第02集$https://a/2.m3u8');
// [{ name, url }, ...]

TVBoxSDK.parsePlay(detail.vod_play_url, detail.vod_play_from);
// { order: ['线路1', '线路2'], groups: { 线路名: [{name,url}] } }

TVBoxSDK.parsePlayUrls(url, from);          // legacy compatibility, returns groups only
TVBoxSDK.pickDefaultFrom(order, groups);    // prefers m3u8 when there are several lines
TVBoxSDK.buildUrl(api, { ac: 'list', pg: 1 });
TVBoxSDK.proxyUrl(url, 'https://p.com/?url={url}');
TVBoxSDK.request(url, timeout);             // bare JSON request
```

### API overview (short table)

| Method | Description |
| --- | --- |
| `TVBoxSDK.create({ sources, timeout })` | Create a multi-source client |
| `client.search(wd, { page })` | Parallel multi-source search; result items carry `_source` / `_sourceKey` / `_api` |
| `client.suggest(wd, limit)` | Multi-source suggestions |
| `client.get(keyOrName)` | Get one data source by key or by name |
| `client.add(src)` | Append a data source |
| `source.list({ page, wd, t })` | List / search, returns `{ ok, list, total, pagecount }` |
| `source.detail(vodId)` | Details, returns an object or `null` |
| `source.suggest(wd, limit)` | Suggestions, returns an array |
| `source.url(params)` | Assemble the complete request URL |
| `TVBoxSDK.parsePlayUrls(playUrl, playFrom)` | Parse multiple lines → `{ 线路名: [{ name, url }] }` |
| `TVBoxSDK.parseEpisodes(block)` | Parse a single `名称$地址#...` block |
| `TVBoxSDK.buildUrl(api, params)` | Assemble the request URL from the API address |

### Proxy

The SDK and the component library share the same proxy rules (v2.0.0 build): with `cors: 'auto'`, sources with `cors: false` go straight through `corsmirror.com`, while the rest try a direct connection for 4 seconds first and then fall back; `custom` uses your own address (with the `{url}` placeholder). The SDK never uses a hidden proxy — you need to forward through your own backend or set `cors: 'custom'`.

---

## 4. Embedding the whole site directly

```html
<iframe
  src="https://silverbullet-liang.github.io/tvbox-web/index.html"
  style="width:100%;height:100vh;border:0"
  allow="fullscreen; autoplay; clipboard-write"
  referrerpolicy="no-referrer"></iframe>
```

`lite.html` works the same way, with a single source and a lighter footprint. The minimal embed player (`?embed=1`) can also be used to embed only the playback picture:

```html
<iframe
  src="https://silverbullet-liang.github.io/tvbox-web/index.html?src=ffzy&id=12345&ep=1&embed=1"
  style="width:100%;aspect-ratio:16/9;border:0"
  allow="fullscreen; autoplay">
</iframe>
```

For the parameters, see [docs/url-api-and-sources.md](docs/url-api-and-sources.md).

---

## 5. FAQ

**Cross-origin errors / empty search results?**
The built-in sources have CORS disabled, so the component library (v2.0.0) goes through a third-party proxy automatically while the Pro full site uses the built-in public proxy. For a self-hosted deployment you can choose under "Settings → CORS proxy" in the full site; the SDK needs to forward through your own backend or set `cors: 'custom'`.

**Blank page after `mount`?**
First check whether the container has a height, then look at the console. The component library depends only on the browser's `fetch` / `WebSocket` / `crypto.subtle`.

**Two instances on the same page?**
Not supported; a second `mount` unmounts the previous one.

**CDN out of sync with the repository?**
jsDelivr caches `@main`; pin the version number, or visit `https://purge.jsdelivr.net/gh/silverbullet-liang/tvbox-web@main/dist/tvbox-web.min.js` to purge it.

**An exported backup will not open?**
Backups need `crypto.subtle` and can only be exported / imported over HTTPS or localhost.

**Are subtitles / cores / downloads available on the CDN?**
The `dist/` component library (v2.0.0) does not include the new Pro v3.x capabilities such as subtitles, real-time subtitles, the ad model, core selection, full-episode download and online subtitles; those are currently only provided in `index.html` (the Pro edition). If you need them, embed the full site directly or refer to [README.md](README.md).

---

## 6. License

AGPL-3.0-or-later. Including it through a CDN counts as using the unmodified library; if you modify it and provide it as a service, you must open-source it as well.
