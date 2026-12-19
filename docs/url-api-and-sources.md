# URL 参数、极简内嵌播放器、伪 JSON API 与数据源

适用版本：v3.4.21 及以上（`index.html` 全功能版）。以下能力全部在浏览器本地完成，不需要服务端。

## 一、URL 参数与界面状态同步

- 页面地址后可用 `?` 参数直接进入某个状态，参数可任意组合。
- **当前界面会实时写回地址栏**：切换首页 / 搜索 / 设置时更新 `view`；打开播放器时写入 `view=player&src=&id=&ep=&playfrom=`；切换线路或集数同步更新 `playfrom` / `ep`；关闭播放器清理播放相关参数。使用 `history.replaceState`，不产生多余历史记录；`api=1` 与 `embed=1` 模式不改写地址。
- 播放接口 `src` 既可以是内置/自定义源的 `key`（如 `ffzy`），也可以直接是完整的 CMS 采集接口地址（以 `http://` / `https://` 开头，本次会话临时生效，不写入本地设置）。
- 除 `src`+`id` 外，还可用 `playurl` 直接给播放地址（m3u8 / mp4），无需影视 ID。

| 参数 | 作用 | 示例 |
|---|---|---|
| `q` | 搜索关键词，自动切到搜索页并检索 | `?q=庆余年` |
| `page` / `view` | 指定显示页面，取值 `home` / `search` / `settings` / `player` | `?page=settings` |
| `src` + `id` | 播放指定源（或接口 URL）的指定影片；`id` 是 `vod_id` | `?src=ffzy&id=12345` |
| `playurl` | 直接播放地址，优先级高于 `src`+`id` | `?playurl=https%3A%2F%2F...m3u8` |
| `ep` | 第几集，从 1 开始 | `?src=ffzy&id=12345&ep=2` |
| `playfrom` | 指定线路名（播放源分组名） | `&playfrom=线路一` |
| `pos`（同义 `position` / `start`） | 从指定秒数开始播放 | `&pos=90` |
| `name` | 详情接口无片名时的兜底标题 | `&name=庆余年` |
| `ratio` | 画面比例：`auto` / `16-9` / `4-3` / `1-1` | `&ratio=16-9` |
| `speed` | 倍速，0.25–5 | `&speed=1.5` |
| `quality` | 画质：`auto` / `min` / `max` / 高度数字（如 `720`） | `&quality=720` |
| `bitrate` | 码率上限（kbps） | `&bitrate=2000` |
| `playmode`（同义 `mode`） | 播放方式：`sequence`（顺序）/ `loop`（循环）/ `repeat-one`（单集循环）/ `random`（随机） | `&playmode=random` |
| `sub` | 直接字幕文件链接（srt / ass / ssa / vtt，需允许跨域） | `&sub=https%3A%2F%2F...srt` |
| `subapi` | 搜索字幕的接口：`zimuku` / `os` / `both` | `&subapi=zimuku` |
| `subq` | 搜索字幕用的关键词（默认用片名） | `&subq=庆余年` |
| `subn` | 取字幕搜索结果的第几个，从 1 开始 | `&subn=2` |
| `substyle` | 字幕样式：预设名（`small` / `normal` / `large` / `cinema`）或 JSON | `&substyle=large` |
| `suboffset` | 字幕时间偏移（秒，-30–30） | `&suboffset=1.5` |
| `embed` | 极简内嵌播放器模式（见第二节） | `&embed=1` |

播放与字幕类参数（`speed` / `quality` / `bitrate` / `playmode` / `ratio` / `sub` / `subapi` / `subq` / `subn` / `substyle` / `suboffset`）在普通链接与极简内嵌链接中都生效，只作用于本次打开，不改写浏览器本地设置。

字幕样式 JSON 键：`font`（`song` / `mi` / `noto`）、`size`（字号）、`mode`（`white` / `shadow` 等）、`edge`、`bg`、`bottom`。

优先级：`api=1`（伪 JSON） > `playurl` > `src`+`id` > `q` > `page`。

__`src` 的取值__：在「设置 → 数据源」里每个源名旁的说明可见，也可通过伪 JSON API 的 `?api=1&page=settings` 拿到全部源的 `key`。

## 二、极简内嵌播放器（`embed=1`）

适用于 iframe 或嵌入页，**打开即自动播放**（部分浏览器禁止有声自动播放时会自动静音重试）。页面首帧就进入纯黑播放器视图，不会先闪现站点首页；界面只保留底部进度条、播放 / 暂停按钮与时间显示，其余导航、选集、设置、字幕面板全部隐藏；加载时显示专属的信号锁定动画。

```html
<!-- 用播放接口 + 影视 ID（最常用） -->
<iframe src="index.html?embed=1&src=https%3A%2F%2Fexample.com%2Fapi.php%2Fprovide%2Fvod%2F&id=12345&ep=1"
        allow="autoplay; fullscreen" allowfullscreen
        style="width:100%;aspect-ratio:16/9;border:0"></iframe>

<!-- 直接播放地址 -->
<iframe src="index.html?embed=1&playurl=https%3A%2F%2Fexample.com%2Fvideo%2Findex.m3u8&speed=1.25&subapi=zimuku&subq=三体&subn=1"
        allow="autoplay; fullscreen" allowfullscreen
        style="width:100%;aspect-ratio:16/9;border:0"></iframe>
```

- 自动播放：打开后自动播放当前集；`ep` 指定集数（从 1 起），`pos` 指定起播秒数。
- 允许的交互：拖动 / 点击进度条调整进度、点播放 / 暂停；不提供其它控制按钮。控件条贴底但保留安全区留白，进度条高 8px、圆点始终可见，播放 / 暂停为 46px 圆形按钮，适配手机浏览器动态地址栏（`100dvh`）。
- 多字幕文件时自动取 zip 内第一个文件，不弹选择框。
- 支持的全部参数：`src`（源 key 或接口 URL）、`id`（影视 ID）、`playurl`、`ep`、`playfrom`、`pos`、`name`、`ratio`、`speed`、`quality`、`bitrate`、`playmode`、`sub`、`subapi`、`subq`、`subn`、`substyle`、`suboffset`、`embed=1`。
- 内嵌模式下不会改写地址栏，也不会把参数写进浏览器的播放设置，仅对本次播放生效。
- `pos` 在打开后等可播放缓冲覆盖目标时间再跳转（最多等 6 秒），过小（≤0.5 秒）忽略。

## 二·五、分享影视（操作栏「分享」按钮）

播放器选集操作栏在「下载」旁有「分享」按钮，弹出 mdui 配置弹窗，三个可勾选项：

| 选项 | 勾选时 | 未勾选时 |
|---|---|---|
| 跟随播放设置 | 把播放器当前/所选的倍速、画质、码率、播放方式、画面比例与字幕设置写入链接 | 展开全部可调播放设置面板（倍速、画质、码率上限、播放方式、画面比例、字幕接口、字幕样式、字幕搜索词、取第几个结果、字幕偏移），按面板选择生成参数 |
| 跟随播放进度 | 写入当前播放位置 `pos`（正在播放取播放器当前位置，否则取本集已缓存的进度） | 不写 `pos` |
| 极简播放器 | 加 `embed=1`，生成极简内嵌播放器链接 | 不加 `embed=1`，生成普通影视链接 |

链接始终带 `src`（内置源为源 key，自定义源为接口 URL）、`id`、`ep`、`playfrom`、`name`，每次切换勾选项或修改设置都实时重新生成并自动复制到剪贴板；也可点「复制链接」手动复制。分享链接沿用上面全部 URL 参数机制。

## 三、伪 JSON API

在任意参数基础上加 `api=1`，页面不再渲染界面，而是把结果以 JSON 文本输出（浏览器执行脚本后生成，故称“伪 JSON API”）。可直接用 `fetch` 读取，返回体是纯 JSON。

| 请求 | 返回 |
|---|---|
| `?api=1&page=home` | 首页推荐流（数组） |
| `?api=1&page=home&src=ffzy&limit=10` | 指定源的首页流，限 10 条 |
| `?api=1&q=庆余年` | 搜索结果，跨全部启用源 |
| `?api=1&q=庆余年&src=ffzy&pg=2` | 指定源、指定页的搜索结果 |
| `?api=1&src=ffzy&id=12345` | 影片详情（含播放地址） |
| `?api=1&page=settings` | 设置概览（源清单、首页源、主题、语言） |

返回信封固定为 `{ok, api, page, data}`，出错时附 `error`。`data` 中每条记录字段：`id` / `name` / `pic` / `type` / `year` / `remarks` / `source` / `source_key` / `play_url`。

示例：

```js
const r = await fetch('index.html?api=1&q=' + encodeURIComponent('庆余年'));
const j = await r.json();   // { ok:true, api:'tvbox-web', page:'search', data:[...] }
```

注意：这是纯静态站点，JSON 依赖浏览器执行页面脚本，直接 `curl` 只能拿到 HTML 源码。要服务端 JSON 请自行部署同源反代或预处理。

## 四、字幕库验证码识别模型

字幕库（zimuku）的验证码由浏览器本地识别：模型为 int8 量化 MLP，存放在仓库 `models/digits.int8.json`（约 69KB），页面启动时异步加载并预热，推理不联网、不上传验证码图片。若本地文件不可用（例如以 `file://` 直接打开），会自动回退到仓库 CDN 地址加载。

## 五、自定义源

「设置 → 数据源 → 添加自定义源」可填入名称与 CMS 采集接口地址（形如 `https://example.com/api.php/provide/vod/`），要求：

- 接口返回 CMS 标准结构：`{code:1, list:[{vod_id, vod_name, ...}]}`；
- 地址须以 `http://` 或 `https://` 开头；
- 与内置源同名时视为覆盖（写入本机 custom 配置，刷新后仍生效）；
- 自定义源保存在浏览器 localStorage 的 `tvbox_custom_sources`，只在本机有效，不随仓库同步；
- 源行右侧“移除”可删除自定义源。

自定义源默认参与搜索与首页取数。取数仍走「设置 → 跨域代理」配置的通道。

## 六、豆瓣资源（首页专属源 · 逆向接口）

`豆瓣资源` 的标签是「首页」，行为与常规源不同：

- 只在「设置 → 数据源」开关与「首页推荐源」选择里出现，不进入搜索的源筛选；
- 它提供的是**片名发现流**，不直接播放；点击首页卡片会带着片名跳到搜索页，由其它已启用的常规源去找片源；
- 取数走**逆向得到的豆瓣 rexxar 接口**，只请求 `subject_collection/movie_showing/items`（正在上映），**不请求 `movie_soon`（即将上映）**。因此首页只出现已在影院上映的影片，不会出现预告/准备上映的条目。
