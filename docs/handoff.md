# 強み診断コンパニオンアプリ - 開発引き継ぎメモ(Claude Code移行用)

作成日: 2026-07-22 / 用途: Claude Codeでの実装フェーズにそのまま引き継ぐための資料。Coworkでの企画〜プロトタイプ〜キャラクター素材制作は完了し、ここから実装フェーズに入る。

このフォルダ(`coaching-companion-app-handoff/`)には、これまでCoworkで作った成果物が全部入っている。GitHubリポジトリ `coaching-companion-app` の中身と対応させながら読んでほしい。

## 1. コンセプト

CliftonStrengths認定コーチングの、セッションとセッションの間をつなぐ継続エンゲージメントツール。

流れ:
1. クライアントが自身のCliftonStrengths(またはMBTI)の診断結果を入力する
2. 診断結果に基づいて、推奨される日々の行動ルール候補が提示される
3. 候補の中から、その日「絶対やる」ものを3つだけ選ぶ
4. 実行できたかを記録すると、アプリ内のキャラクター(木)が育つ

既存の「相棒アプリ」(FXトレード版、Googleフォーム+スプレッドシート+Apps Script+GitHub Pages)の技術基盤・育成ロジックを踏襲した派生版。

## 2. 現在のステータス

**完了**: 資質→行動ルールのマッピング設計、「今日の3つを選ぶ」UXの試作、カウント記録・偏り検知・AI提案ロジックの設計、育成ロジックの移植、キャラクター(強みの木)の確定と全15枚のイラスト、GitHubリポジトリ作成・GitHub Pages公開。

**未着手**: データ入力の実際の仕組み(Googleフォーム+Apps Script)、「今日の3つを選ぶ」画面の本実装、複数パネルをまとめるindex.htmlシェル、偏り検知→AI提案の実アプリへの組み込み。

## 3. このフォルダの中身

| ファイル | 内容 |
|---|---|
| `strength_action_mapping.md` / `.json` | CliftonStrengths上位10資質(個別化・アレンジ・着想・成長促進・学習欲・分析思考・ポジティブ・コミュニケーション・適応性・最上志向)ごとの推奨行動ルール候補(各3つ) |
| `mbti_action_mapping.json` | MBTI 4分類8トレイト(E/I, S/N, T/F, J/P)ごとの推奨行動ルール候補。CliftonStrengthsと同じ「trait→ルール候補プール→3つ選択」エンジンで動く設計 |
| `app_flow_design.md` | 「今日の3つを選ぶ」UXの設計、複数診断タイプ(CliftonStrengths/MBTI)に対応する共通アーキテクチャ、カウント記録・偏り検知・AI提案ロジックの仕様 |
| `daily_pick_simulator.py` | 上記ロジックのシミュレーションスクリプト(ESFPで10日分試した実績あり)。実装の参考用 |
| `app_prototype_esfp.html` | 「今日の3つ選ぶ→カウント表示→AI提案」の単体HTMLプロトタイプ。UIの参考用(本実装ではない) |
| `growth_logic_design.md` | 育成ロジック(FX版からの移植)。ポイント計算式・レベル計算式・ステージ閾値・気分判定ロジックの仕様 |
| `character_asset_brief.md` | キャラクター(強みの木)の画像仕様書。15枚の命名規則・ビジュアル方向性 |
| `character_panel_coaching.html` | 育成ロジック実装済みのキャラクターパネル本体(FX版`character_panel.html`を移植・改修) |
| `character_assets/` | 完成済みイラスト15枚(5ステージ×3気分)+汎用フォールバック3枚 |

## 4. 育成ロジック仕様(要点)

- ポイント = その日選んだ3つのルールのうち実行できた数(0〜3)
- 通算ポイント = 全日の合計
- レベル = `floor(通算pt ÷ 21) + 1`(1レベル=満点3pt×7日ペースが目安)
- ステージ(5段階、`character_panel_coaching.html`内`STAGES`定数): 双葉(Lv1, key: sprout) → 若木(Lv5, key: sapling) → 一人前の木(Lv15, key: fullfledged) → 大木(Lv30, key: bigtree) → 巨木(Lv50, key: ancient)
- 気分(3種、`MOODS`定数): happy(今日3/3実行)・neutral(1〜2/3実行)・sad(0/3実行)
- 連続記録 = 直近から遡って満点(3/3)の日が何日連続しているか
- 詳細な設計意図・数値根拠は`growth_logic_design.md`参照

## 5. キャラクター仕様(要点)

- テーマ: 「強みの木」。小さな双葉が、日々の実行を積み重ねて大きな木へ育っていくストーリー
- 画像ファイル名規則: `character_assets/tree-{stageKey}-{moodKey}.png`(例: `tree-fullfledged-happy.png`)
- 解像度: 800×1000px、背景込み(透過なし)
- 15枚すべて`character_assets/`フォルダに用意済み。加えて汎用フォールバック3枚(`tree-happy.png`/`tree-neutral.png`/`tree-sad.png`、内容は「一人前の木」を暫定流用)も用意済み
- 詳細仕様は`character_asset_brief.md`参照

## 6. GitHubリポジトリの現状

- リポジトリ名: `coaching-companion-app`(Koji氏のGitHubアカウント配下、新規作成)
- GitHub Pages公開URL: `https://watanabekoji0714-source.github.io/coaching-companion-app/`
- 現時点でアップロード済み: `character_panel_coaching.html`、および「一人前の木」3枚を暫定フォールバック(`tree-happy.png`等)としてアップロードし、動作確認済み(Koji氏が実機で確認済み)
- **未アップロード**: このフォルダにある残り12枚(双葉・若木・大木・巨木のステージ別画像)。`character_assets/`フォルダの中身をそのまま上書きアップロードすれば全ステージ反映される
- git連携なし。GitHubのWeb画面から手動アップロードする運用(FX版と同じ)

## 7. データソースの設計(未着手・次のアクション)

FX版と同じ構成(Googleフォーム→スプレッドシート→JSONP読み込み)を踏襲する想定。まだフォーム自体を作っていない。

想定するスプレッドシート列構成(`character_panel_coaching.html`内の`COL`定数と対応):
- A列: 日付
- B列: その日実行できた数(0〜3)
- C列: メモ(任意)

Googleフォームで「今日選んだ3つのルール」を提示し、実行有無をチェックさせて、Apps Script側で実行数を集計してB列に書き込む、という設計が必要(FX版のApps Script構成を参考にできる)。

## 8. Claude Codeでの次のアクション(優先順位案)

1. Googleフォーム+Apps Scriptの構築(強みマッピングまたはMBTIマッピングから、その日の3択候補を出す→実行有無を記録→スプレッドシートに集計)
2. 「今日の3つを選ぶ」画面の本実装(`app_prototype_esfp.html`のロジックを土台に、実データ(スプレッドシート/フォーム)と連携させる)
3. 複数パネル(強み診断アップロード/資質選択、今日のアクション、相棒(キャラクター)、記録履歴)をまとめる`index.html`シェルの作成(FX版のタブ+スワイプ構成を参考に)
4. 残り12枚のキャラクター画像をGitHubにアップロードし、全ステージの見た目を反映
5. 偏り検知→AI提案ロジック(`app_flow_design.md`のセクション5)を実アプリに組み込み
6. CliftonStrengthsレポート(PDF)アップロード・パース機能(`pdftotext -layout`で抽出実績あり、別チャットで検証済み)

## 9. 参考: Coworkで動いていたスケジュールタスク

Cowork側に`coaching-app-daily-report`という毎日22時頃実行の作業日報スケジュールタスクを作成済み(Cowork内のセッションフォルダを対象にした日報)。Claude Code移行後、開発の主戦場がこちらのローカルリポジトリに移るなら、日報の対象をこのフォルダ(またはGitHubリポジトリ)に向け直すか、Cowork側のタスクを停止するか、方針を決めた方がよい。
