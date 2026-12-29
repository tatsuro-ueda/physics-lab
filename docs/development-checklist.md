---
status: latest
dateCreated: 2026-07-19
dateModified: 2026-12-29
checklist_provenance: {"body_sha256": "ef061ab582bba757a1e0bc0c772bef8e74fcf79509a06069c50db214f4c484d6", "fingerprint": "fae7d44674224951bc8c62f4b10b9e870c3ede1005f2fbb7cb4a02c9b332adc0", "provider": "exe-llm", "source_sha256": {"docs/UX-policy.md": "56a1f90ed3f82d7d72f3164e13cc1f3e1986f1384470882eac67e35a5a87047c", "docs/architecture.md": "a235fcf9aeafb65bc7a215f5adb931a4f265d7fc975197bcb89721371c1db734", "docs/coding-rules.md": "1af17c6c8df149498bde5f784d2e0fe6a8e3388a08ae3729eae7353ea1b178a4", "docs/repository-structure.md": "c4977dba5132c044ce703acf63cb73fba0005454c12f5d2807753cd0e2b62276"}, "version": 3}
---

# 開発チェックリスト

誤りに気づくためのトリガーです。引っかかったら根拠のdocsと対応するtestsを確認してください。対象外の章は理由を付けて扱ってください。

## 生成時の注意

- 加速度変更後の30秒以内の開始、権限拒否後の再試行、iPhone Safariでの折り返しと押しやすさは未確認です。

## サイト共通の物差し

**読むとき** ヘッダーの高さや色、計測値・3軸の見分け方、共通部品・読み上げ名、画面幅や縦横の表示を変える

- [ ] ヘッダーの高さと共通配色が崩れないか？（根拠：docs/UX-policy.md:15）
- [ ] 本文幅・計測値の桁揃え・カード構成が崩れないか？（根拠：docs/UX-policy.md:16）
- [ ] 3軸を規定色と色以外の手掛かりで識別できるか？（根拠：docs/UX-policy.md:17）
- [ ] 同じ操作でSVGや読み上げ名がそろっているか？（根拠：docs/UX-policy.md:18）
- [ ] 横向きや狭い画面で操作を妨げないか？（根拠：docs/UX-policy.md:14）

## A. アーキテクチャ

**読むとき** 計測・描画・状態や入力の扱い、権限・外部通信、初回案内・判定・停止処理、正本と配布物の関係を変える

- [ ] 共通仕様や状態の正本が複製されていないか？（根拠：docs/architecture.md:6）
- [ ] ページごとの状態やエラー文を専用HTMLに置いたか？（根拠：docs/architecture.md:15）
- [ ] ページ固有コードに共通責務が混入しないか？（根拠：docs/architecture.md:7）
- [ ] 画面の成功とチュートリアル合格がずれないか？（根拠：docs/architecture.md:8）
- [ ] 画面離脱後もセンサーやマイクを占有しないか？（根拠：docs/architecture.md:9）
- [ ] 学校端末で外部通信なしに実行できるか？（根拠：docs/architecture.md:10）
- [ ] src正本から配布HTMLを再現できるか？（根拠：docs/architecture.md:11）
- [ ] 3軸計測や操作機能が共通部品から漏れないか？（根拠：docs/architecture.md:16）
- [ ] チュートリアルの進捗や通知責務が分散しないか？（根拠：docs/architecture.md:17）
- [ ] 初回案内の起動や既読保存が分散しないか？（根拠：docs/architecture.md:18）
- [ ] ローカルJS・CSSが配布HTMLから欠落しないか？（根拠：docs/architecture.md:19）
- [ ] センサー入力の処理順が入れ替わらないか？（根拠：docs/architecture.md:22）
- [ ] イベント型ページの状態遷移が失われないか？（根拠：docs/architecture.md:23）
- [ ] 表示更新がチュートリアルへ通知されるか？（根拠：docs/architecture.md:23）
- [ ] チュートリアルへ仮の状態を返していないか？（根拠：docs/architecture.md:25）
- [ ] 権限要求が利用者操作なしに始まらないか？（根拠：docs/architecture.md:29）
- [ ] 非表示後も計測が続かないか？（根拠：docs/architecture.md:30）
- [ ] 非表示後に入力資源が残らないか？（根拠：docs/architecture.md:30）
- [ ] 画面復帰時に計測が自動再開しないか？（根拠：docs/architecture.md:31）
- [ ] 既読と進捗の保存キーがページ間で衝突しないか？（根拠：docs/architecture.md:32）
- [ ] 計測リセットで学習進捗まで消えないか？（根拠：docs/architecture.md:33）
- [ ] 差分に空白エラーが残っていないか？（根拠：docs/architecture.md:37）
- [ ] 変更で回帰テストが失敗しないか？（根拠：docs/architecture.md:38）
- [ ] 配布HTMLを問題なく再生成できるか？（根拠：docs/architecture.md:39）
- [ ] 共通部品の変更が利用ページから漏れないか？（根拠：docs/architecture.md:40）
- [ ] センサーや権限変更が実機HTTPSで壊れないか？（根拠：docs/architecture.md:41）
- [ ] 複数ページの同じ変更が重複実装されないか？（根拠：docs/architecture.md:44）
- [ ] 共通APIの追加で既存ページが壊れないか？（根拠：docs/architecture.md:45）
- [ ] ページ固有の物理的意味が共通部品へ漏れないか？（根拠：docs/architecture.md:46）
- [ ] ルートHTMLだけに修正が残っていないか？（根拠：docs/architecture.md:47）

## B. 配置・責務分担

**読むとき** src/ 以下（HTML・JS・CSSなど）を直すときは毎回読む。全参照ページの検証・生成物の更新、テストや仕様の置き場、オフライン利用を含む

- [ ] ルートのHTMLはbuild.pyで作り直したか？（根拠：docs/repository-structure.md:25）
- [ ] 生成処理がsrc正本からルートHTMLを作るか？（根拠：docs/repository-structure.md:5）
- [ ] 共通JSとCSSもsrc側を直しているか？（根拠：docs/repository-structure.md:6）
- [ ] 配布ページの修正がsrc正本に入っているか？（根拠：docs/repository-structure.md:12）
- [ ] 恒久ルールや設計書がdocs外へ散らばらないか？（根拠：docs/repository-structure.md:7）
- [ ] 回帰テストや自動検査がtests外へ散らばらないか？（根拠：docs/repository-structure.md:8）
- [ ] ルートHTMLが単一HTML生成物でなくならないか？（根拠：docs/repository-structure.md:9）
- [ ] 3軸グラフや共通操作がページごとに分岐しないか？（根拠：docs/repository-structure.md:13）
- [ ] 体験チュートリアルがtutorial.jsから外れないか？（根拠：docs/repository-structure.md:14）
- [ ] 初回オンボーディングがtour.jsから外れないか？（根拠：docs/repository-structure.md:15）
- [ ] ベンダー資産に独自変更が混入しないか？（根拠：docs/repository-structure.md:16）
- [ ] ページ固有の入力や課題が共通コードへ漏れないか？（根拠：docs/repository-structure.md:19）
- [ ] 共通部品がページ内へ複製されないか？（根拠：docs/repository-structure.md:20）
- [ ] 共通ファイル修正で参照ページを検証し漏らさないか？（根拠：docs/repository-structure.md:21）
- [ ] ルートHTMLへ直接修正が入らないか？（根拠：docs/repository-structure.md:24）
- [ ] src変更後の生成物がコミットや配布から漏れないか？（根拠：docs/repository-structure.md:26）
- [ ] 修正が生成物だけに残らないか？（根拠：docs/repository-structure.md:27）
- [ ] 配布や実機検証がfile環境だけで済まされないか？（根拠：docs/repository-structure.md:28）
- [ ] 現行規約の正本が指定4文書から分散しないか？（根拠：docs/repository-structure.md:31）
- [ ] 開発チェックリストが現行規約と食い違わないか？（根拠：docs/repository-structure.md:32）
- [ ] 個別機能の設計がdocs/specs外へ置かれないか？（根拠：docs/repository-structure.md:33）
- [ ] 承認済み設計や実装計画がsuperpowers外へ置かれないか？（根拠：docs/repository-structure.md:33）
- [ ] 恒久ルールと個別設計が同じ文書に混在しないか？（根拠：docs/repository-structure.md:34）
- [ ] 共通部品の不具合が直接の回帰テストなしで再発しないか？（根拠：docs/repository-structure.md:37）
- [ ] 新規ページをルートHTMLから作っていないか？（根拠：docs/repository-structure.md:38）
- [ ] 新規ページ追加で索引・テスト・生成物が欠けないか？（根拠：docs/repository-structure.md:38）
- [ ] 複数ページ連動処理が各ページへ重複しないか？（根拠：docs/repository-structure.md:39）
- [ ] 計測対象固有の処理が共通部品へ混入しないか？（根拠：docs/repository-structure.md:39）
- [ ] 恒久ルール・個別設計・回帰防止の置き場を誤らないか？（根拠：docs/repository-structure.md:40）
- [ ] 授業中に外部接続なしで動かなくならないか？（根拠：docs/repository-structure.md:48）

## C. 開発規約

**読むとき** 実装・テスト・仕様書・開発手順を直すときは毎回読む。共通処理・判定・配布と端末の制約も含む

- [ ] 仕様や判定条件の正本が食い違わないか？（根拠：docs/coding-rules.md:8）
- [ ] 複数ページの同じ処理が重複しないか？（根拠：docs/coding-rules.md:10）
- [ ] ページ固有コードが共通責務を抱えないか？（根拠：docs/coding-rules.md:12）
- [ ] 同じグラフにページ別実装や分岐が増えないか？（根拠：docs/coding-rules.md:14）
- [ ] 成功表示と合格判定の状態が食い違わないか？（根拠：docs/coding-rules.md:16）
- [ ] センサーやマイクを必要になる前から確保していないか？（根拠：docs/coding-rules.md:18）
- [ ] ルートHTMLを直編集して変更が消えないか？（根拠：docs/coding-rules.md:20）
- [ ] 外部CDN障害で学校内実行が止まらないか？（根拠：docs/coding-rules.md:22）
- [ ] 共通部品の入出力変更で既存ページが壊れないか？（根拠：docs/coding-rules.md:24）
- [ ] 共通部品がページ固有の物理計算まで抱えていないか？（根拠：docs/coding-rules.md:26）

## D. UX方針

**読むとき** グラフの読み取り・拡大・開始・停止、案内・失敗時の操作や観察結果を変える。センサーや判定側の変更も含む

- [ ] 初回案内の×が選択時も読めて押せるか？（根拠：docs/UX-policy.md:83）
- [ ] 30秒以内に見る対象と操作結果が伝わるか？（根拠：docs/UX-policy.md:6）
- [ ] 説明を読むだけの体験になっていないか？（根拠：docs/UX-policy.md:7）
- [ ] 設定や説明が観察領域を圧迫しないか？（根拠：docs/UX-policy.md:8）
- [ ] 開始前に観察方法の設定を求めないか？（根拠：docs/UX-policy.md:9）
- [ ] 失敗案内が利用者を責めて行動を示さないか？（根拠：docs/UX-policy.md:10）
- [ ] 横向きを妨げてx/y値を回避不能にしないか？（根拠：docs/UX-policy.md:14）
- [ ] ヘッダーが不要な要素で埋まらないか？（根拠：docs/UX-policy.md:15）
- [ ] 主要ボタンが押しにくく見分けにくくないか？（根拠：docs/UX-policy.md:21）
- [ ] 通常グラフのタップで拡大できるか？（根拠：docs/UX-policy.md:22）
- [ ] 拡大中、停止時だけグラフの線を押して値を読めるか？（根拠：docs/UX-policy.md:22）
- [ ] 線から離れた所を押すとグラフが縮小するか？（根拠：docs/UX-policy.md:22）
- [ ] ヒントや表示値が画面状態と食い違わないか？（根拠：docs/UX-policy.md:23）
- [ ] 状態・ボタン・内部動作が矛盾しないか？（根拠：docs/UX-policy.md:24）
- [ ] 未取得値を有効な数値と誤認しないか？（根拠：docs/UX-policy.md:25）
- [ ] 開始前にセンサー権限を要求しないか？（根拠：docs/UX-policy.md:29）
- [ ] エラーを読んで次に何を試すか分かるか？（根拠：docs/UX-policy.md:31）
- [ ] 端末差や拒否理由を区別して復旧を案内できるか？（根拠：docs/UX-policy.md:30）
- [ ] 画面を離れた計測が継続・自動再開しないか？（根拠：docs/UX-policy.md:32）
- [ ] マイク補正が計測値を変えていないか？（根拠：docs/UX-policy.md:33）
- [ ] エラー後にページ内から再試行できるか？（根拠：docs/UX-policy.md:34）
- [ ] 初回案内が場所案内以外に使われていないか？（根拠：docs/UX-policy.md:38）
- [ ] 初回案内が再訪時に自動表示・4段階化しないか？（根拠：docs/UX-policy.md:38）
- [ ] 最終案内が「チュートリアル」ボタンを指すか？（根拠：docs/UX-policy.md:39）
- [ ] 案内の完了・スキップがページ間で混同されないか？（根拠：docs/UX-policy.md:40）
- [ ] ヘッダーのチュートリアルを初回に発見できるか？（根拠：docs/UX-policy.md:41）
- [ ] 複数課題や進捗不明で迷わないか？（根拠：docs/UX-policy.md:42）
- [ ] 成功表示と自動合格の判定がずれないか？（根拠：docs/UX-policy.md:43）
- [ ] 再読み込みや完了後に進路を失わないか？（根拠：docs/UX-policy.md:44）
- [ ] 案内が難解で複数操作を要求しないか？（根拠：docs/UX-policy.md:47）
- [ ] 呼称の不一致や能力を決めつける文言がないか？（根拠：docs/UX-policy.md:48）
- [ ] 権限拒否後に利用者が行き止まりにならないか？（根拠：docs/UX-policy.md:49）
- [ ] チュートリアルを完了後の選択まで完走できるか？（根拠：docs/UX-policy.md:49）
- [ ] 加速度の開始・停止表示が状態とずれないか？（根拠：docs/UX-policy.md:71）
- [ ] 停止後の開始で同じグラフを継続できるか？（根拠：docs/UX-policy.md:57）
- [ ] 初回案内だけで計測や権限要求が始まらないか？（根拠：docs/UX-policy.md:73）
- [ ] 開始ボタンが指で押しづらい高さになっていないか？（根拠：docs/UX-policy.md:74）
- [ ] 初回案内を閉じてから開始場所が分かるか？（根拠：docs/UX-policy.md:72）
- [ ] 開始の記号と文字が別のボタンに見えないか？（根拠：docs/UX-policy.md:80）
