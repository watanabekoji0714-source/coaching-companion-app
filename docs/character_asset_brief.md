# 強みの木キャラクター 画像アセット仕様書

イラスト発注・AI画像生成いずれの場合もこの仕様書をそのまま渡せば発注可能。

## 共通仕様

- 枚数: 5ステージ × 3気分 = 15枚
- ファイル名: `character_assets/tree-{stageKey}-{moodKey}.png`
- 保存先: `character_assets/`フォルダ
- 推奨解像度: 800×1000px(縦長4:5比率)。表示は200×250pxの枠にobject-fit:coverで敷き詰められるので、原寸は大きめに作る
- 背景: 透過にせず、背景込みで書き出す(枠いっぱいに表示されるため)
- 全15枚を通して同じキャラクター・同じ画風で統一する(線の太さ、配色、雰囲気を揃える)
- 世界観: 小さな双葉が、日々の実行を積み重ねて少しずつ大きな木へ育っていく

## ステージ一覧(base visual)

| stageKey | 表示名 | Lv | ベースの見た目 |
|---|---|---|---|
| sprout | 双葉 | 1〜4 | 地面から出たばかりの小さな双葉。頼りない見た目 |
| sapling | 若木 | 5〜14 | 幹が少し伸び、葉が数枚ついた若い木 |
| fullfledged | 一人前の木 | 15〜29 | 幹がしっかりし、葉が豊かに茂った木(制作済み) |
| bigtree | 大木 | 30〜49 | 幹が太く、枝葉が大きく広がった立派な木 |
| ancient | 巨木 | 50〜 | 貫禄のある巨大な古木。周りに小さな新芽が生えているような構図も可 |

## 気分による変化(mood modifier) — 制作済みの「一人前の木」3枚が基準

- **happy(✨)**: 両手(枝)を上げて元気にはしゃぐ表情。周囲にきらめき。今日選んだ3つを全部実行できた日
- **neutral(💭)**: 頭に「？」の吹き出し、考え中の表情。1〜2つ実行できた日
- **sad(🌧️)**: 頭上に雨雲、涙を流す表情。1つも実行できなかった日

## 15枚リスト

1. `tree-sprout-happy.png`
2. `tree-sprout-neutral.png`
3. `tree-sprout-sad.png`
4. `tree-sapling-happy.png`
5. `tree-sapling-neutral.png`
6. `tree-sapling-sad.png`
7. `tree-fullfledged-happy.png` ← 制作済み
8. `tree-fullfledged-neutral.png` ← 制作済み
9. `tree-fullfledged-sad.png` ← 制作済み
10. `tree-bigtree-happy.png`
11. `tree-bigtree-neutral.png`
12. `tree-bigtree-sad.png`
13. `tree-ancient-happy.png`
14. `tree-ancient-neutral.png`
15. `tree-ancient-sad.png`

## フォールバック用(汎用3枚・任意)

該当ステージの画像がまだ揃っていない場合のフォールバックとして、以下の汎用3枚だけ先に用意しておくと、ステージ別素材が揃うまでの間もアプリが動作する。

- `character_assets/tree-happy.png`
- `character_assets/tree-neutral.png`
- `character_assets/tree-sad.png`

制作済みの「一人前の木」3枚を暫定的にこの汎用フォールバックとして流用してもよい。

## 進め方の提案

1. まず「一人前の木」3枚(制作済み)を汎用フォールバックとして配置し、アプリを動かす
2. 反応を見ながら、優先度の高いステージ(sprout→ancientの順)から段階的にステージ別イラストを追加していく
