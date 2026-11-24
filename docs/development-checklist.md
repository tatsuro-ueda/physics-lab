---
status: latest
dateCreated: 2026-07-19
dateModified: 2026-11-25
checklist_provenance: {"body_sha256": "5f29ef4efc65a643844a4cf0dfb3fd36e78916eac13710cbf7a2e84364b6b640", "fingerprint": "15fb94e3469002d3f22082195e10c2d306c0effa07ac90a738165e54e7f3dc42", "provider": "exe-llm", "source_sha256": {"docs/UX-policy.md": "efdf85c59ce5544ed64bd319ab1f283c5e36c01c0644f00108e90920c688b7dd", "docs/architecture.md": "a235fcf9aeafb65bc7a215f5adb931a4f265d7fc975197bcb89721371c1db734", "docs/coding-rules.md": "1af17c6c8df149498bde5f784d2e0fe6a8e3388a08ae3729eae7353ea1b178a4", "docs/repository-structure.md": "c4977dba5132c044ce703acf63cb73fba0005454c12f5d2807753cd0e2b62276"}, "version": 3}
---

# 開発チェックリスト

生成元docsから抽出した確認項目です。対象外の章は理由を付けて扱ってください。

## 生成時の注意

- docs/UX-policy.mdにはサイト共通の色とヘッダー高の具体値がありますが、本文幅の具体値、行間、角丸トークン、余白尺度の規定がありません。記載のない値はチェック項目へ補っていません。

## サイト共通の物差し

- [ ] ヘッダーは高さ52pxを基準とし、黄色`#ffe000`と暗色文字で全ページを統一している（根拠：docs/UX-policy.md:15）
- [ ] 本文幅を抑え、計測値には`font-variant-numeric: tabular-nums`を適用している（根拠：docs/UX-policy.md:16）
- [ ] 関連する調整項目は散在させず、内容のまとまりごとにカードへ収めている（根拠：docs/UX-policy.md:16）
- [ ] 3軸色はX=`#4C8DF0`、Y=`#4FC96B`、Z=`#F2C744`で統一している（根拠：docs/UX-policy.md:17）
- [ ] 3軸などの情報は規定色だけに意味を持たせず、文字や位置でも識別可能にしている（根拠：docs/UX-policy.md:17）
- [ ] 同じ操作には全ページで同じSVGを使い、`title`と必要な`aria-label`を付けている（根拠：docs/UX-policy.md:18）
- [ ] CSSや画面を変更した場合、代表ページを広い画面と狭い画面で比較し、横向きでも利用を妨げないことを実測確認した（根拠：docs/UX-policy.md:14）

## A. アーキテクチャ

- [ ] 同じ仕様、状態、部品を複数箇所へ複製せず、正本を一か所だけに保っている（根拠：docs/architecture.md:6）
- [ ] ページ固有コードの責務を、入力取得、物理量変換、ページ固有文言、課題に限定している（根拠：docs/architecture.md:7）
- [ ] 画面上の成功とチュートリアルの合格判定を、同じ状態またはイベントへ接続している（根拠：docs/architecture.md:8）
- [ ] センサーとマイクは必要な間だけ確保し、利用画面を離れた時点で解放している（根拠：docs/architecture.md:9）
- [ ] 学校端末で単独実行できるよう、実行時に外部ネットワークへ依存していない（根拠：docs/architecture.md:10）
- [ ] `src/`の正本から、配布用の単一HTMLを再現可能な手順で生成している（根拠：docs/architecture.md:11）
- [ ] `src/*.html`にはページ固有HTML、入力購読、単位・符号補正、状態機械、固有エラー文だけを置いている（根拠：docs/architecture.md:15）
- [ ] `src/lab-common.js`が3軸計測の保持、グラフ描画、タップ、拡大縮小を担っている（根拠：docs/architecture.md:16）
- [ ] `src/lab-common.js`が開始・停止・削除と、チュートリアルへ公開する状態を担っている（根拠：docs/architecture.md:16）
- [ ] `src/tutorial.js`が体験チュートリアルのDOM、進捗、保存、`tick`、`event`を担っている（根拠：docs/architecture.md:17）
- [ ] `src/tour.js`が初回オンボーディングの起動、既読保存、driver.jsのラッパーを担っている（根拠：docs/architecture.md:18）
- [ ] `build.py`が参照先のローカルJS・CSSをインライン化し、ルートHTMLを生成している（根拠：docs/architecture.md:19）
- [ ] センサー型ページは開始操作、許可取得、入力補正、`lab.push()`、UI更新、`tut.tick(e)`の順で処理している（根拠：docs/architecture.md:22）
- [ ] イベント型ページは`idle / armed / running / paused`をページ固有コードで管理している（根拠：docs/architecture.md:23）
- [ ] イベント型ページでは表示更新と同時に、対応する状態を`tut.event()`へ通知している（根拠：docs/architecture.md:23）
- [ ] 画面表示だけを更新し、チュートリアルへ状態やイベントを通知しない実装を入れていない（根拠：docs/architecture.md:24）
- [ ] チュートリアルが参照する状態には、実状態と異なる仮値や固定値を返していない（根拠：docs/architecture.md:25）
- [ ] センサーやマイクの権限要求は、利用者自身のクリックまたはタップを起点にしている（根拠：docs/architecture.md:29）
- [ ] `visibilitychange`でページが隠れたら、進行中の計測を停止している（根拠：docs/architecture.md:30）
- [ ] ページが隠れたら、登録したリスナー、MediaStream、AudioContextを解放している（根拠：docs/architecture.md:30）
- [ ] 別タブや別アプリからページへ復帰したとき、計測を利用者操作なしに自動再開していない（根拠：docs/architecture.md:31）
- [ ] オンボーディング既読状態は、ページごとに一意な`localStorage`キーへ保存している（根拠：docs/architecture.md:32）
- [ ] チュートリアル進捗は、ページごとに一意な`localStorage`キーへ保存している（根拠：docs/architecture.md:32）
- [ ] 計測データをリセットしても、保持すべき学習進捗まで同時に消さない構造にしている（根拠：docs/architecture.md:33）
- [ ] 変更内容に対して`git diff --check`を実行し、空白エラーがないことを確認している（根拠：docs/architecture.md:37）
- [ ] `python3 -m unittest discover -s tests -v`を実行し、回帰テストが成功している（根拠：docs/architecture.md:38）
- [ ] `python3 build.py`を実行し、正本から配布用HTMLを問題なく再生成できている（根拠：docs/architecture.md:39）
- [ ] 共通部品を変更した場合、その部品を利用している全ページへ反映されたことを確認している（根拠：docs/architecture.md:40）
- [ ] センサー、マイク、権限処理を変更した場合、対象実機とHTTPS環境で手動確認している（根拠：docs/architecture.md:41）
- [ ] 複数ページに同じ変更が必要な場合、実装前に共通部品へ置けないか検討している（根拠：docs/architecture.md:44）
- [ ] 共通部品へ責務を追加する前に、既存ページを壊さないAPI境界を決めている（根拠：docs/architecture.md:45）
- [ ] 計測対象に固有の物理的意味を、汎用の共通部品へ過度に押し込んでいない（根拠：docs/architecture.md:46）
- [ ] 正本に存在せず、生成されたルートHTMLだけに存在する修正を作っていない（根拠：docs/architecture.md:47）

## B. 配置・責務分担

- [ ] `build.py`を、`src/`の正本からルートHTMLを生成するファイルとして扱っている（根拠：docs/repository-structure.md:5）
- [ ] `src/`を、配布ページおよび共有JavaScript・CSSの正本として扱っている（根拠：docs/repository-structure.md:6）
- [ ] `docs/`を、恒久ルール、チェックリスト、調査文書、設計書の置き場として扱っている（根拠：docs/repository-structure.md:7）
- [ ] `tests/`を、回帰テストおよび自動検査コードの置き場として扱っている（根拠：docs/repository-structure.md:8）
- [ ] ルートの`*.html`を、配布に用いる単一HTMLの生成物として扱っている（根拠：docs/repository-structure.md:9）
- [ ] 各ページは`src/<page>.html`を正本とし、`/<page>.html`を生成物として扱っている（根拠：docs/repository-structure.md:12）
- [ ] 3軸グラフとページ間で共通する操作は、`src/lab-common.js`へ配置している（根拠：docs/repository-structure.md:13）
- [ ] 体験チュートリアルの共通実装は、`src/tutorial.js`へ配置している（根拠：docs/repository-structure.md:14）
- [ ] 初回オンボーディングの共通実装は、`src/tour.js`へ配置している（根拠：docs/repository-structure.md:15）
- [ ] `uplot.js`、`driver.js`、`driver.css`をベンダー資産として無改変で保持している（根拠：docs/repository-structure.md:16）
- [ ] `src/*.html`にはページ固有のマークアップ、入力取得、単位・符号補正を配置している（根拠：docs/repository-structure.md:19）
- [ ] `src/*.html`にはページ固有の課題とオンボーディング対象を配置している（根拠：docs/repository-structure.md:19）
- [ ] 共通部品は`<script src>`や`<link>`で参照し、ページ内へ手作業で複製していない（根拠：docs/repository-structure.md:20）
- [ ] 共通ファイルを変更した場合、そのファイルを参照している全ページを検証対象にしている（根拠：docs/repository-structure.md:21）
- [ ] ルートの`*.html`は生成物として扱い、修正が必要な場合も直接編集していない（根拠：docs/repository-structure.md:24）
- [ ] ルートHTMLは手作業で更新せず、`python3 build.py`を使って再生成している（根拠：docs/repository-structure.md:25）
- [ ] `src/`を変更したコミットには、その変更に対応して再生成したルートHTMLを含めている（根拠：docs/repository-structure.md:26）
- [ ] `src/`などの正本に対応せず、生成物だけに存在する修正を作っていない（根拠：docs/repository-structure.md:27）
- [ ] 配布および対象実機での検証は、`file://`ではなくHTTPS環境で行っている（根拠：docs/repository-structure.md:28）
- [ ] 現行規約の正本をarchitecture、repository-structure、UX-policy、coding-rulesの4文書に置いている（根拠：docs/repository-structure.md:31）
- [ ] `development-checklist.md`を現行規約から導出するレビュー用派生物として扱っている（根拠：docs/repository-structure.md:32）
- [ ] 個別機能の設計文書は、恒久ルールと分けて`docs/specs/`へ配置している（根拠：docs/repository-structure.md:33）
- [ ] 承認済みの設計と実装計画は、恒久ルールと分けて`docs/superpowers/`へ配置している（根拠：docs/repository-structure.md:33）
- [ ] 恒久的なプロジェクト規約と、個別機能だけに適用する設計内容を同じ文書へ混在させていない（根拠：docs/repository-structure.md:34）
- [ ] 共通部品の不具合を修正した場合、その共通部品を直接検証する回帰テストを追加している（根拠：docs/repository-structure.md:37）
- [ ] 新しいページはルートHTMLから作らず、正本となる`src/<page>.html`を作成している（根拠：docs/repository-structure.md:38）
- [ ] 新しいページの追加時は、必要に応じて`src/index.html`、`tests/`、生成物も更新している（根拠：docs/repository-structure.md:38）
- [ ] 複数ページが同じ理由で一緒に変わる処理は、各ページへ複製せず共通部品に置いている（根拠：docs/repository-structure.md:39）
- [ ] 計測対象だけに固有の意味を持つ処理は、共通部品ではなくページ固有コードへ置いている（根拠：docs/repository-structure.md:39）
- [ ] 恒久ルールは`docs/`、個別設計は`docs/specs/`、回帰防止は`tests/`へ配置している（根拠：docs/repository-structure.md:40）
- [ ] ルートHTMLを直接編集する禁止事項に違反せず、必要な変更は正本へ加えている（根拠：docs/repository-structure.md:44）
- [ ] 共通部品をページ内へ複製する禁止事項に違反せず、共通の参照を維持している（根拠：docs/repository-structure.md:45）
- [ ] ベンダー資産へプロジェクト固有の変更を直接加えず、必要な処理を別の正本へ置いている（根拠：docs/repository-structure.md:46）
- [ ] `src/`を変更した後、対応する生成物を更新しないまま配布していない（根拠：docs/repository-structure.md:47）
- [ ] 授業中に外部接続できないと動作しないスクリプト、CSS、その他の参照を追加していない（根拠：docs/repository-structure.md:48）

## C. 開発規約

- [ ] 同じ仕様、状態、UI部品、判定条件を複数箇所へ写さず、正本を一か所に置いている（根拠：docs/coding-rules.md:8）
- [ ] 複数ページで同じ処理が必要な場合、実装前に共通部品へ置けないか検討している（根拠：docs/coding-rules.md:10）
- [ ] ページ固有コードの責務を、入力取得、物理量変換、ページ固有の文言、課題に限定している（根拠：docs/coding-rules.md:12）
- [ ] 加速度ページのグラフ描画部品を、不要な作り直しをせず位置ページでも再利用している（根拠：docs/coding-rules.md:14）
- [ ] 見た目や操作が同じグラフでは、ページ別の分岐を増やすより共通化を優先している（根拠：docs/coding-rules.md:14）
- [ ] 画面上の成功、内部状態、チュートリアルの合格判定を同じ状態源へ接続している（根拠：docs/coding-rules.md:16）
- [ ] センサーとマイクは必要な間だけ確保し、利用画面を離れた時点で解放している（根拠：docs/coding-rules.md:18）
- [ ] 編集対象を`src/`の正本に限定し、ルートHTMLを`python3 build.py`の生成物として扱っている（根拠：docs/coding-rules.md:20）
- [ ] 学校ネットワークでの利用を前提に、アプリの実行時に外部CDNへ依存していない（根拠：docs/coding-rules.md:22）
- [ ] 共通部品へ責務を追加する前に、既存ページを壊さない入力と出力の境界を決めている（根拠：docs/coding-rules.md:24）
- [ ] 計測対象に固有の物理的意味を、汎用の共通部品へ混在させていない（根拠：docs/coding-rules.md:26）
- [ ] 共通化する責務を、表示、操作、保存、進捗、状態管理の範囲に限定している（根拠：docs/coding-rules.md:26）

## D. UX方針

- [ ] 初見の利用者が30秒以内に、見る対象、押す場所、起きる結果を理解できる画面にしている（根拠：docs/UX-policy.md:6）
- [ ] 説明を読むだけで完結させず、利用者が実際に操作し観察することで理解できる体験にしている（根拠：docs/UX-policy.md:7）
- [ ] 物理現象と計測結果を画面の主役とし、設定項目や長い説明で観察領域を埋めていない（根拠：docs/UX-policy.md:8）
- [ ] 授業で最もよく使う観察方法を初期状態とし、開始前の設定操作を不要にしている（根拠：docs/UX-policy.md:9）
- [ ] 失敗時の案内は利用者を評価する表現にせず、次に取る具体的な行動を示している（根拠：docs/UX-policy.md:10）
- [ ] スマホ・タブレットの縦向きを基本にレイアウトしながら、横向きでの利用も妨げていない（根拠：docs/UX-policy.md:14）
- [ ] 端末によるx/y値の問題を回避不能にしないよう、向きを強制する縦向きガードを再導入していない（根拠：docs/UX-policy.md:14）
- [ ] ヘッダーには戻る、ページ名、主要操作、チュートリアルのうち必要な要素だけを置いている（根拠：docs/UX-policy.md:15）
- [ ] 主要ボタンは指で押しやすい寸法と配置にし、タップ可能な場所を見た目で判別可能にしている（根拠：docs/UX-policy.md:21）
- [ ] 通常表示のグラフをタップした場合、別の操作ではなくグラフの拡大として動作している（根拠：docs/UX-policy.md:22）
- [ ] 拡大表示での線タップによる値読み取りは、計測が一時停止中の場合だけ有効にしている（根拠：docs/UX-policy.md:22）
- [ ] 拡大表示では線から離れた場所のタップを値読み取りにせず、グラフの縮小として処理している（根拠：docs/UX-policy.md:22）
- [ ] ヒント、見出し値、吹き出し値を固定表示にせず、現在の画面状態に合わせて切り替えている（根拠：docs/UX-policy.md:23）
- [ ] 待機中、計測中、一時停止、完了、中断、エラーを互いに識別可能な状態として扱っている（根拠：docs/UX-policy.md:24）
- [ ] ボタンと状態文は、現在実行中の動作と、次に待っている状態が分かる内容にしている（根拠：docs/UX-policy.md:24）
- [ ] 値がまだ存在しない状態では、`--`など利用者が有効な数値と誤認しない表現を使っている（根拠：docs/UX-policy.md:25）
- [ ] センサーまたはマイクの権限要求は、利用者が開始ボタンを押した直後に行っている（根拠：docs/UX-policy.md:29）
- [ ] 権限拒否、API非対応、センサー非搭載、データ未取得を、判別可能な範囲で区別して案内している（根拠：docs/UX-policy.md:30）
- [ ] エラー文を技術用語だけで終わらせず、利用者が次に確認または操作する内容を記載している（根拠：docs/UX-policy.md:31）
- [ ] 別タブや別アプリへ移った時点で計測を停止し、戻った場合も自動的には再開していない（根拠：docs/UX-policy.md:32）
- [ ] マイク計測では自動ゲイン、ノイズ抑制、エコー除去を原則として無効にしている（根拠：docs/UX-policy.md:33）
- [ ] エラーは利用中のページ内に表示し、可能な範囲で再読み込みせず再試行できるようにしている（根拠：docs/UX-policy.md:34）
- [ ] 初回オンボーディングは機能説明や課題に使わず、画面内の場所を案内する目的だけに使っている（根拠：docs/UX-policy.md:38）
- [ ] 初回オンボーディングは初回訪問時だけ自動開始し、案内を最大3ステップに収めている（根拠：docs/UX-policy.md:38）
- [ ] オンボーディングの最終ステップは、必ずチュートリアルボタン`#missionBtn`を指している（根拠：docs/UX-policy.md:39）
- [ ] オンボーディングから案内する課題機能の呼称を、画面全体で「チュートリアル」に統一している（根拠：docs/UX-policy.md:39）
- [ ] オンボーディングの完了またはスキップを、ページごとに一意な`localStorage`キーへ保存している（根拠：docs/UX-policy.md:40）
- [ ] チュートリアルを開始するボタンは、利用者が見つけられるようヘッダー内に配置している（根拠：docs/UX-policy.md:41）
- [ ] チュートリアルボタンは初回表示時に短いパルスを行い、存在を利用者へ知らせている（根拠：docs/UX-policy.md:41）
- [ ] チュートリアルの課題は同時に複数表示せず、利用者が取り組む一つだけを表示している（根拠：docs/UX-policy.md:42）
- [ ] チュートリアルには現在位置を示す進捗ドットと、未完了課題の残り件数を表示している（根拠：docs/UX-policy.md:42）
- [ ] 自動判定できる操作は追加の確定操作を求めず、成功した時点で次の課題へ自動的に進めている（根拠：docs/UX-policy.md:43）
- [ ] 画面に表示する成功とチュートリアルの合格判定に、同じイベントまたは状態を使用している（根拠：docs/UX-policy.md:43）
- [ ] チュートリアルの進捗は、ページを再読み込みした後も失われないよう保存している（根拠：docs/UX-policy.md:44）
- [ ] チュートリアル完了後に「最初から」「もっとやる」「閉じる」の三つの選択肢を提示している（根拠：docs/UX-policy.md:44）
- [ ] 画面の案内やエラーには、中学生が一度読めば理解できる難度の日本語を使用している（根拠：docs/UX-policy.md:47）
- [ ] 一つの案内文に複数の操作を詰め込まず、利用者が一度に行う操作を一つにしている（根拠：docs/UX-policy.md:47）
- [ ] 同じ操作や対象について、ボタン名と案内文で異なる用語を使わず呼称を統一している（根拠：docs/UX-policy.md:48）
- [ ] 「すぐ」「簡単」など、利用者の能力や置かれた状況を決めつける表現を避けている（根拠：docs/UX-policy.md:48）
- [ ] レビューでは、初見の利用者が30秒以内に画面と操作を理解できるか実際に確認している（根拠：docs/UX-policy.md:49）
- [ ] レビューでは、表示、ボタン、内部動作の間に相互に矛盾する状態がないか確認している（根拠：docs/UX-policy.md:49）
- [ ] レビューでは、権限を拒否した利用者が復旧方法を失って行き止まりにならないか確認している（根拠：docs/UX-policy.md:49）
- [ ] レビューでは、開始から完了後の選択肢までチュートリアルを実際に完走できるか確認している（根拠：docs/UX-policy.md:49）
- [ ] レビューでは、設定や説明ではなく物理現象と計測結果が画面の主役になっているか確認している（根拠：docs/UX-policy.md:49）
