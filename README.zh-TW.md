# TVBox Web · 影視資源中心

> 一個純前端、單檔案、零建置的影視聚合播放器——**打開網頁就能看，不裝軟體、不要帳號、不依賴伺服器端。**

[![線上體驗](https://img.shields.io/badge/▶_立即體驗-線上版-2ea44f?style=for-the-badge)](https://silverbullet-liang.github.io/tvbox-web/)
[![輕量版](https://img.shields.io/badge/輕量版-lite-1565C0?style=for-the-badge)](https://silverbullet-liang.github.io/tvbox-web/lite.html)
[![宣傳頁](https://img.shields.io/badge/瞭解更多-宣傳頁-6750A4?style=for-the-badge)](https://silverbullet-liang.github.io/tvbox-web/promo.html)

![純前端](https://img.shields.io/badge/純前端-無伺服器-informational)
![單檔案](https://img.shields.io/badge/單檔案-零建置-informational)
![授權](https://img.shields.io/badge/授權-AGPL--3.0-blue)
![隱私](https://img.shields.io/badge/資料-只留本機-success)

[简体中文](README.md) · [**繁體中文**](README.zh-TW.md) · [English](README.en.md) · [日本語](README.ja.md) · [CDN 使用說明](README.cdn.md)

- 線上體驗：https://silverbullet-liang.github.io/tvbox-web/
- 原始碼儲存庫：https://github.com/silverbullet-liang/tvbox-web
- 來源狀態頁：https://silverbullet-liang.github.io/tvbox-web/status/
- 目前版本：v3.5.3
- 聯絡信箱：silverbullet_liang@qq.com
- 授權：AGPL-3.0-or-later

介面基於 Material Design 3（mdui）。下載一個 HTML 檔案，用瀏覽器打開即可搜尋、播放、字幕、下載與投放——無需後端、無需安裝依賴、無需打包。

專案提供兩個版本：

- **Pro（`index.html`，約 650 KB）** — 全功能版，22 個內建採集來源（18 個預設啟用、4 個備用預設關閉），支援播放器核心切換、字幕與即時字幕、廣告略過、整集下載、一起看、加密備份等全部能力。
- **Mini（`lite.html`，約 195 KB）** — 輕量版，互動更精簡，支援字幕匯入，適合低規裝置與快速部署。

---

## 免責聲明

> 本專案**僅供程式設計技術學習與交流**，不提供、不儲存、不託管任何影視內容。
>
> - 所有影視資料均來自**第三方公開採集介面**（蘋果 CMS / MacCMS 標準 JSON 介面），由對應介面提供方維護，與本專案作者無關。
> - 本專案是純粹的瀏覽器端介面：搜尋與播放網址**直接連線資料來源**，作者無法、也未曾干預其內容。
> - 請勿將本專案用於商業用途，或用於侵犯著作權、散布違法資訊的情境。
> - 內建介面網址僅作**技術示範**；使用者應在下載後 24 小時內自行判斷並承擔使用後果。
> - 如權利人認為相關內容侵犯其合法權益，請直接聯絡對應的**資料來源提供方**，本專案不承擔任何責任。
>
> **請支持正版，透過正規管道觀看影視內容。**

---

## 獨有功能（這個專案為什麼不一樣）

以下能力全部在瀏覽器本機完成，不需要任何自建伺服器：

### 1. 本機即時字幕（瀏覽器裡跑語音辨識）
沒有字幕的外語片也能看。音訊不出裝置，辨識在本機進行；提供 7 款模型（4 款多語系 + 3 款英文專用），依裝置效能推薦等級，首次使用下載後即可離線使用。支援「預先辨識」：用第二個靜音解碼實例提前讀取後面幾秒的音訊先算好字幕快取，播到那裡直接顯示，命中快取時延遲接近 0。詳見[字幕](#字幕)一節。

### 2. 自動略過影片內廣告
針對影片串流裡的固定模板廣告，用三路證據在本機判斷並略過：中央三色按鈕像素佔比、音訊指紋（40 維對數頻帶能量）、紅金配色佔比。逐像素判斷放進 Web Worker，不阻塞播放；略過時可「取消」回到原位置。另有可下載的**本機 ONNX 辨識模型**（模型版）可選。詳見[自動略過廣告](#自動略過廣告)。

### 3. 8 種播放器核心，按需下載、本片單獨設定
內建核心（原生 `<video>` + hls.js）、hls.js、dash.js、Shaka Player、flv.js、mpegts.js、Movi Player、pup-video-player。未就緒的核心在選擇時彈出下載進度對話框，完成後快取到瀏覽器本機並標記「已就緒」；所有核心設定都是**本片設定**，不改變全域預設。pup-video-player 直接從 GitHub Release 包經支援 CORS 的鏡像代理線上拉取、瀏覽器內解壓為本機模組載入，無需自建伺服器。第三方核心**只用它的播放能力**，自帶控制列一律隱藏，統一由本站控制層驅動。詳見[播放器核心](#播放器核心)。

### 4. 整集下載（含格式探測與轉封裝）
選集操作列的「下載本集」提供三種方式：**M3U8 → MP4**（抓取全部分片並用 ffmpeg.wasm 按需轉封裝）、**MP4 直接連結**（直接儲存原始檔案）、**WebM 邊看邊錄**（即時錄製目前畫面與聲音）。下載前依檔案標頭探測真實格式；同一集同一模式的結果存入 IndexedDB（LRU 300 MB），再次下載直接取快取。詳見[整集下載](#整集下載)。

### 5. 一起看（同一部片的即時聊天）
依影視產生房間（不同採集來源不合併），基於公開 MQTT 節點即時聊天：線上人員清單、未讀紅點、已讀同步、斷線自動重連；側欄可產生 `TVC1:` 開頭的分享字串，對方貼上或從剪貼簿即可加入，自動定位片源、線路、集數與進度。詳見[一起看](#一起看)。

### 6. 加密資料備份（.tvcbak）
一鍵把所有本機資料（收藏、設定、歷史、播放位置、頭像、暱稱、一起看開關、聊天紀錄）加密匯出為 `tvbox-backup-YYYYMMDD-HHmm.tvcbak`；匯入時輸入匯出時的密鑰即可恢復。JSON → GZIP → XOR → RC4 → AES-GCM-256，密鑰經 PBKDF2-SHA256（200000 次）派生，密鑰不儲存、不上傳。詳見[資料備份](#資料備份加密匯出--匯入)。

### 7. 線上字幕檢索（含驗證碼本機辨識）
播放器字幕面板內建線上字幕：**字幕庫（中文）**與 **OpenSubtitles** 兩個來源可勾選；字幕庫的驗證碼由瀏覽器本機辨識（int8 量化 MLP 模型，約 69 KB，不連網、不上傳驗證碼圖片），辨識通過後下載 zip 並自動取第一個字幕檔。詳見[線上字幕](#線上字幕)。

### 8. 極簡內嵌播放器、分享影視、URL 參數與偽 JSON API
- `?embed=1` 極簡內嵌播放器：首幀就是純黑播放器，只剩進度列與播放／暫停，適合 iframe 嵌入。
- 「分享」按鈕產生影視連結（可選跟隨播放設定、跟隨播放進度、極簡播放器），即時自動複製。
- 任意狀態都能用 URL 參數直達（搜尋、播放、線路、集數、倍速、畫質、字幕…）。
- 加 `api=1` 頁面不渲染介面，直接輸出 JSON（首頁流、搜尋結果、影片詳情、設定概覽）。
詳見[URL 參數、極簡內嵌播放器與偽 JSON API](#url-參數極簡內嵌播放器與偽-json-api)。

### 9. TVBox 通用設定與來源狀態頁
儲存庫自帶 `tvbox.txt`，可直接填進 TVBox / 影視倉 / OK影視 的「設定地址」；`status/` 下有來源狀態頁，由 GitHub Actions 定時實測全部來源的可用性並繪製歷史。詳見[TVBox 通用設定](#tvbox-通用設定)與[來源狀態頁](#來源狀態頁)。

### 10. 其他
純前端單檔案、8 種介面語言（简体中文 / 繁體中文 / English / 日本語 / 한국어 / Français / Deutsch / Español）、主題換色（紫 / 黃 / 綠 / 藍 + 深淺色）、播放器本片設定、畫質與位元率封頂、略過片頭片尾、長按 2x、投放（Remote Playback → Presentation → Google Cast → AirPlay 自動降級）、小視窗、鍵盤快速鍵、錯誤日誌匯出、CORS 代理配額查看。

---

## 功能對比（Pro 與 Mini）

| 能力 | Mini | Pro |
| --- | :--: | :--: |
| 內建資料來源 | 4 個 | 22 個（18 啟用 + 4 備用） |
| 多來源並行搜尋 | 支援 | 支援 |
| 搜尋聯想建議 | — | 支援 |
| 搜尋歷史（自動記錄、可一鍵清除） | 支援 | 支援 |
| 來源可用性檢測（一鍵排除失效來源） | 支援 | 支援 |
| 自訂來源 | — | 支援 |
| 跨來源代理（內建 / 關閉） | 支援 | 支援 |
| HLS 播放（hls.js） | 支援 | 支援 |
| 播放器核心選擇（8 種核心 / 按需下載 / 軟硬體解碼 / 本片單獨設定） | — | 支援 |
| 畫質切換 / 位元率上限 | 支援 / — | 支援 |
| 畫面比例 | 支援 | 支援 |
| 倍速（0.25x–5x） | 支援 | 支援 |
| 選集 / 線路切換 | 支援 | 支援 |
| 全螢幕 / 小視窗 | 支援 | 支援 |
| 鍵盤快速鍵 | 支援 | 支援 |
| 投放 | — | 支援 |
| 記憶播放位置 | — | 支援 |
| 長按 2x 倍速 | — | 支援 |
| 開啟自動全螢幕 | — | 支援 |
| 略過片頭 / 片尾 | — | 支援 |
| 播放方式（順序 / 清單循環 / 單集循環 / 隨機） | — | 支援 |
| 播放器設定僅對目前影片生效（本片設定） | — | 支援 |
| 歷史紀錄保留筆數設定 | — | 支援 |
| 首頁推薦（熱門推薦 / 換一批 / 為你推薦） | — | 支援 |
| 首頁背景預先載入（筆數可調） | — | 支援 |
| 一起看（MQTT 即時聊天 / 線上人數 / 未讀紅點 / 分享字串） | — | 支援 |
| 加密資料備份（.tvcbak 匯出 / 匯入） | — | 支援 |
| 自動略過廣告（規則版 / 模型版） | — | 支援 |
| 字幕匯入（SRT / VTT / ASS / SSA，自動辨識編碼，支援拖放） | 支援 | 支援 |
| 字幕樣式（字型 / 字級 / 描邊 / 背景 / 位置） | — | 支援 |
| 線上字幕（字幕庫 / OpenSubtitles） | — | 支援 |
| 即時字幕（本機語音辨識，7 款模型，預先辨識） | — | 支援 |
| 整集下載（M3U8 → MP4 / MP4 直接連結 / WebM 邊看邊錄 / 下載快取） | — | 支援 |
| 分享影視 / 極簡內嵌播放器 / 偽 JSON API | — | 支援 |
| 主題換色（4 色 + 深淺色） | 支援 | 支援 |
| 介面字型（宋體 / MiSans / 思源） | — | 支援 |
| 介面語言（8 種） | 支援 | 支援 |
| 個人資料（頭像 / 暱稱） | — | 支援 |
| 本機錯誤日誌（可匯出） | — | 支援 |

---

## 快速開始

### 1. 直接打開

下載 `index.html`，雙擊用瀏覽器打開。

> 部分介面不允許 `file://` 跨來源請求，部分能力（即時字幕、加密備份）需要 HTTPS 或 localhost。若搜尋無結果，請改用下方本機伺服器或部署到 HTTPS。

### 2. 本機伺服器（推薦）

```bash
python3 -m http.server 8000
```

瀏覽器存取 `http://localhost:8000/index.html`。

### 3. GitHub Pages

Fork 本儲存庫 → `Settings` → `Pages` → Source 選擇 `Deploy from a branch` → 分支 `main`、目錄 `/ (root)` → 儲存。稍後存取 `https://<你的使用者名稱>.github.io/tvbox-web/`。

### 4. 任意靜態託管

`index.html` / `lite.html` 是自包含檔案，直接放入 Nginx、物件儲存或 CDN 即可對外提供服務。

### 5. 極簡嵌入（iframe）

```html
<iframe
  src="https://silverbullet-liang.github.io/tvbox-web/index.html?src=ffzy&id=12345&ep=1&embed=1"
  style="width:100%;aspect-ratio:16/9;border:0"
  allow="fullscreen; autoplay">
</iframe>
```

`embed=1` 時頁面首幀即進入純黑播放器，只保留進度列與播放／暫停。完整參數見 [docs/url-api-and-sources.md](docs/url-api-and-sources.md)。

---

## 使用說明

1. **首頁** — 熱門推薦（可「換一批」）、歷史紀錄、我的收藏；底部導覽「首頁 / 搜尋 / 設定」。
2. **搜尋** — 輸入片名，多個資料來源並行回傳結果，結果依來源分欄，可切換線路；輸入框為空時顯示搜尋歷史。點卡片查看詳情。
3. **詳情與選集** — 選擇線路與集數進入播放器；選集操作列有「播放 / 收藏 / 下載 / 分享」。
4. **播放** — 進度列、播放／暫停、畫質、畫面比例、倍速、投放、選集、字幕、播放器設定、全螢幕、小視窗、一起看。
5. **收藏 / 歷史** — 心形按鈕收藏；播放過的內容自動進入歷史；收藏與歷史各有整頁清單（支援清除）。
6. **設定** — 頂端有設定搜尋；頁面依「常用 / 功能 / 其他」三組卡片分組（播放器設定、資料來源、字幕、外觀與語言、首頁與預先載入、一起看與個人資料、廣告辨識、備份與紀錄、帳戶與條款、關於、資料管理）。

### 鍵盤快速鍵

| 按鍵 | 功能 |
| --- | --- |
| `空白鍵` / `K` | 播放 / 暫停 |
| `←` / `→` | 倒轉 / 快轉 10 秒 |
| `J` / `L` | 倒轉 / 快轉 60 秒 |
| `↑` / `↓` | 音量 + / − |
| `M` | 靜音切換 |
| `F` | 全螢幕 / 退出全螢幕 |
| `Esc` | 關閉 / 退出全螢幕 |
| `P` / `N` | 上一集 / 下一集 |
| `0` – `9` | 跳轉到 0% – 90% |
| `>` / `<` | 加速 / 減速 0.25x |
| `E` | 切換選集面板 |


## 資料來源

### 內建來源

共 22 個採集來源（蘋果 CMS / MacCMS 標準 JSON 介面），其中 **18 個預設啟用**、**4 個備用預設關閉**，另有 1 個標籤為「首頁」的豆瓣資源來源：

| 啟用（18） | 備用預設關閉（4） |
| --- | --- |
| 非凡資源、紅牛資源、無盡資源、魔都資源、U 酷資源、360 資源（新網域）、360 資源（舊網域）、愛劇資源、金鷹資源、電影天堂採集、虎牙資源、速播採集、木子資源、非凡影視 TV、暴風備用線、愛奇藝資源、紅牛資源（新網域）、金鷹資源（新網域） | 火狐資源、魔都採集、光速資源、JAC 資源 |

來源清單保存在 `index.html` 的 `DEFAULT_SOURCES`，每個來源被標記為「綜合 / 短劇 / 體育 / 動漫 / 首頁」等分類；可在「設定 → 資料來源」單獨開關，點開各來源旁的說明可看到其 key。

- **豆瓣資源**：標籤為「首頁」，是首頁專屬來源，只出現在資料來源開關與「首頁推薦來源」選擇裡，不參與搜尋；點它的推薦片會帶片名跳到搜尋頁，由其他啟用來源去找片源。取數走豆瓣 rexxar 介面的“正在上映”集合（JSONP）。
- **子來源顯示原始線路名稱**：播放頁的線路標籤使用介面 `vod_play_from` 回傳的原始線路名稱（如 `feifan`、`ffm3u8`），重名自動加序號。

### 來源可用性檢測

設定 → 資料來源 →「檢測全部來源」：逐來源實測取數（預設關鍵字「慶餘年」，會涵蓋所有來源，包括已停用的），結果記在本機，可「重設狀態」。直接連線不通時自動走內建代理；兩條都不通會自動停用該來源。檢測通過直接連線命中的來源會被標記為「直接連線」，後續優先直接連線。

### 跨來源代理

內建來源均不送出 CORS 回應標頭，瀏覽器直接連線會被攔，取數由內建代理接管（內建兩個公開 CORS 代理，失敗自動切換）：

- **內建代理（預設）**：未檢測過的來源直接走代理；檢測確認可直接連線的來源才先直接連線，省一次代理往返。
- **關閉**：只直接連線，適合自建了同源反向代理的場合；關閉後內建來源搜尋會沒有結果。
- 「設定 → 網路與代理 → CORS 代理配額」可查看公共代理剩餘額度。
- 代理只轉發 API 請求（清單與詳情），影片 m3u8 與 ts 分片仍直接連線。

### 自訂來源

「設定 → 資料來源 → 新增自訂來源」：填入名稱與 CMS 採集介面網址（形如 `https://example.com/api.php/provide/vod/`）。要求介面回傳標準結構 `{code:1, list:[{vod_id, vod_name, ...}]}`，網址以 `http://` 或 `https://` 開頭。與內建來源同 key 時視為覆寫；自訂來源保存在本機瀏覽器（不隨儲存庫同步），參與搜尋與首頁；點來源列右側「移除」可刪除。

### 來源狀態頁

https://silverbullet-liang.github.io/tvbox-web/status/ 由 GitHub Actions（`source-check.yml`，每 30 分鐘）執行 `tools/check_sources.py` 實測所有來源並寫回 `status/status.json`、`status/history.json`：顯示每個來源的狀態（ok / empty / fail）、耗時、HTTP 狀態、DNS 與 SSL 檢測結果及歷史走勢。儲存庫另有 `dns/index.html`（DNS 解析檢測展示頁）。

> 來源站隨時可能失效或換網域；本儲存庫隨版本調整清單，不承諾長期可用。

---

## 搜尋

- **多來源並行搜尋**：輸入關鍵字後，所有啟用的來源並行請求，單一來源回傳即上畫面，不等最慢的來源；結果依來源分欄，可切換線路。
- **搜尋聯想**：輸入時給出聯想建議。
- **搜尋歷史**：自動記錄，可一鍵清除；輸入框為空時顯示。
- **搜尋框辨識一起看分享**：貼上 `TVC1:` 分享字串時提示「偵測到一起看分享，按 Enter 加入」，按 Enter 才解析。
- 搜尋頁底部為空狀態提示「輸入關鍵字開始搜尋 / 支援多個採集來源同時搜尋」。

---

## 首頁

- **熱門推薦**（可「換一批」）與「為你推薦」，支援關閉（「首頁推薦」開關；關閉後首頁只保留歷史紀錄與收藏，也不請求推薦資料）。
- **首頁推薦來源**：選擇首頁取數用哪個來源；「首頁」標籤的來源（如豆瓣資源）點片名會跳到搜尋頁。
- **背景預先載入**：閒置時預取首頁推薦每部第一集的前幾秒（序列進行，每筆間隔 0.8 秒，可設預先載入筆數，預設 4 部；關掉即停止）。
- **歷史紀錄**與**我的收藏**區塊（含整頁清單與清除）。

---

## 詳情與選集

- 詳情頁顯示片名、封面、簡介、類型、年份、備註等；選擇線路（依介面原始線路名稱）與集數。
- 選集操作列的三個按鈕：**播放 / 收藏 / 下載**，外加**分享**。
- 「選了片子還沒選集」時可以按集跳轉；播放時播放器內也有選集面板（`E` 鍵開啟）。

---

## 播放器

### 控制列與進度

- 播放／暫停、進度列（8px 高、圓點常顯）、時間顯示、畫質、畫面比例、倍速、投放、選集、字幕、播放器設定、全螢幕、小視窗、一起看、關閉。
- 時間顯示格式：不足 1 小時為 `分:秒`，滿 1 小時為 `時:分:秒`，滿 1 天為 `天:時:分:秒`。
- 暫停時畫面中央顯示「點擊播放」；載入時顯示訊號鎖定動畫、已用時間、速度與進度列。
- 中央播放按鈕會在點擊後先變「播放中」再淡出。

### 播放設定（全部為「僅本片設定」）

播放器設定對話框內寫明：「以下設定僅對目前影視生效並自動快取，不會改變設定頁裡的通用預設；換一部影視自動恢復該片的設定」，並可一鍵「恢復本片預設（清除本片設定）」。項目包括：

- **播放方式**：順序播放 / 清單循環 / 單集循環 / 隨機播放
- **播放行為**：記憶播放位置（同一集再次開啟自動續播）、長按倍速（橫向左／右半螢幕長按 2x）、開啟自動全螢幕、**略過片頭 / 略過片尾**（0–120 秒，階進）
- **倍速**：0.5x / 0.75x / 1x / 1.25x / 1.5x / 2x（控制列另有 0.25x–5x 全檔位）
- **畫面比例**：自適應 / 16:9 / 4:3 / 1:1
- **畫質**：自動 / 最高 / 1080P / 720P / 480P / 最低（依想要的清晰度封頂，不會頂到更高檔）
- **位元率上限**：不限 / 8 Mbps / 4 Mbps / 2 Mbps / 1 Mbps / 512 kbps（與畫質共同生效，取更嚴格者）
- **播放器核心** 與 **解碼模式**（見下節）

設定頁的「通用設定 · 所有影視預設」提供這些項目的全域預設值（預設播放方式、預設倍速、預設畫面比例、預設畫質、位元率上限、略過片頭/片尾、預設播放器核心、預設解碼模式，以及同樣的播放行為開關）。

### 投放

依 Remote Playback → Presentation → Google Cast → AirPlay 順序自動降級；桌面 Chrome 走 Cast SDK，Safari 走 AirPlay。

### 分享影視

播放器選集操作列「下載」旁的「分享」按鈕彈出對話框，三個可勾選項：跟隨播放設定、跟隨播放進度、極簡播放器；每次切換即時產生連結並自動複製，也可點「複製連結」手動複製。

---

## 播放器核心

設定頁可選「預設播放器核心」「預設解碼模式」，播放器設定內按本片切換；**核心選擇只在已接入的核心裡展示**（未接入項不顯示）。

| 核心 | 說明 | 適用類型 | 能力摘要 |
| --- | --- | --- | --- |
| 內建核心 | 原生 `<video>` + hls.js（HLS 點播/直播），無需下載 | hls / file | HLS、多音軌、WebVTT、CEA-608/708；無 SSA/ASS、PGS |
| hls.js | HLS 分片轉封裝 MSE（與內建核心同源） | hls | HLS、多音軌、WebVTT、CEA-608/708、IMSC1 |
| dash.js | MPEG-DASH 參考實作（MSE + EME） | dash | DASH、MSS、WebVTT/TTML、多音軌、DRM |
| Shaka Player | Google 開源，DASH + HLS 統一支援 | dash / hls | DASH、HLS、多音軌、WebVTT、DRM、PiP、截圖 |
| flv.js | FLV 轉封裝 MSE（HTTP-FLV / WS-FLV） | flv | FLV、H.264、AAC/MP3 |
| mpegts.js | MPEG-TS / FLV 轉封裝 MSE（低延遲直播） | ts / flv | MPEG-TS、FLV、H.264/H.265、AAC/Opus/FLAC/AC-3 |
| Movi Player | WebCodecs 優先 + FFmpeg WASM 軟解，獨立 `<movi-player>` 元素 | hls / dash / file / ts | MP4/MKV/WebM/MOV/TS、HLS/DASH、H.264/HEVC/AV1/VP9、多音軌、SRT/VTT/PGS、DRM、PiP、截圖 |
| pup-video-player | FFmpeg WASM + WebCodecs 硬解，獨立 `<pup-video>` 元素 | file / ts / flv | MP4/MKV/TS/AVI、H.264（WebCodecs）/ HEVC（FFmpeg WASM）、變速 |

- **按需下載與快取**：未就緒的核心在選擇時彈出下載進度對話框（進度百分比），完成後自動標記「已就緒」並快取（Cache Storage + localStorage），再次使用無需重新下載；對話框為頁面頂層顯示，在設定頁與播放器設定中都能正常彈出。
- **解碼模式**：Movi Player 支援「自動（硬解優先）」與「強制軟解（WASM）」兩種解碼模式。
- **第三方核心只用播放**：Movi Player 與 pup-video-player 只用於解碼與渲染畫面，隱藏各自自帶的控制列，播放控制統一使用本站控制層（進度、播放／暫停、倍速、選集、畫面比例等）；關閉播放器後恢復原生 `<video>`。
- **pup-video-player 的載入方式**：從 GitHub Release 的 `pup-player-bundle` 包經支援跨來源讀取的鏡像代理線上拉取（`gh-proxy.com` / `gh.ddlc.top`），用 fflate 在瀏覽器內解壓，只保留 `pup-player.js`、demux/decode worker 與 `pup-core-full-st` 的 js/wasm，把內部相對參照改寫為本機 blob 網址後以 ES 模組掛載。
- 其他核心檔案由 jsDelivr 按需載入（dash.js、Shaka Player、flv.js、mpegts.js、Movi Player）。

---

## 字幕

### 本機字幕匯入

播放器控制列「字幕」面板：**一鍵匯入字幕**（`.srt` / `.vtt` / `.ass` / `.ssa`），也可以直接把檔案拖進播放器（「把 .srt / .vtt / .ass 字幕檔拖到這裡」）。編碼自動辨識（UTF-8 / UTF-16 / GBK），依作品記住，下次開啟自動掛載。可「移除目前字幕」，並調節**字幕偏移**（-1s / -0.5s / +0.5s / +1s / 重設，階進 0.5s）。

### 字幕樣式

設定 → 字幕 → 字幕樣式：

- **字型**：宋體（系統字型）/ MiSans / 思源（按需從 CDN 載入）
- **配色**：白字黑邊（適合亮畫面）/ 黑字白邊（適合暗畫面）
- **字級**、**描邊粗細**、**背景透明度**、**距畫面底部**
- 含即時預覽（「這是一行字幕預覽」），改完立即生效，播放器內同步；可「重設字幕外觀」。

### 線上字幕

字幕面板「線上字幕」可勾選兩個來源：**字幕庫（中文）** 與 **OpenSubtitles**。輸入搜尋詞、點「搜尋」，結果顯示在清單裡，點選即可載入。

- 字幕庫（zimuku）的驗證碼由瀏覽器本機辨識：模型為 int8 量化 MLP，存放在儲存庫 `models/digits.int8.json`（約 69 KB），頁面啟動時非同步載入並預熱，推論不連網、不上傳驗證碼圖片；辨識後自動下載 zip 並取第一個字幕檔。
- OpenSubtitles 走公開檢索介面。
- 隱私提示：檢索會向 OpenSubtitles 送出片名關鍵字與字幕下載請求，對方可見你的 IP 與查詢片名；字幕著作權歸原作者或字幕組，本專案只做檢索與本機快取，不儲存、不託管、不修改字幕檔。

### 即時字幕（本機語音辨識）

音訊在本機辨識，音軌不出瀏覽器。設定 → 字幕 → 即時字幕：

- **辨識模型**（首次使用時下載，之後離線可用）：7 款模型，4 款多語系 + 3 款英文專用。

| 模型 | 體積 | 語言 | 適用 |
| --- | --- | --- | --- |
| Whisper Tiny | 41.6 MB | 中 / 英 / 日 / 粵 | 手機、舊電腦 |
| Whisper Base | 76.0 MB | 中 / 英 / 日 / 粵 | 多數裝置 |
| Whisper Small | 240.2 MB | 中 / 英 / 日 / 粵 | 桌面端，粵語建議這檔起 |
| Whisper Medium | 742.8 MB | 中 / 英 / 日 / 粵 | 桌面大記憶體 |
| Whisper Tiny (English) | 41.0 MB | 英 | 只看英文內容 |
| Whisper Base (English) | 75.4 MB | 英 | 英文內容為主 |
| Whisper Small (English) | 239.6 MB | 英 | 英文長句、口音 |

- **裝置評分與推薦**：應用會依 CPU 核心數、記憶體、WebGPU 支援與是否行動裝置評分並標註推薦等級（下載過程顯示百分比、速度與體積，快取可隨時刪除）。
- **辨識語言**：自動 / 中文 / 英語 / 日語 / 粵語；「自動」預設依中文辨識，看外語片請手動指定；粵語依中文轉寫；辨識結果統一轉簡體。英文專用模型忽略此項。
- **預先辨識（推薦）**：用第二個靜音解碼實例讀取「播放位置 + n 秒」的音訊先算好字幕快取，播到那裡立即顯示；關閉後回退即時辨識。
- **預先辨識提前量**：1–10 秒（預設 6 秒）；辨識視窗固定 2.5 秒，n 減 2.5 就是留給辨識的餘裕，建議 5 秒以上。
- **進播放器自動開啟**：模型就緒後開啟影片即開始辨識。
- 推論函式庫來自 jsDelivr，模型權重來自魔搭社群（ModelScope），不使用 HuggingFace。即時字幕需要 HTTPS 或 localhost 環境。

---

## 自動略過廣告

針對影片串流內的固定模板廣告，用三路證據在本機判斷並略過：

- **中央三色按鈕**：藍 / 黃 / 綠像素佔比，權重 0.40；
- **音訊指紋**：40 維對數頻帶能量，與內建模板算餘弦，權重 0.40；
- **紅金配色**：全畫面紅色與金色佔比，權重 0.20。

逐像素判斷在 Web Worker 中執行，主執行緒只負責抽幀、音訊特徵與狀態機，不阻塞播放。略過時提示「已略過廣告」，可點「取消」回到原位置；取消後本集不再自動略過；連續略過多位時會暫停自動略過一段時間。預設開啟，設定路徑：**設定 → 廣告辨識**。

設定 → 廣告辨識還有：

- **檢測程式**：「規則版」（依畫面色彩與音訊能量判斷，零下載）、「模型版」（本機跑 ONNX 模型，需下載一次）；
- **辨識模型**：模型清單（silver-adskip 系列）可選，依裝置的算力推薦量化檔，顯示大小與場景標籤，下載進度與快取；可按需切換；
- **判定閾值**（50%–99%，預設 85%）：機率高於該值才提示，模型只輸出機率，是否略過仍由程式決定。

限制：只涵蓋目前模板，換皮後需要更新基準；賭場題材影視可能誤判；Safari 原生 HLS 可能只有視覺判據。原理、閾值與模板更新方法見 [docs/adskip.md](docs/adskip.md)。

---

## 整集下載

播放器選集操作列「下載本集」，點開有三個選項：

- **M3U8 → MP4**：抓取全部分片並轉封裝（ffmpeg.wasm 按需載入，`-c copy` 不重新編碼）；
- **MP4 直接連結**：直接下載原始檔案；
- **WebM 邊看邊錄**：即時錄製目前畫面與聲音，畫面左上顯示「錄製中 / 計時 / 大小 / 停止」。

其他細節：

- 下載前依檔案標頭探測真實格式（MP4 / TS / Matroska / FLV / M3U8），不只看 URL 副檔名，避免下載後副檔名與實際格式不符。
- **下載快取**：同一集同一模式的下載結果存入 IndexedDB（LRU 上限 300 MB），再次點擊直接儲存；下載面板顯示快取狀態並提供「清快取」；「清除所有本機資料」會一併清空。
- 下載面板有進度顯示與「關閉」；下載失敗原因進入本機錯誤日誌。

---

## 一起看

播放控制右下角的「一起看」按鈕（帶未讀數字角標）開啟聊天側欄：

- **房間依影視隔離**：`sourceKey + "::" + vodId` 雜湊成 `roomHash`，同一影片的不同採集來源不會合併，不同集數 / 線路共用同一個房間。
- **連線**：內建 4 個公開 MQTT 節點（EMQX 中國節點、HiveMQ、HiveMQ 備線、EMQX 官方），無需帳號；目前節點連不上會自動換下一條；也可在設定 → 一起看「聊天伺服器」裡選擇。首次點擊「一起看」時建立 Web Worker，後續重用。
- **狀態**：已連線 / 正在連線 / 連線失敗；斷線自動重連。聊天服務不可用時只影響側欄，不阻塞播放。
- **線上人數**：點擊「線上使用者」展開線上使用者清單（自己置頂並標註，同一使用者多分頁只計一人）。
- **未讀紅點**：關閉側欄後仍可在背景接收目前影視訊息（可關閉），按鈕右上角顯示未讀數字。
- **已讀同步**：只有其他用戶端開啟側欄並渲染訊息後才回 ACK；重連後依目前房間做一次增量同步（最多 200 筆）。
- **限制**：單則訊息最多 500 字，發送間隔 1.2 秒；每個影視本機保留最近 200 筆。公開 Broker 上的訊息對任何知道 Topic 的人可見，**請勿傳送敏感資訊**。
- **設定項**：一起看功能（總開關）、背景一起看監控、一起看紅點提示、聊天伺服器、從剪貼簿開啟一起看。
- **個人資料**：頭像（預設產生像素頭像，可上傳覆寫）、名稱（1–16 個字元）——顯示在聊天裡。

### 分享與加入

側欄左下角「分享」會產生 `TVC1:` 開頭的分享字串（JSON → deflate-raw → base64url），並寫入剪貼簿（自動複製失敗時彈出「手動複製分享內容」）。

- 頁面載入 / 視窗重新聚焦時自動檢查剪貼簿第一筆；
- 貼到搜尋框時提示「偵測到一起看分享，按 Enter 加入」，按 Enter 才解析；
- 在頁面其他位置貼上、或設定頁點「從剪貼簿開啟一起看」也可以加入。

分享會切換到對應資料來源、載入影視詳情、定位線路與集數、跳轉分享時的播放進度、進入全螢幕並開啟側欄。若目前正在播放其他內容，會先確認再切換。

---

## 資料備份（加密匯出 / 匯入）

設定 → 資料備份：

- **一鍵匯出所有資料**：輸入密鑰並再次確認，產生 `tvbox-backup-YYYYMMDD-HHmm.tvcbak`。
- **匯入備份資料**：選擇 `.tvcbak` 檔案並輸入匯出時的密鑰；確認後恢復。

備份涵蓋收藏、設定、歷史、播放位置、頭像、暱稱、一起看開關、聊天紀錄。檔案格式：

```text
magic(8) "TVCBAK1\0" | version(1) | flags(1) | salt(16) | iv(12) | AES-GCM ciphertext
```

加密流程：JSON → UTF-8 → **GZIP** → XOR → RC4 → **AES-GCM-256**。密鑰經 PBKDF2-SHA256（200000 次）派生 64 位元組，分別用作 AES / RC4 / XOR 密鑰；AES-GCM 的 additionalData 綁定檔案標頭，防竄改。

> 密鑰不會儲存、不會上傳，也不會寫入日誌。密鑰遺失將無法恢復備份。備份檔案包含聊天紀錄與個人資料，請妥善保管。
>
> 匯出 / 匯入需要瀏覽器支援 `CompressionStream`（GZIP）與 WebCrypto，並透過 **HTTPS 或 localhost** 存取。

---

## 外觀、語言與設定

### 主題與字型

- **配色**：紫 / 黃 / 綠 / 藍 四套主題色，自動跟隨系統深淺色（Material 3 調色盤）。
- **介面字型**：全域生效（宋體用系統字型；MiSans / 思源按需從 CDN 載入）。
- **介面語言**（8 種）：简体中文、繁體中文、English、日本語、한국어、Français、Deutsch、Español。
- **字幕字型**：宋體 / MiSans / 思源（與介面字型分開設定）。

### 設定頁結構

設定頁依使用頻率分三組卡片，並有設定搜尋（快速詞：倍速、畫質、字幕、資料來源、代理、外觀、語言、快速鍵）：

- **常用**：個人資料、一起看、資料備份、歷史紀錄
- **功能**：通用設定（所有影視預設）、外觀、字幕樣式、即時字幕、廣告辨識、首頁、資料來源、跨來源代理、快速鍵
- **其他**：帳戶與條款（隱私政策、免責聲明、使用者協議）、網路與代理（CORS 代理配額查看）、錯誤日誌（本機錯誤日誌，自動記錄搜尋、播放、下載等失敗原因，最多 200 筆，可匯出 / 查看 / 清除）、資料管理（重設設定、清除所有本機資料）、關於

### 個人資料

- 頭像：預設產生像素頭像，可上傳覆寫（更換 / 預設）
- 名稱：1–16 個字元

### 歷史紀錄保留筆數

可選 20 / 50 / 100 / 200 / 500 / 不限（預設 50 筆）。

### 資料管理

- **重設設定**：恢復主題、播放器、資料來源開關等偏好到預設；保留收藏、歷史、搜尋歷史與條款同意。
- **清除所有本機資料**：刪除本機全部設定、收藏、歷史、模型快取與條款同意紀錄，恢復到首次開啟狀態（不可復原）。

### 本機錯誤日誌

自動記錄搜尋、播放、下載等失敗原因，最多 200 筆；可查看詳情、清除或匯出。

### 關於

版本號、原始碼儲存庫入口、來源狀態頁入口、聯絡作者（mailto:silverbullet_liang@qq.com）。

### 隱私

所有搜尋、播放紀錄、收藏、設定、字幕與模型快取都在瀏覽器本機（localStorage / IndexedDB / Cache Storage），不上傳任何伺服器。會對外發起的請求只有：採集來源介面與 CORS 代理、MQTT 聊天節點、線上字幕服務（字幕庫 / OpenSubtitles）、模型與字型 CDN（jsDelivr / ModelScope）、投放協定。詳細條款見站內「隱私政策」「免責聲明」「使用者協議」（均有 8 種語言版本）。

---

## URL 參數、極簡內嵌播放器與偽 JSON API

頁面網址後可用 `?` 參數直接進入某個狀態，參數可任意組合；目前介面會即時寫回網址列（`history.replaceState`，不產生多餘歷史紀錄；`api=1` 與 `embed=1` 模式不改寫網址）。`src` 既可以是來源 key，也可以直接是完整 CMS 採集介面網址（本次工作階段暫時生效）。

| 參數 | 作用 | 範例 |
|---|---|---|
| `q` | 搜尋關鍵字，自動切到搜尋頁並檢索 | `?q=慶餘年` |
| `page` / `view` | 指定頁面：`home` / `search` / `settings` / `player` | `?page=settings` |
| `src` + `id` | 播放指定來源（或介面 URL）的指定影片 | `?src=ffzy&id=12345` |
| `playurl` | 直接播放網址，優先高於 `src`+`id` | `?playurl=https%3A%2F%2F...m3u8` |
| `ep` | 第幾集，從 1 開始 | `&ep=2` |
| `playfrom` | 指定線路名稱 | `&playfrom=線路一` |
| `pos`（同義 `position` / `start`） | 從指定秒數開始播放 | `&pos=90` |
| `name` | 詳情介面無片名時的備用標題 | `&name=慶餘年` |
| `ratio` | 畫面比例：`auto` / `16-9` / `4-3` / `1-1` | `&ratio=16-9` |
| `speed` | 倍速，0.25–5 | `&speed=1.5` |
| `quality` | 畫質：`auto` / `min` / `max` / 高度數字 | `&quality=720` |
| `bitrate` | 位元率上限（kbps） | `&bitrate=2000` |
| `playmode`（同義 `mode`） | `sequence` / `loop` / `repeat-one` / `random` | `&playmode=random` |
| `sub` | 直接字幕檔案連結 | `&sub=https%3A%2F%2F...srt` |
| `subapi` | 字幕介面：`zimuku` / `os` / `both` | `&subapi=zimuku` |
| `subq` | 搜尋字幕用的關鍵字 | `&subq=慶餘年` |
| `subn` | 取第幾個搜尋結果，從 1 開始 | `&subn=2` |
| `substyle` | 預設集名稱（`small` / `normal` / `large` / `cinema`）或 JSON | `&substyle=large` |
| `suboffset` | 字幕時間偏移（秒，-30–30） | `&suboffset=1.5` |
| `embed` | 極簡內嵌播放器模式 | `&embed=1` |

播放與字幕類參數只作用於本次開啟，不改寫本機設定；`api=1` 偽 JSON API 優先於 `playurl`、`src`+`id`、`q`、`page`。

### 極簡內嵌播放器（`embed=1`）

開啟即自動播放（被瀏覽器禁止有聲自動播放時自動靜音重試），首幀即純黑播放器檢視，不閃現首頁；介面只保留底部進度列（8px 高、圓點常顯）、播放 / 暫停按鈕（46px 圓形）與時間顯示；載入時顯示訊號鎖定動畫；適配 `100dvh` 與安全區。全部參數可用，不寫回本機設定。

### 偽 JSON API（`api=1`）

在任意參數基礎上加 `api=1`，頁面不渲染介面、輸出 JSON 文字：

| 請求 | 回傳 |
|---|---|
| `?api=1&page=home` | 首頁推薦流（陣列） |
| `?api=1&page=home&src=ffzy&limit=10` | 指定來源的首頁流，限 10 筆 |
| `?api=1&q=慶餘年` | 搜尋結果，跨全部啟用來源 |
| `?api=1&q=慶餘年&src=ffzy&pg=2` | 指定來源、指定頁的搜尋結果 |
| `?api=1&src=ffzy&id=12345` | 影片詳情（含播放網址） |
| `?api=1&page=settings` | 設定概覽（來源清單、首頁來源、主題、語言） |

回傳封包固定為 `{ok, api, page, data}`，出錯時附 `error`。`data` 中每筆紀錄欄位：`id` / `name` / `pic` / `type` / `year` / `remarks` / `source` / `source_key` / `play_url`。

### 分享影視、字幕庫模型與自訂來源

- **分享影視**：選集操作列「分享」→ 三個勾選項（跟隨播放設定 / 跟隨播放進度 / 極簡播放器）；連結始終帶 `src`、`id`、`ep`、`playfrom`、`name`，每次切換即時重新產生並自動複製。
- **字幕庫驗證碼辨識模型**：`models/digits.int8.json`（約 69 KB），本機推論不連網；本機不可用時（如 `file://`）回退到 CDN 網址載入。
- **自訂來源、豆瓣資源**：見[資料來源](#資料來源)。

完整說明見 [docs/url-api-and-sources.md](docs/url-api-and-sources.md)。

---

## TVBox 通用設定

`tvbox.txt` 是一份可直接填進 TVBox / 影視倉 / OK影視「設定地址」的通用設定（TVBox 格式，JSON 內容，內建 22 條資料來源，type 1 蘋果 CMS 介面）：

- GitHub Pages：https://silverbullet-liang.github.io/tvbox-web/tvbox.txt
- jsDelivr：https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@main/tvbox.txt
- 儲存庫檔案：[tvbox.txt](tvbox.txt)

內容由 `tools/build_tvbox_config.py` 從 `index.html` 的 `DEFAULT_SOURCES` 產生；資料來源有任何增刪改都必須重新產生並隨版本更新，發版前可跑 `python3 tools/build_tvbox_config.py --check` 校驗。

---

## 元件庫與 SDK

儲存庫 `dist/` 提供兩份可重用的瀏覽器產物（基於 v2.0 版本，能力為 Pro 版的子集）：

- **元件庫 `dist/tvbox-web.js` / `tvbox-web.min.js`** — 自帶 hls.js 與 mqtt.js，`TVBox.mount(target, options)` 一行在任意頁面掛載影視中心。
- **介面 SDK `dist/tvbox-sdk.js` / `tvbox-sdk.min.js`** — 純前端零依賴的 MacCMS 採集介面封裝（搜尋、詳情、聯想、線路解析）。

引入方式、API 一覽、Worker 用法、代理與常見問題見 [README.cdn.md](README.cdn.md)。

---

## 專案結構

```
tvbox-web/
├── index.html               Pro 版（全功能，預設入口）
├── lite.html                Mini 版（輕量）
├── promo.html               宣傳頁（單檔案著陸頁）
├── mini.html                極簡入口頁
├── tvbox.txt                TVBox 通用設定（由 tools/build_tvbox_config.py 產生）
├── favicon.png              網站圖示
├── dist/                    CDN 資源（元件庫 tvbox-web(.min).js、SDK tvbox-sdk(.min).js、舊名 tvbox-center*）
├── docs/
│   ├── url-api-and-sources.md               URL 參數 / 極簡播放器 / 偽 JSON API / 資料來源
│   ├── adskip.md                            自動略過廣告原理
│   └── subtitles-and-preload-v2.1.0.md      字幕 / 即時字幕 / 預先載入方案（v2.1.0 規劃書）
├── models/
│   └── digits.int8.json      字幕庫驗證碼辨識模型（int8 量化 MLP）
├── status/                   來源狀態頁（index.html、status.json、history.json）
├── dns/                      DNS 解析檢測頁
├── legal/                    隱私政策 / 免責聲明 / 使用者協議（8 語種）
├── tools/
│   ├── build_tvbox_config.py  產生 / 校驗 tvbox.txt
│   └── check_sources.py       來源可用性檢測（GitHub Actions 呼叫）
├── .github/workflows/        source-check.yml（每 30 分鐘檢測並回寫狀態）
├── README.md                 简体中文說明（預設）
├── README.zh-TW.md           繁體中文說明
├── README.en.md              English
├── README.ja.md              日本語
├── README.cdn.md             CDN 使用說明（简体中文）
├── README.cdn.zh-TW.md / README.cdn.en.md / README.cdn.ja.md
├── CHANGELOG.md              更新日誌
├── CONTRIBUTING.md           貢獻指南
├── CODE_OF_CONDUCT.md        社群行為準則
├── SECURITY.md               安全政策
├── LICENSE                   AGPL-3.0 全文
└── .github/                  Issue / PR 範本
```

---

## 瀏覽器相容性

| 瀏覽器 | 支援情況 |
| --- | --- |
| Chrome / Edge（桌面與 Android） | 完整 |
| Safari（macOS / iOS） | 完整，投放走 AirPlay |
| Firefox | 完整，無 Chromecast 投放 |

- HLS 播放依賴 hls.js（內建核心自帶）；Safari 原生支援 HLS 會回退。
- 一起看需要 WebSocket 與 Web Worker。
- 加密備份需要 `CompressionStream`（GZIP）與 WebCrypto（Safari 16.4+），且頁面需在 **HTTPS 或 localhost** 下。
- 即時字幕需要 WebAssembly 與 HTTPS / localhost。
- 其他核心（dash.js / Shaka / flv.js / mpegts.js / Movi / pup-video）首次選用時按需下載。

---

## 常見問題

**搜尋沒有結果？**
多為介面不可用或跨來源限制。內建來源都沒有 CORS 標頭，Pro 版預設自動走內建代理；若代理也不通，說明該來源目前不可用，換來源或稍後再試；也可到[來源狀態頁](https://silverbullet-liang.github.io/tvbox-web/status/)看各來源即時狀態。

**選擇核心時彈出「下載進度」但很慢？**
pup-video-player 約 9.3 MB 的包要經鏡像代理拉取，耗時取決於代理速度（可能幾十秒）；其他核心走 jsDelivr。下載完成後會快取，下次不再下載。

**某個核心不可用？**
未接入的核心不會出現在清單裡；已接入核心按需下載後「已就緒」。若下載失敗，可重試或換一個核心。

**一起看一直顯示「正在連線」/「連線失敗」？**
公開節點可能被網路或防火牆攔截，也可能臨時限流。可在設定 → 一起看更換「聊天伺服器」，或保持預設（連不上會自動換下一條）。聊天不可用不影響正常播放。

**匯入備份提示「密鑰錯誤或備份檔案損壞」？**
請確認密鑰與匯出時完全一致；版本不支援、檔案損壞或缺少 GZIP 壓縮都會統一提示。建議先用目前版本重新匯出一份備份再匯入。

**播放黑畫面 / 一直緩衝？**
通常是片源（m3u8）已失效或網路受限，換線路或換集數再試；也可嘗試切換播放器核心。

**資料存在哪裡？**
全部保存在瀏覽器本機（localStorage / IndexedDB / Cache Storage），不上傳任何伺服器。清除瀏覽器資料會一併清空收藏、歷史、模型快取等。

**如何新增資料來源？**
編輯 `index.html` 的 `DEFAULT_SOURCES` 陣列加入同協定介面網址（改完跑 `python3 tools/build_tvbox_config.py`），或在設定 → 資料來源 → 新增自訂來源。

---

## 開發

- 純靜態專案，無需建置：直接改 `index.html` / `lite.html`、清瀏覽器快取重新整理即可。
- 資料來源有改動時：`python3 tools/build_tvbox_config.py` 重新產生 `tvbox.txt`，`--check` 校驗。
- 來源檢測：`python3 tools/check_sources.py`（GitHub Actions 定時執行並回寫 `status/`）。
- 發版流程：更新版本號（`index.html`）、`CHANGELOG.md`、全部 README（4 語言 + CDN 4 語言同步更新），推送 main、打 annotated tag、發 Release。
- 貢獻指南見 [CONTRIBUTING.md](CONTRIBUTING.md)，安全政策見 [SECURITY.md](SECURITY.md)，行為準則見 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

> README 更新約定：4 個語言版本（简体中文 / 繁體中文 / English / 日本語）與 CDN 說明的 4 個語言版本必須**一起更新**，要麼全部更新，要麼一個都不更新。

---

## 授權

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

AGPL 要求：任何透過網路向使用者提供本程式（或其修改版本）服務的，都必須同樣以 AGPL 公開其完整原始碼。

## Star 趨勢

<a href="https://star-history.com/#silverbullet-liang/tvbox-web&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=silverbullet-liang/tvbox-web&type=Date&theme=dark">
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=silverbullet-liang/tvbox-web&type=Date">
    <img alt="Star History" src="https://api.star-history.com/svg?repos=silverbullet-liang/tvbox-web&type=Date">
  </picture>
</a>
