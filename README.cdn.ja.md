# TVBox Web CDN 使用説明

[简体中文](README.cdn.md) · [繁體中文](README.cdn.zh-TW.md) · [English](README.cdn.en.md) · [**日本語**](README.cdn.ja.md)

CDN から何が取得でき、どう呼び出すのか。プレーヤー本体の説明は [README.ja.md](README.ja.md) をご覧ください。

ライセンス：`AGPL-3.0-or-later`。CDN のファイルはリポジトリと同じソースで、バージョン番号は [Release](https://github.com/silverbullet-liang/tvbox-web/releases) と一致します。

> 注意：`dist/` のコンポーネントライブラリと SDK は **v2.0.0** バージョンのビルドです（機能は Pro 版のサブセット）。Pro 版の本体（`index.html`）はすでに v3.5.4 まで更新されており、新たに追加されたプレーヤーカーネル選択、字幕／リアルタイム字幕、広告スキップ、エピソード一括ダウンロード、オンライン字幕などの機能については [README.ja.md](README.ja.md) を基準とします。`dist/` 内のファイル名は 2 系統あり、現行名の `tvbox-web*` と旧名の `tvbox-center*` で、内容は同じです。

---

## 1. 利用可能なリソース

| ファイル | 説明 | サイズ |
| --- | --- | --- |
| `dist/tvbox-web.min.js` | コンポーネントライブラリ（圧縮版）。hls.js と mqtt.js を内蔵 | 約 1.07 MB |
| `dist/tvbox-web.js` | コンポーネントライブラリ（ソース） | 約 1.08 MB |
| `dist/tvbox-sdk.min.js` | 取得インターフェース SDK（圧縮版） | 約 6 KB |
| `dist/tvbox-sdk.js` | 取得インターフェース SDK（ソース） | 約 10 KB |
| `index.html` | Pro 版の本体（全機能） | 約 650 KB |
| `lite.html` | Mini 版の本体（軽量） | 約 195 KB |
| `tvbox.txt` | TVBox 汎用設定（JSON、データソース 22 件を内蔵） | 約 4.9 KB |
| `promo.html` | 紹介ページ | 約 43 KB |
| `status/index.html` | ソース状態ページ | — |

コンポーネントライブラリは hls.js 1.7.3 と mqtt.js 5.15.1 を同梱しており、**他の CDN を追加で読み込む必要はありません**。キャストに使う Cast SDK のみ、ブラウザが Google の公式アドレスから読み込みます（Google は自前でホストできる安定した副本を提供していません）。Iconify のアイコンと MiSans フォントは必要に応じて CDN から読み込みます。

### 取得方法

```html
<!-- バージョンを固定（推奨） -->
https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@v2.0.1/dist/tvbox-web.min.js

<!-- main に追従 -->
https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@main/dist/tvbox-web.min.js

<!-- GitHub raw のフォールバック -->
https://raw.githubusercontent.com/silverbullet-liang/tvbox-web/main/dist/tvbox-web.min.js
```

jsDelivr はさらに gzip / brotli で圧縮するため、実際の転送量は約 300 KB です。`raw.githubusercontent.com` の `Content-Type` は `text/plain` で、`<script src>` として参照できますが、CDN のキャッシュと高速化はありません。

---

## 2. コンポーネントライブラリ：TVBox.mount()

```html
<div id="tvbox-app" style="height:100vh"></div>
<script src="https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@v2.0.1/dist/tvbox-web.min.js"></script>
<script>TVBox.mount('#tvbox-app');</script>
```

コンテナには高さ（`height` または `min-height`）が必要で、内部はパーセンテージでレイアウトされます。全画面プレーヤーはビューポート全体を覆います。

### パラメータ

```js
const app = TVBox.mount('#tvbox-app', {
  sources: [
    {
      key: 'lzi',                                          // 一意の識別子。履歴 / お気に入りのキー
      name: '量子资源',                                    // 表示名
      api: 'https://cj.lziapi.com/api.php/provide/vod/',   // MacCMS v10 インターフェース、末尾のスラッシュは省略可
      type: 1,                                             // 1 = 映像、既定は 1
      enabled: true,                                       // 有効にするか
      search: true,                                        // サーバー検索に参加するか
      cors: false                                          // false = CORS なしと既知。自動モードでは直接プロキシ経由
    }
  ],
  theme: 'purple'   // purple | yellow | green | blue
});
```

| パラメータ | 型 | 既定 | 説明 |
| --- | --- | --- | --- |
| `sources` | Array | コンポーネントライブラリ内蔵のソース表 | 指定すると内蔵ソースを丸ごと置き換えます |
| `theme` | String | 端末内に保存された値 | 初期の配色 |

### 戻り値

```js
app.id;            // 'tvbox-root'
TVBox.version;     // '2.0.0'
TVBox.unmount();   // アンマウント。再度 mount できます
```

1 ページにつき 1 つのインスタンスのみサポートします。再度 `mount` すると、前のインスタンスが先にアンマウントされます。

### 内蔵サードパーティライブラリ（TVBoxCenter 名前空間）

集約ファイルは mqtt.js と hls.js を IIFE として同一ファイルに結合しており、追加の vendor ファイルを生成しません。また、統一された名前空間に明示的に公開します：

```js
// メインスレッド / Worker のどちらからでも直接利用可能（先に集約ファイルを読み込む / importScripts する）
const mqtt = TVBoxCenter.mqtt;   // mqtt.js 5.15.1
const Hls  = TVBoxCenter.hls;    // hls.js 1.7.3
```

Web Worker で再利用する方法：

```js
const worker = new Worker(URL.createObjectURL(new Blob([`
  importScripts('https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@v2.0.1/dist/tvbox-web.js');
  const client = TVBoxCenter.mqtt.connect('wss://broker.emqx.io:8084/mqtt');
`], { type: 'application/javascript' })));
```

> 集約ファイルは `document` が存在しない場合（Worker）は `TVBoxCenter.mqtt` / `TVBoxCenter.hls` のみをロードし、コンポーネントライブラリの UI は実行しません。

### コンポーネントライブラリの機能（v2.0.0）

- **ホーム**：続きから視聴、人気おすすめのスクロールバナー（4.5 秒で切り替わり、左右スワイプ可、「入れ替え」可）、お気に入り、あなたへのおすすめのグリッド。データは組み込みソースのホームリストを統合・重複排除して取得し、5 分間キャッシュします。
- **検索**：複数ソース並列、入力中のリアルタイムサジェスト（2 文字以上）、Enter またはボタンで検索、ページングで追加読み込み。
- **プレーヤー**：hls.js / ネイティブ HLS の自動選択、回線切り替え、エピソード選択、シーク、再生速度（0.5–2x）、アスペクト比（自動 / 16:9 / 4:3 / 全体に広げる / フィット）、全画面、ピクチャーインピクチャー、キャスト（Chromecast）。
- **ショートカット**：スペースで再生／一時停止、← → で 10 秒、J L で 60 秒、↑ ↓ で音量、M でミュート、F で全画面、Esc で終了。
- **一緒に視聴**：作品ごとにルームを生成、MQTT チャット、オンライン人数、未読バッジ、進行の同期と追従、共有リンク。
- **広告スキップ**：三色ボタン + 赤金配色の 2 系統の視覚判定で、該当したら 15 秒スキップし「キャンセル」を表示します。
- **履歴 / お気に入り**：ローカルに保存、カードの長押しでお気に入り。
- **設定**：4 種類のテーマ、ソースのオン／オフ、クロスドメインプロキシ（自動 / オフ / カスタム）、再生スイッチ、オープニング／エンディングスキップ、既定の再生速度とアスペクト比。
- **バックアップ**：`.tvcbak` のエクスポート / インポート、AES-GCM-256 + PBKDF2（20 万回）+ GZIP。

データはすべてブラウザ内に保存され、送信されません。

### 直接ダウンロード

- [tvbox-web.js](dist/tvbox-web.js) — ソース版（約 1.08 MB、mqtt / hls を含む）
- [tvbox-web.min.js](dist/tvbox-web.min.js) — 圧縮版（約 1.07 MB、jsDelivr がさらに gzip します）

---

## 3. 取得 SDK：TVBoxSDK

インターフェースのリクエストと解析のみを行い、UI は含みません。圧縮後は約 6 KB です。苹果 CMS（MacCMS v10）標準 JSON インターフェースをラップしており、任意の Web ページや Node プロジェクトで再利用できます。

```html
<!-- jsDelivr（推奨） -->
<script src="https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@main/dist/tvbox-sdk.min.js"></script>

<!-- バージョンを固定（本番環境では推奨） -->
<script src="https://cdn.jsdelivr.net/gh/silverbullet-liang/tvbox-web@v2.0.1/dist/tvbox-sdk.min.js"></script>

<!-- raw 直リンク（GitHub 直出、CDN キャッシュなし） -->
<script src="https://raw.githubusercontent.com/silverbullet-liang/tvbox-web/main/dist/tvbox-sdk.js"></script>
```

Node：

```js
const TVBoxSDK = require('./tvbox-sdk.js');
// Node 18+ はグローバル fetch を内蔵
```

SDK は UMD でラップされており、そのまま `require` できます。

### クライアント

```js
const client = TVBoxSDK.create({
  sources: [
    { key: 'lzi', name: '量子资源', api: 'https://cj.lziapi.com/api.php/provide/vod/' },
    'https://cj.ffzyapi.com/api.php/provide/vod/'   // 文字列でも可
  ],
  cors: 'auto',   // auto | off | custom
  proxy: '',      // custom のときのアドレス、{url} に対応
  timeout: 12000
});
```

| メソッド | 説明 |
| --- | --- |
| `client.get(keyOrName)` | 単一ソースのインスタンスを取得 |
| `client.add(src)` | データソースを追加 |
| `client.list(key, {page, wd, t})` | 単一ソースのリスト / 検索 |
| `client.detail(key, id)` | 単一ソースの詳細 |
| `client.search(wd, {page, t})` | 複数ソース並列検索、統合・重複排除、`_source` / `_sourceKey` / `_api` 付き |
| `client.suggest(wd, limit)` | 複数ソースのサジェスト |

### 単一ソース

```js
const src = TVBoxSDK.source({ api: 'https://cj.lziapi.com/api.php/provide/vod/' }, { timeout: 8000 });

await src.list({ page: 1 });   // { ok, list, total, pagecount }
await src.detail('12345');     // vod_name / vod_pic / vod_play_from / vod_play_url ...
await src.suggest('庆', 10);
src.url({ ac: 'list', pg: 1 });   // URL を組み立てるだけ
```

### 解析とユーティリティ

```js
TVBoxSDK.parseEpisodes('第01集$https://a/1.m3u8#第02集$https://a/2.m3u8');
// [{ name, url }, ...]

TVBoxSDK.parsePlay(detail.vod_play_url, detail.vod_play_from);
// { order: ['回線1', '回線2'], groups: { 回線名: [{name,url}] } }

TVBoxSDK.parsePlayUrls(url, from);         // 旧インターフェース互換、groups のみ返す
TVBoxSDK.pickDefaultFrom(order, groups);   // 複数回線のとき m3u8 を優先
TVBoxSDK.buildUrl(api, { ac: 'list', pg: 1 });
TVBoxSDK.proxyUrl(url, 'https://p.com/?url={url}');
TVBoxSDK.request(url, timeout);   // 生の JSON リクエスト
```

### API 一覧（簡易表）

| メソッド | 説明 |
| --- | --- |
| `TVBoxSDK.create({ sources, timeout })` | 複数ソースのクライアントを作成 |
| `client.search(wd, { page })` | 複数ソース並列検索、結果項目に `_source` / `_sourceKey` / `_api` が付きます |
| `client.suggest(wd, limit)` | 複数ソースのサジェスト |
| `client.get(keyOrName)` | key または名前で単一のデータソースを取得 |
| `client.add(src)` | データソースを追加 |
| `source.list({ page, wd, t })` | リスト / 検索、`{ ok, list, total, pagecount }` を返します |
| `source.detail(vodId)` | 詳細、オブジェクトまたは `null` を返します |
| `source.suggest(wd, limit)` | サジェスト、配列を返します |
| `source.url(params)` | 完全なリクエスト URL を組み立てます |
| `TVBoxSDK.parsePlayUrls(playUrl, playFrom)` | 複数回線を解析 → `{ 回線名: [{ name, url }] }` |
| `TVBoxSDK.parseEpisodes(block)` | 単一ブロック `名称$アドレス#...` を解析 |
| `TVBoxSDK.buildUrl(api, params)` | インターフェースアドレスからリクエスト URL を組み立てます |

### プロキシ

SDK とコンポーネントライブラリはプロキシのルールを共有します（v2.0.0 ビルド）：`cors: 'auto'` のとき、`cors: false` のソースはそのまま `corsmirror.com` を経由し、それ以外はまず 4 秒直接接続してからフォールバックします。`custom` では自前のアドレスを使います（`{url}` がプレースホルダ）。SDK は隠れたプロキシを行わないため、自前のバックエンドで転送するか `cors: 'custom'` を設定してください。

---

## 4. サイト全体を直接埋め込む

```html
<iframe
  src="https://silverbullet-liang.github.io/tvbox-web/index.html"
  style="width:100%;height:100vh;border:0"
  allow="fullscreen; autoplay; clipboard-write"
  referrerpolicy="no-referrer"></iframe>
```

`lite.html` も同様で、単一ソースでより軽量です。シンプル埋め込みプレーヤー（`?embed=1`）を使えば再生画面だけを埋め込むこともできます：

```html
<iframe
  src="https://silverbullet-liang.github.io/tvbox-web/index.html?src=ffzy&id=12345&ep=1&embed=1"
  style="width:100%;aspect-ratio:16/9;border:0"
  allow="fullscreen; autoplay">
</iframe>
```

パラメータの説明は [docs/url-api-and-sources.md](docs/url-api-and-sources.md) をご覧ください。

---

## 5. よくある質問

**クロスオリジンのエラー / 検索結果が空？**
組み込みソースは CORS を閉じているため、コンポーネントライブラリ（v2.0.0）は自動でサードパーティのプロキシを使い、Pro 版の本体は内蔵の公開プロキシを使います。自前で配備する場合は本体の「設定 → クロスドメインプロキシ」で選択できます。SDK は自前のバックエンドで転送するか `cors: 'custom'` を設定する必要があります。

**`mount` したのに真っ白？**
まずコンテナに高さがあるか確認し、次にコンソールを見てください。コンポーネントライブラリはブラウザの `fetch` / `WebSocket` / `crypto.subtle` にのみ依存します。

**同じページに 2 つのインスタンスを載せる？**
サポートしていません。2 回目の `mount` は前のインスタンスをアンマウントします。

**CDN とリポジトリが一致しない？**
jsDelivr は `@main` をキャッシュします。バージョン番号を固定するか、`https://purge.jsdelivr.net/gh/silverbullet-liang/tvbox-web@main/dist/tvbox-web.min.js` にアクセスして更新してください。

**エクスポートしたバックアップが開けない？**
バックアップには `crypto.subtle` が必要で、HTTPS または localhost でのみエクスポート / インポートできます。

**CDN に字幕 / カーネル / ダウンロード機能はある？**
コンポーネントライブラリ `dist/`（v2.0.0）には、Pro 版 v3.x の字幕、リアルタイム字幕、広告モデル、カーネル選択、エピソード一括ダウンロード、オンライン字幕といった新機能は含まれません。これらの機能は現在 `index.html`（Pro 版）でのみ提供しています。必要ならサイト全体を直接埋め込むか、[README.ja.md](README.ja.md) を参照してください。

---

## 6. ライセンス

AGPL-3.0-or-later。CDN から読み込む場合は未改変のライブラリを使用したものとみなされます。改変して外部にサービスを提供する場合は、同じくオープンソースにする必要があります。
