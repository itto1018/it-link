# It — Links (itto1018/it-link)

lit.link 風のリンクページ1枚＋スライド投稿ページをスクラッチで作る静的サイト。
ホスティングは [GitHub Pages](https://itto1018.github.io/it-link/)。`main` ブランチへの push / マージでそのまま反映される（2026-12-05、productionブランチ運用は廃止してmainデプロイに切り替え）。

## 構成

- `index.html` — トップのリンクページ（GitHub / YOUTRUST / ハコれき / Zenn / Slides）
- `assets/profile.webp` — プロフィール画像（本人の希望でモンローのアバターを使用。置くとトップの丸アイコンに表示。なければグラデーション＋「It」）
- `assets/icons/<名前>.png` — リンクボタンのアイコン（github / youtrust / hakoreki / zenn / slides）。正方形PNG推奨。置くとボタンの左に自動表示、なければアイコンなしで表示。本人が画像を用意予定（2026-12-05）
- `slides/index.html` — スライド投稿一覧
- `slides/<slug>/index.html` — スライド投稿ページ。同じフォルダの `slide.pdf` を表示（Speaker Deck 風に ‹ › でページ送り）。下部に「発表メモ／カンペ」欄
- `slides/<slug>/slide.pdf` — スライド本体（PDF）
- `slides/viewer.js` / `slides/viewer.css` — 共通の PDF ビューア（PDF.js を CDN から読み込み）
- `slides/<slug>/memo.html` — カンペメモ。リッチテキスト貼り付け → サニタイズ済みHTMLとして保存し、投稿ページに展開する

## スライドの追加手順

1. `slides/<slug>/` フォルダを作り、PDF を `slide.pdf` という名前で置く
2. 既存の `slides/<slug>/index.html` をコピーして、タイトル・日付だけ書き換える
3. `slides/index.html` に一覧へのリンク（`<a class="post" ...>` ブロック）を1つ足す

操作: ‹ › ボタン／←→キー／スライドの左右クリックでページ送り、⛶ で全画面。

## カンペメモの運用

1. Googleドキュメント等からリッチテキストを貼り付けたHTMLを用意する
2. スクリプト等を除去（サニタイズ）して `memo.html` として保存する
3. 見出し・箇条書き・太字・リンクの書式は保持する
