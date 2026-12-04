# It — Links (itto1018/it-link)

lit.link 風のリンクページ1枚＋スライド投稿ページをスクラッチで作る静的サイト。
ホスティングは GitHub Pages（https://itto1018.github.io/it-link/）。`production` ブランチへのマージで CI/CD 反映する想定（ワークフローは main への push でも動く）。

プロフィール画像（assets/profile.webp）は初回公開には含めていません。clone 後にファイルを置いてコミットしてください。

## 構成
- `index.html` — トップのリンクページ（GitHub / YOUTRUST / ハコれき / Zenn / Slides）
- `assets/profile.webp` — プロフィール画像（本人の希望でモンローのアバターを使用。置くとトップの丸アイコンに表示。なければグラデーション＋「It」）
- `slides/index.html` — スライド投稿一覧
- `slides/<slug>/index.html` — スライド投稿ページ。下部に「発表メモ／カンペ」欄
- `slides/<slug>/memo.html` — カンペメモ。リッチテキスト貼り付け → サニタイズ済みHTMLとして保存し、投稿ページに展開する

## カンペメモの運用
1. Googleドキュメント等からリッチテキストを貼り付けたHTMLを用意する
2. スクリプト等を除去（サニタイズ）して `memo.html` として保存する
3. 見出し・箇条書き・太字・リンクの書式は保持する
