# URL 参数、伪 JSON API 与数据源

适用版本：v3.2.1 及以上（`index.html` 全功能版）。以下能力全部在浏览器本地完成，不需要服务端。

## 一、URL 参数控制

页面地址后可用 `?` 参数直接进入某个状态，参数可任意组合。

| 参数 | 作用 | 示例 |
|---|---|---|
| `q` | 搜索关键词，自动切到搜索页并检索 | `?q=庆余年` |
| `page` / `view` | 指定显示页面，取值 `home` / `search` / `settings` | `?page=settings` |
| `src` + `id` | 播放指定源的指定影片；`src` 是源 key，`id` 是 `vod_id` | `?src=ffzy&id=12345` |
| `ep` | 配合播放，第几集，从 1 开始 | `?src=ffzy&id=12345&ep=2` |
| `playfrom` | 配合播放，指定线路名 | `&playfrom=线路一` |
| `pos` | 配合播放，从指定秒数开始 | `&pos=90` |
| `name` | 配合播放，详情接口无片名时的兜底标题 | `&name=庆余年` |

优先级：`src`+`id`（播放） > `q`（搜索） > `page`（页面）。例如 `?q=庆余年&page=home` 会执行搜索。

__`src` 的取值__：在「设置 → 数据源」里每个源名旁的说明可见，也可通过伪 JSON API 的 `?api=1&page=settings` 拿到全部源的 `key`。

## 二、伪 JSON API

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

## 三、自定义源

「设置 → 数据源 → 添加自定义源」可填入名称与 CMS 采集接口地址（形如 `https://example.com/api.php/provide/vod/`），要求：

- 接口返回 CMS 标准结构：`{code:1, list:[{vod_id, vod_name, ...}]}`；
- 地址须以 `http://` 或 `https://` 开头；
- 与内置源同名时视为覆盖（写入本机 custom 配置，刷新后仍生效）；
- 自定义源保存在浏览器 localStorage 的 `tvbox_custom_sources`，只在本机有效，不随仓库同步；
- 源行右侧“移除”可删除自定义源。

自定义源默认参与搜索与首页取数。取数仍走「设置 → 跨域代理」配置的通道。

## 四、豆瓣资源（首页专属源 · 逆向接口）

`豆瓣资源` 的标签是「首页」，行为与常规源不同：

- 只在「设置 → 数据源」开关与「首页推荐源」选择里出现，不进入搜索的源筛选；
- 它提供的是**片名发现流**，不直接播放；点击首页卡片会带着片名跳到搜索页，由其它已启用的常规源去找片源；
- 取数走**逆向得到的豆瓣 rexxar 接口**，只请求 `subject_collection/movie_showing/items`（正在上映），**不请求 `movie_soon`（即将上映）**。因此首页只出现已在影院上映的影片，不会出现预告/准备上映的条目。

### 逆向依据

从豆瓣电影首页与移动端页面的实际请求中确认：豆瓣客户端通过 `m.douban.com/rexxar/api/v2/subject_collection/{集合}/items` 拉取片单，`movie_showing` 对应「正在热映」，`movie_soon` 对应「即将上映」。本源只用前者。返回结构为 `{total, subject_collection_items:[{title, year, rating:{value}, cover:{url}, uri, info}]}`，前端把 `uri` 里的数字作为影片标识、把评分与封面映射成首页卡片字段。

该接口对普通 `fetch` 只反射豆瓣自有域名的 CORS，第三方页面直连会被浏览器拒绝；同时它校验 Referer（没有或不匹配会返回 `invalid_request_1284`）。因此本源走项目内置的豆包 CORS 代理，并带参数 `referer=auto`——代理会把 Referer 自动设为目标站 origin，并注入 `Access-Control-Allow-Origin: *`。实测这样取到的是豆瓣原始 JSON（`total` + `subject_collection_items`），本地/线上访问都可用，无需密钥。若代理临时不可用，会回退到 JSONP 尝试一次。

### 合规与风险提示（灰色地带）

- 这是**逆向的非公开接口**，不属于豆瓣开放平台，随时可能变更参数、增加校验或停止服务；一旦失效，把该源关闭即可，不影响其它源。
- 本项目仅把返回的片名用于「发现」，不提供播放、不提供下载、不缓存影片内容；影片是否可看由搜索到的其它数据源决定。
- 数据来自第三方，其准确性、时效性与合法性由豆瓣负责；本项目不生产、不存储任何影视内容。
- 若你认为该用法不妥，可在设置里关闭「豆瓣资源」开关，页面不会再请求该接口。
