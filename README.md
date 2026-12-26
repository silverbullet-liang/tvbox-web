# TVBox Web · 影视资源中心

> 一个纯前端、单文件、零构建的影视聚合播放器——**打开网页就能看，不装软件、不要账号、不依赖服务端。**

[![在线体验](https://img.shields.io/badge/▶_立即体验-在线版-2ea44f?style=for-the-badge)](https://silverbullet-liang.github.io/tvbox-web/)
[![轻量版](https://img.shields.io/badge/轻量版-lite-1565C0?style=for-the-badge)](https://silverbullet-liang.github.io/tvbox-web/lite.html)
[![宣传页](https://img.shields.io/badge/了解更多-宣传页-6750A4?style=for-the-badge)](https://silverbullet-liang.github.io/tvbox-web/promo.html)

![纯前端](https://img.shields.io/badge/纯前端-无服务端-informational)
![单文件](https://img.shields.io/badge/单文件-零构建-informational)
![许可证](https://img.shields.io/badge/许可-AGPL--3.0-blue)
![隐私](https://img.shields.io/badge/数据-只留在本机-success)

[**简体中文**](README.md) · [繁體中文](README.zh-TW.md) · [English](README.en.md) · [日本語](README.ja.md) · [CDN 使用说明](README.cdn.md)

- 在线体验：https://silverbullet-liang.github.io/tvbox-web/
- 源码仓库：https://github.com/silverbullet-liang/tvbox-web
- 源状态页：https://silverbullet-liang.github.io/tvbox-web/status/
- 当前版本：v3.5.5
- 联系邮箱：silverbullet_liang@qq.com
- 许可：AGPL-3.0-or-later

界面基于 Material Design 3（mdui）。下载一个 HTML 文件，用浏览器打开即可搜索、播放、字幕、下载与投屏——无需后端、无需安装依赖、无需打包。

项目提供两个版本：

- **Pro（`index.html`，约 650 KB）** — 全功能版，22 个内置采集源（18 个默认启用、4 个备用默认关闭），支持播放器内核切换、字幕与实时字幕、广告跳过、整集下载、一起看、加密备份等全部能力。
- **Mini（`lite.html`，约 195 KB）** — 轻量版，交互更精简，支持字幕导入，适合低配设备与快速部署。

---

## 免责声明

> 本项目**仅供编程技术学习与交流**，不提供、不存储、不托管任何影视内容。
>
> - 所有影视数据均来自**第三方公开采集接口**（苹果 CMS / MacCMS 标准 JSON 接口），由对应接口提供方维护，与本项目作者无关。
> - 本项目是纯粹的浏览器端界面：搜索与播放地址**直连数据源**，作者无法、也未曾干预其内容。
> - 请勿将本项目用于商业用途，或用于侵犯版权、传播违法信息的场景。
> - 内置接口地址仅作**技术演示**；使用者应在下载后 24 小时内自行判断并承担使用后果。
> - 如权利人认为相关内容侵犯其合法权益，请直接联系对应的**数据源提供方**，本项目不承担任何责任。
>
> **请支持正版，通过正规渠道观看影视内容。**

---

## 独有功能（这个项目为什么不一样）

以下能力全部在浏览器本地完成，不需要任何自建服务器：

### 1. 本地实时字幕（浏览器里跑语音识别）
没有字幕的外语片也能看。音频不出设备，识别在本机进行；提供 7 款模型（4 款多语种 + 3 款英文专用），按设备性能推荐档位，首次使用下载后即可离线使用。支持「预识别」：用第二个静音解码实例提前读取后面几秒的音频先算好字幕缓存，播到那里直接显示，命中缓存时延迟接近 0。详见[字幕](#字幕)一节。

### 2. 自动跳过视频内广告
针对视频流里的固定模板广告，用三路证据在本地判断并跳过：中央三色按钮像素占比、音频指纹（40 维对数频带能量）、红金配色占比。逐像素判断放进 Web Worker，不阻塞播放；跳过时可「取消」回到原位置。另有可下载的**本地 ONNX 识别模型**（模型版）可选。详见[自动跳过广告](#自动跳过广告)。

### 3. 8 种播放器内核，按需下载、本片单独设置
内置内核（原生 `<video>` + hls.js）、hls.js、dash.js、Shaka Player、flv.js、mpegts.js、Movi Player、pup-video-player。未就绪的内核在选择时弹出下载进度弹窗，完成后缓存到浏览器本地并标记「已就绪」；所有内核设置都是**本片设置**，不改变全局默认。pup-video-player 直接从 GitHub Release 包经支持 CORS 的镜像代理在线拉取、浏览器内解压为本地模块加载，无需自建服务器。第三方内核**只用它的播放能力**，自带控件条一律隐藏，统一由本站控件层驱动。详见[播放器内核](#播放器内核)。

### 4. 整集下载（含格式探测与转封装）
选集操作栏的「下载本集」提供三种方式：**M3U8 → MP4**（抓取全部分片并用 ffmpeg.wasm 按需转封装）、**MP4 直链**（直接保存源文件）、**WebM 边看边录**（实时录制当前画面与声音）。下载前按文件头探测真实格式；同一集同一模式的结果存入 IndexedDB（LRU 300 MB），再次下载直接取缓存。详见[整集下载](#整集下载)。

### 5. 一起看（同一部片的实时聊天）
按影视生成房间（不同采集源不合并），基于公共 MQTT 节点实时聊天：在线人员列表、未读红点、已读同步、断线自动重连；侧栏可生成 `TVC1:` 开头的分享串，对方粘贴或从剪贴板即可加入，自动定位片源、线路、集数与进度。详见[一起看](#一起看)。

### 6. 加密数据备份（.tvcbak）
一键把所有本机数据（收藏、设置、历史、播放位置、头像、昵称、一起看开关、聊天记录）加密导出为 `tvbox-backup-YYYYMMDD-HHmm.tvcbak`；导入时输入导出时的密钥即可恢复。JSON → GZIP → XOR → RC4 → AES-GCM-256，密钥经 PBKDF2-SHA256（200000 次）派生，密钥不保存、不上传。详见[数据备份](#数据备份加密导出--导入)。

### 7. 在线字幕检索（含验证码本地识别）
播放器字幕面板内置在线字幕：**字幕库（中文）**与 **OpenSubtitles** 两个来源可勾选；字幕库的验证码由浏览器本地识别（int8 量化 MLP 模型，约 69 KB，不联网、不上传验证码图片），识别通过后下载 zip 并自动取第一个字幕文件。详见[在线字幕](#在线字幕)。

### 8. 极简内嵌播放器、分享影视、URL 参数与伪 JSON API
- `?embed=1` 极简内嵌播放器：首帧就是纯黑播放器，只剩进度条与播放/暂停，适合 iframe 嵌入。
- 「分享」按钮生成影视链接（可选跟随播放设置、跟随播放进度、极简播放器），实时自动复制。
- 任意状态都能用 URL 参数直达（搜索、播放、线路、集数、倍速、画质、字幕…）。
- 加 `api=1` 页面不渲染界面，直接输出 JSON（首页流、搜索结果、影片详情、设置概览）。
详见[URL 参数与伪 JSON API](#url-参数极简内嵌播放器与伪-json-api)。

### 9. TVBox 通用配置与源状态页
仓库自带 `tvbox.txt`，可直接填进 TVBox / 影视仓 / OK影视 的「配置地址」；`status/` 下有源状态页，由 GitHub Actions 定时实测全部源的可用性并绘制历史。详见[TVBox 通用配置](#tvbox-通用配置)与[源状态页](#源状态页)。

### 10. 其他
纯前端单文件、8 种界面语言（简体中文 / 繁體中文 / English / 日本語 / 한국어 / Français / Deutsch / Español）、主题换肤（紫 / 黄 / 绿 / 蓝 + 深浅色）、播放器本片设置、画质与码率封顶、跳过片头片尾、长按 2x、投屏（Remote Playback → Presentation → Google Cast → AirPlay 自动降级）、小窗、键盘快捷键、错误日志导出、CORS 代理配额查看。

---

## 功能对比（Pro 与 Mini）

| 能力 | Mini | Pro |
| --- | :--: | :--: |
| 内置数据源 | 4 个 | 22 个（18 启用 + 4 备用） |
| 多源并行搜索 | 支持 | 支持 |
| 搜索联想建议 | — | 支持 |
| 搜索历史（自动记录、可一键清空） | 支持 | 支持 |
| 源可用性检测（一键排除失效源） | 支持 | 支持 |
| 自定义源 | — | 支持 |
| 跨域代理（内置 / 关闭） | 支持 | 支持 |
| HLS 播放（hls.js） | 支持 | 支持 |
| 播放器内核选择（8 种内核 / 按需下载 / 软硬解码 / 本片单独设置） | — | 支持 |
| 画质切换 / 码率上限 | 支持 / — | 支持 |
| 画幅比例 | 支持 | 支持 |
| 倍速（0.25x–5x） | 支持 | 支持 |
| 选集 / 线路切换 | 支持 | 支持 |
| 全屏 / 小窗 | 支持 | 支持 |
| 键盘快捷键 | 支持 | 支持 |
| 投屏 | — | 支持 |
| 记忆播放位置 | — | 支持 |
| 长按 2x 倍速 | — | 支持 |
| 打开自动全屏 | — | 支持 |
| 跳过片头 / 片尾 | — | 支持 |
| 播放方式（顺序 / 列表循环 / 单集循环 / 随机） | — | 支持 |
| 播放器设置仅对当前影片生效（本片设置） | — | 支持 |
| 历史记录保留条数设置 | — | 支持 |
| 首页推荐（热门推荐 / 换一批 / 为你推荐） | — | 支持 |
| 首页后台预加载（条数可调） | — | 支持 |
| 一起看（MQTT 实时聊天 / 在线人数 / 未读红点 / 分享串） | — | 支持 |
| 加密数据备份（.tvcbak 导出 / 导入） | — | 支持 |
| 自动跳过广告（规则版 / 模型版） | — | 支持 |
| 字幕导入（SRT / VTT / ASS / SSA，自动识别编码，支持拖放） | 支持 | 支持 |
| 字幕样式（字体 / 字号 / 描边 / 背景 / 位置） | — | 支持 |
| 在线字幕（字幕库 / OpenSubtitles） | — | 支持 |
| 实时字幕（本地语音识别，7 款模型，预识别） | — | 支持 |
| 整集下载（M3U8 → MP4 / MP4 直链 / WebM 边看边录 / 下载缓存） | — | 支持 |
| 分享影视 / 极简内嵌播放器 / 伪 JSON API | — | 支持 |
| 主题换肤（4 色 + 深浅色） | 支持 | 支持 |
| 界面字体（宋体 / MiSans / 思源） | — | 支持 |
| 界面语言（8 种） | 支持 | 支持 |
| 个人资料（头像 / 昵称） | — | 支持 |
| 本地错误日志（可导出） | — | 支持 |

---

## 快速开始

### 1. 直接打开

下载 `index.html`，双击用浏览器打开。

> 部分接口不允许 `file://` 跨域请求，部分能力（实时字幕、加密备份）需要 HTTPS 或 localhost。若搜索无结果，请改用下方本地服务器或部署到 HTTPS。

### 2. 本地服务器（推荐）

```bash
python3 -m http.server 8000
```

浏览器访问 `http://localhost:8000/index.html`。

### 3. GitHub Pages

Fork 本仓库 → `Settings` → `Pages` → Source 选择 `Deploy from a branch` → 分支 `main`、目录 `/ (root)` → 保存。稍后访问 `https://<你的用户名>.github.io/tvbox-web/`。

### 4. 任意静态托管

`index.html` / `lite.html` 是自包含文件，直接放入 Nginx、对象存储或 CDN 即可对外提供服务。

### 5. 极简嵌入（iframe）

```html
<iframe
  src="https://silverbullet-liang.github.io/tvbox-web/index.html?src=ffzy&id=12345&ep=1&embed=1"
  style="width:100%;aspect-ratio:16/9;border:0"
  allow="fullscreen; autoplay">
</iframe>
```

`embed=1` 时页面首帧即进入纯黑播放器，只保留进度条与播放/暂停。完整参数见 [docs/url-api-and-sources.md](docs/url-api-and-sources.md)。

---

## 使用说明

1. **首页** — 热门推荐（可「换一批」）、历史记录、我的收藏；底部导航「首页 / 搜索 / 设置」。
2. **搜索** — 输入片名，多个数据源并行返回结果，结果按源分栏，可切换线路；输入框为空时显示搜索历史。点卡片查看详情。
3. **详情与选集** — 选择线路与剧集进入播放器；选集操作栏有「播放 / 收藏 / 下载 / 分享」。
4. **播放** — 进度条、播放/暂停、画质、画幅、倍速、投屏、选集、字幕、播放器设置、全屏、小窗、一起看。
5. **收藏 / 历史** — 心形按钮收藏；播放过的内容自动进入历史；收藏与历史各有整页列表（支持清空）。
6. **设置** — 顶部有设置搜索；页面按「常用 / 功能 / 其他」三组卡片分组（播放器设置、数据源、字幕、外观与语言、首页与预加载、一起看与个人资料、广告识别、备份与记录、账户与条款、关于、数据管理）。

### 键盘快捷键

| 按键 | 功能 |
| --- | --- |
| `空格` / `K` | 播放 / 暂停 |
| `←` / `→` | 快退 / 快进 10 秒 |
| `J` / `L` | 快退 / 快进 60 秒 |
| `↑` / `↓` | 音量 + / − |
| `M` | 静音切换 |
| `F` | 全屏 / 退出全屏 |
| `Esc` | 关闭 / 退出全屏 |
| `P` / `N` | 上一集 / 下一集 |
| `0` – `9` | 跳转到 0% – 90% |
| `>` / `<` | 加速 / 减速 0.25x |
| `E` | 切换选集面板 |


## 数据源

### 内置源

共 22 个采集源（苹果 CMS / MacCMS 标准 JSON 接口），其中 **18 个默认启用**、**4 个备用默认关闭**，另有 1 个标签为「首页」的豆瓣资源源：

| 启用（18） | 备用默认关闭（4） |
| --- | --- |
| 非凡资源、红牛资源、无尽资源、魔都资源、U 酷资源、360 资源（新域）、360 资源（老域）、爱剧资源、金鹰资源、电影天堂采集、虎牙资源、速播采集、木子资源、非凡影视 TV、暴风备用线、爱奇艺资源、红牛资源（新域）、金鹰资源（新域） | 火狐资源、魔都采集、光速资源、JAC 资源 |

源列表保存在 `index.html` 的 `DEFAULT_SOURCES`，每个源被标记为「综合 / 短剧 / 体育 / 动漫 / 首页」等分类；可在「设置 → 数据源」单独开关，点开各源旁的说明可看到其 key。

- **豆瓣资源**：标签为「首页」，是首页专属源，只出现在数据源开关与「首页推荐源」选择里，不参与搜索；点它的推荐片会带片名跳到搜索页，由其它启用源去找片源。取数走豆瓣 rexxar 接口的“正在上映”集合（JSONP）。
- **子源显示原始线路名**：播放页的线路标签使用接口 `vod_play_from` 返回的原始线路名（如 `feifan`、`ffm3u8`），重名自动加序号。

### 源可用性检测

设置 → 数据源 →「检测全部源」：逐源实测取数（默认关键词「庆余年」，会覆盖所有源，包括已停用的），结果记在本机，可「重置状态」。直连不通时自动走内置代理；两条都不通会自动停用该源。检测通过直连命中的源会被标记为「直连」，后续优先直连。

### 跨域代理

内置源均不发送 CORS 响应头，浏览器直连会被拦，取数由内置代理接管（内置两个公开 CORS 代理，失败自动切换）：

- **内置代理（默认）**：未检测过的源直接走代理；检测确认可直连的源才先直连，省一次代理往返。
- **关闭**：只直连，适合自建了同源反向代理的场合；关闭后内置源搜索会没有结果。
- 「设置 → 网络与代理 → CORS 代理配额」可查看公共代理剩余额度。
- 代理只转发 API 请求（列表与详情），视频 m3u8 与 ts 分片仍直连。

### 自定义源

「设置 → 数据源 → 添加自定义源」：填入名称与 CMS 采集接口地址（形如 `https://example.com/api.php/provide/vod/`）。要求接口返回标准结构 `{code:1, list:[{vod_id, vod_name, ...}]}`，地址以 `http://` 或 `https://` 开头。与内置源同 key 时视为覆盖；自定义源保存在本机浏览器（不随仓库同步），参与搜索与首页；点源行右侧「移除」可删除。

### 源状态页

https://silverbullet-liang.github.io/tvbox-web/status/ 由 GitHub Actions（`source-check.yml`，每 30 分钟）运行 `tools/check_sources.py` 实测所有源并写回 `status/status.json`、`status/history.json`：显示每个源的状态（ok / empty / fail）、耗时、HTTP 状态、DNS 与 SSL 检测结果及历史走势。仓库另有 `dns/index.html`（DNS 解析检测展示页）。

> 源站随时可能失效或换域名；本仓库随版本调整列表，不承诺长期可用。

---

## 搜索

- **多源并行搜索**：输入关键词后，所有启用的源并发请求，单源返回即上屏，不等最慢的源；结果按源分栏，可切换线路。
- **搜索联想**：输入时给出联想建议。
- **搜索历史**：自动记录，可一键清空；输入框为空时展示。
- **搜索框识别一起看分享**：粘贴 `TVC1:` 分享串时提示「检测到一起看分享，按回车加入」，回车才解析。
- 搜索页底部为空态提示「输入关键词开始搜索 / 支持多个采集源同时搜索」。

---

## 首页

- **热门推荐**（可「换一批」）与「为你推荐」，支持关闭（「首页推荐」开关；关闭后首页只保留历史记录与收藏，也不请求推荐数据）。
- **首页推荐源**：选择首页取数用哪个源；「首页」标签的源（如豆瓣资源）点击片名会跳到搜索页。
- **后台预加载**：空闲时预取首页推荐每部第一集的前几秒（串行进行，每条间隔 0.8 秒，可设预加载条数，默认 4 部；关掉即停止）。
- **历史记录**与**我的收藏**区块（含整页列表与清空）。

---

## 详情与选集

- 详情页显示片名、封面、简介、类型、年份、备注等；选择线路（按接口原始线路名）与剧集。
- 选集操作栏的三个按钮：**播放 / 收藏 / 下载**，外加**分享**。
- 「选了片子还没选集」时可以按集跳转；播放时播放器内也有选集面板（`E` 键打开）。

---

## 播放器

### 控件条与进度

- 播放/暂停、进度条（8px 高、圆点常显）、时间显示、画质、画幅、倍速、投屏、选集、字幕、播放器设置、全屏、小窗、一起看、关闭。
- 时间显示格式：不足 1 小时为 `分:秒`，满 1 小时为 `时:分:秒`，满 1 天为 `天:时:分:秒`。
- 暂停时画面中央显示「点击播放」；加载时显示信号锁定动画、已用时间、速度与进度条。
- 中央播放按钮会在点击后先变「播放中」再淡出。

### 播放设置（全部为「仅本片设置」）

播放器设置弹窗内写明：「以下设置仅对当前影视生效并自动缓存，不会改变设置页里的通用默认；换一部影视自动恢复该片的设置」，并可一键「恢复本片默认（清除本片设置）」。项目包括：

- **播放方式**：顺序播放 / 列表循环 / 单集循环 / 随机播放
- **播放行为**：记忆播放位置（同一集再次打开自动续播）、长按倍速（横屏左/右半屏长按 2x）、打开自动全屏、**跳过片头 / 跳过片尾**（0–120 秒，步进）
- **倍速**：0.5x / 0.75x / 1x / 1.25x / 1.5x / 2x（控件条另有 0.25x–5x 全档位）
- **画幅**：自适应 / 16:9 / 4:3 / 1:1
- **画质**：自动 / 最高 / 1080P / 720P / 480P / 最低（按想要的清晰度封顶，不会顶到更高档）
- **码率上限**：不限 / 8 Mbps / 4 Mbps / 2 Mbps / 1 Mbps / 512 kbps（与画质共同生效，取更严格者）
- **播放器内核** 与 **解码模式**（见下节）

设置页的「通用设置 · 所有影视默认」提供这些项目的全局默认值（默认播放方式、默认倍速、默认画幅、默认画质、码率上限、跳过片头/片尾、默认播放器内核、默认解码模式，以及同样的播放行为开关）。

### 投屏

按 Remote Playback → Presentation → Google Cast → AirPlay 顺序自动降级；桌面 Chrome 走 Cast SDK，Safari 走 AirPlay。

### 分享影视

播放器选集操作栏「下载」旁的「分享」按钮弹出弹窗，三个可勾选项：跟随播放设置、跟随播放进度、极简播放器；每次切换即时生成链接并自动复制，也可点「复制链接」手动复制。

---

## 播放器内核

设置页可选「默认播放器内核」「默认解码模式」，播放器设置内按本片切换；**内核选择只在已接入的内核里展示**（未接入项不显示）。

| 内核 | 说明 | 适用类型 | 能力摘要 |
| --- | --- | --- | --- |
| 内置内核 | 原生 `<video>` + hls.js（HLS 点播/直播），无需下载 | hls / file | HLS、多音轨、WebVTT、CEA-608/708；无 SSA/ASS、PGS |
| hls.js | HLS 分片转封装 MSE（与内置内核同源） | hls | HLS、多音轨、WebVTT、CEA-608/708、IMSC1 |
| dash.js | MPEG-DASH 参考实现（MSE + EME） | dash | DASH、MSS、WebVTT/TTML、多音轨、DRM |
| Shaka Player | Google 开源，DASH + HLS 统一支持 | dash / hls | DASH、HLS、多音轨、WebVTT、DRM、PiP、截图 |
| flv.js | FLV 转封装 MSE（HTTP-FLV / WS-FLV） | flv | FLV、H.264、AAC/MP3 |
| mpegts.js | MPEG-TS / FLV 转封装 MSE（低延迟直播） | ts / flv | MPEG-TS、FLV、H.264/H.265、AAC/Opus/FLAC/AC-3 |
| Movi Player | WebCodecs 优先 + FFmpeg WASM 软解，独立 `<movi-player>` 元素 | hls / dash / file / ts | MP4/MKV/WebM/MOV/TS、HLS/DASH、H.264/HEVC/AV1/VP9、多音轨、SRT/VTT/PGS、DRM、PiP、截图 |
| pup-video-player | FFmpeg WASM + WebCodecs 硬解，独立 `<pup-video>` 元素 | file / ts / flv | MP4/MKV/TS/AVI、H.264（WebCodecs）/ HEVC（FFmpeg WASM）、变速 |

- **按需下载与缓存**：未就绪的内核在选择时弹出下载进度弹窗（进度百分比），完成后自动标记「已就绪」并缓存（Cache Storage + localStorage），再次使用无需重新下载；弹窗为页面顶层显示，在设置页与播放器设置中都能正常弹出。
- **解码模式**：Movi Player 支持「自动（硬解优先）」与「强制软解（WASM）」两种解码模式。
- **第三方内核只用播放**：Movi Player 与 pup-video-player 只用于解码与渲染画面，隐藏各自自带的控制条，播放控制统一使用本站控件层（进度、播放/暂停、倍速、选集、画幅等）；关闭播放器后恢复原生 `<video>`。
- **pup-video-player 的加载方式**：从 GitHub Release 的 `pup-player-bundle` 包经支持跨域读取的镜像代理在线拉取（`gh-proxy.com` / `gh.ddlc.top`），用 fflate 在浏览器内解压，只保留 `pup-player.js`、demux/decode worker 与 `pup-core-full-st` 的 js/wasm，把内部相对引用改写为本地 blob 地址后以 ES 模块挂载。
- 其他内核文件由 jsDelivr 按需加载（dash.js、Shaka Player、flv.js、mpegts.js、Movi Player）。

---

## 字幕

### 本地字幕导入

播放器控制条「字幕」面板：**一键导入字幕**（`.srt` / `.vtt` / `.ass` / `.ssa`），也可以直接把文件拖进播放器（「把 .srt / .vtt / .ass 字幕文件拖到这里」）。编码自动识别（UTF-8 / UTF-16 / GBK），按作品记住，下次打开自动挂载。可「移除当前字幕」，并调节**字幕偏移**（-1s / -0.5s / +0.5s / +1s / 重置，步进 0.5s）。

### 字幕样式

设置 → 字幕 → 字幕样式：

- **字体**：宋体（系统字体）/ MiSans / 思源（按需从 CDN 加载）
- **配色**：白字黑边（适合亮画面）/ 黑字白边（适合暗画面）
- **字号**、**描边粗细**、**背景透明度**、**距画面底部**
- 带实时预览（「这是一行字幕预览」），改完立即生效，播放器内同步；可「重置字幕外观」。

### 在线字幕

字幕面板「在线字幕」可勾选两个来源：**字幕库（中文）** 与 **OpenSubtitles**。输入搜索词、点「搜索」，结果显示在列表里，点选即可加载。

- 字幕库（zimuku）的验证码由浏览器本地识别：模型为 int8 量化 MLP，存放在仓库 `models/digits.int8.json`（约 69 KB），页面启动时异步加载并预热，推理不联网、不上传验证码图片；识别后自动下载 zip 并取第一个字幕文件。
- OpenSubtitles 走公开检索接口。
- 隐私提示：检索会向 OpenSubtitles 发送片名关键词与字幕下载请求，对方可见你的 IP 与查询片名；字幕著作权归原作者或字幕组，本项目只做检索与本地缓存，不存储、不托管、不修改字幕文件。

### 实时字幕（本地语音识别）

音频在本机识别，音轨不出浏览器。设置 → 字幕 → 实时字幕：

- **识别模型**（首次使用时下载，之后离线可用）：7 款模型，4 款多语种 + 3 款英文专用。

| 模型 | 体积 | 语言 | 适用 |
| --- | --- | --- | --- |
| Whisper Tiny | 41.6 MB | 中 / 英 / 日 / 粤 | 手机、老电脑 |
| Whisper Base | 76.0 MB | 中 / 英 / 日 / 粤 | 多数设备 |
| Whisper Small | 240.2 MB | 中 / 英 / 日 / 粤 | 桌面端，粤语建议这档起 |
| Whisper Medium | 742.8 MB | 中 / 英 / 日 / 粤 | 桌面大内存 |
| Whisper Tiny (English) | 41.0 MB | 英 | 只看英文内容 |
| Whisper Base (English) | 75.4 MB | 英 | 英文内容为主 |
| Whisper Small (English) | 239.6 MB | 英 | 英文长句、口音 |

- **设备评分与推荐**：应用会按 CPU 核心数、内存、WebGPU 支持与是否移动端打分并标注推荐档位（下载过程显示百分比、速度与体积，缓存可随时删除）。
- **识别语言**：自动 / 中文 / 英语 / 日语 / 粤语；「自动」默认按中文识别，看外语片请手动指定；粤语按中文转写；识别结果统一转简体。英文专用模型忽略此项。
- **预识别（推荐）**：用第二个静音解码实例读取「播放位置 + n 秒」的音频先算好字幕缓存，播到那里立即显示；关闭后回落实时识别。
- **预识别提前量**：1–10 秒（默认 6 秒）；识别窗口固定 2.5 秒，n 减 2.5 就是留给识别的余量，建议 5 秒以上。
- **进播放器自动开启**：模型就绪后打开影片即开始识别。
- 推理库来自 jsDelivr，模型权重来自魔搭社区（ModelScope），不使用 HuggingFace。实时字幕需要 HTTPS 或 localhost 环境。

---

## 自动跳过广告

针对视频流内的固定模板广告，用三路证据在本地判断并跳过：

- **中央三色按钮**：蓝 / 黄 / 绿像素占比，权重 0.40；
- **音频指纹**：40 维对数频带能量，与内置模板算余弦，权重 0.40；
- **红金配色**：全画面红色与金色占比，权重 0.20。

逐像素判断在 Web Worker 中执行，主线程只负责抽帧、音频特征与状态机，不阻塞播放。跳过时提示「已跳过广告」，可点「取消」回到原位置；取消后本集不再自动跳过；连续跳过多位时会暂停自动跳过一段时间。默认开启，设置路径：**设置 → 广告识别**。

设置 → 广告识别还有：

- **检测程序**：「规则版」（按画面色彩与音频能量判断，零下载）、「模型版」（本地跑 ONNX 模型，需下载一次）；
- **识别模型**：模型列表（silver-adskip 系列）可选，按设备的算力推荐量化档，显示大小与场景标签，下载进度与缓存；可按需切换；
- **判定阈值**（50%–99%，默认 85%）：概率高于该值才提示，模型只输出概率，是否跳过仍由程序决定。

局限：只覆盖当前模板，换皮后需要更新基准；赌场题材影视可能误判；Safari 原生 HLS 可能只有视觉判据。原理、阈值与模板更新方法见 [docs/adskip.md](docs/adskip.md)。

---

## 整集下载

播放器选集操作栏「下载本集」，点开有三个选项：

- **M3U8 → MP4**：抓取全部分片并转封装（ffmpeg.wasm 按需加载，`-c copy` 不重编码）；
- **MP4 直链**：直接下载源文件；
- **WebM 边看边录**：实时录制当前画面与声音，画面左上显示「录制中 / 计时 / 大小 / 停止」。

其他细节：

- 下载前按文件头探测真实格式（MP4 / TS / Matroska / FLV / M3U8），不只看 URL 扩展名，避免下载后后缀与实际格式不符。
- **下载缓存**：同一集同一模式的下载结果存入 IndexedDB（LRU 上限 300 MB），再次点击直接保存；下载面板显示缓存状态并提供「清缓存」；「清除所有本地数据」会一并清空。
- 下载面板有进度显示与「关闭」；下载失败原因进入本地错误日志。

---

## 一起看

播放控件右下角的「一起看」按钮（带未读数字角标）打开聊天侧栏：

- **房间按影视隔离**：`sourceKey + "::" + vodId` 哈希成 `roomHash`，同一影片的不同采集源不会合并，不同剧集 / 线路共用同一个房间。
- **连接**：内置 4 个公共 MQTT 节点（EMQX 中国节点、HiveMQ、HiveMQ 备线、EMQX 官方），无需账号；当前节点连不上会自动换下一条；也可在设置 → 一起看「聊天服务器」里选择。首次点击「一起看」时创建 Web Worker，后续复用。
- **状态**：已连接 / 正在连接 / 连接失败；断线自动重连。聊天服务不可用时只影响侧栏，不阻塞播放。
- **在线人数**：点击「在线用户」展开在线用户列表（自己置顶并标注，同一用户多标签只计一人）。
- **未读红点**：关闭侧栏后仍可在后台接收当前影视消息（可关闭），按钮右上角显示未读数字。
- **已读同步**：只有其他客户端打开侧栏并渲染消息后才回 ACK；重连后按当前房间做一次增量同步（最多 200 条）。
- **限制**：单条消息最多 500 字，发送间隔 1.2 秒；每个影视本地保留最近 200 条。公共 Broker 上的消息对任何知道 Topic 的人可见，**请勿发送敏感信息**。
- **设置项**：一起看功能（总开关）、后台一起看监控、一起看红点提示、聊天服务器、从剪贴板打开一起看。
- **个人资料**：头像（默认生成像素头像，可上传覆盖）、名字（1–16 个字符）——显示在聊天里。

### 分享与加入

侧栏左下角「分享」会生成 `TVC1:` 开头的分享串（JSON → deflate-raw → base64url），并写入剪贴板（自动复制失败时弹出「手动复制分享内容」）。

- 页面加载 / 窗口重新聚焦时自动检查剪贴板第一条；
- 粘贴到搜索框时提示「检测到一起看分享，按回车加入」，回车才解析；
- 在页面其他位置粘贴、或设置页点「从剪贴板打开一起看」也可以加入。

分享会切换到对应数据源、加载影视详情、定位线路与集数、跳转分享时的播放进度、进入全屏并打开侧栏。若当前正在播放其他内容，会先确认再切换。

---

## 数据备份（加密导出 / 导入）

设置 → 数据备份：

- **一键导出所有数据**：输入密钥并再次确认，生成 `tvbox-backup-YYYYMMDD-HHmm.tvcbak`。
- **导入备份数据**：选择 `.tvcbak` 文件并输入导出时的密钥；确认后恢复。

备份覆盖收藏、设置、历史、播放位置、头像、昵称、一起看开关、聊天记录。文件格式：

```text
magic(8) "TVCBAK1\0" | version(1) | flags(1) | salt(16) | iv(12) | AES-GCM ciphertext
```

加密流程：JSON → UTF-8 → **GZIP** → XOR → RC4 → **AES-GCM-256**。密钥经 PBKDF2-SHA256（200000 次）派生 64 字节，分别用作 AES / RC4 / XOR 密钥；AES-GCM 的 additionalData 绑定文件头，防篡改。

> 密钥不会保存、不会上传，也不会写入日志。密钥丢失将无法恢复备份。备份文件包含聊天记录与个人资料，请妥善保管。
>
> 导出 / 导入需要浏览器支持 `CompressionStream`（GZIP）与 WebCrypto，并通过 **HTTPS 或 localhost** 访问。

---

## 外观、语言与设置

### 主题与字体

- **配色**：紫 / 黄 / 绿 / 蓝 四套主题色，自动跟随系统深浅色（Material 3 调色板）。
- **界面字体**：全局生效（宋体用系统字体；MiSans / 思源按需从 CDN 加载）。
- **界面语言**（8 种）：简体中文、繁體中文、English、日本語、한국어、Français、Deutsch、Español。
- **字幕字体**：宋体 / MiSans / 思源（与界面字体分开设置）。

### 设置页结构

设置页按使用频率分三组卡片，并有设置搜索（快捷词：倍速、画质、字幕、数据源、代理、外观、语言、快捷键）：

- **常用**：个人资料、一起看、数据备份、历史记录
- **功能**：通用设置（所有影视默认）、外观、字幕样式、实时字幕、广告识别、首页、数据源、跨域代理、快捷键
- **其他**：账户与条款（隐私政策、免责声明、用户协议）、网络与代理（CORS 代理配额查看）、错误日志（本地错误日志，自动记录搜索、播放、下载等失败原因，最多 200 条，可导出 / 查看 / 清空）、数据管理（重置设置、清除所有本地数据）、关于

### 个人资料

- 头像：默认生成像素头像，可上传覆盖（更换 / 默认）
- 名字：1–16 个字符

### 历史记录保留条数

可选 20 / 50 / 100 / 200 / 500 / 不限（默认 50 条）。

### 数据管理

- **重置设置**：恢复主题、播放器、数据源开关等偏好到默认；保留收藏、历史、搜索历史与条款同意。
- **清除所有本地数据**：删除本机全部设置、收藏、历史、模型缓存与条款同意记录，恢复到首次打开状态（不可撤销）。

### 本地错误日志

自动记录搜索、播放、下载等失败原因，最多 200 条；可查看详情、清空或导出。

### 关于

版本号、源码仓库入口、源状态页入口、联系作者（mailto:silverbullet_liang@qq.com）。

### 隐私

所有搜索、播放记录、收藏、设置、字幕与模型缓存都在浏览器本地（localStorage / IndexedDB / Cache Storage），不上传任何服务器。会向外发起的请求只有：采集源接口与 CORS 代理、MQTT 聊天节点、在线字幕服务（字幕库 / OpenSubtitles）、模型与字体 CDN（jsDelivr / ModelScope）、投屏协议。详细条款见站内「隐私政策」「免责声明」「用户协议」（均有 8 种语言版本）。

---

## URL 参数、极简内嵌播放器与伪 JSON API

页面地址后可用 `?` 参数直接进入某个状态，参数可任意组合；当前界面会实时写回地址栏（`history.replaceState`，不产生多余历史记录；`api=1` 与 `embed=1` 模式不改写地址）。`src` 既可以是源 key，也可以直接是完整 CMS 采集接口地址（本次会话临时生效）。

| 参数 | 作用 | 示例 |
|---|---|---|
| `q` | 搜索关键词，自动切到搜索页并检索 | `?q=庆余年` |
| `page` / `view` | 指定页面：`home` / `search` / `settings` / `player` | `?page=settings` |
| `src` + `id` | 播放指定源（或接口 URL）的指定影片 | `?src=ffzy&id=12345` |
| `playurl` | 直接播放地址，优先级高于 `src`+`id` | `?playurl=https%3A%2F%2F...m3u8` |
| `ep` | 第几集，从 1 开始 | `&ep=2` |
| `playfrom` | 指定线路名 | `&playfrom=线路一` |
| `pos`（同义 `position` / `start`） | 从指定秒数开始播放 | `&pos=90` |
| `name` | 详情接口无片名时的兜底标题 | `&name=庆余年` |
| `ratio` | 画面比例：`auto` / `16-9` / `4-3` / `1-1` | `&ratio=16-9` |
| `speed` | 倍速，0.25–5 | `&speed=1.5` |
| `quality` | 画质：`auto` / `min` / `max` / 高度数字 | `&quality=720` |
| `bitrate` | 码率上限（kbps） | `&bitrate=2000` |
| `playmode`（同义 `mode`） | `sequence` / `loop` / `repeat-one` / `random` | `&playmode=random` |
| `sub` | 直接字幕文件链接 | `&sub=https%3A%2F%2F...srt` |
| `subapi` | 字幕接口：`zimuku` / `os` / `both` | `&subapi=zimuku` |
| `subq` | 搜索字幕用的关键词 | `&subq=庆余年` |
| `subn` | 取第几个搜索结果，从 1 开始 | `&subn=2` |
| `substyle` | 预设名（`small` / `normal` / `large` / `cinema`）或 JSON | `&substyle=large` |
| `suboffset` | 字幕时间偏移（秒，-30–30） | `&suboffset=1.5` |
| `embed` | 极简内嵌播放器模式 | `&embed=1` |

播放与字幕类参数只作用于本次打开，不改写本地设置；`api=1` 伪 JSON API 优先于 `playurl`、`src`+`id`、`q`、`page`。

### 极简内嵌播放器（`embed=1`）

打开即自动播放（被浏览器禁止有声自动播放时自动静音重试），首帧即纯黑播放器视图，不闪现首页；界面只保留底部进度条（8px 高、圆点常显）、播放 / 暂停按钮（46px 圆形）与时间显示；加载时显示信号锁定动画；适配 `100dvh` 与安全区。全部参数可用，不写回本地设置。

### 伪 JSON API（`api=1`）

在任意参数基础上加 `api=1`，页面不渲染界面、输出 JSON 文本：

| 请求 | 返回 |
|---|---|
| `?api=1&page=home` | 首页推荐流（数组） |
| `?api=1&page=home&src=ffzy&limit=10` | 指定源的首页流，限 10 条 |
| `?api=1&q=庆余年` | 搜索结果，跨全部启用源 |
| `?api=1&q=庆余年&src=ffzy&pg=2` | 指定源、指定页的搜索结果 |
| `?api=1&src=ffzy&id=12345` | 影片详情（含播放地址） |
| `?api=1&page=settings` | 设置概览（源清单、首页源、主题、语言） |

返回信封固定为 `{ok, api, page, data}`，出错时附 `error`。`data` 中每条记录字段：`id` / `name` / `pic` / `type` / `year` / `remarks` / `source` / `source_key` / `play_url`。

### 分享影视、字幕库模型与自定义源

- **分享影视**：选集操作栏「分享」→ 三个勾选项（跟随播放设置 / 跟随播放进度 / 极简播放器）；链接始终带 `src`、`id`、`ep`、`playfrom`、`name`，每次切换即时重新生成并自动复制。
- **字幕库验证码识别模型**：`models/digits.int8.json`（约 69 KB），本地推理不联网；本地不可用时（如 `file://`）回退到 CDN 地址加载。
- **自定义源、豆瓣资源**：见[数据源](#数据源)。

完整说明见 [docs/url-api-and-sources.md](docs/url-api-and-sources.md)。

---

## TVBox 通用配置

`tvbox.txt` 是一份可直接填进 TVBox / 影视仓 / OK影视「配置地址」的通用配置（TVBox 格式，JSON 内容，内置 22 条数据源，type 1 苹果 CMS 接口）：

- GitHub Pages：https://silverbullet-liang.github.io/tvbox-web/tvbox.txt
- jsDelivr：https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@main/tvbox.txt
- 仓库文件：[tvbox.txt](tvbox.txt)

内容由 `tools/build_tvbox_config.py` 从 `index.html` 的 `DEFAULT_SOURCES` 生成；数据源有任何增删改都必须重新生成并随版本更新，发版前可跑 `python3 tools/build_tvbox_config.py --check` 校验。

---

## 组件库与 SDK

仓库 `dist/` 提供两份可复用的浏览器产物（基于 v2.0 版本，能力为 Pro 版的子集）：

- **组件库 `dist/tvbox-web.js` / `tvbox-web.min.js`** — 自带 hls.js 与 mqtt.js，`TVBox.mount(target, options)` 一行在任意页面挂载影视中心。
- **接口 SDK `dist/tvbox-sdk.js` / `tvbox-sdk.min.js`** — 纯前端零依赖的 MacCMS 采集接口封装（搜索、详情、联想、线路解析）。

引入方式、API 一览、Worker 用法、代理与常见问题见 [README.cdn.md](README.cdn.md)。

---

## 项目结构

```
tvbox-web/
├── index.html               Pro 版（全功能，默认入口）
├── lite.html                Mini 版（轻量）
├── promo.html               宣传页（单文件落地页）
├── mini.html                极简入口页
├── tvbox.txt                TVBox 通用配置（由 tools/build_tvbox_config.py 生成）
├── favicon.png              网站图标
├── dist/                    CDN 资源（组件库 tvbox-web(.min).js、SDK tvbox-sdk(.min).js、旧名 tvbox-center*）
├── docs/
│   ├── url-api-and-sources.md               URL 参数 / 极简播放器 / 伪 JSON API / 数据源
│   ├── adskip.md                            自动跳过广告原理
│   └── subtitles-and-preload-v2.1.0.md      字幕 / 实时字幕 / 预加载方案（v2.1.0 规划书）
├── models/
│   └── digits.int8.json      字幕库验证码识别模型（int8 量化 MLP）
├── status/                   源状态页（index.html、status.json、history.json）
├── dns/                      DNS 解析检测页
├── legal/                    隐私政策 / 免责声明 / 用户协议（8 语种）
├── tools/
│   ├── build_tvbox_config.py  生成 / 校验 tvbox.txt
│   └── check_sources.py       源可用性检测（GitHub Actions 调用）
├── .github/workflows/        source-check.yml（每 30 分钟检测并回写状态）
├── README.md                 简体中文说明（默认）
├── README.zh-TW.md           繁體中文说明
├── README.en.md              English
├── README.ja.md              日本語
├── README.cdn.md             CDN 使用说明（简体中文）
├── README.cdn.zh-TW.md / README.cdn.en.md / README.cdn.ja.md
├── CHANGELOG.md              更新日志
├── CONTRIBUTING.md           贡献指南
├── CODE_OF_CONDUCT.md        社区行为准则
├── SECURITY.md               安全政策
├── LICENSE                   AGPL-3.0 全文
└── .github/                  Issue / PR 模板
```

---

## 浏览器兼容

| 浏览器 | 支持情况 |
| --- | --- |
| Chrome / Edge（桌面与 Android） | 完整 |
| Safari（macOS / iOS） | 完整，投屏走 AirPlay |
| Firefox | 完整，无 Chromecast 投屏 |

- HLS 播放依赖 hls.js（内置内核自带）；Safari 原生支持 HLS 会回退。
- 一起看需要 WebSocket 与 Web Worker。
- 加密备份需要 `CompressionStream`（GZIP）与 WebCrypto（Safari 16.4+），且页面需在 **HTTPS 或 localhost** 下。
- 实时字幕需要 WebAssembly 与 HTTPS / localhost。
- 其他内核（dash.js / Shaka / flv.js / mpegts.js / Movi / pup-video）首次选用时按需下载。

---

## 常见问题

**搜索没有结果？**
多为接口不可用或跨域限制。内置源都没有 CORS 头，Pro 版默认自动走内置代理；若代理也不通，说明该源当前不可用，换源或稍后再试；也可到[源状态页](https://silverbullet-liang.github.io/tvbox-web/status/)看各源实时状态。

**选择内核时弹出「下载进度」但很慢？**
pup-video-player 约 9.3 MB 的包要经镜像代理拉取，耗时取决于代理速度（可能几十秒）；其他内核走 jsDelivr。下载完成后会缓存，下次不再下载。

**某个内核不可用？**
未接入的内核不会出现在列表里；已接入内核按需下载后「已就绪」。若下载失败，可重试或换一个内核。

**一起看一直显示「正在连接」/「连接失败」？**
公共节点可能被网络或防火墙拦截，也可能临时限流。可在设置 → 一起看更换「聊天服务器」，或保持默认（连不上会自动换下一条）。聊天不可用不影响正常播放。

**导入备份提示「密钥错误或备份文件损坏」？**
请确认密钥与导出时完全一致；版本不支持、文件损坏或缺少 GZIP 压缩都会统一提示。建议先用当前版本重新导出一份备份再导入。

**播放黑屏 / 一直缓冲？**
通常是片源（m3u8）已失效或网络受限，换线路或换剧集再试；也可尝试切换播放器内核。

**数据存在哪里？**
全部保存在浏览器本地（localStorage / IndexedDB / Cache Storage），不上传任何服务器。清除浏览器数据会一并清空收藏、历史、模型缓存等。

**如何新增数据源？**
编辑 `index.html` 的 `DEFAULT_SOURCES` 数组加入同协议接口地址（改完跑 `python3 tools/build_tvbox_config.py`），或在设置 → 数据源 → 添加自定义源。

---

## 开发

- 纯静态项目，无需构建：直接改 `index.html` / `lite.html`、清浏览器缓存刷新即可。
- 数据源有改动时：`python3 tools/build_tvbox_config.py` 重新生成 `tvbox.txt`，`--check` 校验。
- 源检测：`python3 tools/check_sources.py`（GitHub Actions 定时运行并回写 `status/`）。
- 发版流程：更新版本号（`index.html`）、`CHANGELOG.md`、全部 README（4 语言 + CDN 4 语言同步更新），推送 main、打 annotated tag、发 Release。
- 贡献指南见 [CONTRIBUTING.md](CONTRIBUTING.md)，安全政策见 [SECURITY.md](SECURITY.md)，行为准则见 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

> README 更新约定：4 个语言版本（简体中文 / 繁體中文 / English / 日本語）与 CDN 说明的 4 个语言版本必须**一起更新**，要么全部更新，要么一个都不更新。

---

## 许可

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

AGPL 要求：任何通过网络向用户提供本程序（或其修改版本）服务的，都必须同样以 AGPL 公开其完整源代码。

## Star 趋势

<a href="https://star-history.com/#silverbullet-liang/tvbox-web&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=silverbullet-liang/tvbox-web&type=Date&theme=dark">
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=silverbullet-liang/tvbox-web&type=Date">
    <img alt="Star History" src="https://api.star-history.com/svg?repos=silverbullet-liang/tvbox-web&type=Date">
  </picture>
</a>
