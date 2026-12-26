# TVBox Web CDN 使用說明

[简体中文](README.cdn.md) · [**繁體中文**](README.cdn.zh-TW.md) · [English](README.cdn.en.md) · [日本語](README.cdn.ja.md)

CDN 上能拿到什麼、怎麼調。播放器整站說明見 [README.md](README.md)。

授權：`AGPL-3.0-or-later`。CDN 檔案與儲存庫同源，版本號與 [Release](https://github.com/silverbullet-liang/tvbox-web/releases) 一致。

> 說明：`dist/` 下的元件庫與 SDK 是 **v2.0.0** 版本建置（功能為 Pro 版的子集）。Pro 版整站（`index.html`）已迭代到 v3.5.4，新增的播放器核心選擇、字幕／即時字幕、廣告略過、整集下載、線上字幕等功能以 [README.md](README.md) 為準。`dist/` 內檔名有兩套：現名 `tvbox-web*` 與舊名 `tvbox-center*`，內容相同。

---

## 1. 可用資源

| 檔案 | 說明 | 大小 |
| --- | --- | --- |
| `dist/tvbox-web.min.js` | 元件庫（壓縮），已內嵌 hls.js 與 mqtt.js | 約 1.07 MB |
| `dist/tvbox-web.js` | 元件庫（原始碼） | 約 1.08 MB |
| `dist/tvbox-sdk.min.js` | 採集介面 SDK（壓縮） | 約 6 KB |
| `dist/tvbox-sdk.js` | 採集介面 SDK（原始碼） | 約 10 KB |
| `index.html` | Pro 版整站（全功能） | 約 650 KB |
| `lite.html` | Mini 版整站（輕量） | 約 195 KB |
| `tvbox.txt` | TVBox 通用設定（JSON，內建 22 條資料來源） | 約 4.9 KB |
| `promo.html` | 宣傳頁 | 約 43 KB |
| `status/index.html` | 來源狀態頁 | — |

元件庫自帶 hls.js 1.7.3 與 mqtt.js 5.15.1，**不需要再引其他 CDN**。只有投放用的 Cast SDK 由瀏覽器從 Google 官方位址載入（Google 不提供可自託管的穩定副本）。Iconify 圖示、MiSans 字型按需從 CDN 載入。

### 取法

```html
<!-- 鎖定版本（推薦） -->
https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@v2.0.1/dist/tvbox-web.min.js

<!-- 跟隨 main -->
https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@main/dist/tvbox-web.min.js

<!-- GitHub raw 備援 -->
https://raw.githubusercontent.com/silverbullet-liang/tvbox-web/main/dist/tvbox-web.min.js
```

jsDelivr 會再壓一次 gzip / brotli，實際傳輸約 300 KB。`raw.githubusercontent.com` 的 `Content-Type` 為 `text/plain`，作為 `<script src>` 引用可用，但沒有 CDN 的快取與加速。

---

## 2. 元件庫：TVBox.mount()

```html
<div id="tvbox-app" style="height:100vh"></div>
<script src="https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@v2.0.1/dist/tvbox-web.min.js"></script>
<script>TVBox.mount('#tvbox-app');</script>
```

容器必須有高度（`height` 或 `min-height`），內部依百分比佈局；全螢幕播放器會覆蓋整個視口。

### 參數

```js
const app = TVBox.mount('#tvbox-app', {
  sources: [
    {
      key: 'lzi',                                         // 唯一識別，進歷史/收藏的鍵
      name: '量子資源',                                    // 顯示名稱
      api: 'https://cj.lziapi.com/api.php/provide/vod/',   // MacCMS v10 介面，末尾斜線可省略
      type: 1,                                            // 1 = 影視，預設 1
      enabled: true,                                      // 是否啟用
      search: true,                                       // 參與伺服器端搜尋
      cors: false                                         // false = 已知無 CORS，自動模式直接走代理
    }
  ],
  theme: 'purple'                                         // purple | yellow | green | blue
});
```

| 參數 | 類型 | 預設 | 說明 |
| --- | --- | --- | --- |
| `sources` | Array | 元件庫內建來源表 | 傳了就整套替換內建來源 |
| `theme` | String | 本機已儲存 | 初始配色 |

### 回傳值

```js
app.id;           // 'tvbox-root'
TVBox.version;    // '2.0.0'
TVBox.unmount();  // 卸載，可再次 mount
```

一頁只支援一個實例，再次 `mount` 會先卸載上一個。

### 內建第三方函式庫（TVBoxCenter 命名空間）

聚合檔案已把 mqtt.js 與 hls.js 以 IIFE 合併進同一檔案，不產生額外 vendor 檔案，並明確暴露到統一命名空間：

```js
// 主執行緒 / Worker 均可直接使用（需先載入/importScripts 聚合檔案）
const mqtt = TVBoxCenter.mqtt;   // mqtt.js 5.15.1
const Hls  = TVBoxCenter.hls;    // hls.js 1.7.3
```

在 Web Worker 中重用的方式：

```js
const worker = new Worker(URL.createObjectURL(new Blob([`
  importScripts('https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@v2.0.1/dist/tvbox-web.js');
  const client = TVBoxCenter.mqtt.connect('wss://broker.emqx.io:8084/mqtt');
`], { type: 'application/javascript' })));
```

> 聚合檔案在 `document` 不存在（Worker）時只裝載 `TVBoxCenter.mqtt` / `TVBoxCenter.hls`，不會執行元件庫 UI。

### 元件庫包含的功能（v2.0.0）

- **首頁**：繼續觀看、熱門推薦捲動 banner（4.5 秒輪播，可左右滑，換一批）、我的收藏、為你推薦網格；資料取自內建來源首頁清單合併去重，快取 5 分鐘。
- **搜尋**：多來源並行，即時聯想（輸入 2 字以上），按 Enter 或按鈕搜尋，分頁載入更多。
- **播放器**：hls.js / 原生 HLS 自適應，線路切換，選集，進度拖曳，倍速（0.5–2x），畫面比例（自動 / 16:9 / 4:3 / 鋪滿 / 適應），全螢幕，子母畫面，投放（Chromecast）。
- **快速鍵**：空白鍵播放暫停、← → 10 秒、J L 60 秒、↑ ↓ 音量、M 靜音、F 全螢幕、Esc 退出。
- **一起看**：依作品產生房間，MQTT 聊天、線上人數、未讀角標、進度同步與跟隨、分享連結。
- **略過廣告**：三色按鈕 + 紅金配色兩路視覺判斷，命中後跳 15 秒並給出「取消」。
- **歷史 / 收藏**：本機儲存，長按卡片收藏。
- **設定**：4 套主題、來源開關、跨來源代理（自動 / 關閉 / 自訂）、播放開關、略過片頭片尾、預設倍速與畫面比例。
- **備份**：匯出 / 匯入 `.tvcbak`，AES-GCM-256 + PBKDF2（20 萬次）+ GZIP。

資料全部存在瀏覽器本機，不上傳。

### 直接下載

- [tvbox-web.js](dist/tvbox-web.js) — 原始碼版（約 1.08 MB，含 mqtt / hls）
- [tvbox-web.min.js](dist/tvbox-web.min.js) — 壓縮版（約 1.07 MB，jsDelivr 會再 gzip）

---

## 3. 採集 SDK：TVBoxSDK

只做介面請求與解析，不含 UI，壓縮後約 6 KB。封裝蘋果 CMS（MacCMS v10）標準 JSON 介面，可在任意網頁或 Node 專案中重用。

```html
<!-- jsDelivr（推薦） -->
<script src="https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@main/dist/tvbox-sdk.min.js"></script>

<!-- 鎖定版本（生產環境建議） -->
<script src="https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@v2.0.1/dist/tvbox-sdk.min.js"></script>

<!-- raw 直連網址（GitHub 直出，無 CDN 快取） -->
<script src="https://raw.githubusercontent.com/silverbullet-liang/tvbox-web/main/dist/tvbox-sdk.js"></script>
```

Node：

```js
const TVBoxSDK = require('./tvbox-sdk.js');
// Node 18+ 自帶全域 fetch
```

SDK 採用 UMD 封裝，可直接 `require`。

### 用戶端

```js
const client = TVBoxSDK.create({
  sources: [
    { key: 'lzi', name: '量子資源', api: 'https://cj.lziapi.com/api.php/provide/vod/' },
    'https://cj.ffzyapi.com/api.php/provide/vod/'      // 字串也可以
  ],
  cors: 'auto',        // auto | off | custom
  proxy: '',           // custom 時的位址，支援 {url}
  timeout: 12000
});
```

| 方法 | 說明 |
| --- | --- |
| `client.get(keyOrName)` | 取得單一來源實例 |
| `client.add(src)` | 追加資料來源 |
| `client.list(key, {page, wd, t})` | 單一來源清單 / 搜尋 |
| `client.detail(key, id)` | 單一來源詳情 |
| `client.search(wd, {page, t})` | 多來源並行搜尋，合併去重，帶 `_source` / `_sourceKey` / `_api` |
| `client.suggest(wd, limit)` | 多來源聯想 |

### 單一來源

```js
const src = TVBoxSDK.source({ api: 'https://cj.lziapi.com/api.php/provide/vod/' }, { timeout: 8000 });

await src.list({ page: 1 });     // { ok, list, total, pagecount }
await src.detail('12345');       // vod_name / vod_pic / vod_play_from / vod_play_url ...
await src.suggest('慶', 10);
src.url({ ac: 'list', pg: 1 });  // 只組裝 URL
```

### 解析與工具

```js
TVBoxSDK.parseEpisodes('第01集$https://a/1.m3u8#第02集$https://a/2.m3u8');
// [{ name, url }, ...]

TVBoxSDK.parsePlay(detail.vod_play_url, detail.vod_play_from);
// { order: ['線路1', '線路2'], groups: { 線路名: [{name,url}] } }

TVBoxSDK.parsePlayUrls(url, from);          // 相容舊介面，只回傳 groups
TVBoxSDK.pickDefaultFrom(order, groups);    // 多線路時優先 m3u8
TVBoxSDK.buildUrl(api, { ac: 'list', pg: 1 });
TVBoxSDK.proxyUrl(url, 'https://p.com/?url={url}');
TVBoxSDK.request(url, timeout);             // 裸 JSON 請求
```

### API 一覽（簡表）

| 方法 | 說明 |
| --- | --- |
| `TVBoxSDK.create({ sources, timeout })` | 建立多來源用戶端 |
| `client.search(wd, { page })` | 多來源並行搜尋，結果項附帶 `_source` / `_sourceKey` / `_api` |
| `client.suggest(wd, limit)` | 多來源聯想 |
| `client.get(keyOrName)` | 依 key 或名稱取得單一資料來源 |
| `client.add(src)` | 追加資料來源 |
| `source.list({ page, wd, t })` | 清單 / 搜尋，回傳 `{ ok, list, total, pagecount }` |
| `source.detail(vodId)` | 詳情，回傳物件或 `null` |
| `source.suggest(wd, limit)` | 聯想，回傳陣列 |
| `source.url(params)` | 組裝完整請求 URL |
| `TVBoxSDK.parsePlayUrls(playUrl, playFrom)` | 解析多線路 → `{ 線路名: [{ name, url }] }` |
| `TVBoxSDK.parseEpisodes(block)` | 解析單塊 `名稱$網址#...` |
| `TVBoxSDK.buildUrl(api, params)` | 依介面位址組裝請求 URL |

### 代理

SDK 與元件庫共用代理規則（v2.0.0 建置）：`cors: 'auto'` 時，`cors: false` 的來源直接走 `corsmirror.com`，其餘先直接連線 4 秒再備援；`custom` 用你自己的位址（`{url}` 佔位）。SDK 不做隱藏代理，需要在自有後端轉發或設 `cors: 'custom'`。

---

## 4. 直接嵌入整站

```html
<iframe
  src="https://silverbullet-liang.github.io/tvbox-web/index.html"
  style="width:100%;height:100vh;border:0"
  allow="fullscreen; autoplay; clipboard-write"
  referrerpolicy="no-referrer"></iframe>
```

`lite.html` 同理，單一來源、更輕。也可以用極簡內嵌播放器（`?embed=1`）只嵌播放畫面：

```html
<iframe
  src="https://silverbullet-liang.github.io/tvbox-web/index.html?src=ffzy&id=12345&ep=1&embed=1"
  style="width:100%;aspect-ratio:16/9;border:0"
  allow="fullscreen; autoplay">
</iframe>
```

參數說明見 [docs/url-api-and-sources.md](docs/url-api-and-sources.md)。

---

## 5. 常見問題

**跨來源報錯 / 搜尋結果為空？**
內建來源關閉了 CORS，元件庫（v2.0.0）自動走第三方代理，Pro 版整站走內建公共代理。自建部署時可在整站「設定 → 跨來源代理」選擇；SDK 需要在自有後端轉發或設 `cors: 'custom'`。

**`mount` 後一片空白？**
先看容器有沒有高度；再看主控台。元件庫只依賴瀏覽器的 `fetch` / `WebSocket` / `crypto.subtle`。

**同一個頁面掛兩個實例？**
不支援，第二次 `mount` 會卸載前一個。

**CDN 與儲存庫對不上？**
jsDelivr 對 `@main` 有快取，鎖定版本號即可，或存取 `https://purge.jsdelivr.net/gh/silverbullet-liang/tvbox-web@main/dist/tvbox-web.min.js` 刷新。

**匯出的備份打不開？**
備份需要 `crypto.subtle`，只能在 HTTPS 或 localhost 下匯出 / 匯入。

**CDN 上有字幕 / 核心 / 下載功能嗎？**
元件庫 `dist/`（v2.0.0）不包含 Pro 版 v3.x 的字幕、即時字幕、廣告模型、核心選擇、整集下載、線上字幕等新能力；這些能力目前只在 `index.html`（Pro 版）提供。需要請直接嵌入整站或參考 [README.md](README.md)。

---

## 6. 授權

AGPL-3.0-or-later。透過 CDN 引入視為使用未修改的函式庫；修改後對外提供服務需同樣開源。
