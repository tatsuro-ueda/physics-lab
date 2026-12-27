# 開発ガイド

タブレット物理実験ラボを改造・保守する開発者向けの詳細資料です。

## リポジトリ構成と「部品対応表」

**方針：同じ形の部品は1か所にだけ置く（同型散在の禁止）。**
「この部品はどこを直せばいいか」は必ずこの表で引きます。

| 直したいもの | 触るファイル | 備考 |
|---|---|---|
| **グラフ描画**（時間軸圧縮・目盛り・自動スケール） | `src/lab-common.js` | 3軸ページ共通の正本 |
| **タップ操作**（線タップ=値 / 線外タップ=拡大） | `src/lab-common.js` | 同上 |
| **▶⏸ / 🗑 の挙動** | `src/lab-common.js` | 同上 |
| タップ値の桁数（有効数字3桁） | `src/lab-common.js` の `toPrecision(3)` | |
| ヘッダー現在値の桁数 | `src/` 各ページの `digits:` 設定 | 現在は全ページ小数1桁 |
| 加速度センサーとの接続・iOS符号補正 | `src/acceleration.html` の `<script>` | |
| ジャイロとの接続 | `src/gyroscope.html` の `<script>` | |
| 磁気センサーとの接続・非対応案内 | `src/magnetometer.html` の `<script>` | |
| **🔰チュートリアルの器**（進捗ドット・あと◯つ・完了/もっとやる・localStorage・🔰トグル・CSS） | `src/tutorial.js` | 加速度・音響SW共通の正本 |
| チュートリアルの**ステップ内容**（判定・文言・順序） | 各ページの `STEPS` / `MORE` 定義 | 加速度=`src/acceleration.html`、音響SW=`src/stopwatch.html` |
| メニュー（並び・説明文・テーマ色） | `src/index.html` | |
| GPS（変位/速度/加速度タブ） | `src/location.html` | まだ独自実装 |
| 音響ストップウォッチの計測ロジック | `src/stopwatch.html` の `<script>` | チュートリアルの器は `tutorial.js` |
| 音のスペクトル | `src/sound.html` | まだ独自実装（メニュー非表示） |
| コンパス | `src/compass.html` | まだ独自実装（メニュー非表示） |
| **ホーム画面へ追加（PWA）** | `manifest.json` / `sw.js` / `icons/`（すべて直下） | 生成物ではなく手で直す |
| オフライン時に出る画面 | `src/offline.html` | 他ページと同じく `build.py` で直下へ生成される |

## 3軸センサーページのしくみ

`acceleration / gyroscope / magnetometer` の3ページは同じ形です。
各ページは `createXYZLab({unit, digits, padMin, noDataMsg, start})` を1回呼ぶだけで、
グラフも操作も `lab-common.js` が面倒を見ます。ページ側に残っているのは
「そのセンサーからどうデータを取るか（start関数）」だけです。

## 単一HTML化のしくみ（build.py）

**リポジトリ直下の `*.html` は全ページ生成物です。直接編集しません。**

編集するのは `src/` の方です。編集後に次を実行すると、共有JSを埋め込んだ単一HTMLが
リポジトリ直下に生成されます。依存はPython標準機能だけです。

```bash
python3 build.py
```

単一HTMLをローカル保存して `file://` で開いても、センサーとマイクは動きません。
安全なコンテキストであるHTTPSから開く必要があります。このため、ダウンロードボタンは撤去しています。

### 直下にある「生成物ではない」ファイル

`*.html` 以外の直下ファイルは手で直します。ブラウザがサイトのルートから読むものなので、
`src/` に置けません。

| ファイル | 役割 |
|---|---|
| `manifest.json` | ホーム画面へ追加したときの名前・色・アイコン |
| `sw.js` | Service Worker。通信に失敗したとき `offline.html` を返すだけ |
| `icons/` | `icon.svg` / `icon-maskable.svg` が正本。PNGは `convert` で生成 |

公開先が `https://tatsuro-ueda.github.io/physics-lab/` というサブパスなので、
**これらの参照はすべて相対パスで書きます**（`/sw.js` と書くと `tatsuro-ueda.github.io` の
直下を指して404になる）。manifest の `start_url` / `scope` も `./` です。

アイコンPNGの作り直し:

```bash
convert -background none icons/icon.svg -resize 512x512 icons/icon-512.png
convert -background none icons/icon.svg -resize 192x192 icons/icon-192.png
convert -background none icons/icon-maskable.svg -resize 512x512 icons/icon-maskable-512.png
for i in icons/*.png; do convert "$i" -depth 8 -strip PNG32:"$i"; done
```

## チュートリアルのしくみ（共通エンジン）

チュートリアルの「器」（進捗ドット・あと◯つ・完了/もっとやる・localStorage・🔰トグル・見た目）は
`src/tutorial.js` の `createTutorial({...})` が持ちます。各ページは `STEPS`（順序固定）と
`MORE`（もっとやる用）のステップ定義を渡し、入力を `tut.tick(e)`（動き駆動＝加速度）または
`tut.event(name,data)`（イベント駆動＝音響SW）で与えます。器の変更先は `tutorial.js` の1ファイルです。

## 設計上の約束

- アプリのコードは実行時に外部CDNや外部APIへ依存しない。必要なライブラリ（uPlot・driver.js）は `src/` に同梱し、`build.py` で単一HTMLへ埋め込む。理由：学校ネット制限・長期保守
- テーマ色は黄色 `#ffe000`、軸色は X=`#4C8DF0`（青）/ Y=`#4FC96B`（緑）/ Z=`#F2C744`（黄）
- 軸ラベルには「正の向き」まで書く（例：アプリでは東を正）
- iOS Safariは加速度の符号がW3C仕様と逆なので、`IOS_SIGN` で補正する（phyphox-iOSの `kG=-9.81` と同じ考え方）

## GPS のグラフと軌跡を直す場所

- 時間とともに変わるグラフは [location.html](../src/location.html) の `createTimeSeriesCharts` 呼び出しで表示項目を設定する。描画の共通処理は [lab-common.js](../src/lab-common.js) の同名の関数にある。
- 上から見た軌跡の向きや自動ズームは [location.html](../src/location.html) の `drawTrack` で調整する。時系列グラフとは別の処理。

## 今後の整理（同型散在の残り）

- `sound.html` / `compass.html` は旧デザインの独自実装（メニュー非表示）。使う判断が固まったら共通様式へ移す

## 関連資料

- [アーキテクチャ](architecture.md)
- [リポジトリ構造](repository-structure.md)
- [コーディングルール](coding-rules.md)
- [UX方針](UX-policy.md)
- [保守担当者向け運用手順](maintainer-operations.md)
