# Googleフォーム + Apps Script 構築手順

Chrome拡張経由のブラウザ操作がこの開発環境ではブロックされていたため、Claude Codeが直接フォームを作ることができなかった。以下の手順で手動構築する(FX版と同じ設計思想)。所要時間目安: 15分程度。

## 前提: なぜこの設計にするか

- Googleフォームの「回答をスプレッドシートにリンク」を使うと、自動的にA列が`タイムスタンプ`になり、`character_panel_coaching.html`が期待する列構成(A:日付, B:実行数, C:メモ)とズレる。
- そのズレを避けるため、フォームの回答スプレッドシートへの自動リンクは使わず、**フォーム送信トリガーのApps Scriptが、任意のスプレッドシートの決まった列に書き込む**方式にする。
- これにより`character_panel_coaching.html`側のJSONP読み込み(`COL = {date:0, ruleCount:1, note:2}`)をそのまま使える。

## 手順1: スプレッドシートを新規作成

1. https://sheet.new を開く
2. シート名を「コーチング習慣記録」などに変更
3. 1行目にヘッダーを入れる: A1=`日付`, B1=`実行数`, C1=`メモ`
4. 右上の「共有」→「リンクを知っている全員」→閲覧者に設定(JSONP読み込みに必要。書き込みはApps Script経由なので編集権限を公開する必要はない)
5. URLの`.../spreadsheets/d/【ここがID】/edit#gid=【ここがgid、通常は0】`をメモしておく

## 手順2: フォームを新規作成

1. https://forms.new を開く
2. タイトル: 「今日の記録」
3. 質問を3つ作成:
   - **Q1**: 「日付」— 種類「日付」、必須。デフォルトで今日の日付が入るようにはならないので、回答時に選んでもらう
   - **Q2**: 「今日選んだ3つのうち、実行できた数」— 種類「ラジオボタン」、選択肢: `0`, `1`, `2`, `3`、必須
   - **Q3**: 「メモ(任意)」— 種類「記述式(段落)」、任意

## 手順3: Apps Scriptを紐付け

1. フォーム編集画面の右上「⋮」→「スクリプト エディタ」を開く(またはフォームの三点メニュー内)
2. デフォルトの`Code.gs`の中身を全部消して、以下を貼り付ける

```javascript
// ==== 設定: 手順1で作ったスプレッドシートのIDとシート名 ====
const TARGET_SPREADSHEET_ID = 'ここに手順1のスプレッドシートIDを貼る';
const TARGET_SHEET_NAME = 'シート1'; // 手順1で作ったシートのタブ名(既定は「シート1」)

// フォーム送信時に発火する関数。トリガー設定で「フォーム送信時」にこの関数を割り当てる
function onFormSubmit(e) {
  const responses = e.response.getItemResponses();
  let dateValue = '';
  let countValue = '';
  let noteValue = '';

  responses.forEach(function (item) {
    const title = item.getItem().getTitle();
    const answer = item.getResponse();
    if (title.indexOf('日付') !== -1) {
      dateValue = answer;
    } else if (title.indexOf('実行できた数') !== -1) {
      countValue = answer;
    } else if (title.indexOf('メモ') !== -1) {
      noteValue = answer;
    }
  });

  const ss = SpreadsheetApp.openById(TARGET_SPREADSHEET_ID);
  const sheet = ss.getSheetByName(TARGET_SHEET_NAME);
  sheet.appendRow([dateValue, Number(countValue), noteValue]);
}
```

3. 左側の時計アイコン(トリガー)→「トリガーを追加」
   - 実行する関数: `onFormSubmit`
   - イベントのソース: 「フォームから」
   - イベントの種類: 「フォーム送信時」
   - 保存時にGoogleアカウントの承認(このスクリプトがスプレッドシートを編集する許可)を求められるので許可する
4. 保存後、テストで1件フォーム送信してみて、手順1のスプレッドシートにA/B/C列でデータが1行追加されることを確認する

## 手順4: フォームURLを控える

1. フォーム編集画面の「送信」ボタン→リンクアイコンでURLを取得
2. このURLを`index.html`(今後作成)の「記録する」ボタンのリンク先に設定する

## 手順5: character_panel_coaching.html にスプレッドシートを登録

`character_panel_coaching.html`は`localStorage`の`coachingProjects`キーから`{name, sheetUrl}`の配列を読む設計になっている(FX版由来)。ブラウザのコンソールで以下を実行して登録できる(index.html完成後は設定画面から登録できるようにする予定):

```javascript
localStorage.setItem('coachingProjects', JSON.stringify([
  { name: '自分', sheetUrl: 'https://docs.google.com/spreadsheets/d/【手順1のID】/edit#gid=0' }
]));
```

## 未確定・要検討

- 現状は「実行できた数(0〜3)」だけを記録する設計(どのルールを実行したかは記録しない)。trait別カウント(偏り検知に使う)は、アプリ側(今日の3つを選ぶ画面)でどのtraitを選んだかをlocalStorageに累積する形にしている(スプレッドシートには送っていない)。複数端末で使う場合はズレるため、将来的にはフォームに「選んだルールID」も送信してスプレッドシート側に持たせる設計に拡張が必要。
